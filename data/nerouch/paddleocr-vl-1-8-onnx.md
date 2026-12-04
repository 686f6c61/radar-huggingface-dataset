# NeroUCH/PaddleOCR-VL-1.8-ONNX

## Resumen

PaddleOCR-VL-1.8-ONNX es una conversión comunitaria del modelo PaddleOCR-VL-1.8 de PaddlePaddle, publicada por el usuario NeroUCH. Se trata de un reconocedor de regiones documentales de aproximadamente 0,9 mil millones de parámetros, exportado a formato ONNX para su ejecución en CPU x86-64 Linux mediante ONNX Runtime. El modelo base es un modelo visión-lenguaje (image-text-to-text) especializado en OCR y reconocimiento de tablas, no un modelo conversacional generalista.

El artefacto resuelve un problema concreto: permitir el reconocimiento de texto y tablas en documentos escaneados sin GPU y sin depender del framework Paddle original, facilitando el despliegue en entornos con infraestructura CPU convencional. El repositorio ofrece dos variantes: una FP32 de referencia (3,62 GB de grafos y pesos) que reproduce fielmente la salida del checkpoint upstream, y una variante experimental con cuantización INT8 mixta (2,54 GB) que reduce el espacio un 29,8 % a costa de posibles alteraciones de caracteres individuales.

La relevancia actual radica en su enfoque de despliegue: inferencia offline, licencia Apache 2.0, cuatro grafos ONNX con pesos externos y verificación de integridad mediante SHA256. No obstante, el alcance es limitado: solo procesa recortes de imagen ya localizados, por lo que una página completa requiere un detector de layout y una etapa de orden de lectura previas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo visión-lenguaje (image-text-to-text) basado en transformer, exportado a ONNX; codificador visual más decodificador autorregresivo con decodificación greedy |
| Parametros totales | aproximadamente 0,9B (según model card del autor) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP32 (referencia) e INT8 mixta experimental (codificador visual y embeddings de tokens en FP32, proyecciones lineales del decodificador y cabeza de salida con cuantización dinámica INT8) |
| Idiomas soportados | no disponible (la evaluación cubre chino tradicional, chino simplificado e inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (cuatro grafos con pesos externos) |

## Arquitectura y entrenamiento

El modelo base PaddleOCR-VL-1.8 es un reconocedor de regiones documentales de tipo visión-lenguaje. La conversión a ONNX preserva la estructura del checkpoint upstream: un codificador visual que procesa el recorte de imagen y un decodificador autorregresivo que genera la secuencia de tokens correspondiente. La exportación FP32 expande los pesos BF16 originales a FP32. La variante INT8 mixta mantiene el codificador visual y los embeddings de tokens en FP32 y aplica cuantización dinámica INT8 únicamente a las proyecciones lineales del decodificador, incluida la cabeza de salida.

Ambas variantes emplean decodificación greedy con tamaño de lote uno. El autor no documenta en la model card el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO en el modelo original; esa información correspondería a la model card de PaddlePaddle/PaddleOCR-VL-1.8, no incluida en la información disponible. La innovación técnica destacable de esta conversión es la paridad numérica verificada: el decodificador FP32 superó su comprobación numérica y la salida ONNX FP32 coincidió con la secuencia de tokens upstream en las seis muestras de texto evaluadas, incluido el token de fin de secuencia.

## Capacidades

- Reconocimiento de texto (OCR) sobre recortes de imagen: la tarea `ocr` devuelve el texto contenido en la región.
- Reconocimiento de tablas: la tarea `table` devuelve una secuencia OTSL que codifica contenido de celdas, límites de fila y celdas combinadas.
- Procesamiento de documentos con estructura tabular compleja, incluidas celdas que abarcan varias filas.
- Manejo de texto en chino tradicional, chino simplificado e inglés, según la evaluación realizada.
- Inferencia offline una vez descargados los archivos e instaladas las dependencias del runtime.
- Ejecución en CPU x86-64 Linux mediante ONNX Runtime con `CPUExecutionProvider`.
- No dispone de soporte documentado de tool calling, function calling, razonamiento multi-paso, agentes, visión general, audio ni modo thinking.
- No realiza detección de layout ni orden de lectura: requiere etapas externas para procesar páginas completas.

## Casos de uso

- Digitalización de tablas financieras: el modelo recibe un recorte de tabla y devuelve una secuencia OTSL que preserva filas, columnas y celdas combinadas, lo que permite reconstruir la tabla en HTML o CSV. La evaluación con TEDS de 0,9428 y TEDS estructural de 1,0000 en una tabla de periódico respalda este uso.
- Extracción de texto en servidores sin GPU: al ejecutarse con ONNX Runtime sobre CPU x86-64, encaja en infraestructura convencional donde no hay aceleradores disponibles, con latencias medidas de aproximadamente 7 segundos por recorte de 620 × 160 píxeles.
- Pipeline de parsing documental por etapas: combinado con un detector de layout y un módulo de orden de lectura, permite procesar páginas completas de PDF escaneado región a región.
- Archivística y preservación digital: reconocimiento de documentos históricos en chino tradicional, uno de los idiomas cubiertos en la evaluación del autor.
- Procesamiento por lotes de formularios y extractos: la decodificación greedy con lote uno y la salida JSON facilitan la integración en scripts de conversión masiva con verificación de integridad SHA256.
- Despliegue con restricciones de disco: la variante INT8 mixta reduce el espacio a 2,54 GB, adecuada para entornos con almacenamiento limitado, aceptando una ligera pérdida de fidelidad en caracteres individuales.
- Verificación de integridad en producción: los archivos SHA256SUMS permiten validar los artefactos antes de desplegarlos en entornos aislados.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre recortes anotados de OmniDocBench (seis regiones de texto con 173 caracteres de referencia y una tabla inglesa de cinco filas y dos columnas):

| Motor | CER texto ↓ | Coincidencias exactas de texto | TEDS tabla ↑ | TEDS solo estructura ↑ |
|---|---:|---:|---:|---:|
| PP-OCRv6 Small | 6,94 % (12/173) | 1/6 | — | — |
| Upstream VL 1.8, Transformers FP32 | 4,05 % (7/173) | 3/6 | 0,9428 | 1,0000 |
| ONNX FP32 | 4,05 % (7/173) | 3/6 | 0,9428 | 1,0000 |
| ONNX mixed INT8 | 4,62 % (8/173) | 3/6 | 0,9428 | 1,0000 |

Latencia en CPU (imagen de texto en chino tradicional de 620 × 160, Intel Core Ultra 5 125H, dos CPUs lógicas y dos hilos de inferencia, cinco repeticiones por motor):

| Experimento | Motor | Mediana | Mín–máx |
|---|---|---:|---:|
| Baseline OCR | PP-OCRv6 Small | 1,125 s | 0,978–1,143 s |
| Baseline OCR | ONNX FP32 | 6,986 s | 6,925–10,052 s |
| Cuantización del decodificador | ONNX FP32 | 7,452 s | 7,042–8,109 s |
| Cuantización del decodificador | ONNX mixed INT8 | 6,757 s | 6,593–9,316 s |

En las comprobaciones de visión, el error relativo L2 de FP32 frente a la salida oficial osciló entre 3,76 × 10⁻⁵ y 8,87 × 10⁻⁵, por encima del umbral de prueba de 1 × 10⁻⁵. La ejecución en GPU, el reconocimiento de fórmulas, gráficos, sellos y localización de texto quedaron sin probar en esta versión.

## Requisitos de hardware

- VRAM: no aplica; el modelo está diseñado para inferencia en CPU.
- GPU recomendadas: no disponibles; la ejecución en GPU no se ha probado en esta versión.
- CPU: x86-64 Linux; el benchmark usó un Intel Core Ultra 5 125H con dos CPUs lógicas y dos hilos de inferencia.
- Almacenamiento: 3,62 GB para FP32 y 2,54 GB para INT8 mixta, en GB decimales.
- Despliegue: ONNX Runtime 1.24.4 con `CPUExecutionProvider`; Python 3.12 en el ejemplo del autor. No se documentan opciones como vLLM, llama.cpp, Ollama o TGI.
- Latencia: mediana de 6,986 s (FP32) y 6,757 s (INT8) por recorte de texto de 620 × 160, incluyendo inicialización del motor, preprocesado y reconocimiento.
- Throughput: no disponible; la decodificación es greedy con tamaño de lote uno.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | CER texto | TEDS tabla | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| PaddleOCR-VL-1.8-ONNX (este) | ~0,9B | no disponible | 4,05 % (FP32) / 4,62 % (INT8) | 0,9428 | Apache 2.0 | ONNX en Hugging Face |
| PaddleOCR-VL-1.8 upstream | ~0,9B | no disponible | 4,05 % | 0,9428 | Apache 2.0 | Transformers en Hugging Face |
| PP-OCRv6 Small | no disponible | no disponible | 6,94 % | no evaluado | no disponible | no disponible |

La comparativa se limita a los motores incluidos en la evaluación del autor. No se dispone de datos de otros modelos de OCR de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Solo reconoce recortes de imagen; no incluye detector de layout ni etapa de orden de lectura, imprescindibles para páginas completas.
- La variante INT8 mixta puede alterar caracteres individuales: en una muestra de chino tradicional produjo el carácter simplificado `级` donde la referencia contenía `級`, y en otra prueba insertó dos espacios en una tabla combinada.
- La evaluación se basa en una muestra pequeña (seis regiones de texto y una tabla), por lo que las métricas no deben extrapolarse a dominios no probados.
- Los errores de contenido pueden pasar desapercibidos: los tres motores VL transcribieron `211,493` como `211493`, un fallo que el TEDS solo estructural no detecta.
- El error relativo L2 de la visión supera el umbral de prueba definido por el autor (1 × 10⁻⁵), lo que indica divergencias numéricas menores frente a la salida oficial.
- No se han probado GPU, reconocimiento de fórmulas, gráficos, sellos ni localización de texto.
- No hay información sobre sesgos, riesgo de alucinación en dominios fuera de documento ni cobertura de idiomas más allá de los evaluados.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y sus datos de entrenamiento deben verificarse en la model card de PaddlePaddle/PaddleOCR-VL-1.8.
- El repositorio no registra descargas ni likes y fue creado recientemente; no hay evidencia de uso en producción.

## Enlaces

- [NeroUCH/PaddleOCR-VL-1.8-ONNX en Hugging Face](https://huggingface.co/NeroUCH/PaddleOCR-VL-1.8-ONNX)
- [PaddlePaddle/PaddleOCR-VL-1.8 (modelo base)](https://huggingface.co/PaddlePaddle/PaddleOCR-VL-1.8)
- [Dataset OmniDocBench, revisión usada en la evaluación](https://huggingface.co/datasets/opendatalab/OmniDocBench/tree/aa1ee96d106dbe53d0ae59474d75c6e6d9b53fec)
- Referencia arXiv citada en los tags: arxiv:2612.04209 (no verificada en la información disponible)

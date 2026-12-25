# znaat/parrotflow-syrinx-onnx

## Resumen

`parrotflow-syrinx-onnx` es un paquete experimental de modelos ONNX publicado por el usuario `znaat` el 25 de diciembre de 2026. Contiene los codificadores del proyecto ParrotFlow (una aplicación de análisis sintáctico y extracción de información para escritorio, con variante Core ML para macOS) exportados a ONNX para permitir una eventual versión en Windows. El modelo está construido sobre el checkpoint `jhu-clsp/mmBERT-small`, un encoder multilingüe derivado de la familia ModernBERT de aproximadamente 384 dimensiones ocultas, y se distribuye bajo licencia MIT.

Técnicamente, el repositorio no es un modelo único con cabezal de clasificación, sino tres grafos ONNX (opset 20) que comparten un mismo fichero de pesos `weights.bin`: `parse.onnx` (codificación para análisis sintáctico, con adaptadores LoRA fijados como constantes), `ner.onnx` (codificación para reconocimiento de entidades nombradas) y `mask.onnx` (decodificación de logits en posiciones concretas, con un vocabulario de 256.000 tokens). Los pesos se almacenan en fp16 y se computan en fp32. El tamaño total del repositorio es de unos 0,3 GB.

Su relevancia es limitada y acotada: el propio autor declara que ninguna aplicación usa todavía este repositorio y que se trata de un artefacto experimental de portabilidad. Resulta útil únicamente para desarrolladores que quieran integrar los encoders de ParrotFlow en Windows mediante ONNX Runtime, o como ejemplo de exportación de mmBERT-small con tres grafos compartiendo pesos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder transformer tipo ModernBERT (base `jhu-clsp/mmBERT-small`); tres grafos ONNX independientes (`parse`, `ner`, `mask`) que comparten pesos |
| Parametros totales | No disponible en la informacion proporcionada (el modelo base `mmBERT-small` ronda los 384 dimensiones ocultas, sin cifra exacta publicada en el repositorio) |
| Parametros activos | no disponible |
| Longitud de contexto | Hasta 256 tokens por secuencia (`(1, n)` con `n <= 256`, longitud dinamica sin padding en la version ONNX) |
| Tipos de cuantizacion | Pesos en fp16, computo en fp32; grafo ONNX opset 20 |
| Idiomas soportados | No disponible en la informacion proporcionada (el modelo base mmBERT-small es multilingue) |
| Licencia | MIT |
| Formato de pesos | ONNX (`parse.onnx`, `ner.onnx`, `mask.onnx`) mas `weights.bin` compartido; los cabezales estan en `built-in/data/syrinx-heads.safetensors` dentro del repositorio ParrotFlow |

## Arquitectura y entrenamiento

El modelo base es `jhu-clsp/mmBERT-small` (snapshot `abc32620dd4f6ab06f5fbe905dc25f310618e09f`), un encoder transformer de la familia mmBERT/ModernBERT con dimension oculta de 384. Los grafos ONNX se exportaron con torch 2.14.1 a opset 20 y comparten un unico `weights.bin`. Los tres grafos operan sobre `input_ids` y `attention_mask` en `int64` con forma `(1, n)` y devuelven estados ocultos en `fp32` de forma `(1, n, 384)`: `parse.onnx` devuelve `g_hidden`, `s_hidden` y `s_hidden10`; `ner.onnx` devuelve `n_hidden`; y `mask.onnx`, que ademas recibe `positions` de forma `(k)`, devuelve `logits` de forma `(1, k, 256000)`.

Respecto al paquete Core ML original, la exportacion ONNX introduce tres cambios: longitud de secuencia dinamica sin padding, adaptadores LoRA del grafo `parse` convertidos en constantes en lugar de entradas, y en `mask` solo se calculan los logits de las posiciones solicitadas. Los encoders se detienen en los estados ocultos; los cabezales residen en `built-in/data/syrinx-heads.safetensors` del repositorio ParrotFlow, y el tokenizador es el de mmBERT-small del repositorio Core ML. No se publican datos sobre corpus de entrenamiento, tokens vistos ni si hubo etapas de alineamiento (RLHF/DPO), por lo que no se puede detallar el entrenamiento de los adaptadores LoRA mas allá de su existencia.

## Capacidades

- Codificacion de texto para analisis sintactico mediante el grafo `parse`, con tres salidas de estados ocultos (`g_hidden`, `s_hidden`, `s_hidden10`) pensadas para distintos niveles de representacion.
- Reconocimiento de entidades nombradas via el grafo `ner`, devolviendo estados ocultos por token.
- Calculo de probabilidades de lenguaje sobre posiciones seleccionadas con el grafo `mask` (vocabulario de 256.000 tokens), eficiente porque solo evalua las posiciones pedidas.
- Longitud de secuencia dinamica hasta 256 tokens, sin necesidad de padding en la exportacion ONNX.
- Ejecucion en cualquier execution provider de ONNX Runtime que soporte operadores estandar; validado en CPU.
- No se documentan capacidades de generacion autoregresiva, tool calling, razonamiento multi-paso ni vision en la informacion disponible.

## Casos de uso

- Analisis sintactico en aplicaciones de escritorio Windows: el grafo `parse` puede alimentar un parser que consuma los estados ocultos de `g_hidden`, `s_hidden` y `s_hidden10` para derivar decisiones de estructura en frases de hasta 256 tokens, integrando la logica de los cabezales `syrinx-heads.safetensors` del proyecto ParrotFlow.
- Extraccion de entidades nombradas en local: `ner.onnx` permite etiquetar tokens en pipelines sin conexion y sin GPU, ejecutando sobre el proveedor CPU de ONNX Runtime, lo que encaja en herramientas de escritorio con requisitos de privacidad.
- Rellenado o puntuacion de tokens puntuales: `mask.onnx` devuelve logits solo de las `k` posiciones solicitadas (`(1, k, 256000)`), adecuado para tareas tipo cloze, correccion ortografica o validacion de hipotesis sin coste de decodificar toda la secuencia.
- Migracion de la app ParrotFlow a Windows: el paquete existe precisamente para habilitar una version Windows del proyecto, de modo que un equipo puede sustituir el paquete Core ML por ONNX Runtime minimizando cambios en logica si mantiene los nombres de salida.
- Pruebas de paridad de exportacion: el autor publica comprobaciones contra la implementacion Core ML (126 de 131 filas de `tests/parser-parity.json` con decisiones identicas), por lo que el repositorio sirve como referencia para verificar exportaciones ONNX de encoders mmBERT.
- Evaluacion de modelos pequenos en CPU: sirve como banco de pruebas para medir latencia de un encoder de 384 dimensiones y 256 tokens de contexto en distintos execution providers, con pesos fp16 y computo fp32.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. El autor si reporta comprobaciones de paridad cualitativas medias en un Apple M2 Pro con ONNX Runtime 1.23.2 en el proveedor CPU:

| Comprobacion | Resultado |
|---|---|
| Filas de `tests/parser-parity.json` con decisiones identicas a Core ML | 126 de 131 (4 de las 5 diferencias son textos largos artificiales) |
| Frases inglesas y francesas donde el arbol difiere del modelo fp32 | 16 de 5.862 |
| Frases donde el paquete Core ML fp16 difiere del modelo fp32 | 35 de 5.862 |

No hay datos publicados de latencia ni throughput absolutos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el repositorio ocupa 0,3 GB en total, por lo que la huella en memoria de los pesos es del orden de cientos de MB compartidos entre los tres grafos.
- GPU recomendadas: no hay recomendaciones del autor; funciona con cualquier execution provider de ONNX Runtime que soporte operadores estandar. Se valido en CPU (Apple M2 Pro).
- Cabe en GPU consumer: previsiblemente si, dado el tamano del pesaje (~0,3 GB), aunque no hay medicion publicada en GPU consumer.
- Opciones de despliegue: ONNX Runtime (proveedores CPU y otros compatibles con opset 20); no se documenta integracion con vLLM, llama.cpp, Ollama ni TGI, que no aplican a un encoder de esta naturaleza.
- Latencia y throughput: no disponible; solo se conoce el entorno de validacion (Apple M2 Pro, ONNX Runtime 1.23.2, proveedor CPU) sin cifras.

## Comparativa con modelos similares

| Modelo | Tipo | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| `znaat/parrotflow-syrinx-onnx` | Exportacion ONNX (3 grafos) de mmBERT-small | 256 tokens | MIT | Hugging Face, experimental, sin app que lo use | Pesos fp16, computo fp32, ademas `syrinx-heads.safetensors` en ParrotFlow |
| `jhu-clsp/mmBERT-small` | Encoder transformer multilingue original | No disponible en la informacion proporcionada | No disponible en la informacion proporcionada | Hugging Face | Modelo base del que derivan los grafos; los cabezales no forman parte del repo |
| `znaat/parrotflow-syrinx-coreml` | Paquete Core ML | No disponible en la informacion proporcionada | No disponible en la informacion proporcionada | Hugging Face | Version previa para macOS; el autor reporta 35 diferencias frente al fp32 en lugar de 16 |

## Limitaciones y advertencias

- Estado experimental: el autor indica explicitamente que ninguna aplicacion usa todavia el repositorio, por lo que faltan pruebas de produccion y soporte.
- Repositorio incompleto por si mismo: los cabezales de clasificacion (`syrinx-heads.safetensors`) y el tokenizador no estan en este repo; sin ellos no se pueden obtener predicciones finales, solo estados ocultos y logits.
- Contexto maximo de 256 tokens: no sirve para documentos largos sin troceado, y los cuatro textos largos artificiales que diferian en las pruebas de paridad son justamente el punto debil.
- Riesgo de alucinacion: no es un modelo generativo, pero `mask.onnx` produce distribuciones sobre 256.000 tokens que pueden ser sobredimensionadas o poco calibradas segun el uso; no hay evaluacion publicada de calibracion.
- Sesgos: no se publica analisis de sesgos del modelo base ni de los adaptadores LoRA, por lo que no se puede descartar sesgo de genero, raza o idioma en tareas de NER y parseo.
- Idiomas: aunque mmBERT-small es multilingue, el paquete solo se valido con frases inglesas y francesas; en otros idiomas puede degradarse sin aviso.
- Licencia MIT: permite uso comercial, pero el modelo base `jhu-clsp/mmBERT-small` puede tener condiciones propias que conviene revisar antes de redistribuir derivados.
- Dependencia de opset 20: ONNX Runtime tiene que soportar esta version; en runtimes antiguos o en execution providers con cobertura parcial de operadores puede fallar la carga.
- Sin metricas de rendimiento publicadas: no hay cifras de latencia o throughput para dimensionar una integracion en produccion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/znaat/parrotflow-syrinx-onnx
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-small
- Paquete Core ML relacionado: https://huggingface.co/znaat/parrotflow-syrinx-coreml
- Repositorio del proyecto ParrotFlow: https://github.com/znat/parrotflow

# zhiyi-ime/zhiyi-ml-flash

## Resumen

Zhiyi ML Flash (nombre interno "Flash-E73M", versión ml-flash-next-1130) es un modelo de método de entrada (IME, *input method editor*) desarrollado por zhiyi-ime para su proyecto Zhiyi IME. No es un modelo de chat ni de generación libre: es un clasificador y predictor especializado en asistir la escritura en chino simplificado, chino tradicional, inglés, japonés, coreano, vietnamita y cantonés. Realiza tres tareas concretas: elección de palabra entre candidatos, composición de frases largas a partir de sílabas tecleadas y predicción de siguientes palabras en mitad del texto.

La arquitectura es un encoder de 8 capas ModernBERT de anchura 384 (destilado de mmBERT-small, con un vocabulario reducido a 100.000 tokens de los 256.000 originales) combinado con una tabla de memoria de n-gramas compartida de 2.000.003 filas × 64 valores almacenada en cuantización de producto, y un decodificador de siguiente palabra de 4 capas. Todo el grafo se empaqueta en un único archivo ONNX. El autor distingue entre unos 73 millones de parámetros efectivos (la red que se ejecuta) y unos 201 millones totales incluyendo la tabla de memoria que solo se consulta.

El modelo es relevante para desarrolladores que construyen teclados o frontends de entrada multilingües en dispositivos: con 104,97 millones de parámetros en safetensors y 115 MB en su variante ONNX int8, ofrece predicción de siguiente palabra y desambiguación de candidatos con 128 tokens de contexto, algo poco común en modelos de IME de este tamaño. La licencia Apache 2.0 facilita su integración comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder ModernBERT (8 capas, anchura 384) + tabla de memoria de n-gramas con cuantización de producto + decodificador de siguiente palabra de 4 capas |
| Parametros totales | 104.973.628 (safetensors); ~201 M contando la tabla de n-gramas; ~73 M efectivos en cómputo |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 128 tokens |
| Tipos de cuantizacion | Q8_0 (int8) para matrices; PQ16 para la tabla de n-gramas; variante slim con tabla y embeddings de unidades en 4 bits |
| Idiomas soportados | Chino simplificado, chino tradicional (pinyin, Zhuyin, Jyutping, Cangjie, Quick), inglés, japonés, coreano, vietnamita y cantonés |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, ONNX (int8 y slim), referencia en Rust (candle) |

## Arquitectura y entrenamiento

El modelo combina un encoder transformer tipo ModernBERT de 8 capas y anchura 384, inicializado desde mmBERT-small y con el vocabulario recortado a 100.000 filas elegidas por frecuencia sobre el texto de entrenamiento de los seis idiomas más las palabras de diccionario y tokens especiales. Sobre esa base se añade una tabla de memoria de n-gramas compartida de 2.000.003 filas × 64 valores almacenada como códigos PQ16 (32 MB), que el encoder consulta sumando las filas de bigramas y trigramas de cada token y de cada sílaba tecleada, y que el decodificador de siguiente palabra lee en cuatro filas alrededor del cursor. Un decodificador de 4 capas produce las predicciones de siguiente palabra.

El entrenamiento parte de la versión anterior (ml-flash-next-preview-1114) y añade datos de contexto largo (hasta 256 tokens de texto) para predicción de siguiente palabra, predicción en mitad del texto (leyendo también lo que hay tras el cursor) y caracteres individuales en los seis idiomas, además de los conjuntos de elección de palabra y composición de la versión 1103 con nuevas filas de contexto largo. El recorte de vocabulario corrige el problema de la versión previa, que enviaba a `<unk>` el 3,3 % de los tokens vietnamitas (por ejemplo, palabras con mayúscula como `Việt`, `Hà`, `Nguyễn`); con el nuevo vocabulario la tasa baja por debajo del 0,3 %. No se documenta el uso de RLHF ni DPO.

## Capacidades

- Elección de palabra: asigna una puntuación a cada candidato en chino simplificado, inglés, chino tradicional (pinyin, Zhuyin, Jyutping, Cangjie, Quick), japonés, coreano y vietnamita.
- Composición: convierte una secuencia larga de sílabas tecleadas en una frase, un carácter por sílaba (`char_logits`), en chino simplificado, chino tradicional y japonés.
- Predicción de siguiente palabra en los seis idiomas tras confirmar una palabra.
- Completado de palabras a partir de los primeros caracteres o piezas tecleadas.
- Predicción en mitad del texto: con el cursor dentro del texto, lee también lo que hay después del cursor (por ejemplo, `你的作业｜了吗`).
- Predicción de caracteres individuales cuando se solicita (`就`, `要`, `的` en chino, chino tradicional y japonés).
- Clasificación de texto (pipeline `text-classification`).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades de visión o audio: no disponibles.

## Casos de uso

- Teclados móviles multilingües: el modelo puntúa candidatos de entrada en siete variantes de escritura (pinyin, Zhuyin, Jyutping, Cangjie, Quick, japonés, coreano, vietnamita) con 128 tokens de contexto, lo que permite ofrecer desambiguación de candidatos en tiempo real en un dispositivo.
- Predicción de siguiente palabra en editores de texto: tras confirmar una palabra, el decodificador de 4 capas propone la siguiente en el idioma activo, mejorando la velocidad de escritura en chino, japonés y vietnamita.
- Completado en mitad de frase: al editar texto existente, el modelo lee lo que hay tras el cursor y sugiere la palabra que encaja en el hueco, útil en correctores y asistentes de redacción.
- Entrada de chino tradicional para usuarios de Taiwán y Hong Kong: cubre Zhuyin, Jyutping, Cangjie y Quick con composición de frases largas y predicción de caracteres individuales.
- Procesamiento de vietnamita con mayúsculas: el vocabulario de 100.000 filas reduce los tokens desconocidos por debajo del 0,3 %, lo que lo hace apto para teclados en vietnamita donde la versión anterior fallaba con nombres propios y topónimos.
- Integración en frontends ligeros: al distribuirse como un único archivo ONNX de 91-115 MB, se puede empaquetar en aplicaciones de escritorio o web (ONNX Runtime, WebAssembly) sin infraestructura de GPU.
- Filtrado y normalización de texto de entrada: la tarea de clasificación permite puntuar secuencias tecleadas para decidir si se aceptan como palabra válida antes de enviarlas a un backend.

## Benchmarks y rendimiento

Los datos publicados comparan la versión actual con la anterior (1114, PyTorch con tabla PQ16). Son métricas de precisión de la tarea, no benchmarks estándar de LLM.

| Tarea | Version actual | Version 1114 |
|---|---|---|
| Eleccion de palabra neutra v2 | 93,78 % | 93,46 % |
| Eleccion de palabra neutra v3 | 93,67 % | 93,58 % |
| Eleccion de palabra neutra v4 | 91,70 % | 90,78 % |
| Eleccion de palabra neutra v5 | 73,43 % | 72,32 % |
| Chino simplificado, entrada larga | 84,5 % | 83,0 % |
| Ingles (conjunto 1) | 89,3 % | 89,9 % |
| Ingles (texto web) | 87,1 % | 87,3 % |
| Ingles (completado) | 85,8 % | 86,1 % |
| Zhuyin (bopomofo_tw) | 91,5 % | 92,0 % |
| Siguiente palabra, chino simplificado | 14,3 % | 12,5 % |
| Siguiente palabra, japones | 14,0 % | 10,9 % |
| Siguiente palabra, vietnamita | 19,3 % | 14,1 % |
| Mitad de texto, chino simplificado | 20,2 % | 3,5 % |
| Caracteres individuales, chino simplificado | 30,4 % | 2,8 % |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: muy baja; el archivo ONNX int8 ocupa 115 MB y el slim 91 MB, por lo que la inferencia cabe holgadamente en cualquier GPU consumer con 2 GB o más.
- GPU recomendadas: no requiere GPU dedicada; funciona en CPU. Para lotes grandes, cualquier GPU moderna (RTX 3060 en adelante) es suficiente.
- Cabe en GPU consumer: sí, en todas las RTX y en muchas iGPU.
- Opciones de despliegue: ONNX Runtime (formato nativo), referencia en Rust con candle 0.11, y cualquier runtime compatible con ONNX. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada. El autor menciona que el coste de cómputo por fila es el de la versión 1114 más las consultas a la tabla y dos proyecciones pequeñas, sin cifras concretas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Zhiyi ML Flash | 104,97 M (safetensors) | 128 tokens | IME multilingue (eleccion, composicion, siguiente palabra) | Apache 2.0 | Hugging Face, ONNX |
| Zhiyi ml-flash-next-preview-1114 | ~94 MB ONNX | 128 tokens | IME multilingue | Apache 2.0 | GitHub release |
| mmBERT-small (modelo base) | no disponible | no disponible | Encoder multilingue generico | no disponible | Hugging Face |

No se dispone de datos de benchmarks comparables con alternativas de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Es un modelo especializado en IME, no un modelo de propósito general: no genera texto libre ni mantiene conversaciones.
- Contexto limitado a 128 tokens, insuficiente para documentos largos o diálogos extensos.
- La precisión en elección de palabra v5 es del 73,43 %, notablemente inferior a los otros conjuntos (por encima del 90 %), lo que indica degradación en escenarios de ese conjunto.
- Retroceso medido respecto a 1114 en inglés (0,1-0,6 puntos), Zhuyin (0,5 puntos), Quick 3, japonés de frase completa y coreano.
- Con caracteres individuales permitidos, las posiciones cuyo siguiente elemento es una palabra de dos o más caracteres bajan al 12,2 % (frente al 14,2 %), porque los caracteres sueltos compiten por el primer puesto.
- Riesgo de alucinación: no aplica en el sentido de generación libre, pero sí puede proponer candidatos incorrectos en contextos ambiguos o poco representados.
- Sesgos conocidos: no documentados por el autor; el vocabulario se eligió por frecuencia sobre el corpus de entrenamiento, lo que puede infrarrepresentar terminología especializada.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base mmBERT-small debe verificarse por separado.
- El autor indica que Zhiyi IME todavía no lo utiliza ("A preview: Zhiyi IME does not use it"), por lo que su validación en producción es limitada.
- El tamaño del repositorio (1,0 GB) incluye múltiples formatos; conviene seleccionar solo el archivo ONNX necesario para el despliegue.

## Enlaces

- Hugging Face: https://huggingface.co/zhiyi-ime/zhiyi-ml-flash
- Repositorio de modelos Zhiyi: https://github.com/dd1000001000/zhiyi_models
- Release de la versión 1114: https://github.com/dd1000001000/zhiyi_models/releases/tag/model-ml-flash-next-preview-1114
- Proyecto Zhiyi IME: https://github.com/dd1000001000/zhiyi_ime
- Modelo base mmBERT-small: https://huggingface.co/jhu-clsp/mmBERT-small

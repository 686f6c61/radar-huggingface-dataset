# Xylolabs/granite-embedding-107m-multilingual-QC

## Resumen

`Xylolabs/granite-embedding-107m-multilingual-QC` es una compilación cuantizada en binarios de contexto QNN (Qualcomm Neural Network) del modelo de embeddings `ibm-granite/granite-embedding-107m-multilingual` de IBM, preparada por Xylolabs para ejecutarse en la NPU Hexagon de Qualcomm. Se trata de un encoder multilingüe de 6 capas basado en XLM-RoBERTa que produce embeddings de 384 dimensiones mediante el token CLS, con una longitud de secuencia fijada en 256 tokens.

El artefacto está pensado para despliegue en el borde (edge): convierte el modelo original en un grafo ONNX compilado para el backend `onnxruntime-qnn`, con cuantización W8A16 (pesos de 8 bits, activaciones de 16 bits) y un único shard de 20,5 MB. En una placa QCS6490 DragonWing (Hexagon HTP v68, modo `burst`) alcanza 21,46 ms por inferencia, equivalentes a 46,59 embeddings por segundo, con una paridad de coseno de 0,9656 frente al modelo original.

Su relevancia radica en que permite ejecutar búsqueda semántica y recuperación multilingüe completamente en dispositivo, sin GPU ni acceso a la nube, sobre hardware Qualcomm. El repositorio tiene un tamaño de 0,2 GB y se distribuye bajo licencia Apache-2.0 heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder XLM-RoBERTa (6 capas), compilado a ONNX/QNN |
| Parametros totales | 107M (modelo base); no se detalla el recuento tras cuantización |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 256 tokens (`seq_len=256`) |
| Tipos de cuantizacion | W8A16 (pesos 8 bits, activaciones 16 bits) |
| Idiomas soportados | en, ko, multilingual |
| Licencia | apache-2.0 |
| Formato de pesos | ONNX / QNN context binaries (backend `onnxruntime-qnn`) |

## Arquitectura y entrenamiento

El modelo es un encoder de embeddings multilingüe derivado de `ibm-granite/granite-embedding-107m-multilingual` (commit `d6cffd338414`), con arquitectura XLM-RoBERTa de 6 capas y dimensión de embedding de 384, que extrae la representación del token CLS como vector de frase. La variante publicada por Xylolabs no reentrena el modelo: lo cuantiza a W8A16 y lo compila en binarios de contexto QNN para la NPU Hexagon de Qualcomm, empaquetados en un único shard de 20,5 MB.

No se proporcionan en la información disponible detalles sobre el corpus de entrenamiento, el número de tokens, la composición del dataset ni si hubo etapas de ajuste como RLHF o DPO. Tampoco se documentan innovaciones técnicas propias más allá de la cuantización y compilación para el backend QNN, ni mecanismos como decodificación especulativa o atención lineal (no aplicables a un encoder de embeddings).

## Capacidades

- Generación de embeddings de texto para recuperación semántica y búsqueda vectorial (pipeline `feature-extraction`).
- Extracción de representaciones de frase de 384 dimensiones mediante el token CLS.
- Soporte multilingüe, con inglés y coreano explícitamente listados y cobertura multilingüe general heredada del modelo base.
- Ejecución en NPU Hexagon de Qualcomm mediante `onnxruntime-qnn`, con latencia de milisegundos por inferencia.
- No es un modelo generativo: no produce texto, no razona, no genera código y no soporta tool calling ni flujos de agentes.
- Capacidades de visión o audio no disponibles.

## Casos de uso

- Búsqueda semántica en dispositivo: el modelo genera embeddings de 384 dimensiones para indexar y consultar documentos localmente en un dispositivo Qualcomm, sin enviar datos a la nube, con 46,59 embeddings por segundo en QCS6490.
- Recuperación aumentada (RAG) en el borde: se usa como encoder de consultas y pasajes en un pipeline RAG que corre íntegramente en la NPU Hexagon, adecuado para entornos con conectividad limitada o requisitos de privacidad.
- Clasificación y agrupación de textos multilingües: los embeddings sirven como entrada a clasificadores ligeros o algoritmos de clustering para organizar contenido en inglés, coreano y otros idiomas.
- Deduplicación y similitud de documentos: la paridad de coseno de 0,9656 frente al modelo original permite usar el modelo cuantizado para detectar duplicados y near-duplicates con calidad cercana al modelo de referencia.
- Sistemas de recomendación basados en contenido: los vectores de 384 dimensiones alimentan índices vectoriales para recomendar artículos o productos similares en aplicaciones móviles o embebidas.
- Moderación y filtrado semántico en el borde: comparación de mensajes contra un conjunto de embeddings de referencia para detectar contenido sensible en tiempo real en dispositivos con NPU Qualcomm.
- Búsqueda de código o documentación técnica en herramientas de escritorio: indexación local de bases de conocimiento con latencia de decenas de milisegundos por consulta.

## Benchmarks y rendimiento

| Componente | Hardware | Precisión | Binario | Latencia / velocidad | Paridad |
|---|---|---|---|---|---|
| Encoder (`seq=256`, 1 shard) | QCS6490 DragonWing (Hexagon HTP v68, modo `burst`) | W8A16 | 20,5 MB | 21,46 ms (46,59 emb/s) | cos 0,9656 |

No se han publicado en la información disponible resultados de benchmarks estándar como MMLU, HumanEval o GSM8K (no aplicables a un modelo de embeddings). El autor remite a un archivo `BENCHMARKS.md` para el desglose completo de precisión y detalles, no incluido en la información proporcionada.

## Requisitos de hardware

- VRAM/RAM estimada: el shard ocupa 20,5 MB en disco; el repositorio completo pesa 0,2 GB. No se especifica el consumo de memoria en ejecución.
- Hardware objetivo: NPU Hexagon de Qualcomm; las mediciones se realizaron en QCS6490 DragonWing con Hexagon HTP v68 en modo `burst`.
- No está pensado para GPU consumer (RTX 4090, etc.) ni para aceleración CUDA; el backend es `onnxruntime-qnn`.
- Opciones de despliegue: `onnxruntime` con `onnxruntime-qnn`, `numpy`, `tokenizers` y `huggingface-hub`; el script de ejemplo es `run_bge_m3_qc.py` con modo `--bench --iters 30`.
- Latencia y throughput estimados: 21,46 ms por inferencia y 46,59 embeddings por segundo en el hardware de referencia.
- No se documentan requisitos para vLLM, llama.cpp, Ollama o TGI (no aplicables a este artefacto).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato / destino | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/granite-embedding-107m-multilingual-QC | 107M (base) | 256 tokens | ONNX/QNN para NPU Hexagon | Apache-2.0 | Hugging Face (0 descargas, 0 likes en la información disponible) |
| ibm-granite/granite-embedding-107m-multilingual | 107M | no disponible en la información | Pesos originales (no cuantizados) | Apache-2.0 | Hugging Face (modelo base oficial de IBM) |
| Otras variantes cuantizadas del mismo base | no disponible | no disponible | no disponible | Apache-2.0 (heredada) | no disponible |

No se dispone en la información proporcionada de datos de rendimiento de alternativas comparables para contrastar latencia o calidad de embeddings.

## Limitaciones y advertencias

- Longitud de contexto fija de 256 tokens: los textos más largos deben truncarse o dividirse, lo que puede degradar la calidad de los embeddings.
- La cuantización W8A16 introduce una pérdida de paridad de coseno de 0,9656 frente al modelo original; para aplicaciones sensibles a la precisión conviene validar el impacto.
- El artefacto está compilado específicamente para NPU Hexagon (backend `onnxruntime-qnn`); no es portable a GPU o CPU sin recompilación.
- No es un modelo generativo: no sirve para chat, razonamiento, generación de código ni tool calling.
- Sesgos conocidos: no se documentan en la información disponible; al heredar el modelo base de IBM, pueden persistir sesgos del corpus original.
- Riesgo de alucinación: no aplica en el sentido generativo, pero los embeddings pueden producir recuperaciones semánticamente erróneas en dominios fuera de distribución.
- Restricciones de licencia: Apache-2.0 permite uso comercial con atribución y aviso de licencia; se debe consultar el archivo `NOTICE` del repositorio.
- Proyecto comunitario independiente: no está afiliado, respaldado ni patrocinado por Qualcomm Incorporated; Qualcomm, Dragonwing y Hexagon son marcas registradas de Qualcomm.
- El repositorio registra 0 descargas y 0 likes en la información disponible, lo que indica una adopción muy limitada y poca validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/granite-embedding-107m-multilingual-QC
- Modelo base: https://huggingface.co/ibm-granite/granite-embedding-107m-multilingual
- Repositorio del proyecto (referenciado en la model card): https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks detallados (referenciado en la model card): BENCHMARKS.md dentro del repositorio de Hugging Face
- Aviso de licencia (referenciado en la model card): NOTICE dentro del repositorio de Hugging Face

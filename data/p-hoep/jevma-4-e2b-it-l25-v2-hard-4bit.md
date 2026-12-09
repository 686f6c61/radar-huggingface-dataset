# p-hoep/jevma-4-E2B-it-L25-v2-hard-4bit

## Resumen

jevma-4-E2B-it-L25-v2-hard-4bit es una compilacion cuantizada a 4 bits del modelo p-hoep/jevma-4-E2B-it-L25-v2-hard, publicado por el usuario p-hoep en Hugging Face. Se trata de un modelo de la familia jevma, construido sobre la arquitectura gemma4_text y orientado a tareas de clasificacion de texto con contexto largo (2048 tokens), segun declara la model card. El modelo base se presenta como una version "stage-2 hard", entrenada sobre el corpus SargeDev/jev-distill-corpus-v3.

El modelo cuenta con 3.303.875.865 parametros totales y un repositorio de 4,8 GB, con pesos en formato safetensors y cuantizacion de 4 bits mediante bitsandbytes. La model card lo etiqueta como "equivariant" y lo evalua con un conjunto de pruebas propio denominado JevBench, del que se publican resultados de exactitud, calibracion (ECE, Brier) y latencia. Su licencia es Apache 2.0 y solo declara soporte para ingles.

Su relevancia practica radica en que ofrece un equilibrio entre tamano reducido (apto para hardware modesto), contexto de 2048 tokens y un pipeline de clasificacion con metricas de calibracion publicadas. No obstante, la informacion disponible es limitada: no se detallan la composicion del dataset de entrenamiento, el proceso de alineacion ni resultados en benchmarks estandar como MMLU o HumanEval.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | gemma4_text (familia jevma, marcada como "equivariant") |
| Parametros totales | 3.303.875.865 |
| Parametros activos | no disponible |
| Longitud de contexto | 2048 tokens (segun la model card) |
| Tipos de cuantizacion | 4 bits (bitsandbytes); existen variantes bf16, 8bit y ONNX-Q4 del mismo modelo base |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (cuantizacion 4-bit con bitsandbytes) |

## Arquitectura y entrenamiento

La model card indica que se trata de una compilacion de "stage 2" del modelo base p-hoep/jevma-4-E2B-it-L25-v2-hard, con contexto largo de 2048 tokens y cuantizacion a 4 bits. La arquitectura subyacente se etiqueta como gemma4_text, dentro de la familia jevma, y el autor la describe como "equivariant", aunque no se aportan detalles tecnicos sobre que implica esa propiedad ni como se implementa. No se especifica si es un transformer denso, un modelo de mezcla de expertos u otra variante.

El entrenamiento se asocia al dataset SargeDev/jev-distill-corpus-v3, lo que sugiere un proceso de destilacion, pero no se documentan el numero de tokens, la composicion del corpus, ni si hubo fases de RLHF o DPO. Tampoco se describen innovaciones tecnicas como decodificacion especulativa o atencion lineal. Toda esta informacion debe considerarse no disponible.

## Capacidades

- Clasificacion de texto: el pipeline declarado es text-classification, con evaluacion en el conjunto JevBench en dificultades easy, original y hard.
- Procesamiento de contexto largo: ventana de 2048 tokens, adecuada para documentos y conversaciones de extension media.
- Calibracion de probabilidades: la model card publica metricas ECE y Brier, lo que permite usar las salidas como probabilidades con cierto grado de fiabilidad.
- Soporte multilingue: limitado a ingles segun la etiqueta de idioma.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Modo thinking, vision o audio: no disponible en la informacion proporcionada.

## Casos de uso

- Clasificacion de tickets de soporte: el modelo puede asignar categorias a incidencias de hasta 2048 tokens, con probabilidades calibradas que permiten umbrales de derivacion a humanos.
- Moderacion de contenido en ingles: su pipeline de clasificacion y su calibracion (ECE de 0,0116 en easy) lo hacen util para filtrar textos con umbrales de confianza controlados.
- Analisis de sentimiento en resenas: con 3,3 mil millones de parametros y cuantizacion 4 bits, puede desplegarse en una sola GPU consumer para procesar lotes de resenas en ingles.
- Etiquetado de documentos largos: la ventana de 2048 tokens permite clasificar articulos, correos o informes sin truncar en exceso.
- Clasificacion de intenciones en asistentes conversacionales: integrable en un pipeline previo a un LLM generativo para enrutar consultas por categoria.
- Filtrado previo en pipelines de datos: puede usarse como clasificador de calidad o tematica en la ingesta de corpus en ingles, dado su reducido tamano en disco (4,51 GB).
- Despliegue en entornos con recursos limitados: la variante 4 bits reduce el peso del repositorio frente a bf16 (6,19 GB), lo que facilita su ejecucion en GPUs de gama media.

## Benchmarks y rendimiento

Resultados oficiales de JevBench publicados en la model card para el modelo base y sus variantes cuantizadas:

| Variante | Disco (GB) | easy Acc | easy ECE | original Acc | original ECE | original Para | hard Acc | hard Brier | original p50 (ms) |
|---|---|---|---|---|---|---|---|---|---|
| bf16 | 6,19 | 97,92% | 0,0326 | 91,67% | 0,1114 | 83,3% | 47,75% | 0,6982 | 56,2 |
| 8bit | 5,06 | 97,92% | 0,0171 | 91,67% | 0,1286 | 83,3% | 45,95% | 0,7039 | 236,4 |
| 4bit (este modelo) | 4,51 | 95,83% | 0,0116 | 83,33% | 0,0914 | 77,8% | 44,14% | 0,7152 | 88,1 |
| onnx_q4 | 1,97 | 97,92% | 0,0269 | 87,50% | 0,0840 | 80,6% | 46,85% | 0,6710 | 64,3 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 4,51 GB en disco; con overhead de runtime de bitsandbytes, se estima un consumo en torno a 5-6 GB de VRAM en 4 bits, aunque no se documenta oficialmente.
- GPU recomendadas: no disponible en la informacion proporcionada. Por tamano, cabria en GPUs consumer con 8 GB o mas de VRAM, como RTX 3060 Ti, RTX 3070, RTX 4060 Ti o superiores; las cifras no estan confirmadas por el autor.
- Cabe en GPU consumer: previsiblemente si, en modelos con al menos 8 GB de VRAM, dada la cuantizacion 4 bits.
- Opciones de despliegue: al usar bitsandbytes, es compatible con el ecosistema de Transformers; no se documenta soporte para vLLM, llama.cpp, Ollama o TGI.
- Latencia: p50 de 88,1 ms en el conjunto original de JevBench para la variante 4 bits, frente a 56,2 ms en bf16 y 236,4 ms en 8 bits. No se publica throughput.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| jevma-4-E2B-it-L25-v2-hard-4bit | 3,30 B | 2048 | Apache 2.0 | 4 bits, JevBench hard Acc 44,14% |
| jevma-4-E2B-it-L25-v2-hard (bf16) | 3,30 B | 2048 | Apache 2.0 | Precision completa, JevBench hard Acc 47,75% |
| jevma-4-E2B-it-L25-v2-hard-8bit | 3,30 B | 2048 | Apache 2.0 | 8 bits, JevBench hard Acc 45,95% |
| jevma-4-E2B-it-L25-v2-hard-ONNX-Q4 | 3,30 B | 2048 | Apache 2.0 | ONNX Q4, JevBench hard Acc 46,85% |

No se dispone de datos de benchmarks comparables con modelos de otras familias en la informacion proporcionada.

## Limitaciones y advertencias

- Solo soporta ingles, segun la etiqueta de idioma de la model card.
- La ventana de contexto esta limitada a 2048 tokens.
- La exactitud en dificultad hard es baja (44,14% en 4 bits, frente a 47,75% en bf16), lo que desaconseja su uso en tareas de clasificacion dificil sin validacion adicional.
- La cuantizacion 4 bits degrada el rendimiento respecto al modelo base: la exactitud en original cae de 91,67% a 83,33% y en hard de 47,75% a 44,14%.
- La calibracion empeora en algunas metricas: el Brier en hard sube de 0,6982 (bf16) a 0,7152 (4 bits).
- No se documentan sesgos conocidos ni riesgos de alucinacion especificos, aunque al ser un clasificador el riesgo principal es la asignacion erronea de etiquetas.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y el dataset de entrenamiento (SargeDev/jev-distill-corpus-v3) deberian verificarse por separado antes de un despliegue en produccion.
- La informacion publica es escasa: no hay detalles de entrenamiento, alineacion ni evaluacion fuera de JevBench, lo que limita la confianza para entornos criticos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/p-hoep/jevma-4-E2B-it-L25-v2-hard-4bit
- Modelo base: https://huggingface.co/p-hoep/jevma-4-E2B-it-L25-v2-hard
- Variante 8 bits: https://huggingface.co/p-hoep/jevma-4-E2B-it-L25-v2-hard-8bit
- Variante ONNX Q4: https://huggingface.co/p-hoep/jevma-4-E2B-it-L25-v2-hard-ONNX-Q4
- Dataset de entrenamiento: https://huggingface.co/datasets/SargeDev/jev-distill-corpus-v3

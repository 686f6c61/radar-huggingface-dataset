# prestonlogan/Qwen4-35B-A3B-Experts-W3-GPTQ-Hibana

## Resumen

Qwen4-35B-A3B-Experts-W3-GPTQ-Hibana es un checkpoint de pesos cuantizados a 3 bits mediante GPTQ para los expertos enrutados del modelo Qwen4-35B-A3B, un transformer de tipo mixture-of-experts (MoE) desarrollado por el equipo Qwen de Alibaba. El autor del repositorio es el usuario prestonlogan, que publica estos pesos como parte del ecosistema Hibana, un motor de inferencia orientado a despliegues de un solo nodo DGX Spark. No se trata de un modelo autónomo: el repositorio contiene únicamente los pesos de los expertos enrutados (capas `w13` y `w2` de 40 capas, 256 expertos por capa) y debe cargarse junto al checkpoint NVFP4 `RadixArk/Qwen4-35B-A3B-NVFP4`, del que proceden la atención, las capas GDN, los expertos compartidos y la cabeza de salida.

El objetivo del checkpoint es habilitar el modo rápido opcional de la receta de despliegue de Qwen4 en un único DGX Spark, reduciendo el peso de los expertos enrutados a unos 13 GiB en formato de 3 bits con un codebook fijo de 8 niveles. La cuantización se aplicó con GPTQ sobre 373.207 tokens de calibración, lo que según el autor reduce el error de salida ponderado por activaciones de 0,130 a 0,078 en `w13` y de 0,170 a 0,131 en `w2` frente a un redondeo simple a 3 bits.

La relevancia del repositorio es acotada y muy específica: sirve a quien quiera ejecutar Qwen4-35B-A3B en hardware DGX Spark con el motor Hibana y acepte las limitaciones de un formato de cuantización propietario y de un artefacto que no funciona de forma aislada. La licencia es Apache-2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-experts (MoE) sobre transformer con capas GDN; este repo contiene solo los expertos enrutados cuantizados |
| Parametros totales | 35B (modelo base Qwen4-35B-A3B); no disponible el desglose exacto en la informacion proporcionada |
| Parametros activos | 3B (según la denominación A3B del modelo base) |
| Longitud de contexto | no disponible (el modelo base soporta al menos 128k tokens según las pruebas de prefill citadas) |
| Tipos de cuantizacion | GPTQ a 3 bits con codebook fijo de 8 niveles; el trunk se carga en NVFP4 y la cabeza en FP8/NVFP4 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (80 archivos, ~13 GiB) mas `manifest.json` con version de formato, revision objetivo, sha256 por archivo, shapes y codebook compartido |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer MoE con 40 capas y 256 expertos enrutados por capa, con 3B de parámetros activos por token. La arquitectura incorpora capas GDN (probablemente una variante de atención lineal o de estado recurrente, aunque la información disponible no detalla su funcionamiento), expertos compartidos y una cabeza de salida separada. El repositorio no entrena el modelo: parte de los pesos del checkpoint NVFP4 `RadixArk/Qwen4-35B-A3B-NVFP4` en la revisión `7d83fac3c8f038eebf69d6373e332853fb5001a7` y aplica GPTQ únicamente a los expertos enrutados.

La calibración de GPTQ empleó 373.207 tokens de Qwen4 con el modo de razonamiento activo (etiquetas think), extraídos de 320 prompts: 240 de Open-PerfectBlend y 80 de los splits de validación de MMLU y MMLU-Pro, sin solapamiento con los benchmarks de evaluación. El resultado es un codebook compartido de 8 niveles (3 bits) que, según el autor, reduce el error de salida ponderado por activaciones frente al redondeo directo. No se documentan detalles sobre el entrenamiento original del modelo base (número de tokens, composición del dataset, RLHF/DPO) en la información proporcionada.

## Capacidades

- Generación de texto y razonamiento en modo thinking, ya que la calibración se realizó con el modo de razonamiento activo y las evaluaciones incluyen tareas de agente multi-turno.
- Ejecución de tareas de agente con decodificación rápida: el setup completo reporta entre 169 y 175 tok/s de mediana en decodificación de turnos de agente en un DGX Spark.
- Prefill de contextos largos: aproximadamente 5.300 tok/s desde 8k hasta 128k tokens de prompt en arranque en frío.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Tool calling / function calling: no disponible explícitamente en la información proporcionada.
- Visión, audio u otras modalidades: no disponible.

## Casos de uso

- Despliegue de Qwen4-35B-A3B en un único DGX Spark con el motor Hibana en modo rápido: el checkpoint está diseñado específicamente para esta receta y permite cargar los expertos en 3 bits junto al trunk NVFP4, reduciendo la huella de memoria del nodo.
- Agentes conversacionales multi-turno de baja latencia: los 169-175 tok/s de decodificación en turnos de agente permiten sostener diálogos con herramientas y pasos intermedios sin esperas perceptibles para el usuario.
- Procesamiento de documentos largos: el prefill de ~5.300 tok/s hasta 128k tokens hace viable resumir o extraer información de contratos, informes o expedientes extensos en una sola pasada.
- Evaluación comparativa de cuantizaciones: investigadores que quieran medir el impacto de GPTQ a 3 bits frente a NVFP4 o FP8 en las mismas tareas pueden usar este checkpoint como variante controlada del modelo base.
- Prototipado de pipelines de razonamiento con modo thinking: la calibración con etiquetas think y la puerta de calidad v2 (34/38) permiten usar el modelo para tareas de razonamiento multi-paso en entornos de desarrollo.
- Investigación sobre formatos de cuantización con codebook: el `manifest.json` documenta shapes, sha256 y el codebook de 8 niveles, lo que facilita reproducir o auditar el proceso de cuantización en trabajos académicos.

## Benchmarks y rendimiento

| Prueba | Resultado | Referencia |
|---|---|---|
| Quality gate v2 (38 items) | 34/38, 0 bucles | 32/38 con vLLM v1.0.0 |
| Decodificación de turnos de agente | ~169-175 tok/s mediana (tres arranques en frío) | no disponible |
| Prefill en frío | ~5.300 tok/s de 8k a 128k tokens | no disponible |
| Tarea de listas (300 items) | 6/10 ejecuciones correctas | no disponible |

Los resultados corresponden al setup completo de modo rápido (estos expertos más el trunk NVFP4 de Hibana, cabeza FP8/NVFP4 y drafter DFlash2) en un único DGX Spark, desde arranque en frío. El autor advierte que las mediciones se tomaron en un DGX Spark prestado y se repetirán en un equipo propio antes del lanzamiento. No se han publicado resultados de MMLU, HumanEval o GSM8K en la información disponible.

## Requisitos de hardware

- VRAM estimada: el repositorio de expertos ocupa ~13,2 GiB; el total del sistema requiere además el trunk NVFP4, la cabeza FP8/NVFP4 y el drafter DFlash2, cuyo consumo conjunto no se detalla en la información proporcionada.
- GPU recomendadas: DGX Spark (entorno objetivo del autor); no se documentan otras GPU compatibles con el motor Hibana.
- GPU de consumo: no disponible; el formato Hibana y el trunk NVFP4 no son estándar en llama.cpp u Ollama.
- Opciones de despliegue: motor Hibana exclusivamente, según la model card; no se menciona soporte para vLLM, TGI, llama.cpp u Ollama.
- Latencia y throughput: ~169-175 tok/s en decodificación de agente y ~5.300 tok/s en prefill en frío sobre un DGX Spark.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Experts-W3-GPTQ-Hibana | 35B totales / 3B activos | no disponible | GPTQ 3 bits + NVFP4 | Apache-2.0 | Hugging Face, requiere Hibana |
| Qwen4-35B-A3B (base) | 35B totales / 3B activos | no disponible | BF16 original | Apache-2.0 | Hugging Face |
| RadixArk/Qwen4-35B-A3B-NVFP4 | 35B totales / 3B activos | no disponible | NVFP4 | Apache-2.0 (presumible) | Hugging Face |

No se dispone de datos de benchmarks comparativos entre estas variantes en la información proporcionada, más allá de la referencia de 32/38 del quality gate v2 con vLLM v1.0.0 frente a los 34/38 del setup Hibana.

## Limitaciones y advertencias

- El repositorio no es un modelo autónomo: sin el checkpoint NVFP4 `RadixArk/Qwen4-35B-A3B-NVFP4` en la revisión exacta indicada, los pesos de los expertos no se pueden cargar.
- Dependencia de un motor propietario (Hibana) y de un formato de cuantización con codebook propio; no hay soporte documentado para ecosistemas estándar como llama.cpp, vLLM u Ollama.
- El autor reconoce que el área más débil es una tarea de listas de 300 elementos, con solo 6/10 ejecuciones correctas, lo que sugiere fragilidad en tareas de enumeración o seguimiento estricto de instrucciones.
- Las mediciones se realizaron en un DGX Spark prestado y están pendientes de re-medición; los números de throughput podrían variar.
- La cuantización a 3 bits de los expertos introduce pérdida de calidad frente al modelo en BF16; el error de salida ponderado por activaciones medido es de 0,078 en `w13` y 0,131 en `w2`, no cero.
- No se documentan sesgos conocidos, idiomas soportados ni comportamiento de alucinación en la información proporcionada.
- Licencia Apache-2.0 heredada del modelo base, lo que permite uso comercial, pero conviene verificar las condiciones del checkpoint NVFP4 del que dependen el trunk y la cabeza.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/prestonlogan/Qwen4-35B-A3B-Experts-W3-GPTQ-Hibana
- Modelo base NVFP4 del que se cargan trunk, cabeza y drafter: https://huggingface.co/RadixArk/Qwen4-35B-A3B-NVFP4
- Modelo base original: https://huggingface.co/Qwen/Qwen4-35B-A3B

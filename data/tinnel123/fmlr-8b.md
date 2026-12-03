# tinnel123/FMLR-8B

## Resumen

FMLR-8B (Fused Multi-Latent Reasoning) es un modelo multimodal vision-lenguaje de 8.767 millones de parametros desarrollado por el usuario tinnel123, construido como un fine-tuning de Qwen/Qwen3-VL-8B-Instruct. Su propuesta central es sustituir el razonamiento explicito en lenguaje natural (cadenas de pensamiento con cientos de tokens) por un razonamiento adaptativo en espacio latente continuo, fusionando informacion visual y semantica antes de emitir la respuesta final. El modelo realiza entre 1 y 8 pasos latentes (media de 1,74) y genera una media de 9,0 tokens de salida por consulta, segun los datos reportados en su model card sobre 13.266 preguntas de benchmark.

La relevancia del modelo reside en su enfoque de eficiencia: frente a los 265 tokens de salida de Qwen3-VL-8B-Instruct o los 422,8 de la variante Thinking, FMLR-8B reduce drasticamente el coste de inferencia manteniendo o mejorando el rendimiento agregado en tareas de razonamiento visual. El entrenamiento combina una fase de alineamiento latente supervisado con una fase de refuerzo (GRPO) sobre un espacio de acciones hibrido que incluye latentes gaussianos, una senal Bernoulli de parada y la respuesta categorica.

El modelo se distribuye bajo licencia Apache 2.0, con pesos en safetensors y compatibilidad con la libreria transformers mediante un wrapper externo (`LatentActor`) alojado en GitHub, ya que requiere realimentar estados ocultos continuos en las posiciones de tokens latentes sin modificar la implementacion estandar de transformers.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3VLForConditionalGeneration (transformer multimodal vision-lenguaje) con tokens de frontera latentes |
| Parametros totales | 8.767.123.696 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en bfloat16) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (4 shards, 750 tensores, bfloat16) |

## Arquitectura y entrenamiento

FMLR-8B parte de Qwen3-VL-8B-Instruct y anade tres tokens especiales de frontera (`<latent_start>`, `<latent>`, `</latent_end>`) que delimitan la rollout latente. En lugar de generar tokens de texto intermedios, el modelo produce estados ocultos continuos que se realimentan en las posiciones de los tokens latentes, fusionando representaciones visuales y semanticas en un espacio latente compartido. El numero de pasos latentes K es adaptativo, entre 1 y 8, con una media observada de 1,74 en los benchmarks reportados.

El entrenamiento consta de dos etapas. La primera (Fused-Latent Alignment) es un alineamiento autorregresivo de estados ocultos continuos contra embeddings fusionados de 4.096 dimensiones procedentes de Qwen3-VL-Embedding-8B, construidos a partir de pares (region recortada, racional del paso), junto con una supervision binaria calibrada de parada. La segunda etapa (Minimum-Sufficient Latent GRPO, MSL-GRPO) aplica Group Relative Policy Optimization sobre un espacio de acciones hibrido compuesto por latentes gaussianos, una Bernoulli de parada y la respuesta categorica, con sondeo de suficiencia de prefijo basado en umbral (tau = 0,70). El dataset de entrenamiento es tinnel123/FMLR-Dataset.

## Capacidades

- Generacion de texto y respuestas a preguntas sobre imagenes (image-text-to-text).
- Razonamiento visual multi-paso en espacio latente continuo, con profundidad adaptativa (K entre 1 y 8).
- Razonamiento multimodal fusionado: integra regiones visuales recortadas y racionales semanticos en un unico estado latente.
- Parada adaptativa del razonamiento mediante senal Bernoulli aprendida.
- Capacidades heredadas de Qwen3-VL-8B-Instruct (generacion de texto, comprension de documentos, OCR y dialogo conversacional), aunque la model card no las detalla de forma independiente.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y multi-step reasoning explicito: no disponible; el razonamiento multi-paso se realiza en latente, no en texto.
- Capacidades multilingues: no disponible.

## Casos de uso

- Preguntas y respuestas sobre imagenes en produccion con latencia baja: el modelo emite una media de 9,0 tokens de salida por consulta, lo que reduce el coste por peticion frente a modelos que generan cadenas de pensamiento de cientos de tokens, adecuado para servicios de VQA a gran escala.
- Analisis de capturas de pantalla e interfaces: la model card incluye un ejemplo de inferencia sobre una imagen que pregunta por el icono de la pantalla de un telefono, escenario tipico de automatizacion de pruebas de UI o soporte tecnico visual.
- Razonamiento sobre diagramas cientificos y educativos: los benchmarks reportados incluyen AI2D y ScienceQA, por lo que el modelo es adecuado para tutoria automatica que interpreta diagramas y responde preguntas de comprension.
- Lectura de documentos de alta resolucion: los resultados en HR-4K y HR-8K (78,88 y 75,50 de macro) sugieren uso en extraccion de informacion de documentos escaneados y tablas de gran formato.
- Busqueda visual y verificacion de detalles finos: los resultados en V* (85,86) y MMVP (86,33) indican utilidad en tareas que requieren detectar objetos o atributos sutiles en imagenes.
- Analisis de graficos y rompecabezas visuales: el rendimiento en VisPuz (36,39) y MME-RW (58,42) lo hace apto para tareas de razonamiento espacial y puzzles, aunque con margen de mejora.
- Despliegue en entornos con restricciones de GPU: al reducir drasticamente los tokens generados, el modelo disminuye el tiempo de decodificacion y permite servir mas peticiones por GPU en comparacion con variantes de razonamiento explicito.

## Benchmarks y rendimiento

Resultados reportados en la model card sobre 13.266 preguntas de 8 benchmarks (macro promedio de las 8 metricas):

| Modelo | MMVP | HR-4K | HR-8K | AI2D | MME-RW | V* | TextVQA | VisPuz | Macro | K medio | Tok |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Qwen3-VL-8B-Instruct | 78,67 | 76,75 | 69,50 | 82,25 | 49,19 | 82,72 | 83,53 | 19,69 | 67,79 | — | 265,0 |
| Qwen3-VL-8B-Thinking | 76,67 | 65,75 | 64,25 | 73,90 | 44,14 | 79,06 | 78,07 | 11,13 | 61,62 | — | 422,8 |
| + Visual CoT SFT | 78,33 | 78,25 | 70,12 | 82,12 | 49,35 | 84,82 | 83,55 | 23,12 | 68,71 | — | 94,2 |
| + Refine CoT SFT | 80,00 | 76,00 | 69,25 | 82,97 | 49,40 | 84,29 | 87,21 | 20,80 | 68,74 | — | 126,8 |
| LVR-8B (Matched) | 78,33 | 75,00 | 70,75 | 84,75 | 51,22 | 82,20 | 80,78 | 34,42 | 69,68 | 8,00 | 15,7 |
| Monet-8B (Matched) | 78,33 | 74,62 | 70,25 | 84,75 | 52,21 | 81,15 | 80,21 | 33,90 | 69,43 | 8,00 | 15,6 |
| Stage-1 SFT (Fused Latent) | 79,00 | 77,62 | 74,62 | 84,10 | 53,31 | 85,34 | 82,83 | 35,45 | 71,53 | 1,00 | 8,7 |
| FMLR-8B (Full) | 86,33 | 78,88 | 75,50 | 86,46 | 58,42 | 85,86 | 83,77 | 36,39 | 73,95 | 1,74 | 9,0 |

Las ablaciones intermedias de la etapa 2 (GRPO solo con respuesta categorica, y con combinaciones parciales de latente y parada) alcanzan macros entre 73,47 y 73,64, por debajo del checkpoint completo (73,95). El mejor resultado individual en MME-RW lo obtiene la ablacion C+S (59,20), ligeramente superior al modelo completo.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos en bfloat16 ocupan aproximadamente 17,5 GB (tamano del repo), por lo que se necesitan al menos 18-20 GB de VRAM para cargar el modelo completo en bf16, mas overhead de activaciones y KV cache.
- GPU recomendadas: A100 (40/80 GB), H100 (80 GB), L40S (48 GB), RTX 6000 Ada (48 GB). En GPUs consumer de 24 GB (RTX 3090/4090) el modelo en bf16 no cabe con margen; seria necesario cuantizar, aunque la model card no documenta cuantizaciones oficiales.
- Cabe en consumer GPU: no en bf16 con la configuracion estandar; no se han publicado pesos GGUF ni cuantizados que permitan ejecucion en GPUs de 12-16 GB.
- Opciones de despliegue: transformers con el wrapper `LatentActor` del repositorio GitHub (requerido para la realimentacion de estados latentes); no se documenta soporte para vLLM, llama.cpp, Ollama o TGI, y la naturaleza del rollout latente continuo probablemente requiere integracion especifica.
- Latencia y throughput: no disponibles de forma explicita; la reduccion a 9,0 tokens de salida medios frente a 265 de la base sugiere una decodificacion mucho mas corta, pero el coste de los pasos latentes continuos no se cuantifica en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Macro (8 benchmarks) | Tok salida | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| FMLR-8B | 8,77 B | no disponible | 73,95 | 9,0 | apache-2.0 | Hugging Face + GitHub |
| Qwen3-VL-8B-Instruct | ~8 B | no disponible | 67,79 | 265,0 | no disponible en la informacion | Hugging Face (Qwen) |
| LVR-8B (Matched) | ~8 B | no disponible | 69,68 | 15,7 | no disponible en la informacion | no disponible |
| Monet-8B (Matched) | ~8 B | no disponible | 69,43 | 15,6 | no disponible en la informacion | no disponible |

FMLR-8B supera a los tres comparables en macro promedio con un numero de tokens de salida comparable o inferior al de LVR y Monet, y muy inferior al de la base instruct. La comparativa se limita a los datos de la propia model card; no se dispone de evaluaciones independientes.

## Limitaciones y advertencias

- Modelo de investigacion con 49 descargas y 0 likes en el momento de la consulta: no hay validacion independiente de los benchmarks reportados.
- El uso requiere un wrapper externo (`LatentActor`) y un repositorio GitHub; no funciona con el pipeline estandar de transformers sin ese codigo adicional, lo que complica el despliegue en produccion.
- No se documentan idiomas soportados; el comportamiento multilingue es incierto y probablemente heredado de Qwen3-VL sin garantias.
- No se publican pesos cuantizados (GGUF, AWQ, GPTQ), lo que limita el despliegue en hardware de consumo.
- Riesgo de alucinacion inherente a los modelos vision-lenguaje, no cuantificado en la model card; el razonamiento latente opaco dificulta la inspeccion y depuracion de errores.
- El razonamiento en espacio latente no es interpretable en texto, lo que complica la auditoria de decisiones en entornos regulados.
- Sesgos conocidos: no disponibles; al derivar de Qwen3-VL-8B-Instruct, puede heredar los sesgos del modelo base, no documentados aqui.
- Licencia Apache 2.0 permite uso comercial, pero la ausencia de documentacion sobre el dataset de entrenamiento (tinnel123/FMLR-Dataset) impide verificar la procedencia y licencias de los datos.
- La fecha de creacion del repositorio (2026-11-30) y la falta de un paper revisado por pares aconsejan tratar los resultados como preliminares.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tinnel123/FMLR-8B
- Dataset: https://huggingface.co/datasets/tinnel123/FMLR-Dataset
- Repositorio de codigo: https://github.com/tinnel123666888/FMLR
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-8B-Instruct

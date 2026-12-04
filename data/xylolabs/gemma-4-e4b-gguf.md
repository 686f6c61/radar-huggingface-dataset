# Xylolabs/gemma-4-E4B-GGUF

## Resumen

gemma-4-E4B-GGUF es una conversión a formato GGUF del modelo google/gemma-4-E4B, publicada por Xylolabs para su uso con llama.cpp. Se trata de una cuantización del modelo base multimodal de Google DeepMind, con las torres de visión y audio eliminadas, de modo que el resultado es un modelo exclusivamente de texto. El repositorio incluye dos variantes de cuantización Q4_K_M (una estándar y otra con proyecciones a 8 bits) junto con una matriz de importancia (imatrix) para guiar el proceso de cuantización.

El modelo subyacente pertenece a la familia Gemma 4 de Google DeepMind, que combina arquitecturas densas y de mezcla de expertos (MoE) y está disponible en cinco tamanos: E2B, E4B, 12B, 26B A4B y 31B. La variante E4B cuenta con 7.518.069.290 parámetros totales según los pesos en safetensors, y el modelo original soporta una ventana de contexto de hasta 256K tokens con capacidades multimodales (texto e imagen, y audio en E2B, E4B y 12B).

La relevancia de esta publicación radica en que permite ejecutar un modelo de la familia Gemma 4 en hardware de consumo mediante llama.cpp, con un archivo de 5.126 GB que, según el autor, permite aprovechar la ventana completa de 128K tokens en GPUs de 24 GB como la RTX 4090. La licencia Apache 2.0 facilita su adopción en entornos comerciales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Gemma 4; densa y MoE en la familia, variante E4B concreta no detallada) |
| Parametros totales | 7.518.069.290 |
| Parametros activos | no disponible |
| Longitud de contexto | 256K tokens en el modelo original; 128K indicado en la tabla de hardware del autor para los archivos GGUF |
| Tipos de cuantizacion | Q4_K_M y Q4_K_M-proj8 (proyecciones a 8 bits); se comparan tambien Q8_0, Q6_K, Q5_K_M y Q3_K_M de terceros |
| Idiomas soportados | en, ko (segun la model card); el modelo original declara soporte para mas de 140 idiomas |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo base google/gemma-4-E4B forma parte de la familia Gemma 4 de Google DeepMind, que emplea arquitecturas densas y de mezcla de expertos (MoE) segun el tamano. La familia se distribuye en variantes preentrenadas y ajustadas por instrucciones, con soporte multimodal de texto e imagen (y audio en E2B, E4B y 12B). No se dispone en la informacion proporcionada de detalles sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO para la variante E4B.

Esta publicacion concreta es una conversion a GGUF realizada por Xylolabs, en la que se han omitido las torres de vision y audio, resultando en un modelo puramente de texto. Se incluye una imatrix (matriz de importancia) de 3,95 MB que guia la cuantizacion. El autor declara compatibilidad con una build concreta de llama.cpp (commit cd959bae99ff4bed22bef2604f45241c09bbb8c8) o posterior. Al ser un modelo base, esta disenado para continuacion de texto: se le proporciona un prefijo y continua la secuencia, sin formato conversacional.

## Capacidades

- Generacion de texto por continuacion de prefijo (modelo base, no ajustado por instrucciones).
- Razonamiento y codigo heredados del modelo Gemma 4 subyacente, aunque sin el ajuste conversacional.
- Capacidades multilingues del modelo original (mas de 140 idiomas), si bien la model card de esta conversion solo declara en y ko.
- Sin soporte de vision ni audio en esta conversion (torres omitidas).
- No se documenta soporte de tool calling ni de agentes en la informacion disponible.
- No se documenta modo thinking ni decodificacion especulativa en la informacion disponible.

## Casos de uso

- Continuacion de texto y generacion de borradores: al ser un modelo base, se le pasa un prefijo y completa la secuencia, util para generar texto de dominios especializados a partir de ejemplos.
- Prototipado en local con llama.cpp: el archivo Q4_K_M de 5.126 GB cabe en GPUs de consumo de 24 GB y permite experimentar con la familia Gemma 4 sin infraestructura de datacenter.
- Generacion de codigo asistida: el modelo hereda capacidades de codigo de Gemma 4; se puede integrar en editores o scripts mediante llama-completion con prompts de continuacion.
- Investigacion sobre cuantizacion: el repositorio incluye una imatrix y comparativas de divergencia KL frente a BF16, lo que lo hace util para estudiar el impacto de la cuantizacion en modelos de ~7.5B parametros.
- Fine-tuning posterior sobre la base cuantizada o sobre el modelo original: al ser un modelo base con licencia Apache 2.0, sirve como punto de partida para ajustes especificos de dominio.
- Procesamiento por lotes de texto en servidores con una sola GPU: la tabla de hardware del autor indica que un solo H100 o H200 puede ejecutar el archivo con contexto de 128K, adecuado para tareas de resumen o extraccion a gran escala.
- Despliegue en estaciones de trabajo Apple Silicon: el autor lista Mac Studio M5 Max y M5 Ultra con memoria unificada de 128 a 512 GB como hardware compatible.

## Benchmarks y rendimiento

El autor publica metricas de fidelidad de cuantizacion frente a los pesos BF16 en WikiText-2 (divergencia KL y acuerdo top-1), no benchmarks de tareas:

| Cuantizacion | Tamano | WikiText-2 KL | Top-1 | Held-out KL | Top-1 |
|---|---:|---:|---:|---:|---:|
| Q4_K_M-proj8 | 5.349 GB | 0.240160 | 79.525% | 0.243088 | 79.912% |
| Q4_K_M | 5.126 GB | 0.027166 | 92.505% | 0.024118 | 93.578% |
| ggml-org Q8_0 | 8.031 GB | 0.006689 | 96.554% | 0.006592 | 96.422% |
| Jerem62 Q5_K_M-imat | 5.763 GB | 0.039145 | 91.211% | 0.038743 | 91.461% |
| llama.cpp Q8_0 | 8.031 GB | 0.006689 | 96.554% | 0.006592 | 96.422% |
| llama.cpp Q6_K | 6.217 GB | 0.038603 | 91.441% | 0.036222 | 91.696% |
| llama.cpp Q5_K_M | 5.763 GB | 0.158879 | 82.873% | 0.150376 | 84.422% |
| llama.cpp Q4_K_M | 5.335 GB | 1.093402 | 56.951% | 1.141196 | 56.029% |
| llama.cpp Q3_K_M | 4.850 GB | 4.687838 | 20.686% | 4.386626 | 20.922% |
| psloniec Q4_K_M | 5.335 GB | 1.094477 | 57.059% | 1.140217 | 55.931% |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 5.1 GB para el archivo Q4_K_M y 5.3 GB para Q4_K_M-proj8, mas el espacio de cache KV necesario para el contexto.
- GPU recomendadas segun el autor: RTX 4090 y RTX 3090 (24 GB), RTX 5090 (32 GB), RTX 6000 Ada o 2 x 24 GB (48 GB), H100 (80 GB), RTX PRO 6000 Blackwell (96 GB), H200 (141 GB), B200 (192 GB), B300 (288 GB).
- Cabe en GPU de consumo: si, en RTX 4090, RTX 3090 y RTX 5090, con contexto de 128K segun la tabla del autor.
- Memoria unificada: DGX Spark (128 GB), Mac Studio M5 Max (128 GB) y Mac Studio M5 Ultra (256 y 512 GB).
- Despliegue: llama.cpp (build commit cd959bae99ff4bed22bef2604f45241c09bbb8c8 o posterior), mediante llama-completion con `-no-cnv` para continuacion de texto.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Xylolabs gemma-4-E4B-GGUF (Q4_K_M) | 7.518.069.290 | 128K indicado | GGUF | Apache 2.0 | Conversion solo texto, con imatrix |
| google/gemma-4-E4B | 7.518.069.290 | 256K | safetensors | Apache 2.0 | Modelo original multimodal (texto, imagen, audio) |
| llama.cpp Q4_K_M (misma base) | 7.518.069.290 | 128K | GGUF | Apache 2.0 | Mayor divergencia KL (1.093) que la version de Xylolabs (0.027) |

No se dispone en la informacion proporcionada de comparaciones con modelos de otros desarrolladores del mismo tamano.

## Limitaciones y advertencias

- Es un modelo base, no ajustado por instrucciones: no responde a preguntas en formato conversacional; hay que darle un prefijo para continuar.
- Las torres de vision y audio han sido eliminadas, por lo que no procesa imagenes ni audio pese a que el modelo original es multimodal.
- La model card solo declara soporte de en y ko, aunque el modelo original afirma mas de 140 idiomas; el rendimiento real en otros idiomas no esta verificado.
- La cuantizacion Q4_K_M-proj8 muestra una divergencia KL notablemente mayor (0.240) que la Q4_K_M estandar (0.027); conviene elegir el archivo segun el caso de uso.
- Riesgo de alucinacion inherente a los modelos de lenguaje; al ser un modelo base, la continuacion puede derivar en contenido no verificado.
- Requiere una build concreta de llama.cpp o posterior; versiones anteriores pueden no cargar el modelo correctamente.
- La licencia Apache 2.0 la declara el autor citando la model card original; conviene verificar los terminos de la licencia de Gemma 4 de Google para uso comercial.
- No se documentan sesgos especificos ni evaluaciones de seguridad en la informacion disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/gemma-4-E4B-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-E4B
- Commit del modelo base referenciado: https://huggingface.co/google/gemma-4-E4B/blob/11b8250ef59eb3ebc5dae7b21144d7b84f2c06dd/README.md
- Build de llama.cpp recomendada: https://github.com/ggml-org/llama.cpp/tree/cd959bae99ff4bed22bef2604f45241c09bbb8c8
- Coleccion Gemma 4 en Hugging Face: https://huggingface.co/collections/google/gemma-4
- GitHub de Google Gemma: https://github.com/google-gemma
- Blog de lanzamiento: https://blog.google/innovation-and-ai/technology/developers-tools/gemma-4/
- Documentacion: https://ai.google.dev/gemma/docs/core
- Informe tecnico: https://arxiv.org/abs/2607.02770
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- Pagina de Gemma en Google DeepMind: https://deepmind.google/models/gemma/

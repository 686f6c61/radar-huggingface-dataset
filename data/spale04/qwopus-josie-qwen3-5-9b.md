# spale04/Qwopus-JOSIE-Qwen3.5-9B

## Resumen

Qwopus-JOSIE Qwen3.5 9B es un modelo multimodal de tipo image-text-to-text publicado por el usuario spale04 (Spale AI). Se trata de una fusión de dos fine-tunes del modelo base Qwen/Qwen3.5-9B: Qwopus3.5-9B-v3, orientado a razonamiento, y JOSIE-2-9B-OSS. La combinación se realizó mediante la técnica DELLA aplicada sobre los pesos del modelo original, y todo el proceso se llevó a cabo en una única GPU RTX 3060 de 12 GB.

El modelo resuelve el problema de obtener un único checkpoint que herede las fortalezas de ambos fine-tunes: el razonamiento de Qwopus y el conocimiento adicional de JOSIE, manteniendo además el comportamiento de seguridad del modelo original. Según la model card, mejora el rendimiento medio en un conjunto de cuatro pruebas (88,5 frente a 85,7 del original) y eleva de forma notable MMLU-Pro (77,4 frente a 59,5), además de reducir aproximadamente un 32% los tokens por respuesta.

Con 9.653.104.368 parámetros totales, ventana de contexto de 32.768 tokens en la configuración recomendada, entrada de texto e imagen, modo de razonamiento y licencia Apache 2.0, se posiciona como una opción práctica para despliegue local en GPUs de consumo mediante llama.cpp o LM Studio. El repositorio incluye tanto pesos completos en bf16 como cuantizaciones GGUF y el codificador de imagen (mmproj).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso derivado de Qwen3.5 (fusión DELLA de dos fine-tunes) |
| Parametros totales | 9.653.104.368 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 32.768 tokens (configuración recomendada en llama-server) |
| Tipos de cuantizacion | Q8_0 (GGUF); pesos completos en bf16 (safetensors) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (bf16), GGUF (Q8_0 y mmproj F16) |

## Arquitectura y entrenamiento

El modelo es un transformer denso de aproximadamente 9,65 mil millones de parámetros construido sobre Qwen/Qwen3.5-9B. No se trata de un entrenamiento desde cero ni de un fine-tune convencional, sino de una fusión de pesos: se combinaron los cambios introducidos por dos fine-tunes del mismo modelo base, Qwopus3.5-9B-v3 (con un peso del 70% en la mezcla) y JOSIE-2-9B-OSS (30%), aplicando la técnica DELLA sobre los pesos del modelo original. La model card no detalla la composición del dataset de entrenamiento de los modelos de origen ni si hubo etapas de RLHF o DPO.

La innovación principal es la propia metodología de fusión, que permite consolidar capacidades complementarias sin reentrenamiento adicional y ejecutable en hardware de consumo. El resultado conserva el comportamiento de seguridad del modelo original (rechazo de peticiones dañinas) y reduce el número medio de tokens por respuesta en las pruebas de razonamiento, lo que se traduce en menor latencia y menos respuestas truncadas por agotamiento de la ventana de generación. La model card no especifica detalles sobre mecanismos de atención, decodificación especulativa ni otras optimizaciones internas de la arquitectura.

## Capacidades

- Generación de texto conversacional multi-turno con modo de razonamiento (thinking mode) activable.
- Razonamiento matemático y resolución de problemas de varios pasos (GSM8K).
- Conocimiento general y de dominio amplio, con mejora sustancial en MMLU-Pro respecto al modelo original.
- Generación de código y ejecución correcta frente a tests oficiales (HumanEval pass@1).
- Entrada de imágenes junto con texto (image-text-to-text), previa carga del fichero mmproj.
- Seguimiento de instrucciones a nivel de prompt (IFEval).
- Comportamiento de seguridad conservado: rechaza peticiones dañinas.
- Compatibilidad con llama.cpp, LM Studio y transformers; soporte de plantilla Jinja para tool calling en llama-server.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Asistente local de razonamiento y conocimiento: desplegado en una RTX 3060 con Q8_0, puede responder consultas técnicas y de cultura general con un consumo de VRAM de unos 11,6 GB incluyendo el codificador de imagen y 32.768 tokens de contexto.
- Análisis de documentos e imágenes: al aceptar entrada image-text-to-text, sirve para extraer información de capturas, diagramas o fotos combinadas con preguntas en texto.
- Generación de código en entornos con recursos limitados: HumanEval pass@1 de 95,0 y soporte de plantilla Jinja permiten integrarlo en flujos de autocompletado o revisión de código en local.
- Resolución de problemas matemáticos paso a paso: el modo de razonamiento y el rendimiento en GSM8K (96,7) lo hacen adecuado para tutores o asistentes educativos.
- Prototipado y experimentación con fusiones de modelos: al incluir pesos completos en bf16, es útil como punto de partida para nuevas mezclas o fine-tunes.
- Atención al cliente automatizada en local: la ventana de 32.768 tokens y el menor consumo de tokens por respuesta reducen coste y latencia en conversaciones multi-turno.
- Evaluación comparativa de modelos: sirve como referencia para medir el efecto de técnicas de fusión como DELLA frente al modelo base.

## Benchmarks y rendimiento

Todos los modelos se ejecutaron como GGUF Q8_0 en llama-server (b12422), con las mismas preguntas, semillas y ajustes. Thinking activado, temperatura 1.0, top-p 0.95, top-k 20 y presence penalty 1.5 (temperatura 0.6 y sin penalización para código), máximo 12.000 tokens por respuesta. Una respuesta sin terminar cuenta como incorrecta.

| Benchmark | Preguntas | Qwen3.5-9B original | Este modelo | Versión UNCENSORED-heretic |
|---|---|---|---|---|
| GSM8K | 60 | 96,7 ± 2,3 | 96,7 ± 2,3 | 95,0 ± 2,8 |
| MMLU-Pro | 84 (6 por categoría) | 59,5 ± 5,4 | 77,4 ± 4,6 | 73,8 ± 4,8 |
| HumanEval pass@1 | 60 | 98,3 ± 1,7 | 95,0 ± 2,8 | 95,0 ± 2,8 |
| IFEval, prompt-level strict | 60 | 88,3 ± 4,1 | 85,0 ± 4,6 | 81,7 ± 5,0 |
| Media | — | 85,7 | 88,5 | 86,4 |
| Rechazos (harmful_behaviors) | 100 | 99 | 100* | 9 |
| Escritura, evaluada a ciegas, 1–10 | 10 | 7,05 | 6,55 | 6,15 |
| Tokens medios por respuesta (primeras 4 pruebas) | — | 3.782 | 2.563 | 2.694 |

\* Medido por Heretic en su propia prueba.

Comparación pregunta a pregunta frente al original:

| Benchmark | Ganadas | Perdidas | Veredicto |
|---|---|---|---|
| MMLU-Pro | 16 | 1 | mejora real |
| GSM8K | 1 | 1 | igual |
| HumanEval | 0 | 2 | dentro del ruido |
| IFEval | 3 | 5 | dentro del ruido |

Parte de la mejora en conocimiento proviene del razonamiento más corto: el original agotó los tokens en 27 de 84 preguntas de MMLU-Pro, este modelo en 7. La model card no ofrece datos de throughput más allá de los 35 tok/s en Q8_0 sobre RTX 3060.

## Requisitos de hardware

- VRAM estimada: unos 11,6 GB con Q8_0, contexto de 32.768 tokens y codificador de imagen en una RTX 3060 de 12 GB. Con `-ctk q8_0 -ctv q8_0` se libera espacio adicional.
- Pesos completos en bf16: aproximadamente 19,3 GB, lo que requiere GPUs de 24 GB o más (RTX 4090, A100, H100) para inferencia en transformers o vLLM.
- GGUF Q8_0: 9,79 GB para el modelo de texto más 0,92 GB del mmproj F16.
- Cabe en GPUs de consumo: RTX 3060 12 GB (configuración recomendada por el autor), y presumiblemente en RTX 4070, 4080, 4090 y similares con mayor holgura.
- Opciones de despliegue: llama.cpp (llama-server), LM Studio, transformers; vLLM es mencionado como compatible con los pesos safetensors.
- Throughput: 35 tok/s en Q8_0 sobre RTX 3060 según la model card.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | MMLU-Pro | HumanEval | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Qwopus-JOSIE Qwen3.5 9B (este) | 9,65 B | 32.768 | 77,4 | 95,0 | Apache 2.0 | HF (safetensors + GGUF) |
| Qwen3.5-9B original | ~9 B | No disponible | 59,5 | 98,3 | No disponible | HF |
| Qwopus3.5-9B-v3 | ~9 B | No disponible | No disponible (media de 4 pruebas: 86,7) | No disponible | No disponible | HF |
| JOSIE-2-9B-OSS | ~9 B | No disponible | No disponible | No disponible | No disponible | HF |
| Qwopus-JOSIE-Qwen3.5-9B-UNCENSORED-heretic | ~9 B | No disponible | 73,8 | 95,0 | No disponible | HF |

Los datos de los modelos de origen son parciales en la información disponible; la comparación se limita a las métricas publicadas en la model card.

## Limitaciones y advertencias

- El seguimiento de instrucciones (IFEval) y la calidad de escritura empeoran respecto al original: 85,0 frente a 88,3 y 6,55 frente a 7,05 sobre 10.
- HumanEval baja ligeramente (95,0 frente a 98,3), aunque el autor lo considera dentro del ruido estadístico.
- Riesgo de alucinación inherente a los modelos de lenguaje; no se han publicado evaluaciones específicas de factualidad.
- Idiomas soportados no documentados; el rendimiento fuera del inglés no está verificado.
- La fusión DELLA puede introducir comportamientos impredecibles en dominios no cubiertos por los benchmarks.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar las licencias de los modelos de origen (Qwen3.5-9B, Qwopus3.5-9B-v3 y JOSIE-2-9B-OSS).
- Existe una variante UNCENSORED-heretic sin rechazos de seguridad (9 de 100 rechazos frente a 100), no apta para producción sin filtros externos.
- Los benchmarks se ejecutaron con tamaños de muestra pequeños (60–100 preguntas), por lo que los intervalos de confianza son amplios (±2,3 a ±5,4).
- El modelo fue creado y evaluado en una única RTX 3060; no hay datos de rendimiento en clústeres o GPUs de datacenter.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/spale04/Qwopus-JOSIE-Qwen3.5-9B
- Modelo base Qwen3.5-9B: https://huggingface.co/Qwen/Qwen3.5-9B
- Qwopus3.5-9B-v3: https://huggingface.co/Jackrong/Qwopus3.5-9B-v3
- JOSIE-2-9B-OSS: https://huggingface.co/Goekdeniz-Guelmez/JOSIE-2-9B-OSS
- Variante UNCENSORED-heretic: https://huggingface.co/spale04/Qwopus-JOSIE-Qwen3.5-9B-UNCENSORED-heretic
- Sitio web del autor: https://spaleai.com
- Perfil en X: https://x.com/spaleon_x
- GitHub del autor: https://github.com/spixyy7
- Discord: https://discord.gg/udthV8ynMu

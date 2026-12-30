# VixoStudio/WinLLM-Spark-2.1-GGUF

## Resumen

WinLLM Spark 2.1 es un modelo de lenguaje compacto de 1.720.574.976 parámetros publicado por VixoStudio, orientado al asistente WinAi para Android. Es un ajuste fino mediante QLoRA 4-bit de la base `huihui-ai/Huihui-Qwen3-1.7B-abliterated-v2` (derivada de Qwen3-1.7B), con el objetivo de mejorar la resolución de problemas matemáticos, la escritura de fórmulas en LaTeX y la explicación paso a paso.

El modelo se distribuye únicamente como cuantización GGUF Q4_K_M (1,1 GB), con ventana de contexto declarada de entre 2048 y 4096 tokens y plantilla ChatML, lo que lo hace desplegable en llama.cpp, llama-server y Ollama en dispositivos con muy poca memoria. Su relevancia radica en el tamaño reducido: cabe en móvil o en equipos sin GPU dedicada.

La licencia es Apache-2.0, heredada de la base, y los idiomas declarados son ruso e inglés, sin soporte declarado de castellano.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3, ajuste fino con LoRA) |
| Parametros totales | 1.720.574.976 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2048–4096 tokens |
| Tipos de cuantizacion | Q4_K_M (única publicada) |
| Idiomas soportados | ruso (ru), inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF |

| Parametro adicional | Valor |
|---|---|
| Repositorio | VixoStudio/WinLLM-Spark-2.1-GGUF |
| Tamaño del repo | 1,1 GB |
| Archivo | `WinLLM-Spark-2.1-Q4_K_M.gguf`, 1.107.410.720 bytes |
| SHA-256 | `ff12dc0fd8e36d7430261239c9a376a0413872e9bdbc46488cf3716cbc21f6ab` |
| Plantilla de chat | ChatML |
| Modelo base | huihui-ai/Huihui-Qwen3-1.7B-abliterated-v2 |
| Descargas / likes | 0 / 0 |

## Arquitectura y entrenamiento

La arquitectura subyacente es un transformer Qwen3 de 1,7B parámetros en versión "abliterated" (variante sin censura publicada por huihui-ai). Sobre esa base se aplicó un ajuste fino con QLoRA 4-bit NF4 con cuantización doble, entrenando exclusivamente el adaptador LoRA: rango r=16, alpha=32, optimizador con lr 0,0001 y planificador cosine.

El conjunto de entrenamiento consta de 3300 ejemplos con soluciones paso a paso, complementado con 900 ejemplos de diálogo general; se reservaron 96 ejemplos para validación. El entrenamiento se realizó durante 180 pasos (0,873 épocas), con longitud de secuencia 512, batch 2 y acumulación de gradientes de 8. Los resultados fueeron train_loss 0,9175 y eval_loss 0,7211, en 1261,1 segundos y con un pico de VRAM de 4,57 GiB. El adaptador se fusionó con la base, se convirtió a GGUF y se cuantizó a Q4_K_M. El autor no documenta el proceso de alineamiento (RLHF o DPO) de la base.

## Capacidades

- Generación de texto conversacional con instrucciones, en formato ChatML.
- Resolución de problemas matemáticos escolares: ecuaciones lineales y cuadráticas, fracciones, porcentajes, probabilidad, geometría (teorema de Pitágoras, ángulos, perímetro y áreas).
- Escritura de fórmulas en LaTeX y explicación de los pasos intermedios.
- Simplificación de expresiones algebraicas.
- Diálogo general, incluyendo explicaciones de conceptos básicos.
- Idiomas: ruso e inglés. No se declara soporte de castellano.
- Uso totalmente offline en la aplicación de escritorio/móvil WinAi.
- Tool calling, capacidades de agente, visión, audio y modo de razonamiento explícito: no disponibles en la documentación del modelo.

## Casos de uso

- Tutoría matemática offline en móvil: el modelo respondió correctamente 11 de 11 tareas de una prueba interna de validación y genera los pasos con una ventana de 2048–4096 tokens, suficiente para el área de problemas escolares típicos.
- Asistente integrado en la app WinAi: el autor lo empaqueta con un prompt de sistema propio y un límite adaptativo de tokens para ejecución local en Android.
- Generación de fórmulas LaTeX: útil en editores de documentos o aplicaciones de educación que necesiten convertir ejercicios en notación LaTeX sin enviar datos a la nube.
- Explicación de conceptos en ruso para usuarios de habla rusa: el ajuste se hizo con ejemplos en ruso, de modo que la generación en ese idioma es la vía esperada de uso.
- Prototipos de agentes locales con llama-server: el modelo expone una API HTTP compatible con llama.cpp (`llama-server --jinja`), lo que permite integrarlo en scripts simples sin recursos externos.
- Entornos de baja memoria: con 1,1 GB de peso cuantizado, es apto para dispositivos sin GPU o con GPU de gama muy baja, como mini-PC o Raspberry Pi de gama alta.

## Benchmarks y rendimiento

El autor publica una prueba propia de 11 tareas académicas con resultado de 11/11 aciertos, pero no son benchmarks estandarizados. Datos disponibles:

| Prueba (según el autor) | Resultado |
|---|---|
| Conjunto de validación propio, 11 tareas | 11/11 correctas |
| eval_loss (ajuste fino QLoRA) | 0,7211 |
| train_loss | 0,9175 |

No se han publicado resultados de benchmarks en la informacion disponible para MMLU, HumanEval, GSM8K ni pruebas comparables.

## Requisitos de hardware

- VRAM para inferencia con Q4_K_M: aproximadamente 1,1 GB de pesos más el margen de contexto; con 2048–4096 tokens de contexto, el pico de un servidor llama.cpp se sitúa en torno a 1,5–2 GB.
- El propio ajuste QLoRA alcanzó un pico de 4,57 GiB de VRAM, pero el archivo publicado solo requiere una fracción de eso para inferencia.
- Cabe en GPU de consumo ampliamente: RTX 2060 6 GB, RTX 3050, RTX 4060, GTX 1660 de 4 GB en adelante; también en equipos integrados y móviles con memoria compartida.
- Despliegue: llama.cpp (`llama-cli`), `llama-server` y Ollama. Se recomienda `--jinja` para aplicar la plantilla ChatML.
- Latencia y throughput: no disponibles. El autor no publica mediciones.
- Repositorio compatible con `endpoints_compatible`, según los tags del Hub.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Distribucion | Notas |
|---|---|---|---|---|---|
| WinLLM-Spark-2.1 (este) | 1,7B | 2048–4096 | Apache-2.0 | GGUF Q4_K_M | Especializado en matemáticas paso a paso, ru/en |
| Huihui-Qwen3-1.7B-abliterated-v2 (base) | 1,7B | no disponible en la información | Apache-2.0 | safetensors (sucesores GGUF aparte) | Base sin ajuste específico; variante abliterated |
| Qwen3-1.7B original | 1,7B | no disponible en la información | Apache-2.0 | safetensors, GGUF | Modelo original con censura estándar |
| Otros asistentes matemáticos de 1,7B | no disponible | no disponible | no disponible | no disponible | No hay datos comparables en la información aportada |

No se dispone de resultados de benchmark comparables con alternativas de la misma categoría.

## Limitaciones y advertencias

- El modelo está ajustado con 3300 ejemplos matemáticos y 900 de diálogo; el dominio de conocimiento fuera de ese alcance puede degradarse respecto a la base.
- Riesgo de alucinación alto en preguntas factuales o de cultura general: es un modelo de 1,7B con ajuste mínimo.
- Idiomas: solo ruso e inglés declarados. El castellano no está soportado y los resultados serán poco fiables.
- La base es "abliterated", es decir, publicada sin mecanismos de rechazo; puede generar contenido sensible o inapropiado, por lo que se requiere filtrado y moderación en productos públicos.
- La ventana de 2048–4096 tokens limita tareas de contexto largo, resúmenes extensos y agentes con memoria amplia.
- Herramientas de evaluación: los 11/11 se han medido en una prueba propia del autor, no en un benchmark público; no hay garantía de generalización.
- Licencia Apache-2.0: uso comercial permitido, con atribución a VixoStudio y a los autores de la base.
- El repo tiene 0 descargas y 0 likes, y su fecha de publicación es reciente; carece de validación externa.

## Enlaces

- Repo Hugging Face: https://huggingface.co/VixoStudio/WinLLM-Spark-2.1-GGUF
- Modelo base: https://huggingface.co/huihui-ai/Huihui-Qwen3-1.7B-abliterated-v2
- Repositorio de llama.cpp (formato GGUF y `llama-server`): no disponible como enlace en la búsqueda; se referencia por nombre.
- Paper o blog del autor: no disponible.
- Demos: no disponibles.

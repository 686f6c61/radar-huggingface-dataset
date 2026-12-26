# nokeepai/Inkling-2-Mini-Prime-GGUF

## Resumen

Inkling-2-Mini-Prime-GGUF es la versión cuantizada en formato GGUF de Inkling-2-Mini-Prime, un modelo multimodal de razonamiento (entrada de texto e imagen, salida de texto) desarrollado por nokeepai como reemplazo directo de Inkling 2 Mini, el modelo de razonamiento con pesos abiertos de Thinking Machines Lab. Prime añade un paso de entrenamiento adicional sobre el modelo original, el llamado "Prime add-on", un adaptador LoRA entrenado únicamente con tareas inofensivas para reducir el tiempo de "pensamiento" y hacer que el modelo responda de forma más decisiva, escribiendo código en lugar de solo describirlo durante sesiones de depuración multi-paso.

La versión 1.1, publicada el 30 de noviembre de 2026, refina ese adaptador con 20 pasos adicionales orientados a reducir bucles de repetición (tanto en el bloque de razonamiento como en llamadas repetidas a herramientas con los mismos argumentos). Según la model card, la tasa de bucles en prompts no vistos a temperatura 0.6 pasa del 1,6 % [0,8-2,9] en v1.0 al 0,8 % [0,3-1,8] en v1.1.

El modelo tiene 26.070.385.152 parámetros (unos 26,1 mil millones) según los metadatos del Hub, con licencia Apache 2.0 y un peso de repositorio de 499,1 GB repartido entre cuantizaciones que van de BF16 (52,23 GB) a IQ2_M (11,16 GB), más dos ficheros de proyector de visión (mmproj). Es relevante para desarrolladores que quieran ejecutar localmente un modelo de razonamiento multimodal de ~26 B en `llama.cpp`, LM Studio u Ollama con opciones de cuantización adecuadas a VRAM de consumo.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (modelo de lenguaje + proyector de visión); detalles internos de la arquitectura no disponibles |
| Parámetros totales | 26.070.385.152 (26,1 B) según metadatos del Hub |
| Parámetros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | BF16, Q8_0, Q6_K, Q5_K_M, Q4_K_M, IQ3_M, IQ2_M (GGUF) |
| Idiomas soportados | No disponibles (la model card no declara lista de idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); incluye `mmproj` separado para visión (Q8_0 y BF16) |

Tamaños de fichero declarados en la model card (v1.1):

| Fichero | Tamaño | VRAM objetivo según el autor |
|---|---|---|
| `Inkling-2-Mini-Prime-v1.1-BF16.gguf` | 52,23 GB | Referencia para crear cuantizaciones; demasiado grande para la mayoría de equipos |
| `Inkling-2-Mini-Prime-v1.1-Q8_0.gguf` | 27,82 GB | 32 GB+ de VRAM o abundante RAM de sistema |
| `Inkling-2-Mini-Prime-v1.1-Q6_K.gguf` | 23,64 GB | 24-32 GB de VRAM |
| `Inkling-2-Mini-Prime-v1.1-Q5_K_M.gguf` | 20,14 GB | 24-32 GB de VRAM |
| `Inkling-2-Mini-Prime-v1.1-Q4_K_M.gguf` | 17,78 GB | 16-24 GB de VRAM (recomendada para la mayoría) |
| `Inkling-2-Mini-Prime-v1.1-IQ3_M.gguf` | 13,26 GB | 12-16 GB de VRAM; pérdida notable |
| `Inkling-2-Mini-Prime-v1.1-IQ2_M.gguf` | 11,16 GB | Menos de 12 GB de VRAM; con pérdida |
| `mmproj-Inkling-2-Mini-Q8_0.gguf` | No disponible | Proyector de visión cuantizado (recomendado) |
| `mmproj-Inkling-2-Mini-BF16.gguf` | No disponible | Proyector de visión sin cuantizar |

## Arquitectura y entrenamiento

La model card describe Inkling 2 Mini (modelo base) como un modelo de razonamiento de pesos abiertos que acepta texto e imágenes y "piensa" en privado antes de responder; la etiqueta `pipeline_tag` es `image-text-to-text`. La lectura de imágenes se realiza mediante un componente separado, el proyector de visión o `mmproj`, que transforma la imagen en una representación legible por el modelo de lenguaje y que `llama.cpp` guarda en un fichero independiente. La cuantización GGUF afecta a los pesos del modelo de lenguaje, no al proyector: el adaptador Prime no modificó el proyector, por lo que los ficheros `mmproj` son los originales del modelo base.

Sobre el modelo original, nokeepai aplica el "Prime add-on": un conjunto pequeño de cambios de pesos (un adaptador LoRA) entrenado solo con tareas inofensivas para acortar el razonamiento y aumentar la decisión. En v1.1 el adaptador se entrenó 20 pasos adicionales específicamente contra bucles; el autor indica que los bucles provienen del modelo y no de los ficheros GGUF. No se han publicado en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO. Tampoco se confirma explícitamente el uso de etiquetas think, aunque la model card menciona que el modelo "piensa" antes de responder.

## Capacidades

- Generación de texto y razonamiento en modo "thinking": piensa antes de responder, con menor tendencia a sobrepensar que el original.
- Entrada multimodal de imagen y texto (image-text-to-text) mediante el proyector `mmproj`.
- Generación de código: en depuración multi-paso el autor afirma que escribe código en lugar de solo hablar de él.
- Soporte conversacional multi-turno, orientado a agentes y sesiones largas.
- Uso de herramientas compatible con el ecosistema `llama.cpp`; la model card menciona llamadas a herramientas (tool calling) y bucles de repetición de llamadas con los mismos argumentos como problema atacado en v1.1.
- Compatible con endpoints (etiqueta `endpoints_compatible` en el Hub).
- Multilingüismo: no se declara lista de idiomas en la información disponible.
- No es un modelo sin censura: el autor indica que rechaza solicitudes aproximadamente con la misma frecuencia que el original y que v1.1 es algo más cauteloso que v1.0 en peticiones sensibles.

## Casos de uso

- Depuración de código en local: el modelo escribe y propone código durante sesiones de depuración multi-paso, con la ventaja de que el Prime add-on reduce las repeticiones y los bucles de razonamiento que alargaban las sesiones con v1.0.
- Agentes autónomos con uso de herramientas: la reducción de bucles en llamadas repetidas con los mismos argumentos (1,6 % → 0,8 % en v1.1) lo hace más fiable en bucles de agente donde un bucle infinito agota la ventana de contexto o los créditos.
- Asistentes conversacionales multi-turno en escritorio: al distribuirse en GGUF puede ejecutarse con LM Studio, Ollama o `llama.cpp` sin depender de API externa, algo relevante para entornos con datos sensibles que no pueden salir de la máquina.
- Análisis de capturas y diagramas con texto: el proyector `mmproj` permite enviar imágenes junto a una pregunta textual, por ejemplo para explicar una captura de error o extraer información de una figura técnica.
- Automatización de tareas sobre documentos escaneados combinando visión y razonamiento: extracción y resumen de contenido de imágenes con modelos de 26 B que caben en una GPU de 24 GB en Q4_K_M.
- Prototipado de agentes en un equipo de I+D con presupuesto de hardware limitado: Q4_K_M (17,78 GB) permite trabajar en una RTX 4090 o una GPU de 24 GB, y las variantes IQ2/IQ3 permiten probar en GPU de 12-16 GB aceptando la pérdida de calidad.
- Evaluación comparativa de métodos de reducción de razonamiento: Prime es un caso práctico de adaptador LoRA sobre un modelo abierto para estudiar trade-offs entre latencia de pensamiento, tasa de bucles y calidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El único dato cuantitativo de rendimiento es la tasa de bucles de la model card: 1,6 % [0,8-2,9] en v1.0 frente a 0,8 % [0,3-1,8] en v1.1, medida en prompts retenidos no usados en entrenamiento a temperatura 0,6 sobre los pesos en precisión completa (diferencia pareada de -0,8 puntos [-1,9, +0,2]).

## Requisitos de hardware

- VRAM estimada: aproximadamente el tamaño del fichero GGUF más unos pocos GB para la conversación, según la model card.
- BF16 (52,23 GB): solo para crear cuantizaciones propias; no cabe en equipos de consumo.
- Q8_0 (27,82 GB): 32 GB o más de VRAM, o RAM de sistema abundante con descarga parcial.
- Q6_K (23,64 GB) y Q5_K_M (20,14 GB): 24-32 GB de VRAM (por ejemplo A6000, RTX 3090/4090 con offload parcial o GPU de 32 GB).
- Q4_K_M (17,78 GB): opción recomendada para la mayoría; encaja en GPU de 16-24 GB como RTX 4080/4090, RTX 3090 o A5000.
- IQ3_M (13,26 GB): GPU de 12-16 GB; el autor advierte de pérdida notable.
- IQ2_M (11,16 GB): GPU de menos de 12 GB; con pérdida de calidad.
- GPU de datacenter como A100 40/80 GB o H100: no se mencionan explícitamente, pero los tamaños Q8_0 y BF16 son compatibles con esas VRAM.
- Despliegue: `llama.cpp` (requisito indicado por el autor), LM Studio y Ollama; para imágenes hay que cargar además el fichero `mmproj` correspondiente (recomendado `mmproj-Inkling-2-Mini-Q8_0.gguf`).
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Modalidades | Licencia | Distribución |
|---|---|---|---|---|---|
| Inkling-2-Mini-Prime v1.1 (GGUF) | 26,1 B | No disponible | Texto + imagen | Apache 2.0 | GGUF en Hugging Face; ejecución local |
| Inkling 2 Mini (base, Thinking Machines Lab) | No disponible en la información | No disponible | Texto + imagen | No disponible en la información | Pesos abiertos en `thinkingmachines/Inkling-2-Mini` |
| Inkling-2-Mini-Unbound (nokeepai) | No disponible en la información | No disponible | Texto + imagen | No disponible en la información | Variante sin censura con el mismo Prime add-on |

No se proporcionan datos de otros modelos comparables de 26 B con los que contrastar contexto, rendimiento o licencia; el autor sitúa Prime como reemplazo directo del base de Thinking Machines Lab y diferencia su variante sin censura (Unbound).

## Limitaciones y advertencias

- Rechazo de solicitudes: el autor indica explícitamente que el modelo no es "uncensored" y que rechaza aproximadamente con la misma frecuencia que el original; v1.1 es algo más cauteloso en peticiones sensibles que v1.0. Para un modelo sin censura remite a `nokeepai/Inkling-2-Mini-Unbound`.
- Bucles de razonamiento: siguen apareciendo, aunque con menor frecuencia (0,8 % de los prompts retenidos en v1.1). La medición se hizo sobre pesos en precisión completa y a temperatura 0,6; otras temperaturas o cuantizaciones agresivas pueden degradar el comportamiento.
- Cuantizaciones agresivas: IQ3_M e IQ2_M se describen como lossy, la primera con pérdida notable; el autor recomienda Q4_K_M como compromiso.
- Contexto y lista de idiomas: no se han publicado en la información disponible, por lo que no se puede garantizar un rendimiento multilingüe concreto ni una ventana de contexto determinada.
- Visión: requiere cargar un fichero `mmproj` adicional; el adaptador Prime no modificó el proyector de visión, así que cualquier mejora en lectura de imágenes depende del modelo base.
- Licencia: Apache 2.0, sin restricciones de uso comercial conocidas, pero conviene comprobar las condiciones del modelo base original si se redistribuye.
- Ficheros v1.0: han sido movidos a la etiqueta `v1.0`; las aplicaciones que filtren por nombre sin versión no verán los ficheros al día salvo que apunten a la rama `main` con los nombres `Inkling-2-Mini-Prime-v1.1-<TYPE>.gguf`.
- Ausencia de benchmarks públicos: no hay resultados comparativos de MMLU, HumanEval o similares en la información proporcionada, por lo que la evaluación de calidad en producción debe hacerse con sets propios.

## Enlaces

- Hugging Face (GGUF): https://huggingface.co/nokeepai/Inkling-2-Mini-Prime-GGUF
- Modelo base Prime v1.1: https://huggingface.co/nokeepai/Inkling-2-Mini-Prime
- Modelo original (Thinking Machines Lab): https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Variante sin censura: https://huggingface.co/nokeepai/Inkling-2-Mini-Unbound
- Ficheros v1.0 (tag): https://huggingface.co/nokeepai/Inkling-2-Mini-Prime-GGUF/tree/v1.0
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- Web de nokeep: https://nokeep.ai
- API de nokeep: https://nokeep.ai/api
- X de nokeepai: https://x.com/nokeepai
- X de nikshepsvn: https://x.com/nikshepsvn
- X de mad3man0: https://x.com/mad3man0
- Discord de la comunidad: https://discord.gg/DPyCnbFE6b
- Gráfico de tasas de bucles: https://huggingface.co/nokeepai/Inkling-2-Mini-Prime/resolve/main/charts/loops_prime_v31.png
- Gráfico de cabecera: https://huggingface.co/nokeepai/Inkling-2-Mini-Prime/resolve/main/charts/banner_prime_v31.png

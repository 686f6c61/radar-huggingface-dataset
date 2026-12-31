# netprojects/Qwen3.8-27B-hermes-adapted-MLX-3bit

## Resumen

`netprojects/Qwen3.8-27B-hermes-adapted-MLX-3bit` es una cuantización de 3 bits en formato MLX del modelo `harness-hub/Qwen3.8-27B-hermes-adapted`, un Qwen3.8-27B de 27.000 millones de parámetros al que se le ha aplicado un adaptador LoRA entrenado con aprendizaje por refuerzo (AsyncGRPO en TRL) para funcionar como cerebro de Hermes Agent en tareas de ingeniería de software y terminal. El modelo base combina el checkpoint de Qwen con el adaptador fusionado (revisión `09fb741` sobre `3756181`), y esta conversión incluye el codificador de visión y la capa MTP de Qwen, por lo que el pipeline es `image-text-to-text`.

La relevancia de esta ficha concreta es de despliegue: es la variante de 3 bits pensada para Macs de 24 GB de memoria unificada, con un peso de 13,8 GB y un pico de memoria de 14,6 GB con un prompt de 8.000 tokens. El autor publica una matriz completa de cuantizaciones (2,5, 3, 4, 6, 8 bits y bf16) junto con métricas de fidelidad frente a bf16, lo que permite elegir el compromiso tamaño/fidelidad con datos medidos. El autor advierte de que existe una versión posterior mejor (LayerFit-MLX-3bit, 13,1 GB) y que este build se mantiene solo por compatibilidad con instalaciones existentes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso de la familia Qwen3.8 (tag `qwen3_5`), con codificador de visión y capa MTP (multi-token prediction) incluidos en la conversión |
| Parametros totales | 27.000 millones (según el nombre del modelo base; recuento no verificado) |
| Parametros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 3 bits mayoritario (afín, grupo 64); capas sensibles (`v_proj`, `down_proj`, primeras y últimas ocho capas y cada tercera capa intermedia) y embeddings/salida en 4 bits; ~3,91 bits por peso de media |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors en formato MLX (librería `mlx`); existe también una colección GGUF del mismo autor |

## Arquitectura y entrenamiento

El modelo es un transformer denso de Qwen3.8-27B sobre el que `harness-hub` entrenó un LoRA (rango 32, alpha 64) mediante aprendizaje por refuerzo con AsyncGRPO en TRL, con checkpoint en el paso 160 de los 1.000 planificados. El objetivo del adaptador es que el modelo opere como backend de Hermes Agent (NousResearch) en tareas de ingeniería de software y de terminal. La conversión a MLX se realizó con `mlx-vlm` e incluye el codificador de visión y la capa MTP de Qwen, de ahí que el pipeline declarado sea `image-text-to-text`.

La cuantización aplica 3 bits a la mayoría de capas lineales con cuantización afín de grupo 64, pero conserva en 4 bits los embeddings de tokens, la capa de salida y las proyecciones `v_proj` y `down_proj` de las primeras y últimas ocho capas y de cada tercera capa intermedia, lo que da una media de ~3,91 bits por peso y un tamaño de 13,8 GB. El autor no documenta en esta ficha el número de tokens de entrenamiento ni la composición del dataset del adaptador; remite a la model card original del adaptador para el método, los datos y los resultados completos.

## Capacidades

- Generación de texto conversacional y razonamiento, con soporte de modo "thinking" mediante etiquetas think (el adaptador se entrenó y evaluó con thinking desactivado, por lo que el autor recomienda mantenerlo apagado).
- Capacidades de visión: el pipeline es `image-text-to-text` y la conversión incluye el codificador de visión de Qwen.
- Agentes de programación: entrenado específicamente para tareas de ingeniería de software y de terminal dentro de Hermes Agent.
- Ejecución de tareas multi-paso con uso de herramientas, orientada a bucles de agente con muchas iteraciones.
- Eficiencia de tokens en modo agente: según los resultados publicados, usa menos del 40 % de los turnos del modelo base en las tareas que ambos resuelven y aproximadamente 2 veces menos tokens generados.
- Capacidades multilingües: no disponible.

## Casos de uso

- Agente de programación autónomo en local: servir el modelo con `mlx_lm.server` en modo compatible con la API de OpenAI y conectarlo a Hermes Agent para resolver tareas de terminal y edición de código en una Mac de 24 GB, aprovechando que el adaptador se entrenó exactamente para ese bucle.
- Asistente de refactorización y corrección de errores en repositorios: el adaptador mejora SWE-bench Pro (hard 51) de 29,4 % a 43,1 % frente al base, lo que lo hace adecuado para tareas de parcheo de código con contexto de repositorio.
- Automatización de operaciones de terminal: Terminal-Bench 2.1 sube de 44,7 % a 58,8 % frente al base, por lo que el modelo puede encadenar comandos y verificar resultados en shells locales.
- Pipelines de CI en estaciones de trabajo Apple Silicon: al caber en 24 GB con 14,6 GB de pico para prompts de 8.000 tokens, permite ejecutar comprobaciones asistidas por modelo sin GPU dedicada ni servicios en la nube.
- Análisis de capturas y diagramas técnicos: al incluir el codificador de visión, puede recibir imágenes junto con texto, por ejemplo capturas de errores o diagramas de arquitectura, en un flujo de depuración.
- Evaluación y prototipado de agentes con presupuesto de memoria reducido: útil para comparar variantes de cuantización (2,5 a 8 bits) con métricas de fidelidad publicadas (KL frente a bf16, coincidencia de siguiente token) antes de fijar un despliegue.
- Sustitución de un modelo base en producción con menos tokens: el adaptador iguala al modelo base con thinking en esfuerzo máximo (xhigh) usando 3,5 a 4,4 veces menos tokens, lo que reduce coste por tarea en flujos agénticos.

## Benchmarks y rendimiento

Resultados publicados por el autor del adaptador, bajo Hermes Agent y con thinking desactivado:

| Benchmark | Modelo base | Adaptador Hermes | Mejora |
|---|---|---|---|
| SWE-bench Pro (hard 51) | 29,4 % | 43,1 % | +13,7 puntos |
| Terminal-Bench 2.1 | 44,7 % | 58,8 % | +14,1 puntos |

Fidelidad de esta cuantización frente a bf16 (datos del autor):

| Metrica | Valor |
|---|---|
| Tamano del repo | 13,8 GB |
| Coincidencia de siguiente token con bf16 | 91,7 % |
| KL frente a bf16 | 0,0824 |
| GSM8K (50 preguntas) | 45/50 |
| Pico de memoria con prompt de 8K tokens | 14,6 GB |
| Memoria de Mac sugerida | 24 GB o más |

Comparación entre builds del mismo autor (mismo modelo, distinta cuantización):

| Build | Tamano | Coincidencia con bf16 | KL vs bf16 | GSM8K (50) | Pico 8K | Mac sugerida |
|---|---|---|---|---|---|---|
| MLX-6bit (recomendado) | 23,1 GB | 98,5 % | 0,0015 | 46/50 | 23,4 GB | 36 GB+ |
| MLX-8bit | 30,0 GB | 99,2 % | 0,0004 | 45/50 | 29,7 GB | 48 GB+ |
| MLX-4bit | 16,3 GB | 96,1 % | 0,0192 | 43/50 | 17,1 GB | 32 GB+ |
| MLX-3bit (este build) | 13,8 GB | 91,7 % | 0,0824 | 45/50 | 14,6 GB | 24 GB+ |
| MLX-2.5bit | 11,8 GB | 85,4 % | 0,2461 | 44/50 | 13,8 GB | 24 GB+ |
| MLX-bf16 | 55,6 GB | referencia | referencia | 45/50 | 53,4 GB | 96 GB+ |

## Requisitos de hardware

- VRAM o memoria unificada estimada: 13,8 GB de pesos; 14,6 GB de pico con prompt de 8.000 tokens; el autor recomienda Macs de 24 GB o más.
- GPU recomendadas: Apple Silicon exclusivamente para este build (MLX); el autor ofrece una colección GGUF paralela para llama.cpp, Ollama y LM Studio en el mismo hardware.
- Cabe en GPU de consumo: sí, en Macs de 24 GB (3-bit y 2,5-bit); para 16 GB existe la variante 2,5-bit de 11,5 GB o el GGUF IQ2_M de 10,5 GB, marcados como configuración "stretch".
- Opciones de despliegue: `mlx-lm` (servidor compatible con OpenAI), `mlx-vlm` para el modo imagen-texto, LM Studio con backend MLX; el autor publica también GGUF para llama.cpp y Ollama.
- Latencia y throughput: no disponible.
- Nota de despliegue: el autor indica servir con `mlx_lm.server --chat-template-args '{"enable_thinking": false}'` y `mlx-lm>=0.32.2`, porque el adaptador se entrenó con thinking desactivado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este build (Qwen3.8-27B-hermes-adapted MLX 3-bit) | 27.000 M | no disponible | SWE-bench Pro 43,1 %; Terminal-Bench 2.1 58,8 %; GSM8K 45/50 | Apache 2.0 | Hugging Face, MLX |
| Qwen3.8-27B-hermes-adapted MLX 6-bit | 27.000 M | no disponible | 98,5 % coincidencia con bf16; GSM8K 46/50 | Apache 2.0 | Hugging Face, MLX, 23,1 GB |
| Qwen3.8-27B-hermes-adapted MLX LayerFit 3-bit | 27.000 M | no disponible | 13,1 GB, más cercano al original según el autor | Apache 2.0 | Hugging Face, MLX |
| Qwen3.8-27B (base) | 27.000 M | no disponible | SWE-bench Pro 29,4 %; Terminal-Bench 2.1 44,7 % | no disponible | Hugging Face |

## Limitaciones y advertencias

- Build superado: el propio autor indica que existe `Qwen3.8-27B-hermes-adapted-LayerFit-MLX-3bit` (13,1 GB y más fiel al original) y que este build se mantiene solo para instalaciones existentes.
- Fidelidad reducida: con 3 bits, la coincidencia de siguiente token con bf16 baja al 91,7 % y la divergencia KL sube a 0,0824, frente al 0,0015 del build de 6 bits. Para tareas sensibles a errores de precisión conviene valorar 4, 6 u 8 bits.
- Modo thinking: el adaptador se entrenó y evaluó con thinking desactivado; activarlo puede degradar el comportamiento agéntico para el que fue ajustado.
- Sesgos conocidos: no disponible en la información proporcionada.
- Riesgo de alucinación: no se documentan tasas; en tareas de código y terminal un error de razonamiento puede traducirse en comandos destructivos, por lo que conviene ejecutar con permisos acotados.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el autor no detalla condiciones adicionales del adaptador ni del modelo base en esta ficha.
- Idiomas: no se documenta la cobertura lingüística.
- Contexto: la longitud máxima de contexto no está indicada; los datos de memoria solo cubren prompts de 8.000 tokens.
- Plataforma: el build es MLX y está orientado a Apple Silicon; para GPU NVIDIA o CPU hay que usar la colección GGUF del mismo autor.
- Alcance del recuento de parámetros: el tamaño de 27.000 millones proviene del nombre del modelo y el propio repositorio advierte de que el recuento no está verificado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/netprojects/Qwen3.8-27B-hermes-adapted-MLX-3bit
- Modelo base del adaptador: https://huggingface.co/harness-hub/Qwen3.8-27B-hermes-adapted
- Modelo Qwen original: https://huggingface.co/Qwen/Qwen3.8-27B
- Build recomendado de 6 bits: https://huggingface.co/netprojects/Qwen3.8-27B-hermes-adapted-MLX-6bit
- Build de 8 bits: https://huggingface.co/netprojects/Qwen3.8-27B-hermes-adapted-MLX-8bit
- Build de 4 bits: https://huggingface.co/netprojects/Qwen3.8-27B-hermes-adapted-MLX-4bit
- Build de 2,5 bits: https://huggingface.co/netprojects/Qwen3.8-27B-hermes-adapted-MLX-2.5bit
- Build bf16: https://huggingface.co/netprojects/Qwen3.8-27B-hermes-adapted-MLX-bf16
- Adaptador LoRA para mlx-lm: https://huggingface.co/netprojects/Qwen3.8-27B-hermes-adapted-MLX-adapter
- Build LayerFit 3-bit (sucesor recomendado): https://huggingface.co/netprojects/Qwen3.8-27B-hermes-adapted-LayerFit-MLX-3bit
- Build LayerFit 4-bit: https://huggingface.co/netprojects/Qwen3.8-27B-hermes-adapted-LayerFit-MLX-4bit
- Build LayerFit 2,5-bit: https://huggingface.co/netprojects/Qwen3.8-27B-hermes-adapted-LayerFit-MLX-2.5bit
- Colección GGUF del autor: https://huggingface.co/netprojects/Qwen3.8-27B-hermes-adapted-GGUF
- Hermes Agent: https://github.com/NousResearch/hermes-agent
- Perfil del autor: https://huggingface.co/netprojects

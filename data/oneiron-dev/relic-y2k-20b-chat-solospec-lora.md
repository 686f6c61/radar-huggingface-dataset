# oneiron-dev/Relic-Y2K-20B-Chat-SoloSpec-LoRA

## Resumen
`Relic-Y2K-20B-Chat-SoloSpec-LoRA` es un adaptador LoRA de 443,8 MiB desarrollado por oneiron-dev que acelera la decodificación del modelo base `GeneralReasoning/Relic-Y2K-20B-Chat` (20.000 millones de parámetros, familia Qwen3) mediante decodificación especulativa con la técnica SoloSpec. El adaptador actúa como drafter: el modelo base genera varios tokens candidatos con el adaptador activado y, en una sola pasada, verifica los aceptados con el adaptador desactivado, sin necesidad de cargar un segundo modelo borrador.

La relevancia radica en que consigue una mejora de 1,74x en extremo a extremo (de 80,25 a 139,99 tok/s) con un pico de memoria de 14.789 MiB en una única RTX 4090, manteniendo correspondencia exacta token a token con la decodificación simple en 37.184 pasos. Sin embargo, es una solución muy restringida: solo greedy decoding, un único usuario, contexto corto y hardware RTX 4090 con un runner propio, porque en diciembre de 2026 ni llama.cpp, vLLM, SGLang ni mlx-lm soportaban nativamente esta disposición.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre el modelo base Relic-Y2K-20B-Chat, familia Qwen3; decodificación especulativa SoloSpec con el adaptador como drafter |
| Parametros totales | No disponible para el adaptador (443,8 MiB en F32); el modelo base tiene 20B según su nombre |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible (el autor indica que no es adecuado para contextos largos) |
| Tipos de cuantizacion | No disponible (el adaptador se distribuye en F32; la cuantización de los pesos base no está detallada) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptador LoRA PEFT); el runner `infer.py` usa PyTorch, Triton y safetensors |

## Arquitectura y entrenamiento
El adaptador se acopla al modelo base `GeneralReasoning/Relic-Y2K-20B-Chat` en la revisión `1a4170aab71bb16ebc1455c1d95ab3f3d8293e44`, y el autor advierte explícitamente que no funciona sobre otras revisiones ni debe fusionarse con los pesos base, ya que las filas de verificación deben ejecutarse con el adaptador desactivado. La técnica SoloSpec (arXiv:2604.04921) se basa en activar el LoRA durante las filas de borrador y desactivarlo durante la verificación, consiguiendo el efecto de un modelo drafter sin instanciar un segundo modelo completo.

No se dispone de detalles sobre el entrenamiento del adaptador: número de tokens, composición del dataset, uso de RLHF o DPO, ni hiperparámetros. La evaluación se realizó sobre un panel retenido de 581 prompts (541 de IFEval, 20 de HumanEval y 20 de GSM8K), en modo greedy, con el razonamiento desactivado y hasta 64 tokens nuevos, en una NVIDIA RTX 4090 de 24 GB (SM 89, Linux, CUDA 12.8) con Python 3.12, PyTorch 2.11.0, Triton 3.6.0 y Transformers 5.18.0.

## Capacidades
- Aceleración de la decodificación del modelo base Relic-Y2K-20B-Chat en modo greedy para un único usuario.
- Decodificación especulativa con el propio adaptador como borrador, sin segundo modelo.
- Correspondencia exacta con la decodificación simple: 0 diferencias de tokens en 37.184 pasos de decodificación sobre 581 prompts.
- Aceptación media de 2,0106 tokens por ronda.
- Soporte de generación de texto en inglés (mismo idioma que declara la model card).
- No soporta muestreo no greedy, batching multiusuario, contextos largos ni entradas multimodales, según el propio autor.
- No soporta tool calling, agentes ni modo thinking (la evaluación se hizo con el razonamiento desactivado).
- Compatibilidad limitada a Linux, RTX 4090 y el runner propietario `infer.py`.

## Casos de uso
- Prototipado y evaluación del modelo base en investigación: permite medir el modelo Relic-Y2K-20B-Chat con una mejora de throughput de 1,74x en una RTX 4090, útil para investigar decodificación especulativa con LoRA en lugar de un drafter separado.
- Generación de código en un entorno de desarrollo local: con 149,48 tok/s en decodificación sobre los 20 prompts de HumanEval del panel, el modelo puede completar funciones cortas en un portátil con RTX 4090 con latencia baja.
- Razonamiento matemático de enunciados cortos: los 20 prompts de GSM8K del panel muestran que la decodificación especulativa no degrada el resultado en tareas de razonamiento corto (greedy, hasta 64 tokens).
- Seguimiento de instrucciones (IFEval) en tareas de formato: los 541 prompts de IFEval validan que la aceleración se mantiene en tareas de instrucción, adecuada para generar respuestas estructuradas en un asistente personal de un solo usuario.
- Benchmarking de infraestructura: sirve como referencia reproducible para medir el impacto de la decodificación especulativa SoloSpec frente a decodificación simple en un hardware concreto.
- Experimentación con atención y verificación conjunta: el diseño de activar el LoRA en filas de borrador y desactivarlo en verificación es un caso de estudio para quienes investigan mecanismos de draft/verificación sin modelo auxiliar.
- Aplicaciones interactivas de un solo usuario con prompts cortos: un chat local con respuestas de hasta 64 tokens donde importa el tiempo hasta el primer token y el throughput, siempre que se acepte la restricción hardware.

## Benchmarks y rendimiento

Todos los datos son declarados por el autor sobre un panel retenido de 581 prompts (541 IFEval, 20 HumanEval, 20 GSM8K), decodificación greedy, un usuario, razonamiento desactivado, hasta 64 tokens nuevos, RTX 4090 (SM 89, Linux, CUDA 12.8). La columna "verificado" indica si el resultado ha sido verificado de forma independiente según el model-index.

| Metrica | Con SoloSpec | Sin adaptador | Mejora | Verificado |
|---|---|---|---|---|
| Throughput extremo a extremo (tok/s) | 139,99 | 80,25 | 1,7445x | No |
| Throughput en decodificación (tok/s) | 149,48 | 82,71 | 1,8074x | No |
| Tokens aceptados por ronda | 2,0106 | - | - | No |
| Pico de memoria (MiB) | 14.789 | - | - | No |
| Diferencias de tokens en 37.184 pasos | 0 | - | - | No |

El autor no publica resultados de MMLU, HumanEval o GSM8K como tasa de acierto; solo métricas de velocidad sobre prompts de esas suites.

## Requisitos de hardware
- VRAM estimada: pico de 14.789 MiB en la configuración de referencia, incluyendo el adaptador F32 de 443,8 MiB, los pesos base, el estado KV y el runner.
- GPU probada: NVIDIA RTX 4090 de 24 GB (SM 89). El autor no garantiza funcionamiento en otras GPU.
- Cabe en GPU de consumo: sí, en RTX 4090 con las condiciones anteriores, aunque el autor advierte de que no está probado en otras tarjetas.
- Opciones de despliegue: no hay soporte nativo en llama.cpp, vLLM, SGLang ni mlx-lm a fecha 31 de diciembre de 2026; el repositorio incluye un runner temporal `infer.py` con PyTorch 2.11.0, Triton 3.6.0 y Transformers 5.18.0 sobre Linux, CUDA 12.8 y Python 3.12.
- Latencia y throughput: 139,99 tok/s extremo a extremo y 149,48 tok/s en decodificación, con 2,0106 tokens aceptados por ronda; 14789 MiB de pico.
- Requisitos de software: NVRTC de CUDA 12.8, `safetensors`, `tokenizers` y NumPy; el modelo base debe descargarse por separado en la revisión `1a4170aab71bb16ebc1455c1d95ab3f3d8293e44`.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento declarado | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Relic-Y2K-20B-Chat-SoloSpec-LoRA | Adaptador LoRA drafter para SoloSpec | 443,8 MiB de adaptador (base 20B) | No disponible | 139,99 tok/s extremo a extremo, 1,74x | Apache-2.0 | Hugging Face, runner propio |
| Relic-Y2K-20B-Chat (base) | Modelo de texto | 20B | No disponible | 80,25 tok/s extremo a extremo (referencia del panel) | No disponible | Hugging Face |
| Drafters estándar tipo EAGLE o Medusa | Cabeza/borrador especulativo | No disponible | No aplica | No disponible | Depende del proyecto | Disponible en varios repositorios |
| llama.cpp con draft model separado | Motor de inferencia con decodificación especulativa | Depende del draft | Depende del modelo base | No disponible | MIT | Disponible |

El autor no publica comparativas con otros adaptadores drafter ni con modelos de tamaño equivalente, por lo que los datos comparativos de terceros no están disponibles.

## Limitaciones y advertencias
- Solo apto para decodificación greedy, un único usuario y prompts de hasta 64 tokens nuevos; el autor recomienda descartar el adaptador para muestreo no greedy, batching multiusuario y contextos largos.
- No es compatible con entradas multimodales ni con hardware distinto de la RTX 4090.
- Está ligado a la revisión exacta `1a4170aab71bb16ebc1455c1d95ab3f3d8293e44` del modelo base; otras revisiones pueden romper la verificación.
- No debe fusionarse con los pesos base: las filas de verificación requieren el adaptador desactivado.
- Sin soporte en motores estándar (llama.cpp, vLLM, SGLang, mlx-lm); el runner `infer.py` es temporal y específico de RTX 4090.
- El rendimiento declarado no está verificado de forma independiente y proviene de un panel propio de 581 prompts.
- Solo inglés declarado; el modelo base y el adaptador pueden alucinacion en tareas abiertas, no evaluadas en los benchmarks publicados.
- La licencia Apache-2.0 permite uso comercial, pero el autor no documenta sesgos ni riesgos específicos.
- 0 descargas y 0 likes en Hugging Face en el momento de la consulta: proyecto recién publicado, sin validación comunitaria.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/oneiron-dev/Relic-Y2K-20B-Chat-SoloSpec-LoRA
- Modelo base: https://huggingface.co/GeneralReasoning/Relic-Y2K-20B-Chat
- Paper SoloSpec: https://arxiv.org/abs/2604.04921
- Metadatos JSON de la release: https://huggingface.co/oneiron-dev/Relic-Y2K-20B-Chat-SoloSpec-LoRA/resolve/main/oneiron-release.json

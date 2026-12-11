# SicariusSicariiStuff/2B_or_not_2B

## Resumen

2B_or_not_2B es un ajuste fino (fine-tune) del modelo google/gemma-1.1-2b-it, desarrollado por SicariusSicariiStuff y publicado en Hugging Face en agosto de 2024. Se trata de un modelo de lenguaje de 2.500 millones de parametros orientado especificamente a la generacion de ficcion y escritura creativa, con un nivel de censura declarado por el autor como "bajo - muy bajo" (7,9 sobre 10 en su propia escala, donde 10 seria completamente sin censura). El modelo hereda la arquitectura transformer decoder-only de la familia Gemma 1.1 de Google.

El modelo se entrena sobre la version instruction-tuned de Gemma 1.1 de 2B, lo que le proporciona una base conversacional sobre la que el autor aplico un ajuste fino adicional con datos orientados a narrativa y ficcion. El entrenamiento se realizo en una unica GPU RTX 4090 de 16 GB (limitada por firmware a 80 W) durante aproximadamente cuatro horas, lo que da una idea de la escala modesta del proyecto: es un trabajo de autor individual, no un modelo de produccion a gran escala.

Su relevancia actual es limitada pero concreta: cubre el nicho de modelos pequenos, ligeros y poco censurados para generacion de historias, util para prototipado rapido en hardware de consumo y para experimentacion con escritura creativa sin filtros agresivos. No obstante, sus resultados en benchmarks estandar de razonamiento y conocimiento son muy bajos, por lo que no es adecuado para tareas que requieran precision factual o razonamiento complejo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Gemma 1.1) |
| Parametros totales | 2.506.172.416 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada de Gemma 1.1-2b-it, no confirmada) |
| Tipos de cuantizacion | GGUF (estaticos, iMatrix de bartowski y mradermacher), EXL2 (4.0, 5.0, 6.0, 6.5, 7.0, 7.5 y 8.0 bpw), FP8, Q4_0 para ARM (AArch64) |
| Idiomas soportados | no disponible (la model card no los declara; se heredan del modelo base) |
| Licencia | Gemma (terminos de uso de Google) |
| Formato de pesos | safetensors (bfloat16); cuantizaciones en GGUF, EXL2 y FP8 |

## Arquitectura y entrenamiento

La arquitectura es la del modelo base google/gemma-1.1-2b-it: un transformer decoder-only con atencion multi-cabeza, normalizacion RMSNorm y activacion GeGLU, en precision bfloat16. El ajuste fino parte de la version instruction-tuned, por lo que conserva el formato de chat y las capacidades conversacionales del original, y anade un sesgo hacia narrativa y ficcion mediante un dataset de ajuste no detallado en la model card.

El autor no documenta el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO adicionales. El entrenamiento se realizo en una RTX 4090 de 16 GB limitada a 80 W durante unas cuatro horas, lo que sugiere un dataset pequeno y un regimen de ajuste ligero (probablemente LoRA o full fine-tune de pocas epochs, sin confirmar). No se describen innovaciones tecnicas como decodificacion especulativa, atencion lineal o modos de razonamiento extendido.

## Capacidades

- Generacion de texto narrativo y ficcion: cuentos, relatos, dialogos y continuaciones creativas, que es el objetivo declarado del ajuste.
- Escritura creativa en general: el autor lo etiqueta con "creative writing", "fiction", "story generation" y "writing".
- Conversacion multi-turno: hereda el formato instruction-tuned de Gemma 1.1-2b-it.
- Nivel de censura bajo: el autor lo situa en 7,9/10 en su escala de ausencia de censura, lo que permite generar contenido que otros modelos rechazarian.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso: no documentadas; los benchmarks sugieren un rendimiento muy bajo en tareas de razonamiento.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Capacidades especiales (vision, audio, thinking mode): no disponibles; el modelo es solo texto.

## Casos de uso

- Generacion de relatos cortos y ficcion por encargo: el modelo puede producir narrativa coherente a partir de una premisa, adecuado por su ajuste especifico en ficcion y su tamano reducido para iterar rapidamente.
- Prototipado de asistentes de escritura creativa: util para validar interfaces y flujos de generacion de historias en local antes de escalar a modelos mayores.
- Experimentacion con contenido sin filtros: su bajo nivel de censura lo hace util para investigacion sobre generacion creativa sin restricciones, siempre con las cautelas legales y eticas correspondientes.
- Despliegue en hardware de consumo: con cuantizaciones GGUF o EXL2 de 4-8 bits cabe en GPUs modestas e incluso en dispositivos ARM, lo que permite pruebas offline.
- Generacion de dialogos para videojuegos o narrativa interactiva: su tamano permite integracion en motores de juego o herramientas de escritura sin depender de la nube.
- Educacion y talleres de escritura: como herramienta de brainstorming y generacion de borradores que el escritor revisa y reescribe.
- Pruebas de pipelines de inferencia (llama.cpp, EXL2, FP8): sirve como modelo de juguete para validar despliegues de cuantizacion antes de mover cargas a modelos mayores.

## Benchmarks y rendimiento

Resultados publicados en la model card (evaluacion estandar de Open LLM Leaderboard, valores en porcentaje):

| Metrica | Valor |
|---|---|
| Avg. | 6,55 |
| IFEval (0-shot) | 20,62 |
| BBH (3-shot) | 7,68 |
| MATH Lvl 5 (4-shot) | 1,74 |
| GPQA (0-shot) | 0,00 |
| MuSR (0-shot) | 4,85 |
| MMLU-PRO (5-shot) | 4,43 |

No se han publicado comparaciones directas con otros modelos en la informacion disponible. Los valores son muy bajos en conocimiento y razonamiento, coherentes con un modelo de 2B ajustado para creatividad y no para tareas factuales.

## Requisitos de hardware

- VRAM estimada: unos 5 GB en bfloat16 (pesos de 2,5B parametros), aproximadamente 2,5-3 GB en cuantizacion Q4, y 4-5 GB en EXL2 de 6-8 bpw.
- GPU recomendadas: cualquier GPU con 6 GB o mas de VRAM para bfloat16; RTX 3060, RTX 4060, RTX 4090, A100 o H100 sin problema.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU moderna de 6 GB o mas; tambien en cuantizaciones ARM para moviles y dispositivos AArch64.
- Opciones de despliegue: llama.cpp y Ollama con los GGUF de bartowski o mradermacher, ExLlamaV2 con los EXL2, vLLM o TGI con safetensors/FP8, y text-generation-webui (oobabooga).
- Latencia y throughput: no disponibles en la informacion proporcionada; por tamano, en una RTX 4090 se espera decodificacion muy rapida (del orden de decenas de tokens por segundo), pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque | Disponibilidad |
|---|---|---|---|---|---|
| 2B_or_not_2B | 2,5B | no disponible | Gemma | Ficcion, creatividad, baja censura | Hugging Face (GGUF, EXL2, FP8) |
| google/gemma-1.1-2b-it | 2,5B | no disponible | Gemma | Uso general instruction-tuned | Hugging Face |
| Modelos de ficcion de 2-3B (familia Gemma/Llama ajustados) | 2-3B | variable | variable | Escritura creativa | Hugging Face |

No se dispone de datos de rendimiento comparativos publicados en la informacion proporcionada; la comparacion se limita a parametros, licencia y disponibilidad.

## Limitaciones y advertencias

- Rendimiento muy bajo en conocimiento factual y razonamiento: MMLU-PRO 4,43, GPQA 0,00 y MATH 1,74, por lo que no es fiable para tareas tecnicas o cientificas.
- Riesgo alto de alucinacion: al ser un modelo pequeno ajustado para ficcion, tiende a inventar datos cuando se le pide precision.
- Censura reducida: el autor declara un nivel de censura bajo, lo que implica que puede generar contenido sensible; es responsabilidad del usuario aplicar moderacion en produccion.
- Licencia Gemma: el uso comercial esta sujeto a los terminos de uso de Google para la familia Gemma, que incluyen restricciones de uso aceptable.
- Idiomas: no se documentan; el rendimiento en castellano no esta garantizado.
- Contexto: la longitud de contexto no se confirma en la model card; conviene verificar la del modelo base antes de disenar flujos con ventanas largas.
- Proyecto de autor individual: sin garantias de mantenimiento, documentacion incompleta y sin evaluaciones independientes.
- El propio autor senala en una actualizacion de julio de 2025 que lo mejor del modelo "era el nombre y la miniatura", lo que refleja una autoevaluacion critica sobre su calidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SicariusSicariiStuff/2B_or_not_2B
- GGUFs estaticos del autor: https://huggingface.co/SicariusSicariiStuff/2B_or_not_2B_GGUFs
- GGUF iMatrix de bartowski: https://huggingface.co/bartowski/2B_or_not_2B-GGUF
- GGUF iMatrix de mradermacher: https://huggingface.co/mradermacher/2B_or_not_2B-GGUF
- EXL2 8.0 bpw: https://huggingface.co/SicariusSicariiStuff/2B_or_not_2B-EXL2-8.0bpw
- EXL2 7.5 bpw: https://huggingface.co/SicariusSicariiStuff/2B_or_not_2B-EXL2-7.5bpw
- EXL2 7.0 bpw: https://huggingface.co/SicariusSicariiStuff/2B_or_not_2B-EXL2-7.0bpw
- EXL2 6.5 bpw: https://huggingface.co/SicariusSicariiStuff/2B_or_not_2B-EXL2-6.5bpw
- EXL2 6.0 bpw: https://huggingface.co/SicariusSicariiStuff/2B_or_not_2B-EXL2-6.0bpw
- EXL2 5.0 bpw: https://huggingface.co/SicariusSicariiStuff/2B_or_not_2B-EXL2-5.0bpw
- EXL2 4.0 bpw: https://huggingface.co/SicariusSicariiStuff/2B_or_not_2B-EXL2-4.0bpw
- FP8: https://huggingface.co/SicariusSicariiStuff/2B_or_not_2B_FP8
- GGUF para ARM (AArch64): https://huggingface.co/2x/2B_or_not_2B-Arm-AArch64-GGUF
- Modelo base: https://huggingface.co/google/gemma-1.1-2b-it
- Extension TTS experimental del autor: https://github.com/SicariusSicariiStuff/Diffusion_TTS
- Ko-fi del autor: https://ko-fi.com/sicarius
- Patreon del autor: https://patreon.com/TenebraAI

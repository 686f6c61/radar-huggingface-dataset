# seraphimserapis/Looped-Gemma-4-26B-A4B-it

## Resumen

Looped-Gemma-4-26B-A4B-it es un adaptador experimental que convierte el modelo Gemma 4 26B-A4B (un transformer MoE de Google DeepMind) en un transformer de profundidad recurrente: un unico macro-bloque de 6 capas se itera internamente T=3 veces antes de emitir token, manteniendo los 128 expertos MoE en 4 bits completamente congelados. Lo desarrolla seraphimserapis, portando el diseno de profundidad recurrente de Jason Titus (loopedqwen), y se distribuye como adaptador de 54 MB sobre la cuantizacion OptiQ-4bit de mlx-community.

La propuesta es relevante porque demuestra que se puede mejorar el razonamiento de un modelo grande con un entrenamiento muy barato: 400 pasos de optimizacion en 11,4 minutos sobre un MacBook Pro con M5 Pro y 64 GB de memoria, ajustando solo el 0,054% de los parametros del checkpoint base. El adaptador preserva la identidad bit a bit en T=1 (delta maximo de logits de 0.000e+00), de modo que el modelo base sigue intacto si se desactiva el bucle.

El resultado es un modelo de generacion de texto para Apple Silicon (formato MLX) que reduce el consumo de tokens de razonamiento y acelera la respuesta en decodificacion especulativa, aunque su evaluacion es un piloto sobre 50 problemas y no un barrido completo de benchmarks. Requiere codigo propio (gemmaloop), ya que ni mlx-lm ni transformers implementan nativamente la clase LoopedGemma4.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con profundidad recurrente (looped transformer); macro-bloque de 6 capas (capas 12-17, 5x sliding_attention + 1x full_attention) iterado T veces |
| Parametros totales | 26B en el checkpoint base; 14.030.624 parametros entrenables en el adaptador (0,054% del base) |
| Parametros activos | A4B: aproximadamente 4B activos por token (MoE con 128 expertos enrutados) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits (OptiQ-4bit, base mlx-community); adaptador en safetensors (BF16/float32 en entrenamiento) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX); `ckpt_400.safetensors` + `ckpt_400.json` |

## Arquitectura y entrenamiento

El modelo parte de `mlx-community/gemma-4-26B-A4B-it-OptiQ-4bit`, un MoE de Gemma 4 con 128 expertos enrutados en 4 bits. El adaptador congela el tronco completo (incluidos los 128 expertos) y anade una superficie entrenable de 14 millones de parametros: `WorkspaceEntry`, un `CrossPassMixer` de rango 128, LoRA condicionada por numero de pase de rango 16 sobre `q/k/v/o`, un experto compartido, el router `mlp.gate` y una coda de las 6 capas superiores activa solo con T>1. El diseno hereda el esquema `gated_workspace` de jasontitus/loopedqwen, con mezclador condicionado por `(pass_idx, remaining_passes)`, retencion KL top-128 sobre el stem separado y extrapolacion `LoopCD-Hidden` (omega=0.15).

El entrenamiento consistio en 400 pasos de optimizacion (11,4 minutos, 19,74 GB de pico de memoria Metal, sin swap) sobre un MacBook Pro con Apple M5 Pro y 64 GB. La innovacion practica es doble: el bucle interno de profundidad sustituye parte del razonamiento explicito en tokens por computo recurrente, y la congelacion de expertos mantiene las representaciones alineadas con el modelo base, lo que permite emparejarlo en inferencia con el drafter especulativo oficial `google/gemma-4-26B-A4B-it-assistant` sin recalibrar. Los modulos de workspace y mixer se inicializan a cero, garantizando paridad exacta en T=1.

## Capacidades

- Generacion de texto y razonamiento multi-paso con bucle interno de profundidad (T=2 o T=3) antes de responder.
- Razonamiento matematico: GSM8K y AIME 2024 en la evaluacion piloto, con mejora sustancial frente al base.
- Generacion de codigo: evaluado en HumanEval+ con resultados superiores al base en el piloto.
- Modo de razonamiento explicito con etiquetas think, cuyo consumo de tokens se reduce hasta un 57,6% con `LoopCD`.
- Decodificacion especulativa zero-shot con el asistente oficial de Gemma 4 (K=4), con tasa de aceptacion del 77,03%.
- Compatibilidad con el ecosistema MLX y Apple Silicon (Metal), con carga mediante codigo propio del repositorio gemmaloop.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades multimodales, de audio o vision: no disponible en la informacion proporcionada.

## Casos de uso

- Razonamiento matematico asistido en local: el modelo resuelve problemas de varios pasos (aritmetica de compras, algebra) con T=3 y omega=0.15, reduciendo el numero de tokens think necesarios y por tanto el tiempo hasta la respuesta en un Mac con 64 GB.
- Generacion de codigo en estaciones de trabajo Apple Silicon: con HumanEval+ al 90% en el piloto, sirve para autocompletar funciones y escribir tests en un flujo MLX sin GPU dedicada, usando el drafter especulativo para bajar la latencia.
- Prototipado de agentes con presupuesto de tokens ajustado: al recortar los tokens de razonamiento, encaja en pipelines donde el coste por consulta o el limite de contexto es restrictivo y se prefiere computo recurrente a cadenas de pensamiento largas.
- Investigacion sobre profundidad recurrente: el adaptador es una base reproducible (400 pasos, 11 minutos) para experimentar con numero de pases, omega de LoopCD y retencion KL sin reentrenar el tronco.
- Evaluacion de decodificacion especulativa: permite medir aceptacion de borradores sobre un modelo modificado y comparar con el base, con datos de throughput y RAM ya publicados.
- Despliegue de inferencia privada en portatil: al ocupar unos 18,6 GB de RAM en inferencia y requerir solo Metal, se puede ejecutar en un equipo personal sin enviar datos a la nube.
- Docencia y demostraciones de arquitecturas MoE: el par base/adaptador permite mostrar en vivo el efecto del bucle interno sobre calidad y latencia con el mismo checkpoint.

## Benchmarks y rendimiento

Evaluacion piloto local con decodificacion greedy sobre 30 problemas dificiles y 20 controles directos de GSM8K:

| Armazon | GSM8K Think (n=10) | HumanEval+ (n=10) | AIME 2024 (n=10) | GSM8K Direct (n=20) | Global 30 dificiles | Tokens think medios | Topes de tokens | Tiempo medio / pregunta |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| T1_base (sin modificar) | 50% | 50% | 0% | 50% | 33,3% (10/30) | 1316,4 | 20 | 28,55 s |
| T2_loop (T=2) | 90% | 80% | 30% | 55% | 66,7% (20/30) | 606,0 | 7 | 17,42 s |
| T3_loop (T=3) | 100% | 90% | 30% | 55% | 73,3% (22/30) | 602,2 | 7 | 20,18 s |
| T3_loopcd (T=3, omega=0,15) | 100% | 90% | 40% | 50% | 76,7% (23/30) | 557,9 (-57,6%) | 6 | 17,62 s (1,62x) |

Decodificacion especulativa zero-shot (10 prompts dificiles, max_tokens=512):

| Configuracion | Borrador K | Aceptados medios / paso | Tasa de aceptacion | tok/s medios | Tiempo medio / prompt | RAM pico |
|---|---:|---:|---:|---:|---:|---:|
| T1_base (sin especulacion) | - | - | - | 59,51 | 8,384 s | 18,58 GB |
| T1_base + asistente oficial | 4 | 3,240 | 81,23% | 93,63 | 5,415 s | 18,88 GB |
| T3_loopcd (sin especulacion) | - | - | - | 39,82 | 6,215 s | 18,60 GB |
| T3_loopcd + asistente oficial | 4 | 3,074 | 77,03% | 65,28 (1,639x) | 3,886 s | 18,88 GB |

## Requisitos de hardware

- VRAM/RAM estimada: unos 18,6 GB en inferencia con la cuantizacion OptiQ-4bit; 18,88 GB de pico con decodificacion especulativa activa.
- Entrenamiento del adaptador: 19,74 GB de pico de memoria Metal, sin swap, en un MacBook Pro M5 Pro con 64 GB.
- GPU recomendadas: Apple Silicon con Metal (M-series); no se documenta soporte CUDA en la informacion disponible.
- Cabe en GPU de consumo: si, en equipos Apple Silicon con al menos 24-32 GB de memoria unificada; no hay datos para RTX 4090 u otras GPU discretas.
- Opciones de despliegue: exclusivamente el codigo de `SeraphimSerapis/gemmaloop` (script `generate.py`); mlx-lm y transformers no implementan `LoopedGemma4` de forma nativa.
- Latencia y throughput: 17,62 s por pregunta en T3_loopcd con decodificacion greedy (frente a 28,55 s del base); 65,28 tok/s con especulacion frente a 39,82 tok/s sin ella; el base con especulacion alcanza 93,63 tok/s.
- Parametros de inferencia recomendados: `num_passes=3`, `loop_cd_omega=0.15`, `num_draft=4` con `google/gemma-4-26B-A4B-it-assistant`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento piloto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Looped-Gemma-4-26B-A4B-it (T3_loopcd) | 26B totales / ~4B activos + 14M adaptador | no disponible | 76,7% en 30 dificiles; 557,9 tokens think medios | Apache 2.0 | Adaptador MLX en HF, requiere gemmaloop |
| Gemma-4-26B-A4B-it base (T1_base) | 26B totales / ~4B activos | no disponible | 33,3% en 30 dificiles; 1316,4 tokens think medios | Apache 2.0 (segun base) | MLX OptiQ-4bit en HF |
| Looped-Qwen3.8-27B (jasontitus) | 27B (arquitectura de referencia) | no disponible | no disponible | MIT (codigo de referencia) | HF |
| Gemma-4-26B-A4B-it-assistant | no disponible (drafter) | no disponible | 81,23% de aceptacion como borrador | no disponible | HF |

## Limitaciones y advertencias

- Evaluacion piloto: solo 30 problemas dificiles y 20 controles de GSM8K tras 400 pasos; no se han ejecutado barridos completos de GSM8K, HumanEval+ ni MATH-500.
- Paridad exacta en decodificacion especulativa solo verificada en CPU float32; en Metal BF16 con OptiQ-4bit se producen tie-flips en verificacion greedy con M=5 frente a secuencias largas.
- Requiere codigo no estandar: sin gemmaloop el adaptador no se puede cargar en mlx-lm ni transformers.
- Limitado a Apple Silicon y Metal; no hay soporte documentado para CUDA, ROCm ni despliegue en servidores con GPU discreta.
- El bucle T=3 reduce el throughput sin especulacion (39,82 tok/s frente a 59,51 del base); la ganancia depende de emparejar el drafter oficial.
- Riesgo de alucinacion y sesgos: no evaluado en la informacion proporcionada; al heredar el tronco de Gemma 4, arrastra los sesgos del base.
- Idiomas soportados no documentados; no se puede confirmar cobertura multilingue mas alla del comportamiento del modelo base.
- Licencia Apache 2.0 permite uso comercial, pero el caracter experimental (v0.1-pilot) y la ausencia de evaluacion completa desaconsejan produccion sin validacion propia.
- El repo ocupa 0,1 GB y tiene 0 descargas y 1 like en el momento de la consulta: ecosistema practicamente sin validacion externa.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/seraphimserapis/Looped-Gemma-4-26B-A4B-it
- Modelo base cuantizado: https://huggingface.co/mlx-community/gemma-4-26B-A4B-it-OptiQ-4bit
- Modelo base original: https://huggingface.co/google/gemma-4-26B-A4B-it
- Drafter especulativo: https://huggingface.co/google/gemma-4-26B-A4B-it-assistant
- Codigo de inferencia (gemmaloop): https://github.com/SeraphimSerapis/gemmaloop
- Arquitectura de referencia (loopedqwen): https://github.com/jasontitus/loopedqwen
- Modelo de referencia Looped-Qwen3.8-27B: https://huggingface.co/sliderforthewin/Looped-Qwen3.8-27B
- Cuantizacion OptiQ: https://mlx-optiq.com

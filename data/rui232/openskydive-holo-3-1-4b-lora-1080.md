# rui232/openskydive-holo-3.1-4b-lora-1080

## Resumen

OpenSkydive Holo-3.1-4B LoRA (1080p concise grounding) es un adaptador LoRA de PEFT publicado por el usuario `rui232` dentro del proyecto OpenSkydive, construido sobre el modelo base `Hcompany/Holo-3.1-4B` (una variante de Qwen 3.5 con capacidad de vision). Su proposito es mejorar el anclaje visual (visual grounding) sobre capturas de escritorio en 1080p cuando el objetivo se describe con etiquetas concisas de produccion, es decir, el texto exacto que emitiria una politica de acciones pequena (por ejemplo, `minimize`, `close` o `Chrome app icon`).

El adaptador conserva la interfaz nativa de localizacion por punto de Holo, devolviendo coordenadas normalizadas `{"x": int, "y": int}` en el rango 0-1000, y se entrena con el prompt de localizacion nativo del modelo base. Con solo ~130 MB de pesos LoRA (`r=16`, `alpha=32`) y un entrenamiento de 255 pasos sobre 2.036 registros del subconjunto 1080p de GroundCUA, consigue mejoras medibles frente al modelo base en cero-shot: +5,0 puntos porcentuales de acierto en `strat120` y una reduccion aproximada a la mitad del error mediano de centro (de 9,06 px a 3,61 px).

Es relevante ahora porque el paradigma de "computer use" exige modelos capaces de localizar elementos de interfaz con precision sub-pixel en resoluciones altas, y este tipo de adaptadores demuestra que es posible especializar un modelo de 4B con recursos muy modestos (una unica RTX 5060 Ti de 16 GB) sin sacrificar la licencia permisiva Apache-2.0 del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre transformer multimodal (Qwen3.5ForConditionalGeneration, base Holo-3.1-4B) |
| Parametros totales | No disponible para el adaptador; el modelo base tiene 4B (segun nombre) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el adaptador se distribuye en safetensors; la cuantizacion depende del modelo base) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache-2.0 (con requisitos de atribucion heredados del modelo base) |
| Formato de pesos | safetensors (PEFT LoRA, `adapter_model.safetensors`, ~130 MB / 129.934.448 bytes) |
| Configuracion LoRA | `r=16`, `alpha=32`, dropout `0.05`, sobre proyecciones de atencion y MLP del modelo de lenguaje; encoder de vision congelado |
| Presupuesto de pixeles de imagen | 2.097.152 pixeles (clase 1M-2M, capturas 1080p nativas) |
| Libreria | `peft` |
| Pipeline | `image-text-to-text` |

## Arquitectura y entrenamiento

El adaptador se aplica sobre `Hcompany/Holo-3.1-4B`, un modelo multimodal de la familia Qwen 3.5 (`Qwen3_5ForConditionalGeneration`) especializado en localizacion visual. La LoRA afecta unicamente a las proyecciones de atencion y MLP del modelo de lenguaje, manteniendo el encoder de vision congelado, con rango `r=16`, `alpha=32` y dropout `0.05`. El resultado se puede fusionar con el modelo base mediante `PeftModel.from_pretrained(...).merge_and_unload()`.

El entrenamiento utiliza el subconjunto 1080p de GroundCUA: 2.036 registros, 255 imagenes y 85 plataformas (split de entrenamiento), con etiquetas concisas `holo_target` y licencia MIT de ServiceNow/GroundCUA. Los conjuntos de evaluacion (`strat120` y `gc73`) quedan fuera del entrenamiento. La receta es de 1 epoca, 255 pasos de optimizador, learning rate 5e-5 con schedule coseno, acumulacion de gradiente 8, precision bf16 y semilla 42. Una innovacion destacable es el uso de cache KV con prefijo compartido: el boilerplate fijo de imagen y prompt de localizacion se precalcula una vez por grupo de imagenes y su cache KV se clona para cada sufijo objetivo, lo que permite entrenar el modelo de 4B en 16 GB de VRAM (pico aproximado de 12,0 GB). El entrenamiento completo tardo 1.044 segundos en una NVIDIA RTX 5060 Ti de 16 GB, con una perdida final de 0,41374.

## Capacidades

- Localizacion visual de un solo clic: dada una captura de pantalla y una etiqueta de texto corta, devuelve un punto normalizado en coordenadas 0-1000.
- Anclaje de interfaz de escritorio (GUI grounding) en resolucion 1080p con presupuesto de 2.097.152 pixeles.
- Soporte de etiquetas concisas de produccion, como las que emitiria una politica de acciones (`minimize`, `close`, `Chrome app icon`).
- Interfaz nativa de Holo para localizacion por punto, compatible con el prompt de localizacion del modelo base.
- Capacidades heredadas del modelo base Qwen 3.5 / Holo-3.1-4B (comprension imagen-texto), aunque el adaptador esta especializado en grounding.
- No es un planificador de acciones: no decide que hacer, solo donde hacer clic.
- Soporte de tool calling, agentes multi-paso o razonamiento extendido: no documentado especificamente para este adaptador.
- Capacidades multilingues: solo ingles segun la model card.

## Casos de uso

- Automatizacion de escritorio con agentes computer-use: una politica de acciones emite una etiqueta concisa (por ejemplo, `close`) y este adaptador devuelve las coordenadas del boton correspondiente en la captura 1080p, con un error mediano de 3,61 px en `strat120`.
- Testing de interfaces graficas: dado un screenshot de una aplicacion en CI, localizar controles por su etiqueta visible para verificar que elementos esperados estan presentes y clicables.
- Asistentes de accesibilidad: convertir una instruccion textual corta ("boton minimizar") en una coordenada sobre la pantalla para usuarios con dificultades motoras.
- Automatizacion RPA de bajo coste: sustituir selectores fragiles por localizacion visual sobre capturas 1080p, aprovechando que el adaptador funciona con un modelo de 4B desplegable en una GPU consumer.
- Generacion de datos de entrenamiento: usar el adaptador como etiquetador automatico de clics sobre capturas de escritorio para construir datasets de grounding a escala.
- Investigacion en grounding visual: servir como punto de partida (LoRA de ~130 MB) para experimentar con presupuestos de pixeles, etiquetas concisas o dominios especificos sin reentrenar el modelo base.
- Evaluacion comparativa de modelos de computer use: el harness y los conjuntos `strat120`/`gc73` permiten medir mejoras frente al Holo-3.1-4B cero-shot bajo las mismas condiciones.

## Benchmarks y rendimiento

Evaluacion con etiquetas concisas de produccion a 2.097.152 pixeles sobre el checkpoint fusionado. `bbox` permite un margen de 4 px fuera de la caja anotada; `strict` exige estar dentro de la caja; `center` exige estar a 24 px o menos del centro de la caja.

| Conjunto | Metrica | LoRA 1080p | Holo-3.1-4B cero-shot |
|---|---|---:|---:|
| GroundCUA `strat120` | bbox hit | 93/120 (77,5 %) | 87/120 (72,5 %) |
| GroundCUA `strat120` | strict | 93/120 (77,5 %) | no disponible |
| GroundCUA `strat120` | center ≤24 px | 90/120 (75,0 %) | 83/120 (69,2 %) |
| GroundCUA `strat120` | error mediano de centro | 3,61 px | 9,06 px |
| GroundCUA 1080p `gc73` | bbox hit | 61/73 (83,6 %) | 62/73 (84,9 %) |
| GroundCUA 1080p `gc73` | strict | 61/73 (83,6 %) | no disponible |
| GroundCUA 1080p `gc73` | center ≤24 px | 56/73 (76,7 %) | 55/73 (75,3 %) |
| GroundCUA 1080p `gc73` | error mediano de centro | 4,27 px | 9,06 px |

Latencia de referencia en el harness de evaluacion (Transformers/script a 2M pixeles, no la ruta optimizada de grafo): p50 de 2.320 ms en `strat120` y 2.168 ms en `gc73`. En `strat120` el LoRA mejora el bbox en +6 registros (+5,0 pp) y el center en +7 (+5,8 pp); en `gc73` el bbox queda dentro de un registro mientras mejoran center y error mediano.

## Requisitos de hardware

- VRAM estimada para entrenamiento: pico aproximado de 12,0 GB con la tecnica de cache KV de prefijo compartido, en una RTX 5060 Ti de 16 GB.
- VRAM estimada para inferencia: no disponible de forma explicita; el modelo base es de 4B y el adaptador pesa ~130 MB. Con bf16 el modelo base ronda los 8-9 GB de pesos, mas el coste de procesar imagenes de hasta 2M pixeles.
- GPU recomendadas: RTX 5060 Ti 16 GB (usada para entrenar), GPUs consumer de 16 GB o superiores; para produccion, A100, H100 o L40S si se requiere throughput alto.
- Cabe en GPU consumer: si, con al menos 16 GB de VRAM para el modelo base en bf16; con cuantizacion del modelo base (no documentada en la model card) podria caber en GPUs de 8-12 GB.
- Opciones de despliegue: Transformers con PEFT (`PeftModel.from_pretrained` + `merge_and_unload`), usando `Qwen3_5ForConditionalGeneration`; el procesador debe configurarse con el mismo presupuesto de pixeles (`2.097.152`) que `openskydive/holo_grounding.py`. Soporte de vLLM, llama.cpp, Ollama o TGI: no documentado.
- Latencia y throughput: p50 de ~2,2-2,3 s por peticion en el harness de referencia con Transformers a 2M pixeles; el autor advierte que la latencia de produccion depende del servidor y de la carga concurrente de la GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OpenSkydive Holo-3.1-4B LoRA (este) | LoRA sobre base 4B | no disponible | Grounding visual 1080p con etiquetas concisas | Apache-2.0 | Hugging Face (`rui232/...`) |
| Hcompany/Holo-3.1-4B | 4B | no disponible | Modelo base multimodal de grounding | Apache-2.0 | Hugging Face (`Hcompany/...`) |
| OpenSkydive Omni-3B v4 1080p LoRA | LoRA sobre base 3B | no disponible | Grounding visual 1080p (proyecto relacionado) | no disponible | Hugging Face (`rui232/...`) |
| OpenSkydive Grounding Head v5 524K | no disponible | no disponible | Cabeza de grounding del mismo proyecto | no disponible | Hugging Face (`rui232/...`) |

Frente al modelo base Holo-3.1-4B, este adaptador mejora el acierto en `strat120` (+5,0 pp en bbox, +5,8 pp en center) y reduce a la mitad el error mediano de centro, manteniendo el rendimiento en `gc73` dentro de un registro. Los otros dos modelos del proyecto OpenSkydive son alternativas del mismo autor orientadas a grounding visual, aunque la informacion disponible sobre ellos es limitada.

## Limitaciones y advertencias

- Grounding de un solo clic: no es un planificador de acciones y no decide que clicar; solo localiza un objetivo descrito.
- Entrenado sobre capturas de escritorio de GroundCUA; puede rendir peor en interfaces moviles, web, 4K o UIs muy dinamicas.
- Solo soporta ingles segun la model card.
- Riesgo de alucinacion de coordenadas: el modelo siempre devuelve un punto, incluso si el objetivo no existe en la captura; en flujos criticos para la seguridad hay que verificar los clics.
- El adaptador hereda las licencias y requisitos de atribucion de Holo-3.1 / Qwen 3.5; revisar `LICENSE` y `NOTICE` del repositorio antes de uso comercial.
- El presupuesto de pixeles de imagen debe coincidir con el usado en entrenamiento (2.097.152); configurar el procesador con otro valor puede degradar el rendimiento.
- La latencia medida (~2,2-2,3 s peticion) corresponde al harness de Transformers, no a una ruta optimizada de produccion.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que es un modelo muy reciente y poco validado por la comunidad.
- No hay datos publicados sobre cuantizacion, longitud de contexto ni soporte de tool calling para este adaptador.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/rui232/openskydive-holo-3.1-4b-lora-1080
- Modelo base: https://huggingface.co/Hcompany/Holo-3.1-4B
- Proyecto OpenSkydive: https://github.com/wr-web/openskydive
- Dataset GroundCUA (MIT): https://huggingface.co/datasets/ServiceNow/GroundCUA
- Modelo relacionado Omni-3B v4 1080p LoRA: https://huggingface.co/rui232/openskydive-omni-3b-v4-1080-lora
- Modelo relacionado Grounding Head v5 524K: https://huggingface.co/rui232/openskydive-grounding-head-v5-524k

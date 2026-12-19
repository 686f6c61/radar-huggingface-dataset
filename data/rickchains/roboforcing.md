# rickchains/RoboForcing

## Resumen

RoboForcing es un modelo del mundo (world model) de generacion de video condicionado por acciones, con arquitectura Mixture-of-Experts (MoE) de 30.090 millones de parametros totales y 2.910 millones activos por token. Lo publica el usuario rickchains en Hugging Face, y corresponde al trabajo "RoboForcing: Streaming Action-Conditioned World Models across Embodiments" (arXiv:2612.28590). Su proposito es predecir la evolucion visual de escenas de manipulacion a partir de acciones, de forma agnostica al embodiment: la misma entrada de acciones sirve para manos humanas (MANO) y para pinzas de robot.

El modelo se entrena de forma conjunta sobre 7.227 horas (6,18 millones de clips) de video de manipulacion humana y robotica, y utiliza una condicionacion unificada mediante mapas de calor de 42 keypoints 2D inyectados con proyecciones por capa inicializadas a cero, junto con geometria de camara proyectiva relativa (PRoPE) aplicada dentro de cada capa de self-attention. La pieza diferencial es su destilacion causal en tres etapas que lo lleva a un muestreo de 4 pasos: genera un clip de 81 fotogramas (20 chunks latentes de 4 fotogramas) en 101 pasadas de bloque, sin classifier-free guidance, frente a las 40 pasos del profesor block-causal.

Es relevante ahora porque los world models accionables son la base de planificacion y evaluacion en robotica y aprendizaje por imitacion, y este checkpoint ofrece inferencia en streaming (causal) con un coste computacional reducido respecto al modelo profesor, aunque con un requisito de VRAM elevado (62-64 GiB en BF16).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Video DiT single-stream de 48 capas con MoE FFN, QK-Norm, 3D RoPE y condicionacion PRoPE |
| Parametros totales | 30,09 B |
| Parametros activos | 2,91 B por token (128 expertos enrutados, top-8, mas 1 experto compartido, ancho de experto 768) |
| Longitud de contexto | No disponible en terminos de tokens de texto; el modelo opera sobre chunks latentes de 4 fotogramas (20 chunks por clip de 81 fotogramas) con KV-cache causal |
| Tipos de cuantizacion | No disponible (el checkpoint publicado es BF16; no se documentan variantes GGUF/INT8/INT4) |
| Idiomas soportados | Ingles (etiqueta `en`) para el codificador de texto asociado |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors BF16 en 6 shards (`model_bf16-00000.safetensors` a `model_bf16-00005.safetensors`), 56,23 GB, 1.082 tensores, con `model_bf16.index.json` |
| Pipeline | image-to-video |
| Tamano del repositorio | 60,4 GB |
| Dependencias externas | Codificador de texto `Qwen3-VL-4B` y VAE de video del modelo base `Robbyant/lingbot-video-moe-30b-a3b` |

## Arquitectura y entrenamiento

El backbone es un Video DiT de una sola corriente con 48 capas, dimension oculta 2048 y 16 cabezas de atencion de ancho 128, con QK-Norm y 3D RoPE con frecuencias 32/48/48 para los ejes T/H/W. La capa FFN es MoE con 128 expertos enrutados (top-8 activos) mas un experto compartido de ancho 768, lo que da 30,09 B totales y 2,91 B activos por token. La condicionacion de acciones se realiza con mapas de calor de 42 slots de keypoints 2D (manos MANO humanas o flange/puntas de pinza robotica), inyectados mediante proyecciones por capa inicializadas a cero, lo que permite un unico espacio de acciones compartido entre embodiments. La geometria de camara se incorpora con PRoPE: extrinsicos e intrinsicos por vista (camara de cabeza y muñecas) se aplican dentro de cada capa de self-attention.

El entrenamiento combina 7.227 horas y 6,18 millones de clips de manipulacion humana y robotica, y se estructura en tres etapas de destilacion causal: pretraining bidireccional con flow matching, teacher forcing block-causal, destilacion de consistencia en 4 pasos y, por ultimo, self-rollout con Distribution Matching Distillation (DMD) puntuado por el profesor bidireccional. El checkpoint liberado es el EMA final de Causal-DMD en BF16 (paso 900, decaimiento 0,99). El muestreo usa niveles de ruido de consistencia `sigma = [1.0, 0.9, 0.75, 0.5]` con CFG desactivado, mas una pasada limpia de escritura de KV-cache (`sigma = 0`) por chunk latente. Los formatos de lienzo soportados son solo cabeza (`416 x 240`, 390 tokens por latente) y tres vistas cabeza mas dos muñecas (`416 x 368`, 598 tokens por latente).

## Capacidades

- Generacion de video condicionada por acciones (image-to-video) en modo streaming y causal, con KV-cache entre chunks latentes.
- Prediccion de dinamica de manipulacion para dos familias de embodiment: manos humanas (MANO) y pinzas roboticas (flange y puntas).
- Condicionacion geometrica de camara multi-vista (cabeza y muñecas) mediante PRoPE, lo que permite coherencia entre vistas.
- Generacion de clips de 81 fotogramas en 20 chunks latentes de 4 fotogramas con solo 4 pasos de muestreo por chunk.
- Rollout autoregresivo de video (self-rollout) entrenado con DMD contra el profesor bidireccional.
- Condicionacion de texto a traves del codificador `Qwen3-VL-4B` del modelo base (soporte de prompt textual en ingles).
- No se documenta soporte de tool calling, function calling, agentes, vision-language reasoning ni modo de razonamiento explicito.

## Casos de uso

- Planificacion de politicas en robotica: dado un estado inicial en imagen y una secuencia candidata de acciones de pinza, el modelo genera el rollout visual resultante para puntuar y seleccionar la accion en un bucle de control predictivo (MPC). Es adecuado porque la condicionacion por keypoints es agnostica al embodiment y el muestreo en 4 pasos reduce el coste por candidato.
- Evaluacion offline de politicas de imitacion: usar el world model como simulador neuronal para medir el exito de una politica entrenada sin ejecutarla en hardware real, generando rollouts de 81 fotogramas desde la imagen inicial.
- Aumento de datos de entrenamiento: sintetizar trayectorias visuales de manipulacion condicionadas por acciones humanas (MANO) y remapearlas al espacio de acciones de pinza robotica para ampliar datasets de aprendizaje por imitacion.
- Teleoperacion asistida y prediccion de intencion: con las vistas de cabeza y muñecas, predecir la evolucion de la escena durante una teleoperacion y anticipar colisiones o agarres fallidos antes de que ocurran.
- Investigacion en world models multi-embodiment: banco de pruebas para estudiar transferencia entre dominios humano y robot con una unica interfaz de 42 keypoints, comparando rollouts causales frente al profesor bidireccional.
- Generacion de video condicionado por trayectoria para analisis de destrezas: producir clips sinteticos de una tarea de manipulacion a partir de una imagen y una traza de keypoints para inspeccion visual de la dinamica aprendida.
- Validacion de geometria de camara: al incorporar PRoPE por vista, permite estudiar sensibilidad a calibracion de camaras de cabeza y muñeca en escenarios con cambios de punto de vista.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta metricas de eficiencia de muestreo: 101 pasadas de bloque para un clip de 81 fotogramas (20 chunks latentes de 4 fotogramas), 4 pasos de consistencia por chunk con CFG desactivado, frente a los 40 pasos del profesor block-causal (16 veces menos).

## Requisitos de hardware

- VRAM estimada para inferencia: 62 a 64 GiB en pico con BF16, segun la model card; se requiere una GPU de 80 GB.
- GPU recomendadas: A100 80 GB, H100 80 GB o H200. No cabe en GPUs de consumo (RTX 4090 de 24 GB, RTX 5090 de 32 GB) en BF16.
- No se documentan variantes cuantizadas (GGUF, INT8, INT4, FP8) que permitan reducir el requisito de VRAM.
- Opciones de despliegue: no se especifican en la model card; el repositorio es PyTorch con pesos safetensors y requiere ademas el codificador de texto `Qwen3-VL-4B` y el VAE de `Robbyant/lingbot-video-moe-30b-a3b`. No hay confirmacion de soporte en vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles; solo se conoce el numero de pasadas de bloque (101) por clip de 81 fotogramas.
- Integridad de pesos: verificacion mediante `sha256sum -c SHA256SUMS.txt`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / salida | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RoboForcing | 30,09 B totales / 2,91 B activos (MoE) | 20 chunks latentes de 4 fotogramas, clip de 81 fotogramas | World model de video causal, condicionado por acciones, multi-embodiment | Apache-2.0 | Hugging Face (rickchains/RoboForcing) |
| Robbyant/lingbot-video-moe-30b-a3b | No disponible en la informacion proporcionada | No disponible | Modelo base de video MoE del que RoboForcing hereda text encoder y VAE | No disponible en la informacion proporcionada | Hugging Face / ModelScope |
| Alternativas de video world models para robotica | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos suficientes en la informacion proporcionada para comparar rendimiento numerico con alternativas de la misma categoria; la unica comparacion documentada es interna, frente al profesor block-causal de 40 pasos del propio RoboForcing.

## Limitaciones y advertencias

- Requisito de hardware muy alto: 80 GB de VRAM en BF16 (62-64 GiB en pico), lo que excluye GPUs de consumo y complica el despliegue en produccion.
- No se publican variantes cuantizadas ni recetas de despliegue en motores de inferencia estandar, por lo que la puesta en produccion exige trabajo de integracion propio.
- Dependencia de activos externos: sin el codificador `Qwen3-VL-4B` y el VAE de `Robbyant/lingbot-video-moe-30b-a3b` el checkpoint no es funcional.
- Cobertura linguistica limitada al ingles en la condicionacion textual.
- El modelo es un world model generativo: los rollouts pueden divergir de la dinamica real en escenarios fuera de la distribucion de manipulacion humana y robotica del entrenamiento, con riesgo de artefactos visuales y de acumulacion de error en rollouts autoregresivos largos.
- El muestreo opera con CFG desactivado y solo 4 pasos por chunk, lo que prioriza velocidad frente a fidelidad maxima; el profesor bidireccional de 40 pasos se usa como referencia de calidad.
- La ficha del modelo no documenta sesgos especificos, evaluaciones de seguridad ni analisis de fallos; no hay informacion sobre el autor ni sobre revision por pares del paper.
- La licencia Apache-2.0 permite uso comercial, pero el cumplimiento debe verificarse tambien en los activos base (`Qwen3-VL-4B` y `lingbot-video-moe-30b-a3b`), cuyas condiciones no se detallan en la informacion proporcionada.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y el checkpoint se actualizo por ultima vez en diciembre de 2026; no hay evidencia de uso comunitario ni de mantenimiento continuado.

## Enlaces

- Hugging Face: https://huggingface.co/rickchains/RoboForcing
- Paper (arXiv): https://huggingface.co/papers/2612.28590
- Pagina del proyecto: https://unia0735.github.io/roboforcing/
- Codigo: https://github.com/UNIA0735/roboforcing-code
- Modelo base con text encoder y VAE: `Robbyant/lingbot-video-moe-30b-a3b` (disponible en ModelScope y Hugging Face)

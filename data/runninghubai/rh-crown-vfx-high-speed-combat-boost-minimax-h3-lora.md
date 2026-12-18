# RunningHubAI/rh-crown-vfx-high-speed-combat-boost-minimax-h3-lora

## Resumen

`rh-crown-vfx-high-speed-combat-boost-minimax-h3-lora` es un LoRA de alto rango (Rank 64 / Alpha 64) entrenado por el usuario NineCrowns y publicado por RunningHubAI para el modelo de generacion de video y audio MiniMax H3, en sus variantes Ref2VA, I2VA y T2VA. Su proposito es intensificar la coreografia de combate cuerpo a cuerpo y con armas a alta velocidad, el movimiento de camara en el eje Z, los efectos de fluidos plasmaticos, los anillos de onda de choque y las particulas de escombros y chispas.

La pieza clave del diseno es que el LoRA se entrena de forma aislada con `video_only: True`, aplicandose unicamente a los bloques 10-49 del modulo de video. Segun la model card, esto permite reforzar los efectos visuales sin alterar la identidad facial de los personajes de la imagen de referencia y sin contaminar el canal de audio estereo nativo del modelo base. El repositorio ocupa 1,2 GB y contiene un unico fichero de pesos de 1138 MiB.

Es relevante ahora porque los flujos de produccion de video generativo con audio sincronizado (Ref2VA) estan empezando a usarse en pipelines reales, y este tipo de LoRA especializado permite controlar el estilo de accion sin reentrenar el modelo completo ni degradar el audio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre MiniMax H3 (Ref2VA / I2VA / T2VA), bloques de video 10-49 |
| Parametros totales | no disponible (LoRA de rango 64, fichero de 1138 MiB) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en bf16 segun los ficheros base citados) |
| Idiomas soportados | no disponible |
| Licencia | no disponible (derechos del autor; seguir la licencia del proyecto original) |
| Formato de pesos | safetensors (`CROWN_H3_VFX_Combat_Boost_V2_r64.safetensors`) |

## Arquitectura y entrenamiento

El LoRA se aplica sobre MiniMax H3, un modelo multimodal de generacion de video con audio que admite las modalidades Ref2VA (referencia a video y audio), I2VA (imagen a video y audio) y T2VA (texto a video y audio). El adaptador tiene rango 64 y alpha 64, y se ha restringido a los bloques 10-49 del modulo de video mediante entrenamiento aislado con `video_only: True`. No se especifica el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO.

La configuracion de produccion indicada por el autor incluye el modelo base `minimax_h3_ref2va_bf16.safetensors`, el encoder `qwen3vl_32b_minimax_h3_bf16.safetensors`, el VAE de video `minimax_h3_video_vae_fp32.safetensors` y el VAE de audio `minimax_h3_audio_vae_fp32.safetensors`. La inferencia recomendada usa 24 pasos, sampler `euler` con `ManualSigmas`, `MiniMaxH3SigmaShift` con `shift_video=12.0` y `shift_audio=3.0`, y un peso de LoRA entre 1,35 y 1,50 (el flujo de trabajo por defecto fija 1,50). La palabra de activacion es `sd25_vfx_combat`.

## Capacidades

- Generacion de video con coreografia de combate a alta velocidad, cuerpo a cuerpo y con armas.
- Movimiento de camara dinamico con desplazamiento y orbitacion en el eje Z.
- Efectos visuales: cintas de plasma gaseoso, anillos de onda de choque y particulas de escombros y chispas en tres clases.
- Preservacion de la identidad facial del personaje de referencia (segun la model card, 100 %).
- Generacion de audio estereo nativo sin contaminacion del canal de audio.
- Compatibilidad con las tres variantes de MiniMax H3: Ref2VA, I2VA y T2VA.
- Integracion con ComfyUI, RunningHub y Hugging Face.
- Soporte de API a traves de RunningHub.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni multilingues en la informacion disponible.

## Casos de uso

- Postproduccion de escenas de accion en cine y publicidad: el LoRA refuerza la coreografia de combate y los efectos de particulas sobre tomas generadas o con imagen de referencia, manteniendo el rostro del actor o personaje sin necesidad de reentrenar el modelo base.
- Generacion de trailers y teasers para videojuegos: con la variante I2VA se parte de una ilustracion o render de un personaje y se produce una secuencia de combate con anillos de onda de choque y chispas coherentes con el estilo del juego.
- Creacion de contenido para redes sociales con audio sincronizado: la variante T2VA permite generar clips de accion con sonido estereo nativo sin pasar por una etapa separada de doblaje o mezcla.
- Prototipado rapido de storyboards de accion: los equipos de direccion pueden iterar sobre composiciones de camara en el eje Z y ritmo de combate antes de rodar, usando el LoRA con peso 1,35-1,50 en ComfyUI.
- Pipelines automatizados de VFX mediante API: RunningHub expone el modelo por API, de modo que un estudio puede encadenar la generacion de clips con efectos de plasma y escombros dentro de un flujo de produccion por lotes.
- Demos interactivas y experiencias web: el modelo se puede probar en linea en RunningHub.ai, lo que permite a estudios y creadores evaluar el estilo de combate antes de integrarlo en su propio entorno.
- Conservacion de identidad en series con personaje recurrente: al no alterar la cara de la referencia, el LoRA es adecuado para generar multiples planos de accion de un mismo personaje sin deriva facial entre tomas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El LoRA ocupa 1138 MiB en disco; la VRAM necesaria depende del modelo base MiniMax H3, no del adaptador.
- El modelo base incluye un encoder Qwen3-VL de 32B en bf16, dos VAE en fp32 y el modelo de video en bf16; no se proporcionan cifras de VRAM total.
- No se indican GPU recomendadas (A100, H100, RTX 4090 u otras) en la informacion disponible.
- No se confirma si el modelo cabe en GPU de consumo; el encoder de 32B en bf16 sugiere requisitos elevados, pero no hay datos oficiales.
- Opciones de despliegue documentadas: ComfyUI y RunningHub (plataforma y API). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. La configuracion de referencia usa 24 pasos con sampler `euler`.

## Comparativa con modelos similares

No se dispone de informacion sobre LoRAs comparables para MiniMax H3 ni sobre otros modelos de la misma categoria en la documentacion proporcionada.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| rh-crown-vfx-high-speed-combat-boost-minimax-h3-lora | LoRA r64 (1138 MiB) | no disponible | no disponible | no disponible | Hugging Face, ComfyUI, RunningHub |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no disponible.
- Riesgo de alucinacion: no disponible; en generacion de video el riesgo se traduce en artefactos visuales o incoherencias de movimiento, pero no hay datos publicados.
- La efectividad del LoRA depende de la palabra de activacion `sd25_vfx_combat` y de un peso alto (1,35-1,50); pesos fuera de ese rango no estan documentados.
- El LoRA esta restringido a los bloques 10-49 del modulo de video; no afecta al audio ni a capas fuera de ese rango.
- Licencia no disponible: la model card indica que los derechos permanecen con el autor y que debe seguirse la licencia del proyecto original o upstream, por lo que el uso comercial requiere verificacion previa.
- El repositorio no incluye el modelo base ni los VAE; es necesario descargarlos por separado.
- No se documentan idiomas soportados ni limitaciones de contexto.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia comunitaria de uso en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/RunningHubAI/rh-crown-vfx-high-speed-combat-boost-minimax-h3-lora
- Proyecto original en RunningHub: https://www.runninghub.cn/model/public/2119393519600230401
- Pagina del autor: https://www.runninghub.cn/user-center/2119333792648097794
- RunningHub International: https://www.runninghub.ai
- RunningHub China: https://www.runninghub.cn
- Documentacion de la API (ingles): https://www.runninghub.cn/runninghub-api-doc-en/
- Documentacion de la API (chino): https://www.runninghub.cn/runninghub-api-doc-cn/
- Entrenamiento en RunningHub: https://www.runninghub.ai/page-model
- Laboratorio del autor: h3xron.xyz

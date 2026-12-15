# S3ckn11g0r/CROWN-Krea2-Edit-Anime2Real-1to1

## Resumen

CROWN 2D Anime-to-Real 1:1 Photorealistic Redraw es un LoRA (Low-Rank Adaptation) de rango 64 desarrollado por NineCrowns (CROWN) para el modelo base Krea 2 Turbo, orientado a la edicion de imagen con conversion de ilustraciones anime a fotografias fotorrealistas manteniendo la composicion original. El adaptador se construye sobre la arquitectura SingleStreamDiT de Krea 2 y utiliza un esquema de condicionamiento por referencia de doble via: caracteristicas vision-texto apiladas de 12 capas de Qwen3-VL-4B-Instruct y latentes de referencia del VAE de Qwen-Image con `index_timestep_zero` y `isolate_refs=True`.

El LoRA emplea una descomposicion SVD ortogonal de rango 64 dividida en dos subespacios: los rangos 0 a 31 fijan la alineacion espacial pixel a pixel mediante atencion cruzada sobre el eje RoPE 1, mientras que los rangos 32 a 63 inyectan estructura osea facial, proporciones de iris y parpado, y microtextura de piel. El resultado es un adaptador de 435,94 MB que se integra en ComfyUI como un unico fichero safetensors y funciona en 8 pasos de muestreo con Krea 2 Turbo a 1024x1536.

Su relevancia radica en que resuelve un problema especifico de los flujos de edicion de imagen: la conversion de estilo anime a fotografia realista suele perder detalles de vestuario, peinado o expresion, o producir rostros con aspecto de muneca 2.5D. Este LoRA esta disenado explicitamente para bloquear esos elementos y evitar ese artefacto. Es un adaptador de nicho, con muy poca traccion publica (1 like, 0 descargas en el momento de la consulta) y una licencia personalizada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre SingleStreamDiT (Krea 2), rango 64 con descomposicion SVD ortogonal en dos subespacios (0-31 y 32-63) |
| Parametros totales | No disponible (adaptador de 435,94 MB en safetensors) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos del LoRA en safetensors; el modelo base usa bf16) |
| Idiomas soportados | No disponible (el prompt de instancia esta en ingles) |
| Licencia | bespoke-lora-license (licencia personalizada, enlace a Civitai del autor) |
| Formato de pesos | safetensors (`CROWN_Krea2_Edit_Anime2Real_1to1_V1_r64.safetensors`) |

## Arquitectura y entrenamiento

El adaptador se entrena sobre Krea 2, un modelo de difusion de tipo SingleStreamDiT que combina texto e imagen en un unico flujo de tokens. El LoRA de rango 64 se divide en dos subespacios ortogonales: los rangos 0 a 31, construidos sobre la base Apache-2.0 `krea2:o_edit_turbo`, bloquean la alineacion espacial pixel a pixel mediante atencion cruzada sobre el eje RoPE 1; los rangos 32 a 63 inyectan rasgos faciales humanos realistas (estructura osea, proporciones de iris y parpado, microtextura de piel y cabello individual).

El entrenamiento se realizo a resolucion nativa 1024x1536 en un cluster de 8 GPU NVIDIA B200. El condicionamiento de referencia usa dos vias: caracteristicas vision-texto apiladas de 12 capas de Qwen3-VL-4B-Instruct y latentes de referencia del VAE de Qwen-Image con `index_timestep_zero` e `isolate_refs=True`. No se especifican en la informacion disponible el numero de imagenes de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO (no aplicables a un LoRA de difusion).

## Capacidades

- Edicion de imagen con conversion de ilustracion anime 2D a fotografia realista 1:1, manteniendo composicion, encuadre y disposicion de luz.
- Preservacion de expresion facial (boca cerrada frente a sonrisa), geometria de peinado (flequillo, coleta, mono), cuello, cintas, sombreros, bufandas y accesorios como estetoscopios.
- Generacion de textura de piel realista: poros, dispersion subsuperficial y cabello con hebras individuales.
- Funcionamiento en 8 pasos de muestreo con Krea 2 Turbo (CFG 1.0, mu 1.15), lo que permite inferencia rapida.
- Integracion con ComfyUI mediante los nodos `FluxKontextMultiReferenceLatentMethod` (valor `index_timestep_zero`) y `Krea2OstrisEditModelPatch` (valor `True`).
- Palabras de activacion: `crown_anime2real`, `A2R`, `transform the image to realistic photograph`.
- Peso recomendado del LoRA: 0,95 a 1,00.
- No dispone de capacidades de generacion de texto, razonamiento, codigo, tool calling, agentes ni audio.

## Casos de uso

- Pipeline de produccion de live-action a partir de storyboards anime: el LoRA permite convertir keyframes o ilustraciones de referencia en imagenes fotorrealistas que conservan encuadre, vestuario y expresion, utiles para previsualizacion de escenas antes del rodaje.
- Rebranding de personajes de videojuego o manga a fotografia real para merchandising: al bloquear peinado, cuello y accesorios, se mantiene la identidad del personaje al pasar a material fotografico comercial.
- Generacion de avatares fotorrealistas para redes o simulaciones: partiendo de un retrato anime, se obtiene una fotografia con proporciones humanas creibles y textura de piel realista, evitando el aspecto de muneca 2.5D.
- Pruebas de vestuario y caracterizacion: convertir disenos de personaje en ilustracion a imagenes fotorrealistas para evaluar como quedarian en camara antes de producir el vestuario fisico.
- Creacion de material para novelas visuales o juegos con estetica mixta: permite mantener una misma escena en estilo anime y en estilo fotografico segun la rama narrativa, con coherencia de composicion.
- Edicion por lotes en ComfyUI: al ser un unico safetensors con 8 pasos de muestreo, se puede integrar en workflows automatizados que procesen carpetas de ilustraciones anime y generen versiones fotorrealistas consistentes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card incluye ocho imagenes de comparacion (showcase) generadas con peso 1,00, pero no se acompanan de metricas cuantitativas como FID, CLIP score, SSIM ni evaluaciones humanas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. El LoRA pesa 435,94 MB en safetensors y se aplica sobre Krea 2 Turbo en bf16; el requisito dominante es el del modelo base, no el del adaptador.
- GPU recomendadas: el autor menciona un cluster de 8x NVIDIA B200 para el entrenamiento, no para inferencia. Para inferencia no se indica GPU concreta.
- Cabe en GPU de consumo: no disponible. Depende del modelo base Krea 2 Turbo, cuyos requisitos no se detallan en la informacion proporcionada.
- Opciones de despliegue: ComfyUI con los nodos `ComfyUI-Krea2-Ostris-Edit`, `FluxKontextMultiReferenceLatentMethod` y `Krea2OstrisEditModelPatch`. Tambien se ofrecen workflows en la nube de RunningHub (global y China) y una webapp de un clic.
- Latencia y throughput: no disponible. La model card indica 8 pasos con euler y CFG 1.0, sin cifras de tiempo por imagen.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la informacion proporcionada. El adaptador es especifico de Krea 2 y no se han encontrado referencias a LoRAs equivalentes de anime a real para el mismo modelo base ni metricas que permitan comparacion.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CROWN-Krea2-Edit-Anime2Real-1to1 | LoRA r64, 435,94 MB | No disponible | No disponible | bespoke-lora-license | Hugging Face, RunningHub, Civitai |
| Alternativas | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Licencia personalizada (`bespoke-lora-license`) con enlace a la pagina de Civitai del autor: las condiciones de uso comercial no estan detalladas en la informacion disponible y deben consultarse antes de usarlo en produccion.
- El modelo esta disenado para un unico caso de uso (anime a real) con un modelo base concreto (Krea 2 Turbo/Raw); fuera de ese flujo su comportamiento no esta documentado.
- No hay datos sobre sesgos: el autor menciona explicitamente estructura osea facial de Asia Oriental, lo que puede introducir sesgo etnico en la conversion de personajes.
- Riesgo de alucinacion visual: como todo modelo de difusion, puede inventar detalles en zonas ambiguas de la ilustracion de origen (accesorios, fondos, texto).
- Dependencia estricta de nodos y parametros concretos de ComfyUI (`index_timestep_zero`, `Krea2OstrisEditModelPatch=True`, mu 1.15, CFG 1.0); desviarse de esa configuracion puede degradar el resultado.
- No se especifican idiomas soportados ni comportamiento con prompts en castellano; el prompt de instancia esta en ingles.
- Traccion publica muy baja (1 like, 0 descargas en el momento de la consulta) y fecha de creacion futura respecto a la fecha actual, lo que impide validar su estabilidad en produccion.
- La model card incluye enlaces promocionales a servicios de terceros y a una web externa; no forman parte del modelo y deben tratarse con cautela.

## Enlaces

- Hugging Face: https://huggingface.co/S3ckn11g0r/CROWN-Krea2-Edit-Anime2Real-1to1
- Modelo base: https://huggingface.co/krea/Krea-2-Turbo
- Pagina oficial en Civitai: https://civitai.com/models/3046363
- Perfil del autor en Civitai (licencia): https://civitai.com/user/NineCrowns
- RunningHub Global, modelo: https://www.runninghub.ai/model/public/2120440913309995010
- RunningHub Global, workflow ComfyUI: https://www.runninghub.ai/workflow/2120530215999283201
- RunningHub Global, webapp: https://www.runninghub.ai/ai-detail/2120530283631296513
- RunningHub China, modelo: https://www.runninghub.cn/model/public/2120453719623036929
- RunningHub China, workflow: https://www.runninghub.cn/workflow/2120527901178290178
- RunningHub China, webapp: https://www.runninghub.cn/ai-detail/2120528007361294337

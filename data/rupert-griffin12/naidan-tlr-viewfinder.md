# Rupert-Griffin12/Naidan-TLR-Viewfinder

## Resumen

Naidan-TLR-Viewfinder (双反取景器 · TLR Viewfinder) es un LoRA de un solo archivo para modelos de difusion de texto a imagen, desarrollado por Rupert-Griffin12 dentro de la serie Naidan dedicada a efectos de camara y optica. El LoRA ensena al modelo base a generar imagenes vistas a traves del visor de una camara de doble objetivo (twin-lens reflex, TLR): una pantalla de vidrio esmerilado cuadrada con rejilla fina y lineas de enfoque, rodeada por un marco oscuro, con el sujeto situado en el centro o bajo un foco de luz. El problema que resuelve es puramente artistico y estilistico: reproducir de forma controlada un encuadre y una textura optica muy concretos que un modelo base generico no suele producir por si solo.

El activo publicado ocupa 148,7 MB (`tlrviewfinder_moss--v3510385.safetensors`), esta pensado para ComfyUI y la libreria `diffusion-single-file`, y se ha entrenado y validado sobre el modelo base MOSS Image (`MOSS MIX_V2` en bf16). Su codigo de activacion es `tlrviewfinder`. Aunque el LoRA puede teoricamente anadirse a otros checkpoints de difusion, el propio autor indica que el mejor resultado se obtiene sobre la base MOSS.

En el periodo analizado el repositorio registra apenas 12 descargas y 1 like, fue creado el 29 de diciembre de 2026 y actualizado el 31 de diciembre de 2026. Se trata, por tanto, de una pieza de nicho, orientada a creadores de imagen, no de un modelo de proposito general: util para produccion visual y exploracion estetica, no como modelo textual o de razonamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre un modelo base de difusion texto-a-imagen (MOSS Image / `MOSS MIX_V2` bf16) |
| Parametros totales | No disponible (LoRA; el archivo publicado pesa 148,7 MB, no se detalla el numero de parametros entrenados) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (no aplica a un LoRA de difusion) |
| Tipos de cuantizacion | No disponible (el artefacto esta en safetensors; la cuantizacion depende del modelo base, no del LoRA) |
| Idiomas soportados | Zh (chino) y en (ingles) |
| Licencia | MITNC-1.0 (`license: other`), con exclusion de Anthropic y partes relacionadas segun la seccion 2 |
| Formato de pesos | Safetensors (archivo unico `tlrviewfinder_moss--v3510385.safetensors`) |

Parametros de inferencia recomendados recogidos en la model card:

| Version | Checkpoint de prueba | LoRA | Steps | CFG | Sampler · Schedule |
|---|---|---|---|---|---|
| MOSS Image | `pornmasterMoss_mix_v2_bf16` | 1 | 35 | 3 | er_sde · simple |

## Arquitectura y entrenamiento

El repositorio no contiene un modelo completo, sino un adaptador de bajo rango (LoRA) para un modelo de difusion texto-a-imagen. La arquitectura subyacente es, por tanto, la del modelo base MOSS Image (probablemente un difusion transformer con codificacion de texto; no se detalla la configuracion interna en la informacion disponible). El LoRA se carga como un archivo safetensors unico compatible con ComfyUI y con la libreria `diffusion-single-file`. Destaca el uso de un unico archivo autocontenido con instrucciones y parametros de ejemplo claramente documentados, lo cual reduce el coste de integracion para usuarios de ComfyUI.

No se han publicado datos sobre el numero de tokens o de imagenes utilizadas en el entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de ajuste fino (DreamBooth, LoRA clasico, LyCORIS, etc.). Tampoco se detalla la estrategia de entrenamiento (learning rate, batch, resolucion de entrenamiento, pasos). La model card se limita a documentar el efecto visual buscado, el prompt de activacion y los parametros de muestreo validados. Se trata, por tanto, de un adaptador de uso artistico, entrenado de forma empirica sobre un checkpoint concreto.

## Capacidades

- Generacion de imagenes en estilo "vista a traves del visor de una camara TLR": pantalla de vidrio esmerilado cuadrada con rejilla fina, lineas de enfoque y marco oscuro alrededor.
- Composicion fotografica especifica: el sujeto queda en el centro o bajo un foco de luz, simulando la observacion de un sujeto a traves de la optica de la camara.
- Prompt bilingue: instrucciones en chino e ingles, con una plantilla recomendada (`tlrviewfinder` + descripcion del sujeto + frase de la pantalla de vidrio).
- Compatible con ComfyUI y con formatos single-file; el peso recomendado del LoRA es 0.8-1.0.
- Capacidad adulta: la model card indica explicitamente que funciona para escenas de adultos.
- Se puede combinar con otros LoRA (la model card marca con "+" los ejemplos que llevan LoRAs adicionales).
- No ofrece capacidades de texto, codigo, razonamiento, tool calling, agentes, vision, audio ni thinking; es exclusivamente un adaptador de imagen.

## Casos de uso

- **Fotografia artistica de epoca**: generar retratos y escenas con estetica de visor de camara TLR para proyectos editoriales o serie de autor; el LoRA reproduce con fidelidad la pantalla de vidrio esmerilado y el marco oscuro caracteristicos.
- **Mockups de producto para una camara TLR**: ilustraciones de producto o cabeceras web donde aparece la camara real vista por su propio visor, integrando el resultado en material de marketing visual.
- **Ilustracion narrativa y portadas**: escenas "a traves de una camara" para portadas de novela, revistas o capitulos de webcomic, con una estetica coherente y reconocible.
- **Tableros de inspiracion y guiones visuales**: generacion rapida de frames con un mismo encuadre optico para preparar storyboards de una produccion que quiera emular una camara TLR.
- **Contenido para ComfyUI en pipelines propios**: el LoRA se integra como nodo adicional dentro de un grafo de ComfyUI, permitiendo encadenar otros LoRA (por ejemplo de personaje o de estilo) y mantener el efecto optico.
- **Series tematicas de creadores**: la serie Naidan agrupa varios LoRA de efectos opticos (espejo convexo, bokeh en espiral, iridiscencia de prisma, ojo de pez, anaglifo 3D); este adaptador permite construir colecciones de imagenes consistentes combinando varios efectos.
- **Investigacion sobre anadidos estilisticos**: como ejemplo reproducible de entrenamiento de LoRA sobre un modelo de difusion, resultando util para estudios de composicion y del efecto de los tokens de activacion en la generacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. No aplica FID, CLIP-score ni metricas similares; la model card solo documenta una receta de muestreo validada (MOSS MIX_V2 bf16, 35 pasos, CFG 3, sampler er_sde, schedule simple).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Como referencia general, un LoRA de 148,7 MB se anade a un modelo base de difusion que es quien determina la VRAM; el propio LoRA apenas anade unos cientos de MB.
- GPU recomendadas: no especificadas por el autor. Para el modelo base MOSS, se estila requerir GPUs de gama alta (A100/H100) en bf16; en consumer, una RTX 4090 o similar suele ser suficiente para inferencia a 1024-2048 px, aunque el autor no confirma estos datos.
- Cabe en consumer GPU: probablemente si sobre el modelo base cuantizado; no hay confirmacion explicita en la model card.
- Opciones de despliegue: ComfyUI (libreria declarada `diffusion-single-file`), otros frontends compatibles con safetensors LoRA; no se documenta vLLM, Ollama, TGI ni llama.cpp (no aplican a difusion).
- Latencia y throughput: no disponibles. Los unicos parametros de rendimiento documentados son los de muestreo: 35 pasos con CFG 3, sampler er_sde y schedule simple.

## Comparativa con modelos similares

| Modelo | Tipo | Tamano | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Naidan-TLR-Viewfinder | LoRA sobre MOSS Image (texto-a-imagen) | 148,7 MB (archivo LoRA) | No aplica / no disponible | MITNC-1.0 (other) | Hugging Face + Civitai |
| Naidan-Convex Mirror (Rupert-Griffin12) | LoRA de efectos opticos | No disponible | No aplica | No disponible | Hugging Face |
| Naidan-Swirly Bokeh Lens (Rupert-Griffin12) | LoRA de efectos opticos | No disponible | No aplica | No disponible | Hugging Face |
| Naidan-Prism Rainbow Lens (Rupert-Griffin12) | LoRA de efectos opticos | No disponible | No aplica | No disponible | Hugging Face |
| LoRA genericos sobre SDXL / MOSS | LoRA de estilo o encuadre | Variable | No aplica | Dependente | Hugging Face, Civitai |

Los modelos comparables de la misma categoria son otros LoRA de la serie Naidan (espejo convexo, bokeh en espiral, iridiscencia de prisma, ojo de pez, anaglifo 3D), todos con autor comun, licencia similar y orientados a efectos opticos. Las comparativas cuantitativas (tamano de archivo, pasos, estilo) no estan disponibles para todos ellos. Frente a LoRA genericos de encuadre sobre SDXL o MOSS, TLR-Viewfinder es especifico: el efecto de visor TLR se activa con la palabra `tlrviewfinder` y con una plantilla de prompt documentada.

## Limitaciones y advertencias

- **Sesgos conocidos**: no se han documentado en la model card; el adaptador esta orientado a un estilo fotografico concreto y hereda los sesgos del modelo base, no documentados.
- **Riesgo de alucinacion**: alto en un modelo de difusion respecto a coherencia detalle a detalle (manos, tipografia, texto en pantalla, numero de objetos); no se han publicado estudios al respecto para este LoRA.
- **Limitaciones de contexto e idioma**: soporta zh y en; no se ha evaluado con prompts en castellano ni en otros idiomas. La propia model card usa instrucciones en chino e ingles.
- **Restricciones de licencia**: MITNC-1.0 incluye una clausula de exclusion de Anthropic y partes relacionadas (seccion 2); antes de un uso comercial conviene revisar el texto completo de la licencia. El LoRA no reemplaza las licencias del modelo base ni de terceros, que permanecen vigentes.
- **Dependencia del modelo base**: el autor recomienda la base MOSS Image `MOSS MIX_V2` bf16; en otros checkpoints el efecto puede ser debil o nulo. La imagen de prueba se genero con ese checkpoint concreto.
- **Parametros de muestreo**: los unicos validados son 35 pasos, CFG 3, er_sde/simple y LoRA 0.8-1.0. Otros valores pueden degradar el resultado; el LoRA no garantiza esa receta.
- **Estabilidad y soporte**: es un proyecto de un autor individual, con 12 descargas y 1 like en el momento consultado; no hay hoja de ruta, issues activos ni garantia de mantenimiento. Conviene fijar el commit o hash (`SHA256SUMS.txt`) en produccion.
- **Contenido para adultos**: la model card menciona explicitamente que funciona para escenas para adultos; las politicas de plataforma y sistemas de moderacion deben aplicarse en consecuencia.
- **Integracion**: es un LoRA, no un generador autonomo; requiere un pipeline completo (checkpoint, VAE, text encoders) y no debe tratarse como un modelo de lenguaje ni de razonamiento.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/Rupert-Griffin12/Naidan-TLR-Viewfinder
- Archivo de pesos: https://huggingface.co/Rupert-Griffin12/Naidan-TLR-Viewfinder/resolve/main/tlrviewfinder_moss--v3510385.safetensors?download=true
- Licencia: https://huggingface.co/Rupert-Griffin12/Naidan-TLR-Viewfinder/blob/main/LICENSE
- Sumas SHA-256: https://huggingface.co/Rupert-Griffin12/Naidan-TLR-Viewfinder/blob/main/SHA256SUMS.txt
- Portafolio del autor: https://rupert-griffin12-naidan-portfolio.static.hf.space/
- Guia de uso: https://rupert-griffin12-naidan-portfolio.static.hf.space/#/guide
- Serie de camara y realismo: https://rupert-griffin12-naidan-portfolio.static.hf.space/#/series/camera
- Serie de espejos y efectos opticos: https://rupert-griffin12-naidan-portfolio.static.hf.space/#/series/camera/camera-optics
- Version MOSS Image (v3510385): https://rupert-griffin12-naidan-portfolio.static.hf.space/#/v/3510385
- Estadisticas: https://rupert-griffin12-naidan-portfolio.static.hf.space/#/stats?work=3079291
- Pagina original en Civitai: https://civitai.com/models/3079291
- Ejemplo 01: https://rupert-griffin12-naidan-portfolio.static.hf.space/examples/151713962.jpg
- Ejemplo 02: https://rupert-griffin12-naidan-portfolio.static.hf.space/examples/151713949.jpg
- Ejemplo 03: https://rupert-griffin12-naidan-portfolio.static.hf.space/examples/151713956.jpg
- Ejemplo 04: https://rupert-griffin12-naidan-portfolio.static.hf.space/examples/151713969.jpg
- Ejemplo 05: https://rupert-griffin12-naidan-portfolio.static.hf.space/examples/151713975.jpg
- Original en Civitai (01): https://civitai.com/images/151713962
- Original en Civitai (02): https://civitai.com/images/151713949
- Original en Civitai (03): https://civitai.com/images/151713956
- Original en Civitai (04): https://civitai.com/images/151713969
- Original en Civitai (05): https://civitai.com/images/151713975
- Convex Mirror (relacionado): https://huggingface.co/Rupert-Griffin12/Naidan-Convex-Mirror
- Swirly Bokeh Lens (relacionado): https://huggingface.co/Rupert-Griffin12/Naidan-Swirly-Bokeh-Lens
- Prism Rainbow Lens (relacionado): https://huggingface.co/Rupert-Griffin12/Naidan-Prism-Rainbow-Lens
- Lomo Fisheye Film (relacionado): https://huggingface.co/Rupert-Griffin12/Naidan-Lomo-Fisheye-Film
- Anaglyph 3D (relacionado): https://huggingface.co/Rupert-Griffin12/Naidan-Anaglyph-3D
- Coleccion HF: https://huggingface.co/collections/Rupert-Griffin12/naidan-02-camera-and-realism-6b339c80b42b7565341de3d1

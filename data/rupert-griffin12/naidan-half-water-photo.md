# Rupert-Griffin12/Naidan-Half-Water-Photo

## Resumen
Naidan-Half-Water-Photo es un LoRA de generacion de imagen (text-to-image) publicado por Rupert-Griffin12 (marca artistica Naidan) para fotografias de plano partido en la linea de flotacion, el tipo de toma que se obtiene con una carcasa semisumergida: una linea de agua cruza el encuadre, con personas y cielo por encima y piernas, pies y fondo de arena o roca por debajo. El problema que resuelve es la composicion consistente de esa doble escena acuatica, algo que los checkpoints base suelen separar mal en una unica imagen. El paquete incluye dos variantes del mismo LoRA, una para Krea 2 (234,7 MB) y otra para MOSS Image (148,7 MB), con prompts de apertura y parametros de muestreo documentados por el autor. Es relevante ahora por su publicacion reciente (repositorio creado el 29 de diciembre de 2026) y por su licencia MITNC-1.0, que excluye a Anthropic y a las partes que define en su seccion 2. El repositorio ocupa 0,4 GB en total.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre modelos de difusion text-to-image (Krea 2 y MOSS Image); arquitectura interna del LoRA no disponible |
| Parametros totales | no disponible |
| Parametros activos | no aplica |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | safetensors (pesos completos del LoRA); no se documentan cuantizaciones |
| Idiomas soportados | zh, en |
| Licencia | MITNC-1.0 (licencia personalizada, con exclusiones en la seccion 2) |
| Formato de pesos | safetensors (diffusion-single-file) |

## Arquitectura y entrenamiento
Se trata de un LoRA, es decir, un adaptador de bajo rango que se carga sobre un checkpoint base de difusion en lugar de ser un modelo completo. El autor publica dos archivos: `halfwaterphoto_krea2--v3486697.safetensors` (234,7 MB) para la familia Krea 2 y `halfwaterphoto_moss--v3486679.safetensors` (148,7 MB) para MOSS Image. No se documentan en la informacion disponible el numero de tokens de imagen, la composicion del dataset de entrenamiento, el rango del LoRA ni si hubo etapas de refinamiento.

El entrenamiento se estructura mediante un prompt de apertura obligatorio en lugar de una palabra clave: la primera frase debe empezar por «Split-level photograph of» para describir la parte sobre el agua y la segunda por «Below the surface,», «Beneath the surface,» o «Underwater,» para describir piernas, pies y fondo. No hay trigger word. El LoRA se aplica con intensidad 1.

## Capacidades
- Generacion de imagenes text-to-image en modelos de difusion compatibles (Krea 2 y MOSS Image).
- Control de una composicion especifica: plano partido por la linea de flotacion con escena aerea y subacuatica simultaneas.
- Encaje con herramientas de nodos: etiquetado para ComfyUI.
- Prompts bilingues (zh/en) con estructura de dos frases tras el opener de entrenamiento.
- Escenarios variados mencionados por el autor: calas, lagos, arroyos y piscinas.
- Composicion por contraste: escena calma arriba frente a otra accion debajo.
- Integracion con otros LoRA (el autor marca con «+» las imagenes de ejemplo que los usan).
- Inpainting, control por pose, tool calling o agentes: no disponibles en un LoRA de este tipo.

## Casos de uso
- Ilustracion editorial de buceo y deportes acuaticos: genera una portada con la linea de flotacion cruzando la imagen y el fondo de arena bajo el agua, usando el opener «Split-level photograph of» seguido de la descripcion subacuatica.
- Banque de imagenes para pistolas/piscinas y turismo: crear variaciones de una cala o piscina con personas por encima del agua y detalle del fondo, utiles para fichas de producto o catalogos.
- Prototipado de escenas para produccion audiovisual: previsualizar planos partidos antes de rodaje o de render 3D, con parametros registrados (8 pasos, CFG 1, euler/simple en Krea 2; 35 pasos, CFG 3, er_sde/simple en MOSS).
- Contenido para redes de actividades nauticas: composiciones de kayak, snorkel o baño mezclando contrastes entre la superficie y el lecho marino, con dos frases para controlar cada mitad.
- Flujos ComfyUI con mezcla de LoRA: combinar este adaptador con otros de la coleccion Naidan (por ejemplo, Underwater Action Cam) para escenas subacuaticas con mas control de estilo.
- Material para educacion ambiental: ilustrar la diferencia entre la superficie y el fondo marino con encuadres que muestren ambos planos de forma explicita.
- Iteracion rapida de prompts: usar los ejemplos publicados con instrucciones bilingues y ajustar la intensidad del LoRA para variar el equilibrio entre estilo fotografico y el estilo del modelo base.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM para inferencia: no disponible de forma directa; depende del checkpoint base. El LoRA anade poco consumo adicional (234,7 MB en Krea 2 o 148,7 MB en MOSS Image en fp16, y aproximadamente la mitad si se guarda en fp8/bf16 segun el formato).
- GPU recomendadas: no disponibles; el modelo concreto base (Krea 2 o MOSS Image) requiere consultar su propia documentacion.
- Cabe en GPU de consumo: no disponible; el limite lo marca el checkpoint base, no el LoRA.
- Despliegue: ComfyUI (etiqueta oficial); compatible con pipelines que carguen LoRA en safetensors sobre el modelo base. vLLM, llama.cpp, TGI u Ollama no aplican a modelos de difusion de imagen.
- Latencia y throughput: no disponibles. Los pasos publicados por el autor son 8 pasos para Krea 2 y 35 pasos para MOSS Image, con sampler y schedule especificados.

## Comparativa con modelos similares

| Modelo | Tipo | Tamaño | Contexto / pasos | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Naidan-Half-Water-Photo | LoRA de fotografia de plano partido | 234,7 MB (Krea 2) / 148,7 MB (MOSS) | 8 pasos (Krea 2) / 35 pasos (MOSS) | MITNC-1.0 | Hugging Face y Civitai |
| Naidan-Underwater-Action-Cam | LoRA subacuatico del mismo autor | no disponible | no disponible | no disponible | Hugging Face |
| Modelos base Krea 2 / MOSS Image | Checkpoints base de difusion | no disponible | no disponible | terminos del proveedor base | segun el proveedor |
| Otros LoRA de fotografia acuatica | no disponibles en la informacion | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias
- El LoRA depende completamente de los checkpoints base Krea 2 y MOSS Image; no es un modelo autonomo y las versiones documentadas son darkbeast5C_K2T_bf16 y pornmasterMoss_mix_v2_bf16, que pueden dar estilos no aptos para todos los publicos.
- Sensibilidad al texto: si no se empieza por «Split-level photograph of» y se estructura la segunda frase con «Below the surface,» (o sus equivalentes), la composicion partida puede degradarse.
- Riesgo de alucinacion visual y errores anatomicos en el agua: la generacion de cuerpos bajo el agua y detalles del lecho puede fallar, algo esperado en modelos de difusion.
- Idioma de prompts restringido a las variantes documentadas (en y zh); el soporte real en otros idiomas no esta documentado.
- Licencia MITNC-1.0 con exclusiones: la seccion 2 excluye a Anthropic y a las partes que el texto define. Requiere revisarla antes de un uso comercial o en entornos corporativos; ademas, los derechos de terceros y los terminos de los modelos base siguen vigentes.
- Fecha de creacion muy reciente (29 de diciembre de 2026), con solo 25 descargas y 1 like: poca validacion de la comunidad.
- Documentacion tecnica escasa: faltan parametros, dataset de entrenamiento, rango del LoRA y resultados cuantitativos.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/Rupert-Griffin12/Naidan-Half-Water-Photo
- Licencia MITNC-1.0: https://huggingface.co/Rupert-Griffin12/Naidan-Half-Water-Photo/blob/main/LICENSE
- Sumas SHA-256: https://huggingface.co/Rupert-Griffin12/Naidan-Half-Water-Photo/blob/main/SHA256SUMS.txt
- Archivo Krea 2: https://huggingface.co/Rupert-Griffin12/Naidan-Half-Water-Photo/resolve/main/halfwaterphoto_krea2--v3486697.safetensors?download=true
- Archivo MOSS Image: https://huggingface.co/Rupert-Griffin12/Naidan-Half-Water-Photo/resolve/main/halfwaterphoto_moss--v3486679.safetensors?download=true
- Guia de uso: https://rupert-griffin12-naidan-portfolio.static.hf.space/#/guide
- Portafolio de Naidan: https://rupert-griffin12-naidan-portfolio.static.hf.space/
- Serie Camera & Realism: https://rupert-griffin12-naidan-portfolio.static.hf.space/#/series/camera
- Serie Waterline & underwater: https://rupert-griffin12-naidan-portfolio.static.hf.space/#/series/camera/camera-water
- Estadisticas de descargas: https://rupert-griffin12-naidan-portfolio.static.hf.space/#/stats?work=3063055
- Version Krea 2 en el portafolio: https://rupert-griffin12-naidan-portfolio.static.hf.space/#/v/3486697
- Version MOSS Image en el portafolio: https://rupert-griffin12-naidan-portfolio.static.hf.space/#/v/3486679
- Ficha original en Civitai: https://civitai.com/models/3063055
- Civitai, version Krea 2: https://civitai.com/models/3063055?modelVersionId=3486697
- Civitai, version MOSS Image: https://civitai.com/models/3063055?modelVersionId=3486679
- Ejemplos en Civitai: https://civitai.com/images/150035713 , https://civitai.com/images/150035036 , https://civitai.com/images/150035755
- Modelo relacionado: https://huggingface.co/Rupert-Griffin12/Naidan-Underwater-Action-Cam
- Coleccion Naidan 02 Camera and Realism: https://huggingface.co/collections/Rupert-Griffin12/naidan-02-camera-and-realism-6b339c80b42b7565341de3d1

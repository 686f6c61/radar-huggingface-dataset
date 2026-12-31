# Rupert-Griffin12/Naidan-Home-DV

## Resumen

Naidan-Home-DV (tambien conocido como "家庭录像带 · Home DV") es un LoRA para modelos de difusion de texto a imagen, publicado por Rupert-Griffin12 dentro de su serie Naidan de estilos fotograficos retro. Su proposito es reproducir la estetica de las cintas de videocamara doméstica de los anos 2000: encuadre 4:3, detalle suave, sombras con ruido, altas luces con halo, dominante amarilla calida y marca de fecha blanca en la esquina inferior derecha.

Se distribuye como archivo unico en formato safetensors (single-file) compatible con ComfyUI, con dos variantes segun el modelo base: una para Krea 2 (234,7 MB) y otra para MOSS Image (148,7 MB). Ambas se activan con la palabra clave `homedv2000`. El repo ocupa 0,4 GB en total y se publica bajo licencia MITNC-1.0, que excluye a Anthropic y partes relacionadas de su clausula 2.

Es relevante porque cubre un nicho muy concreto —realismo de video domestico analogico con control de fecha y camara— sin necesidad de entrenar un modelo completo, y ofrece parametros de inferencia documentados (steps, CFG, sampler) para cada checkpoint base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre modelo de difusion texto a imagen (single-file); arquitectura del modelo base no disponible |
| Parametros totales | No disponible (pesos del LoRA: 234,7 MB Krea 2 / 148,7 MB MOSS Image) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No aplica (modelo de imagen) |
| Tipos de cuantizacion | No disponible (safetensors; la cuantizacion la determina el checkpoint base) |
| Idiomas soportados | chino (zh) e ingles (en) |
| Licencia | MITNC-1.0 (tipo "other"; exclusion de Anthropic y partes definidas en clausula 2) |
| Formato de pesos | safetensors (diffusion-single-file, compatible con ComfyUI) |

## Arquitectura y entrenamiento

Se trata de un LoRA de estilo, no de un modelo de difusion completo. Se aplica sobre checkpoints existentes (Krea 2 y MOSS Image) para modular el comportamiento del modelo base sin reentrenarlo. La model card no documenta la arquitectura del LoRA ni la del checkpoint base, ni el numero de tokens, la composicion del dataset ni si hubo RLHF o DPO.

La documentacion del autor se centra en la parte aplicada: describe el look objetivo (fotograma 4:3, grano y ruido de video, fecha en la esquina inferior derecha) y recomienda una estructura de prompt concreta (iniciar con `homedv2000,`, describir primero la posicion de camara y el objeto en primer plano, luego edad, aspecto y accion de cada persona, y cerrar con "home DV video still, soft detail, slight video noise, white date stamp at the lower right"). Acertadamente advierte que no conviene escribir "camcorder" o "camera" en el prompt, porque el dispositivo aparece en el encuadre. No se proporcionan datasets ni hiperparametros de entrenamiento.

## Capacidades

- Generacion de imagenes texto a imagen con estetica de videocamara domestica de los anos 2000.
- Control de la fecha impresa en pantalla (marca de fecha blanca, esquina inferior derecha).
- Control del encuadre y del angulo (plano contrapicado, primer plano, subjetivo de primera persona).
- Personas con edad coalisable en el prompt ("an adult man aged 23") y poses dirigidas.
- Iluminacion distinguible interior (luz de bordo que aplana la piel frente a luz calida de lampara) y exterior (sol duro, cielo ligeramente sobreexpuesto).
- Dos variantes de checkpoint base: Krea 2 y MOSS Image.
- Integracion con ComfyUI y combinacion con otros LoRA (los ejemplos de Krea 2 y MOSS Image llevan otros LoRA cargados).
- No soporta texto en general, razonamiento, codigo, tool calling, agentes ni multimodalidad de entrada; es un LoRA de imagen.

## Casos de uso

- Recreacion de imagenes de recuerdo familiar falsas para proyectos narrativos: recrear fotogramas de video domestico de los 2000 con fecha incrustada, para ficcion, cortos o ilustracion, manteniendo coherencia de aspecto entre planos.
- Direccion de arte para series o cortometrajes ambientados en los anos 2000: generar fotogramas de referencia con el look de cinta de videocamara (4:3, ruido, dominante amarilla) para calibrar color y textura antes del rodaje.
- Prototipado de utillaje visual con control de fecha: la marca de fecha configurable permite marcar temporalmente la escena (por ejemplo, 2000 frente a 2005) para estudiar el salto estetico.
- Efecto de camara en subjetivo: los ejemplos documentados permiten planos subjetivos donde solo entra una parte pequeña del cuerpo del camarografo, util para ficcion en primera persona.
- Generacion de material para archivo documental simulado o exposiciones sobre cultura visual domestica: construir una serie coherente de imagenes con la misma textura de cinta y fecha.
- Integracion en flujos de ComfyUI para produccion de storyboards: cargar el LoRA con su checkpoint base y los parametros documentados (Krea 2: 8 pasos, CFG 1, Euler/simple; MOSS Image: 50 pasos, CFG 3, Euler/sgm_uniform) para iterar rapidamente entre variantes.
- Combinacion con LoRA de realismo a bajo peso cuando el resultado queda demasiado suavizado, segun indica el propio autor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM: no disponible en la informacion del repo. Depende del checkpoint base (Krea 2 o MOSS Image) y de su cuantizacion; el LoRA en si solo anade 149-235 MB de pesos.
- GPU recomendadas: no disponibles para los checkpoints base en la ficha.
- Ajuste en GPU de consumo: no confirmado; al ser LoRAs de 0,15-0,23 GB no presentan problema de memoria propio, pero la inferencia depende del modelo completo.
- Despliegue: ComfyUI (etiqueta explicita `comfyui`) y otros runners que carguen single-file safetensors para difusion; no se documentan vLLM, llama.cpp, Ollama ni TGI (son para LLM y no aplican).
- Latencia y rendimiento: no disponibles. Parametros de muestreo documentados: Krea 2 con 8 pasos, CFG 1, Euler/simple; MOSS Image con 50 pasos, CFG 3, Euler/sgm_uniform.

## Comparativa con modelos similares

| Modelo | Tipo | Checkpoint base | Trigger / variante | Tamano | Licencia |
|---|---|---|---|---|---|
| Naidan-Home-DV | LoRA de estilo | Krea 2 y MOSS Image | `homedv2000` | 234,7 MB / 148,7 MB | MITNC-1.0 |
| Naidan-Early-Camera-Phone | LoRA de estilo relacionado | no disponible | no disponible | no disponible | no disponible |
| Naidan-Webcam-Style | LoRA de estilo relacionado | no disponible | no disponible | no disponible | no disponible |
| Naidan-Game-Boy-Camera | LoRA de estilo relacionado | no disponible | no disponible | no disponible | no disponible |

No hay datos de rendimiento ni de parametros de los modelos base en la informacion disponible.

## Limitaciones y advertencias

- Riesgo de que el dispositivo aparezca en el encuadre si se incluyen palabras como "camcorder" o "camera" en el prompt; el autor lo advierte explicitamente.
- Resultado potencialmente demasiado suavizado según el checkpoint base; se recomienda combinar con un LoRA de realismo a bajo peso.
- La composicion de los datos de entrenamiento no esta documentada, por lo que pueden reproducirse sesgos propios del modelo base y del dataset usado para el LoRA.
- La licencia MITNC-1.0 es no estándar y excluye explicitamente a Anthropic y partes relacionadas (clausula 2); conviene revisar el texto completo antes de uso comercial.
- Los derechos de terceros y los terminos de las licencias superiores de los checkpoints base (Krea 2, MOSS Image) siguen aplicando; el LoRA no los sustituye.
- Los idiomas documentados son chino e ingles; el rendimiento de los prompts en otros idiomas no esta verificado.
- No hay benchmarks publicados; cualquier afirmacion sobre calidad debe basarse en las muestras de la model card.
- Es un LoRA de estilo de un solo efecto; no es un modelo generalista y no puede usarse sin el checkpoint base correspondiente.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Rupert-Griffin12/Naidan-Home-DV
- Licencia: https://huggingface.co/Rupert-Griffin12/Naidan-Home-DV/blob/main/LICENSE
- SHA-256 de pesos: https://huggingface.co/Rupert-Griffin12/Naidan-Home-DV/blob/main/SHA256SUMS.txt
- Guia de uso: https://rupert-griffin12-naidan-portfolio.static.hf.space/#/guide
- Estadisticas de descargas: https://rupert-griffin12-naidan-portfolio.static.hf.space/#/stats?work=3030662
- Serie camara y realismo: https://rupert-griffin12-naidan-portfolio.static.hf.space/#/series/camera
- Serie dispositivos retro y video: https://rupert-griffin12-naidan-portfolio.static.hf.space/#/series/camera/camera-devices
- Version Krea 2: https://rupert-griffin12-naidan-portfolio.static.hf.space/#/v/3453955
- Version MOSS Image: https://rupert-griffin12-naidan-portfolio.static.hf.space/#/v/3442817
- Civitai, listado original: https://civitai.com/models/3030662
- Civitai, version Krea 2: https://civitai.com/models/3030662?modelVersionId=3453955
- Civitai, version MOSS Image: https://civitai.com/models/3030662?modelVersionId=3442817
- Ejemplos Civitai: https://civitai.com/images/148089517 , https://civitai.com/images/147517146 , https://civitai.com/images/147517139 , https://civitai.com/images/147517145
- Portfolio de Naidan: https://rupert-griffin12-naidan-portfolio.static.hf.space/
- Coleccion Hugging Face: https://huggingface.co/collections/Rupert-Griffin12/naidan-02-camera-and-realism-6b339c80b42b7565341de3d1
- Obras relacionadas: https://huggingface.co/Rupert-Griffin12/Naidan-Early-Camera-Phone , https://huggingface.co/Rupert-Griffin12/Naidan-Webcam-Style , https://huggingface.co/Rupert-Griffin12/Naidan-Game-Boy-Camera

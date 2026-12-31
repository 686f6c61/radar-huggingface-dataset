# Rupert-Griffin12/Naidan-Public

## Resumen

Naidan-Public (titulado "双栏人物对照 · Public", o "comparativa de personaje en dos paneles · Public") es un LoRA de un solo archivo para generación de imágenes texto-a-imagen, publicado por el usuario Rupert-Griffin12. No es un modelo base: es un adaptador de bajo rango de 148,7 MB que se aplica sobre checkpoints de la familia MOSS Image para producir una composición concreta en una sola imagen cuadrada dividida en dos mitades verticales, con un retrato formal tipo carné de identidad a la izquierda y una escena cándida de la misma persona ficticia a la derecha.

El adaptador está pensado para el ecosistema ComfyUI y se distribuye en formato safetensors de archivo único (librería `diffusion-single-file`), con una palabra de activación explícita (`publicprivate`) y un peso de LoRA recomendado de 0,5. Su interés radica en que resuelve con un único adaptador un problema de consistencia de identidad entre dos paneles de iluminación, encuadre y contexto radicalmente distintos, algo que normalmente exige pipelines de inpainting o edición por regiones.

El repositorio es pequeño (0,1 GB) y de uso muy minoritario: 14 descargas y 1 like desde su creación el 29 de diciembre de 2026. Su licencia es una licencia personalizada (MITNC-1.0) que excluye explícitamente a Anthropic y a las partes relacionadas que define su sección 2.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre modelo de difusión texto-a-imagen; checkpoint base no incluido |
| Parametros totales | No disponible (el peso del archivo es 148,7 MB en safetensors; no se declara el número de parámetros) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No aplica (modelo de imagen) |
| Tipos de cuantizacion | No disponible; se distribuye un único archivo safetensors en precisión de entrenamiento (no se especifica bf16/fp16) |
| Idiomas soportados | Chino (zh) e inglés (en) para las indicaciones de texto |
| Licencia | MITNC-1.0 (licencia personalizada, con exclusión de Anthropic y partes relacionadas según la sección 2) |
| Formato de pesos | safetensors (archivo único, `publicprivate--v3452490.safetensors`) |

## Arquitectura y entrenamiento

Se trata de un LoRA, es decir, un conjunto de matrices de bajo rango inyectadas en las capas de atención y proyección de un modelo de difusión de texto a imagen. La model card no documenta la arquitectura del checkpoint base, ni el rango del LoRA, ni sobre qué módulos se aplica, ni el número de tokens o imágenes de entrenamiento, ni si hubo técnicas de ajuste como DPO o RLHF. Tampoco se indica el modelo MOSS Image concreto contra el que se entrenó, aunque la versión publicada está etiquetada como `v3452490` y los ejemplos se generaron con el checkpoint `fineviewMOSS_moss3DEEPSICK_bf16`.

La configuración de referencia registrada en la model card para las imágenes de muestra es: 25 pasos de muestreo, sampler `res_multistep` con schedule `simple`, CFG no especificado (aparece como guion, es decir, no disponible o ambiguo) y peso de LoRA 0,5. Las muestras llevan además otros LoRA cargados en paralelo, por lo que el peso 0,5 refleja únicamente este archivo. El modo de uso documentado consiste en abrir la indicación con `publicprivate,` y estructurar el prompt en dos bloques, `Left panel:` y `Right panel:`, describiendo en cada uno la identidad, la vestimenta, la acción y la fuente de luz, con uno o dos rasgos distintivos (un lunar, una cicatriz, un corte de pelo) repetidos en ambos paneles para forzar la consistencia de identidad.

## Capacidades

- Generación de imágenes texto-a-imagen en composición de doble panel vertical (retrato formal a la izquierda, escena casual a la derecha) en un único paso de muestreo.
- Consistencia de identidad entre paneles mediante repetición de rasgos faciales en la indicación.
- Control de la iluminación por panel: luz plana de estudio con fondo azul pálido a la izquierda, luz deficiente de fotografía de móvil a la derecha.
- Palabra de activación dedicada (`publicprivate`) y peso de LoRA ajustable (valor recomendado 0,5).
- Indicaciones en chino e inglés, en línea con la orientación bilingüe de la model card.
- Compatible con ComfyUI y con el formato de archivo único de adaptadores de difusión.
- Capacidad de combinarse con otros LoRA en la misma generación, según se documenta en las muestras publicadas.
- No dispone de soporte de tool calling, agentes, razonamiento multi-paso, visión, audio ni modo de pensamiento: es un adaptador de imagen.

## Casos de uso

- Creación de fichas de personaje para narrativa y juegos de rol: el adaptador produce en una sola imagen el retrato oficial y la escena cotidiana del mismo personaje, lo que sirve como hoja de referencia visual sin montaje posterior.
- Ilustración editorial de contraste público/privado: permite generar la metáfora visual completa (carné frente a instantánea doméstica) con un único paso y sin composición manual en Photoshop.
- Prototipado de plantillas de interfaz de perfil: dado que la serie "Interfaces" del autor se orienta a tarjetas y fichas de persona, el LoRA sirve para explorar maquetas de pantallas de usuario con dos vistas del mismo sujeto.
- Generación de activos para proyectos de ficción con elenco amplio: al fijar rasgos distintivos por personaje en la indicación, se obtienen pares coherentes de forma reproducible, útil para biblias de personaje.
- Pruebas de evaluación de consistencia de identidad en pipelines de difusión: el formato de dos paneles con iluminaciones controladas permite comparar adaptadores y checkpoints con una métrica visual sencilla.
- Integración en flujos de ComfyUI con otros LoRA: los ejemplos publicados combinan este adaptador con otros al 0,5 de peso, por lo que encaja como capa de composición dentro de grafos ya existentes.
- Generación de material para archivos de caso o informes simulados: la combinación de retrato formal y escena contextual puede usarse en material formativo o de demostración con personajes ficticios.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card únicamente documenta parámetros de muestreo (25 pasos, sampler `res_multistep`, schedule `simple`, peso 0,5, CFG no especificado) y enlaces a imágenes de ejemplo.

## Requisitos de hardware

- VRAM para inferencia: no disponible de forma directa; depende por completo del checkpoint base MOSS Image sobre el que se cargue el LoRA, no del adaptador. El archivo de LoRA ocupa 148,7 MB.
- GPU recomendadas: no disponible; dependen del checkpoint base. Los ejemplos se generaron con `fineviewMOSS_moss3DEEPSICK_bf16`, lo que sugiere que el modelo base se ejecuta en precisión bf16 en GPUs con memoria suficiente para un checkpoint de difusión de gran tamaño.
- GPU de consumo: el LoRA en sí cabe en cualquier GPU, pero el conjunto sólamente es viable en GPUs de consumo si el checkpoint base cabe en VRAM o se ejecuta con cuantización u offload. No se dan cifras concretas.
- Opciones de despliegue: ComfyUI es el entorno documentado (etiqueta `comfyui`, librería `diffusion-single-file`). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo de difusión.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No se dispone de información sobre adaptadores comparables de la misma familia ni de métricas para contrastarlos. La propia colección del autor incluye adaptadores hermanos de la serie "Interfaces" (Player Profile, Person File, Dating Card, GameID, Progress), pero no se aportan especificaciones técnicas ni resultados de ninguno de ellos.

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Naidan-Public (MOSS Image) | LoRA de texto-a-imagen, archivo único | no disponible (148,7 MB de pesos) | no aplica | MITNC-1.0 | 14 descargas, 1 like |
| Naidan-Player-Profile | LoRA de la misma serie | no disponible | no aplica | no disponible | no disponible |
| Naidan-Person-File | LoRA de la misma serie | no disponible | no aplica | no disponible | no disponible |
| Naidan-Progress | LoRA de la misma serie | no disponible | no aplica | no disponible | no disponible |

## Limitaciones y advertencias

- No es un modelo autónomo: requiere descargar por separado el checkpoint base MOSS Image; el LoRA no funciona sin él.
- El CFG no está documentado en los ajustes de ejemplo, lo que dificulta reproducir exactamente las muestras.
- Las imágenes de muestra se generaron con otros LoRA adicionales cargados, de modo que los resultados obtenidos con este adaptador aislado pueden diferir de los publicados.
- Solo se declaran indicaciones en chino e inglés; no hay garantía de comportamiento con otros idiomas.
- Es un adaptador de nicho, orientado a un único encuadre de dos paneles; no es un adaptador de propósito general para estilos ni personajes.
- El contenido de la serie se orienta a personajes ficticios con contraste entre esfera pública y privada; conviene revisar la idoneidad del material generado antes de publicarlo, especialmente en contextos comerciales o institucionales.
- La licencia MITNC-1.0 es una licencia personalizada: su sección 2 excluye a Anthropic y a las partes relacionadas que en ella se definen, y los derechos de terceros y las condiciones de las licencias superiores (incluida la del checkpoint base) siguen aplicando. Es imprescindible revisar el texto de la licencia y la licencia del modelo base antes de cualquier uso comercial.
- Al ser un adaptador entrenado sobre un checkpoint concreto, el comportamiento puede degradarse si se aplica sobre otras versiones de MOSS Image.
- Riesgo de alucinación y sesgos: no hay documentación sobre sesgos demográficos, y el adaptador reproduce los sesgos del checkpoint base y de los datos de entrenamiento, no evaluados en la model card.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Rupert-Griffin12/Naidan-Public
- Licencia: https://huggingface.co/Rupert-Griffin12/Naidan-Public/blob/main/LICENSE
- Sumas de verificación SHA-256: https://huggingface.co/Rupert-Griffin12/Naidan-Public/blob/main/SHA256SUMS.txt
- Peso del LoRA: https://huggingface.co/Rupert-Griffin12/Naidan-Public/resolve/main/publicprivate--v3452490.safetensors
- Portafolio del autor: https://rupert-griffin12-naidan-portfolio.static.hf.space/
- Serie Interfaces: https://rupert-griffin12-naidan-portfolio.static.hf.space/#/series/interfaces
- Página de perfiles y comparativas: https://rupert-griffin12-naidan-portfolio.static.hf.space/#/series/interfaces/interfaces-profile
- Guía de uso: https://rupert-griffin12-naidan-portfolio.static.hf.space/#/guide
- Estadísticas de descarga: https://rupert-griffin12-naidan-portfolio.static.hf.space/#/stats?work=3038080
- Versión MOSS Image: https://rupert-griffin12-naidan-portfolio.static.hf.space/#/v/3452490
- Publicación original en Civitai: https://civitai.com/models/3038080
- Ejemplo en Civitai: https://civitai.com/images/148007840
- Colección de Hugging Face: https://huggingface.co/collections/Rupert-Griffin12/naidan-11-interfaces-6b339df4e85534b53d81794c
- Adaptadores relacionados: https://huggingface.co/Rupert-Griffin12/Naidan-Player-Profile, https://huggingface.co/Rupert-Griffin12/Naidan-Person-File, https://huggingface.co/Rupert-Griffin12/Naidan-Dating-Card, https://huggingface.co/Rupert-Griffin12/Naidan-GameID, https://huggingface.co/Rupert-Griffin12/Naidan-Progress

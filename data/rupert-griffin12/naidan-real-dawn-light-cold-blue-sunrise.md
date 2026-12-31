# Rupert-Griffin12/Naidan-Real-Dawn-Light-Cold-Blue-Sunrise

## Resumen
Naidan-Real-Dawn-Light-Cold-Blue-Sunrise es un LoRA de imagen (text-to-image) desarrollado por Rupert-Griffin12, distribuido como archivo único en `diffusion-single-file` para su uso en ComfyUI. Su propósito es inyectar una iluminación concreta: luz ambiente azul fría con una fina franja cálida (rosa, melocotón y dorado) en el horizonte, es decir, fotografía tomada en el instante en que el sol asoma sobre el horizonte.

El repositorio incluye dos adaptadores derivados del mismo conjunto de datos (100 imágenes de barrios, estaciones, muelles, campos, huertos y campamentos, con y sin personas): una versión para Krea 2 (234,7 MB, safetensors) y otra para MOSS Image (148,7 MB, safetensors), ambas activadas con el texto disparador `realdawnlight` e intensidad recomendada de 1.0.

Es relevante ahora porque ejemplifica el patrón actual de publicación de LoRA reutilizables por checkpoint base (un mismo dataset exportado a dos ecosistemas de inferencia distintos), con trazabilidad de hashes SHA-256, repositorio de muestras en Civitai y página de estadísticas del autor. El repo ocupa 0,4 GB en total.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptadores de bajo rango) sobre checkpoint de difusión; dos variantes: Krea 2 y MOSS Image |
| Parametros totales | no disponible (tamano de fichero: 234,7 MB Krea 2; 148,7 MB MOSS Image) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica; modelo text-to-image) |
| Tipos de cuantizacion | no disponible (los pesos se distribuyen en safetensors; los checkpoint de prueba son bf16) |
| Idiomas soportados | zh, en (prompts) |
| Licencia | `mitnc-1.0` (model card declarada como "other") |
| Formato de pesos | safetensors (archivo único, `diffusion-single-file`) |

## Arquitectura y entrenamiento
Se trata de un LoRA, no de un modelo completo: adaptadores de bajo rango que se cargan sobre un checkpoint base de difusión de imagen. Se publican dos variantes, una para Krea 2 y otra para MOSS Image, ambas entrenadas sobre el mismo dataset de 100 imágenes según las notas de publicación del autor. El rango y el alpha explícitos no se detallan; la intensidad recomendada en ambos casos es LoRA 1.0.

El sujeto de entrenamiento es estrictamente fotográfico y de iluminación: escenas con suelo y distancia cubiertos de niebla ligera, escarcha y rocío en hierba y barandillas, un cielo azul grisáceo dominante y una línea cálida muy fina en el horizonte. Las notas indican que las escenas con personas (incluidas escenas para adultos) mantienen el contraste cálido-frío en la piel. No se documentan datos de tokens, composición exacta del dataset, ni fases de RLHF/DPO (no aplican al caso).

## Capacidades
- Generacion de imagen a partir de texto (text-to-image) mediante LoRA aplicado sobre Krea 2 o MOSS Image.
- Control de iluminacion fotografica: luz ambiente azul fría combinada con luz solar cálida rasante en el horizonte.
- Generacion de niebla ligera, escarcha y rocío, tanto en primer plano como en la distancia.
- Separação cálido-frío controlable en el prompt (luz lateral, contraluz, sol fuera de plano) sobre personas y objetos.
- Activo con la palabra disparadora `realdawnlight`.
- Compatibilidad con ComfyUI (etiqueta `comfyui`) y formato `diffusion-single-file`.
- Prompts en chino e inglés; las descripciones de ejemplo del autor están en ambos idiomas.
- No soporta tool calling, agentes, visión ni razonamiento textual: no es un modelo de lenguaje.

## Casos de uso
- Ilustración editorial y de prensa: generar imágenes de barrios, estaciones o campos al amanecer con una estética coherente de luz azul fría y horizonte cálido, usando `realdawnlight` más la descripción de escena y el reparto cálido-frío.
- Moodboards de producción audiovisual: producir referencias de iluminación para localizaciones y horas del día, con la misma paleta garantizada entre tomas.
- Fondos para aplicaciones y web: crear paisajes (muelles, huertos, campamentos) con niebla y tonos fríos que sirvan como cabeceras o fondos consistentes.
- Pruebas de concepto en ComfyUI: el autor documenta ajustes concretos para cada variante, lo que permite reproducir el look con 8 pasos (Krea 2) o 35 pasos (MOSS Image) y validar resultados rápidamente.
- Escenas con personas en exteriores: la model card señala que el contraste cálido-frío funciona bien sobre piel, lo que permite ilustrar situaciones de frío matutino (tazas humeantes, abrigos) con luz coherente.
- Comparación entre checkpoints base: al compartir dataset las dos variantes, sirve para evaluar cómo responde cada base (Krea 2 frente a MOSS Image) a un mismo concepto de iluminación.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible de forma explícita; el LoRA añade ficheros de 234,7 MB (Krea 2) y 148,7 MB (MOSS Image) sobre el checkpoint base, por lo que el consumo real está dominado por la VRAM del modelo base.
- GPU recomendadas: no disponible. Los ajustes documentados se probaron en bf16 sobre `darkbeast5C_K2T_bf16` y `pornmasterMoss_mix_v2_bf16`, lo que sugiere checkpoints en precisión completa/bf16.
- Cabe en GPU de consumo: no disponible (depende del checkpoint base elegido, no del LoRA).
- Opciones de despliegue: ComfyUI (soporte confirmado por las etiquetas y la librería `diffusion-single-file`); otros entornos de difusión no están documentados.
- Latencia y throughput: no disponible. Ajustes publicados: 8 pasos, CFG 1, Euler / simple (Krea 2) y 35 pasos, CFG 3, er_sde / simple (MOSS Image).

## Comparativa con modelos similares
| Modelo | Tipo | Tamaño | Contexto/uso | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Naidan-Real-Dawn-Light-Cold-Blue-Sunrise — Krea 2 | LoRA | 234,7 MB | Text-to-image, 8 pasos, CFG 1 | mitnc-1.0 | Hugging Face + Civitai (modelVersionId 3510284) |
| Naidan-Real-Dawn-Light-Cold-Blue-Sunrise — MOSS Image | LoRA | 148,7 MB | Text-to-image, 35 pasos, CFG 3 | mitnc-1.0 | Hugging Face + Civitai (modelVersionId 3510322) |
| Otros LoRA de iluminación del mismo autor (Light & Weather) | LoRA | no disponible | Variantes de luz y clima | no disponible | Portfolio del autor |

No se dispone de datos de modelos comparables de otras fuentes en la información proporcionada.

## Limitaciones y advertencias
- Sesgo de composición: el autor advierte de que el sol tiende a situarse justo en el centro del horizonte; hay que pedir explícitamente luz lateral, contraluz o sol fuera de plano para variar.
- Dataset pequeño (100 imágenes) y muy centrado en escenas de amanecer con niebla: la generalización a otros autores, estilos o horas del día no está garantizada.
- Riesgo de alucinación visual y artefactos inherente a la generación por difusión; no hay evaluación publicada de fidelidad.
- Idiomas: prompts documentados en chino e inglés; no hay soporte declarado de castellano.
- Licencia `mitnc-1.0` con nombre propio: conviene revisar el fichero LICENSE enlazado antes de uso comercial, ya que la model card la declara como "other" y no se especifican condiciones en el texto disponible.
- Dependencia estricta del checkpoint base: los ajustes de ejemplo solo están validados con `darkbeast5C_K2T_bf16` y `pornmasterMoss_mix_v2_bf16`; otros checkpoints requieren reajustar pasos, CFG y sampler.
- Las notas de publicación mencionan escenas para adultos; algunas muestras y enlaces a Civitai pueden contener contenido no apto para todos los públicos.
- Repositorio con muy poca tracción (20 descargas, 1 like) y creado dos días antes de esta ficha: sin validación comunitaria extensa.

## Enlaces
- Hugging Face: https://huggingface.co/Rupert-Griffin12/Naidan-Real-Dawn-Light-Cold-Blue-Sunrise
- Licencia: https://huggingface.co/Rupert-Griffin12/Naidan-Real-Dawn-Light-Cold-Blue-Sunrise/blob/main/LICENSE
- Hashes SHA-256: https://huggingface.co/Rupert-Griffin12/Naidan-Real-Dawn-Light-Cold-Blue-Sunrise/blob/main/SHA256SUMS.txt
- Descarga Krea 2: https://huggingface.co/Rupert-Griffin12/Naidan-Real-Dawn-Light-Cold-Blue-Sunrise/resolve/main/realdawnlight_krea2--v3510284.safetensors?download=true
- Descarga MOSS Image: https://huggingface.co/Rupert-Griffin12/Naidan-Real-Dawn-Light-Cold-Blue-Sunrise/resolve/main/realdawnlight_moss--v3510322.safetensors?download=true
- Portfolio del autor (portada): https://rupert-griffin12-naidan-portfolio.static.hf.space/
- Serie Light & Weather: https://rupert-griffin12-naidan-portfolio.static.hf.space/#/series/light
- Subserie Dawn, dusk & neon: https://rupert-griffin12-naidan-portfolio.static.hf.space/#/series/light/light-twilight
- Guía de uso: https://rupert-griffin12-naidan-portfolio.static.hf.space/#/guide
- Estadísticas: https://rupert-griffin12-naidan-portfolio.static.hf.space/#/stats?work=3079232
- Civitai (modelo): https://civitai.com/models/3079232
- Civitai (versión Krea 2): https://civitai.com/models/3079232?modelVersionId=3510284
- Civitai (versión MOSS Image): https://civitai.com/models/3079232?modelVersionId=3510322
- Muestras: https://civitai.com/images/151711135 , https://civitai.com/images/151711159 , https://civitai.com/images/151711189 , https://civitai.com/images/151709221 , https://civitai.com/images/151709279

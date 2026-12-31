# Rupert-Griffin12/Naidan-Illuminated-Manuscript-Fables

## Resumen

Naidan-Illuminated-Manuscript-Fables es un LoRA de estilo para generación de imágenes texto-a-imagen que reproduce la estética de las ilustraciones de manuscritos iluminados medievales: pan de oro, bordes ornamentados, figuras planas y estilizadas, y escenas de fábulas y leyendas protagonizadas por hombres adultos. Lo publica el usuario Rupert-Griffin12 (marca artística «Naidan») dentro de su colección de LoRAs temáticos en Hugging Face, con versiones paralelas para dos checkpoints base distintos: Krea 2 y MOSS Image.

El problema que resuelve es de nicho y muy concreto: obtener de forma reproducible un estilo pictórico medieval coherente (ornamentación, hieratismo, paleta de dorados y azules) sin tener que encadenar decenas de descriptores en el prompt. Se distribuye como archivo único `safetensors` (234,7 MB para Krea 2 y 148,7 MB para MOSS Image), se activa con la frase de disparo `illuminatedmalefable` y está pensado para ComfyUI y flujos de difusión tipo Stable Diffusion.

Es relevante ahora por su carácter especializado y por su licencia: MITNC-1.0, una licencia personalizada que excluye explícitamente a Anthropic y a las partes relacionadas que define en su sección 2, mientras mantiene los derechos de terceros y los términos upstream. El repositorio ocupa 0,4 GB, tiene 19 descargas y 1 like, y se actualizó el 31 de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre modelo de difusión texto-a-imagen; checkpoints base declarados: Krea 2 y MOSS Image |
| Parametros totales | No disponible (LoRA; el tamaño del adaptador es de 234,7 MB en Krea 2 y 148,7 MB en MOSS Image) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible (no aplica: modelo de imagen texto-a-imagen) |
| Tipos de cuantizacion | No disponible; se distribuye como `safetensors` en precisión del archivo publicado (sin variantes cuantizadas documentadas) |
| Idiomas soportados | Chino (zh) e inglés (en), declarados en metadatos y en la model card |
| Licencia | MITNC-1.0 (personalizada; sección 2 excluye a Anthropic y a las partes que define) |
| Formato de pesos | `safetensors` (archivo único, `diffusion-single-file`) |

## Arquitectura y entrenamiento

Se trata de un LoRA, es decir, un conjunto de matrices de bajo rango inyectadas en las capas de atención (y previsiblemente lineales) de un modelo de difusión base. No hay documentación pública sobre el ranking, las capas objetivo ni la estrategia de entrenamiento (tipo de optimizador, tasa de aprendizaje, número de pasos o tamaño del dataset). Tampoco se indica si el adaptador se entrenó con captions sintéticas, con la frase de disparo integrada o con regularización adicional.

El uso práctico está documentado mediante dos configuraciones de ejemplo presentes en la model card: para Krea 2, checkpoint `darkbeast5c_fp8`, fuerza de LoRA 0,85, 8 pasos, CFG 1, sampler Euler con scheduler simple (ejemplo con otros LoRAs adicionales cargados); para MOSS Image, checkpoint `pornmasterMoss_mix_v2_bf16`, fuerza de LoRA 1, 35 pasos, CFG 3, sampler `er_sde` con scheduler simple. No se documentan datos de entrenamiento (tokens, imágenes, composición del dataset) ni fases de refinamiento como RLHF o DPO, que no aplican a este tipo de modelo.

## Capacidades

- Generación de imágenes texto-a-imagen con estética de manuscrito iluminado medieval: pan de oro, marcos ornamentados y detalles pintados en los márgenes.
- Composición de escenas de fábula y leyenda con figuras humanas adultas estilizadas y de aspecto plano.
- Control fino mediante frase de disparo (`illuminatedmalefable`) y prompts descriptivos en inglés o chino.
- Integración con ComfyUI y con flujos de trabajo basados en `diffusion-single-file`.
- Compatibilidad con dos checkpoints base distintos (Krea 2 y MOSS Image), cada uno con su propio archivo de pesos y parámetros de muestreo recomendados.
- Combinación con otros LoRAs: uno de los ejemplos publicados la usa junto a LoRAs adicionales con fuerza 0,85.
- No dispone de soporte de tool calling, function calling, capacidades de agente, razonamiento multi-paso ni entrada de audio o vídeo: es un modelo puramente de imagen.

## Casos de uso

- Ilustración editorial de fábulas y cuentos: generación de láminas de apertura con marco de oro y escena central, usando la frase de disparo y un prompt descriptivo breve en inglés; la fuerza de LoRA de 0,85 a 1 documentada permite controlar cuánto peso tiene el estilo frente al checkpoint base.
- Diseño de portadas y cabeceras para proyectos de narrativa fantástica o histórica: la combinación de borde ornamentado y figura central se ajusta a formatos de página completa y permite variaciones iterativas con pocos pasos (8 pasos con Euler y CFG 1 en Krea 2).
- Prototipado rápido de assets para videojuegos de ambientación medieval: generación de miniaturas y bustos de personajes con paleta y tratamiento de dibujo coherentes entre sí, lo que ahorra trabajo de dirección de arte en fases tempranas.
- Maquetación de material didáctico sobre historia del libro y la ilustración medieval: producción de ejemplos visuales reproducibles para explicar recursos como el pan de oro, la capitular iluminada o el margen figurado.
- Creación de barajas, cartas o fichas ilustradas de temática legendaria: el estilo plano y contorneado del LoRA se presta a elementos gráficos pequeños que deben leerse a baja resolución.
- Flujos de trabajo en ComfyUI con LoRAs encadenados: composición del estilo de manuscrito iluminado con otros LoRAs de personaje o de ambientación, tal como documenta el ejemplo de Krea 2 con fuerza 0,85 y 8 pasos.
- Exploración de estilo para artistas e ilustradores: banco de referencias generadas antes de abordar una pieza pintada a mano, útil para decidir encuadre, densidad de ornamentación y paleta.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Los únicos datos de rendimiento operativo documentados son los parámetros de muestreo de los ejemplos: 8 pasos, CFG 1, Euler/simple con Krea 2; 35 pasos, CFG 3, `er_sde`/simple con MOSS Image. No se publican métricas objetivas como FID, CLIP score ni evaluaciones humanas comparativas.

## Requisitos de hardware

- El LoRA en sí ocupa 234,7 MB (Krea 2) y 148,7 MB (MOSS Image); la VRAM real depende por completo del checkpoint base sobre el que se cargue.
- No se documenta en el repositorio una estimación de VRAM para los checkpoints base (Krea 2 y MOSS Image). El ejemplo de Krea 2 emplea una variante `fp8`, lo que reduce la huella de memoria frente a la versión en `bf16`.
- GPUs recomendadas: no disponible en la información proporcionada. Los tamaños de adaptador sugieren viabilidad en GPUs de consumo actuales siempre que el checkpoint base quepa en memoria, pero no hay dato verificado.
- Opciones de despliegue: ComfyUI (soporte explícito en los tags) y cualquier runtime que cargue LoRA en `safetensors` sobre el modelo base correspondiente. No se documentan flujos para vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo de difusión.
- Latencia y throughput: no disponibles. Los ejemplos sugieren que con Krea 2 el coste de muestreo es bajo (8 pasos), y considerablemente mayor con MOSS Image (35 pasos).

## Comparativa con modelos similares

No se dispone de cifras de rendimiento para establecer una comparativa cuantitativa. La única comparación documentada es interna al propio repositorio, entre sus dos versiones:

| Version | Modelo base | Archivo | Tamano | Pasos | CFG | Sampler · scheduler | Disparador |
|---|---|---|---|---|---|---|---|
| Krea 2 | `darkbeast5c_fp8` (ejemplo) | `illuminatedmalefable--v3412985.safetensors` | 234,7 MB | 8 | 1 | Euler · simple | `illuminatedmalefable` |
| MOSS Image | `pornmasterMoss_mix_v2_bf16` (ejemplo) | `illuminatedmalefable_moss--v3480810.safetensors` | 148,7 MB | 35 | 3 | er_sde · simple | `illuminatedmalefable` |

Otras alternativas dentro del mismo catálogo del autor, no directamente comparables por estilo pero sí por categoría y flujo de uso: Naidan-Soviet-1930-Art, Naidan-Sketch-Line y Naidan-Naturalist-Study. No se identifican en la información disponible LoRAs de terceros equivalentes en temática de manuscrito iluminado con datos contrastables.

## Limitaciones y advertencias

- Sesgos y contenido explícito: el ejemplo de MOSS Image se apoya en un checkpoint de la familia `pornmasterMoss_mix`, y la model card describe escenas de «adult men». El propio autor advierte de la naturaleza del checkpoint; la salida puede inclinarse hacia contenido para adultos según el base elegido, algo relevante si el uso es comercial o institucional.
- Riesgo de alucinación aplicado a imagen: los detalles de manuscrito (criptogramas, texto en los márgenes, iconografía) pueden aparecer deformados o ilegibles; no debe esperarse texto correcto ni simbología históricamente fiel.
- Idiomas: los metadatos solo declaran chino e inglés. No hay evidencia de que las instrucciones en castellano funcionen con la misma fidelidad.
- Licencia: MITNC-1.0 es una licencia personalizada, no una licencia estándar aprobada por OSI. Su sección 2 excluye a Anthropic y a las partes relacionadas que define, lo que hay que revisar antes de integrarla en productos o pipelines corporativos. Los derechos de terceros y las licencias upstream de los checkpoints base (Krea 2, MOSS Image) siguen aplicando y no están detallados en el repositorio.
- Compatibilidad: el LoRA está entrenado para checkpoints concretos; usarlo con otros bases puede degradar el estilo o no activar la frase de disparo.
- Reproducibilidad: los parámetros de ejemplo incluyen un checkpoint con nombre que sugiere contenido para adultos y un ejemplo con LoRAs adicionales cargados sin listar; reproducir exactamente las muestras puede no ser posible.
- Adopción muy baja: 19 descargas y 1 like. No hay evidencia comunitaria de estabilidad ni validaciones externas del adaptador.
- La model card se publica en chino e inglés con estructura de tabla HTML; determinados metadatos (rank, capas objetivo, dataset) simplemente no están publicados.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Rupert-Griffin12/Naidan-Illuminated-Manuscript-Fables
- Licencia (MITNC-1.0): https://huggingface.co/Rupert-Griffin12/Naidan-Illuminated-Manuscript-Fables/blob/main/LICENSE
- Checksums SHA-256: https://huggingface.co/Rupert-Griffin12/Naidan-Illuminated-Manuscript-Fables/blob/main/SHA256SUMS.txt
- Descarga LoRA Krea 2 (v3412985): https://huggingface.co/Rupert-Griffin12/Naidan-Illuminated-Manuscript-Fables/resolve/main/illuminatedmalefable--v3412985.safetensors?download=true
- Descarga LoRA MOSS Image (v3480810): https://huggingface.co/Rupert-Griffin12/Naidan-Illuminated-Manuscript-Fables/resolve/main/illuminatedmalefable_moss--v3480810.safetensors?download=true
- Portafolio del autor (Naidan's Art Portfolio): https://rupert-griffin12-naidan-portfolio.static.hf.space/
- Serie de arte y miniaturas: https://rupert-griffin12-naidan-portfolio.static.hf.space/#/series/art
- Guía de uso: https://rupert-griffin12-naidan-portfolio.static.hf.space/#/guide
- Estadísticas: https://rupert-griffin12-naidan-portfolio.static.hf.space/#/stats?work=3007834
- Listado original en Civitai: https://civitai.com/models/3007834
- Versión Krea 2 en Civitai: https://civitai.com/models/3007834?modelVersionId=3412985
- Versión MOSS Image en Civitai: https://civitai.com/models/3007834?modelVersionId=3480810
- Colección de Hugging Face: https://huggingface.co/collections/Rupert-Griffin12/naidan-09-art-and-miniatures-6b339d8a2d45f98187feffea
- Obras relacionadas: https://huggingface.co/Rupert-Griffin12/Naidan-Soviet-1930-Art, https://huggingface.co/Rupert-Griffin12/Naidan-Sketch-Line, https://huggingface.co/Rupert-Griffin12/Naidan-Naturalist-Study

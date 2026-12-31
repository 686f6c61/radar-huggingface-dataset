# Rupert-Griffin12/Naidan-Secret-Peek

## Resumen

Naidan-Secret-Peek (遮挡视角 · Secret Peek) es un LoRA de imagen para generación de texto a imagen que modela un encuadre muy concreto: una toma «a escondidas» desde detrás del hombro, a través de una rendija de puerta o una cortina de litera, con un primer plano parcialmente obstruido y una pantalla como foco luminoso del encuadre. Lo publica el autor Rupert-Griffin12 (marca Naidan) dentro de su serie de cámaras y realismo, en la que también hay LoRAs de cámara cenital ojo de pez, CCTV de cabina de coche, cámara pinhole, mirilla de puerta y espejo con CCTV.

El archivo se distribuye como single file de difusión en safetensors (148,7 MB) pensado para ComfyUI, con el disparador `secretpeekconcept` y etiquetas `lora`, `naidan`, `naidan-camera` y `moss-image`. La model card documenta una configuración de referencia con el checkpoint `pornmasterMoss_v1`, LoRA a 0,8, 50 pasos, CFG 3, sampler Euler y schedule `sgm_uniform`, y remite a las imágenes originales publicadas en Civitai.

Su relevancia es acotada pero específica: no es un modelo base ni un modelo de lenguaje, sino un adaptador de bajo rango para control de encuadre, oclusión en primer plano y legibilidad de texto en pantalla en un estilo fotográfico cándido. El repositorio tiene 12 descargas y 1 like, por lo que su validación comunitaria es mínima.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre un checkpoint de difusión; librería `diffusion-single-file` |
| Parametros totales | No disponible (peso del archivo: 148,7 MB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de texto a imagen; no se indica ventana de tokens de prompt) |
| Tipos de cuantizacion | No disponible; el adaptador se distribuye en safetensors y la cuantizacion depende del checkpoint base |
| Idiomas soportados | chino (zh) e inglés (en) para las indicaciones de texto |
| Licencia | MITNC-1.0 (licencia personalizada; sección 2 excluye a Anthropic y a las partes que define) |
| Formato de pesos | safetensors (archivo único `secretpeekconcept--v3438769.safetensors`) |

## Arquitectura y entrenamiento

Se trata de un LoRA, es decir, de una actualización de bajo rango que se aplica sobre los pesos de un modelo de difusión preentrenado para texto a imagen. El repositorio no publica el modelo base, el rango del adaptador, la tasa de aprendizaje, el número de pasos de entrenamiento, el volumen ni la composición del dataset, ni si hubo etapas de refinamiento o filtrado. Tampoco se indica la arquitectura exacta del checkpoint subyacente.

La única información de entrenamiento y de inferencia disponible es la configuración de referencia de las muestras publicadas: checkpoint `pornmasterMoss_v1`, intensidad de LoRA 0,8, 50 pasos, CFG 3 y sampler Euler con schedule `sgm_uniform`. La model card señala además que algunas muestras llevan superpuestos otros LoRA, en cuyo caso la intensidad indicada corresponde solo a este archivo. El autor aporta un `SHA256SUMS.txt` para verificación de integridad.

## Capacidades

- Generación de imagen fotorrealista de estilo cándido y «capturado sin que el sujeto lo sepa», con el sujeto de espaldas a la cámara.
- Control del punto de vista y de la oclusión en primer plano: detrás del hombro, a través de la rendija de una puerta, por la abertura de una cortina de litera o desde arriba y detrás de la cabeza.
- Encuadres con pantalla dominante (móvil, portátil, sobremesa o tableta) como elemento más luminoso de la escena.
- Renderizado de texto legible en pantalla, incluyendo nombre de contacto y mensajes citados entre comillas en el prompt.
- Composición de escenas de interior: habitaciones, dormitorios, literas, aulas, metro y biblioteca.
- Disparador explícito (`secretpeekconcept`) y compatibilidad con ComfyUI; el autor documenta cómo encadenar la indicación (origen del plano y obstrucción, aspecto y edad del sujeto, pose y manos, texto exacto en pantalla, habitación e iluminación).
- No dispone de tool calling, razonamiento multi-paso, modo thinking, visión de entrada ni audio: es exclusivamente texto a imagen.

## Casos de uso

- Creación de escenas narrativas de suspense o intriga: el LoRA resuelve la composición de oclusión en primer plano (marco de puerta, cortina, respaldo de silla) que otros modelos tienden a ignorar, lo que permite ilustrar escenas de vigilancia sin necesidad de edición posterior.
- Ilustración de guiones y storyboards: el disparador y la estructura de prompt documentada permiten reproducir de forma consistente el mismo punto de vista a lo largo de varias viñetas de una misma secuencia.
- Prototipado de conceptos para series temáticas de cámara: combinado con los otros LoRA de la colección (ojo de pez cenital, mirilla, pinhole, CCTV de coche), permite construir un catálogo coherente de encuadres de cámara de seguridad.
- Maquetación de piezas con texto en pantalla: al poder especificar el texto exacto entre comillas, sirve para bocetos de interfaz o de conversación en los que el mensaje mostrado debe leerse.
- Exploración de estética fotográfica cándida en proyectos personales o editoriales: la configuración registrada (50 pasos, CFG 3, Euler con `sgm_uniform`) da una línea base reproducible para ajustar intensidad de LoRA.
- Pruebas comparativas de adaptadores de encuadre en ComfyUI: al ser un archivo único de 148,7 MB con suma SHA-256 publicada, es sencillo de versionar y comparar frente a otros LoRA de la misma serie.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio no incluye métricas objetivas (FID, CLIP score, evaluación de legibilidad de texto ni comparativas cuantitativas) y toda la evidencia aportada son muestras cualitativas enlazadas a Civitai.

## Requisitos de hardware

- VRAM de inferencia: no disponible para el adaptador; el consumo viene determinado por el checkpoint base sobre el que se aplique, no por el LoRA (que añade 148,7 MB de pesos).
- GPU recomendadas: no disponibles en la documentación. La carga de un LoRA de este tamaño es despreciable frente al modelo base, pero no se especifica hardware de referencia.
- Viabilidad en GPU de consumo: no confirmada en la información disponible; depende íntegramente del checkpoint base elegido y de su cuantizacion.
- Opciones de despliegue: ComfyUI (etiqueta explícita `comfyui`); el formato safetensors de archivo único es compatible con otros entornos de difusión, aunque el autor no documenta ninguno más.
- Latencia y throughput: no disponibles. Solo consta el coste de muestreo configurado en las muestras: 50 pasos con sampler Euler y CFG 3.

## Comparativa con modelos similares

| Modelo | Tipo | Tamano | Enfoque | Licencia | Datos de rendimiento |
|---|---|---|---|---|---|
| Naidan-Secret-Peek | LoRA texto a imagen | 148,7 MB | Encuadre a escondidas con oclusión y pantalla legible | MITNC-1.0 | No disponibles |
| Naidan-Door-Peephole-View | LoRA texto a imagen | No disponible | Vista por mirilla de puerta | No disponible | No disponibles |
| Naidan-Ceiling-Fisheye-Cam | LoRA texto a imagen | No disponible | Cámara cenital ojo de pez | No disponible | No disponibles |
| Naidan-Pinhole-Cam-View | LoRA texto a imagen | No disponible | Vista de cámara pinhole | No disponible | No disponibles |
| Naidan-Car-Cabin-CCTV | LoRA texto a imagen | No disponible | CCTV de cabina de coche | No disponible | No disponibles |

Las alternativas listadas pertenecen al mismo autor y a la misma serie temática de cámara y realismo, por lo que la comparación es de encuadre y no de calidad medida. No se dispone de modelos comparables de otros autores con datos verificables en la información proporcionada.

## Limitaciones y advertencias

- La temática del adaptador es voyeurismo: representa a una persona ajena a la cámara, captada a escondidas. Su uso en producción debe valorar el riesgo de generar contenido no consentido y las obligaciones legales aplicables en materia de imagen y privacidad.
- Los ejemplos de la model card se apoyan en el checkpoint `pornmasterMoss_v1` y en otros LoRA superpuestos; el comportamiento descrito no está garantizado con otros checkpoints ni con este adaptador en solitario.
- Licencia MITNC-1.0: es una licencia propia del autor, no una licencia estándar; la sección 2 excluye expresamente a Anthropic y a las partes que la propia cláusula define. Cualquier uso comercial exige revisar el texto completo en el archivo LICENSE del repositorio.
- Riesgo de alucinación en el texto renderizado: aunque el modelo apunta a texto legible en pantalla, no hay evaluación cuantitativa de fidelidad, por lo que el texto generado puede degradarse o no coincidir con el prompt en escenas complejas.
- Idiomas: solo se declaran zh y en para las indicaciones; no se documenta el comportamiento con prompts en castellano.
- Trazabilidad técnica mínima: no se publican datos del dataset de entrenamiento, del modelo base ni del proceso de entrenamiento, lo que dificulta auditar sesgos o reproducir resultados.
- Adopción muy baja (12 descargas, 1 like) y publicación reciente (creado el 2026-12-29, actualizado el 2026-12-31): no existe validación comunitaria significativa.
- Repositorio de 0,1 GB con un único archivo de pesos; no se ofrecen versiones alternativas ni cuantizaciones del adaptador.
- La model card está redactada mayoritariamente en chino con secciones en inglés; alguna información podría quedar ambigua por traducción.

## Enlaces

- Hugging Face: https://huggingface.co/Rupert-Griffin12/Naidan-Secret-Peek
- Archivo de pesos: https://huggingface.co/Rupert-Griffin12/Naidan-Secret-Peek/resolve/main/secretpeekconcept--v3438769.safetensors?download=true
- Licencia: https://huggingface.co/Rupert-Griffin12/Naidan-Secret-Peek/blob/main/LICENSE
- Sumas SHA-256: https://huggingface.co/Rupert-Griffin12/Naidan-Secret-Peek/blob/main/SHA256SUMS.txt
- Portafolio del autor: https://rupert-griffin12-naidan-portfolio.static.hf.space/
- Serie de cámara y realismo: https://rupert-griffin12-naidan-portfolio.static.hf.space/#/series/camera
- Subserie CCTV y mirillas: https://rupert-griffin12-naidan-portfolio.static.hf.space/#/series/camera/camera-cctv
- Guía de uso: https://rupert-griffin12-naidan-portfolio.static.hf.space/#/guide
- Ficha de versión: https://rupert-griffin12-naidan-portfolio.static.hf.space/#/v/3438769
- Estadísticas de descargas: https://rupert-griffin12-naidan-portfolio.static.hf.space/#/stats?work=3027648
- Listado original en Civitai: https://civitai.com/models/3027648
- Versión en Civitai: https://civitai.com/models/3027648?modelVersionId=3438769
- Colección en Hugging Face: https://huggingface.co/collections/Rupert-Griffin12/naidan-02-camera-and-realism-6b339c80b42b7565341de3d1
- Muestra 01: https://civitai.com/images/147301988
- Muestra 02: https://civitai.com/images/147301992
- Muestra 03: https://civitai.com/images/147301989
- Muestra 04: https://civitai.com/images/147301999
- Trabajos relacionados: https://huggingface.co/Rupert-Griffin12/Naidan-Ceiling-Fisheye-Cam
- Trabajos relacionados: https://huggingface.co/Rupert-Griffin12/Naidan-Car-Cabin-CCTV
- Trabajos relacionados: https://huggingface.co/Rupert-Griffin12/Naidan-Pinhole-Cam-View
- Trabajos relacionados: https://huggingface.co/Rupert-Griffin12/Naidan-Door-Peephole-View
- Trabajos relacionados: https://huggingface.co/Rupert-Griffin12/Naidan-Mirror-and-CCTV

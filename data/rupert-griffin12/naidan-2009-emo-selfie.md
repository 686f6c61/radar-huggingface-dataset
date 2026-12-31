# Rupert-Griffin12/Naidan-2009-Emo-Selfie

## Resumen

Naidan-2009-Emo-Selfie es un LoRA de estilo para generacion de imagenes texte-to-image que reproduce la estetica de las autofotos "emo" de los foros chinos de internet hacia 2009: angulo picado extremo con la camara por encima de la cabeza, piel blanqueada, dominante rosa-violeta, pegatinas de purpurina, estrellas y corazonones, y una linea inclinada de caligrafia china blanca. Lo publica el usuario Rupert-Griffin12 dentro de la serie de estilos "Naidan", orientada a recrear epocas y esteticas fotograficas concretas.

El repositorio incluye dos variantes de pesos en un unico archivo (diffusion-single-file) pensadas para dos modelos base distintos: una para Krea 2 (234,7 MB) y otra para MOSS Image (148,7 MB). Ambas se activan con el disparador `emoselfie09` y se han probado con ajustes concretos de muestreo documentados en la model card (Krea 2 con 8 pasos y CFG 1; MOSS Image con 35 pasos y CFG 3).

Es relevante para quien trabaja con pipelines de imagen personalizados en ComfyUI o entornos compatibles con LoRA, porque demuestra un caso muy especifico de "estilo fotografico historico" con control fino de composicion, pegatinas y texto manuscrito en chino, y porque publica los parametros reales de inferencia usados en las muestras. El tamano total del repositorio es de 0,4 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre modelos base de difusion (diffusion-single-file) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de imagen, no de texto) |
| Tipos de cuantizacion | safetensors en bf16 segun las pruebas citadas; no se listan otras cuantizaciones |
| Idiomas soportados | zh, en |
| Licencia | mitnc-1.0 (licencia propia publicada en el repositorio) |
| Formato de pesos | safetensors (archivo unico) |

## Arquitectura y entrenamiento

Se trata de un LoRA, es decir, una adaptacion de bajo rango anadida a un checkpoint de difusion ya entrenado, no de un modelo autonomo. El repositorio publica dos ficheros: `emoselfie09_krea2--v3486658.safetensors` (234,7 MB) para el modelo base Krea 2 y `emoselfie09_moss--v3498402.safetensors` (148,7 MB) para el modelo base MOSS Image.

La model card no detalla el numero de imagenes de entrenamiento, el dataset, la tasa o rango del LoRA más alla de indicar "LoRA 1.0", ni si hubo fases de refinamiento adicionales. La innovacion practica del trabajo es la formulacion de los prompts: instruye a empezar con `emoselfie09`, describir despues el numero de personas (etnia, edad exacta entre 21 y 24 anos, pelo con mechas, ropa), la pose y el escenario de la autofoto, y terminar con las pegatinas y una linea corta de 2 a 4 caracteres chinos manuscritos. Tambien recomienda anadir ojos normales con pupilas oscuras y bien definidas para evitar que se quemen a blanco.

## Capacidades

- Generacion de imagenes texte-to-image con estetica fotografica concreta: autofoto de 2009 en angulo picado extremo, camara sujeta por encima de la cabeza.
- Control de composicion: numero de sujetos, edad, etnia, peinado con mechas, ropa (camisas de cuadros, camisetas con calaveras), escenarios (cibercafes, karaokes, residencias de estudiantes).
- Render de pegatinas y decoracion: purpurina, estrellas, corazones.
- Render de texto manuscrito en chino, en una linea inclinada de 2 a 4 caracteres.
- Compatibilidad con ComfyUI y con el formato de archivo unico de difusion.
- Soporte de prompts en chino y en ingles.
- Encadenamiento con otros LoRA: varias muestras publicadas combinan este archivo con LoRA adicionales.
- No es un modelo de texto: no tiene tool calling, agentes ni capacidades multimodales de entrada.

## Casos de uso

- Produccion de ilustraciones nostalgiacas para moda, editoriales o musica que quieran recrear la estetica de foros chinos de 2009: el disparador `emoselfie09` y la receta de prompt de la model card permiten fijar el angulo picado, la dominante rosa-violeta y las pegatinas sin retoques manuales.
- Diseno de carteles y merchandising de tematica "Y2K/emo": el modelo genera la composicion completa con estrellas, corazones y texto manuscrito chino, util como boceto base antes de retoque en editor raster.
- Prototipado rapido de campanas en redes sociales: con Krea 2 (8 pasos, CFG 1) se pueden generar muchas variantes en pocos pasos y filtrar las mejores.
- Trabajos academicos sobre estetica de internet y memoria visual de la web china: sirve para ilustrar el estilo de las autofotos de la epoca de forma controlada y reproducible.
- Creacion de avatares o fotos de personaje con estetica retro para videojuegos o narrativa interactiva ambientada en 2009.
- Composicion con pipelines que encadenen otros LoRA (por ejemplo, lores de personaje o de fondo): la model card documenta ejemplos donde este LoRA se combina con otros, lo que permite integrarlo en flujos de trabajo multi-LoRA en ComfyUI.
- Pruebas de robustez de pipelines de difusion: al depender de dos checkpoints distintos (Krea 2 y MOSS Image), sirve como caso de estudio de portabilidad de LoRA entre modelos base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo aporta los ajustes de muestreo con los que se generaron las imagenes de ejemplo, no metricas cuantitativas.

## Requisitos de hardware

- VRAM estimada: no disponible en la informacion proporcionada. La carga efectiva depende del modelo base (Krea 2 o MOSS Image), no del LoRA, cuyo peso es de 234,7 MB y 148,7 MB respectivamente.
- GPU recomendadas: no disponible. No se indican requisitos de GPU en la model card.
- Cabe en GPU consumer: los LoRA por si solos son pequenos (menos de 0,25 GB), pero el checkpoint base debe caber en la VRAM; no se especifica si los modelos base caben en tarjetas consumer.
- Opciones de despliegue: ComfyUI (etiqueta explicita del repositorio) y cualquier entorno que cargue LoRA en formato safetensors sobre un checkpoint de difusion.
- Latencia y throughput: no disponible. Como referencia de inferencia, las muestras se generaron con 8 pasos y CFG 1 (Krea 2) y 35 pasos y CFG 3 (MOSS Image), con sampler Euler o er_sde y schedule simple.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Naidan-2009-Emo-Selfie | LoRA de estilo (text-to-image) | no disponible | no aplica | no disponible | mitnc-1.0 | Hugging Face y Civitai |
| Naidan-Kodachrome-Home-Slides | LoRA de estilo (text-to-image) | no disponible | no aplica | no disponible | no disponible | Hugging Face |
| Naidan-2003-China-Summer | LoRA de estilo (text-to-image) | no disponible | no aplica | no disponible | no disponible | Hugging Face |

Los dos modelos comparables son obras del mismo autor y misma serie, orientadas a otras epocas y esteticas (diapositivas familiares Kodachrome y verano chino de 2003). No se dispone de datos de rendimiento ni de parametros internos de los LoRA para establecer una comparacion cuantitativa.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos de generacion, pero el estilo depende de un canon estetico muy concreto (piel blanqueada, dominante rosa-violeta, cuerpos jovenes) que puede reproducir estereotipos de belleza de la epoca.
- Riesgo de alucinacion: se recomienda anadir en el prompt ojos normales con pupilas oscuras claras; sin ello el modelo tiende a quemar los ojos a blanco.
- Limitaciones de idioma: el texto manuscrito se limita a una linea corta de 2 a 4 caracteres chinos; no se documenta fidelidad en lineas largas ni en otros idiomas.
- Restricciones de licencia: la licencia es propia (mitnc-1.0), no la MIT estandar. Es necesario leer el texto en el enlace del repositorio antes de un uso comercial; la model card no aclara los terminos.
- Uso responsable: el estilo recrea autofotos de personas jovenes; conviene evitar la generacion de imagenes de menores o de contenido sensible.
- Dependencia de checkpoint: el LoRA se ha probado solo con Krea 2 (`darkbeast5C_K2T_bf16`) y MOSS Image (`pornmasterMoss_mix_v2_bf16`); con otros modelos base el comportamiento puede degradarse.
- Produccion: el repositorio es pequeno (0,4 GB) y tiene muy pocas descargas y likes, lo que indica un uso experimental y poca validacion externa.

## Enlaces

- [Hugging Face: Rupert-Griffin12/Naidan-2009-Emo-Selfie](https://huggingface.co/Rupert-Griffin12/Naidan-2009-Emo-Selfie)
- [Licencia (LICENSE)](https://huggingface.co/Rupert-Griffin12/Naidan-2009-Emo-Selfie/blob/main/LICENSE)
- [Checksums SHA-256](https://huggingface.co/Rupert-Griffin12/Naidan-2009-Emo-Selfie/blob/main/SHA256SUMS.txt)
- [Version Krea 2 (safetensors)](https://huggingface.co/Rupert-Griffin12/Naidan-2009-Emo-Selfie/resolve/main/emoselfie09_krea2--v3486658.safetensors?download=true)
- [Version MOSS Image (safetensors)](https://huggingface.co/Rupert-Griffin12/Naidan-2009-Emo-Selfie/resolve/main/emoselfie09_moss--v3498402.safetensors?download=true)
- [Portfolio de estilos Naidan](https://rupert-griffin12-naidan-portfolio.static.hf.space/#/series/style)
- [Serie Nostalgia & early digital](https://rupert-griffin12-naidan-portfolio.static.hf.space/#/series/style/style-nostalgia)
- [Guia de uso](https://rupert-griffin12-naidan-portfolio.static.hf.space/#/guide)
- [Estadisticas de descargas](https://rupert-griffin12-naidan-portfolio.static.hf.space/#/stats?work=3063040)
- [Civitai: modelo 3063040](https://civitai.com/models/3063040)
- [Civitai: imagen 01 (MOSS Image)](https://civitai.com/images/150879871)
- [Civitai: imagen 02 (Krea 2)](https://civitai.com/images/150033940)
- [Civitai: imagen 03 (MOSS Image)](https://civitai.com/images/150879874)
- [Civitai: imagen 04 (Krea 2)](https://civitai.com/images/150033948)
- [Civitai: imagen 05 (MOSS Image)](https://civitai.com/images/150879879)
- [Obra relacionada: Naidan-Kodachrome-Home-Slides](https://huggingface.co/Rupert-Griffin12/Naidan-Kodachrome-Home-Slides)
- [Obra relacionada: Naidan-2003-China-Summer](https://huggingface.co/Rupert-Griffin12/Naidan-2003-China-Summer)

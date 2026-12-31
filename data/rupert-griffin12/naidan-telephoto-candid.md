# Rupert-Griffin12/Naidan-Telephoto-Candid

## Resumen

Naidan-Telephoto-Candid es un LoRA de estilo fotográfico para modelos de difusión de texto a imagen, desarrollado por Rupert-Griffin12 dentro de su serie de experimentos de cámara y realismo ("Naidan"). Su objetivo es reproducir el aspecto de un disparo con teleobjetivo a distancia y de carácter cándido: el sujeto desconocido por la escena, el fondo comprimido y apilado en capas y un objeto desenfocado en primer plano (hojas, un capó de coche, una barandilla o el marco de una ventana).

El artefacto se distribuye como un único archivo safetensors (librería `diffusion-single-file`) con dos variantes entrenadas sobre checkpoints distintos: Krea 2 (234,7 MB) y MOSS Image (148,7 MB), ambas activadas mediante la palabra clave `tlcandid`. El repositorio ocupa 0,4 GB y está pensado para ComfyUI, con parámetros de muestra documentados (por ejemplo, 8 pasos, CFG 1 y sampler Euler simple en Krea 2).

Es relevante porque aporta un control composicional muy específico que los checkpoints base no consiguen de forma fiable: profundidad comprimida, primer plano borroso y sensación de observación involuntaria. La licencia es MITNC-1.0, una variante de MIT que excluye a Anthropic y a las partes relacionadas definidas en su sección 2.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre modelos de difusión texto-a-imagen (checkpoints base Krea 2 y MOSS Image) |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (pesos distribuidos en safetensors; 234,7 MB en Krea 2 y 148,7 MB en MOSS Image) |
| Idiomas soportados | zh, en |
| Licencia | MITNC-1.0 (licencia "other", basada en MIT con exclusión de Anthropic y partes relacionadas, sección 2) |
| Formato de pesos | safetensors (diffusion-single-file); dos archivos: `telephotocandidconcept_krea2--v3459262.safetensors` y `telephotocandidconcept--v3450228.safetensors` |

## Arquitectura y entrenamiento

Se trata de un LoRA (adaptador de bajo rango) que se aplica sobre checkpoints de difusión de texto a imagen ya entrenados. El autor publica dos adaptadores compatibles con bases diferentes, uno para Krea 2 y otro para MOSS Image, lo que indica que el conjunto de datos se ha entrenado de forma específica para cada arquitectura base en lugar de pretender una transferencia universal.

El autor documenta que las leyendas de entrenamiento son de estilo etiquetas (tags): persona, ropa, acción, lugar, momento del día y, de forma constante, la identidad del objeto desenfocado en primer plano. No se detalla en la información disponible el número de imágenes, el número de pasos de entrenamiento, el rango del LoRA ni si se emplearon técnicas como LoRA con régimen de refuerzo humano o preferencias. Tampoco consta ninguna innovación arquitectónica propia: el valor del modelo reside en la calidad y especificidad del dataset y en su instrucción de uso.

## Capacidades

- Generación de imágenes fotorrealistas con estética de teleobjetivo disparado a distancia (efecto "paparazzi" o fotografía callejera).
- Compresión de perspectiva: aplasta visualmente la relación entre primer plano y fondo.
- Añadido de un objeto desenfocado en primer plano mediante indicación explícita en el prompt.
- Control de la profundidad apilando capas de fondo tras el sujeto.
- Activación mediante la palabra clave `tlcandid`, sin necesidad de prompts largos orientados al estilo.
- Compatible con ComfyUI y con el flujo estándar de LoRA sobre cualquier checkpoint base admitido.
- Combinable con otros LoRA: los ejemplos publicados de ambos checkpoints marcan con un signo más la carga de adaptadores adicionales.
- Idiomas de leyenda en chino e inglés.

## Casos de uso

- Series de retrato documental con estética de cámara oculta: usar `tlcandid` como prefijo y describir persona, ropa, acción, lugar, hora del día y el objeto que ocupa el primer plano desenfocado; el adaptador se encarga de la compresión de profundidad.
- Ilustración editorial sobre privacidad y vigilancia: la estética de objetivo lejano produce de forma consistente la sensación de observación sin consentimiento, útil para artículos y reportajes.
- Fotografía de producto "in situ": simula cómo se ve un producto visto desde lejos entre hojas o barandillas, útil para ambientar marcas en escenarios realistas.
- Escenarios de control de multitudes y seguridad: generación de referencias visuales de personas en espacios públicos desde perspectivas largas para storyboards.
- Creación de fondos para aplicaciones y juegos: texturas con desenfoque de primer plano y fondo comprimido que añaden sensación de cámara real.
- Generación de material para entrenamiento sintético de modelos de visión: imágenes con profundidad comprimida y oclusiones en primer plano que ejercitan la detección en condiciones de oclusión.
- Pruebas de integración en ComfyUI: los parámetros de referencia (8 pasos, CFG 1, Euler simple para Krea 2; 25 pasos, CFG no especificado, res_multistep simple para MOSS Image) sirven como línea base reproducible.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. Depende enteramente del checkpoint base (Krea 2 o MOSS Image) sobre el que se aplique el LoRA, no del adaptador en sí.
- Tamaño del adaptador: 234,7 MB (Krea 2) y 148,7 MB (MOSS Image), carga despreciable comparada con el checkpoint base.
- GPU recomendadas: no disponible en la información proporcionada.
- Cabe en GPU de consumo: no determinable con los datos disponibles; yes en función del checkpoint base elegido.
- Opciones de despliegue: ComfyUI (referenciado en las etiquetas y en el flujo de ejemplo); el formato `diffusion-single-file` es compatible con cargadores estándar de safetensors en otros frontends, aunque no se documentan.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Naidan-Telephoto-Candid | LoRA para difusión texto-a-imagen | no disponible | no disponible | no disponible | MITNC-1.0 | Hugging Face y Civitai |
| Naidan-Drone-House-Cam | LoRA de la misma serie (vista aérea de viviendas) | no disponible | no disponible | no disponible | no disponible | Hugging Face |
| Naidan-Cinema-Wide-Lens | LoRA de la misma serie (lentes panorámicas de cine) | no disponible | no disponible | no disponible | no disponible | Hugging Face |
| Naidan-Bodycam-View | LoRA de la misma serie (cámara corporal) | no disponible | no disponible | no disponible | no disponible | Hugging Face |

La comparativa se limita a los trabajos hermanos del mismo autor en la colección de cámara y realismo; no hay datos públicos de rendimiento ni de parámetros para los adaptadores comparados.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible. Al ser un LoRA de estética fotográfica, hereda los sesgos del checkpoint base utilizado.
- Riesgo de alucinación: no aplica en el sentido textual; sí puede generar anatomía, manos o fondos incoherentes propios de los modelos de difusión, especialmente con CFG bajo (1 en el ejemplo de Krea 2).
- Limitaciones de idioma: las leyendas de entrenamiento están en chino e inglés; se recomienda escribir los prompts en estos idiomas.
- Restricciones de licencia: MITNC-1.0 excluye expresamente a Anthropic y a las partes relacionadas definidas en su sección 2; conviene revisar el texto completo de la licencia antes de un uso comercial o de redistribución.
- Derechos de terceros: el autor indica que los derechos de terceros y las licencias upstream aplicables permanecen inalterados; el uso del adaptador no exime de cumplir la licencia del checkpoint base (Krea 2 o MOSS Image).
- Dependencia de la base: cada archivo safetensors está entrenado para un checkpoint concreto; aplicar el adaptador de Krea 2 sobre MOSS Image (o viceversa) probablemente degrada el resultado.
- Parámetros incompletos: el ejemplo de MOSS Image no documenta CFG; los valores en blanco deben tratarse como desconocidos.
- Advertencia ética: la estética de "cándido a distancia" puede emplearse para simular vigilancia o paparazzi; el uso debe respetar la normativa sobre imagen y privacidad.

## Enlaces

- Hugging Face: https://huggingface.co/Rupert-Griffin12/Naidan-Telephoto-Candid
- Licencia: https://huggingface.co/Rupert-Griffin12/Naidan-Telephoto-Candid/blob/main/LICENSE
- Checksums SHA-256: https://huggingface.co/Rupert-Griffin12/Naidan-Telephoto-Candid/blob/main/SHA256SUMS.txt
- Archivo Krea 2: https://huggingface.co/Rupert-Griffin12/Naidan-Telephoto-Candid/resolve/main/telephotocandidconcept_krea2--v3459262.safetensors?download=true
- Archivo MOSS Image: https://huggingface.co/Rupert-Griffin12/Naidan-Telephoto-Candid/resolve/main/telephotocandidconcept--v3450228.safetensors?download=true
- Guía de uso: https://rupert-griffin12-naidan-portfolio.static.hf.space/#/guide
- Estadísticas: https://rupert-griffin12-naidan-portfolio.static.hf.space/#/stats?work=3036309
- Serie cámara y realismo: https://rupert-griffin12-naidan-portfolio.static.hf.space/#/series/camera
- Punto de vista y distancia focal: https://rupert-griffin12-naidan-portfolio.static.hf.space/#/series/camera/camera-distance
- Versión Krea 2 en portafolio: https://rupert-griffin12-naidan-portfolio.static.hf.space/#/v/3459262
- Versión MOSS Image en portafolio: https://rupert-griffin12-naidan-portfolio.static.hf.space/#/v/3450228
- Listado original en Civitai: https://civitai.com/models/3036309
- Versión Krea 2 en Civitai: https://civitai.com/models/3036309?modelVersionId=3459262
- Versión MOSS Image en Civitai: https://civitai.com/models/3036309?modelVersionId=3450228
- Ejemplos en Civitai: https://civitai.com/images/148406475 , https://civitai.com/images/148406491 , https://civitai.com/images/148406476 , https://civitai.com/images/148406478 , https://civitai.com/images/147889987
- Portafolio del autor: https://rupert-griffin12-naidan-portfolio.static.hf.space/
- Colección Naidan 02: https://huggingface.co/collections/Rupert-Griffin12/naidan-02-camera-and-realism-6b339c80b42b7565341de3d1
- Obras relacionadas: https://huggingface.co/Rupert-Griffin12/Naidan-Drone-House-Cam , https://huggingface.co/Rupert-Griffin12/Naidan-Cinema-Wide-Lens , https://huggingface.co/Rupert-Griffin12/Naidan-Bodycam-View

# Rupert-Griffin12/Naidan-Underground-Parking

## Resumen

Naidan Underground Parking es un LoRA de generacion de imagenes por difusion, publicado por Rupert-Griffin12 dentro de la serie Naidan de escenas y espacios, y disponible en dos compilados independientes en formato de archivo unico: uno para Krea 2 y otro para MOSS Image. El adaptador permite reproducir un escenario muy concreto, el nivel de un aparcamiento subterraneo con filas de vehiculos en plazas marcadas en blanco, columnas con bandas azules y protectores de esquina amarillos y negros, flechas pintadas en el suelo, luminarias lineales, tuberias vistas y reflejos sobre hormigon gris, con encuadres de pie, contrapicado desde el suelo o vista de camara de vigilancia en esquina de techo.

El repositorio ocupa 0,4 GB y contiene dos variantes: la de Krea 2 pesa 234,7 MB y la de MOSS Image 148,7 MB. La activacion del concepto se realiza mediante la etiqueta textual `undergroundparkingconcept`. El modelo resuelve la coherencia espacial de un interior de gran profundidad —perspectiva, repeticion de columnas y lineas de fuga— que los modelos base suelen degradar cuando se pide un aparcamiento subterraneo.

Es relevante para equipos que construyen pipelines de imagen con ComfyUI y necesitan un control reproducible de escenas de interior urbano con consistencia entre tomas, por ejemplo para storyboards, previsualizacion de localizaciones o generacion de fondos en serie. Las instrucciones del autor documentan ajustes reales de muestreo con los que se produjeron las imagenes de muestra.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre modelos de difusion de texto a imagen; libreria `diffusion-single-file` |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible; se distribuyen pesos en safetensors de archivo unico |
| Idiomas soportados | zh, en (etiquetas de prompt) |
| Licencia | MITNC-1.0 (licencia personalizada con exclusion explicita de Anthropic y sus partes relacionadas en la clausula 2) |
| Formato de pesos | safetensors (archivo unico, dos variantes) |

## Arquitectura y entrenamiento

Se trata de un LoRA, es decir, un conjunto de matrices de bajo rango que se inyectan sobre los pesos de atencion y capas lineales de una red de difusion. El repositorio no documenta la arquitectura interna de los modelos base sobre los que se entreno ni el rango, alfa o capas objetivo del adaptador; solo indica compatibilidad con Krea 2 y con MOSS Image, y la inclusion de la etiqueta `comfyui`. No se publican datos sobre volumen de imagenes de entrenamiento, resolucion nativa, diversidad del dataset, ni sobre tecnicas de regularizacion o captions.

La innovacion practica del adaptador es la fijacion de un "bloque de escena" reutilizable: el autor proporciona una plantilla de prompt con orden explicito (inicio con `undergroundparkingconcept,`, luego camara, vehiculos, columnas, flechas y luces, y finalmente personas), ademas de instrucciones para la vista de vigilancia, donde debe deletrearse el texto superpuesto —por ejemplo, `CAM 12 B2 PARKING`— para evitar que el modelo genere caracteres ilegibles. Los parametros registrados en las muestras son: Krea 2 a fuerza 1, 8 pasos, CFG 1, Euler simple; MOSS Image a fuerza 0,6, 50 pasos, CFG 3, Euler con sgm_uniform. Las muestras marcadas con "+" combinan el LoRA con otros adaptadores.

## Capacidades

- Generacion de texto a imagen de escenas de aparcamiento subterraneo: plazas con lineas blancas, columnas con bandas azules, protectores amarillos y negros, rampas, flechas pintadas, luminarias lineales y tuberias.
- Control de camara por prompt: altura de pie, contrapicado desde el suelo junto a una rueda y vista de vigilancia desde la esquina del techo.
- Composicion de profundidad: guiado de la mirada hacia el fondo mediante lineas de fuga repetidas.
- Inyeccion de personas con atributos: edad numerica ("an adult man aged 23"), ropa, accion, expresion y proximidad a un vehiculo concreto.
- Simulacion de texto de camara de vigilancia en la parte superior de la imagen, siempre que se especifique literalmente.
- Integracion con ComfyUI y con el ecosistema de adaptadores de la serie Naidan; puede combinarse con otros LoRA, como demuestran las muestras con "+".
- Capacidad multilingue limitada a las etiquetas de prompt (chino e ingles); no es un modelo de lenguaje.
- No dispone de tool calling, agentes, razonamiento multi-paso, vision ni audio.

## Casos de uso

- Previsualizacion de localizaciones para produccion audiovisual: generar variantes de un mismo aparcamiento subterraneo en distintos horarios y encuadres para comparar decisiones de fotografia antes del rodaje, usando el LoRA a fuerza 1 en Krea 2 con 8 pasos y CFG 1.
- Storyboard y concept art en serie: mantener coherencia de la escena entre cuadros cambiando solo la descripcion de personas y acciones, apoyandose en la plantilla de prompt que fija el orden de los elementos.
- Fondos para videojuegos y escenarios de nivel: producir imagenes de referencia de un parking subterraneo con composicion consistente (columnas, flechas, rampas) para modelaje posterior en 3D.
- Ambientes sinteticos para datos de vision artificial: generar imagenes con vista de camara de vigilancia y rotulos de camara explicitos, utiles para probar deteccion en entornos de interior con poca luz.
- Ilustracion de escenas para narrativa y terror: aprovechar las variantes de camara en contrapicado desde el suelo o con un personaje mirando a la camara para construir tension, segun recoge la nota de publicacion del autor.
- Composicion de escena urbana compleja: emplear el LoRA junto a otros adaptadores de la serie (cochera, gasolinera, ascensor) para encadenar secuencias narrativas en un mismo universo visual.
- Generacion de material promocional para arquitectura y movilidad: visuales estaticos de propagandas de aparcamientos con señalizacion y flechas de circulacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio no incluye metricas cuantitativas como FID, CLIP score, evaluaciones de seguimiento de prompt ni comparativas con adaptadores similares.

## Requisitos de hardware

- VRAM estimada para inferencia: depende integramente del modelo base. Para un modelo de difusion de rango 2-3 B en precision bf16 se situa en el entorno de 8-12 GB, y en cuantizacion FP8 o NF4 puede bajar a 6-8 GB; el repositorio no publica mediciones.
- GPU recomendadas segun modelo base: RTX 3090, RTX 4090 o A6000 para generacion comoda a resoluciones de trabajo; H100 o A100 para lotes grandes. El LoRA en si solo anade 234,7 MB (Krea 2) o 148,7 MB (MOSS Image) en disco y un coste de VRAM minimo.
- Cabe en GPU de consumo: si, siempre que el checkpoint base quepa. Con cuantizacion y resoluciones moderadas, tarjetas de 8-12 GB son el minimo practico.
- Opciones de despliegue: ComfyUI (formato de archivo unico safetensors, tal como indica el repositorio); tambien puedes cargarse en entornos compatibles con LoRA sobre difusion (A1111/Forge, InvokeAI) si el checkpoint base es compatible, aunque la model card solo documenta ComfyUI. No aplican vLLM ni llama.cpp, al no ser un modelo autoregresivo de lenguaje.
- Latencia y throughput: no disponibles. Los ajustes publicados (8 pasos en Krea 2 con Euler simple; 50 pasos en MOSS Image con sgm_uniform) sugieren dos regimenes muy distintos: el primero, un modelo base destilado rapido, y el segundo, un muestreo convencional mucha mas lento.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Naidan Underground Parking (Krea 2) | no disponible (LoRA, 234,7 MB) | no disponible | sin benchmarks publicados | MITNC-1.0 | Hugging Face y Civitai |
| Naidan Underground Parking (MOSS Image) | no disponible (LoRA, 148,7 MB) | no disponible | sin benchmarks publicados | MITNC-1.0 | Hugging Face y Civitai |
| Naidan Sleeper Train | no disponible (LoRA) | no disponible | sin benchmarks publicados | no disponible en esta ficha | Hugging Face |
| Naidan Gas Station Photo or CCTV Angle | no disponible (LoRA) | no disponible | sin benchmarks publicados | no disponible en esta ficha | Hugging Face |
| Naidan Elevator Interior | no disponible (LoRA) | no disponible | sin benchmarks publicados | no disponible en esta ficha | Hugging Face |

Los tres ultimos son adaptadores de la misma serie y del mismo autor, por lo que la comparativa util es entre escenarios: aparcamiento subterraneo, vagones de tren, gasolinera con angulo de CCTV y cabina de ascensor. No hay modelos comparables de terceros documentados en la informacion disponible.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados por el autor. Al tratarse de un LoRA de escena urbana, hereda los sesgos del checkpoint base y de las imagenes de entrenamiento no publicadas.
- Riesgo de alucinacion visual: los elementos repetitivos de arquitectura (columnas, flechas, tuberias) pueden duplicarse o fusionarse sin coherencia geometrica; el texto de camara de vigilancia tiende a convertirse en caracteres ilegibles si no se deletrea explicitamente en el prompt.
- Limitaciones de idioma: las etiquetas de prompt se declaran solo en chino e ingles; no hay garantias de seguimiento correcto de instrucciones en castellano.
- Restriccion de licencia para uso comercial: MITNC-1.0 es una licencia personalizada con una clausula 2 que excluye a Anthropic y a las partes relacionadas definidas en ella; conviene leer el texto completo antes de uso comercial. El autor aclara que los derechos de terceros y las licencias upstream aplicables se mantienen intactos, de modo que el uso queda sujeto tambien a la licencia del checkpoint base.
- Caveats para produccion: el LoRA no incluye los pesos del modelo base; hay que obtener Krea 2 o MOSS Image por separado y verificar compatibilidad de versiones. Los parametros de muestreo documentados son los de las imagenes de muestra, no una recomendacion universal. El repositorio tiene un tamano reducido y una actividad minima (18 descargas, 1 me gusta), por lo que el soporte y el mantenimiento futuro no estan garantizados.
- Seguridad de contenido: las muestras de MOSS Image se generaron sobre checkpoints cuyos nombres sugieren contenido para adultos; la combinacion de este adaptador con checkpoints de terceros queda fuera del control del autor y sujeta a las politicas de cada plataforma.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Rupert-Griffin12/Naidan-Underground-Parking
- Licencia MITNC-1.0: https://huggingface.co/Rupert-Griffin12/Naidan-Underground-Parking/blob/main/LICENSE
- Sumas SHA-256: https://huggingface.co/Rupert-Griffin12/Naidan-Underground-Parking/blob/main/SHA256SUMS.txt
- Pesos Krea 2 (234,7 MB): https://huggingface.co/Rupert-Griffin12/Naidan-Underground-Parking/resolve/main/undergroundparkingconcept_krea2--v3472229.safetensors?download=true
- Pesos MOSS Image (148,7 MB): https://huggingface.co/Rupert-Griffin12/Naidan-Underground-Parking/resolve/main/undergroundparkingconcept--v3443343.safetensors?download=true
- Portafolio del autor: https://rupert-griffin12-naidan-portfolio.static.hf.space/
- Guia de uso: https://rupert-griffin12-naidan-portfolio.static.hf.space/#/guide
- Serie de escenas y espacios: https://rupert-griffin12-naidan-portfolio.static.hf.space/#/series/scenes
- Serie de transito y pasos: https://rupert-griffin12-naidan-portfolio.static.hf.space/#/series/scenes/scenes-transit
- Ficha original en Civitai: https://civitai.com/models/3031038
- Version de Krea 2 en Civitai: https://civitai.com/models/3031038?modelVersionId=3472229
- Version de MOSS Image en Civitai: https://civitai.com/models/3031038?modelVersionId=3443343
- Coleccion Naidan 05 Scenes: https://huggingface.co/collections/Rupert-Griffin12/naidan-05-scenes-6b339ce32304652f8bc89099
- Trabajo relacionado, Sleeper Train: https://huggingface.co/Rupert-Griffin12/Naidan-Sleeper-Train
- Trabajo relacionado, Gas Station Photo or CCTV Angle: https://huggingface.co/Rupert-Griffin12/Naidan-Gas-Station-Photo-or-CCTV-Angle
- Trabajo relacionado, Elevator Interior: https://huggingface.co/Rupert-Griffin12/Naidan-Elevator-Interior

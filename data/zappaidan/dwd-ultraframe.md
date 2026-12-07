# zappaidan/DWD-UltraFrame

## Resumen

DWD UltraFrame v1.0 es un adaptador de difusión sin decodificador (Decoder-Free Diffusion, DWD) para el modelo de generación de vídeo MiniMax H3 (también conocido como pi-H3). Lo desarrolla el usuario zappaidan y se distribuye como un único fichero safetensors de 2,55 GB con 524 tensores, pensado para integrarse en ComfyUI como complemento del modelo base. Su función es decodificar vídeo a 1080p y 2K directamente desde los estados ocultos del DiT (bloque `SolH3DWDHead`) en FP16, eliminando el cuello de botella del VAE de vídeo de 5B parámetros y evitando el postprocesado.

El adaptador unifica cuatro modalidades en un solo fichero: texto a vídeo (T2V), imagen a vídeo (I2V), primer y último fotograma (F2L) y vídeo multi-referencia (R2V, de 1 a 9 imágenes). Funciona en modos de 3 pasos (`2+1`: dos de baja resolución más uno de alta resolución a 2K) y de 4 pasos (`3+1`), y según el autor rinde más rápido que el base pi-H3 en 4 pasos en las seis pruebas comparadas, reduciendo el ruido de motas entre un 96 % y un 100 %.

Es relevante porque aborda dos problemas prácticos de la generación de vídeo de alta resolución: el coste computacional del decodificador VAE y los artefactos de rejilla y motas que aparecen en los pipelines de difusión tradicionales. El modelo se entrenó exclusivamente con material real nativo (cine de acción real, animación 2D, CGI 3D y stop-motion), sin clips generados por IA ni realce sintético. La información disponible no detalla el número de parámetros del adaptador más allá del tamaño del fichero ni la longitud de contexto del modelo base.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Adaptador de difusión sin decodificador (DWD) sobre DiT de MiniMax H3; cabecera `SolH3DWDHead`; destilación DMD2 |
| Parámetros totales | no disponible (fichero de 2,55 GB, 524 tensores) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | FP16 (inferencia en precisión mixta); modelo base disponible en int8 y bf16 |
| Idiomas soportados | inglés (en) |
| Licencia | AGPL-3.0 |
| Formato de pesos | safetensors (`DWD_Ultraframe.safetensors`) |

## Arquitectura y entrenamiento

DWD UltraFrame es un adaptador de precisión mixta que sustituye la decodificación del VAE de vídeo por una cabecera que opera directamente sobre los estados ocultos del transformer de difusión (DiT) de MiniMax H3. La decodificación se realiza en FP16 puro desde `SolH3DWDHead`, lo que elimina la necesidad de ejecutar el VAE de 5B parámetros y permite generar 1080p y 2K sin postprocesado (`deseam = 0.0`). El entrenamiento emplea destilación DMD2 (mode-seeking) en lugar de destilación por pasos tradicional, lo que permite los modos de 3 y 4 pasos.

El autor indica que el adaptador se entrenó exclusivamente con metraje real nativo en 1080p y 4K (cine de acción real, animación 2D de alta cadencia, CGI 3D y stop-motion), sin clips generados por IA, sin `PatchGAN` y sin realce sintético. Se presenta como compatible con `Minimax-h3_Singularity_ref2va_Pruned_v1.3_int8` y con el `minimax_h3_ref2va_pruned_bf16` oficial. No se especifican en la información disponible el número de tokens de entrenamiento ni la composición exacta del dataset.

## Capacidades

- Generación de vídeo texto a vídeo (T2V) a 1080p y 2K.
- Generación imagen a vídeo (I2V) con preservación de identidad.
- Generación entre primer y último fotograma (F2L).
- Generación multi-referencia (R2V) con entre 1 y 9 imágenes de referencia.
- Salida de vídeo con audio sincronizado (audio-video).
- Decodificación sin VAE en FP16 desde estados ocultos del DiT.
- Modos de muestreo de 3 pasos (`2+1`) y 4 pasos (`3+1`) conmutable en un clic mediante el paquete de ComfyUI.
- Dimensiones de baja y alta resolución personalizables.
- Flujos de trabajo arrastrar y soltar para T2V, R2V, I2V y F2L.
- Soporte de tool calling, agentes y razonamiento multi-paso: no disponible (no es un modelo de lenguaje).

## Casos de uso

- Producción de vídeo publicitario a 2K: el adaptador genera clips de 8 segundos a 1440×2560 en torno a 116-131 segundos en una RTX 5090, lo que permite iterar variaciones de un anuncio sin depender de un VAE de 5B y sin postprocesado de desellado.
- Creación de animación 2D estilo sakuga: el modo T2V reproduce escenas de animación con alta cadencia de fotogramas (prueba `C1_Sakuga_5s` en 68,1 segundos) y sin artefactos de rejilla, adecuado para prototipado de secuencias de animación.
- Vídeo con personajes consistentes a partir de referencias: el modo R2V con hasta 9 imágenes permite mantener la identidad de varios personajes en una misma escena (prueba `C5_Cyber5_5s`), útil para series o contenido episódico.
- Interpolación entre fotogramas clave: el modo F2L genera la transición entre un primer y un último fotograma (por ejemplo, el cambio de estación de la prueba `C4_ShrineF2L_5s`), aplicable a transiciones de escena en montaje.
- Restauración y ampliación de imagen fija a vídeo: el modo I2V con identidad bloqueada (prueba `C3_ShrineI2V_8s`) sirve para animar retratos o ilustraciones manteniendo el rostro estable, útil en contenido para redes sociales.
- Previsualización rápida en pipelines de postproducción: con 3 pasos totales y tiempos de 68-158 segundos por clip en una GPU de consumo, el modelo permite generar previsiones de planos antes del render final.
- Integración en ComfyUI para artistas técnicos: el paquete `ComfyUI-DWD-UltraFrame` ofrece flujos arrastrar y soltar y conmutación de modos, lo que facilita incorporar la generación de vídeo a pipelines de estudio sin escribir código.

## Benchmarks y rendimiento

Datos del autor en una única NVIDIA RTX 5090 de 32 GB, sin VAE de vídeo de 5B, con CRF 14. La columna de motas (speckle) se mide en ppm; DQ indica descarte por calidad.

| Escena | Modalidad y tamaño | DWD UF `2+1` | DWD UF `3+1` | Base pi-H3 2 pasos | Base pi-H3 4 pasos | Motas (base 4 pasos → UF) |
|---|---|---|---|---|---|---|
| C6_15s_Forest | T2V 1088×1920 × 362f (15,1 s) | 157,9 s (0,0 ppm) | 181,6 s (0,0 ppm) | 136,9 s (0,4 ppm) | 179,3 s (15,1 ppm, DQ) | 15,1 → 0,0 (-100 %) |
| C2_Noir_8s | T2V 1440×2560 × 192f (8,0 s) | 116,5 s (0,0 ppm) | 126,9 s (0,0 ppm) | 106,8 s (18,3 ppm, DQ) | 125,6 s (9,9 ppm) | 9,9 → 0,0 (-100 %) |
| C3_ShrineI2V_8s | I2V 1440×2560 × 192f (8,0 s) | 131,7 s (3,3 ppm) | 142,3 s (1,9 ppm) | 121,4 s (161,7 ppm) | 139,8 s (48,3 ppm, DQ) | 48,3 → 1,9 (-96,1 %) |
| C4_ShrineF2L_5s | F2L 1440×2560 × 124f (5,2 s) | 98,0 s (5,3 ppm) | 102,8 s (5,0 ppm) | 90,8 s (758,3 ppm, DQ) | 102,1 s (556,3 ppm) | 556,3 → 5,0 (-99,1 %) |
| C5_Cyber5_5s | R2V 5 refs 1440×2560 × 124f | 140,8 s (0,1 ppm) | 149,3 s (0,0 ppm) | 141,2 s (606,7 ppm) | 149,7 s (577,3 ppm) | 577,3 → 0,0 (-100 %) |
| C1_Sakuga_5s | T2V 1440×2560 × 124f (5,2 s) | 68,1 s (0,0 ppm) | 75,1 s (0,0 ppm) | 64,7 s (0,0 ppm) | 74,7 s (38,5 ppm) | 38,5 → 0,0 (-100 %) |

El autor menciona además una evaluación doble ciego de 16 géneros con 2 jueces independientes (32 votos), pero la información disponible no incluye los resultados numéricos de esa evaluación.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; las pruebas se realizaron en una única RTX 5090 de 32 GB, lo que sugiere que el pipeline completo cabe en 32 GB.
- GPU recomendadas: NVIDIA RTX 5090 (probado); el autor no documenta otras GPU, pero el modelo base MiniMax H3 en bf16 probablemente requiere GPUs de mayor memoria (A100, H100) para configuraciones no destiladas.
- GPU de consumo: sí, en RTX 5090 de 32 GB según las pruebas publicadas; no se confirma en modelos de 24 GB o menos.
- Opciones de despliegue: ComfyUI mediante el paquete `ComfyUI-DWD-UltraFrame`; vLLM, llama.cpp, Ollama y TGI no aplican (no es un modelo de lenguaje).
- Latencia y throughput: entre 68,1 s y 157,9 s por clip en modo `2+1` sobre RTX 5090, según resolución y número de fotogramas (de 124 a 362 fotogramas).

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DWD UltraFrame v1.0 | Adaptador DWD para vídeo | no disponible (2,55 GB) | no disponible | AGPL-3.0 | Hugging Face, ComfyUI |
| MiniMax H3 (pi-H3) base | Modelo de vídeo DiT | no disponible | no disponible | no disponible | Comfy-Org/MiniMax-H3 |
| pi-H3 (Lakonik) | Modelo de vídeo DiT | no disponible | no disponible | no disponible | Lakonik/pi-H3 |

No se dispone de datos de benchmarks de MiniMax H3 ni de pi-H3 en la información proporcionada más allá de las comparaciones de tiempo y motas incluidas en la tabla de rendimiento. No se han identificado otros adaptadores DWD comparables en la búsqueda web.

## Limitaciones y advertencias

- La información disponible no documenta sesgos conocidos del modelo; al ser un adaptador de vídeo, hereda los sesgos del modelo base MiniMax H3, que no se detallan.
- Riesgo de alucinación visual: como cualquier modelo generativo de vídeo, puede producir contenido incoherente o no fiel al prompt; el autor reporta motas residuales de hasta 5,3 ppm en algunos modos (F2L e I2V).
- Solo soporta inglés como idioma declarado; no se documenta soporte multilingüe en prompts.
- Licencia AGPL-3.0: impone obligaciones de copyleft sobre el código que lo integre y su distribución en red; es necesario revisar la compatibilidad para uso comercial propietario.
- El adaptador depende del modelo base MiniMax H3 y de versiones concretas (`Singularity_ref2va_Pruned_v1.3_int8` y `minimax_h3_ref2va_pruned_bf16`); puede no funcionar con otras variantes.
- Los tiempos publicados corresponden a una única RTX 5090 de 32 GB; el rendimiento en otras GPU no está documentado.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación independiente de la comunidad.
- La fecha de creación indicada (2026-12-06) es posterior a la fecha actual y debe tratarse con cautela.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/zappaidan/DWD-UltraFrame
- Paquete ComfyUI: https://github.com/Relic-Studios/ComfyUI-DWD-UltraFrame
- Modelo base Comfy-Org/MiniMax-H3: https://huggingface.co/Comfy-Org/MiniMax-H3
- Modelo base Lakonik/pi-H3: https://huggingface.co/Lakonik/pi-H3
- Licencia AGPL-3.0: https://www.gnu.org/licenses/agpl-3.0.en.html

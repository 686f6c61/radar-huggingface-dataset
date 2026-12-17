# Relic-Studios/DWD-UltraFrame

## Resumen

DWD UltraFrame es un adaptador de difusión sin decodificador (Decoder-Free Diffusion, DWD) en precisión mixta, distribuido como un único fichero `DWD_Ultraframe.safetensors` de 2,55 GiB con 524 tensores. Lo desarrolla Relic-Studios y está entrenado como adaptador sobre el modelo oficial MiniMax H3 Ref2VA de Comfy-Org, con destilación adicional desde el profesor Ref2VA. Su función es decodificar vídeo 1080p y 2K directamente desde los estados ocultos del DiT (`SolH3DWDHead`) en FP16, eliminando el cuello de botella del VAE de vídeo de 5B parámetros y evitando el postprocesado de desellado (`deseam = 0.0`).

El modelo resuelve un problema concreto de la familia MiniMax H3: el VAE de vídeo de 5B parámetros obliga a decodificación por mosaicos en GPU de 24 GB, con un coste de unos 156 s, y el modelo `pi-H3` original, destilado desde la rama T2V/FL2V, tiene problemas de compatibilidad con condicionamiento multi-referencia. DWD UltraFrame se destila explícitamente desde el profesor Ref2VA oficial, lo que habilita R2V con 1 a 9 imágenes de referencia junto con T2V, I2V y F2L en un solo fichero.

Es relevante ahora porque combina generación de vídeo y audio sincronizados en 1080p/2K con un modo destilado de 3 pasos (`2+1`: 2 pasos en baja resolución y 1 paso en alta resolución 2K) que, según el autor, es más rápido que `pi-H3` base en 4 pasos y cabe en una RTX 3090 de 24 GB (78,0 s en caliente y 106,6 s en frío para 1080p × 124 fotogramas).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador de difusión sin decodificador (DWD) sobre DiT de MiniMax H3 Ref2VA, con cabeza `SolH3DWDHead` y destilación DMD2 (vídeo y audio) |
| Parametros totales | No disponible (el fichero de adaptador pesa 2,55 GiB y contiene 524 tensores; los parámetros del modelo base MiniMax H3 no se indican) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Mezcla de precisión mixta en el adaptador; decodificación en FP16; el modelo base se distribuye en `pruned_int8_convrot` y `pruned_bf16` |
| Idiomas soportados | Inglés (`en`) |
| Licencia | AGPL-3.0 |
| Formato de pesos | safetensors (`DWD_Ultraframe.safetensors`) |

## Arquitectura y entrenamiento

DWD UltraFrame es un adaptador de difusión sin decodificador que sustituye la decodificación del VAE de vídeo por una cabeza que proyecta directamente los estados ocultos del DiT a píxeles de vídeo en FP16. El adaptador se entrena sobre el modelo oficial MiniMax H3 Ref2VA en sus variantes `minimax_h3_ref2va_pruned_int8_convrot.safetensors` y `minimax_h3_ref2va_pruned_bf16.safetensors`, y se destila desde el profesor Ref2VA oficial en lugar de desde la rama T2V/FL2V usada por `pi-H3`.

El entrenamiento emplea DMD2 (mode-seeking) para vídeo y Audio-DMD2 para audio, con `shift_audio = 6.0` y un bloqueo de audio en etapa 2 sobre `blocks.46..49` que, según el autor, reduce el error de velocidad de audio en etapa 2 entre un 67 % y un 81 %. El conjunto de entrenamiento se compone exclusivamente de material nativo real en 1080p y 4K (cine de acción real, animación 2D de alto fotogramaje, CGI 3D y stop-motion), sin clips generados por IA, sin PatchGAN y sin realce sintético. El adaptador admite dos configuraciones destiladas: `2+1` (3 pasos totales) y `3+1` (4 pasos totales), con conmutación en un clic desde el nodo de ComfyUI.

## Capacidades

- Generación de vídeo texto a vídeo (T2V) en 1080p y 2K.
- Generación de vídeo imagen a vídeo (I2V) con identidad bloqueada.
- Generación de vídeo con múltiples imágenes de referencia (R2V), de 1 a 9 referencias.
- Modo F2L (primer fotograma a último fotograma) para transiciones controladas.
- Generación de audio sincronizado con el vídeo mediante Audio-DMD2.
- Decodificación directa desde estados ocultos del DiT sin VAE de vídeo, con `deseam = 0.0`.
- Modos destilados de 3 pasos (`2+1`) y 4 pasos (`3+1`) con conmutación en un clic.
- Dimensiones de baja y alta resolución personalizables en el nodo de ComfyUI.
- Integración nativa en ComfyUI mediante el paquete de nodos `ComfyUI-DWD-UltraFrame`, sin dependencia de `ComfyUI-piFlow`.
- Compatibilidad con flujos T2V puros que omiten la carga del VAE de vídeo de 4,85 GiB (desde la versión v1.2.2 del paquete de nodos).
- Retroceso automático a atención densa en Ampere (SM86).

## Casos de uso

- Producción de vídeo publicitario en vertical 1080p y 2K: el modelo genera clips de 5 a 15 s con audio sincronizado en 3 pasos (`2+1`), lo que permite iterar variaciones de plano en una RTX 3090 sin recurrir a la decodificación por mosaicos del VAE de 5B.
- Creación de contenido con personajes consistentes: el modo R2V con hasta 9 imágenes de referencia mantiene la identidad del personaje entre planos, útil para series cortas o narrativa episódica donde la coherencia facial es crítica.
- Animación a partir de un fotograma clave (I2V): ilustradores y estudios de animación 2D pueden animar una ilustración fija manteniendo el diseño del personaje, un escenario en el que `pi-H3` base presenta degradación facial según las comparativas del autor.
- Transiciones controladas entre dos fotogramas (F2L): útil para montaje y postproducción, por ejemplo transiciones de estación o de estado de una escena con control del primer y último fotograma.
- Prototipado rápido de storyboards animados: con 78 s en caliente para 1080p × 124 fotogramas en RTX 3090, un equipo pequeño puede generar decenas de planos de prueba en una jornada para validar guion y dirección de arte antes de producción.
- Generación de vídeo con audio para redes sociales: el audio sincronizado integrado evita un paso separado de doblaje o diseño sonoro en clips cortos de formato vertical.
- Evaluación e investigación en destilación de modelos de difusión: el adaptador sirve como caso de estudio de DWD y DMD2 aplicados a vídeo y audio, con pesos abiertos y flujos de ComfyUI reproducibles.

## Benchmarks y rendimiento

El autor publica comparativas cualitativas y de tiempo de reloj frente a `pi-H3` base en 4 pasos y 2 pasos sobre una RTX 5090 de 32 GB, con CRF 14, sin tabla de benchmarks académicos (MMLU, HumanEval, GSM8K u otros). Los datos disponibles son:

| Escenario | DWD UltraFrame `2+1` (3 pasos) | Base `pi-H3` | Observacion |
|---|---|---|---|
| Selva 15,1 s, 1088×1920 × 362f, T2V | 21 s más rápido | Referencia | Speckle 0,0 ppm frente a 15,1 ppm (-100 %) |
| Neo-noir 8,0 s, 1440×2560 × 192f, T2V | No disponible | Referencia | Speckle 0,0 ppm frente a 9,9–18,3 ppm |
| Anime shrine maiden 8,0 s, 1440×2560 × 192f, I2V | No disponible | Referencia | Identidad bloqueada frente a degradación facial del base |
| Shrine otoño-invierno 5,2 s, 1440×2560 × 124f, F2L | No disponible | Referencia | Speckle -99,1 % frente a la malla screen-door del base |
| RTX 3090, 1080p × 124f | 78,0 s en caliente / 106,6 s en frío | VAE 5B: 156 s en modo mosaicos | Evita el límite de 24 GB |

No se han publicado resultados de benchmarks estandarizados en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el adaptador ocupa 2,55 GiB y el modelo base se ofrece en variantes `pruned_int8_convrot` y `pruned_bf16`. En flujos T2V puros se omite la carga del VAE de vídeo de 4,85 GiB.
- GPU verificada por el autor: NVIDIA RTX 3090 de 24 GB, con 78,0 s en caliente y 106,6 s en frío para 1080p × 124 fotogramas.
- GPU usada en las comparativas: NVIDIA RTX 5090 de 32 GB.
- Compatibilidad con Ampere (SM86) mediante retroceso a atención densa.
- Cabe en GPU de consumo de 24 GB; no se indica comportamiento en GPU de 16 GB o inferiores.
- Opciones de despliegue: ComfyUI v0.46 o superior con el paquete de nodos `ComfyUI-DWD-UltraFrame` (`comfy node install comfyui-dwd-ultraframe`). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo de difusión de vídeo.
- Latencia y throughput: 21 s más rápido que `pi-H3` base en 4 pasos en el benchmark de selva de 15,1 s en RTX 5090; no se publican cifras absolutas de latencia para ese caso.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DWD UltraFrame | Adaptador de 2,55 GiB sobre MiniMax H3 Ref2VA | No disponible | 3 pasos (`2+1`), más rápido que `pi-H3` 4 pasos, speckle 0,0 ppm en el caso de selva | AGPL-3.0 | Hugging Face y Comfy Registry |
| `pi-H3` (Lakonik/pi-H3) | No disponible | No disponible | 4 pasos y 2 pasos; problemas de compatibilidad con multi-referencia y artefactos screen-door | No disponible | Hugging Face |
| MiniMax H3 Ref2VA (Comfy-Org/MiniMax-H3) | VAE de vídeo de 5B incluido | No disponible | Requiere decodificación por mosaicos en 24 GB (156 s) | No disponible | Hugging Face |

## Limitaciones y advertencias

- Licencia AGPL-3.0: impone obligaciones de copyleft sobre el código derivado y puede condicionar el uso comercial cerrado; conviene revisar las implicaciones antes de integrarlo en un producto.
- Solo soporta inglés según la model card; no se documenta comportamiento multilingüe.
- El adaptador depende del modelo base MiniMax H3 Ref2VA de Comfy-Org y de `Lakonik/pi-H3`; no es un modelo autónomo y hereda las limitaciones y la licencia de sus bases.
- Riesgo de alucinación visual y de artefactos en escenas complejas: el autor reporta degradación facial en `pi-H3` base, pero no publica tasas de fallo propias ni evaluaciones independientes.
- Las comparativas de rendimiento son del propio autor, con métricas propias (speckle en ppm, tiempo de reloj) y sin revisión externa ni benchmarks estandarizados.
- La cuantización y el consumo de VRAM del modelo base no están detallados; el requisito de 24 GB está verificado solo en RTX 3090.
- No se documentan sesgos conocidos del modelo ni del conjunto de entrenamiento.
- El repositorio tiene 0 descargas en el momento de la consulta, por lo que la validación por la comunidad es mínima.

## Enlaces

- Hugging Face: https://huggingface.co/Relic-Studios/DWD-UltraFrame
- Repositorio del paquete de nodos ComfyUI: https://github.com/Relic-Studios/ComfyUI-DWD-UltraFrame
- Comfy Registry: https://registry.comfy.org/publishers/relic-studios/nodes/comfyui-dwd-ultraframe
- Modelo base MiniMax H3: https://huggingface.co/Comfy-Org/MiniMax-H3
- Modelo base `pi-H3`: https://huggingface.co/Lakonik/pi-H3
- Licencia AGPL-3.0: https://www.gnu.org/licenses/agpl-3.0.en.html

# Relic-Studios/DWD-UltraFrame

## Resumen

DWD UltraFrame es un adaptador de difusión sin decodificador (Decoder-Free Diffusion, DWD) para el modelo de generación de vídeo MiniMax H3, en su variante Ref2VA. Lo desarrolla Relic-Studios y se distribuye como un único fichero `safetensors` de 2,55 GiB (524 tensores) pensado para cargarse como nodo personalizado en ComfyUI. Su función es sustituir el decodificador VAE de vídeo de 5B parámetros del modelo base, decodificando directamente estados ocultos del DiT (`SolH3DWDHead`) en FP16 para producir vídeo 1080p y 2K sincronizado con audio.

El problema que resuelve es doble: por un lado elimina el cuello de botella de memoria y cómputo del VAE de vídeo (ahorra aproximadamente 10 GB de VRAM en pico), lo que permite ejecutar generación de vídeo de alta resolución en una RTX 3090 de 24 GB; por otro, corrige la brecha de compatibilidad con referencias múltiples que presentaba el modelo `pi-H3`, del que deriva parcialmente, al destilarse directamente del profesor oficial MiniMax H3 Ref2VA. Soporta modos T2V, I2V, F2L y R2V con entre 1 y 9 imágenes de referencia.

La relevancia actual reside en que combina destilación DMD2 (mode-seeking) con Audio-DMD2 y un esquema de pocos pasos (3 pasos en modo `2+1`, 4 pasos en `3+1`), lo que lo hace más rápido que el `pi-H3` base de 4 pasos según las mediciones del autor, además de reducir artefactos de moteado y rejilla. La información disponible es la model card del autor; no se han publicado resultados de benchmarks estándar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador Decoder-Free Diffusion (DWD) sobre DiT de MiniMax H3; cabecera `SolH3DWDHead`; destilación DMD2 + Audio-DMD2 |
| Parametros totales | no disponible (fichero de 2,55 GiB, 524 tensores; el modelo base MiniMax H3 no declara recuento en la informacion disponible) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Pesos en FP16 (mixed-precision); el modelo base se ofrece en int8 y bf16 |
| Idiomas soportados | en (ingles) |
| Licencia | AGPL-3.0 |
| Formato de pesos | safetensors (`DWD_Ultraframe.safetensors`) |

## Arquitectura y entrenamiento

El adaptador se apoya en un transformer de difusión (DiT) del modelo base MiniMax H3 y añade una cabecera de decodificación sin VAE que transforma los estados ocultos del DiT en píxeles de vídeo directamente, en FP16. La destilación emplea DMD2 (Distribution Matching Distillation 2) en modo mode-seeking sobre metraje real nativo en 1080p y 4K (cine de acción real, animación 2D a alto FPS, CGI 3D y stop-motion), sin clips generados por IA, sin `PatchGAN` y sin realce sintético. El componente de audio usa Audio-DMD2 con `shift_audio = 6.0` y un bloqueo de audio en etapa 2 sobre `blocks.46..49`, que según el autor reduce el error de velocidad de audio entre un 67 % y un 81 %.

El entrenamiento parte del profesor oficial MiniMax H3 Ref2VA (no del branch T2V/FL2V usado por `pi-H3`), lo que habilita el condicionamiento multi-referencia. El esquema de inferencia es de pocos pasos: modo `2+1` (2 pasos en baja resolución más 1 paso en alta resolución 2K, 3 pasos totales) y modo `3+1` (4 pasos totales). La decodificación no requiere post-proceso (`deseam = 0.0`) y elimina el VAE de vídeo de 5B. En GPUs Ampere (SM86) como la RTX 3090, la atención `BlockSparseAttention` de ComfyUI recae en atención densa.

## Capacidades

- Generación de vídeo texto-a-vídeo (T2V) en 1080p y 2K con audio sincronizado.
- Imagen-a-vídeo (I2V) con preservación de identidad.
- Primer y último fotograma (F2L) para transiciones controladas.
- Referencia-a-vídeo-audio (R2V) con entre 1 y 9 imágenes de referencia para bloqueo de identidad y composición multi-sujeto.
- Generación de audio sincronizado con el vídeo mediante Audio-DMD2.
- Inferencia en pocos pasos (3 o 4 pasos) con conmutación de un clic entre modos `2+1` y `3+1`.
- Dimensiones de baja y alta resolución personalizables.
- Cuatro flujos de trabajo listos para arrastrar en ComfyUI (T2V, R2V, I2V, F2L).
- Sin dependencia de `ComfyUI-piFlow`; funciona como paquete de nodos autónomo en ComfyUI v0.46+.
- Capacidades multilingües: limitadas al inglés según la model card.

## Casos de uso

- Producción de vídeo publicitario en 2K: el adaptador decodifica directamente desde el DiT sin VAE, de modo que un estudio puede generar planos de producto de 1440×2560 con audio sincronizado en una sola RTX 3090, reduciendo el coste de infraestructura frente a soluciones que requieren A100/H100.
- Creación de contenido con personajes recurrentes: el modo R2V con hasta 9 imágenes de referencia permite mantener la identidad de un personaje a lo largo de varias escenas, útil para series cortas o avatares de marca.
- Previsualización rápida de storyboards: con 3 pasos totales en modo `2+1`, el modelo permite iterar sobre prompts y semillas en cuestión de segundos, integrable en un flujo de preproducción antes del render final.
- Animación 2D estilo sakuga: el entrenamiento incluye animación 2D a alto FPS, por lo que es adecuado para generar cortes de animación con transiciones F2L entre estaciones o estados.
- Transiciones controladas entre fotogramas: el modo F2L sirve para interpolar movimientos de cámara o cambios de escena con primer y último fotograma fijados, por ejemplo en montajes musicales o vídeos de producto.
- Doblaje y vídeo con audio sincronizado: la rama Audio-DMD2 genera pista de audio alineada con la imagen, útil para vídeos explicativos o demos internas donde no se dispone de grabación de sonido.
- Prototipado en estaciones de trabajo con 24 GB: los presets integrados para RTX 3090 permiten a un desarrollador individual probar pipelines de vídeo-audio sin acceso a clústeres.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. El autor aporta comparativas de tiempo real y calidad de artefactos frente a Base `pi-H3` en una RTX 5090 de 32 GB, con CRF 14:

| Comparativa | DWD UltraFrame `2+1` | Base `pi-H3` |
|---|---|---|
| T2V bosque 1088×1920, 362 fotogramas (15,1 s) | 21 s más rápido; moteado 0,0 ppm | moteado 15,1 ppm |
| T2V neo-noir 1440×2560, 192 fotogramas (8,0 s) | moteado 0,0 ppm | moteado 9,9–18,3 ppm |
| F2L santuario 1440×2560, 124 fotogramas (5,2 s) | reducción de moteado del 99,1 % | rejilla screen-door visible |
| I2V santuario 1440×2560, 192 fotogramas (8,0 s) | identidad bloqueada | deformación facial |

No se dispone de cifras absolutas de latencia o throughput por paso en la información proporcionada.

## Requisitos de hardware

- VRAM estimada: el adaptador elimina el VAE de vídeo de 5B y ahorra aproximadamente 10 GB de VRAM en pico respecto al flujo con VAE; los presets integrados apuntan a 24 GB.
- GPU recomendadas: RTX 3090 (24 GB) como objetivo mínimo declarado; RTX 5090 (32 GB) usada en las comparativas del autor; no se documentan requisitos para A100/H100.
- Cabe en GPU de consumo: sí, en RTX 3090 y superiores con 24 GB o más.
- Despliegue: ComfyUI v0.46+ con el paquete de nodos `comfyui-dwd-ultraframe` (instalación mediante `comfy node install comfyui-dwd-ultraframe`). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo de difusión de vídeo.
- En Ampere (SM86) la atención `BlockSparseAttention` recae en atención densa, lo que puede aumentar el uso de memoria frente a GPUs más recientes.
- Latencia y throughput: no disponibles de forma absoluta; las comparativas relativas indican que el modo `2+1` es más rápido que el `pi-H3` base de 4 pasos en los seis casos reportados.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DWD UltraFrame | Adaptador DWD para MiniMax H3 Ref2VA | no disponible (2,55 GiB, 524 tensores) | no disponible | AGPL-3.0 | Hugging Face + Comfy Registry |
| Base `pi-H3` (Lakonik/pi-H3) | Destilado de MiniMax H3 (branch T2V/FL2V) | no disponible | no disponible | no disponible | Hugging Face |
| MiniMax H3 Ref2VA (Comfy-Org) | Modelo base de vídeo-audio | no disponible | no disponible | no disponible | Hugging Face |

La comparación se limita a los tres modelos citados en la información; no se dispone de datos de parámetros, contexto ni licencia de las alternativas para una comparación cuantitativa completa.

## Limitaciones y advertencias

- Solo soporta inglés según la model card; no se documentan capacidades multilingües.
- Depende del modelo base MiniMax H3 Ref2VA (versiones pruned int8 y bf16); no funciona de forma autónoma.
- Licencia AGPL-3.0: el uso comercial requiere revisar las obligaciones de copyleft y distribución del código fuente si se ofrece como servicio en red.
- Las métricas de calidad (reducción de moteado, tiempos) provienen del propio autor y no han sido verificadas de forma independiente.
- No hay resultados de benchmarks estándar ni evaluación externa de sesgos o alucinación visual.
- El rendimiento en GPUs distintas de las probadas (RTX 3090, RTX 5090) no está documentado; en Ampere la atención dispersa no se aprovecha.
- Riesgo de artefactos en escenas complejas o con muchas referencias no cuantificado en la información disponible.
- El repositorio registra 0 descargas y 1 like en el momento de la consulta, lo que indica adopción todavía muy limitada.

## Enlaces

- Hugging Face: https://huggingface.co/Relic-Studios/DWD-UltraFrame
- Repositorio del nodo ComfyUI: https://github.com/Relic-Studios/ComfyUI-DWD-UltraFrame
- Comfy Registry: https://registry.comfy.org/publishers/relic-studios/nodes/comfyui-dwd-ultraframe
- Modelo base MiniMax H3: https://huggingface.co/Comfy-Org/MiniMax-H3
- Modelo `pi-H3`: https://huggingface.co/Lakonik/pi-H3
- Licencia AGPL-3.0: https://www.gnu.org/licenses/agpl-3.0.en.html

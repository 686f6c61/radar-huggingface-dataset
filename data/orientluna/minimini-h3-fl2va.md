# OrientLuna/MiniMini-H3-FL2VA

## Resumen

MiniMini-H3-FL2VA es una destilación compacta y cuantizada del modelo MiniMax-H3 FL2VA, desarrollada por OrientLuna. Se trata de un motor de generación de vídeo y audio que cubre las tareas de texto-a-vídeo (T2V), imagen-a-vídeo (I2V) y generación conjunta de primer y último fotograma con audio estéreo a 32 kHz (FL2VA). Su objetivo es hacer viable la inferencia de un modelo DiT de gran tamano en GPUs de consumo de 12 a 16 GiB de VRAM, algo imposible con el checkpoint oficial.

El modelo parte del MiniMax-H3 de MiniMaxAI y aplica una combinación de cuantización mixta W3A8/W4A8 con SVDQuant, manteniendo intactas la anchura FFN de 14336 y las 56 cabezas de atención en los 50 bloques del DiT. El resultado es un checkpoint de 9,29 GiB que reduce el tamano en disco aproximadamente un 54 % respecto al INT8 oficial de 20 GiB, con una penalización de velocidad de entre el 5 y el 15 % en una RTX 4090.

Es relevante ahora porque demuestra que es posible ejecutar generación de vídeo con audio sincronizado en hardware de consumo, mediante un ecosistema de runtime propio (OrbitX2V) y flujos de trabajo listos para ComfyUI. La ficha se centra en los datos publicados en la model card; no se dispone de información sobre idiomas soportados ni de benchmarks estándar de calidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DiT (Diffusion Transformer) derivado de MiniMax-H3, con cuantización SVDQuant y precisión mixta W3A8/W4A8 |
| Parametros totales | no disponible (checkpoint cuantizado de 9,29 GiB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (generación de vídeo: hasta 5 s, 1024×576, 124 fotogramas) |
| Tipos de cuantizacion | W3A8 y W4A8 mixtos; 128 capas `w3a8_int8`, 80 capas `asym_w4a8_int8`, 100 bypasses residuales SVDQuant de rango 32 |
| Idiomas soportados | no disponible |
| Licencia | minimax-h3-community-license-agreement |
| Formato de pesos | safetensors (`minimini-h3-fl2va-svdq-v1.0.safetensors`) |

## Arquitectura y entrenamiento

El modelo es un transformer de difusión (DiT) con 50 bloques que conserva la anchura FFN de 14336 y las 56 cabezas de atención del MiniMax-H3 original. La innovación principal reside en la cuantización: las capas lineales del DiT se cuantizan a un formato mixto con 128 capas en `w3a8_int8` y 80 capas en `asym_w4a8_int8`, complementadas con 100 bypasses residuales SVDQuant de rango 32 que compensan la pérdida de precisión. Esta combinación permite reducir el peso a 9,29 GiB sin recortar la anchura ni el número de cabezas.

El entrenamiento incluye una fase de destilación de movimiento con objetivos de primera diferencia temporal y RMS de velocidad, tomando como referencia el checkpoint INT8 oficial de MiniMax-H3. No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO. El modelo requiere un runtime específico (OrbitX2V >= 0.5.0) y no es compatible con el cargador estándar `Load Diffusion Model` de ComfyUI.

## Capacidades

- Generación de vídeo a partir de texto (T2V) con resolución de hasta 1024×576 y clips de hasta 5 segundos (124 fotogramas).
- Generación de vídeo a partir de imagen (I2V), usando un fotograma de referencia como condición inicial.
- Generación conjunta de primer y último fotograma con audio (FL2VA), que produce vídeo y audio estéreo a 32 kHz de forma sincronizada.
- Generación de audio estéreo a 32 kHz integrada en el pipeline de vídeo.
- Control de movimiento mediante destilación temporal, con objetivos de primera diferencia y velocidad RMS.
- Compatibilidad con LoRAs a través del cargador `OrbitX2VLoRALoader`, preservando las capas cuantizadas.
- Ejecución en GPUs de consumo de 12 a 16 GiB, con flujos de trabajo preconfigurados para 16 GB (5 s) y 10 GB (clips cortos de 0,9 s).
- No se documentan capacidades de tool calling, agentes ni razonamiento multi-paso; el modelo está orientado exclusivamente a generación multimedia.

## Casos de uso

- Creación de clips publicitarios cortos: el modelo puede generar vídeos de 5 segundos a 1024×576 con audio estéreo a partir de un texto o una imagen, suficiente para anuncios en redes sociales. La ventana de 124 fotogramas y la resolución permiten un formato vertical u horizontal sin reescalado.
- Previsualización de storyboards: un equipo de producción puede convertir un fotograma clave en un clip animado de 5 segundos para validar la dirección de arte antes de rodar, usando el modo I2V con el fotograma de referencia como condición.
- Generación de transiciones entre dos fotogramas: el modo FL2VA permite crear la interpolación animada entre el primer y el último fotograma de una escena, útil para montajes y animáticas.
- Doblaje y sonorización rápida: al generar audio estéreo a 32 kHz junto con el vídeo, el modelo sirve para prototipos de escenas con sonido ambiente sincronizado sin necesidad de un pipeline de audio separado.
- Iteración en estaciones de trabajo con una sola GPU: con 12,10-12,16 GiB de VRAM en una RTX 4090, un estudio pequeno puede ejecutar el modelo de forma residente sin streaming asíncrono de bloques, reduciendo la complejidad de despliegue.
- Pruebas de concepto en GPUs de 10 GB: el flujo `workflow_comfyui_10g_pi_h3.json` permite generar clips cortos de 0,9 s (640×384, 22 fotogramas) en tarjetas de 10 GB, adecuado para validar prompts e ideas antes de escalar a hardware mayor.
- Integración en ComfyUI para artistas técnicos: al arrastrar los flujos JSON preconfigurados, el modelo se integra en grafos de ComfyUI existentes, lo que facilita la experimentación con LoRAs y la combinación con otros nodos.

## Benchmarks y rendimiento

Los datos publicados corresponden a mediciones en una RTX 4090 con resolución 1024×576, 124 fotogramas y 20 pasos, comparando con el checkpoint INT8 oficial en modo de streaming asíncrono de bloques (`keep=24`).

| Escena | Modelo | VRAM pico | Tiempo de denoise | Ratio de movimiento vs INT8 | PSNR vs INT8 |
|---|---|---|---|---|---|
| Blacksmith Forge | INT8 oficial (`keep=24`) | 13,42 GiB | 140,48 s | 1,000× | — |
| Blacksmith Forge | MiniMini-H3-FL2VA v1.0 | 12,12 GiB | 159,94 s | 1,099× | 21,38 dB |
| Cyberpunk Rain | INT8 oficial (`keep=24`) | 13,41 GiB | 139,80 s | 1,000× | — |
| Cyberpunk Rain | MiniMini-H3-FL2VA v1.0 | 12,10 GiB | 147,42 s | 0,768× | 12,02 dB |
| Raw Clay Pottery | INT8 oficial (`keep=24`) | 13,43 GiB | 140,19 s | 1,000× | — |
| Raw Clay Pottery | MiniMini-H3-FL2VA v1.0 | 12,10 GiB | 161,15 s | 0,840× | 23,19 dB |
| Midnight Cafe (FL2VA) | INT8 oficial (`keep=24`) | 13,53 GiB | 152,39 s | 1,000× | — |
| Midnight Cafe (FL2VA) | MiniMini-H3-FL2VA v1.0 | 12,16 GiB | 161,25 s | 0,988× | 20,36 dB |

El autor senala que el PSNR bajo de Cyberpunk Rain (12,02 dB) se debe a diferencias en las trayectorias de cámara y multitud respecto al profesor INT8, no a una pérdida de detalle. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada: 12,10-12,16 GiB en residente completo de los 50 bloques; el checkpoint ocupa 9,29 GiB en disco.
- GPU de 16 GB o más: ejecuta el flujo completo de 5 s (1024×576, 124 fotogramas) para T2V, I2V y FL2VA con `workflow_comfyui_16g.json`. En GPUs físicas de 16 GB se recomienda lanzar ComfyUI con `--reserve-vram 3.5` o usar `OrbitX2VLoadTextEncoder` con descarga automática.
- GPU de 10 GB: ejecuta clips cortos de 0,9 s (640×384, 22 fotogramas) en T2V con `workflow_comfyui_10g_pi_h3.json`, que emplea `Lakonik/pi-H3` con 4 pasos DWD, `Qwen/Qwen3-VL-8B-Instruct` y `NicoLab28/ClipProj-MiniMax-H3`.
- GPU recomendadas: RTX 4090 (mediciones publicadas), A100 y H100 para mayor throughput; no se documentan mediciones en estas últimas.
- Cabe en GPU de consumo: sí, en RTX 4090 y tarjetas con 12-16 GiB; para 16 GB físicos se recomienda reservar VRAM.
- Opciones de despliegue: ComfyUI con `ComfyUI-OrbitX2V >= 0.5.0` (cargador `OrbitX2VLoadDiT`) o el runtime CLI `orbit-x2v >= 0.5.0` con el preset `configs/minimini_h3_fl2va_svdq_16g.json`. Requiere `comfy-kitchen >= 0.2.42` y soporte de `w3a8_int8`. No es compatible con el cargador estándar de ComfyUI.
- Latencia y throughput: 147-161 s de denoise por clip de 5 s en RTX 4090, es decir, entre un 5 y un 15 % más lento que el INT8 oficial con streaming asíncrono.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / salida | VRAM pico | Tiempo de denoise (RTX 4090) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| MiniMini-H3-FL2VA v1.0 | no disponible (9,29 GiB) | 5 s, 1024×576, 124 f | 12,10-12,16 GiB | 147-161 s | minimax-h3-community-license-agreement | Hugging Face y ModelScope |
| MiniMax-H3 INT8 oficial | no disponible (20 GiB) | 5 s, 1024×576, 124 f | 13,41-13,53 GiB | 139-152 s | minimax-h3-community-license-agreement | Comfy-Org/MiniMax-H3 |
| pi-H3 (Lakonik) | no disponible | clips de 0,9 s, 640×384, 22 f | orientado a 10 GB | no disponible | no disponible | usado como companion en el flujo de 10 GB |

La comparativa se limita a los modelos mencionados en la información disponible; no se dispone de datos de otros modelos de vídeo comparables (por ejemplo, de familias alternativas) para esta ficha.

## Limitaciones y advertencias

- Requiere un runtime específico: no funciona con el cargador estándar `Load Diffusion Model` de ComfyUI; es obligatorio `ComfyUI-OrbitX2V >= 0.5.0` o `orbit-x2v >= 0.5.0`, además de `comfy-kitchen >= 0.2.42` y soporte de `w3a8_int8`.
- La licencia es la `minimax-h3-community-license-agreement`, distinta de las licencias open source habituales; es necesario revisar sus términos antes de un uso comercial.
- La cuantización W3A8/W4A8 introduce pérdida de fidelidad respecto al INT8 oficial, con PSNR de 12,02 a 23,19 dB según la escena; el propio autor documenta un caso de divergencia de trayectorias.
- El modelo es un 5-15 % más lento que el INT8 oficial con streaming asíncrono en RTX 4090, aunque reduce el tamano en disco aproximadamente un 54 %.
- La generación está limitada a clips de 5 s y 1024×576; no se documentan resoluciones ni duraciones mayores.
- No se dispone de información sobre idiomas soportados, sesgos conocidos ni tasas de alucinación; al ser un modelo de generación multimedia, el riesgo principal es la deriva visual y la falta de coherencia temporal en escenas complejas.
- El flujo de 10 GB solo cubre T2V con clips de 0,9 s; para I2V o FL2VA se recomienda 16 GB o más.
- No se han publicado benchmarks estándar de calidad (FVD, CLIP score u otros) en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/OrientLuna/MiniMini-H3-FL2VA
- ModelScope: https://modelscope.cn/models/OrientLuna/MiniMini-H3-FL2VA
- Repositorio ComfyUI-OrbitX2V: https://github.com/OrientLuna/ComfyUI-OrbitX2V
- Repositorio OrbitX2V: https://github.com/OrientLuna/OrbitX2V
- Modelo base MiniMax-H3: https://huggingface.co/MiniMaxAI/MiniMax-H3
- Companion models: https://huggingface.co/Comfy-Org/MiniMax-H3
- Modelo pi-H3 (flujo de 10 GB): https://huggingface.co/Lakonik/pi-H3
- ClipProj-MiniMax-H3: https://huggingface.co/NicoLab28/ClipProj-MiniMax-H3
- Qwen3-VL-8B-Instruct: https://huggingface.co/Qwen/Qwen3-VL-8B-Instruct

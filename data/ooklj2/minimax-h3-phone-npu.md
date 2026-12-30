# ooklj2/MiniMax-H3-Phone-NPU

## Resumen
MiniMax-H3-Phone-NPU es una conversión no oficial de MiniMax H3 (generación conjunta de vídeo y audio) empaquetada por el usuario ooklj2 para ejecutarse íntegramente en la NPU Hexagon de Qualcomm de teléfonos Android, dentro de la app Neuralnautica. No está desarrollada ni respaldada por MiniMax, Lakonik, lightx2v ni Qualcomm. El paquete parte del modelo base MiniMaxAI/MiniMax-H3 (bloque DiT FL2VA de vídeo-audio, codificador de texto y visión Qwen3-VL de 32B y VAE de vídeo y audio) y del adaptador destilado pi-H3 de Lakonik, que permite generación en dos pasos.

Su relevancia radica en que traslada a un móvil Snapdragon una tarea habitualmente reservada a servidores: generación de vídeo sincronizado con audio (voz, efectos, ambiente) 100 % sin conexión. Los pesos están preempaquetados en el formato en mosaico de ggml-hexagon (llama.cpp b12898) y cuantizados a 8 bits (Q8_0) o 5 bits (Q5_0), con un repositorio de 80,8 GB y un paquete opcional Ref2VA de 14,3 GB para imágenes de referencia.

Es un artefacto de despliegue específico de dispositivo, no un conjunto de pesos de propósito general: no carga en ComfyUI, Diffusers ni llama.cpp estándar sin el motor de Neuralnautica, y solo funciona en NPU Hexagon de Snapdragon de 64 bits (Android 13 o superior).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DiT de vídeo-audio (MiniMax H3 FL2VA / Ref2VA) con codificador de texto y visión Qwen3-VL 32B y VAE de vídeo y audio; adaptador destilado pi-H3 de 2 pasos |
| Parametros totales | no disponible (el codificador de texto y visión que lo acompaña es Qwen3-VL 32B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0 (53,1 GB) y Q5_0 (45,9 GB); paquete Ref2VA opcional en Q5_0 (14,3 GB); torre de visión y VAE 2D en FP16; reparto de 80,8 GB en el repositorio |
| Idiomas soportados | no disponible |
| Licencia | MiniMax H3 Community License (licencia "other") |
| Formato de pesos | pesos preempaquetados en el diseño de memoria en mosaico de ggml-hexagon (llama.cpp b12898) y archivos propios de Neuralnautica (.h3m, .h3v, .h3i, .h3e) más decodificador de audio ncnn |

## Arquitectura y entrenamiento
El modelo sigue la arquitectura de MiniMax H3: un DiT (transformer de difusión) que genera de forma conjunta vídeo y audio, acompañado de un codificador multimodal Qwen3-VL de 32B para texto e imagen, un VAE de vídeo y un VAE/decodificador de audio. Sobre la base FL2VA se aplica el adaptador destilado pi-H3 de Lakonik, que fusiona el modelo para producir vídeo a partir de texto en dos pasadas de NPU y para condicionar por primer y último fotograma. El paquete opcional Ref2VA incorpora el adaptador Minimax-H3-Turbo de lightx2v de 4 pasos para generación con imágenes de referencia (hasta tres, etiquetadas como Picture 1 a Picture 3) en cuatro pasadas.

No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni el uso de RLHF o DPO en la información proporcionada. La innovación técnica de este repositorio no está en el entrenamiento sino en el despliegue: las matrices del transformer se reorganizan previamente al diseño de memoria en mosaico de ggml-hexagon y se cuantizan a 8 o 5 bits para caber en el límite de aproximadamente 3,35 GB de max_vmem de la NPU Hexagon, con el decodificador de audio ejecutándose en ncnn.

## Capacidades
- Generación conjunta de vídeo y audio sincronizado (voz, efectos de sonido y ambiente) totalmente sin conexión en un teléfono Snapdragon.
- Texto a vídeo con audio (T2V) en dos pasadas de NPU mediante pi-H3.
- Imagen a vídeo (I2V) con fotograma inicial, final o ambos, usando la torre de visión Qwen3-VL en el dispositivo y el codificador de fotogramas VAE 2D en FP16.
- Continuación desde el último fotograma para encadenar escenas de varios planos.
- Generación con imágenes de referencia (paquete opcional Ref2VA): hasta tres imágenes de sujeto o escena en cuatro pasadas.
- Resoluciones de 512x288, 288x512, 640x352 y 352x640 con duraciones de hasta 5,2 segundos (124 fotogramas a 24 fps).
- Planificación de películas multi-plano combinada con el planificador de películas Gemma 4 E2B de Neuralnautica, que une de 2 a 6 planos con audio AAC sincronizado.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni multilingüismo específicas.

## Casos de uso
- Creación de clips cortos sin conexión en movilidad: un periodista o creador puede generar un vídeo de 5,2 segundos con sonido directamente en el teléfono, sin PC ni API en la nube, útil en entornos sin cobertura.
- Prototipado rápido de escenas para guiones: con las modalidades T2V e I2V se pueden iterar ideas de plano a 512x288 en unos 3,7 minutos en un Motorola Razr Fold, antes de pasar a producción.
- Animación de fotografías con primer y último fotograma: la torre de visión Qwen3-VL en el dispositivo permite condicionar la transición entre dos imágenes fijas, adecuado para animar retratos o productos.
- Vídeos con personajes recurrentes mediante Ref2VA: hasta tres imágenes de referencia mantienen la coherencia de sujeto o escena en el plano, útil para series cortas de contenido de marca.
- Películas multi-plano encadenadas: combinando la continuación desde el último fotograma con el planificador Gemma 4 E2B se montan cortos de 2 a 6 planos con audio sincronizado, aplicable a narraciones breves o anuncios.
- Investigación sobre inferencia en NPU: el repositorio sirve para estudiar cuantización Q5_0 frente a Q8_0, límites de memoria de Hexagon y comportamiento térmico en dispositivos reales, con datos medidos en Razr Fold y Galaxy S24 Ultra.
- Demostraciones educativas de IA generativa local: permite mostrar generación de vídeo-audio en un aula o feria sin infraestructura de red ni servidores.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks (MMLU, HumanEval, GSM8K u otros) en la información disponible. Sí se incluyen mediciones de rendimiento en dispositivos reales:

| Dispositivo | SoC / NPU Hexagon | RAM | Resultado medido |
|---|---|---|---|
| Motorola Razr Fold | Snapdragon SM8845 (v81) | 16 GB | Clip de 5,2 s en frío: ~3,7 min (512x288), ~5,3 min (640x352); Ref2VA con 3 referencias ~5,8 min; 43/43 ejecuciones repetibles verificadas |
| Samsung Galaxy S24 Ultra | Snapdragon 8 Gen 3, SM8650 (v75) | 12 GB | Autotest de NPU superado (15,5 TFLOP/s); clip de 5,2 s a 512x288 en Q5_0 con sonido en ~12 min cargando (~7,5 min en pausas térmicas) |
| Snapdragon 8 Gen 2 / 8 Elite / más nuevos | v73, v79, v85 | 12-16 GB o más | Sin probar; bibliotecas incluidas en la app, requiere superar el autotest de NPU |

## Requisitos de hardware
- VRAM o memoria: no aplica VRAM de GPU; se requieren unos 6,5 GB de RAM libre durante la generación y entre 46 y 68 GB de almacenamiento libre según el paquete descargado.
- NPU: exclusivamente Qualcomm Hexagon en Snapdragon de 64 bits con Android 13 o superior; no funciona en Google Tensor (Pixel), Exynos, MediaTek ni Apple silicon.
- Límite de memoria de la NPU: aproximadamente 3,35 GB de max_vmem, lo que restringe la resolución expuesta en la app a 640x352; 832x480 o más se probaron por CLI pero no están disponibles en la interfaz.
- GPU de sobremesa: no aplica; los pesos no cargan en ComfyUI, Diffusers ni llama.cpp estándar sin el motor de Neuralnautica.
- Opciones de despliegue: app Neuralnautica para Android (descarga de pesos por Wi-Fi con verificación SHA-256 automática); runtime ggml-hexagon de llama.cpp b12898 para el transformer y ncnn para el decodificador de audio.
- Latencia y throughput medidos: 5,2 s de vídeo en ~3,7 min (512x288) y ~5,3 min (640x352) en Razr Fold; ~12 min en Galaxy S24 Ultra con Q5_0, con pausas térmicas de ~7,5 min; la decodificación VAE en el dispositivo consume en torno al 30-35 % del tiempo total del clip.
- Generaciones de Hexagon con bibliotecas incluidas pero no probadas en hardware físico: v73, v79 y v85.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MiniMax-H3-Phone-NPU (este repositorio) | no disponible (codificador Qwen3-VL 32B incluido) | no disponible | ~3,7-5,3 min por clip de 5,2 s en Razr Fold; ~12 min en S24 Ultra | MiniMax H3 Community License | Hugging Face; requiere app Neuralnautica y NPU Snapdragon |
| MiniMaxAI/MiniMax-H3 (base) | no disponible | no disponible | no disponible | licencia de MiniMax (no detallada en la información) | Hugging Face; orientado a PC/servidor |
| Lakonik/pi-H3 (adaptador destilado) | no disponible | no disponible | no disponible | no disponible | Hugging Face |
| lightx2v Minimax-H3-Turbo | no disponible | no disponible | generación en 4 pasos (solo referencia, sin cifras) | no disponible | incluido como paquete Ref2VA |

No se dispone de datos suficientes para comparar con alternativas de generación de vídeo-audio en dispositivo de otros fabricantes.

## Limitaciones y advertencias
- Solo funciona en NPU Hexagon de Snapdragon de 64 bits (Android 13 o superior); no es compatible con Google Tensor, Exynos, MediaTek ni Apple silicon.
- No son pesos de propósito general: no cargan en ComfyUI, Diffusers ni llama.cpp estándar sin el motor de Neuralnautica.
- Limitación de resolución en la app: máximo 640x352 por el límite de max_vmem de la NPU (~3,35 GB); las resoluciones de 832x480 o superiores no están expuestas en la interfaz.
- No se pueden combinar las imágenes de referencia (Ref2VA) con fotograma inicial o final en el mismo plano, y no hay carga de LoRA.
- Estrangulamiento térmico: los teléfonos con límites térmicos ajustados pausan entre bloques para refrigerarse; en el S24 Ultra las pausas térmicas sumaron ~7,5 min.
- En el S24 Ultra se observó que las huellas de la primera pasada variaban ligeramente entre ejecuciones idénticas, aunque los clips se generaron correctamente.
- Riesgo de alucinación y sesgos: no se han publicado evaluaciones de calidad, sesgos o alucinación en la información disponible; son pesos cuantizados a 5 u 8 bits, con la posible pérdida de fidelidad asociada frente a los pesos originales.
- Idiomas soportados: no disponible, por lo que no se puede confirmar el rendimiento multilingüe del audio generado.
- Licencia MiniMax H3 Community License: no se detallan en la información disponible las restricciones para uso comercial; conviene revisar el archivo LICENSE antes de producción.
- Es un paquete no oficial: no cuenta con respaldo de MiniMax, Lakonik, lightx2v ni Qualcomm, y las bibliotecas para Hexagon v73, v79 y v85 aún no se han probado en hardware físico.
- Consumo de almacenamiento elevado: 46-68 GB libres necesarios y 6,5 GB de RAM libre durante la generación.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/ooklj2/MiniMax-H3-Phone-NPU
- Repositorio de la app Neuralnautica: https://github.com/MajinN00b/Neuralnautica
- Modelo base MiniMaxAI/MiniMax-H3: https://huggingface.co/MiniMaxAI/MiniMax-H3
- Adaptador pi-H3 de Lakonik: https://huggingface.co/Lakonik/pi-H3
- Licencia (archivo LICENSE del repositorio): https://huggingface.co/ooklj2/MiniMax-H3-Phone-NPU/blob/main/LICENSE

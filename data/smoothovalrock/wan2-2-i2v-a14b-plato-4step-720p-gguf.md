# smoothovalrock/Wan2.2-I2V-A14B-Plato-4Step-720p-GGUF

## Resumen

Wan2.2-I2V-A14B-Plato-4Step-720p-GGUF es una cuantización GGUF de precisión mixta del modelo de generación de vídeo imagen-a-vídeo Wan 2.2 I2V A14B, redistribuida por el usuario smoothovalrock a partir del maestro FP32 de 106,5 GiB (dos etapas de 53,23 GiB) destilado a 4 pasos con LightX2V 260412 en resolución 720p. El objetivo es hacer viable la inferencia de un modelo de vídeo de gran tamaño en GPU de consumo (12, 16 y 24 GB de VRAM) sin perder calidad perceptible frente a cuantizaciones uniformes.

La aproximación técnica no es una cuantización genérica: el autor aplica calibración por activaciones y asignación de bits mediante un criterio de Jacobiano de velocidad de flujo (flow-velocity Jacobian), de modo que los bloques tempranos de estructura y detalle y las proyecciones de cross-attention reciben precisiones más altas (IQ4_XS, Q5_K, Q6_K, Q8_0) mientras el resto se comprime más agresivamente. El resultado son tres paquetes (Plato-12GB, Plato-16GB y Plato-24GB) que se cargan directamente en ComfyUI con el nodo UnetLoaderGGUF, sin plugins personalizados ni LoRA externos.

Es relevante ahora porque la generación de vídeo de alta fidelidad seguía siendo territorio de A100/H100; este tipo de cuantizaciones calibradas por etapa de ruido permite flujos de trabajo de vídeo a 720p en 4 pasos sobre tarjetas RTX de gama media-alta, con un tamaño de repositorio de 54,4 GB repartido entre las variantes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de difusión de vídeo imagen-a-vídeo en dos etapas (HighNoise / LowNoise); arquitectura interna de la red no detallada en la información disponible |
| Parametros totales | 14.288.901.184 (suma de ambas etapas, metadatos del Hub) |
| Parametros activos | no disponible (no se indica si es MoE) |
| Longitud de contexto | no disponible (modelo de difusión, no de lenguaje) |
| Tipos de cuantizacion | GGUF con mezcla Pareto: IQ4_XS, Q5_K, Q6_K, Q8_0 (asignación por bloques calibrada) |
| Idiomas soportados | en, zh |
| Licencia | mitnc-1.0 (etiqueta `other` en el Hub) |
| Formato de pesos | GGUF (dos ficheros por variante: HighNoise y LowNoise) |

## Arquitectura y entrenamiento

El modelo base es Wan-AI/Wan2.2-I2V-A14B, un generador de vídeo imagen-a-vídeo con un total de 14.288.901.184 parámetros repartidos en dos etapas separadas (HighNoise y LowNoise), cada una con un maestro FP32 de 53,23 GiB en la versión de referencia. Sobre ese base se aplica la destilación a 4 pasos de LightX2V (lightx2v/Wan2.2-Distill-Models, variante 260412 720p), que reduce el número de pasos de muestreo necesarios para producir un clip a 720p.

La cuantización de esta ficha se construye directamente desde los pesos maestros FP32 de 106,5 GiB mediante calibración por activaciones y una asignación de bits guiada por el Jacobiano de velocidad de flujo, que mide la sensibilidad de la salida a cada bloque. Con ese criterio, los bloques tempranos de estructura y detalle y las proyecciones de cross-attention se promocionan a IQ4_XS/Q5_K/Q6_K/Q8_0 y el resto se comprime más. El autor reporta mejoras de +1,60 dB de PSNR de vídeo (Plato-12GB frente a Q3_K_M uniforme, 6 escenas I2V retenidas), +1,56 dB de PSNR de vídeo y +1,40 dB de SNR latente (Plato-16GB frente a Q4_K_M uniforme, ahorrando 246 MiB). No se detallan en la información disponible la composición del dataset de entrenamiento, el número de tokens de vídeo, ni si hubo RLHF/DPO, preferencias u otras fases de ajuste.

## Capacidades

- Generación de vídeo imagen-a-vídeo a 720p en 4 pasos de muestreo (destilado LightX2V).
- Inferencia en dos etapas de ruido coordinadas (HighNoise y LowNoise), con ficheros GGUF independientes por etapa.
- Carga nativa en ComfyUI mediante el nodo UnetLoaderGGUF, sin plugins personalizados ni LoRA externos.
- Uso bilingüe (inglés y chino) en las indicaciones de texto asociadas al pipeline.
- Tres presupuestos de VRAM preajustados: 12 GB (6,56 GiB por etapa), 16 GB (8,76 GiB por etapa, recomendado) y 24 GB (10,02 GiB por etapa, máxima fidelidad y soporte RDNA3 WMMA).
- Flujo de trabajo incluido en el repositorio (`workflows/wan22_i2v_plato_4step_720p_comfyui.json`).
- No dispone de tool calling, agentes, razonamiento multi-paso ni capacidades de audio o visión de propósito general; es un modelo de generación de vídeo, no un modelo de lenguaje.

## Casos de uso

- Generación de clips de vídeo a 720p en estaciones de trabajo con una RTX 4060 Ti 16GB o 4070 Ti Super: la variante Plato-16GB (8,76 GiB por etapa) cabe en memoria y se carga directamente en ComfyUI con UnetLoaderGGUF, sin necesidad de repositorios de fuentes ni ajustes manuales.
- Prototipado de imagen-a-vídeo en equipos con 12 GB de VRAM: la variante Plato-12GB (6,56 GiB por etapa) permite iterar sobre prompts y fotogramas iniciales en tarjetas como RTX 3060 12GB o RTX 4070, manteniendo una calidad de PSNR superior a una cuantización Q3_K_M uniforme según el autor.
- Producción de vídeo corto para redes y contenidos: los 4 pasos de muestreo reducen el coste por clip, lo que encaja en pipelines por lotes de clips separados de 720p generados a partir de una imagen fija.
- Flujos de trabajo de edición y animación de fotografías: se usa la imagen del usuario como fotograma inicial y se pide una animación de corta duración; el modelo bilingüe (en/zh) permite indicaciones en inglés o chino.
- Investigación comparativa sobre cuantización de modelos de difusión de vídeo: el repositorio ofrece tres puntos de operación con métricas reportadas de PSNR y SNR latente, útiles para reproducir el estudio de asignación de bits por bloques.
- Despliegue en nodos con GPU AMD de gama alta: la variante Plato-24GB (10,02 GiB por etapa) está indicada para 24 GB de VRAM y soporte RDNA3 WMMA, lo que permite usar el modelo en hardware no NVIDIA dentro de ComfyUI.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor reporta únicamente métricas de reconstrucción de la propia cuantización (no de calidad del vídeo frente a modelos de terceros):

| Comparación | Métrica reportada | Diferencia |
|---|---|---|
| Plato-12GB (6,56 GiB/etapa) frente a Q3_K_M uniforme (6,69 GiB) | PSNR de vídeo en 6 escenas I2V retenidas | +1,60 dB |
| Plato-16GB (8,76 GiB/etapa) frente a Q4_K_M uniforme (9,00 GiB) | PSNR de vídeo / SNR latente | +1,56 dB / +1,40 dB |
| Plato-16GB frente a Q4_K_M uniforme | Ahorro de tamaño | 246 MiB |

No hay datos de MMLU, HumanEval, GSM8K ni equivalentes, al no tratarse de un modelo de lenguaje.

## Requisitos de hardware

- VRAM estimada para inferencia: 6,56 GiB por etapa con Plato-12GB; 8,76 GiB por etapa con Plato-16GB; 10,02 GiB por etapa con Plato-24GB. Cada variante incluye dos ficheros (HighNoise y LowNoise) que se usan secuencialmente.
- GPU recomendadas por variante: Plato-12GB para RTX 3060 12GB, RTX 4070 y 4070 Super; Plato-16GB para RTX 4060 Ti 16GB, 4070 Ti Super, 4080, 5070 Ti y 5080; Plato-24GB para tarjetas de 24 GB, con soporte indicado para RDNA3 WMMA.
- Cabe en GPU de consumo: sí, en todas las variantes, incluida una RTX 3060 de 12 GB.
- Opciones de despliegue: ComfyUI con ComfyUI-GGUF (nodo UnetLoaderGGUF). La información disponible no menciona compatibilidad con vLLM, llama.cpp, Ollama ni TGI, que además no aplican a un modelo de difusión.
- Latencia y throughput estimados: no disponible en la información proporcionada. El aliciente de rendimiento es el muestreo en 4 pasos de la destilación LightX2V.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / resolución | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Wan2.2-I2V-A14B-Plato-4Step-720p-GGUF | 14.288.901.184 | 720p, 4 pasos | GGUF mixta (IQ4_XS, Q5_K, Q6_K, Q8_0) | mitnc-1.0 | Hugging Face, GGUF |
| Wan-AI/Wan2.2-I2V-A14B (base) | 14.288.901.184 | no disponible | FP32 maestro (106,5 GiB) | no disponible en la información | Hugging Face |
| lightx2v/Wan2.2-Distill-Models (260412 720p) | no disponible | 720p, 4 pasos | no disponible | no disponible en la información | Hugging Face |

No se dispone en la información proporcionada de otros modelos comparables de generación de vídeo imagen-a-vídeo cuantizados en GGUF con los que establecer una comparación de rendimiento.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la información disponible; el modelo hereda los del base Wan 2.2 I2V A14B y los de sus datos de entrenamiento, que no se detallan.
- Riesgo de alucinación: aplicable a la generación de vídeo como artefactos visuales, movimientos inconsistentes o contenido incoherente con la imagen de entrada; no hay evaluación cualitativa publicada en la información disponible.
- Limitaciones de contexto o idioma: solo se declaran inglés y chino (en, zh); no se indica soporte de otros idiomas.
- Restricciones de licencia: la licencia es mitnc-1.0, etiquetada como `other` en el Hub. La información disponible no incluye los términos del fichero LICENSE, por lo que hay que revisarlo antes de cualquier uso comercial o redistribución.
- Caveats para producción: el repositorio tiene 0 descargas y 0 likes en el momento de la consulta y el autor no está verificado; conviene validar la calidad del vídeo generado frente al base antes de adoptarlo en un flujo productivo.
- La cuantización GGUF no es reversible: las métricas de PSNR/SNR reportadas miden la fidelidad frente al maestro, no la calidad final percibida del vídeo.
- El modelo está pensado para ComfyUI con ComfyUI-GGUF; no se documenta soporte en otros entornos de inferencia.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/smoothovalrock/Wan2.2-I2V-A14B-Plato-4Step-720p-GGUF
- Modelo base: https://huggingface.co/Wan-AI/Wan2.2-I2V-A14B
- Modelo destilado: https://huggingface.co/lightx2v/Wan2.2-Distill-Models
- Vídeo comparativo (16 GB, 720p): https://huggingface.co/smoothovalrock/Wan2.2-I2V-A14B-Plato-4Step-720p-GGUF/resolve/main/assets/compare_16gb_wan_cat_720p.mp4
- Workflow de ComfyUI 4-Step: https://huggingface.co/smoothovalrock/Wan2.2-I2V-A14B-Plato-4Step-720p-GGUF/resolve/main/workflows/wan22_i2v_plato_4step_720p_comfyui.json
- HighNoise 12GB: https://huggingface.co/smoothovalrock/Wan2.2-I2V-A14B-Plato-4Step-720p-GGUF/resolve/main/HighNoise/Wan2.2-I2V-A14B-Plato-4Step-720p-HighNoise-12GB.gguf
- LowNoise 12GB: https://huggingface.co/smoothovalrock/Wan2.2-I2V-A14B-Plato-4Step-720p-GGUF/resolve/main/LowNoise/Wan2.2-I2V-A14B-Plato-4Step-720p-LowNoise-12GB.gguf
- HighNoise 16GB: https://huggingface.co/smoothovalrock/Wan2.2-I2V-A14B-Plato-4Step-720p-GGUF/resolve/main/HighNoise/Wan2.2-I2V-A14B-Plato-4Step-720p-HighNoise-16GB.gguf

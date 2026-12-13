# neurarank/neuvy-live-avatar-student

## Resumen

Neuvy Live Avatar Student es un modelo compacto de generación de vídeo guiado por audio, orientado a la creación de avatares parlantes en tiempo real (talking heads). Lo desarrolla neurarank dentro del ecosistema Neuvy AI y se publica bajo licencia Apache 2.0. El repositorio aloja el checkpoint base denominado `micro`, entrenado durante 200 épocas, con 3.974.854 parámetros y una resolución de salida de 64×64 píxeles a 25 FPS, alimentado por audio a 16 kHz.

El modelo resuelve el problema de generar vídeo de un rostro que hable sincronizado con una señal de audio, manteniendo la identidad del retrato de referencia y la coherencia temporal entre fragmentos. Su diseño está pensado para streaming por chunks, con cachés de estado (motion y temporal) que permiten procesar el flujo de forma causal sin recomputar el histórico completo. Está concebido como una arquitectura modular y «streaming-first» para el ecosistema Neuvy AI.

Es relevante ahora porque sirve como línea base verificada y reproducible de una arquitectura mayor: el autor indica que el despliegue fotorrealista requiere entrenar los presets de 1b a 3b parámetros sobre datos reales de talking-head con licencia. Este checkpoint `micro` es, por tanto, una referencia de validación más que un modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Codificador de identidad convolucional + codificador de audio (STFT) + generador de movimiento (transformer causal de 2 capas) + decodificador de vídeo multi-escala con FiLM + refinador temporal 3D causal |
| Parametros totales | 3.974.854 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (procesamiento por chunks con cachés de estado; ventana temporal de 4 frames) |
| Tipos de cuantizacion | FP32 y FP16 medidos en MPS; BF16, INT8 e INT4 no perfilados (marcados como no disponibles en CUDA) |
| Idiomas soportados | no disponible (modelo de audio-vídeo, no de texto) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors y checkpoint PyTorch (.pt) |

## Arquitectura y entrenamiento

La arquitectura es modular y causal. Un codificador de identidad de 4 etapas convolucionales con stride produce un embedding global normalizado L2 de dimensión 128 y características espaciales multi-escala. Un codificador de audio transforma la forma de onda de 16 kHz en un espectro logarítmico STFT y lo alinea a 25 FPS mediante convoluciones temporales 1D. El generador de movimiento es un transformer causal de 2 capas que usa `scaled_dot_product_attention` de PyTorch, con condicionamiento de identidad por FiLM y una caché de estado acotada (`MotionStateCache`) para streaming por chunks. El decodificador de vídeo es un upsampling multi-escala modulado por FiLM y anclado al retrato de referencia. Un refinador residual 3D causal con caché temporal de ventana 4 suprime el parpadeo entre chunks.

El entrenamiento se realizó en una Apple M4 Pro (GPU de 16 núcleos, PyTorch 2.13.0 con MPS) sobre 24 clips de entrenamiento y 6 de validación, de 12 frames a 25 FPS con audio a 16 kHz, generados con el generador sintético determinista `neuvy_synthetic_generator` (Apache 2.0), en el que la apertura de boca se sincroniza con la energía RMS del audio por frame. Se usó AdamW con `lr=1.2e-3`, `warmup_steps=15`, `batch_size=4`, semilla 42 y 200 épocas, con un tiempo total de 158,15 s. La función de pérdida combina vídeo (1.0), temporal (0.25), sincronía labial (0.6) e identidad (0.15). No se documenta RLHF ni DPO.

## Capacidades

- Generación de vídeo de avatar parlante a partir de audio y un retrato de referencia (audio-to-video e image-to-video).
- Streaming por chunks con estado causal, apto para emisión continua de vídeo.
- Preservación de la identidad del retrato de referencia mediante embedding global y condicionamiento FiLM.
- Sincronización labial guiada por la energía del audio por frame.
- Coherencia temporal entre chunks mediante refinador 3D causal con ventana de 4 frames.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible (modelo de audio-vídeo).
- Modo thinking, visión o audio de entrada: no disponible.

## Casos de uso

- Validación de pipelines de avatares en tiempo real: el modelo sirve como referencia ligera (3,97 M de parámetros) para probar la infraestructura de streaming por chunks antes de escalar a los presets de 1b a 3b.
- Prototipado de sincronía labial: con 23,36 dB de PSNR en la región de la boca en validación, permite iterar sobre el frontend de audio y la alineación a 25 FPS sin coste elevado de cómputo.
- Pruebas de integración en macOS con MPS: con 266 FPS en FP32 y 3,75 ms por frame, es adecuado para bancos de pruebas en hardware Apple antes de portar a CUDA.
- Investigación en coherencia temporal: el refinador causal con ventana 4 permite estudiar la supresión de parpadeo entre chunks en un entorno controlado y reproducible.
- Generación de contenido sintético de baja resolución: útil para datasets de prueba de talking-heads a 64×64 donde no se requiere fotorrealismo.
- Docencia y demostraciones de arquitecturas generativas de vídeo: su tamaño reducido y su licencia permisiva facilitan su uso en materiales educativos y experimentos académicos.

## Benchmarks y rendimiento

Resultados medidos por el autor en el split de validación (6 clips) con el mejor checkpoint (época 199):

| Metrica | 20 epocas | 100 epocas | 200 epocas (actual) |
|---|---:|---:|---:|
| Mejor época | 20 | 85 | 199 |
| Pérdida de validación | 0,025620 | 0,025128 | 0,015272 |
| Similitud coseno de identidad | 1,0000 | 1,0000 | 1,0000 |
| Error L1 en ROI de boca | 0,032741 | 0,032472 | 0,018242 |
| PSNR en ROI de boca | 17,52 dB | 17,54 dB | 23,36 dB |
| Diferencia temporal media | 0,000004 | 0,000002 | 0,002052 |
| Desviación de parpadeo temporal | 0,000002 | 0,000001 | 0,001769 |

Rendimiento en streaming (Apple M4 Pro MPS, chunk de 4 frames):

| Precision | Dispositivo | Memoria de carga | Throughput | Latencia por frame |
|---|---|---:|---:|---:|
| FP32 | MPS | 119,77 MB | 266,42 FPS | 3,75 ms |
| FP16 | MPS | 97,18 MB | 297,88 FPS | 3,36 ms |
| BF16 / INT8 / INT4 | NVIDIA CUDA (18 GB) | no disponible | no disponible | no disponible |

## Requisitos de hardware

- VRAM estimada para inferencia: 119,77 MB en FP32 y 97,18 MB en FP16 (medidos en MPS); las cifras en CUDA no están perfiladas.
- GPU recomendadas: Apple M4 Pro (16 núcleos, MPS) es el hardware verificado; el autor prevé nodos NVIDIA CUDA de 18 GB para los presets mayores.
- Cabe en cualquier GPU de consumo; el checkpoint `micro` ocupa menos de 120 MB en memoria.
- Opciones de despliegue: runtime de streaming propio del autor sobre PyTorch; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplicables a un modelo de vídeo).
- Latencia y throughput: 3,75 ms por frame en FP32 y 3,36 ms por frame en FP16, con 266,42 y 297,88 FPS respectivamente en MPS.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / ventana | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Neuvy Live Avatar Student (micro) | 3,97 M | ventana temporal de 4 frames | PSNR boca 23,36 dB; 266 FPS en MPS | Apache 2.0 | Hugging Face |
| Alternativas de talking-head de código abierto | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks de modelos comparables en la información proporcionada, por lo que no es posible establecer una comparación cuantitativa fiable.

## Limitaciones y advertencias

- El checkpoint `micro` está entrenado únicamente con datos sintéticos de 64×64; no produce retratos fotorrealistas.
- El despliegue con retratos humanos reales requiere entrenar los presets de 1b a 3b sobre datasets de talking-head con licencia y en nodos CUDA.
- Las cifras de VRAM pico en CUDA de 18 GB están marcadas como no disponibles hasta su perfilado en hardware NVIDIA.
- El conjunto de validación es muy reducido (6 clips), lo que limita la generalización de las métricas reportadas.
- La similitud coseno de identidad de 1,0000 en validación sugiere un posible sobreajuste al dominio sintético.
- No se documentan sesgos demográficos ni evaluaciones con rostros reales de diversa procedencia.
- Riesgo de alucinación visual y artefactos en la región de la boca fuera de las condiciones de entrenamiento.
- Licencia Apache 2.0: permite uso comercial, pero el autor advierte de que el uso con rostros reales exige datasets con licencia adecuada y consideraciones de consentimiento.
- No hay soporte documentado de tool calling, agentes ni multilenguaje, al ser un modelo de audio-vídeo.

## Enlaces

- Hugging Face: https://huggingface.co/neurarank/neuvy-live-avatar-student
- Generador sintético `neuvy_synthetic_generator` (Apache 2.0): no disponible como enlace directo en la información proporcionada
- Configuración de entrenamiento `student_1b_18gb.yaml`: no disponible como enlace directo en la información proporcionada
- Paper, blog o demo: no disponible en la información proporcionada

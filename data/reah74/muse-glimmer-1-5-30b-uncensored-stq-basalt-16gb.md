# reah74/Muse-Glimmer-1.5-30B-Uncensored-STQ-Basalt-16GB

## Resumen

Muse Glimmer 1.5 30B Uncensored STQ Basalt 16GB es un paquete cuantizado de un solo archivo (formato `.basalt`, librería Basalt v2) publicado por el usuario reah74 a partir del modelo base OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored, una variante sin censura del Muse Glimmer 1.5 30B de Meta. El objetivo es ejecutar un modelo multimodal de 30B parámetros (texto e imagen) en una única GPU de 16 GB de VRAM con contexto de hasta 128K tokens en texto.

La cuantización emplea STQ PAIR1 con codificación Hadamard/trellis sobre las 260 proyecciones densas del transformer (52 capas), combinada con precisión mixta inspirada en RCO y decodificación especulativa DFlash2 mediante un drafter cuantizado de forma independiente desde el asistente BF16 original de Meta. Se ofrecen tres variantes (A, B y C) con distintos equilibrios entre fidelidad de pesos, tamaño de archivo y VRAM pico.

Es relevante porque demuestra que un modelo multimodal de 30B puede desplegarse en hardware de consumo de gama alta (16 GB) con contexto largo, aunque con las limitaciones propias de una cuantización agresiva de ~2,5-3,1 bits por peso y un ecosistema de inferencia poco extendido (Basalt).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso multimodal (texto + visión), 52 capas, atención con proyecciones Q/gate/K/V fusionadas y FFN gate/up/down |
| Parametros totales | 30B (modelo base) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 128K tokens en texto; 64K recomendado para visión con DFlash2 en 16 GB |
| Tipos de cuantizacion | STQ PAIR1 (Hadamard/trellis) con precisión mixta RCO (variantes A y B) y schedule de referencia STQ 3.00bpw-Attn3.50 (variante C); pesos no-STQ en GGUF/NVFP4 heredados |
| Idiomas soportados | Inglés (en), coreano (ko) |
| Licencia | Apache-2.0 |
| Formato de pesos | Basalt v2 single-file (`.basalt`), con componentes GGUF internos y embeddings/cabeza NVFP4 |
| Tamano del repo | 68,8 GB (incluye las tres variantes y componentes) |
| Tamano por variante | A: 12,902 GiB; B: 12,222 GiB; C: 13,857 GiB |
| Bits por peso efectivos (STQ) | A: 2,76505 bpw; B: 2,53311 bpw; C: 3,09155 bpw |
| Pipeline | image-text-to-text |
| Libreria de inferencia | Basalt (MIT) |

## Arquitectura y entrenamiento

El modelo subyacente es un transformer denso multimodal de 30B parámetros con 52 capas, donde cada capa incluye proyecciones de atención Q/gate/K/V fusionadas, proyección de salida de atención y las tres proyecciones del FFN (gate, up, down). El paquete cuantizado mantiene sin cambios 1.028 tensores GGUF no pertenecientes al drafter (embeddings y cabeza de salida en NVFP4, normalizaciones y codificador de visión), además del tokenizador.

La cuantización se aplica directamente sobre los safetensors BF16 del modelo sin censura (revisión `c3dfca9ffb812d77a89ea5976565de8da79242dc`), sin recuantizar tensores GGUF. Las variantes A y B usan asignaciones de tensores RCO públicas como señal de importancia, mapeadas a tasas STQ discretas en pasos nominales de 0,125 bpw (pendiente 0,75, offsets 0,36/0,34, tasa mínima 2,125 bpw para evitar un acantilado de calidad en PAIR1); el autor advierte explícitamente que no son archivos GSQ-RCO GGUF ni implementaciones exactas de GSQ-RCO. La variante C reproduce el schedule de 260 tensores del pack de referencia STQ 3.00bpw-Attn3.50 (atención a ~3,50 bpw de media) sin asignación RCO.

El componente DFlash2 es un drafter de decodificación especulativa cuantizado de forma independiente desde el asistente BF16 original de Meta (no repackado desde el asistente NVFP4 de builds anteriores). El error de reconstrucción medido como NMSE mediano sobre 25 tensores muestreados frente al BF16 sin censura es de 0,01806 (A), 0,02977 (B) y 0,01292 (C); el autor señala que un NMSE menor indica reconstrucción más fiel de los pesos muestreados, no superioridad garantizada en tareas. No se dispone de información sobre datos de entrenamiento, número de tokens, composición del dataset ni si hubo RLHF/DPO en el modelo base.

## Capacidades

- Generación de texto multimodal: entrada de imagen y texto con salida de texto (pipeline image-text-to-text).
- Razonamiento y conversación multi-turno con ventana de hasta 128K tokens en texto.
- Comprensión de imágenes con contexto de hasta 64K recomendado en GPU de 16 GB (128K con visión y DFlash2 no cabe según el autor).
- Decodificación especulativa DFlash2 para acelerar la generación (hasta 192,4 tok/s en la variante B según medición del autor).
- Soporte multilingüe limitado a inglés y coreano.
- Variante "uncensored": el modelo base está ajustado para reducir rechazos, lo que implica menor alineación de seguridad.
- No se documenta soporte de tool calling, function calling ni uso agéntico en la información disponible.
- No se documenta modo de razonamiento explícito ni capacidades de audio.

## Casos de uso

- Asistente multimodal en estación de trabajo con GPU de 16 GB: el paquete permite ejecutar un modelo de 30B con visión y contexto largo en una única RTX 4090 o similar, útil para prototipado local de aplicaciones imagen-texto sin infraestructura de servidor.
- Análisis de documentos largos con imágenes intercaladas: la ventana de 128K en texto (64K con visión) permite procesar informes extensos con figuras en una sola pasada, manteniendo el contexto completo sin troceado.
- Generación de descripciones y etiquetado de imágenes en inglés o coreano: el pipeline image-text-to-text sirve para catalogación automática de activos visuales en esos dos idiomas.
- Investigación sobre cuantización extrema: las tres variantes con distintos bpw y NMSE documentado permiten estudiar el compromiso entre fidelidad de pesos, VRAM y velocidad en un modelo de 30B, con datos de referencia publicados por el autor.
- Evaluación de decodificación especulativa: el drafter DFlash2 incluido permite medir el impacto de la decodificación especulativa en throughput (125,5-192,4 tok/s según variante) sobre el mismo workload de 128K.
- Despliegue de chat multimodal sin filtros en entornos controlados: la naturaleza uncensored del modelo base es adecuada para investigación en seguridad, red teaming o generación creativa sin restricciones, siempre con revisión humana.
- Benchmarking de motores de inferencia alternativos: al requerir Basalt v2, el paquete sirve para comparar el rendimiento de Basalt frente a vLLM, llama.cpp u otros en modelos multimodales cuantizados.

## Benchmarks y rendimiento

El autor publica mediciones de VRAM pico y velocidad de decodificación sobre un workload de texto de 128K con el nuevo drafter (una ejecución por variante, no garantizadas):

| Variante | bpw STQ real | Tamano de archivo | VRAM pico 128K | Decodificacion 128K | Vision dinamica + spec 16 | NMSE mediano |
|---|---:|---:|---:|---:|---|---:|
| B — RCO-IQ3_XXS | 2,53311 | 12,222 GiB | 12,71 GiB | 192,4 tok/s | 128K superado | 0,02977 |
| A — RCO-IQ3_S | 2,76505 | 12,902 GiB | 13,38 GiB | 125,5 tok/s | 128K superado | 0,01806 |
| C — STQ 3.00bpw-Attn3.50 | 3,09155 | 13,857 GiB | 14,37 GiB | 148,6 tok/s | 64K superado; 128K fallido | 0,01292 |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El autor advierte que las cifras de VRAM y velocidad no son rankings exhaustivos de inteligencia ni velocidades garantizadas, y que las pruebas de visión usan un contexto máximo configurado con una petición de imagen corta, no un contexto completamente ocupado.

## Requisitos de hardware

- VRAM estimada: entre 12,71 GiB (variante B) y 14,37 GiB (variante C) de pico en inferencia de texto a 128K; el objetivo declarado es una única GPU de 16 GB.
- GPU recomendadas: cualquier GPU con 16 GB o más de VRAM; el autor probó en una GPU de 16 GB no especificada. No se documentan pruebas en A100, H100 ni otras GPU de datacenter.
- Cabe en GPU de consumo: sí, en modelos de 16 GB como RTX 4090, RTX 4080 Super o RTX 5080 (siempre que el motor Basalt esté disponible para esa plataforma).
- Opciones de despliegue: Basalt v2 (motor requerido, formato `.basalt`); no se menciona compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 192,4 tok/s (B), 125,5 tok/s (A) y 148,6 tok/s (C) en decodificación de texto a 128K con DFlash2, según mediciones del autor en una ejecución.
- Visión: 128K de contexto con visión y DFlash2 no cabe en 16 GB; usar 64K.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion / formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-Uncensored-STQ-Basalt-16GB (este) | 30B | 128K texto / 64K visión en 16 GB | STQ PAIR1 2,53-3,09 bpw, `.basalt` | Apache-2.0 | Hugging Face, 8 descargas, 1 like |
| OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored | 30B | No disponible | BF16 safetensors | Apache-2.0 | Hugging Face (modelo base) |
| ISTA-DASLab/Muse-Glimmer-1.5-30B-GSQ-RCO-GGUF | 30B | No disponible | GSQ-RCO GGUF | Apache-2.0 | Hugging Face |
| florian862-art/Muse-Glimmer-1.5-30B-STQ-Basalt | 30B | No disponible | STQ Basalt | Apache-2.0 | Hugging Face |
| Meta Muse-Glimmer-1.5-30B (original) | 30B | No disponible | BF16 / NVFP4 | Apache-2.0 | Hugging Face |

No se dispone de datos de rendimiento en benchmarks de tareas para establecer comparaciones cuantitativas con alternativas de otros fabricantes (por ejemplo, modelos de 30B de Qwen, Llama o Mistral); la comparativa se limita a variantes del mismo modelo base.

## Limitaciones y advertencias

- Alucinación: como cualquier modelo de lenguaje, puede generar contenido incorrecto; la cuantización agresiva (2,5-3,1 bpw) puede degradar la fidelidad respecto al BF16, aunque el autor solo reporta NMSE de pesos, no de tareas.
- Sesgos: el modelo base es "uncensored", por lo que cabe esperar menor alineación de seguridad y mayor probabilidad de contenido sensible; requiere filtros y supervisión en producción.
- Idiomas: solo inglés y coreano; no hay soporte declarado de español ni de otros idiomas.
- Contexto: 128K en texto, pero con visión y DFlash2 el límite práctico en 16 GB baja a 64K; el autor reporta fallo a 128K con visión en la variante C.
- Licencia: Apache-2.0 permite uso comercial, pero el paquete es un trabajo derivado no oficial; conviene verificar las licencias de los componentes heredados (Basalt MIT, Sushi MIT, ExLlamaV3 MIT) y del modelo base.
- Ecosistema: requiere el motor Basalt v2; no hay soporte documentado en vLLM, llama.cpp, Ollama o TGI, lo que limita el despliegue en infraestructura estándar.
- Madurez: el repositorio tiene 8 descargas y 1 like; las mediciones son de una sola ejecución por variante y el propio autor advierte que no son garantizadas.
- Las variantes A y B no son GSQ-RCO GGUF ni implementaciones exactas de GSQ-RCO, pese a la nomenclatura IQ3_S/IQ3_XXS, que se refiere a las tablas de asignación de origen.
- No se documentan capacidades de tool calling, agentes ni modo de razonamiento; no asumir su disponibilidad.

## Enlaces

- Hugging Face (este paquete): https://huggingface.co/reah74/Muse-Glimmer-1.5-30B-Uncensored-STQ-Basalt-16GB
- Variante A (RCO-IQ3_S-STQ-DFlashBF16): https://huggingface.co/reah74/Muse-Glimmer-1.5-30B-Uncensored-STQ-Basalt-16GB/resolve/main/Muse-Glimmer-1.5-30B-Uncensored-RCO-IQ3_S-STQ-DFlashBF16.basalt
- Variante B (RCO-IQ3_XXS-STQ-DFlashBF16): https://huggingface.co/reah74/Muse-Glimmer-1.5-30B-Uncensored-STQ-Basalt-16GB/resolve/main/Muse-Glimmer-1.5-30B-Uncensored-RCO-IQ3_XXS-STQ-DFlashBF16.basalt
- Variante C (STQ-3.00bpw-Attn3.50-DFlashBF16): https://huggingface.co/reah74/Muse-Glimmer-1.5-30B-Uncensored-STQ-Basalt-16GB/resolve/main/Muse-Glimmer-1.5-30B-Uncensored-STQ-3.00bpw-Attn3.50-DFlashBF16.basalt
- Modelo base sin censura: https://huggingface.co/OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored
- Modelo original de Meta: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Checkpoint NVFP4 de Meta: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-NVFP4
- Asistente BF16 original de Meta: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-assistant
- Asistente NVFP4 de Meta: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-NVFP4-assistant
- Referencia de asignación RCO (ISTA-DASLab): https://huggingface.co/ISTA-DASLab/Muse-Glimmer-1.5-30B-GSQ-RCO-GGUF/tree/main/tensor-allocation
- Pack de referencia STQ (florian862-art): https://huggingface.co/florian862-art/Muse-Glimmer-1.5-30B-STQ-Basalt
- Motor de inferencia Basalt: https://github.com/jesdga95/basalt
- Formato PAIR1 y codebook Sushi: https://github.com/beamivalice/sushi
- Atribución trellis ExLlamaV3: https://github.com/turboderp-org/exllamav3

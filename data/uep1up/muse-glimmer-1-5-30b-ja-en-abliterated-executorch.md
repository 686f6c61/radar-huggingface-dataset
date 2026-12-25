# uep1up/Muse-Glimmer-1.5-30B-JA-EN-Abliterated-ExecuTorch

## Resumen
Muse-Glimmer-1.5-30B-JA-EN-Abliterated-ExecuTorch es una redistribución comunitaria (usuario uep1up) del modelo Muse-Glimmer 1.5 de 30B de Meta, preparada para el motor de inferencia oficial `muse-inference` sobre ExecuTorch. Se publica en tres paquetes listos para servir: uno para Apple Silicon con cuantización QAT INT4 y kernels Helion para M4/M5, y dos para NVIDIA Blackwell (`sm_120`) con NVFP4 nativo o INT4 QAT.

La característica diferencial es la ablación de los mecanismos de rechazo («abliterated») aplicada mediante una difusión de error ortogonal de rango 2 sobre rejilla fija, que conserva los escalas y offsets QAT originales de Meta. El autor reporta una tasa de rechazo de 0/40 en pruebas de cuatro cuadrantes (inglés y japonés, modo normal y modo pensamiento), manteniendo el soporte bilingüe JA/EN y la comprensión de imagen y vídeo.

La relevancia ahora es doble: por un lado, demuestra que el stack ExecuTorch de Meta es viable en hardware de consumo tanto Apple como Blackwell con decodificación especulativa DFlash-2 incluida; por otro, sirve como ejemplo de re-cuantización agresiva (INT4/NVFP4) de un modelo de 30B con visión que cabe en 17-18 GB de disco.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (transformer multimodal con visión y vídeo, según el pipeline image-text-to-text y la model card) |
| Parametros totales | 30B (según el nombre del modelo; no se detalla desglose) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | QAT INT4 (8da4w) para metal y CUDA sm_120; NVFP4 nativo en la variante CUDA; Q4 KV en sm_120 INT4 |
| Idiomas soportados | Inglés (en) y japonés (ja); la model card menciona además validación cualitativa en chino simplificado y tradicional |
| Licencia | Apache 2.0 |
| Formato de pesos | ExecuTorch `.pte` + `.ptd` (AOTI CUDA blob) + `pos_embed.bin` |

## Arquitectura y entrenamiento
La family Muse-Glimmer 1.5 de Meta se distribuye en checkpoints QAT (INT4 y NVFP4), y este repo es una derivación abliterated de esos checkpoints oficiales, no un reentrenamiento desde cero. El autor aplica una metodología de ablación denominada «Fixed-Grid Under-Relaxed Rank-2 Orthogonal Error Diffusion» con el conjunto `C01_pl_r2_t11x1.25`, con un KL de daño medido en BF16 puro de 0,0563, lo que indica una perturbación relativamente contenida de las distribuciones originales.

El paquete integra tres optimizaciones del stack de Meta: DFlash-2 para decodificación especulativa (también etiquetada `dflash`), kernels Helion para atención y operadores, y soporte de visión y vídeo en el mismo artefacto. La model card menciona la etiqueta `think` para el modo de razonamiento extendido (nivel `xhigh`), activado mediante un «Think-Onset» en el proceso de ablación. No se proporcionan cifras de tokens de entrenamiento ni composición del dataset, ya que no se trata de un entrenamiento nuevo sino de una modificación de la fase de rechazo sobre modelos preentrenados por Meta.

## Capacidades
- Generación de texto y razonamiento en inglés y japonés, con modo de pensamiento extendido (`xhigh`) controlado por etiquetas think.
- Comprensión de imagen y texto (pipeline `image-text-to-text`) y de vídeo y texto (`video-text-to-text` según las etiquetas).
- Lectura de gráficos y OCR sobre imágenes, con throughput reportado de 324-338 tok/s en Blackwell.
- Generación de código, con benchmark de codificación en Python reportado por el autor.
- Abliteración: tasa de rechazo 0/40 en cuatro cuadrantes (EN/JA × normal/pensamiento) y 0/40 adicional en chino simplificado y tradicional según la model card.
- Decodificación especulativa DFlash-2 integrada en los paquetes ExecuTorch.
- No se documenta soporte de tool calling, function calling ni uso agéntico multi-paso.

## Casos de uso
- Asistente local en Mac Apple Silicon: con 17,95 GB de artefacto y ~90 tok/s en M5 Max, sirve para un asistente personal en inglés y japonés sin conexión a servicios externos.
- Generación de código en estaciones de trabajo con RTX 5090 o RTX PRO 6000: los paquetes CUDA alcanzan 391-407 tok/s en Python, lo que lo hace apto para autocompletado interactivo de baja latencia.
- Razonamiento matemático en japonés: el modo de pensamiento (`xhigh`) con 296 tok/s en `cuda-nvfp4-text-vision` permite cadenas de razonamiento largo con interactividad aceptable.
- OCR y lectura de gráficos sobre documentos escaneados: la combinación de visión y 324-338 tok/s permite procesar lotes de páginas con valores tabulares o gráficos.
- Análisis de vídeo a texto: la etiqueta `video-text-to-text` sugiere descripción de segmentos de vídeo; útil para resúmenes o indexación de material audiovisual local.
- Investigación sobre alineación y seguridad: la versión abliterated con tasa de rechazo nula es un objeto de estudio controlado para medir cómo cambian las negativas tras eliminar direcciones de rechazo, útil en estudios de robustez.
- Despliegue de alto rendimiento en servidor con ExecuTorch: el mismo motor AOTI sirve para pruebas de estrés de inferencia cuantizada con visión integrada.

## Benchmarks y rendimiento
No se han publicado benchmarks de evaluación académica (MMLU, HumanEval, GSM8K) en la información disponible. Los únicos datos de rendimiento son de velocidad de inferencia y tasa de rechazo, medidos por el autor:

| Paquete | Hardware | Cuantizacion | Tamano | Rechazos (n=40) | Velocidad pico / codigo |
|---|---|---|---|---:|---|
| `metal-int4-text-vision` | Apple M5 Max (32 GB+) | QAT INT4 (8da4w) + Helion | 17,95 GB | 0/40 (0,0 %) | 88,8 tok/s stream (pico 94,6), 3,06x vs DFlash OFF |
| `cuda-nvfp4-text-vision` | NVIDIA Blackwell sm_120 | NVFP4 nativo + Helion Attention | ~18 GB | 0/40 (0,0 %) | 391,2 tok/s Python (4,81x); 296,5 tok/s mate ja; 324,7 tok/s vision OCR |
| `cuda-int4-text-vision-sm120` | NVIDIA Blackwell sm_120 | QAT INT4 + Q4 KV | ~17 GB | 0/40 (0,0 %) | 407,2 tok/s Python (4,62x); 271,4 tok/s mate ja; 338,0 tok/s vision OCR |

## Requisitos de hardware
- VRAM/RAM: ~18 GB para los paquetes CUDA y ~17,95 GB para el paquete metal. En Apple Silicon, la model card indica macOS 26.2 o superior y 32 GB de RAM como mínimo para M4/M5.
- GPU recomendadas: Apple M4/M5 con 32 GB o más; NVIDIA Blackwell `sm_120` (RTX 5090, RTX PRO 6000) para los paquetes CUDA.
- Consumer GPU: cabe en RTX 5090 (24-32 GB según variante de memoria) y en RTX PRO 6000; no está compilado para GPUs anteriores a Blackwell.
- Para GPUs pre-Blackwell (RTX 3090, 4090, A100, L4), el autor recomienda su repo GGUF con `llama-server --spec-type draft-dflash --spec-draft-n-max 15`, que reclama soportar Mac de 16 GB a 64 GB y GPU de 12 GB a 48 GB.
- Opciones de despliegue: motor oficial `muse-inference` de Meta sobre ExecuTorch (AOTI para CUDA, metal backend); el repo hermano GGUF funciona con llama.cpp. No se documentan vLLM, TGI ni Ollama.
- Rendimiento observado: ~90 tok/s en M5 Max y 271-407 tok/s en Blackwell `sm_120`. No se reportan cifras de VRAM real en ejecución ni latencias de primer token.

## Comparativa con modelos similares

| Modelo | Parametros | Formato / cuantizacion | Velocidad reportada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-JA-EN-Abliterated-ExecuTorch | 30B (sin desglose) | ExecuTorch `.pte` INT4 / NVFP4 | 90 tok/s (M5 Max), 271-407 tok/s (sm_120) | Apache 2.0 | HF, 4.035 descargas |
| Muse-Glimmer-1.5-30B-GGUF (base oficial de Meta) | 30B | GGUF cuantizado | No disponible | Apache 2.0 | Referenciado como base model |
| Muse-Glimmer-1.5-30B-NVFP4 (base oficial) | 30B | NVFP4 | No disponible | Apache 2.0 | Referenciado como base model |
| Muse-Glimmer-1.5-30B-JA-EN-Abliterated (BF16) | 30B | BF16 | No disponible | Apache 2.0 | Repo hermano del autor |

No se dispone de datos de benchmarks de precisión ni de contexto para comparar rendimiento frente a modelos de la misma categoría (por ejemplo, otros 30B multimodales). La comparación se limita a formato, licencia y velocidad declarada.

## Limitaciones y advertencias
- La ablación elimina los mecanismos de rechazo, lo que aumenta el riesgo de que el modelo responda a solicitudes dañinas o inapropiadas. No es apto para despliegues públicos sin moderación externa.
- No se reportan benchmarks de precisión (MMLU, HumanEval, etc.), por lo que el impacto de la ablación sobre las capacidades generales no está acotado empíricamente.
- La cuantización QAT INT4 y NVFP4 reduce precisión frente a BF16; el impacto específico sobre visión o razonamiento no está medido en la información disponible.
- Los paquetes CUDA están compilados específicamente para Blackwell `sm_120`; no funcionan en GPUs anteriores (RTX 3090/4090, A100, L4).
- El repo ocupa 55,2 GB; los paquetes individuales requieren descarga selectiva (`--include`).
- Solapamientos de idioma: soporte only documentado para inglés y japonés; la validación en chino mencionada por el autor no aparece en el campo `language` de la model card (que lista en, ja).
- Estado del proyecto: 0 likes y publicación reciente (21-22 de diciembre de 2026); no hay historial de mantenimiento establecido.
- Licencia Apache 2.0: permite uso comercial y distribuir el modelo, pero no exime de responsabilidad por el contenido generado por una versión abliterated.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/uep1up/Muse-Glimmer-1.5-30B-JA-EN-Abliterated-ExecuTorch
- Colección de todos los repos: https://huggingface.co/collections/uep1up/muse-glimmer-15-ja-en-abliterated
- GGUF + DFlash-2: https://huggingface.co/uep1up/Muse-Glimmer-1.5-30B-JA-EN-Abliterated-GGUF
- NVFP4 standalone: https://huggingface.co/uep1up/Muse-Glimmer-1.5-30B-JA-EN-Abliterated-NVFP4
- MLX 3-bit: https://huggingface.co/uep1up/Muse-Glimmer-1.5-30B-JA-EN-Abliterated-MLX-3bit
- MLX 4-bit: https://huggingface.co/uep1up/Muse-Glimmer-1.5-30B-JA-EN-Abliterated-MLX-4bit
- BF16: https://huggingface.co/uep1up/Muse-Glimmer-1.5-30B-JA-EN-Abliterated
- Modelo base GGUF: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-GGUF (referencia en la model card)

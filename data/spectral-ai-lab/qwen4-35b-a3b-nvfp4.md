# spectral-ai-lab/Qwen4-35B-A3B-NVFP4

## Resumen

Qwen4-35B-A3B-NVFP4 es una cuantización de precisión mixta del modelo Qwen4-35B-A3B de Qwen Team (Alibaba Cloud), publicada por Spectral AI Lab. Combina un esquema W4A16 con formato NVFP4 para los pesos de los expertos y FP8 para el resto de componentes, empaquetado en el formato MIXED_PRECISION de NVIDIA ModelOpt para su uso con vLLM. El objetivo es claro: hacer que un modelo MoE multimodal de 56.800 millones de parámetros totales quepa íntegramente en la VRAM de una única GPU de 32 GB, como una RTX 5090.

El modelo base es un transformer de mezcla de expertos (MoE) con capacidades image-text-to-text, es decir, acepta texto e imágenes como entrada. La cuantización preserva la torre de visión en BF16 completa y añade los pesos MTP (multi-token prediction) del 7 de diciembre, lo que permite decodificación especulativa con una tasa de aceptación declarada del 83,1 % con k=3.

La relevancia de esta ficha reside en que demuestra una recuperación de precisión del 99,0-99,5 % frente al modelo BF16 en benchmarks deterministas, con una ventana de contexto configurable de hasta 167K tokens con caché KV en FP8 o 256K con caché KV NVFP4 entrenada con QAT. Todo ello bajo licencia Apache 2.0 y funcionando en cualquier GPU NVIDIA SM80 o superior mediante el backend MarlinExperts de vLLM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (image-text-to-text), con cabezas MTP para decodificación especulativa |
| Parametros totales | 56.823.261.843 (según safetensors); el nombre comercial indica 35B-A3B |
| Parametros activos | 3B (según nomenclatura A3B del modelo base) |
| Longitud de contexto | Hasta 167.552 tokens con caché KV FP8; hasta 262.144 tokens con caché KV NVFP4 (QAT); ~44.032 tokens en modo multimodal con imágenes |
| Tipos de cuantizacion | W4A16 NVFP4 (expertos) + FP8 (resto), formato MIXED_PRECISION de ModelOpt; caché KV en FP8 o NVFP4 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato ModelOpt MIXED_PRECISION para vLLM) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos con 56.800 millones de parámetros totales y aproximadamente 3.000 millones activos por token, lo que explica la nomenclatura A3B. Incorpora una torre de visión para el procesamiento de imágenes y cabezas de multi-token prediction (MTP) que habilitan decodificación especulativa nativa. La cuantización de Spectral AI Lab aplica NVFP4 de 4 bits a los pesos de los expertos (W4A16) y mantiene en FP8 el resto de componentes, incluyendo una tabla PLE n-gram de 19,07 GiB que se mantiene fijada en RAM del sistema.

No se dispone de información sobre el volumen de tokens de entrenamiento, la composición del dataset ni si el modelo base empleó RLHF o DPO. La model card sí documenta que la cuantización se derivó íntegramente de los checkpoints oficiales de Qwen, incluyendo los pesos MTP del 7 de diciembre y la torre de visión completa en BF16. La innovación técnica principal es el uso del formato MIXED_PRECISION de NVIDIA ModelOpt combinado con el backend MarlinExperts de vLLM, que permite ejecutar W4A16 NVFP4 en GPUs SM80 o superiores (Ampere, Ada, Hopper y Blackwell), no solo en Blackwell. Adicionalmente, la caché KV puede configurarse en NVFP4 aprovechando el entrenamiento con QAT del modelo base, lo que incrementa la capacidad de KV en aproximadamente 1,46 veces respecto a FP8.

## Capacidades

- Generación de texto y razonamiento multi-paso con modo thinking configurable mediante etiquetas think y niveles de esfuerzo (`off`, `low`, `high`, `xhigh`).
- Razonamiento matemático y resolución de problemas de competición, con soporte declarado para AIME 2025.
- Generación y comprensión de código, incluyendo LiveCodeBench v6.
- Comprensión de imágenes (image-text-to-text) con la torre de visión en BF16; el modo multimodal limita el contexto a ~44K tokens.
- Tool calling y function calling nativo, con parser `qwen4` y `--enable-auto-tool-choice` en vLLM.
- Soporte de agentes y razonamiento multi-paso, con parser de razonamiento dedicado.
- Decodificación especulativa mediante MTP con k=3 y 83,1 % de tasa de aceptación.
- Capacidades multilingües: no disponible en la información proporcionada.

## Casos de uso

- Asistentes de código en producción sobre una sola GPU: con 167K tokens de contexto y tool calling nativo, el modelo puede integrarse en pipelines de CI/CD o IDE para revisión de código, generación de parches y ejecución de herramientas, cabiendo en una RTX 5090 de 32 GB.
- Agentes autónomos multi-paso: el soporte de razonamiento con niveles de esfuerzo y parsers dedicados permite construir agentes que planifican, invocan herramientas y verifican resultados con latencia de 400-470 tok/s en decodificación.
- Análisis de documentos extensos: la configuración de 256K tokens con caché KV NVFP4 permite procesar contratos, informes o bases de código completas en una sola pasada sin fragmentación.
- Atención al cliente con contexto largo: conversaciones multi-turno con historial extenso gracias a la ventana de 167K tokens y al prefix caching habilitado en vLLM.
- Análisis multimodal de imágenes: con el modo visión activado, el modelo puede describir, clasificar o extraer información de hasta 2 imágenes por prompt en ~44K tokens de contexto, útil para inspección de documentos escaneados o capturas.
- Evaluación de razonamiento científico: el rendimiento en GPQA Diamond (87,88 %) lo hace adecuado para asistentes de investigación que respondan preguntas de nivel experto en dominios STEM.
- Despliegue en infraestructura de gama media: al funcionar en GPUs SM80+ y en configuraciones de 2×24 GB (2× RTX 3090 o 4090), permite servir un MoE multimodal en hardware no Blackwell.

## Benchmarks y rendimiento

Evaluación emparejada con idénticos prompts, semillas y configuración de thinking, en 1× RTX 5090 frente a la API oficial QwenCloud y la referencia BF16:

| Benchmark | Qwen4-35B-A3B (BF16) | Este checkpoint | Delta |
|---|---:|---:|---:|
| MMLU-Pro (500, 14 materias) | 84,00 % | 83,60 % | -0,40 pt |
| GSM8K (200, seed 42) | 99,00 % | 98,50 % | -0,50 pt |
| IFEval estricto / laxo (541) | 83,18 % / 87,06 % | 82,26 % / 86,51 % | -0,92 / -0,55 pt |
| GPQA Diamond (198) | 85,35 % (oficial: 86,9 %) | 87,88 % | +2,53 pts (paridad) |
| AIME 2025 (30 × 2 = 60) | 80,00 % | 81,67 % | +1,67 pt (paridad) |
| LiveCodeBench v6 (175, 2025) | 56,00 % | 58,86 % | +2,86 pts (paridad) |
| KL / Top-1 vs FP8 (995 tok) | 0,000 (ref. FP8) | 0,0337 nats / 94,37 % | Top-1 Python: 97,65 % |

Los deltas negativos en benchmarks deterministas (temperatura 0,0) reflejan la brecha real de cuantización, con una recuperación del 99,0-99,5 %. Los deltas positivos en benchmarks estocásticos (temperatura 0,6) caen dentro del ruido de muestreo binomial (p > 0,3) y se interpretan como paridad estadística, no como superioridad.

## Requisitos de hardware

- VRAM: una única GPU NVIDIA de 32 GB o más permite cargar el modelo completo (RTX 5090, RTX PRO 4500/6000 Blackwell, A100, H100). También funciona en 2× 24 GB (2× RTX 3090 o 4090).
- RAM del sistema: mínimo 32 GB, recomendado 64 GB, por la tabla PLE n-gram en FP8 de 19,07 GiB que se mantiene fijada en RAM.
- GPUs compatibles: cualquier NVIDIA SM80 o superior (Ampere, Ada, Hopper, Blackwell) mediante MarlinExperts de vLLM.
- Motor de servicio: `vllm/vllm-openai:qwen4` con `--quantization modelopt_mixed`.
- Throughput declarado: 400-470 tok/s en decodificación con MTP k=3 y 83,1 % de aceptación en RTX 5090.
- Configuraciones de contexto: 167.552 tokens con KV FP8 y `--max-num-seqs 16`; 262.144 tokens con KV NVFP4 y `--max-num-seqs 8`; ~44.032 tokens en modo multimodal con `--max-num-seqs 8` y `--gpu-memory-utilization 0.94`.
- No se dispone de datos de latencia para otras GPUs distintas de la RTX 5090.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-A3B-NVFP4 (este) | 56,8B totales / 3B activos | 167K (FP8 KV) / 256K (NVFP4 KV) | Apache 2.0 | Hugging Face |
| Qwen/Qwen4-35B-A3B (BF16) | 56,8B totales / 3B activos | No disponible en la información | Apache 2.0 | Hugging Face |
| Qwen/Qwen4-35B-A3B-FP8 | 56,8B totales / 3B activos | No disponible en la información | Apache 2.0 | Hugging Face |

La comparativa se limita a las variantes del mismo modelo base, ya que la información proporcionada no incluye datos de modelos competidores de otros fabricantes. Frente al BF16, esta cuantización reduce el peso del repositorio a 47,8 GB y permite el despliegue en 32 GB de VRAM con una pérdida de precisión del 0,5-1,0 % en benchmarks deterministas. Frente al FP8, la divergencia medida es de 0,0337 nats de KL y 94,37 % de coincidencia Top-1 (97,65 % en Python).

## Limitaciones y advertencias

- Sesgos conocidos: no disponible en la información proporcionada.
- Riesgo de alucinación: inherente a los modelos generativos; no se aportan métricas específicas de factualidad.
- La cuantización introduce una degradación medible de 0,4-0,9 puntos porcentuales en benchmarks deterministas frente al BF16.
- El modo multimodal reduce drásticamente el contexto disponible (~44K tokens frente a 167K en modo solo texto).
- El modo visión debe desactivarse explícitamente (`--language-model-only`) para alcanzar los contextos largos de 167K o 256K.
- La tabla PLE n-gram requiere al menos 32 GB de RAM del sistema, con 64 GB recomendados; un sistema con menos RAM puede fallar al cargar.
- El contexto de 256K exige caché KV NVFP4 y reduce el número de secuencias concurrentes a 8.
- La licencia Apache 2.0 del modelo base se mantiene, pero conviene verificar las condiciones de atribución a Qwen Team y Spectral AI Lab en despliegues comerciales.
- El repositorio registra 0 descargas y 1 like en el momento de la consulta, por lo que la validación comunitaria es todavía muy limitada.
- Los idiomas soportados no están documentados en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/spectral-ai-lab/Qwen4-35B-A3B-NVFP4
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Modelo base en FP8: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8
- No se han encontrado otros enlaces (papers, blogs, repos o demos) en la información proporcionada.

# precisit/NemoChonk-Nano-95B-A7B-Preview-MLX-Mixed-3.52bpw

## Resumen
NemoChonk-Nano-95B-A7B-Preview-MLX-Mixed-3.52bpw es una cuantización mixta de precisión en formato MLX, publicada por el usuario precisit, del modelo multimodal mistralai/NemoChonk-Nano-95B-A7B-Preview. El modelo base es un transformer de tipo Mixture-of-Experts (MoE) con 95,2B parámetros totales y 6,7B activos por token, ventana de contexto de 1M tokens y un codificador de visión Pixtral de 30 capas. Esta variante comprime el checkpoint nativo (58,94 GiB en MXFP4+MXFP8+BF16) hasta 39,00 GiB, un 33,8% menos, para que quepa en un Mac con 48 GB de memoria unificada sin ajustes del sistema.

La cuantización emplea una asignación de bits guiada por sensibilidad (SegKGB v2.5) con mezcla de mxfp4@32 nativo y cuantización afín de 2 a 8 bits sobre los 306 módulos del LM y 213 capas lineales de visión, logrando un tamaño efectivo de 3,52 bits por parámetro. La revisión v2.5 añade escalado de canales AWQ absorbido sin sobrecoste, reduciendo la KL frente al profesor nativo un 5,90% en 32.768 tokens de validación.

Su relevancia radica en que permite ejecutar un modelo multimodal de 95B con razonamiento, tool calling y contexto largo en hardware de consumo Apple Silicon, con velocidades de decodificación de 84,85 tok/s en M5 Max (un 80,6% más rápido que el nativo) y una degradación de calidad medida y acotada.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (LM + codificador de visión Pixtral de 30 capas) |
| Parámetros totales | 95,2B (checkpoint base) |
| Parámetros activos | 6,7B |
| Longitud de contexto | 1M tokens (modelo base); 64K Q8-KV verificado en esta cuantización |
| Tipos de cuantización | Mixta: mxfp4@32 nativo, afín 2/3/4/5/6/8 bits con grupos de 32, 64 y 128; 3,52 bits/parámetro efectivos |
| Idiomas soportados | en, fr, de, es, sv, zh, ja |
| Licencia | other (mistral-5-ecosystem) |
| Formato de pesos | safetensors (MLX), 10 shards, 2.289 tensores, 41.875.931.582 bytes (39,000 GiB) |

## Arquitectura y entrenamiento
El modelo base es un transformer MoE con 56 expertos enrutados por capa y una columna vertebral siempre activa de 248 módulos, complementado con un codificador de visión Pixtral de 30 capas (213 capas lineales). El checkpoint nativo se distribuye en MXFP4+MXFP8+BF16 con un tamaño de 58,94 GiB y fue entrenado con cuantización consciente de cuantización (QAT) en los tensores de expertos MXFP4.

Esta variante aplica SegKGB v2.5, una asignación de bits en tres ejes (en, code, math) mediante minimax con estimación KL-Fisher Rao-Blackwellizada de 6 sondas y ponderación por margen de decisión (β = 1,0). Los 9 tensores de expertos más sensibles se mantienen byte-exactos en mxfp4@32 nativo; 41 expertos pasan a 3 bits afín, 6 a 2 bits, y la columna activa se protege entre 5 y 8 bits (lm_head a 6@64). La actualización v2.5 incorpora escalado de canales AWQ absorbido (α = 0,25) sobre 9 grupos verificados, sin coste adicional de disco, RAM ni tiempo de ejecución. Las normas, routers, Conv1d, indexadores dispersos DSA y parámetros de decaimiento/beta de Gated Delta Product permanecen sin cuantizar en BF16/FP32.

## Capacidades
- Generación de texto conversacional multilingüe en 7 idiomas (en, fr, de, es, sv, zh, ja).
- Razonamiento con modo de esfuerzo configurable (`reasoning_effort`), incluyendo etiquetas think.
- Generación y comprensión de código, con evaluación HumanEval reportada.
- Razonamiento matemático (GSM8K reportado).
- Comprensión de imagen y texto (pipeline image-text-to-text) mediante el codificador Pixtral de 30 capas.
- Tool calling / function calling.
- Contexto largo de hasta 1M tokens en el modelo base; recuperación tipo needle verificada a 64K con KV en Q8.
- Soporte de agentes y razonamiento multi-paso (etiquetado como reasoning y tool-calling).
- Ejecución nativa en Apple Silicon mediante la librería MLX y mlx-vlm.

## Casos de uso
- Asistente multimodal local en Mac: el modelo procesa imágenes y texto en un equipo de 48 GB, útil para análisis de documentos escaneados, capturas de pantalla o diagramas sin enviar datos a la nube, gracias al codificador Pixtral integrado.
- Atención al cliente automatizada multilingüe: gestiona conversaciones multi-turno en español, francés, alemán, sueco, chino y japonés con contexto largo, manteniendo coherencia en hilos extensos gracias a la ventana de hasta 1M tokens del modelo base.
- Generación de código en pipelines de desarrollo: con HumanEval del 92,2% en esta cuantización, puede integrarse en flujos de autocompletado, revisión y generación de tests mediante tool calling.
- Agentes autónomos con uso de herramientas: el soporte de function calling y razonamiento multi-paso permite construir agentes que consulten APIs, ejecuten cálculos y encadenen decisiones en local.
- Análisis de repositorios y documentación extensa: la recuperación verificada a 64K con KV en Q8 permite resumir y responder preguntas sobre bases de código o contratos largos en un solo contexto.
- Resolución de problemas matemáticos y cuantitativos: con GSM8K del 98,0%, es adecuado para tutoría, verificación de cálculos financieros o generación de problemas resueltos.
- Prototipado e investigación en IA multimodal: investigadores pueden experimentar con un MoE de 95B en hardware de consumo, comparando fidelidad y velocidad frente al checkpoint nativo.
- Procesamiento por lotes en estación de trabajo: el rendimiento de 84,85 tok/s en decodificación y 1.941 tok/s en prefill (1K) permite tareas de generación masiva offline en un único Mac.

## Benchmarks y rendimiento

Fidelidad exacta a 32.768 tokens frente al profesor nativo de 58,94 GiB (64 × 512 tokens por dominio):

| Dominio | PPL nativo | PPL 3.52bpw (Δ) | KL (nats) | Top-1 Match |
|---|---:|---:|---:|---:|
| en | 8,471 | 9,470 (+0,999) | 0,10307 | 83,99% |
| sv | 4,869 | 5,298 (+0,429) | 0,09814 | 87,13% |
| code | 3,146 | 3,396 (+0,250) | 0,07832 | 90,69% |
| recent2026 | 4,877 | 5,307 (+0,430) | 0,10205 | 87,38% |
| Global (v2.0 → v2.5 AWQ) | — | — | 0,09534 → 0,08972 (-5,90%, 51/64 victorias) | 87,30% → 87,59% |

Capacidad en vivo y velocidad (Apple M5 Max 128 GB, mlx 0.33.0, decodificación greedy):

| Métrica | Nativo (58,94 GiB) | Mixto 4.42bpw (49,00 GiB) | Mixto 3.52bpw (39,00 GiB) |
|---|---:|---:|---:|
| RAM de carga activa | 57,05 GiB | 49,00 GiB | 39,00 GiB |
| Prefill / decode 1K BF16-KV | 1.848,0 / 46,98 tok/s (64,3G pico) | 1.937,7 / 83,87 tok/s (55,7G pico) | 1.941,1 / 84,85 tok/s (45,0G pico) |
| Prefill / decode 16K Q8-KV | 1.474,8 / 43,11 tok/s (67,4G pico) | 1.483,0 / 70,74 tok/s (58,7G pico) | 1.482,7 / 71,17 tok/s (48,0G pico) |

Resultados de capacidad frente al nativo: GSM8K 98,0% vs 97,0%, HumanEval 92,2% vs 90,6%, Vision 4/4, recuperación needle a 64K Q8-KV PASS. En Apple M5 Pro se reporta una velocidad verificada de 54-56 tok/s.

## Requisitos de hardware
- VRAM/RAM estimada para inferencia: 39,00 GiB residentes en carga activa (memoria unificada en Apple Silicon); el tráfico de decodificación activo es de aproximadamente 3,62 GB por token, frente a 8-10 GB/token del nativo.
- GPU recomendadas: Apple Silicon con 48 GB o más de memoria unificada (objetivo declarado: Mac de 48 GB sin ajustes de `sysctl`); verificado en Apple M5 Max 128 GB y Apple M5 Pro.
- Cabe en GPU de consumo: sí, en Mac con 48 GB; no está dirigido a GPU NVIDIA/AMD, ya que el formato es MLX.
- Opciones de despliegue: librería MLX (mlx 0.33.0) y mlx-vlm; no se indica soporte para vLLM, llama.cpp, Ollama ni TGI.
- Margen para KV cache: con 39,00 GiB residentes queda espacio para KV en BF16 de 128K-256K o KV en Q8 de 256K-512K.
- Latencia y throughput: 84,85 tok/s de decodificación y 1.941,1 tok/s de prefill a 1K BF16-KV; 71,17 tok/s de decodificación y 1.482,7 tok/s de prefill a 16K Q8-KV (M5 Max); 54-56 tok/s en M5 Pro.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tamaño | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-Preview (nativo) | 95,2B totales / 6,7B activos | 1M | 58,94 GiB (MXFP4+MXFP8+BF16) | mistral-5-ecosystem | Hugging Face (mistralai) |
| NemoChonk-Nano-95B-A7B-Preview MLX Mixed 4.42bpw | 95,2B / 6,7B activos | 1M (base) | 49,00 GiB | mistral-5-ecosystem | Hugging Face (precisit) |
| NemoChonk-Nano-95B-A7B-Preview MLX Mixed 3.52bpw (esta ficha) | 95,2B / 6,7B activos | 1M (base), 64K Q8-KV verificado | 39,00 GiB | mistral-5-ecosystem | Hugging Face (precisit) |

No se dispone de datos de otros modelos comparables de la misma categoría en la información proporcionada.

## Limitaciones y advertencias
- La cuantización introduce pérdida de fidelidad medible: KL de 0,08972 nats y PPL algo superior al nativo en todos los dominios evaluados (por ejemplo, 9,470 vs 8,471 en inglés).
- El modelo está orientado exclusivamente a Apple Silicon (MLX); no es directamente desplegable en GPU NVIDIA o AMD sin reconversión.
- La licencia `mistral-5-ecosystem` (etiquetada como `other`) impone restricciones que deben revisarse en el archivo LICENSE.md antes de cualquier uso comercial; no se detallan los términos en la información disponible.
- Riesgo de alucinación inherente a modelos de lenguaje; no se reportan evaluaciones específicas de seguridad o sesgo.
- Los benchmarks de capacidad (GSM8K, HumanEval, Vision) se han medido con decodificación greedy y `reasoning_effort="low"`, por lo que pueden variar con otras configuraciones.
- El contexto de 1M tokens corresponde al modelo base; en esta cuantización solo se ha verificado recuperación a 64K con KV en Q8 y el margen de memoria real depende de la configuración de KV.
- El recuento de parámetros está marcado como no verificado por la plataforma; no debe inferirse el tamaño de pesos o VRAM a partir de él.
- La revisión v2.0 está fijada en la etiqueta git `v2.0`; los pesos de `main` corresponden a v2.5 y pueden cambiar.

## Enlaces
- Hugging Face: https://huggingface.co/precisit/NemoChonk-Nano-95B-A7B-Preview-MLX-Mixed-3.52bpw
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Etiqueta v2.0: https://huggingface.co/precisit/NemoChonk-Nano-95B-A7B-Preview-MLX-Mixed-3.52bpw/tree/v2.0
- Visualización de asignación de bits (TensorLens): https://tensorlens.dev/precisit/NemoChonk-Nano-95B-A7B-Preview-MLX-Mixed-3.52bpw

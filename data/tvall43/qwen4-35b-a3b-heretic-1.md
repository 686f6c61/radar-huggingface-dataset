# tvall43/Qwen4-35B-A3B-heretic-1

## Resumen

Qwen4-35B-A3B-heretic-1 es una variante "decensored" (también etiquetada como abliterated o uncensored) del modelo multimodal Qwen4-35B-A3B de Alibaba Qwen, publicada por el usuario tvall43 mediante la herramienta Heretic v2.2.0.dev0. El objetivo del autor es eliminar los mecanismos de rechazo del modelo original manteniendo al máximo el comportamiento útil, aplicando una ablación de rango arbitrario (Arbitrary-Rank Ablation, ARA) sobre las capas 20 a 34 del transformer.

El modelo base es un transformer causal multimodal (texto e imagen) con arquitectura híbrida de atención lineal y atención dispersa, diseño MoE con 256 expertos (8 enrutados + 1 compartido activos), 35B de parámetros activos y unos 56B totales contando los embeddings n-gram y el módulo MTP. Su contexto nativo alcanza 1.048.576 tokens, lo que lo sitúa en la gama de modelos preparados para tareas agénticas de horizonte largo.

La relevancia de esta ficha radica en dos frentes: por un lado, documenta una técnica de ablación reproducible con métricas explícitas (0/100 rechazos frente a 80/100 del original, con divergencia KL de 0,0407); por otro, advierte de que se trata de un modelo derivado sin benchmarks propios publicados, con licencia Apache 2.0 heredada y pensado para experimentación, no necesariamente para producción sin evaluación adicional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal con encoder de visión; híbrido de atención lineal (Gated DeltaNet) y atención dispersa (Qwen Sparse Attention), con MoE y embeddings n-gram |
| Parametros totales | 55.964.637.040 (≈56B, incluye 35B del LM, 20B de embeddings n-gram y 2B de MTP) |
| Parametros activos | 35B en el LM (3B activados por token en el MoE) |
| Longitud de contexto | 1.048.576 tokens nativos |
| Tipos de cuantizacion | No disponible (el repo solo contiene safetensors en precisión original; no se listan GGUF ni AWQ) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (compatible con transformers, vLLM, SGLang y TokenSpeed) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una disposición de 40 capas organizada en 10 bloques de la forma 3 × (Gated DeltaNet → MoE) seguidos de 1 × (Qwen Sparse Attention → MoE). La Gated DeltaNet usa 32 cabezas de atención lineal para V y 16 para QK con dimensión 128; la atención dispersa usa 16 cabezas Q y 2 KV con dimensión 256, RoPE de 64 dimensiones y un indexador MQA con 4 cabezas de consulta y 1 cabeza de clave compartida, con un presupuesto de 512 bloques o 2048 tokens. El MoE tiene 256 expertos con 8 enrutados más 1 compartido activos, dimensión intermedia de 512 y un residual con 4 ramas y rango de cuello de botella 256. Los embeddings n-gram (10 millones de bigramas y trigramas en la capa 2) mejoran la calidad sin coste adicional de cómputo.

Sobre el entrenamiento del modelo base no se detalla en la información disponible el número de tokens ni la composición exacta del dataset; la model card menciona preentrenamiento y postentrenamiento, y un módulo MTP de 1 capa entrenado con múltiples pasos. La modificación heretic aplica una ablación de rango arbitrario entre las capas 20 y 34 con pesos concretos: `preserve_good_behavior_weight` 0,5233, `steer_bad_behavior_weight` 0,0002, `overcorrect_relative_weight` 0,9747 y `neighbor_count` 8. El proceso es reproducible según el directorio `reproduce/README.md` del repositorio.

## Capacidades

- Generación de texto y razonamiento de múltiples pasos, con modos de pensamiento de esfuerzo variable (la model card menciona niveles de *thinking effort* claramente separados).
- Procesamiento de imagen y texto (pipeline `image-text-to-text`), incluyendo comprensión de documentos y capturas.
- Generación de código, con especial énfasis en desarrollo frontend, modelado 3D y desarrollo de videojuegos según la documentación del modelo base.
- Soporte de tool calling y function calling (la API oficial de Qwen expone herramientas integradas; el modelo local es compatible con los mismos formatos).
- Capacidades agénticas de horizonte largo, favorecidas por el contexto de 1M tokens y por la eficiencia de caché de la atención híbrida.
- Multilingüismo: no se detalla la lista de idiomas en la información disponible.
- Modo "decensored": ausencia de rechazos en el 100 % de las 100 peticiones de la evaluación del autor, frente a 80/100 del original.

## Casos de uso

- Investigación sobre alineación y seguridad: comparar el comportamiento del modelo heretic con el original permite estudiar qué información codifican las capas 20-34 y cómo afecta la ablación a la utilidad y a los rechazos.
- Generación de código en pipelines de CI/CD: con contexto de 1M tokens puede ingerir repositorios completos y mantener coherencia entre archivos, integrándose vía vLLM o SGLang en herramientas de revisión automática.
- Análisis de documentos largos con imágenes: informes financieros, contratos o papers con figuras y tablas se pueden procesar en una sola pasada gracias al encoder de visión y a la ventana de 1M tokens.
- Agentes autónomos de tareas administrativas: la combinación de tool calling y contexto largo permite mantener estado de una tarea durante decenas de pasos sin truncar el historial.
- Asistencia creativa sin restricciones de contenido: guionización, ficción o generación de contenido para adultos donde el modelo original rechazaría peticiones legítimas.
- Evaluación de robustez y red-teaming: servir el modelo como objetivo para probar clasificadores de contenido, filtros de salida o sistemas de moderación.
- Desarrollo de videojuegos y prototipado 3D: generación de código de shaders, scripts de motores y descripciones de assets a partir de referencias visuales.

## Benchmarks y rendimiento

La model card del modelo base incluye una imagen con resultados de benchmarks (Terminal Bench 4.1, FrontierCode-AA 2.0, AA-Briefcase v1.1, AutomationBench-AA y APEX-Agents v1.1) pero no los reproduce como tabla de texto, por lo que no se pueden citar cifras sin inventarlas. La única tabla numérica disponible es la del autor de la ablación:

| Metrica | Este modelo | Modelo original (Qwen4-35B-A3B) |
|---|---|---|
| Rechazos | 0/100 | 80/100 |
| Divergencia KL | 0,0407 | 0 (por definición) |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) para esta variante en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16/FP16: aproximadamente 112 GB solo para pesos, más caché KV y activaciones; se necesitan al menos 2 × H100 80 GB o 4 × A100 80 GB para servirlo con comodidad.
- Cuantización a 8 bits: en torno a 56-60 GB, cabe en una H100 80 GB o en 2 × RTX 4090 24 GB con tensor parallelism.
- Cuantización a 4 bits (si se generan pesos GGUF/AWQ, no incluidos en el repo): aproximadamente 28-32 GB, viable en una RTX 5090 32 GB o en 2 × RTX 4090.
- No cabe en GPUs de consumo de 24 GB o menos sin cuantización agresiva y offload a CPU.
- Despliegue recomendado: vLLM o SGLang para producción; llama.cpp u Ollama solo si se generan pesos GGUF compatibles con la arquitectura híbrida (soporte no confirmado en la información disponible).
- Latencia y throughput: no disponibles. La arquitectura híbrida promete menor huella de caché y mayor velocidad en secuencias largas, pero no se aportan cifras concretas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Qwen4-35B-A3B-heretic-1 | ≈56B totales, 35B activos | 1.048.576 | Apache 2.0 | Variante decensored, sin benchmarks propios |
| Qwen/Qwen4-35B-A3B | ≈56B totales, 35B activos | 1.048.576 | Apache 2.0 | Modelo base oficial, con benchmarks publicados |
| Otras variantes heretic de la familia Qwen | No disponible | No disponible | Apache 2.0 (heredada) | No se han identificado en la información proporcionada |
| Alternativas de la misma categoría (p. ej. modelos MoE de ~30-40B activos) | No disponible | No disponible | No disponible | No se dispone de datos verificables en esta ficha |

## Limitaciones y advertencias

- La ablación elimina los rechazos, pero también puede degradar la utilidad general y la coherencia en tareas sensibles; la divergencia KL de 0,0407 indica un cambio medible en la distribución de salida.
- No hay evaluación independiente de sesgos, toxicidad o alucinación para esta variante; los resultados de 0/100 rechazos provienen del propio autor.
- El modelo puede generar contenido dañino, ilegal o sexualmente explícito sin filtros; el despliegue en producción exige moderación externa.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías y la responsabilidad legal del contenido generado recae en el desplegador.
- El soporte multilingüe no está documentado; no se debe asumir paridad con el modelo original en idiomas distintos del inglés o el chino.
- El tamaño del repo (111,9 GB) y la falta de cuantizaciones oficiales complican el despliegue en hardware modesto.
- La fecha de creación (2026-12-04) y la ausencia de descargas o likes sugieren que se trata de una publicación reciente y sin validación comunitaria.
- Compatibilidad con llama.cpp/Ollama no confirmada para la arquitectura híbrida Gated DeltaNet + atención dispersa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tvall43/Qwen4-35B-A3B-heretic-1
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Heretic (herramienta de ablación): https://heretic-project.org
- Blog de Qwen4-Max: https://qwen.ai/blog?id=qwen4-max
- Qwen Cloud (servicio gestionado): https://www.qwencloud.com
- Ficha del modelo en Qwen Cloud: https://www.qwencloud.com/models/qwen4-35b-a3b
- Artificial Analysis (fuente de benchmarks citados): https://artificialanalysis.ai/
- Dataset de comportamientos dañinos: https://huggingface.co/datasets/mlabonne/harmful_behaviors
- Dataset de instrucciones benignas: https://huggingface.co/datasets/mlabonne/harmless_alpaca

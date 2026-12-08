# Outlier-Ai/Qwen3-4B-MLX-4bit

## Resumen

Qwen3-4B-MLX-4bit es una conversión cuantizada a 4 bits en formato MLX del modelo Qwen/Qwen3-4B, publicada por Outlier-Ai para su ejecución local en ordenadores Apple Silicon (M1, M2, M3, M4). El modelo base, desarrollado por Alibaba Qwen, es un transformer denso de aproximadamente 4.022 millones de parámetros con modo de razonamiento explícito (etiquetas think) y soporte de function calling. Esta versión está pensada para inferencia on-device en macOS mediante la librería mlx-lm y el framework Metal, sin necesidad de APIs en la nube.

La conversión reduce el peso del repositorio a unos 2,3 GB, lo que permite ejecutar el modelo en portátiles con memoria unificada de 8-16 GB. Mantiene la licencia Apache 2.0 del modelo original y hereda su cobertura multilingüe de 15 idiomas, incluyendo castellano. Es relevante para desarrolladores que necesitan privacidad total de datos, ausencia de costes por token y baja latencia en entornos de escritorio.

El autor, Outlier-Ai, no es el creador del modelo sino el responsable de la cuantización; la model card indica explícitamente que esta conversión no forma parte de los modelos que distribuyen en su aplicación Outlier, y que las cifras citadas provienen de experimentos internos, no de pruebas de release.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Qwen3), decodificador autorregresivo |
| Parametros totales | 4.022.468.096 (~4,02 mil millones) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada del modelo base Qwen3-4B) |
| Tipos de cuantizacion | 4 bits (MLX), pesos en safetensors |
| Idiomas soportados | en, zh, fr, es, pt, de, it, ru, ja, ko, ar, vi, th, nl, pl (15 idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), repositorio de 2,3 GB |

## Arquitectura y entrenamiento

El modelo es una cuantizacion a 4 bits del Qwen3-4B original, que emplea una arquitectura transformer densa de tipo decoder-only. La cuantizacion se ha realizado con las herramientas de MLX para Apple Silicon, lo que permite ejecutar los pesos en la GPU integrada de los chips M-series mediante Metal. No se dispone de informacion detallada sobre el proceso exacto de cuantizacion (grupo de escala, calibracion) en la model card proporcionada.

Respecto al entrenamiento del modelo base, la informacion disponible no detalla el numero de tokens, la composicion del dataset ni si se aplicaron fases de RLHF o DPO. La model card solo indica que Qwen3-4B soporta razonamiento explicito mediante etiquetas think y function calling, capacidades que se conservan en esta conversion. No se documentan innovaciones tecnicas adicionales de decodificacion especulativa o atencion lineal en la informacion proporcionada.

## Capacidades

- Generacion de texto conversacional y respuestas instructivas en 15 idiomas.
- Razonamiento explicito mediante etiquetas think (modo thinking), heredado de Qwen3.
- Soporte de function calling y tool use, segun los tags del repositorio.
- Capacidad de razonamiento multi-paso y uso en flujos de agente.
- Generacion de codigo y matematicas (capacidades propias de la familia Qwen3, no verificadas con benchmarks en esta ficha).
- Ejecucion 100 % local y offline, sin claves de API ni limites de uso.
- Inferencia acelerada por Metal en chips Apple Silicon (M1 a M4).
- No se documentan capacidades de vision ni audio en la informacion disponible.

## Casos de uso

- Asistente de escritorio privado en macOS: el modelo se ejecuta integramente en el chip del Mac, de modo que conversaciones y documentos no salen del dispositivo; adecuado para profesionales que manejan datos sensibles.
- Generacion de codigo en local: con 4 bits y 2,3 GB de pesos, se puede integrar en editores o scripts de desarrollo para autocompletar y explicar codigo sin conexion.
- Automatizacion de tareas con tool calling: el soporte de function calling permite conectar el modelo a scripts locales (ficheros, terminal, APIs internas) en flujos de agente de un solo paso o multi-paso.
- Procesamiento de texto multilingue: al cubrir 15 idiomas, sirve para traduccion ligera, resumen y reescritura de documentos en castellano, ingles, frances, aleman, etc.
- Prototipado rapido de aplicaciones de IA: al cargarse con mlx-lm en pocas lineas, es util para validar prompts y flujos antes de escalar a modelos mayores.
- Educacion y experimentacion: permite estudiar el comportamiento de un modelo con modo de razonamiento en un portatil de gama media, sin costes de infraestructura.
- Atencion al cliente en entornos air-gapped: despliegue en kioscos o equipos Mac aislados de red para respuestas automatizadas con contexto conversacional.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica que las cifras mencionadas provienen de experimentos internos y no de pruebas de release, pero no incluye tablas de MMLU, HumanEval, GSM8K ni comparativas numericas.

## Requisitos de hardware

- VRAM/memoria unificada estimada: aproximadamente 2,5-3 GB para los pesos en 4 bits, mas overhead de contexto y KV cache; se recomienda un minimo de 8 GB de memoria unificada.
- GPU compatibles: chips Apple Silicon M1, M2, M3 y M4 (incluidos MacBook Air, MacBook Pro, Mac mini y Mac Studio). No esta pensado para GPUs NVIDIA ni CUDA.
- Cabe en GPU de consumo: si, en cualquier Mac con Apple Silicon y al menos 8 GB de memoria unificada.
- Opciones de despliegue: mlx-lm (CLI y API Python), la aplicacion Outlier para macOS, y cualquier runtime compatible con MLX. No es compatible con vLLM, llama.cpp, Ollama ni TGI, que no soportan pesos MLX.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Outlier-Ai/Qwen3-4B-MLX-4bit | 4,02 B | no disponible | MLX 4-bit (safetensors) | Apache 2.0 | Hugging Face, 91 descargas |
| Qwen/Qwen3-4B (original) | 4,02 B | no disponible | safetensors (BF16) | Apache 2.0 | Hugging Face |
| Outlier-Ai/Qwen3-8B-MLX-4bit | ~8 B | no disponible | MLX 4-bit | Apache 2.0 | Hugging Face, 107 descargas |
| Outlier-Ai/Qwen3-14B-MLX-4bit | ~14 B | no disponible | MLX 4-bit | Apache 2.0 | Hugging Face, 466 descargas |

La comparativa se limita a la familia Qwen3 y a las conversiones del mismo autor, ya que la informacion proporcionada no incluye datos de rendimiento de modelos alternativos de otros fabricantes.

## Limitaciones y advertencias

- La cuantizacion a 4 bits puede degradar la calidad respecto al modelo original en tareas de razonamiento complejo o generacion de codigo largo; no se aportan metricas de la perdida de calidad.
- Riesgo de alucinacion inherente a los modelos de lenguaje de este tamano, especialmente en preguntas factuales o contextos largos.
- La longitud de contexto no se especifica en la informacion disponible; conviene verificar la model card del modelo base antes de disenar aplicaciones con ventanas largas.
- El modelo solo funciona en Apple Silicon con MLX; no es portable a CUDA, ROCm ni CPU generica sin reconversion.
- La model card advierte que esta conversion no forma parte de los modelos distribuidos en la app Outlier y que las cifras citadas son de experimentos internos, no de pruebas de release.
- Aunque la licencia es Apache 2.0 (permite uso comercial), se recomienda revisar la model card del Qwen3-4B original para condiciones adicionales de uso responsable.
- El numero de descargas (91) y la ausencia de likes sugieren una adopcion limitada; no hay evidencia de validacion por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Outlier-Ai/Qwen3-4B-MLX-4bit
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B
- Aplicacion Outlier: https://outlier.host/
- Conversion Qwen3-8B MLX 4-bit: https://huggingface.co/Outlier-Ai/Qwen3-8B-MLX-4bit
- Conversion Qwen3-14B MLX 4-bit: https://huggingface.co/Outlier-Ai/Qwen3-14B-MLX-4bit
- Conversion Qwen3-Coder-30B-A3B-Instruct MLX 4-bit: https://huggingface.co/Outlier-Ai/Qwen3-Coder-30B-A3B-Instruct-MLX-4bit
- Outlier-Core-27B MLX 4-bit: https://huggingface.co/Outlier-Ai/Outlier-Core-27B-MLX-4bit
- Outlier-Nano-4B MLX 4-bit: https://huggingface.co/Outlier-Ai/Outlier-Nano-4B-MLX-4bit
- Outlier-Lite-9B MLX 4-bit: https://huggingface.co/Outlier-Ai/Outlier-Lite-9B-MLX-4bit
- Outlier-Quick-26B MLX 4-bit: https://huggingface.co/Outlier-Ai/Outlier-Quick-26B-MLX-4bit

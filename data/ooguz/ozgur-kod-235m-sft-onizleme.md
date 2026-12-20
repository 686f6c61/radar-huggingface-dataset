# ooguz/ozgur-kod-235m-sft-onizleme

## Resumen

Özgür kod 235M SFT (önizleme) es un modelo de lenguaje especializado en generación de código desarrollado por el usuario ooguz dentro del proyecto Özgür Yapay Zeka. Se trata de un ajuste supervisado (SFT) del modelo base de 235M de parámetros entrenado desde cero con datos turcos y de código, y su propósito principal es demostrar una cadena de entrenamiento completamente abierta, reproducible y verificable bit a bit, más que competir en rendimiento con modelos de mayor tamaño.

El modelo emplea una arquitectura transformer densa compatible con la implementación `qwen3` de llama.cpp (RMSNorm, QK-norm, NEOX RoPE, SwiGLU y embeddings atados), con 16 capas, dimensión 1024, 16 cabezas de atención, FFN de 2816 y una ventana de contexto de 2048 tokens. Los pesos se distribuyen en safetensors (float32) y GGUF (f16), y la licencia de los pesos es CC BY-SA 4.0.

Es relevante ahora porque sirve como referencia metodológica para investigadores interesados en pipelines de SFT auditables, con datos de origen humano, trazabilidad de licencias por ejemplo y verificación criptográfica de los artefactos. El propio autor advierte que el rendimiento en benchmarks es muy bajo (1,8 % en HumanEval y 1 de 427 en MBPP), por lo que no debe considerarse un asistente general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso compatible con `qwen3` de llama.cpp (RMSNorm, QK-norm, NEOX RoPE, SwiGLU, embeddings atados) |
| Parametros totales | 239.111.168 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 2048 tokens |
| Tipos de cuantizacion | GGUF f16 (el repositorio solo publica f16; no se documentan otras cuantizaciones) |
| Idiomas soportados | Turco (tr) e inglés (en) |
| Licencia | CC BY-SA 4.0 para los pesos; GPL-3.0-or-later para el código |
| Formato de pesos | safetensors (float32) y GGUF (f16) |

## Arquitectura y entrenamiento

El modelo es un transformer denso de 16 capas con d_model 1024, 16 cabezas de atención, dimensión de FFN 2816, vocabulario de 32.768 tokens (BPE a nivel de byte) y contexto máximo de 2048 tokens. La arquitectura es idéntica a la del modelo base `ooguz/ozgur-kod-235m-onizleme` y está diseñada para ejecutarse sin conversión en llama.cpp y Ollama bajo el tipo `qwen3`. El modelo base se entrenó en 38.150 pasos sobre el conjunto kod-v1, y esta versión SFT parte de una reproducción independiente de ese modelo base realizada en una NVIDIA DGX Spark (GB10), con pérdidas de validación que difieren como máximo un 0,08 % respecto al entrenamiento original en A100.

El ajuste SFT se realizó con 97.991 ejemplos y 22,68 millones de tokens, todos de autoría humana, con pérdida calculada únicamente sobre la respuesta. Las fuentes son tldr-pages (CC BY 4.0, 35.110 ejemplos), Exercism y problem-specifications (Expat/MIT, 561 × 3), archivos Python de Debian con licencias no copyleft (58.728 ejemplos) y un 20 % de repetición de preentrenamiento con ventanas FIM para mitigar el olvido. No se emplearon datos generados por modelos, traducción automática ni fuentes GFDL o NC. El entrenamiento usó 64 ejemplos por paso, 2 épocas, 3.062 pasos, LR de 3e-5 a 3e-6 con calentamiento de 100 pasos, AdamW con decaimiento de peso 0,01, precisión bf16 y semilla 1234, alcanzando una pérdida final de validación de 1,5358. Tanto el pipeline como los artefactos son reproducibles bit a bit (dos ejecuciones con semillas 1234 y 1234b produjeron pesos idénticos).

## Capacidades

- Generación de código a partir de una descripción en lenguaje natural, con el idioma de programación determinado por la extensión del archivo de salida.
- Relleno de código intermedio (fill-in-the-middle, FIM) heredado del modelo base, con un 20 % de la mezcla de entrenamiento dedicada a preservar esta capacidad.
- Generación de comandos de shell a partir de descripciones, gracias a los ejemplos de tldr-pages.
- Generación de funciones Python a partir de docstrings, gracias a los ejemplos de archivos Debian.
- Resolución de ejercicios de programación en seis lenguajes a partir del enunciado (fuente Exercism).
- Soporte bilingüe limitado: turco e inglés, con instrucciones y comentarios en ambos idiomas.
- Formato de prompt basado en separadores `<|file_sep|>` y terminación con `<|endoftext|>`; no utiliza tokens especiales nuevos ni etiquetas think.
- No es un asistente conversacional: no mantiene diálogos multi-turno ni razonamiento general.

## Casos de uso

- Generación de scripts de shell a partir de instrucciones en turco o inglés: el modelo recibe una descripción en `istek.md` y escribe el contenido de un archivo como `linux/tar.sh`, lo que lo hace útil como demostración de pipelines de generación de comandos con datos de tldr-pages.
- Autocompletado de funciones Python a partir de docstrings: dado un docstring o una firma de función, el modelo completa el cuerpo, aprovechando los 58.728 ejemplos de archivos Debian con licencias permisivas.
- Relleno de código intermedio (FIM) en editores: mediante `llama-server --spm-infill` o el modo FIM de Ollama, el modelo puede insertar código entre un prefijo y un sufijo, útil para prototipos de asistentes de edición en IDE.
- Generación de soluciones a ejercicios de programación: el modelo puede producir soluciones de ejemplo para enunciados de Exercism en seis lenguajes, adecuado para investigación sobre calidad de datos de instrucción.
- Reproducción y auditoría de pipelines de SFT: investigadores pueden reentrenar el modelo desde el peso base publicado en GitHub y verificar bit a bit los resultados, lo que lo convierte en un caso de estudio para metodologías reproducibles.
- Evaluación de técnicas de mitigación de olvido catastrófico: la mezcla del 20 % de repetición de preentrenamiento con ventanas FIM permite estudiar el equilibrio entre instrucción y retención de capacidades previas.
- Docencia y formación en IA abierta: por su tamaño reducido (239M) y su trazabilidad completa de licencias por ejemplo, es adecuado para enseñar el ciclo completo de preentrenamiento, SFT, cuantización y despliegue en local.

## Benchmarks y rendimiento

Los únicos datos publicados en la información disponible son los siguientes:

| Benchmark | Resultado | Notas |
|---|---|---|
| HumanEval | 3 de 164 (1,8 %) | Según la model card |
| MBPP | 1 de 427 | Según la model card |

No se han publicado resultados de benchmarks adicionales (MMLU, GSM8K, evaluaciones de FIM o de comandos en turco) en la información disponible. El autor indica que la medición de la regresión en FIM y de comandos en turco no se realizó en esta ejecución.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,5 GB en f16 (239M parámetros × 2 bytes) más el overhead de contexto de 2048 tokens; en float32 rondaría 1 GB.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; el modelo cabe holgadamente en tarjetas con 4 GB o más de VRAM (por ejemplo, RTX 3050, RTX 4060, RTX 4090).
- Cabe en GPU consumer y también en CPU: al ser un modelo de 239M, la inferencia en CPU es viable con latencias bajas.
- Opciones de despliegue: llama.cpp (`llama-cli`, `llama-server --spm-infill`), Ollama (con el Modelfile incluido en la model card) y cualquier runtime compatible con GGUF tipo `qwen3`.
- Latencia y throughput estimados: no disponibles en la información proporcionada. El autor recomienda `temperature 0` y `num_ctx 2048` para el despliegue en Ollama.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento en código | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Özgür kod 235M SFT (este modelo) | 239M | 2048 | HumanEval 1,8 %; MBPP 1/427 | CC BY-SA 4.0 (pesos) / GPL-3.0-or-later (código) | Hugging Face y GitHub |
| Özgür kod 235M base | 239M | 2048 | No disponible | CC BY-SA 4.0 | Hugging Face |
| Qwen3 (familia) | No disponible en la información | No disponible en la información | No disponible en la información | No disponible en la información | No disponible en la información |

No se dispone de datos suficientes en la información proporcionada para establecer una comparativa cuantitativa con alternativas de la misma categoría. El único comparable directo documentado es el modelo base del mismo autor, del que este SFT deriva.

## Limitaciones y advertencias

- Rendimiento muy bajo en generación de código: 1,8 % en HumanEval y 1 de 427 en MBPP; no es apto para uso en producción como asistente de programación.
- No es un modelo conversacional ni un asistente general; no mantiene diálogos multi-turno ni razonamiento complejo.
- Ventana de contexto limitada a 2048 tokens, insuficiente para archivos grandes o conversaciones extensas.
- Sesgos conocidos: no se documentan sesgos específicos, pero el entrenamiento se apoya en fuentes turcas (tldr-pages, Debian, Bianet) y en código de Debian, lo que puede sesgar el estilo y los dominios cubiertos.
- Riesgo de alucinación: no se han publicado evaluaciones específicas; dado el tamaño y los benchmarks, el riesgo de generar código incorrecto o inventado es alto.
- Restricciones de licencia: los pesos usan CC BY-SA 4.0, que exige atribución y compartir igual; el código usa GPL-3.0-or-later. El uso comercial está permitido bajo estas condiciones, pero requiere cumplir con la cláusula share-alike.
- Advertencia del autor sobre el modelo base: el conjunto kod-v1 incluye 348 documentos traducidos de Bianet con licencia "Todos los derechos reservados" y 15.686 documentos de Resmî Gazete / legislación con estatus discutible bajo el artículo 31 de la FSEK turca; el SFT hereda un 20 % de repetición de ese conjunto. El autor prevé una versión limpia con el modelo base kod-v2.
- Medidas incompletas: no se midió la regresión en FIM ni el rendimiento en comandos en turco en esta ejecución.
- Es una versión de vista previa (önizleme) experimental; el autor no recomienda su uso fuera de contextos de investigación o demostración.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ooguz/ozgur-kod-235m-sft-onizleme
- Modelo base en Hugging Face: https://huggingface.co/ooguz/ozgur-kod-235m-onizleme
- Dataset de entrenamiento: https://huggingface.co/datasets/ooguz/ozgur-yz-veri
- Release de GitHub con los pesos base reproducidos: https://github.com/ooguz/ozgur-yz/releases/tag/kod-235m-sft-onizleme

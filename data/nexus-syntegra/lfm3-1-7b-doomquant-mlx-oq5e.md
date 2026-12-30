# nexus-syntegra/LFM3-1.7B-DoomQuant-MLX-oQ5e

## Resumen
LFM3-1.7B-DoomQuant-MLX-oQ5e es una versión cuantizada en formato MLX del modelo LFM3-1.7B de LiquidAI, preparada por el autor nexus-syntegra mediante su método propietario DoomQuant. El modelo base es un Transformer con 1.728.801.536 parámetros y una ventana de contexto de 262.144 tokens, orientado a generación de texto conversacional y multilingüe (16 idiomas).

La versión para descargar aplica una cuantización de 5,75 bits por parámetro de media (etiquetada como 6-bit) que reduce el peso de 3,46 GB a 1,24 GB, un 64 % menos de tamaño. Según la model card, el modelo predice el mismo siguiente token que el original el 96,3 % de las veces, con una puntuación de deriva (drift) de 8,87 frente a los 0 del original, medida sobre 279.459 tokens de validación.

Es relevante porque está pensada para ejecutarse cómodamente en equipos con Apple Silicon (M1 o superior) mediante mlx-lm o LM Studio, manteniendo el contexto completo de 262.144 tokens y la licencia original. Es una de cinco variantes de tamaño (oQ3e, oQ3.5e, oQ4e, oQ5e y oQ6e) publicadas por el mismo autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base LFM3-1.7B de LiquidAI) |
| Parametros totales | 1.728.801.536 |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | 5,75 bits por parametro promedio (etiqueta 6-bit); cuantizacion DoomQuant oQ5e |
| Idiomas soportados | en, ar, zh, fr, de, it, ja, ko, pt, es, vi, th, id, hi, ru, pl (16 idiomas) |
| Licencia | lfm1.0 (licencia del modelo base, tipificada como "other") |
| Formato de pesos | safetensors para MLX (libreria mlx); existen variantes GGUF y vLLM INT4 en otros repos |

## Arquitectura y entrenamiento
El modelo sigue la arquitectura del LFM3-1.7B original de LiquidAI: un Transformer denso de 1.728.801.536 parámetros con ventana de contexto de 262.144 tokens. Los detalles concretos de la arquitectura (número de capas, dimensión de hidden, tipo de atención, etc.) y del entrenamiento (número de tokens, composición del dataset, uso de RLHF/DPO) no están disponibles en la información proporcionada; la model card no los documenta.

En cuanto a la cuantización, el autor aplica su método DoomQuant: una cuantización específica por modelo y por runtime que prioriza calidad, después velocidad y después tamaño. El modelo se validó con mlx-lm 0.32.3.dev0+bd0c171 y se recomienda esa versión o una posterior, ya que versiones anteriores pueden no reconocer el modelo. Se indica que es un modelo MLX estándar que mlx-lm carga sin instalaciones adicionales.

## Capacidades
- Generación de texto conversacional en 16 idiomas (incluye español, inglés, árabe, chino, francés, alemán, italiano, japonés, coreano, portugués, vietnamita, tailandés, indonesio, hindi, ruso y polaco).
- Soporte de contexto muy largo (262.144 tokens) para conversaciones o documentos extensos.
- Ejecución local en Apple Silicon mediante mlx-lm y LM Studio.
- Servidor con API compatible con OpenAI (mlx_lm.server en el puerto 8080).
- Capacidades de razonamiento, código, matemáticas o tool calling: no disponibles o no documentadas en la información proporcionada.
- No se documentan capacidades de visión, audio ni modo thinking.

## Casos de uso
- Asistente conversacional local en Mac: ejecutar `mlx_lm.chat` sobre un equipo Apple Silicon permite mantener un chat privado sin enviar datos a la nube, con 262.144 tokens de contexto para conversaciones multi-turno.
- Procesamiento de documentos largos en local: el contexto de 262.144 tokens permite analizar contratos, informes o libros completos sin troceado agresivo.
- Atención al cliente en varios idiomas: el soporte de 16 idiomas permite atender usuarios en español, inglés, chino, árabe y otros sin modelos adicionales.
- Prototipado de agentes y aplicaciones LLM: el servidor compatible con OpenAI en localhost:8080 permite integrar el modelo en aplicaciones que ya consumen endpoints OpenAI.
- Experimentación e investigación: la reducción del 64 % del tamaño con un 96,3 % de coincidencia en el siguiente token lo hace adecuado para pruebas de investigación en hardware de consumo.
- Despliegue en Mac mini o portátiles Apple para aplicaciones internas de generación de texto con bajo consumo de memoria.
- Evaluación comparativa de cuantizaciones: sirve para comparar el equilibrio tamaño/calidad frente a las variantes oQ3e, oQ4e u oQ6e del mismo modelo.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta métricas internas de cuantización (coincidencia del siguiente token y drift) frente al modelo original y frente a 13 archivos MLX publicados:

| Metrica | oQ5e | Modelo original |
|---|---|---|
| Tamano de descarga | 1,24 GB | 3,46 GB |
| Coincidencia del siguiente token (de 100) | 96,3 | 100 |
| Drift | 8,87 | 0 |
| Bits por parametro (media) | 5,75 | 16 |
| Contexto (tokens) | 262.144 | 262.144 |

## Requisitos de hardware
- VRAM/URAM estimada: los pesos ocupan 1,24 GB en el formato oQ5e; a ello hay que sumar la memoria de activaciones y KV cache, que crece con la longitud de secuencia (no se dan cifras concretas en la información proporcionada).
- GPU: requiere un Mac con Apple Silicon (M1 o superior) para esta variante MLX. Para NVIDIA RTX 30 series o superiores existen variantes vLLM INT4 (W4A16 y W4A16-L) en repos separados del mismo autor.
- Consumo: no cabe esperar ejecución en GPUs consumer NVIDIA con este formato MLX; para esas plataformas debe usarse la variante GGUF o vLLM.
- Opciones de despliegue: mlx-lm (chat y server), LM Studio. Para otras plataformas, GGUF con llama.cpp, Ollama o LM Studio; vLLM con las variantes INT4.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tamano | Licencia | Notas |
|---|---|---|---|---|---|
| LFM3-1.7B-DoomQuant-MLX-oQ5e (este) | 1,728,801,536 | 262.144 | 1,24 GB | lfm1.0 | 96,3 % de coincidencia con el original; drift 8,87 |
| LFM3-1.7B-DoomQuant-MLX-oQ6e | 1,728,801,536 | 262.144 | 1,40 GB | lfm1.0 | 2,5 de cada 100 palabras cambiadas; drift 3,73 |
| LFM3-1.7B-DoomQuant-MLX-oQ4e | 1,728,801,536 | 262.144 | 1,08 GB | lfm1.0 | 6,0 de cada 100 palabras cambiadas; drift 23,5 |
| LFM3-1.7B (original) | 1,728,801,536 | 262.144 | 3,46 GB | lfm1.0 | Modelo de referencia, drift 0 |

No se dispone de datos de benchmarks frente a modelos de otras familias (Qwen, Llama, Gemma, etc.) en la información proporcionada.

## Limitaciones y advertencias
- Al ser una cuantización, introduce deriva: en oQ5e se cambian 3,7 de cada 100 palabras y el drift es de 8,87 frente a 0 del original; en tareas sensibles a la precisión esto puede acumular errores.
- Sesgos conocidos: no disponibles en la información proporcionada; al heredarse del modelo base, conviene evaluarlos en producción.
- Riesgo de alucinación: no cuantificado en la información disponible; aplica el riesgo habitual de los modelos generativos.
- Restricción de licencia: la licencia lfm1.0 es "other" y debe revisarse antes de uso comercial; la cuantización mantiene la misma licencia que el original.
- Compatibilidad: requiere mlx-lm 0.32.3.dev0+bd0c171 o posterior; versiones anteriores pueden no reconocer el modelo.
- Plataforma: esta variante MLX solo se ejecuta en Apple Silicon; para otras plataformas deben usarse las variantes GGUF o vLLM del autor.
- Los nombres oQ5e, oQ4e, etc. solo indican tamaño; estas versiones se generaron con DoomQuant, no con la herramienta oQ estándar.
- Uso en producción: el repositorio tiene 0 descargas y 1 like en el momento de la consulta; el recuento de parámetros es "sin verificar" según la información del Hub.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/nexus-syntegra/LFM3-1.7B-DoomQuant-MLX-oQ5e
- Modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B
- Variante oQ3e: https://huggingface.co/nexus-syntegra/LFM3-1.7B-DoomQuant-MLX-oQ3e
- Variante oQ3.5e: https://huggingface.co/nexus-syntegra/LFM3-1.7B-DoomQuant-MLX-oQ3.5e
- Variante oQ4e: https://huggingface.co/nexus-syntegra/LFM3-1.7B-DoomQuant-MLX-oQ4e
- Variante oQ6e: https://huggingface.co/nexus-syntegra/LFM3-1.7B-DoomQuant-MLX-oQ6e
- Variante GGUF: https://huggingface.co/nexus-syntegra/LFM3-1.7B-DoomQuant-GGUF
- Variante vLLM INT4 (W4A16): https://huggingface.co/nexus-syntegra/LFM3-1.7B-DoomQuant-W4A16
- Variante vLLM INT4 large (W4A16-L): https://huggingface.co/nexus-syntegra/LFM3-1.7B-DoomQuant-W4A16-L

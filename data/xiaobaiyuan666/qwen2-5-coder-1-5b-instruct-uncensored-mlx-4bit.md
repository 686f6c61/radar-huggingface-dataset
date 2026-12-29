# xiaobaiyuan666/Qwen2.5-Coder-1.5B-Instruct-Uncensored-MLX-4bit

## Resumen

Qwen2.5-Coder-1.5B-Instruct-Uncensored-MLX-4bit es una conversión y modificación comunitaria del modelo Qwen2.5-Coder-1.5B-Instruct de Alibaba Qwen, publicada por el usuario xiaobaiyuan666 bajo la serie XBY. Se distribuye en formato MLX cuantizado a 4 bits, pensado para ejecución local en Apple Silicon (macOS), y añade a los pesos del modelo base una modificación de sus pesos de lenguaje etiquetada como "uncensored", orientada a reducir los rechazos ante determinadas peticiones.

El modelo deriva de mlx-community/Qwen2.5-Coder-1.5B-Instruct-4bit, que a su vez convierte el checkpoint original de Qwen. Tiene aproximadamente 1.500 millones de parámetros, arquitectura transformer tipo Qwen2 y está especializado en generación de código y tareas conversacionales. Su relevancia práctica radica en que permite ejecutar un modelo de programación en Mac con chip Apple Silicon sin GPU dedicada, con rendimiento reportado de 340,08 tokens/s y 15,5 ms hasta el primer token en un Apple M5 Max de 128 GiB.

El repositorio ocupa 0,9 GB e incluye los pesos en safetensors junto a un informe de benchmarks de programación propio. No se proporcionan datos sobre idiomas soportados ni sobre el proceso exacto de modificación de los pesos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Qwen2 (derivada de Qwen2.5-Coder-1.5B-Instruct) |
| Parametros totales | ~1.500 millones (según el nombre del modelo; recuento sin verificar) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada |
| Tipos de cuantizacion | 4-bit (formato MLX) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX); tamaño del repo 0,9 GB |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen2.5-Coder-1.5B-Instruct: un transformer de tipo Qwen2 con decodificación autorregresiva, destinado a generación de texto y código. Este repositorio no entrena un modelo nuevo: parte del checkpoint MLX ya cuantizado a 4 bits (`mlx-community/Qwen2.5-Coder-1.5B-Instruct-4bit`) y aplica una modificación de los pesos de lenguaje que el autor describe como "uncensored". La model card no detalla el procedimiento, los datos empleados ni si hubo ajuste fino, DPO, abliteración o cualquier otra técnica.

La conversión original a MLX realizada por mlx-community mantiene los pesos y el tokenizador del modelo base, y XBY declara que su actualización es únicamente de benchmark: "los pesos y el tokenizador previamente publicados no han cambiado". El modelo se ha probado con MLX-LM 0.32.3.dev8 y oMLX 0.8.6rc2. No se dispone de información sobre número de tokens de entrenamiento, composición del dataset ni métodos de alineación.

## Capacidades

- Generación de texto conversacional en formato chat mediante la plantilla de chat del tokenizador.
- Generación y reparación de código Python; el autor aporta una evaluación propia (ver benchmarks).
- Resolución de tareas de funciones bilingües (inglés/chino) en las pruebas publicadas.
- Compatibilidad con la flag `enable_thinking=False` en la plantilla de chat; el modelo base Qwen2.5-Coder-Instruct admite modo de razonamiento, pero la model card no documenta su comportamiento en este checkpoint modificado.
- Ejecución local en Apple Silicon mediante MLX.
- Capacidad de reducción de rechazos (etiqueta "uncensored"), aunque el propio autor advierte que las banderas de rechazo en muestras pequeñas no garantizan respuesta a todas las peticiones.
- Tool calling y function calling: no documentado en la información disponible para este repositorio.
- Capacidades de agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingües radicales más allá de inglés y chino en las pruebas: no documentado.
- Visión y audio: no soportado (modelo exclusivamente de texto).

## Casos de uso

- Asistente de programación local en Mac: integrar el modelo con `mlx_lm` en un editor o CLI para autocompletar y explicar código sin conexión, aprovechando el bajo consumo de memoria del formato 4-bit y la latencia de 15,5 ms hasta el primer token medida en Apple M5 Max.
- Reparación y refactorización de funciones Python: usar el modelo en pipelines de diagnóstico para corregir errores de sintaxis o de firma, siempre complementado con pruebas automatizadas, dado que el benchmark propio reporta 4/12 en funciones bilingües y 0/9 en reparaciones estrictas.
- Generación de funciones cortas en inglés y chino: redactar utilidades, expresiones regulares, consultas SQL o scripts de automatización en entornos personales o de prototipado rápido.
- Chat de soporte técnico interno: gestionar conversaciones multi-turno mediante la plantilla de chat y una ventana de contexto limitada por el modelo base (valor no publicado); adecuado para consultas que no requieren contexto muy largo.
- Experimentación en investigación sobre alineación y censura: evaluar cómo afecta la modificación "uncensored" a los comportamientos de rechazo y a las tasas de error en tareas de programación comparando con el checkpoint base.
- Prototipado educativo de LLM en Apple Silicon: ejecutar el modelo en aulas o portátiles con chip M-series para ilustrar la cuantización 4-bit, la carga con MLX y el uso de plantillas de chat.
- Generación de tests y documentación a partir de fragmentos de código: el modelo puede producir docstrings y casos de prueba en tareas sencillas, con revisión humana obligatoria dada la tasa de acierto reportada.
- Evaluación comparativa de cuantización: usar el repositorio como punto de referencia para estudiar el impacto de la cuantización 4-bit frente a pesos originales en tareas de código.

## Benchmarks y rendimiento

El autor publica resultados propios en el informe `benchmarks/README.md`, con un único grupo de pesos y una única columna de puntuación (Mac, batch 1). No se incluyen comparativas con otros modelos.

| Metrica (Mac, batch 1) | XBY |
|---|---:|
| Reparaciones Python estrictas / 9 | 0 |
| Las mismas reparaciones con recordatorio de firma / 9 | 0 |
| Funciones bilingües nuevas / 12 | 4 |
| Respuestas exactas adicionales / 12 | 9 |
| Claude tokens/s (fin a fin) | 340,08 |
| Primer token (ms) | 15,5 |

Nota del autor: la puntuación estricta exige que la firma, el formato de salida y todos los casos de prueba se cumplan simultáneamente; 0/9 no implica que el modelo no sepa programar. El rendimiento de 340,08 tokens/s y 15,5 ms se ha medido en un Apple M5 Max de 128 GiB, mediana de tres ejecuciones en caliente. No hay datos de MMLU, HumanEval, GSM8K ni otros benchmarks estándar en la información disponible.

## Requisitos de hardware

- VRAM/unificated memory estimada: el repo ocupa 0,9 GB en el disco en cuantización 4-bit; la memoria en ejecución será del orden de 1-2 GB incluyendo caché KV y overhead de MLX, aunque no se detalla en la model card.
- GPU recomendadas: el requisito principal es Apple Silicon (M1/M2/M3/M4/M5) con MLX; el autor ha medido en Apple M5 Max de 128 GiB.
- Cabe en GPU consumer: sí, en cualquier Mac con chip de la serie M; en GPUs NVIDIA/AMD no es compatible de forma nativa con MLX, aunque el modelo base Qwen2.5-Coder-1.5B-Instruct sí puede ejecutarse con llama.cpp o vLLM en cuantizaciones GGUF/AWQ.
- Opciones de despliegue: MLX-LM (`mlx_lm.load`/`generate`), oMLX 0.8.6rc2; para el modelo base no modificado, llama.cpp, Ollama, vLLM y TGI son compatibles en otras cuantizaciones (no verificadas para este repositorio concreto).
- Latencia y throughput: 15,5 ms al primer token y 340,08 tokens/s fin a fin en Apple M5 Max de 128 GiB con batch 1, según el autor.

## Comparativa con modelos similares

| Modelo | Parametros | Cuantizacion | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| xiaobaiyuan666/Qwen2.5-Coder-1.5B-Instruct-Uncensored-MLX-4bit (este) | ~1.500 M (sin verificar) | 4-bit MLX | No disponible | Apache 2.0 | Hugging Face, MLX |
| mlx-community/Qwen2.5-Coder-1.5B-Instruct-4bit | ~1.500 M | 4-bit MLX | Lo del modelo base Qwen2.5-Coder-1.5B-Instruct (no disponible aquí) | Apache 2.0 | Hugging Face, MLX |
| Qwen/Qwen2.5-Coder-1.5B-Instruct | ~1.500 M | BF16/FP16 | 32.768 tokens (según documentación pública de Qwen, no verificada en este repositorio) | Apache 2.0 | Hugging Face, vLLM, llama.cpp |
| Qwen2.5-Coder-7B-Instruct | ~7.600 M | BF16/FP16/GGUF | Contexto mayor al del 1.5B (valor no disponible en esta ficha) | Apache 2.0 | Hugging Face |

La diferencia principal de este repositorio frente a los dos primeros es la modificación "uncensored" y la publicación de su propio informe de benchmarks; frente al modelo original de Qwen, la cuantización 4-bit reduce precisamente el tamaño (0,9 GB) a costa de precisión. No hay datos comparativos de rendimiento entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- La modificación "uncensored" procede de un autor comunitario y no documenta técnica ni datos; su efecto sobre la seguridad, la calidad del código y los sesgos no está medido más allá de los benchmarks del propio autor.
- El autor advierte que la etiqueta "uncensored" es el nombre de la serie y que el modelo aún puede rechazar peticiones concretas; no debe asumirse ausencia total de filtros.
- Riesgo de alucinación alto en código y referencias de API, como en cualquier modelo de 1.5B cuantizado a 4 bits; los benchmarks propios muestran 0/9 en reparaciones estrictas y 4/12 en funciones bilingües, lo que exige verificación con tests.
- La cuantización 4-bit introduce pérdida de precisión respecto al checkpoint BF16 original; no se han publicado comparativas cuantitativas de esa degradación.
- No se especifica la longitud de contexto real del checkpoint modificado; la ventana del modelo base Qwen2.5-Coder-1.5B-Instruct no se ha verificado en este repositorio y no debe asumirse sin consulta directa.
- Idiomas soportados no documentados; las pruebas del autor son en inglés y chino.
- Licencia Apache 2.0 heredada del modelo base, que permite uso comercial; sin embargo, el cumplimiento de la licencia en el modelo modificado depende de la legislación aplicable y de las condiciones del modelo original de Qwen, que el autor declara respetar.
- El modelo está orientado a MLX y Apple Silicon; no se garantiza su carga en otros runtimes sin reconversión.
- No hay información sobre uso de tool calling, agentes ni modo thinking en este checkpoint modificado.
- El repositorio es muy reciente (creado el 2026-12-28) y tiene 0 descargas y 0 likes en el momento de la consulta; no existe validación comunitaria de terceros.

## Enlaces

- Hugging Face: https://huggingface.co/xiaobaiyuan666/Qwen2.5-Coder-1.5B-Instruct-Uncensored-MLX-4bit
- Revisión fijada de los pesos publicados: https://huggingface.co/xiaobaiyuan666/Qwen2.5-Coder-1.5B-Instruct-Uncensored-MLX-4bit/tree/59862db3b0adfc1b58d5462ab5d8a57e79cee609
- Modelo base MLX: https://huggingface.co/mlx-community/Qwen2.5-Coder-1.5B-Instruct-4bit
- Revisión fijada del checkpoint base: https://huggingface.co/mlx-community/Qwen2.5-Coder-1.5B-Instruct-4bit/tree/b3252a2f97102b1fb1571fec2c9b27219a8536be
- Informe de benchmarks: benchmarks/README.md (dentro del repositorio)
- Resultados por ítem: benchmarks/results.json (dentro del repositorio)
- Registro de cambios: CHANGES.md (dentro del repositorio)
- Checksums: SHA256SUMS (dentro del repositorio)
- Licencia: LICENSE (dentro del repositorio)

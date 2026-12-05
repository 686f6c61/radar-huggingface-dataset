# netprojects/Qwen-Concept-27B-MLX-4bit

## Resumen

Qwen Concept 27B es una variante del modelo Qwen3.8-27B en la que Concept Country ha modificado nueve proyecciones MLP del modelo base para que alcance sus respuestas con menos razonamiento explícito. La edición se documenta en un artículo sobre programación en el espacio de pesos y se materializa en el fichero `EDIT_SPEC.json` que acompaña al modelo. El resultado es un modelo vision-language de 27.356 millones de parámetros que mantiene las capacidades del original pero reduce de forma medible los tokens de pensamiento.

La ficha que nos ocupa es la conversión a MLX en 4 bits publicada por NetProjects (Internet Projects Ltd), no afiliada a Concept Country ni a Alibaba Cloud. La cuantización es afín con grupo 64 aplicada al modelo de lenguaje, mientras que la torre de visión se conserva en bf16. El repositorio ocupa 16,1 GB y se ejecuta tanto en `mlx-lm` (texto) como en `mlx-vlm` (texto e imágenes) sobre Apple Silicon.

El interés de esta build reside en su relación entre tamaño y fidelidad: conserva el mismo siguiente token que la versión bf16 en el 95,3% de los casos medidos, lo que la convierte en la opción más ligera de la familia publicada por NetProjects. El autor advierte de que existe una build posterior (LayerFit) que la sustituye para instalaciones nuevas, aunque esta sigue disponible para configuraciones ya existentes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer vision-language (Qwen3.8-27B con nueve MLP down-projections editadas) |
| Parametros totales | 27.356.728.560 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit afín con grupo 64 (modelo de lenguaje); bf16 en la torre de visión |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.8-27B, un transformer denso con torre de visión que procesa entradas image-text-to-text. La intervención de Concept Country no reentrena el modelo: edita directamente los pesos de nueve proyecciones `mlp.down_proj` correspondientes a las capas 32, 34, 36, 38, 40, 42, 44, 46 y 48. La verificación tensor a tensor confirma que 842 de las 851 tensores del modelo de lenguaje son idénticos al original y que los nueve restantes difieren entre un 0,4% y un 0,6% en norma, en línea con lo declarado en `EDIT_SPEC.json`.

La conversión a MLX aplica cuantización afín de 4 bits con tamaño de grupo 64 al modelo de lenguaje, mientras que la torre de visión permanece en bf16. Los 33 ficheros del repositorio bf16 de origen coinciden con su `SHA256SUMS`, lo que da trazabilidad sobre el material de partida. No se documentan en la información disponible detalles sobre el dataset de entrenamiento original, el número de tokens ni si hubo fases de RLHF o DPO; esos datos corresponden al modelo base Qwen3.8-27B y no se reproducen aquí.

La innovación técnica destacable es la propia edición en el espacio de pesos: en lugar de destilar el razonamiento mediante entrenamiento, se ajustan quirúrgicamente un conjunto reducido de proyecciones para acortar la cadena de pensamiento sin reentrenar. El autor de la conversión verifica además que el efecto persiste tras la cuantización, comparando los builds de 4, 6 y 8 bits.

## Capacidades

- Generación de texto y razonamiento con modo de pensamiento (etiquetas think), incluyendo problemas de matemáticas de nivel alto.
- Comprensión de imágenes y texto combinados (pipeline image-text-to-text) mediante `mlx-vlm`.
- Razonamiento multi-paso con cadenas de pensamiento más cortas que el modelo base, lo que reduce latencia y consumo de tokens.
- Ejecución local en Apple Silicon mediante `mlx-lm` y `mlx-vlm`.
- Servido con API compatible con OpenAI a través de `mlx_lm.server` y `mlx_vlm.server`.
- Integración con LM Studio según las etiquetas del repositorio.
- Capacidades multilingües: no disponible en la información proporcionada.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.

## Casos de uso

- Razonamiento matemático local en portátil Apple Silicon: con 16,1 GB y cuantización 4-bit, el modelo cabe en equipos con 32 GB o más de memoria unificada y resuelve problemas MATH-500 nivel 5 en unos 12 minutos para 40 problemas, según las mediciones del autor.
- Asistente de análisis de imágenes en escritorio: la torre de visión en bf16 permite describir fotografías y escenas desde `mlx-vlm` sin depender de servicios en la nube.
- Prototipado de agentes con API compatible con OpenAI: `mlx_lm.server` expone el modelo con el esquema de OpenAI, lo que facilita integrarlo en frameworks de agentes existentes sin adaptadores.
- Evaluación de técnicas de edición de pesos: el repositorio incluye `EDIT_SPEC.json` y verificación tensor a tensor, lo que lo hace útil como caso de estudio reproducible de programación en el espacio de pesos.
- Sustitución de Qwen3.8-27B en flujos con presupuesto de tokens ajustado: la reducción del 31% en tokens de pensamiento medios (1.202 frente a 1.746) y el aumento de problemas que terminan dentro del límite (83% frente a 58%) lo hacen adecuado cuando el cap de generación es restrictivo.
- Despliegue en LM Studio para pruebas de concepto: la etiqueta `lm-studio` indica compatibilidad con ese entorno, útil para demos sin escribir código.
- Inferencia por lotes en MacBook Pro M5 Max con 128 GB: el autor reporta ejecuciones completas de 40 problemas en 12 minutos, lo que permite usar el modelo en tareas de evaluación offline.

## Benchmarks y rendimiento

Datos publicados por el autor de la conversión, sobre MATH-500 nivel 5, decodificación greedy, 40 problemas y cap de 3.072 tokens, en MacBook Pro M5 Max (128 GB), 10 de noviembre de 2026, comparando ambos modelos en 4 bits:

| Métrica | Qwen3.8-27B 4-bit | Qwen Concept 27B 4-bit |
|---|---|---|
| Tokens de pensamiento, media | 1.746 | 1.202 (31% menos) |
| Tokens de pensamiento, mediana | 1.477 | 673 |
| Termina el pensamiento dentro del cap | 58% | 83% |
| Respuesta final correcta | 55% | 73% |
| Tiempo de la ejecución | 19 min | 12 min |

En los primeros 16 problemas con cap de 2.048 tokens, los tokens de pensamiento medios fueron 1.178 para Qwen3.8-27B 4-bit, 876 para Concept 4-bit, 801 para Concept 6-bit y 909 para Concept 8-bit. Concept Country reporta entre un 27% y un 54% menos de tokens de pensamiento en sus propios benchmarks a Q8.

Fidelidad respecto a bf16 (mismo siguiente token en 12 prompts, 96 tokens forzados por prompt, con pensamiento activado y desactivado):

| Build | Tamano | Mismo siguiente token que bf16 |
|---|---|---|
| 6-bit (recomendada) | 22,8 GB | 98,6% |
| 8-bit | 29,5 GB | 99,0% |
| 4-bit (esta ficha) | 16,1 GB | 95,3% |
| bf16 | 54,7 GB | referencia |

No se han publicado resultados de MMLU, HumanEval ni GSM8K en la información disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 16,1 GB de pesos en 4-bit; se recomienda al menos 24-32 GB de memoria unificada para dejar margen al contexto y a la torre de visión en bf16.
- Hardware objetivo: Apple Silicon. El autor reporta pruebas en MacBook Pro M5 Max con 128 GB.
- GPU NVIDIA: no disponible; esta build es específica de MLX y no se distribuye en GGUF ni en formato compatible con CUDA.
- Cabe en GPU de consumo Apple: sí, en equipos con memoria unificada suficiente (M-series con 32 GB o más como referencia práctica).
- Opciones de despliegue: `mlx-lm` (texto), `mlx-vlm` (texto e imágenes), `mlx_lm.server` y `mlx_vlm.server` con API compatible con OpenAI, y LM Studio.
- Versiones probadas: mlx 0.32.4, mlx-lm 0.32.2, mlx-vlm 0.7.11.
- Latencia y throughput: 12 minutos para 40 problemas MATH-500 nivel 5 con cap de 3.072 tokens en M5 Max de 128 GB; no se reportan tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen Concept 27B MLX 4-bit (esta ficha) | 27,36 B | no disponible | 4-bit afín grupo 64 | Apache-2.0 | Hugging Face, MLX |
| Qwen Concept 27B MLX 6-bit | 27,36 B | no disponible | 6-bit | Apache-2.0 | Hugging Face, MLX, 22,8 GB |
| Qwen Concept 27B MLX bf16 | 27,36 B | no disponible | bf16 | Apache-2.0 | Hugging Face, MLX, 54,7 GB |
| Qwen3.8-27B 4-bit (mlx-community) | 27 B (aprox.) | no disponible | 4-bit | Apache-2.0 | Hugging Face, MLX |

La comparación relevante es con el propio Qwen3.8-27B en 4 bits: misma arquitectura y licencia, pero el Concept reduce tokens de pensamiento y mejora la tasa de finalización dentro del cap. Frente a las builds 6-bit y 8-bit del mismo modelo, esta 4-bit es la más pequeña pero también la de menor fidelidad respecto a bf16 (95,3% frente a 98,6% y 99,0%). El autor señala además una build posterior, LayerFit, que sustituye a esta para instalaciones nuevas.

## Limitaciones y advertencias

- Esta build está marcada como sustituida por el propio autor: existe una versión posterior (LayerFit) recomendada para instalaciones nuevas; esta se mantiene solo por compatibilidad.
- La fidelidad respecto a bf16 es del 95,3%, la más baja de la familia; para tareas sensibles a la precisión conviene valorar la build de 6 u 8 bits.
- El modelo es específico de MLX y Apple Silicon: no hay pesos GGUF ni compatibilidad con CUDA, vLLM o TGI en la información disponible.
- La licencia Apache-2.0 permite uso comercial, pero el autor de la conversión no está afiliado a Concept Country ni a Alibaba Cloud; conviene revisar el `NOTICE` para el reconocimiento de autoría.
- La edición de pesos afecta a nueve proyecciones MLP; aunque la verificación es rigurosa, no se documentan evaluaciones amplias de regresión en tareas distintas de matemáticas.
- No se dispone de datos sobre sesgos, riesgo de alucinación, cobertura idiomática ni comportamiento en tool calling para esta build concreta.
- Los benchmarks publicados son del autor de la conversión, con 40 problemas y un único equipo; deben tomarse como indicativos y no como una evaluación independiente.
- El modo de pensamiento recomienda temperatura 1.0, top-p 0.95 y top-k 20 según la model card de Qwen3.8; desviarse de estos parámetros puede alterar la ventaja de tokens observada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/netprojects/Qwen-Concept-27B-MLX-4bit
- Modelo base: https://huggingface.co/ConceptCountry/qwen-concept-27b
- Build 6-bit recomendada: https://huggingface.co/netprojects/Qwen-Concept-27B-MLX-6bit
- Build 8-bit: https://huggingface.co/netprojects/Qwen-Concept-27B-MLX-8bit
- Build bf16: https://huggingface.co/netprojects/Qwen-Concept-27B-MLX-bf16
- Build posterior LayerFit: https://huggingface.co/netprojects/Qwen-Concept-27B-LayerFit-MLX-4bit
- Modelo de referencia Qwen3.8-27B 4-bit: https://huggingface.co/mlx-community/Qwen3.8-27B-4bit
- Artículo sobre programación en el espacio de pesos: https://concept.country/research/weight-space-programming
- NetProjects: https://netprojects.com

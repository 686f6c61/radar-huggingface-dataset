# tensorwire/Spark-X2.5-4B-int5k32

## Resumen

Spark-X2.5-4B-int5k32 es una cuantización a 5 bits del modelo XHToken/Spark-X2.5-4B realizada por Tensorwire. El modelo original, de 4B parámetros según su denominación, es un modelo de generación de texto orientado a conversación desarrollado por XHToken. Esta versión no es un archivo GGUF ni un checkpoint estándar cargable por transformers o vLLM: es un formato propio del motor Tensorwire, con los pesos distribuidos en 36 archivos safetensors (uno por capa) más un archivo skeleton para embeddings y cabecera de salida.

La relevancia de esta ficha radica en que documenta un formato de cuantización experimental con estructura de bloques tipo Q5_K (grupos de 256 pesos divididos en bloques de 32, con escala y mínimo de 6 bits y factores FP16 por grupo), que reduce el espacio de almacenamiento a 3.82 GB. Sin embargo, la ausencia de datos de benchmarks, idiomas y detalles de arquitectura en la información disponible limita seriamente su evaluación como candidato de producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (transformer, según el modelo base Spark-X2.5-4B; no se detalla en la información proporcionada) |
| Parámetros totales | 4B (según denominación del modelo; recuento no verificado) |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | int5k32: 5 bits por peso con bloques de 32, escala y mínimo de 6 bits, factores FP16 por grupo de 256 (5.5 bits/peso efectivos); embedding y normas en FP16 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors con layout propio (36 archivos L00000-L00035 + skeleton.safetensors), requiere el motor Tensorwire |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura del modelo base XHToken/Spark-X2.5-4B más allá de que es un modelo de generación de texto y conversación de 4B parámetros. El checkpoint contiene 36 capas (archivos L00000 a L00035), lo que indica un transformer de 36 capas, aunque no se especifica tipo de atención, dimensiones ocultas ni tamaño de vocabulario.

La cuantización aplica int5k32 a las capas lineales y a la cabecera de salida, dejando el embedding y las normas en FP16. La estructura de bloques replica el esquema de Q5_K de llama.cpp, pero con orden de bytes propio. Tensorwire también modificó el layout: separó la matriz conjunta `q_k_v_proj` en `q_proj`, `k_proj` y `v_proj`, renombró `out_proj` a `o_proj` y `model.embedding` a `model.embed_tokens`, y desacopló el embedding y la cabecera de salida en dos tensores. Los valores BF16 de los tensores FP16 se truncaron a FP16, lo que puede perder bits en valores muy pequeños.

## Capacidades

- Generación de texto conversacional y multiconsulta según el pipeline declarado (text-generation, conversational).
- Compatibilidad con chat template (`chat_template.jinja` incluido sin modificar).
- Capacidades de razonamiento, código, matemáticas o tool calling: no documentadas en la información disponible.
- Soporte multilingüe: no disponible.
- Modo de razonamiento o thinking mode: no disponible.
- Vision o audio: no disponible.

## Casos de uso

- Prototipado de inferencia en el motor Tensorwire: este formato solo es cargable por Tensorwire, por lo que su uso práctico inmediato es experimentar con la cuantización int5k32 y validar la calidad frente al original en un pipeline de ese motor.
- Evaluación de compresión de pesos: útil para estudiar el impacto de 5 bits con bloques de 32 en modelos de 4B, comparando perplejidad y calidad de respuestas con el checkpoint original en BF16/FP16.
- Despliegue conversacional de baja huella de memoria: el conjunto ocupa 3.82 GB, lo que permite alojar el modelo en equipos con poca VRAM o RAM para experimentación con el motor adecuado.
- Integración en entornos de archivo o distribución offline: la división por capas y el `MANIFEST.md5` facilitan distribución y verificación de integridad en entornos sin acceso continuo a internet.
- Investigación sobre formatos de cuantización: la documentación del bloque int5k32 (escala y mínimo de 6 bits más factores FP16 por grupo) sirve como referencia para implementar decodificadores propios.
- Rama de desarrollo con un modelo base reemplazable: el chat template y los tokens especiales se conservan del original, así que un equipo que ya use Spark-X2.5-4B puede probar esta variante como sustituto en el mismo pipeline de motor Tensorwire.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente que las puntuaciones del modelo original corresponden a los pesos originales en el software del autor original, no a esta cuantización.

## Requisitos de hardware

- Tamaño en disco: 3.82 GB totales (2.83 GB en tensores int5k32 y 0.67 GB en FP16).
- VRAM estimada para inferencia: no disponible en la información (se requiere el motor Tensorwire, cuyos requisitos de memoria no constan).
- GPUs recomendadas: no disponible.
- Inclusión en GPU de consumo: por tamaño de pesos (≈3.8 GB) sería compatible en principio con GPUs de 8 GB o más, pero no hay datos del motor ni de activaciones para confirmarlo.
- Opciones de despliegue: exclusivamente el motor Tensorwire; no es cargable por vLLM, llama.cpp ni transformers. Para esos motores debe usarse XHToken/Spark-X2.5-4B.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Spark-X2.5-4B-int5k32 (este) | 4B (no verificado) | no disponible | safetensors int5k32, motor Tensorwire | Apache-2.0 | Cuantización de 3.82 GB, sin benchmarks |
| XHToken/Spark-X2.5-4B | 4B | no disponible | safetensors original (BF16/FP16) | Apache-2.0 | Modelo base; cargable en transformers y vLLM |
| Otros modelos de 4B de la misma categoría | no disponible | no disponible | no disponible | no disponible | Sin datos en la información proporcionada |

## Limitaciones y advertencias

- Los pesos a 5 bits se aproximan a los originales pero no son iguales; las respuestas pueden diferir del modelo base.
- El truncado de BF16 a FP16 en los tensores FP16 provoca pérdida de bits en valores muy pequeños.
- No es compatible con transformers ni con vLLM; usarlo fuera de Tensorwire no es posible sin reconvertir o acudir al original.
- No hay benchmarks ni datos de idiomas; no se puede garantizar calidad en castellano ni en tareas concretas.
- Licencia Apache-2.0, igual que el original; `LICENSE` es el archivo del autor original, y Tensorwire declara que XHToken no ha revisado esta versión.
- El recuento de parámetros de 4B procede del nombre del modelo y no está verificado.
- Riesgo de alucinación y sesgos: no documentados para esta versión; aplican los que declare la model card del modelo base.

## Enlaces

- Hugging Face (esta versión): https://huggingface.co/tensorwire/Spark-X2.5-4B-int5k32
- Modelo base: https://huggingface.co/XHToken/Spark-X2.5-4B
- Revisión del modelo base citada en la model card: `0bcb35678590218655dff3765b9e61c83b35e9c4`

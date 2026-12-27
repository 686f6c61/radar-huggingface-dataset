# siddhantrattu/Nullis-Apex-Geo-135M

## Resumen

Nullis-Apex-Geo-135M es un modelo de lenguaje de 133 millones de parámetros entrenado desde cero por el desarrollador siddhantrattu, especializado en ciencias ambientales, estándares geoespaciales (EPSG/UTM, CF-1.8, Darwin Core, GDAL) y RAG estrictamente fundamentado sobre documentos. Se publica en formato ONNX INT8 de 202,9 MB para funcionar como coprocesador en CPU sin consumo de VRAM, diseñado como componente de la suite de escritorio Nullis, un sistema de RAG local-first.

Aunque su escala es pequeña, el autor reporta que supera a SmolLM2-135M (entrenado con 2 billones de tokens, 200 veces más datos de preentrenamiento) en el conjunto Nullis-GeoEval v2, con una tasa de acierto global del 25,6 % frente al 14,8 %. La propuesta de valor es un modelo de dominio con contexto de 2.048 tokens, licencia Apache 2.0 y despliegue en dispositivos de borde para consultas geoespaciales y tareas de recuperación aumentada con abstención honesta.

Es relevante ahora por la tendencia a modelos pequeños especializados y ejecutables en CPU (edge AI), que compiten con modelos generalistas de tamaño similar mediante datos y tokenizador adaptados al dominio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso con GQA (9 cabezas de consulta / 3 de clave-valor, head_dim 64), Layerwise QK-Norm, Canon-ABCD (conv causal depthwise de profundidad k=4), G1 attention output gating, XSA (Exclusive Self-Attention), RoPE parcial 1/4 (theta 10.000), SwiGLU (d_ff 1.536) |
| Parametros totales | 132.991.840 (133,0 M); 114.117.472 no de embedding (85,8 %); 18.874.368 de embeddings atados (14,2 %) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 2.048 tokens (entrenamiento); 250 elementos en evaluacion |
| Tipos de cuantizacion | INT8 ONNX (202,9 MB); no disponible si hay otras cuantizaciones publicadas |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (librería onnxruntime); checkpoint base_10b.pt mencionado en la model card |

Profundidad x anchura: 32 capas x 576 de dimensión oculta. Vocabulario de 32.768 tokens (tokenizador Geo-32K BPE). Tamano del repositorio: 4,9 GB.

## Arquitectura y entrenamiento

El modelo emplea un transformer denso con 32 capas y dimensión oculta 576, atención con agrupación de consultas (GQA) de 9 cabezas de consulta y 3 cabezas de clave-valor, Layerwise QK-Norm, convolución causal depthwise Canon-ABCD (k=4), puerta G1 en la salida de atención, Exclusive Self-Attention (XSA) y RoPE parcial de 1/4 con theta 10.000. SwiGLU en la capa feedforward. Los embeddings están atados y representa el 14,2 % de los parámetros.

El preentrenamiento se realizó desde cero durante 10.000 millones de tokens (etapa 1, base_10b.pt, paso 76.294) con los optimizadores SplitQKVMuon y CautiousAdamW. Después se aplicó un ajuste fino supervisado (SFT) solo en las respuestas del asistente (SFT v2.0, val_loss 0,9429, weight_decay 0,0). Datos de entrenamiento declarados: el conjunto siddhantrattu/nullis-apex-geo-15b y HuggingFaceTB/smol-smoltalk. El tokenizador Geo-32K adaptado al dominio reduce aproximadamente un 24,3 % los tokens en tareas geoespaciales y de CLI, lo que permite más cómputo no de embedding (114,1 M) que Gemma-3-270M (100,3 M) o SmolLM2-135M (106,7 M). No se menciona RLHF ni DPO.

## Capacidades

- Generación de texto especializada en estándares geoespaciales: EPSG/UTM, CF-1.8, Darwin Core (dwc:*), comandos GDAL/OGR.
- RAG fundamentado con abstención en niveles L1-L5: responde con evidencia suficiente (L1) y rechaza contexto irrelevante (L3) o entidades/métricas ausentes (L4).
- Reescritura de consultas en segundo plano y búsquedas instantáneas en CPU como coprocesador de la suite Nullis.
- SQL espacial en DuckDB Spatial (ejecución en memoria) y fragmentos de Python GIS (validación con ast.parse), con rendimiento muy bajo.
- Razonamiento numérico básico (matemáticas de umbral y unidades) limitado.
- Generación de código Python y comandos CLI en ámbitos geoespaciales, con aceptación baja.
- Formato de conversación de asistente y respuestas concisas, con baja tasa de bucles de repetición.
- Capacidades multilingües: solo inglés.
- Capacidad especial: escalado a Nullis-Geo-4B en formato GGUF para tareas intensivas de Python/SQL y síntesis de múltiples documentos.

## Casos de uso

- Asistente de consultas geoespaciales en escritorio sin acceso a red: el modelo funciona como coprocesador CPU (0 VRAM) para resolver dudas sobre EPSG/UTM y CF-1.8 dentro de Nullis, con 2.048 tokens de contexto.
- RAG local con abstención: en la suite Nullis, responde solo si el contexto recuperado es suficiente y se niega en L3/L4 (95,8 % de abstención en L3/L4 combinados), evitando respuestas inventadas en entornos de producción sensibles.
- Reescritura de consultas en segundo plano: convierte preguntas de usuarios en términos de búsqueda para recall posterior, aprovechando la baja latencia en CPU.
- Generación de comandos de línea de comandos GDAL/OGR: ayuda a redactar invocaciones para conversión y procesamiento de raster/vector, con validación manual porque solo acierta el 37,5 % (3/8) en este subconjunto.
- Extracción de campos Darwin Core: generación de registros con prefijos dwc:* (100 % en el subconjunto de 5 elementos) para flujos de datos de biodiversidad.
- Fragmentos de Python GIS mínimos: sugerencias para leer geotensores/rasters con bibliotecas como rasterio o geopandas, validando la salida con AST antes de ejecutar (15 % de acierto en 20 elementos).
- Preguntas remotamente sensibles y concisas: respuestas breves de teledetección con un 90 % de acierto en el subconjunto de 10 elementos y sin bucles de repetición, útil en interfaces de chat de baja latencia.
- Enrutado y escalado en pipelines híbridos: decide cuándo derivar consultas complejas a Nullis-Geo-4B para síntesis multi-documento, reduciendo costes con el modelo pequeño en CPU.

## Benchmarks y rendimiento

Evaluación determinista en Nullis-GeoEval v2 (n=250, temperatura 0,0, max_new_tokens 160) con ejecución SQL en DuckDB en memoria, comprobación ast.parse, tólerancia de citas y números, y pruebas McNemar exactas de dos colas. Datos declarados por el autor (no verificados):

| Bucket | Items | SmolLM2-135M (2T tokens) | Nullis-Apex-Geo-135M (10B tokens, INT8 ONNX) | Delta | McNemar p |
|---|---:|---:|---:|---:|---:|
| Global | 250 | 37/250 (14,8 %) | 64/250 (25,6 %) | +10,8 pp | 0,00073 |
| GIS estandares, CLI y codigo | 50 | 6/50 (12,0 %) | 16/50 (32,0 %) | +20,0 pp | 0,00195 |
| Suficiencia de evidencia RAG (L1-L5) | 60 | 15/60 (25,0 %) | 27/60 (45,0 %) | +20,0 pp | 0,08843 |
| Formato y fluidez | 40 | 15/40 (37,5 %) | 19/40 (47,5 %) | +10,0 pp | 0,21875 |
| DuckDB Spatial SQL (Pass@1 ejec.) | 50 | 0/50 (0,0 %) | 1/50 (2,0 %) | +2,0 pp | 1,00000 |
| Matematicas de umbral y unidades | 50 | 1/50 (2,0 %) | 1/50 (2,0 %) | 0,0 pp | 1,00000 |

Subconjuntos destacados:

| Capacidad | SmolLM2-135M | Nullis-Apex-Geo-135M |
|---|---:|---:|
| Darwin Core (dwc:*) | 100 % (5/5) | 100 % (5/5) |
| Unidades canónicas CF-1.8 | 20 % (1/5) | 80 % (4/5) |
| Comandos GDAL/OGR | 0 % (0/8) | 37,5 % (3/8) |
| Fragmentos Python GIS (AST valido) | 0 % (0/20) | 15 % (3/20) |
| RAG fundamentado L1 completo | 0 % (0/12) | 33,3 % (4/12) |
| Rechazo contexto irrelevante L3 | 0 % (0/12) | 100 % (12/12) |
| Rechazo entidad/métrica ausente L4 | 0 % (0/12) | 91,7 % (11/12) |
| Preguntas remotamente sensibles concisas | 70 % (7/10, 1 bucle) | 90 % (9/10, 0 bucles) |
| Saludos concisos | 80 % (8/10) | 100 % (10/10) |

El autor indica que SmolLM2-135M copiaba literalmente el contexto en L2 (9/12) y L5 (6/12) y alucinaba en 24/24 de L3/L4. Nullis-Apex-Geo-135M alcanzó 23/24 (95,8 %) en abstención L3/L4 y 0 bucles de repetición en 250 indicaciones. L2 Parcial, L5 Conflicto, SQL, formateo de recuentos de viñetas y matemáticas mentales quedan como objetivos de la próxima versión SFT v2.1.

## Requisitos de hardware

- VRAM estimada: 0 VRAM en formato INT8 ONNX (202,9 MB) ejecutado en CPU con ONNX Runtime.
- GPU recomendadas: no requerida; el modelo es de despliegue en CPU. GPU: no disponible.
- Cabe en tarjetas consumer: sí, o directamente en CPU; el formato ONNX pesa ~203 MB.
- Opciones de despliegue: ONNX Runtime (librería declarada); no disponible si hay vLLM/llama.cpp/Ollama/TGI u otras opciones para este modelo.
- Latencia y throughput: no disponible de forma numérica; la model card describe "instant CPU lookups" y "background query rewriting", pero la sección de rendimiento CPU aparece truncada en la información disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Preentrenamiento | Rendimiento en Nullis-GeoEval v2 | Licencia | Disponibilidad |
|---|---:|---:|---:|---:|---|---|
| Nullis-Apex-Geo-135M | 133,0 M (114,1 M cuerpo) | 2.048 | 10B tokens | 25,6 % (64/250) | Apache 2.0 | Hugging Face (ONNX) |
| SmolLM2-135M | 135 M (106,7 M cuerpo) | no disponible en la ficha | 2T tokens | 14,8 % (37/250) | no disponible en la ficha | Hugging Face |
| Gemma-3-270M | 100,3 M cuerpo | no disponible en la ficha | no disponible | no evaluado en este benchmark | no disponible en la ficha | no disponible en la ficha |
| Nullis-Geo-4B-GGUF | 4B (aproximado por nombre) | no disponible | no disponible | no disponible | no disponible en la ficha | Hugging Face (GGUF) |

Nota: los datos de contexto, licencia y disponibilidad de los modelos comparados no constan en la información proporcionada; se indican como no disponibles para no inventar valores.

## Limitaciones y advertencias

- Sesgos: no disponible información específica sobre sesgos; el entrenamiento es en inglés y de dominio geoespacial, por lo que el comportamiento fuera de dominio está poco documentado.
- Riesgo de alucinación: evidente en tareas fuera de L3/L4 (L1 fundamentado completo solo 33,3 %), en matemáticas (2 % en el subconjunto) y en SQL (2 %), donde el modelo puede generar código o cifras incorrectas sin advertencia.
- Contexto: 2.048 tokens, insuficiente para síntesis de múltiples documentos extensos sin escalado a Nullis-Geo-4B.
- Idioma: solo inglés; cualquier uso en castellano debe considerarse fuera de distribución.
- Capacidades de código limitadas: Python GIS válido solo en el 15 % de los casos; no ejecutar la salida sin validación previa (AST, linters, revisión).
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo proviene de datos y preentrenamiento de autor único, sin revisión independiente de los benchmarks; los valores McNemar y las métricas son declarados por el autor y no están verificados (verified: false en el model-index).
- Estado del proyecto: descargas 0 y likes 0 en el momento de la consulta; creado el 2026-12-19 y actualizado el 2026-12-27; la model card reconoce L2 Parcial, L5 Conflicto, SQL, viñetas y matemáticas como fallos pendientes de SFT v2.1.
- La información de la model card aparece truncada en la sección de rendimiento CPU; no hay latencia ni throughput medidos publicados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/siddhantrattu/Nullis-Apex-Geo-135M
- Suite Nullis (GitHub): https://github.com/SiddhantRattu/Nullis
- Modelo de escalado Nullis-Geo-4B-GGUF: https://huggingface.co/siddhantrattu/Nullis-Geo-4B-GGUF
- Conjunto de datos de preentrenamiento: https://huggingface.co/datasets/siddhantrattu/nullis-apex-geo-15b
- Conjunto de datos SmolTalk: https://huggingface.co/datasets/HuggingFaceTB/smol-smoltalk

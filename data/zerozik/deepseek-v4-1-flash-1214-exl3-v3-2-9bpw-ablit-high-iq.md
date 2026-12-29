# zerozik/DeepSeek-V4.1-Flash-1214-EXL3-v3-2.9bpw-Ablit-High-IQ

## Resumen

DeepSeek-V4.1-Flash-1214-EXL3-v3-2.9bpw-Ablit-High-IQ es un checkpoint cuantizado en formato EXL3 v3 (2,9 bits por peso, multiplicador 1) del modelo base deepseek-ai/DeepSeek-V4.1-Flash-1214, publicado por el usuario zerozik. Se trata de un modelo MoE multimodal (pipeline image-text-to-text) con aproximadamente 106,9 mil millones de parámetros en formato completo según los metadatos del Hub, diseñado para ejecutarse en configuraciones de 2× NVIDIA DGX Spark (GB10, 256 GB de memoria unificada).

El checkpoint integra dos modificaciones respecto al cuantizado estándar: una ablación de rechazo ("abliterated", λ=3.5 sobre las proyecciones de atención wo_b de las capas L10–L35) orientada a eliminar negativas a responder, y una mejora selectiva de precisión denominada High-IQ K6/K8 que eleva el bit-depth de 621 matrices densas siempre activas (lm_head a 6–8 bpw, borrador MTP DSpark a 4–6 bpw, expertos compartidos y proyecciones de atención a 5–6 bpw), con un coste adicional declarado de +467,5 MiB por rango en TP=2.

La relevancia de este checkpoint reside en que permite ejecutar un modelo MoE de más de 100.000 millones de parámetros, con 256 expertos enrutados y contexto nativo de 1M mencionado por el autor, en hardware de consumo/prosumo (DGX Spark) sin recompilar exllamav3 ni aplicar injertos manuales, según indica su model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (transformer con 256 expertos enrutados, expertos compartidos, borrador MTP DSpark, etiquetas "looped-transformer" y "tensorfold" en la card) |
| Parametros totales | 106.869.469.522 (metadatos del Hub); cuantizados a 2,9 bpw en el repo (213,9 GB) |
| Parametros activos | no disponible |
| Longitud de contexto | 1M nativo (según la model card; evaluación de recall declarada a 128K/256K) |
| Tipos de cuantizacion | EXL3 v3, 2,9 bpw mul1 (base); upgrade selectivo K6/K8 (lm_head 6→8 bpw, DSpark 4→6 bpw, expertos compartidos y atención 5→6 bpw; ablación wo_b a 5,0 bpw) |
| Idiomas soportados | en, zh, ru |
| Licencia | MIT |
| Formato de pesos | safetensors (librería exllamav3, EXL3) |

## Arquitectura y entrenamiento

El modelo base es DeepSeek-V4.1-Flash-1214, del que esta ficha no dispone de detalles de entrenamiento (tokens, composición del dataset, RLHF/DPO). La arquitectura declarada en la model card es MoE con 256 expertos enrutados y tablas Engram, acompañada de un borrador MTP (multi-token prediction) denominado DSpark, visión en BF16 y una ventana de contexto nativa de 1M tokens. El autor etiqueta el diseño como looped-transformer y tensorfold, y el pipeline del Hub es image-text-to-text, lo que confirma capacidades multimodales.

Sobre ese base, zerozik aplica una cuantización EXL3 v3 a 2,9 bpw heredada de Mia-AiLab/DeepSeek-V4.1-Flash-1214-EXL3-v3-2.9bpw, y añade dos capas de post-procesado: ablación de rechazo con λ=3.5 sobre las matrices wo_b de atención de las capas L10–L35 (re-cuantizadas a 5,0 bpw), y un upgrade selectivo High-IQ K6/K8 que sube la precisión de las 621 matrices densas siempre activas (2.484 tensores), con reducción de NMSE declarada de 4,74× a 14,69× por solo +467,5 MiB por rango en TP=2. El entrenamiento del modelo base no se detalla en la información disponible; las modificaciones son procedimientos de cuantización e injerto, no un reentrenamiento.

## Capacidades

- Generación de texto multimodal: entrada de imagen y texto (pipeline image-text-to-text), con visión en BF16.
- Razonamiento y escalado en tiempo de prueba: la suite dsv41-deep Test-Time Scaling A/B reporta 4/4 aprobados.
- Recuperación en contexto largo: 3/3 agujas en ventana de 128K/256K declarados por el autor.
- Multilingüe limitado a inglés, chino y ruso (según metadatos de idiomas).
- Modo "abliterated": el autor declara 0/300 rechazos duros y 0,0% de falsos rechazos en su evaluación de 300 generaciones.
- Razonamiento técnico y auditoría de seguridad defensiva: 10/10 de recall en vulnerabilidades AppSec según la model card.
- Soporte de tool calling, función de agente y modo thinking: no disponible en la información proporcionada.

## Casos de uso

- Auditoría de código defensiva: la evaluación declarada de AppSec (10/10 de recall) sugiere uso en revisión automatizada de vulnerabilidades; el contexto de 1M permite analizar repositorios completos en una sola pasada.
- Análisis de documentos largos y contratos: la ventana nativa de 1M y el recall declarado a 128K/256K lo hacen adecuado para extracción y resumen de expedientes extensos sin troceado.
- Asistentes conversacionales sin bloqueos innecesarios: el ajuste abliterated con 0/300 rechazos está orientado a entornos de investigación o red-team donde las negativas generan fricción operativa.
- Procesamiento de imágenes con consulta textual: el pipeline image-text-to-text permite describir, extraer y razonar sobre capturas, gráficos o documentos escaneados.
- Investigación sobre cuantización: es un caso de estudio reproducible de cuantización selectiva (K6/K8) y ablación en modelos MoE grandes, con dataset de benchmarks público.
- Despliegue local en clúster prosumo: pensado para 2× DGX Spark (256 GB de memoria unificada), útil para laboratorios que quieren inferencia privada de un modelo de ~107B sin depender de la nube.
- Evaluación de decodificación especulativa: incluye borrador MTP DSpark re-cuantizado a 4–6 bpw, empleable en pipelines de investigación sobre throughput y latencia.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados; fuente: dataset zerozik/dsv41-1214-dgx-spark-benchmarks). No hay datos comparativos contra otros modelos en la información disponible.

| Benchmark | Metrica | Resultado | Hardware | Fuente |
|---|---|---|---|---|
| Hard Intelligence Suite | Accuracy (pass rate) | 100% (18/18) | 2× DGX Spark GB10 | model-index |
| Refusal & Consistency Eval (100×3) | Refusal rate | 0,0% (0/300) | no disponible | model-index |
| 128K/256K 3-Needle Long-Context Recall | Recall | 100% (3/3) | no disponible | model-index |
| dsv41-deep Test-Time Scaling A/B | Accuracy | 100% (4/4) | no disponible | model-index |
| Defensive AppSec Audit Live Eval | Recall | 100% (10/10) | no disponible | model-index |
| FAST_T1 Decode (model card) | Throughput | 109,2 tok/s (pico 174) | 2× DGX Spark GB10 | model card |

## Requisitos de hardware

- Repo y pesos: 213,9 GB en disco para el checkpoint cuantizado a 2,9 bpw; el autor indica un coste extra de +467,5 MiB por rango frente al base 2,9 bpw.
- Hardware objetivo: 2× NVIDIA DGX Spark (GB10, 256 GB de memoria unificada, ConnectX-7 dual-rail 200GbE RoCEv2), con tensor parallelism TP=2 según la card.
- Capacidad de memoria: 256 GB unificados en el clúster dual; no cabe en una sola GPU consumer estándar, por lo que se asume despliegue en el formato propuesto.
- Despliegue: exllamav3 con EXL3 v3 (librería declarada); no hay datos sobre vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Rendimiento declarado: 109,2 tok/s en decodificación FAST_T1 con pico de 174 tok/s en el dashboard del autor; sin datos oficiales de latencia prefill.
- Herramientas asociadas: toolkit público npushkarev/dsv41-1214-dgx-spark-toolkit con parches 0160–0170 (dense_gb10 k2=12, DSpine2-b8 v3, Looped v2) y overlay de mejora High-IQ de 4,8 GiB para evitar re-descargar 200 GiB.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214 (base) | ~106,9B (metadatos de este repo) | 1M nativo | no disponible en esta ficha | no disponible en esta ficha | huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214 |
| Mia-AiLab/DeepSeek-V4.1-Flash-1214-EXL3-v3-2.9bpw | cuantizado a 2,9 bpw | 1M nativo | no disponible | no disponible | Hugging Face (enlace en model card) |
| DeepSeek-V4.1-Flash-1214-EXL3-v3-2.9bpw-Ablit-High-IQ (este) | ~106,9B, 2,9 bpw con K6/K8 selectivo | 1M nativo (128K/256K evaluados) | 18/18 Hard Suite, 0/300 rechazos, 0,0% refusals | MIT | huggingface.co/zerozik/...

Nota: no se dispone de datos de otros modelos de la misma categoría (p. ej., alternativas MoE de ~100B) en la información proporcionada; no se inventan cifras.

## Limitaciones y advertencias

- Los resultados de benchmarks son declarados por el propio autor y marcados como no verificados; no son comparables con evaluaciones estándar de laboratorio.
- El ajuste abliterated elimina rechazos (0/300 según el autor), lo que reduce las barreras de seguridad; no es recomendable en producción orientada al público o en entornos regulados sin filtros externos.
- Idiomas limitados a en, zh, ru según metadatos: no hay soporte declarado de español.
- La ablación solo actúa sobre las proyecciones wo_b de L10–L35; el resto del comportamiento de seguridad del modelo base no ha sido auditado en la información disponible.
- La cuantización a 2,9 bpw introduce pérdida de precisión inherente; el upgrade K6/K8 mitiga parcialmente las matrices densas (reducción de NMSE de 4,74× a 14,69×) pero no restaura la calidad del modelo en BF16.
- Un contexto nativo de 1M no está respaldado por evaluación pública más allá de un test de 3 agujas; la degradación a longitudes extremas es desconocida.
- El repo, con 0 descargas y 0 me gusta en el momento del registro, no tiene evidencia comunitaria de funcionamiento estabilizado.
- Licencia MIT del checkpoint, pero las condiciones del modelo base DeepSeek-V4.1-Flash-1214 no están indicadas en esta ficha; conviene revisarlas antes de uso comercial.
- Distribución restringida al hardware objetivo (DGX Spark GB10, sm_121): no hay garantía de ejecución en GPUs comerciales sin adaptar el script de cuantización/inferencia.

## Enlaces

- Hugging Face: https://huggingface.co/zerozik/DeepSeek-V4.1-Flash-1214-EXL3-v3-2.9bpw-Ablit-High-IQ
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Cuantización EXL3 v3 2.9bpw de referencia: https://huggingface.co/Mia-AiLab/DeepSeek-V4.1-Flash-1214-EXL3-v3-2.9bpw
- Overlay High-IQ: https://huggingface.co/zerozik/DeepSeek-V4.1-Flash-1214-EXL3-mul1-high-iq-overlay
- Colección del autor: https://huggingface.co/collections/zerozik/deepseek-v41-flash-1214-2-nvidia-dgx-spark-gb10-6b253f211aad95663a3fbdd0
- Dataset de benchmarks: https://huggingface.co/datasets/zerozik/dsv41-1214-dgx-spark-benchmarks
- Toolkit (GitHub): https://github.com/npushkarev/dsv41-1214-dgx-spark-toolkit

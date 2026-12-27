# netprojects/Ternary-Bonsai-1.7B-mlx-1.75bit

## Resumen

Ternary-Bonsai-1.7B-mlx-1.75bit es un reempaquetado ("repack") de precisión 1.75 bits del modelo prism-ml/Ternary-Bonsai-1.7B-mlx-2bit de PrismML, creado por netprojects (Paris Michalas) para Apple silicon y distribuido a través de la librería MLX. El modelo subyacente sigue un esquema ternario puro: cada peso empaquetado toma un valor -1, 0 o +1 multiplicado por una escala por grupo. Mientras que el build original de PrismML almacena esos pesos como códigos de 2 bits, esta variante empaqueta 5 pesos por byte, logrando 1,75 bits por peso (incluyendo la escala fp16 del grupo).

El resultado es un artefacto un 22 % más pequeño en descarga (0,38 GB frente a 0,48 GB en ficheros de pesos), sin recuantizar nada: los pesos empaquetados son bit a bit idénticos a los originales y el repositorio incluye un manifiesto SHA-256 por fichero y por tensor para verificación. Por tanto, todas las métricas de calidad del modelo original se aplican sin cambios. Está pensado para desarrolladores que ejecutan modelos de lenguaje en Macs con Apple silicon y quieren minimizar el uso de memoria y el tamaño en disco de un modelo ternario de 1,7 mil millones de parámetros.

El contexto de esta ficha es relevante ahora porque el empaquetado sub-2-bit en MLX permite correr modelos conversacionales en portátiles con memoria unificada limitada, y esta variante añade tres modos de ejecución (`small`, `fast` y `stock`) que intercambian consumo de memoria y fidelidad numérica respecto al build original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer ternario (base Qwen3) con pesos empaquetados en esquema ternary; inferencia sobre MLX |
| Parametros totales | 362.916.208 (metadatos del Hub; el nombre indica 1.7B, discrepancia no aclarada en la model card) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Ternaria 1.75 bit (5 pesos por byte + escala fp16 por grupo); build original 2 bit; modo `fast` descomprime a 2 bit sin offset |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (librería mlx);repo de 0,8 GB, ficheros de pesos 0,38 GB |

## Arquitectura y entrenamiento

La model card del repack no describe la arquitectura ni el entrenamiento del modelo original; solo indica que la base es prism-ml/Ternary-Bonsai-1.7B-mlx-2bit, que la línea de modelos es Qwen3 (según los tags del Hub) y que el esquema es ternario: cada peso empaquetado es -1, 0 o +1 multiplicado por una escala por grupo. El repack incluye 197 capas empaquetadas, incluido el embedding de tokens; normas y otras partes se mantienen en su formato original.

No se dispone de información sobre número de tokens de entrenamiento, composición del dataset, uso de RLHF/DPO ni innovaciones de entrenamiento en el material proporcionado. La única innovación técnica documentada es el propio empaquetado: 5 pesos por byte (1,75 bits efectivos con escala fp16) mediante la herramienta mlx-ternary-pack, con verificación bit a bit (0 diferencias) frente al build 2-bit original y coincidencia de los primeros 32 tokens greedy en la comprobación del autor. Existe un informe técnico asociado al método de empaquetado: "When Does Packing Ternary Weights Pay Off? Dense and Mixture-of-Experts Models on Apple Silicon" (DOI 10.5281/zenodo.25680871).

## Capacidades

- Generación de texto conversacional (pipeline `text-generation`, uso `conversational`).
- Ejecución en Apple silicon mediante MLX con tres modos: `small` (pesos empaquetados en memoria), `fast` (desempaquetado a 2 bit con kernels propios) y `stock` (capas 2-bit nativas de MLX para salida idéntica al build original).
- Servidor compatible con API OpenAI mediante `mlx-ternary-pack server`.
- Carga directa con `mlx-lm` 0.32.2 o superior usando `--trust-remote-code`.
- Verificación de integridad del artefacto con `mlx-ternary-pack verify` (manifiesto SHA-256 por fichero y tensor).
- Capacidades de razonamiento, código, matemáticas, tool calling, agentes o multimodalidad: no disponibles en la información proporcionada.

## Casos de uso

- Ejecución local de un LLM conversacional en Mac: el modelo ocupa 0,38 GB de pesos, lo que permite cargarlo en portátiles con Apple silicon y poca memoria unificada usando el modo `small`.
- Aplicaciones de escritorio con asistente integrado: el servidor compatible con OpenAI permite exponer el modelo en localhost y conectarlo a clientes existentes sin adaptar el código.
- Prototipado de agentes en entornos sin GPU dedicada: la API local de tipo OpenAI facilita integrar el modelo en pipelines de pruebas que esperan un endpoint de chat completions.
- Distribución de modelos compactos: el ahorro del 22 % en ficheros de pesos y el manifiesto SHA-256 facilitan empaquetar y verificar artefactos en entornos con ancho de banda limitado.
- Investigación sobre cuantización ternaria: los tres modos (`small`, `fast`, `stock`) permiten comparar el impacto de la agregación numérica en la salida (el autor advierte que `small` y `fast` pueden elegir palabras distintas en empates casi exactos).
- Reproducción de salidas del build original: el modo `stock` ejecuta las capas 2-bit nativas de MLX y reproduce exactamente la salida de prism-ml/Ternary-Bonsai-1.7B-mlx-2bit.
- Evaluación de costes de memoria en Apple silicon: útil para medir el compromiso entre memoria y fidelidad del empaquetado sub-2-bit en modelos densos de 1,7B.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card afirma que "all quality numbers of the original model apply unchanged" y que se verificó la coincidencia de los primeros 32 tokens greedy con el build 2-bit, pero no aporta tablas de MMLU, HumanEval, GSM8K ni similares.

## Requisitos de hardware

- VRAM/memoria: pesos de 0,38 GB en disco; requisito de memoria unificada de Apple silicon no especificado en la información disponible (el autor indica que `small` "needs the least memory").
- GPU: diseñado exclusivamente para Apple silicon (MLX); no hay soporte documentado para CUDA o ROCm.
- Consumer GPU (NVIDIA): no aplica; no se indica compatibilidad con GPUs de consumo fuera del ecosistema Apple.
- Opciones de despliegue: `mlx-ternary-pack` (CLI `generate`, `chat`, `server`) y `mlx-lm` 0.32.2+ con `--trust-remote-code`; el repositorio incluye el runtime `mlx_ternary_pack_model.py`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| netprojects/Ternary-Bonsai-1.7B-mlx-1.75bit | 362.916.208 (metadatos) | no disponible | Ternaria 1,75 bit | apache-2.0 | Hugging Face, Apple silicon |
| prism-ml/Ternary-Bonsai-1.7B-mlx-2bit | no disponible | no disponible | Ternaria 2 bit | apache-2.0 (heredada) | Hugging Face, Apple silicon |
| Otros modelos de ~1,7B en MLX | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Solo funciona en Apple silicon con MLX; no es portable a CUDA, ROCm ni CPU genérica según la información disponible.
- Los modos `small` y `fast` suman los números en distinto orden que las capas 2-bit de MLX, por lo que en respuestas largas pueden elegir una palabra distinta en empates casi exactos; para salida idéntica al build original debe usarse `stock`.
- La recarga requiere `--trust-remote-code` si se usa `mlx-lm`, lo que implica ejecutar código del repositorio.
- Discrepancia entre el nombre del modelo (1,7B) y el recuento de parámetros del Hub (362.916.208); no aclarada en la model card.
- Riesgo de alucinación, sesgos e idiomas soportados no documentados en la información proporcionada.
- Licencia Apache 2.0 heredada del modelo original de PrismML; se conservan los avisos de licencia originales. No se indican restricciones adicionales para uso comercial.
- Longitud de contexto no disponible, lo que impide planificar aplicaciones con ventanas largas.
- Autoría del repack atribuida a netprojects (Paris Michalas); créditos del modelo original a PrismML.

## Enlaces

- Hugging Face: https://huggingface.co/netprojects/Ternary-Bonsai-1.7B-mlx-1.75bit
- Modelo base: https://huggingface.co/prism-ml/Ternary-Bonsai-1.7B-mlx-2bit
- Herramienta mlx-ternary-pack: https://github.com/internet-projects/mlx-ternary-pack
- Informe técnico (DOI): https://doi.org/10.5281/zenodo.25680871
- NetProjects: https://netprojects.com

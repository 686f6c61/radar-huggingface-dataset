# Thox-ai/THOX-BitHive-0.39B-32K

## Resumen

THOX-BitHive-0.39B-32K es un modelo de lenguaje ternario de 387.230.592 parámetros desarrollado por Thox-ai, derivado de las capas del transformer de Qwen2.5-0.5B-Instruct (Alibaba Cloud, Apache-2.0) y sometido a entrenamiento con cuantización consciente (quantization-aware training) para llevar los pesos lineales al conjunto {-1, 0, +1} a 2 bits físicos por peso. Los embeddings y la cabeza de salida compartida (tied) se almacenan en INT4 con signo, las activaciones y la caché KV en INT8, y las normas y escalas por fila en FP16.

El modelo se empaqueta en siete bundles inmutables en formato THXM (un `master` con embedding, cabeza y norma final, y seis `node` con cuatro capas cada uno, todos de unos 14 MiB), pensados para distribuirse en un clúster de seis tiles ThoxCluster. La ventana de contexto efectiva es de 2.048 tokens según la model card, pese al sufijo "32K" del nombre del repositorio, y el vocabulario THXT v1 es un BPE de bytes crudos de 32.768 tokens.

Su relevancia ahora es doble: por un lado, es un ejemplo público de entrenamiento ternario 1.58-bit sobre un transformer ya entrenado, una técnica que permite inferencia de bajo consumo en hardware marginal; por otro, la model card documenta de forma explícita una discrepancia entre el repositorio y el cargador estándar de `transformers` (los sesgos Q/K/V que `transformers` inventa con inicialización aleatoria) y una corrección retrospectiva de linaje (el modelo sí deriva de Qwen2.5-0.5B-Instruct), lo que lo convierte en un caso de estudio sobre rigor en reproducibilidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso Qwen2 (24 capas, GQA con 14 cabezas Q y 2 KV, dim de cabeza 64; hidden 896, intermedio 4.864) |
| Parametros totales | 387.230.592 (29.360.128 de embedding/cabeza atados + 357.870.464 del transformer) |
| Parametros activos | No procede (modelo denso, no MoE) |
| Longitud de contexto | 2.048 tokens (según la model card; el nombre del repo indica "32K") |
| Tipos de cuantizacion | Pesos lineales ternarios {-1, 0, +1} a 2 bits (LSB primero, `11` reservado); embedding y cabeza INT4 con signo (complemento a dos, nibble bajo primero); activaciones y caché KV INT8 con escala; normas y escalas por fila FP16; acumulación FP32 |
| Idiomas soportados | No disponible (la model card no declara lista de idiomas) |
| Licencia | Thox Proprietary (`license: other`, `license_name: thox-proprietary`) |
| Formato de pesos | safetensors (checkpoint `model.safetensors`) y bundles propietarios `*.thxm` (7 ficheros); repositorio con GGUF y tags de transformers y text-generation-inference |

## Arquitectura y entrenamiento

La red es un transformer denso con la geometría de Qwen2.5-0.5B-Instruct: 24 capas, 14 cabezas de consulta y 2 de clave/valor, dimensión de cabeza 64, RoPE con partición half-split y theta 1.000.000. Thox-ai sustituye la tokenización original por THXT v1 (BPE de bytes crudos con 32.768 tokens) y re-basea el embedding, elimina todos los tensores de sesgo y fija escalas FP16 por fila de salida con criterio absmean. Las escalas por grupo de 128 no caben en el presupuesto de partición de los bundles, por lo que la granularidad por fila es una restricción de formato, no una elección de calidad.

El entrenamiento aplica ternarización progresiva en lugar de un cambio brusco: el peso efectivo es `w + lambda*(ternary(w) - w)` con lambda rampa de 0 a 1, de forma que los pesos latentes se desplazan hacia valores que sobreviven al redondeo mientras la red sigue operativa. La cuantización INT4 e INT8 de activaciones se activa en pasos posteriores para separar los fallos. El estimador straight-through anula el gradiente solo cuando `|w/gamma| > 1.5`, donde `clamp(round(x), -1, 1)` ya satura. La model card señala que un cambio brusco (cold switch) da una entropía cruzada de 11,4, por encima de la línea base uniforme. No se detallan el número de tokens de entrenamiento, la composición del dataset ni el uso de RLHF/DPO.

## Capacidades

- Generación de texto autoregresiva en inglés y en el resto de idiomas cubiertos por el vocabulario de bytes crudos, sin lista declarada de idiomas.
- Razonamiento básico y respuesta a instrucciones heredados de Qwen2.5-0.5B-Instruct, atenuados por la ternarización y el cambio de vocabulario.
- Generación de código de complejidad limitada, condicionada por el tamaño de 0,39 B de parámetros y la ventana de 2.048 tokens.
- Decodificación greedy como muestreo por defecto en la versión 0.1 del contrato.
- No se declara soporte de tool calling, function calling ni comportamiento de agente.
- No se declara visión, audio ni modo de razonamiento explícito (thinking mode).
- Ejecución orientada a clúster: el modelo se reparte en siete bundles THXM sobre tiles ThoxCluster.

## Casos de uso

- Inferencia en el borde con memoria muy restringida: los pesos lineales ocupan 2 bits y el repositorio entero pesa 1,2 GB, de modo que el modelo cabe en microcontroladores o SoC con pocas decenas de MiB de RAM al cargar solo los bundles necesarios.
- Investigación en cuantización ternaria: sirve como referencia reproducible de ternarización progresiva, con vectores dorados y comprobaciones de equivalencia documentadas (matvec vectorizado frente a referencia con error relativo máximo 8,56e-08).
- Docencia y auditoría de formatos: los siete bundles THXM con cabecera, partición y vectores dorados generados desde el contenedor permiten enseñar verificación binaria de artefactos de modelo.
- Pruebas de integración de clústeres de seis tiles: la división 1 master + 6 node de cuatro capas cada uno encaja en un pipeline de despliegue distribuido con presupuesto de partición fijo.
- Clasificación y etiquetado de textos cortos en producción embebida: con 2.048 tokens de contexto y generación greedy, el modelo puede atender tareas de extracción y clasificación de baja latencia donde no se requiere generación larga.
- Evaluación comparativa de linaje: las métricas de similitud coseno publicadas (0,813 a 0,854 frente a Qwen2.5-0.5B-Instruct) permiten ilustrar cómo auditar si un checkpoint "nuevo" es en realidad un derivado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. La model card solo publica entropía cruzada y perplejidad en un conjunto retenido, advirtiendo que la CE absoluta no es comparable entre harnesses porque cuatro estimadores difirieron en más de un nat sobre los mismos pesos.

| Condicion | CE | PPL | Delta |
|---|---:|---:|---:|
| Uniforme ln(32768) | 10,3972 | 32.768,0 | — |
| Transferencia de vocabulario sin entrenar | 12,5935 | 294.646,6 | +2,1963 |
| Dense warmup (FP32) | 4,9667 | 143,5 | −7,626 |

No se publican las filas posteriores del experimento (estado ternario final, cuantización de activaciones) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint safetensors completo ocupa alrededor de 1,2 GB en disco; con pesos ternarios a 2 bits y embedding/cabeza INT4, el modelo requiere del orden de 100-200 MB de memoria efectiva, más la caché KV INT8 para 2.048 tokens.
- GPU recomendadas: no hay datos de latencia ni throughput publicados; por tamaño, cabe en cualquier GPU consumer (RTX 3060, RTX 4090) con holgura.
- Cabe en GPU consumer: sí, y también en CPU y en hardware embebido con aceleración de operaciones ternarias o matvec de baja precisión.
- Opciones de despliegue: el repositorio incluye `transformers`, safe tensores y GGUF, y declara compatibilidad con endpoints y text-generation-inference; los bundles THXM requieren el runtime ThoxCluster sobre seis tiles.
- Advertencia crítica de carga: al usar `from_pretrained`, `transformers` fuerza `bias=True` en Q/K/V e ignora `config.attention_bias`, inventando 27.648 sesgos inicializados aleatoriamente que se aplican a plena intensidad. Hay que eliminar o poner a cero todos los tensores `*.bias` tras la carga.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| THOX-BitHive-0.39B-32K | 387.230.592 | 2.048 | Thox Proprietary | safetensors, THXM, GGUF | Pesos ternarios 2 bits, INT4 en embedding/cabeza, INT8 en activaciones |
| Qwen/Qwen2.5-0.5B-Instruct | 494 M aprox. (no disponible en la información) | No disponible en la información | Apache-2.0 | safetensors, GGUF | Modelo base declarado; pesos en BF16/FP16 |
| BitNet b1.58 (Microsoft) | No disponible en la información | No disponible en la información | No disponible en la información | No disponible en la información | Familia de referencia de modelos ternarios 1.58-bit; no se aportan cifras en esta búsqueda |
| Qwen2.5-1.5B-Instruct | No disponible en la información | No disponible en la información | Apache-2.0 | safetensors, GGUF | Alternativa de mayor tamaño de la misma familia, en precisión estándar |

Los datos de Qwen2.5-0.5B-Instruct y del resto de filas no se recogen en la información proporcionada salvo la licencia y el parentesco; se indican como no disponibles en lugar de estimarlos.

## Limitaciones y advertencias

- Restricción de licencia: el modelo usa `thox-proprietary` (licencia `other`), no una licencia open source estándar; el uso comercial queda sujeto a los términos del propietario, que no se reproducen en la model card.
- Linaje corregido: versiones anteriores de la model card afirmaban que el modelo no era una re-republicación de ningún checkpoint público y no nombraban a su padre; la corrección del 29 de diciembre de 2026 documenta que las capas provienen de Qwen2.5-0.5B-Instruct con similitud coseno de 0,813 a 0,854 y coincidencia de signo superior al 97,5 % en los tensores medidos. Cualquier análisis de originalidad debe partir de esta corrección.
- Sesgos de carga: los 27.648 sesgos Q/K/V generados aleatoriamente por `transformers` degradan la salida si no se anulan; es un paso obligatorio en producción.
- Alucinación: con 387 M de parámetros activos en ternario y un vocabulario re-basado sin más entrenamiento declarado, la fidelidad factual es baja y no hay evaluación de tasas de alucinación publicada.
- Longitud de contexto: 2.048 tokens efectivos, no 32.768; el sufijo "32K" del nombre del repositorio puede inducir a error en planificación de contexto.
- Idiomas: la model card no declara idiomas soportados; la tokenización de bytes crudos evita el fallo por token desconocido, pero no garantiza calidad multilingüe.
- Muestreo: la versión 0.1 del contrato solo especifica decodificación greedy; no se documentan parámetros de temperatura, top-p ni penalizaciones.
- Perplejidad alta: incluso el dense warmup FP32 alcanza PPL 143,5 frente a 32.768 en uniforme, tras la transferencia de vocabulario; la calidad final del estado ternario no se publica.
- Ambigüedad de estado del repositorio: la model card conserva una nota que menciona estados "privados o internos" de versiones anteriores; la visibilidad actual es pública, pero esos textos obsoletos siguen presentes en la documentación.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Thox-ai/THOX-BitHive-0.39B-32K
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- Artículo de Qwen2.5 (referencia del modelo base): https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- Repositorio de `transformers` (cargador con la advertencia de `bias=True`): https://github.com/huggingface/transformers

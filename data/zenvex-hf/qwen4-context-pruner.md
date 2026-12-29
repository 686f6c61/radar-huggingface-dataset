# zenvex-hf/qwen4-context-pruner

## Resumen

`qwen4-context-pruner` es un módulo auxiliar de puntuación de saliencia de contexto (`ContextPrunerScorer`) publicado por el usuario `zenvex-hf` y alineado con el modelo base `Qwen/Qwen4-35B-A3B`. No se trata de un modelo generativo completo, sino de un scorer ligero que recibe embeddings de tokens o chunks, predice un logit de saliencia por token y retiene los fragmentos más relevantes en su orden original hasta alcanzar una proporción configurable (`keep_ratio`, por defecto 0,6).

Su propósito es reducir el coste de los flujos de RAG y de contexto largo antes de pasar la información al modelo principal: en lugar de enviar todo el contexto recuperado, el pruner descarta los tokens menos salientes y entrega una secuencia comprimida. Esta aproximación puede rebajar el consumo de memoria y latencia de atención en inferencia con ventanas largas, un cuello de botella habitual en pipelines de recuperación aumentada.

El repositorio es muy reciente (creado el 29 de diciembre de 2026) y no presenta descargas ni likes. La información disponible procede únicamente de la model card y de los metadatos de Hugging Face; no hay datos sobre dataset de entrenamiento, benchmarks ni idiomas soportados del scorer.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Perceptrón multicapa (`Linear -> GELU -> Linear`) sobre embeddings; scorer auxiliar alineado con `Qwen/Qwen4-35B-A3B` |
| Parámetros totales | No disponible (dimensión de entrada 256; el número de parámetros del scorer no se publica) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible; el scorer procesa secuencias de embeddings arbitrarias (ejemplo con 200 tokens) y recorta según `keep_ratio` |
| Tipos de cuantización | No disponible (pesos en PyTorch `pruner_weights.pt`, sin formatos GGUF/INT4/INT8 publicados) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch (`.pt`), cargado con `torch.load`; configuración en `config.json` |

Tabla de parámetros del scorer según la model card:

| Parámetro / ajuste | Valor por defecto | Descripción |
|---|---|---|
| `target_model` | `Qwen/Qwen4-35B-A3B` | Metadato de alineación guardado en `config.json` |
| `hidden_dim` | `256` | Dimensión de embedding de entrada (`cfg["hidden_dim"]`) |
| `keep_ratio` | `0.6` | Fracción de tokens que se conservan tras el pruning |
| `scorer` | `Linear -> GELU -> Linear` | Predice un logit escalar de saliencia por token |

## Arquitectura y entrenamiento

La arquitectura es un MLP de dos capas (`Linear -> GELU -> Linear`) que opera sobre representaciones vectoriales de tokens o chunks y devuelve un logit escalar de saliencia por posición. El método `prune(x)` devuelve tres salidas: los estados recortados (`pruned_states`), los índices conservados (`keep_idx`) y las puntuaciones correspondientes (`kept_scores`). Los tokens retenidos se mantienen en el orden original de la secuencia, lo que preserva la estructura necesaria para el modelo destino.

La model card menciona un script de entrenamiento (`train.py --keep-ratio 0.6`) y otro de evaluación (`test.py`), pero no publica número de tokens de entrenamiento, composición del dataset, uso de RLHF/DPO ni procedimiento de optimización. El repositorio tiene un tamaño de 0,0 GB, lo que es coherente con un módulo de pesos muy reducido. No se documentan innovaciones técnicas adicionales más allá del esquema de retención por saliencia con `keep_ratio` configurable.

## Capacidades

- Puntuación de saliencia token a token: genera un logit escalar por posición a partir de embeddings de dimensión `hidden_dim` (por defecto 256).
- Recorte configurable: conserva la fracción de tokens indicada por `keep_ratio` (por defecto 0,6) y devuelve índices y puntuaciones asociadas.
- Preservación del orden secuencial: los tokens retenidos mantienen su posición original, requisito para alimentar al modelo destino.
- Integración en pipelines de RAG y contexto largo: actúa como etapa previa de compresión antes de la inferencia del modelo principal.
- Ejecución en CPU: el ejemplo de inferencia carga los pesos con `map_location="cpu"` y usa `torch.no_grad()`.
- No se documentan capacidades de generación de texto, razonamiento, código, matemáticas, visión, tool calling, agentes ni multilingüismo propias; son funciones del modelo base, no del scorer.

## Casos de uso

- Compresión previa en RAG de contexto largo: el scorer puntúa los embeddings de los chunks recuperados y conserva el 60 % más saliente antes de enviarlos a `Qwen/Qwen4-35B-A3B`, reduciendo la longitud efectiva de la ventana de entrada.
- Gestión de memoria en servidores de inferencia: al disminuir el número de tokens de entrada se rebaja la presión sobre la caché KV y la memoria de GPU, algo relevante cuando el modelo base está desplegado en hardware ajustado.
- Reducción de latencia en aplicaciones de búsqueda documental: el recorte en la etapa previa disminuye el coste de atención, lo que puede reducir el tiempo por petición en consultas con muchos fragmentos recuperados.
- Agentes con historial conversacional extenso: el scorer puede aplicar recorte selectivo al historial y a las observaciones de herramientas antes de cada turno del agente.
- Experimentación en investigación sobre token compression: el módulo es pequeño, se entrena con `train.py --keep-ratio` y sirve como base para comparar estrategias de retención con distintas ratios.
- Análisis de sensibilidad de contexto: los índices devueltos (`keep_idx`) y las puntuaciones (`kept_scores`) permiten inspeccionar qué fragmentos se descartan y calibrar `keep_ratio` frente a la calidad de la respuesta descendente.
- Etapa de preprocesado en pipelines de evaluación offline: al ejecutarse en CPU con `torch.no_grad()`, puede incorporarse a procesos batch sin GPU dedicada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- El scorer es un MLP muy pequeño con dimensión de entrada 256; no se publica el número de parámetros, pero los pesos se almacenan en un único archivo `pruner_weights.pt` y el ejemplo de inferencia se ejecuta en CPU (`map_location="cpu"`), por lo que cabe en cualquier máquina sin GPU.
- GPU dedicada: no requerida para el scorer. La GPU relevante para el sistema completo es la que aloja el modelo base `Qwen/Qwen4-35B-A3B`.
- GPU de consumo: el scorer no necesita tarjeta gráfica; el modelo base de referencia tiene 35B parámetros totales, cuyos requisitos de memoria dependen de la cuantización elegida y no se detallan en la información disponible.
- Opciones de despliegue: el repositorio usa la librería `pytorch` y se carga mediante `torch.load`; no se documenta integración con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible. Tan solo se indica que el scorer procesa tensores tridimensionales del tipo `torch.randn(2, 200, dim)` y devuelve `pruned_states` con la dimensión de secuencia reducida según `keep_ratio`.

## Comparativa con modelos similares

No se identifican modelos comparables en la información proporcionada; a continuación se resumen los datos disponibles del propio módulo y de su modelo base de referencia.

| Modelo | Tipo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `zenvex-hf/qwen4-context-pruner` | Scorer de saliencia (MLP) | No disponible (`hidden_dim` 256) | No disponible | Apache 2.0 | Hugging Face (0 descargas, 0 likes) |
| `Qwen/Qwen4-35B-A3B` (modelo base objetivo) | Modelo generativo | 35B totales, A3B activos (nombre del repositorio) | No disponible en la información | No disponible en la información | Hugging Face |
| Otros pruners de token/contexto | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Ficha elaborada exclusivamente con la model card y los metadatos de Hugging Face; no hay validación independiente ni resultados de evaluación del scorer.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta (creado el 29 de diciembre de 2026), por lo que no existe aún evidencia de uso en producción.
- No se documenta la naturaleza del dataset de entrenamiento ni el criterio de supervisión de la saliencia, lo que impide evaluar riesgos de sesgo del scorer.
- La compresión por saliencia descarta el 40 % de los tokens con la configuración por defecto; si la puntuación no es fiable, pueden eliminarse pasajes necesarios y aumentar el riesgo de respuestas incorrectas en un pipeline RAG.
- El uso con otros modelos distintos de `Qwen/Qwen4-35B-A3B` no está validado: la model card indica únicamente que la alineación se registra como metadato y supone una dimensión de embedding de 256, incompatible con dimensiones ocultas de otros modelos sin proyección adicional.
- No se especifican idiomas soportados ni filtros de contenido; el scorer trabaja sobre representaciones numéricas, por lo que su comportamiento depende de los embeddings recibidos.
- La licencia Apache 2.0 permite uso comercial y modificaciones, con las obligaciones habituales de atribución y conservación de avisos de licencia.
- No se publican pruebas de rendimiento, latencia ni tasa de compresión efectiva; antes de incorporarlo a producción conviene medir la degradación de calidad con la `keep_ratio` elegida.
- El tamaño del repositorio se informa como 0,0 GB, lo que puede deberse a redondeo; conviene verificar los archivos antes de integrarlo en un pipeline automatizado.

## Enlaces

- Hugging Face: https://huggingface.co/zenvex-hf/qwen4-context-pruner
- Modelo base referenciado: https://huggingface.co/Qwen/Qwen4-35B-A3B
- No se han encontrado papers, blogs, repositorios adicionales ni demos en la información disponible.

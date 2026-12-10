# sup2ch/Qwen2.5-CQ-GGUF

## Resumen

Qwen2.5-CQ GGUF es un repositorio de modelos cuantizados publicado por el usuario sup2ch bajo el sello experimental CortexQuant. Contiene dos modelos de la familia Qwen2.5 de Alibaba Cloud exportados a formato GGUF con una técnica de compresión propia denominada CortexQuant (etiqueta `cq`), pensada para inferencia local en hardware modesto, incluida una AMD Radeon RX 580 de 4 GB. Los modelos base son Qwen2.5-Coder-1.5B-Instruct y Qwen2.5-0.5B-Instruct, ambos bajo licencia Apache 2.0.

El interés del release reside en el tamaño de los artefactos: el GGUF del Coder 1.5B ocupa 693,2 MiB frente a los 1.065,6 MiB de una cuantización Q4_K_M de referencia, aproximadamente un 35% menos, y el del 0.5B se queda en 236,5 MiB frente a los 948,1 MiB del GGUF en FP16. Según la model card, la compresión preserva un 92,1% de fidelidad top-1 respecto a FP16 antes de la exportación a GGUF, con una divergencia KL de 0,0906.

Se trata de un release experimental y de autor independiente: el repositorio no registra descargas ni likes en el momento de la consulta y la propia model card invita a reportar resultados en la pestaña Community. La información sobre arquitectura interna, datos de entrenamiento y benchmarks estándar de los modelos base no aparece en el material proporcionado y se marca como no disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen2.5; detalles internos no disponibles en la informacion proporcionada) |
| Parametros totales | 494.032.768 (variante 0.5B, dato safetensors); la variante Coder 1.5B no reporta recuento exacto en la informacion disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la model card; los ejemplos de ejecucion usan `-c 4096` |
| Tipos de cuantizacion | CortexQuant (CQ), formato propietario del autor; se compara con FP16 y Q4_K_M de referencia |
| Idiomas soportados | Ingles y ruso (segun metadatos del repositorio) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (un fichero por modelo: `Qwen2.5-Coder-1.5B-Instruct-CQ.gguf` y `Qwen2.5-0.5B-Instruct-CQ.gguf`) |

## Arquitectura y entrenamiento

Los modelos subyacentes son Qwen2.5 Instruct de Alibaba Cloud, una familia de transformers decoder-only con atención causal estándar. El repositorio no documenta la arquitectura interna (número de capas, dimensiones ocultas, cabezas de atención) ni los datos de entrenamiento originales de Qwen2.5; esa información debe consultarse en las model cards de los modelos base. Tampoco se detalla si los modelos base incorporaron RLHF o DPO, aunque la nomenclatura "Instruct" de la familia Qwen2.5 así lo sugiere.

La innovación técnica del release es el pipeline CortexQuant, descrito como cuantización de baja precisión seguida de exportación a GGUF. La model card reporta una evaluación interna sobre prompts de aritmética, lógica deductiva, álgebra, trazado de Python y lógica booleana, comparando la fidelidad top-1 de los tokens frente a FP16 antes de la exportación a GGUF. No se especifican el número de bits, el esquema de agrupación de escalas ni el algoritmo concreto de cuantización, por lo que la reproducibilidad del método queda limitada a lo publicado.

## Capacidades

- Generación de texto conversacional en inglés y ruso, heredada de Qwen2.5 Instruct.
- Generación y razonamiento sobre código en la variante Coder 1.5B, orientada a tareas de programación y trazado de ejecución.
- Razonamiento aritmético, algebraico y lógico deductivo, evaluado en la propia model card con seis tareas de muestra.
- Razonamiento booleano y seguimiento de trazas de Python, según la evaluación interna del autor.
- Ejecución local en CPU/GPU mediante llama.cpp, Ollama y LM Studio.
- Compatibilidad con endpoints (etiqueta `endpoints_compatible`) para servir el modelo vía API.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, visión, audio ni modo de razonamiento extendido (etiquetas think) en la información proporcionada.

## Casos de uso

- Asistencia de código en local sin conexión: la variante Coder 1.5B en 693,2 MiB cabe en equipos con 2-4 GB de VRAM y permite autocompletado y explicación de fragmentos en entornos aislados o sin acceso a la nube.
- Prototipado rápido en portátiles modestos: el 0.5B en 236,5 MiB se puede cargar en Ollama o LM Studio para validar prompts y flujos conversacionales antes de escalar a modelos mayores.
- Despliegue en hardware heredado: la model card documenta 38,05 tok/s de generación en una RX 580 de 4 GB con Vulkan, lo que lo hace apto para estaciones de trabajo antiguas o GPUs de gama baja.
- Clasificación y etiquetado de texto en lote: con 4.096 tokens de contexto en los ejemplos y bajo coste de memoria, sirve para tareas de extracción y categorización en pipelines por lotes.
- Educación y demos interactivas: el tamaño reducido permite distribuir el GGUF junto a una aplicación de escritorio o un cuaderno para enseñar conceptos de cuantización e inferencia local.
- Evaluación de técnicas de cuantización: el repositorio incluye métricas de fidelidad top-1 y divergencia KL útiles para comparar CortexQuant con Q4_K_M y FP16 en tareas de razonamiento.
- Chat multilingüe inglés-ruso de baja latencia: adecuado para asistentes embebidos en aplicaciones donde el coste por token y la huella de memoria son críticos.

## Benchmarks y rendimiento

Fidelidad de tokens antes de la exportación a GGUF (Qwen2.5-Coder-1.5B-Instruct, evaluación interna del autor):

| Variante | Fidelidad top-1 (mayor mejor) | Divergencia KL (menor mejor) | Respuestas correctas en seis tareas |
|---|---:|---:|---:|
| Referencia FP16 | 100,0% | 0,0000 | 4 / 6 |
| Baseline de baja precisión ingenuo | 44,7% | 2,6072 | 0 / 6 |
| CortexQuant 1.5B (antes de exportar) | 92,1% | 0,0906 | 2 / 6 |

Velocidad GGUF en AMD Radeon RX 580 4 GB con backend Vulkan de llama.cpp y offload completo (`-ngl 99`):

| Modelo GGUF | Procesamiento de prompt (pp128) | Generación de tokens (tg128) |
|---|---:|---:|
| Coder 1.5B | 518,45 tok/s | 38,05 tok/s |
| 0.5B Instruct | 1.097,11 tok/s | 25,41 tok/s |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: el GGUF del 0.5B ocupa 236,5 MiB y el del Coder 1.5B 693,2 MiB; con offload completo y contexto de 4.096 tokens el consumo real es algo superior al tamaño del fichero.
- GPU recomendadas: cualquier GPU con 2-4 GB de VRAM; la model card valida una AMD Radeon RX 580 de 4 GB con Vulkan. GPUs de gama alta (A100, H100, RTX 4090) no aportan ventaja significativa por el tamaño reducido del modelo.
- Cabe en GPU de consumo: sí, en tarjetas de 2 GB o más, incluidas integradas con memoria compartida suficiente.
- Opciones de despliegue: llama.cpp (`llama-server`, `llama-cli`), Ollama (mediante `Modelfile`), LM Studio (`lms import`) y backends compatibles con GGUF.
- Latencia y throughput: 38,05 tok/s (Coder 1.5B) y 25,41 tok/s (0.5B) en RX 580 4 GB con Vulkan; el procesamiento de prompt alcanza 518,45 y 1.097,11 tok/s respectivamente.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen2.5-CQ GGUF (este) | 0,5B y 1,5B (Coder) | No disponible (ejemplos con 4.096) | GGUF CortexQuant | Apache 2.0 | Hugging Face, autor independiente |
| Qwen2.5-0.5B-Instruct (oficial) | 0,5B | No disponible en esta ficha | safetensors, GGUF | Apache 2.0 | Hugging Face, Alibaba Cloud |
| Qwen2.5-Coder-1.5B-Instruct (oficial) | 1,5B | No disponible en esta ficha | safetensors, GGUF | Apache 2.0 | Hugging Face, Alibaba Cloud |
| Qwen2.5-0.5B-Instruct Q4_K_M (referencia) | 0,5B | No disponible | GGUF Q4_K_M | Apache 2.0 | Comunidad |

La ventaja diferencial del release es el tamaño en disco (693,2 MiB frente a 1.065,6 MiB del Q4_K_M del Coder 1.5B), a costa de una fidelidad top-1 del 92,1% y de resolver 2 de 6 tareas frente a 4 de 6 del FP16. No se dispone de datos de benchmarks estándar para comparar calidad con las alternativas.

## Limitaciones y advertencias

- Release experimental de un autor independiente, sin descargas ni validación comunitaria en el momento de la consulta; no debe tratarse como sustituto de los pesos oficiales de Qwen.
- La evaluación de fidelidad se realizó antes de la exportación a GGUF, por lo que no mide la degradación introducida por la propia exportación.
- La muestra de evaluación es pequeña (seis tareas) y de dominio acotado (aritmética, lógica, álgebra, Python, booleano); no permite extrapolar calidad general.
- Solo se declaran inglés y ruso como idiomas soportados; el rendimiento en castellano no está documentado.
- No se especifican los bits ni el esquema de cuantización de CortexQuant, lo que dificulta auditar el método o reproducir las métricas.
- Los modelos de 0,5B y 1,5B tienen capacidad limitada de razonamiento y alta propensión a alucinaciones en tareas abiertas; no son adecuados para producción crítica sin validación humana.
- No se documenta soporte de tool calling, agentes ni contexto largo; el ejemplo de ejecución fija 4.096 tokens.
- La licencia Apache 2.0 permite uso comercial, pero la atribución a Alibaba Cloud (copyright 2024) debe conservarse.
- El rendimiento medido corresponde a una RX 580 con Vulkan; en otras GPUs y backends los tok/s pueden variar notablemente.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/sup2ch/Qwen2.5-CQ-GGUF
- Modelo base Qwen2.5-Coder-1.5B-Instruct: https://huggingface.co/Qwen/Qwen2.5-Coder-1.5B-Instruct
- Modelo base Qwen2.5-0.5B-Instruct: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- Guía de importación de LM Studio: https://lmstudio.ai/docs/app/advanced/import-model
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0

# stukenov/sozkz-core-llama-199m-kk-ru-en-base-v1

## Resumen

`stukenov/sozkz-core-llama-199m-kk-ru-en-base-v1` es un modelo de lenguaje de tipo Llama, con 198.992.640 parámetros (aproximadamente 199M), desarrollado por el usuario `stukenov` dentro del proyecto `sozkz`. Está entrenado como modelo base (`pretrained`) para generación de texto en tres idiomas: kazajo (kk), ruso (ru) e inglés (en), con soporte adicional para código y SQL según las etiquetas y los datasets declarados.

Se distribuye en formato `safetensors` bajo librería `transformers`, con licencia MIT y acceso restringido (gated) en Hugging Face. Por su tamaño, está orientado a entornos con recursos limitados, inferencia en CPU o GPU de consumo y experimentación con modelos multilingües de baja huella.

El modelo declara compatibilidad con `text-generation-inference` y `endpoints_compatible`, lo que facilita su despliegue en infraestructura estándar del ecosistema Hugging Face. No se han publicado métricas de benchmarks ni detalles de arquitectura interna en la información disponible.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Llama (transformer decoder-only, según etiqueta `llama`) |
| Parámetros totales | 198.992.640 (~199M) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (pesos en safetensors; cuantización no especificada) |
| Idiomas soportados | kazajo (kk), ruso (ru), inglés (en) |
| Licencia | MIT |
| Formato de pesos | safetensors |
| Tamaño del repositorio | 0,8 GB |
| Tipo de modelo | base (pretrained), no instruct |
| Acceso | restringido (gated) |

## Arquitectura y entrenamiento

La etiqueta `llama` indica una arquitectura transformer decoder-only de la familia Llama, con 198.992.640 parámetros. No se dispone de información sobre número de capas, dimensión de ocultos, cabezas de atención, tipo de normalización ni si emplea técnicas como RoPE o atención con ventana deslizante. Tampoco se especifica la longitud de contexto nativa.

Los datasets declarados en la model card sugieren una mezcla de preentrenamiento y ajuste supervisado orientada a tres ejes: texto multilingüe y educativo (`finepdfs-edu`, `finepdfs`, `fineweb-2`), código y SQL (`codeparrot/github-code-clean`, `gretelai/synthetic_text_to_sql`), matemáticas (`finemath`), conversación y función (`smoltalk`, `glaive-function-calling-v2`, `Nemotron-Agentic-v1`) y narrativa en kazajo y otros idiomas (`TinyStories-kazakh-instruct`, `stories`, `SimpleStories`). No se indica el número total de tokens de entrenamiento, la proporción por idioma ni si hubo fases de RLHF, DPO o SFT. El sufijo `base` sugiere que el modelo no está ajustado para seguir instrucciones de forma generalizada.

## Capacidades

- Generación de texto en kazajo, ruso e inglés.
- Capacidad declarada de generación de código y SQL, respaldada por los datasets `github-code-clean` y `synthetic_text_to_sql`.
- Aritmética y razonamiento matemático básico, según el dataset `finemath`.
- Posible soporte de tool calling y function calling, dado el uso de `glaive-function-calling-v2` y `Nemotron-Agentic-v1`, aunque no se documenta explícitamente el formato de invocación.
- Capacidad narrativa y de historias cortas, reforzada por los datasets de `TinyStories` y `SimpleStories`.
- Capacidades multilingües limitadas a los tres idiomas declarados.
- No se documenta modo de razonamiento extendido, visión, audio ni otras modalidades.

## Casos de uso

- Generación de texto en kazajo para aplicaciones locales: el modelo puede producir contenido en kazajo con 199M de parámetros, adecuado para prototipos de asistentes o generación de texto en entornos con recursos muy limitados.
- Traducción asistida kazajo-ruso-inglés: los tres idiomas declarados permiten explorar tareas de traducción o parafraseo entre ellos, aunque sin garantías de calidad sin evaluación.
- Generación de SQL y consultas: el entrenamiento con `synthetic_text_to_sql` lo hace útil para experimentos de text-to-SQL en entornos de bajo coste.
- Completado de código en pipelines ligeros: puede emplearse como modelo base para autocompletado o generación de fragmentos cortos en herramientas de desarrollo con restricciones de memoria.
- Generación de historias y contenido narrativo: los datasets de cuentos en kazajo y multiidioma lo orientan a generación de relatos cortos.
- Fine-tuning como base multilingüe: al ser un modelo `base` de 199M, es candidato para ajuste supervisado en tareas específicas de kazajo o ruso con presupuesto de cómputo reducido.
- Experimentación en agentes y function calling: si se confirma el soporte de tool calling, puede servir como base para prototipos de agentes en entornos educativos o de investigación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 0,4 GB de pesos, más overhead de activaciones y KV cache; en la práctica, menos de 1-2 GB para contextos cortos.
- En cuantización de 8 bits: alrededor de 0,2 GB de pesos; en 4 bits, aproximadamente 0,1 GB.
- GPU recomendadas: cualquier GPU de consumo moderna (RTX 3060, RTX 4070, RTX 4090) es sobrada; también funciona en GPU de datacenter como A100 o H100 sin aprovechar su capacidad.
- Cabe en GPU de consumo y en CPU; es viable en portátiles y dispositivos con poca memoria.
- Opciones de despliegue: `transformers`, `text-generation-inference` (declarado compatible), endpoints de Hugging Face; `llama.cpp`, Ollama o vLLM no están confirmados en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| sozkz-core-llama-199m-kk-ru-en-base-v1 | ~199M | no disponible | kk, ru, en | MIT | Gated en Hugging Face |
| SmolLM2-135M | 135M | 8K (según documentación pública) | principalmente inglés | Apache 2.0 | Público |
| Qwen2.5-0.5B | ~500M | 32K (según documentación pública) | multilingüe amplio | Apache 2.0 | Público |

Los datos de SmolLM2 y Qwen2.5 provienen de documentación pública general y no de la información proporcionada en esta ficha; se incluyen solo como referencia de categoría. No se dispone de benchmarks comparativos del modelo `sozkz` frente a estas alternativas.

## Limitaciones y advertencias

- Modelo `base`: no está ajustado para seguir instrucciones de forma fiable; el comportamiento conversacional puede ser deficiente sin fine-tuning.
- Tamaño reducido (199M): capacidad limitada de razonamiento, conocimiento factual y coherencia en contextos largos.
- Riesgo de alucinación alto, especialmente en idiomas de bajos recursos como el kazajo.
- No se documenta la longitud de contexto; puede ser corta y no apta para tareas de contexto largo.
- Sesgos desconocidos: no hay información sobre evaluación de sesgos ni sobre composición detallada de los datos.
- Licencia MIT: permite uso comercial, pero el acceso está restringido (gated) y requiere aceptar condiciones en Hugging Face.
- Sin benchmarks publicados: no hay evidencia cuantitativa de calidad en kazajo, ruso o inglés.
- El soporte de tool calling y function calling está sugerido por los datasets, pero no está verificado ni documentado.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: ecosistema y soporte comunitario inexistentes.

## Enlaces

- Hugging Face: https://huggingface.co/stukenov/sozkz-core-llama-199m-kk-ru-en-base-v1
- Datasets referenciados en la model card:
  - https://huggingface.co/datasets/HuggingFaceFW/finepdfs-edu
  - https://huggingface.co/datasets/HuggingFaceFW/finepdfs
  - https://huggingface.co/datasets/HuggingFaceFW/fineweb-2
  - https://huggingface.co/datasets/codeparrot/github-code-clean
  - https://huggingface.co/datasets/gretelai/synthetic_text_to_sql
  - https://huggingface.co/datasets/HuggingFaceTB/finemath
  - https://huggingface.co/datasets/HuggingFaceTB/smoltalk
  - https://huggingface.co/datasets/glaiveai/glaive-function-calling-v2
  - https://huggingface.co/datasets/nvidia/Nemotron-Agentic-v1
  - https://huggingface.co/datasets/Eraly-ml/TinyStories-kazakh-instruct
  - https://huggingface.co/datasets/georgiyozhegov/stories
  - https://huggingface.co/datasets/SimpleStories/SimpleStories

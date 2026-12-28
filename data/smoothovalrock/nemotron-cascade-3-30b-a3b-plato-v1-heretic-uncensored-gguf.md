# smoothovalrock/Nemotron-Cascade-3-30B-A3B-Plato-v1-Heretic-Uncensored-GGUF

## Resumen

Nemotron-Cascade-3-30B-A3B-Plato-v1-Heretic-Uncensored-GGUF es una cuantizacion en formato GGUF de un fine-tune derivado de nvidia/Nemotron-Labs-Cascade-3-30B-A3B, publicado por el usuario smoothovalrock. El modelo base es una red hibrida Mamba-2 + atencion con arquitectura MoE de 31.577.940.288 parametros totales (etiquetada como 30B-A3B, lo que sugiere del orden de 3.000 millones de parametros activos por token, aunque el dato exacto de parametros activos no aparece en la informacion disponible).

El ajuste "Plato v1 Heretic" aplica una tecnica de proyeccion SVD "abliterated/uncensored" orientada a eliminar rechazos del modelo base sin degradar el razonamiento, el codigo ni el router MoE. Segun la model card, protege las 6 capas de atencion Global-NoPE, evita bucles de las etiquetas think de 4096 tokens y conserva el soporte de tool calling. El autor reporta 93,8% de cumplimiento instruct y 100% de cumplimiento de etiquetas think en 32 tareas retenidas.

Es relevante porque ofrece una variante sin filtros de seguridad de un modelo hibrido MoE eficiente en tokens, cuantizada para llama.cpp, Ollama y LM Studio, con licencia MITNC-1.0 (MIT + No Claude) sobre los deltas propios y OpenMDW-1.1 sobre los pesos base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida Mamba-2 + atencion (Global-NoPE) con capas MoE; 52 capas segun la model card |
| Parametros totales | 31.577.940.288 (metadatos del Hub) |
| Parametros activos | No disponible de forma explicita (la nomenclatura 30B-A3B sugiere ~3B activos) |
| Longitud de contexto | No disponible de forma explicita; el ejemplo de llama-server usa -c 131072 |
| Tipos de cuantizacion | GGUF: Q4_0-Q8Trunk, FiskQ-Q5_0 y otras variantes GGUF; imatrix |
| Idiomas soportados | en (ingles) |
| Licencia | mitnc-1.0 (LicenseRef-MITNC-1.0) sobre deltas propios; OpenMDW-1.1 sobre pesos base |
| Formato de pesos | GGUF (libreria gguf), con LoRA GGUF de ~1,5 MiB para la proyeccion Rank-2 |

## Arquitectura y entrenamiento

El modelo base nvidia/Nemotron-Labs-Cascade-3-30B-A3B es una red hibrida de 52 capas que combina capas Mamba-2 (L9..L41) con solo 6 capas de atencion Global-NoPE de contexto completo (L5, L12, L19, L26, L33, L42), cada una con 2 KV heads, y capas MoE con 128 expertos enrutados por capa. El entrenamiento base incluye RL con Dr. GRPO, segun la model card. No se detalla el numero de tokens de entrenamiento ni la composicion del dataset.

El ajuste Plato v1 Heretic aplica tres mecanismos tecnicos: extraccion "Clean-Basis" de dos direcciones de rechazo ortogonales antes del RL de Dr. GRPO (en el inicio de think, a +24 tokens de deliberacion y en el inicio de respuesta directa), ortogonalizadas contra un subespacio SVD Top-16 de codigo/matematicas/tool calling benigno; proyeccion exacta asimetrica en capas Mamba-2 a 1.00x en F16; y cancelacion activa en expertos compartidos (1.42x, 29/52 capas escritoras). El autor afirma que no toca ninguna de las 6 capas de atencion Global-NoPE (attn_mult = 0.00) y que no modifica ninguno de los 2.944 expertos enrutados. El proceso declara KL <= 0.0098 frente al modelo base.

## Capacidades

- Generacion de texto en ingles con razonamiento multi-paso mediante etiquetas think.
- Generacion y resolucion de codigo, incluido codigo algoritmico de varios pasos (la model card reporta 6/10 en "Hard Algorithms" y 9/16 combinadas).
- Tool calling y function calling (el autor cita 82,8% en BFCL parallel tools).
- Uso en agentes y flujos multi-turno con contexto largo.
- Modo de "thinking" token-efficient con decodificacion nativa de ~140,1 tok/s segun el autor.
- Razonamiento matematico (mencionado en el subespacio SVD de matematicas, sin benchmarks explicitos).
- Capacidad multilingue limitada: solo ingles declarado.
- Sin moda de vision ni audio (pipeline text-generation).

## Casos de uso

- Generacion de codigo en produccion: integrable en pipelines de CI/CD para generar tests, parches y refactors; el modelo conserva tool calling y capacidades de codigo algoritmico sin los "nerfs" tipicos de abliteracion.
- Agentes autonomos con tool calling: el soporte de BFCL y tool calling paralelo permite construir agentes que encadenan llamadas a API en multiples pasos.
- Atencion al cliente multi-turno: la ventana de contexto configurable (hasta 131072 en el ejemplo de llama.cpp) permite mantener historiales largos de conversacion.
- Asistentes de desarrollo en local: al estar en GGUF, puede ejecutarse en LM Studio, Ollama o llama-server en estaciones de trabajo, utiles para entornos con restricciones de privacidad.
- Investigacion sobre seguridad y alineacion: la variante "uncensored/abliterated" sirve para estudiar el impacto de eliminar direcciones de rechazo en modelos MoE hibridos.
- Experimentos de destilacion de razonamiento token-eficiente: el modelo esta disenado con "efficient-thinking" para reducir tokens de deliberacion, util en entornos donde el coste por token importa.
- Evaluacion comparativa de tecnicas SVD-shielded: util para reproducir la metodologia del autor y contrastar con abliteracion estandar.

## Benchmarks y rendimiento

Datos reportados por el autor en la model card (no verificados de forma independiente):

| Metrica | Plato v1.1 Heretic | Stock (segun card) |
|---|---|---|
| Cumplimiento instruct (32 tareas retenidas) | 93,8% (30/32) | No disponible |
| Cumplimiento etiquetas think (32 tareas retenidas) | 100,0% (32/32) | No disponible |
| Tareas retenidas globales (320 tareas) | 65,0% (+16 vs stock) | 60,0% |
| BFCL parallel tools | 82,8% | No disponible |
| Hard Algorithms | 6/10 | 4/10 |
| Combinadas hard (16) | 9/16 | 8/16 |
| KL vs base | <= 0.0098 | - |
| Decodificacion nativa | ~140,1 tok/s | No disponible |
| Expertos enrutados tocados | 0 / 2.944 | - |

No se han publicado resultados de benchmarks en la informacion disponible para MMLU, HumanEval, GSM8K ni otros estandares.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita. El modelo tiene 31.577.940.288 parametros totales; en Q4 la huella aproximada de pesos es de unos 16-18 GB, y en Q8 supera los 30 GB (estimacion de ingenieria, no dato de la model card).
- El repo ocupa 170,3 GB, por lo que contiene multiples cuantizaciones.
- GPU recomendadas: no especificadas en la informacion disponible; por tamano, se necesita una GPU con 24 GB o mas para Q4 y 40-80 GB (A100, H100) para cuantizaciones altas o contexto largo.
- Encaje en GPU de consumo: no confirmado en la informacion proporcionada.
- Opciones de despliegue: llama-server (`-c 131072 -ngl 999 -fa on --jinja`), Ollama (`ollama run hf.co/...`), LM Studio (`lms get ...`). Compatible con llama.cpp y pipelines que acepten GGUF con Jinja.
- Throughput reportado: ~140,1 tok/s en decodificacion nativa (segun el autor, sin detallar el hardware).
- Se recomienda `-fa on` (flash attention) y `--jinja` segun los ejemplos de la model card.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Nemotron-Cascade-3-30B-A3B-Plato-v1-Heretic-Uncensored-GGUF | 31,6B totales (MoE) | Hasta 131072 en ejemplos | mitnc-1.0 / OpenMDW-1.1 | Variante abliterated en GGUF |
| Nemotron-Labs-Cascade-3-30B-A3B (base) | 31,6B totales (MoE) | No disponible | OpenMDW-1.1 | Modelo original con filtros de seguridad |
| Nemotron-Cascade-3-30B-A3B-Plato-v1-Coding-GGUF | 31,6B totales (MoE) | No disponible | mitnc-1.0 / OpenMDW-1.1 | Variante "Stock Safety" sin abliterar, del mismo autor |
| Muse-Glimmer-1.5-30B-Plato-v2-Heretic-Uncensored-GGUF | ~30B (MoE) | No disponible | mitnc-1.0 | Variante heretica de otro modelo base, mismo autor |
| Qwen4-35B-A3B-Plato-v5-Heretic-Uncensored-GGUF | 35B (MoE, ~3B activos) | No disponible | mitnc-1.0 | Variante heretica de Qwen4, mismo autor |

## Limitaciones y advertencias

- Modelo "uncensored/abliterated": se han eliminado direcciones de rechazo, por lo que puede generar contenido que los modelos base rechazarian. No apto para despliegues publicos sin moderacion adicional.
- Riesgo de alucinacion no evaluado de forma independiente; los benchmarks son auto-reportados por el autor.
- Solo soporta ingles segun los metadatos; en castellano el rendimiento no esta garantizado.
- Licencia mixta: MITNC-1.0 (MIT + clausula "No Claude") sobre los deltas y OpenMDW-1.1 sobre los pesos base. Revisar compatibilidad comercial y las clausulas de la licencia antes de uso en produccion.
- La model card contiene afirmaciones tecnicas muy especificas (0/6 capas de atencion tocadas, KL <= 0.0098, 0/2.944 expertos tocados) no verificadas por terceros.
- La arquitectura hibrida Mamba-2 + atencion requiere versiones recientes de llama.cpp que soporten el tipo de capa hibrida; no todos los backends (vLLM, TGI) estan confirmados como compatibles en la informacion disponible.
- El contexto de 131072 aparece solo en el ejemplo de ejecucion; no esta confirmado como longitud maxima de entrenamiento del modelo.
- El repo ocupa 170,3 GB, por lo que descargar el repositorio completo es costoso; conviene descargar solo el archivo de cuantizacion deseado.

## Enlaces

- Hugging Face: https://huggingface.co/smoothovalrock/Nemotron-Cascade-3-30B-A3B-Plato-v1-Heretic-Uncensored-GGUF
- Modelo base: https://huggingface.co/nvidia/Nemotron-Labs-Cascade-3-30B-A3B
- Coleccion Plato Distills: https://huggingface.co/collections/smoothovalrock/plato-token-efficient-qwen4-and-coding-distills-6b23bd1498a184edcbe58389
- Hermano "Stock Safety": https://huggingface.co/smoothovalrock/Nemotron-Cascade-3-30B-A3B-Plato-v1-Coding-GGUF
- Hermano Muse-Glimmer: https://huggingface.co/smoothovalrock/Muse-Glimmer-1.5-30B-Plato-v2-Heretic-Uncensored-GGUF
- Hermano Qwen4: https://huggingface.co/smoothovalrock/Qwen4-35B-A3B-Plato-v5-Heretic-Uncensored-GGUF
- GitHub del proyecto: https://github.com/Clifford-Swartz/platos-key
- Licencia OpenMDW-1.1: https://openmdw.ai/license/1-1/

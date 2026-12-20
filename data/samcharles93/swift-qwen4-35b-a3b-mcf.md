# samcharles93/Swift-Qwen4-35B-A3B-MCF

## Resumen

Swift-Qwen4-35B-A3B-MCF es una build cuantizada en formato MCF (Model Container Format) del modelo ukisai/Swift-Qwen4-35B-A3B, un finetune de Qwen/Qwen4-35B-A3B. La publica el usuario samcharles93 y esta pensada para ejecutarse con Mantle, un runtime propio del mismo autor. El modelo combina atencion hibrida (lineal y completa), una arquitectura MoE enrutada y embeddings n-gram por capa con cuantizacion zero-copy (PLE), con soporte multimodal de imagen y texto.

El objetivo de esta build es reducir el peso del modelo original en BF16 (105,87 GiB) hasta 32,53 GiB mediante cuantizacion mixta calibrada, manteniendo intactos en BF16 los pesos de vision, MTP, routers, normas y tensores de control. La cuantizacion se ha guiado por importancia de activaciones y calibracion GPTQ sobre 131.072 tokens, con un presupuesto de payload cuantizado de 31.522.504.704 bytes. Frente al BF16 original, la perdida medida es de KL medio 0,02845 y una tasa de acuerdo top-1 del 94,08% sobre 16.383 posiciones de validacion.

Es relevante porque permite desplegar un MoE de 35B parametros totales y 3B activos en hardware mucho mas modesto que el original, con una degradacion de perplejidad muy contenida (5,5817 frente a 5,5494 en BF16), aunque con la dependencia fuerte del runtime Mantle para cargar el formato MCF.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE enrutada con atencion hibrida (lineal/completa) y embeddings n-gram por capa (PLE); multimodal imagen-texto |
| Parametros totales | 35B (segun nombre del modelo); parametros exactos no disponibles |
| Parametros activos | 3B (segun nombre del modelo, sufijo A3B) |
| Longitud de contexto | 131.072 tokens (segun nombre de la build `mixed-131k` y calibracion sobre 131K tokens) |
| Tipos de cuantizacion | Mixta calibrada: nq4-64, nq4-32, q8 y bf16 (keep) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | MCF v1.4 (`aligned64`), fichero unico `Swift-Qwen4-35B-A3B.mixed-131k.mcf` (32,53 GiB) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer MoE enrutado con atencion hibrida que mezcla atencion lineal y atencion completa, complementado con embeddings n-gram por capa (PLE) que se ejecutan en modo zero-copy y cuantizado. Incluye ademas cabezas de vision (`visual.*`) y modulos MTP (`mtp.*`), lo que confirma su naturaleza multimodal y su soporte de prediccion multi-token. El finetune ukisai/Swift-Qwen4-35B-A3B parte de Qwen/Qwen4-35B-A3B (commit `1b5a2e9eaf9d57d36a89038e9dfcf17cf603e10f`), aunque no se detallan en la informacion disponible los datos de entrenamiento, el numero de tokens ni si hubo RLHF o DPO.

La cuantizacion de esta build MCF se ha realizado sobre los 105,87 GiB del contenedor BF16 original con puntuacion guiada por importancia y calibracion GPTQ sobre 131.072 tokens. La asignacion de precision es la siguiente: expertos MoE enrutados `gate_up_proj` en nq4-64 (10,62 GiB), `down_proj` en nq4-32 (5,62 GiB), embeddings PLE en nq4-32 (10,73 GiB), proyecciones densas en q8 (1,83 GiB), `embed_tokens` en q8 (0,50 GiB), y pesos `mtp.*` (1,60 GiB) y `visual.*` (0,83 GiB) mantenidos en BF16 junto con routers, normas, hyper-connections y tensores de control (0,71 GiB). En total, 1.466 tensores: 462 cuantizados y 1.004 en precision original. Los formatos nq4 usan una tabla no uniforme de 16 niveles con escalas BF16 por grupo y retroalimentacion de error GPTQ; q8 es cuantizacion simetrica por bloques de 8 bits.

## Capacidades

- Generacion de texto conversacional en formato multi-turno (tag `conversational`).
- Comprension de imagen y texto combinados (pipeline `image-text-to-text`).
- Razonamiento y generacion de codigo (el ejemplo de la model card ejecuta una peticion de busqueda binaria iterativa en Rust).
- Soporte de contexto largo de hasta 131.072 tokens.
- Capacidad multimodal derivada de los pesos `visual.*` mantenidos en BF16.
- Soporte de prediccion multi-token mediante los modulos `mtp.*`.
- Ejecucion en CPU y CUDA a traves de Mantle, incluyendo atencion hibrida y PLE cuantizado zero-copy.
- Tool calling, function calling, uso de agentes y capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Asistente conversacional multimodal en local: el modelo puede recibir imagenes y texto y mantener conversaciones multi-turno con hasta 131K tokens de contexto, lo que permite adjuntar documentos largos o varias imagenes en una misma sesion sin recortar historial.
- Generacion de codigo asistida en estaciones de trabajo: con 3B parametros activos y 32,53 GiB de pesos cuantizados, se puede ejecutar en una GPU de gama alta de consumo o en una workstation con CUDA, integrandose en editores o CLI mediante el runtime Mantle.
- Analisis de documentos extensos con imagenes: la ventana de 131K tokens y la torre de vision permiten procesar informes, facturas o articulos con figuras en una sola pasada, extrayendo resumenes y respuestas citando el contenido.
- Prototipado de agentes con prediccion multi-token: los modulos MTP en BF16 permiten decodificacion especulativa para reducir latencia en flujos de varios pasos, util en pipelines de agentes que encadenan llamadas.
- Evaluacion de tecnicas de cuantizacion: la build incluye mapa de precision por grupo, estadisticas KL y hashes BLAKE3/SHA-256, lo que la convierte en un caso de estudio reproducible para investigar cuantizacion mixta calibrada en MoE.
- Despliegue en entornos con VRAM limitada: al reducir de 105,87 GiB a 32,53 GiB, permite servir el modelo en GPUs de 48 GB (A6000, L40S, A40) o incluso en configuraciones multi-GPU mas pequenas, donde el BF16 original no cabria.
- Investigacion sobre atencion hibrida y PLE: al mantener intactos routers, normas y modulos de vision, sirve para comparar el efecto de la cuantizacion sobre componentes especificos sin alterar la topologia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. La model card solo reporta metricas de fidelidad de la cuantizacion frente al contenedor BF16 original, medidas con `mantle compare` sobre 16.383 posiciones retenidas de `swift-eval.txt`:

| Variante | Tamano | KL medio | KL mediana | KL p99 | KL max | Acuerdo top-1 | PPL BF16 | PPL modelo |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| mixed-131k | 32,53 GiB | 0,02845 | 0,00798 | 0,34795 | 3,14184 | 94,08% | 5,5494 | 5,5817 |

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 32,5 GiB solo para pesos; con cache KV y overhead del runtime, se recomienda un minimo de 40-48 GB de VRAM para contexto largo, y bastante menos para contextos cortos.
- GPU recomendadas: A6000 (48 GB), L40S (48 GB), A40 (48 GB), A100 (40/80 GB), H100 (80 GB). En GPUs de 24 GB (RTX 4090, RTX 3090) no cabe la build completa en VRAM; seria necesario descargar capas a RAM o usar una build mas agresiva, no disponible aqui.
- Cabe en consumer GPU: no en RTX 4090 ni RTX 3090 con la build actual; si en GPUs profesionales de 48 GB.
- Opciones de despliegue: el formato MCF requiere Mantle (backend CUDA o CPU). No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput estimados: no disponible. La presencia de modulos MTP en BF16 sugiere que Mantle puede aprovechar decodificacion especulativa, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Swift-Qwen4-35B-A3B-MCF (esta build) | 35B totales / 3B activos | 131.072 | MCF v1.4 | Apache 2.0 | Cuantizacion mixta calibrada, requiere Mantle |
| ukisai/Swift-Qwen4-35B-A3B (base) | 35B totales / 3B activos | no disponible | safetensors (BF16) | Apache 2.0 | Modelo original sin cuantizar, 105,87 GiB en BF16 |
| Qwen/Qwen4-35B-A3B | 35B totales / 3B activos | no disponible | safetensors | Apache 2.0 | Modelo fundacional del que deriva el finetune |

## Limitaciones y advertencias

- Dependencia fuerte de Mantle: el formato MCF v1.4 no es compatible con ecosistemas estandar como transformers, vLLM o llama.cpp, lo que limita su portabilidad.
- La cuantizacion introduce una perdida medible: acuerdo top-1 del 94,08% y aumento de perplejidad de 5,5494 a 5,5817; en tareas sensibles puede haber degradacion adicional no capturada por KL.
- El KL maximo (3,14184) indica que existen posiciones concretas con divergencia alta respecto al BF16, relevante en generacion de codigo o matematicas.
- Sesgos conocidos: no disponible.
- Riesgo de alucinacion: no documentado en la model card; aplican los riesgos habituales de modelos conversacionales de 35B.
- Idiomas soportados: no disponible, por lo que no se garantiza cobertura multilingue mas alla del ingles.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones heredadas del finetune ukisai y del modelo Qwen original.
- El repositorio tiene 0 descargas y 0 likes y fue creado en 2026-12-20, por lo que no existe validacion comunitaria ni soporte contrastado.
- No se documentan datos de entrenamiento ni proceso de alineacion (RLHF/DPO) del finetune intermedio, lo que dificulta evaluar su comportamiento en dominios especificos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/samcharles93/Swift-Qwen4-35B-A3B-MCF
- Modelo base (finetune): https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B
- Modelo fundacional: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio Mantle: https://github.com/samcharles93/mantle
- Especificacion del formato MCF: https://github.com/samcharles93/mantle/blob/main/model-container-file.md
- Releases de Mantle: https://github.com/samcharles93/mantle/releases
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0

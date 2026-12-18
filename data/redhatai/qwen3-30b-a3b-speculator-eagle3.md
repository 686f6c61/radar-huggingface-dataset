# RedHatAI/Qwen3-30B-A3B-speculator.eagle3

## Resumen

Qwen3-30B-A3B-speculator.eagle3 es un modelo "speculator" (borrador) desarrollado por RedHatAI para acelerar la inferencia del modelo Qwen3-30B-A3B mediante decodificacion especulativa con el algoritmo EAGLE-3. No es un modelo generativo autonomo: es un drafter ligero de 522 millones de parametros que propone tokens candidatos que el verificador (Qwen3-30B-A3B) valida en paralelo, reduciendo la latencia por token generado sin alterar la distribucion de salida del modelo base.

El modelo se distribuye con la libreria `speculators` (integrada en el ecosistema vLLM) y esta entrenado especificamente para el modo de razonamiento de Qwen3-30B-A3B, con las etiquetas think activadas. Su relevancia practica es directa: permite desplegar Qwen3-30B-A3B en produccion con un incremento de throughput significativo a cambio de una huella de memoria adicional muy pequena (1,9 GB de repositorio frente a decenas de GB del verificador).

La ficha describe un componente de infraestructura de inferencia, no un asistente generalista; su evaluacion debe centrarse en la longitud de aceptacion de borradores y en la compatibilidad con el stack vLLM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Eagle3Speculator (borrador para decodificacion especulativa EAGLE-3) |
| Parametros totales | 522.152.832 |
| Parametros activos | no disponible (no es MoE; el verificador asociado Qwen3-30B-A3B si es MoE con 30B totales y 3B activos) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; el modelo base admite cuantizacion, el speculator no documenta esquemas propios) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |
| Modelo verificador | Qwen/Qwen3-30B-A3B |
| Algoritmo | EAGLE-3 (paper arXiv:2503.01840) |
| Libreria | speculators (vLLM) |
| Tamano del repositorio | 1,9 GB |
| Fecha de publicacion | 12/03/2026 (version 1.0) |

## Arquitectura y entrenamiento

El modelo implementa la arquitectura `Eagle3Speculator`, un borrador de una sola etapa disenado para el algoritmo EAGLE-3 de decodificacion especulativa. En este esquema, el drafter predice varios tokens futuros de forma autoregresiva y el verificador (Qwen3-30B-A3B) los valida en una sola pasada forward, aceptando el prefijo coincidente. EAGLE-3 se caracteriza por reutilizar caracteristicas ocultas de multiples capas del verificador y por un entrenamiento multi-etapa que mejora la tasa de aceptacion frente a EAGLE-2.

El entrenamiento se realizo con la libreria `speculators` (proyecto de vLLM) sobre una mezcla de los datasets Magpie-Align/Magpie-Pro-300K-Filtered y HuggingFaceH4/ultrachat_200k. Las respuestas de entrenamiento se generaron con Qwen/Qwen3-235B-A22B en modo razonamiento, y el speculator se entreno con las etiquetas think activadas, de modo que su comportamiento esta alineado con el modo de razonamiento de Qwen3-30B-A3B. No se documenta el numero exacto de tokens de entrenamiento ni si hubo fases de RLHF o DPO, que en un drafter de este tipo no son habituales. Se recomienda usar la plantilla de chat de Qwen3-30B-A3B y el endpoint `/chat/completions`.

## Capacidades

- Generacion de borradores de tokens para decodificacion especulativa EAGLE-3 sobre Qwen3-30B-A3B.
- Aceleracion de inferencia sin modificar la distribucion de salida del verificador (el muestreo final lo decide el modelo base).
- Entrenado para el modo de razonamiento (etiquetas think) de Qwen3-30B-A3B; existe una variante separada para uso no razonador (`RedHatAI/Qwen3-30B-A3B-Instruct-2507-speculator.eagle3`).
- Soporte de multiples tokens especulativos por paso (`num_speculative_tokens` configurable; los benchmarks usan k=1 a k=5).
- Integracion nativa con vLLM mediante `--speculative-config` con `method: eagle3`.
- No es un modelo de chat ni de generacion autonoma: no debe invocarse directamente como generador de texto.
- Capacidades multilingues, tool calling, agentes o vision: no disponibles en el speculator (dependen del verificador Qwen3-30B-A3B).

## Casos de uso

- Servicio de chat con Qwen3-30B-A3B en produccion: desplegar el verificador con `--speculative-config` apuntando a este speculator para reducir la latencia por token en cargas interactivas, manteniendo la calidad del modelo base.
- Generacion de codigo asistida: en tareas tipo HumanEval la longitud de aceptacion alcanza 3,44 tokens con k=5, lo que se traduce en una aceleracion apreciable en completado de codigo donde los borradores aciertan con frecuencia.
- Razonamiento matematico de multiples pasos: es el dominio con mejor aceptacion (3,70 con k=5), adecuado para pipelines que generan cadenas de razonamiento largas con etiquetas think.
- RAG en produccion: con 2,97 tokens de aceptacion a k=5 en el conjunto `rag`, el speculator es util en sistemas de preguntas y respuestas sobre documentos donde el contexto es largo y la generacion es densa.
- Resumen y traduccion por lotes: aunque la aceptacion es menor (2,51 y 2,87 a k=5 respectivamente), sigue aportando ganancias de throughput en procesamiento offline de gran volumen.
- Evaluacion comparativa de tecnicas de decodificacion especulativa: el modelo sirve como referencia reproducible para medir aceptacion y throughput con el benchmark `RedHatAI/speculator_benchmarks` y `guidellm`.

## Benchmarks y rendimiento

La model card publica longitudes de aceptacion (numero medio de tokens aceptados por paso de verificacion) para distintos valores de `k` (numero de tokens especulativos propuestos). Configuracion: vLLM 0.15.0, temperatura 0,0, 8 GPU con tensor parallel 8, `--no-enable-prefix-caching`, `--max-num-seqs 64`, `--enforce-eager`, datos de `RedHatAI/speculator_benchmarks`.

| Dataset | k=1 | k=2 | k=3 | k=4 | k=5 |
|---|---|---|---|---|---|
| HumanEval | 1,81 | 2,44 | 2,90 | 3,21 | 3,44 |
| math_reasoning | 1,84 | 2,50 | 3,02 | 3,41 | 3,70 |
| qa | 1,69 | 2,15 | 2,44 | 2,61 | 2,72 |
| question | 1,76 | 2,32 | 2,71 | 2,93 | 3,09 |
| rag | 1,74 | 2,25 | 2,60 | 2,82 | 2,97 |
| summarization | 1,66 | 2,05 | 2,30 | 2,43 | 2,51 |
| translation | 1,72 | 2,21 | 2,53 | 2,74 | 2,87 |

No se publican resultados de benchmarks de calidad (MMLU, GSM8K, etc.) porque el speculator no genera respuestas finales: la calidad la determina Qwen3-30B-A3B.

## Requisitos de hardware

- Memoria adicional del speculator: aproximadamente 1,9 GB en safetensors (522 M de parametros en BF16/FP16), sumados a la memoria del verificador Qwen3-30B-A3B.
- VRAM total: dominada por el verificador. Qwen3-30B-A3B es un MoE de 30B totales y 3B activos; en BF16 requiere del orden de 60 GB de pesos, por lo que no cabe en una GPU consumer de 24 GB sin cuantizacion.
- GPU recomendadas: H100/A100 de 80 GB para el verificador en BF16; configuraciones multi-GPU con tensor parallel (los benchmarks usan 8 GPU con `-tp 8`). El speculator en si es ligero y puede residir en cualquier GPU del grupo.
- GPU consumer: el speculator cabe en cualquier GPU moderna, pero el par completo (verificador + speculator) solo es viable en consumer con cuantizacion agresiva del verificador (por ejemplo, GGUF Q4) y siempre que el runtime soporte EAGLE-3 sobre ese formato; no documentado.
- Opciones de despliegue: vLLM (soporte nativo de EAGLE-3 mediante `--speculative-config`), con la libreria `speculators`. No se documenta soporte en llama.cpp, Ollama ni TGI.
- Latencia y throughput: no se publican cifras absolutas de tokens por segundo; solo longitudes de aceptacion. La aceleracion esperada es aproximadamente proporcional a la longitud de aceptacion dividida por el coste de verificar el bloque.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Verificador asociado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RedHatAI/Qwen3-30B-A3B-speculator.eagle3 | Drafter EAGLE-3 (razonamiento) | 522 M | Qwen3-30B-A3B | apache-2.0 | Hugging Face, vLLM |
| RedHatAI/Qwen3-30B-A3B-Instruct-2507-speculator.eagle3 | Drafter EAGLE-3 (no razonamiento) | no disponible | Qwen3-30B-A3B-Instruct-2507 | apache-2.0 | Hugging Face, vLLM |
| Borradores EAGLE-3 de la comunidad para Qwen3-30B-A3B | Drafter EAGLE-3 | no disponible | Qwen3-30B-A3B | variable | Hugging Face |
| Decodificacion especulativa con modelo draft independiente (p. ej., un modelo pequeno de Qwen) | Drafter generico | variable | Qwen3-30B-A3B | variable | vLLM |

La ventaja del speculator de RedHatAI frente a usar un modelo pequeno como draft independiente es una mayor tasa de aceptacion con menor coste computacional por token propuesto, al reutilizar caracteristicas ocultas del verificador. No hay datos publicados en la informacion disponible para comparar numericamente con alternativas.

## Limitaciones y advertencias

- No es un modelo autonomo: usarlo directamente como generador de texto produce salidas sin sentido; debe emparejarse con Qwen3-30B-A3B.
- Entrenado con etiquetas think activadas: su eficiencia puede degradarse si se usa con el verificador en modo no razonamiento; para ese caso existe la variante Instruct-2507.
- Depende de la plantilla de chat de Qwen3-30B-A3B y del endpoint `/chat/completions`; otros formatos de prompt pueden reducir la aceptacion.
- La aceleracion real depende de la carga: con `k=5` en tareas de resumen la aceptacion es solo 2,51, por lo que la ganancia es menor que en razonamiento matematico (3,70).
- Requiere versiones recientes de vLLM con soporte EAGLE-3 (los benchmarks usan 0.15.0); versiones anteriores no cargaran la configuracion.
- Licencia apache-2.0 permisiva para uso comercial, pero el verificador Qwen3-30B-A3B tiene su propia licencia que debe verificarse por separado.
- Riesgo de alucinacion y sesgos: heredados del verificador, no del speculator; el speculator no altera la distribucion de salida si la verificacion es correcta.
- No se documentan idiomas soportados ni longitud de contexto del speculator; estan acotados por el verificador.
- El modelo tiene pocas descargas (173) y cero likes en el momento de la consulta: ecosistema de adopcion limitado y poca validacion externa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/RedHatAI/Qwen3-30B-A3B-speculator.eagle3
- Modelo verificador: https://huggingface.co/Qwen/Qwen3-30B-A3B
- Variante no razonamiento: https://huggingface.co/RedHatAI/Qwen3-30B-A3B-Instruct-2507-speculator.eagle3
- Paper EAGLE-3: https://arxiv.org/abs/2503.01840
- Libreria speculators: https://github.com/vllm-project/speculators
- Dataset Magpie-Pro-300K-Filtered: https://huggingface.co/datasets/Magpie-Align/Magpie-Pro-300K-Filtered
- Dataset UltraChat 200k: https://huggingface.co/datasets/HuggingFaceH4/ultrachat_200k
- Datos de benchmark: https://huggingface.co/datasets/RedHatAI/speculator_benchmarks

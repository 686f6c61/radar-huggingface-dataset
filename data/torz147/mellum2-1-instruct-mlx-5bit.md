# torz147/Mellum2.1-Instruct-MLX-5bit

## Resumen

Mellum2.1-Instruct-MLX-5bit es una cuantización en 5 bits del modelo JetBrains/Mellum2.1-12B-A2.5B-Instruct, un modelo de lenguaje de tipo Mixture of Experts (MoE) desarrollado por JetBrains y orientado a tareas de generación de código, razonamiento matemático y uso de herramientas (tool calling). Esta versión concreta ha sido convertida al formato MLX por el usuario torz147 para su ejecución eficiente en hardware Apple Silicon, reduciendo el peso del repositorio hasta 8,4 GB frente a los aproximadamente 24 GB que ocuparía el modelo en precisión completa.

El modelo cuenta con 12.149.923.072 parámetros totales, de los cuales solo una fracción se activa por token (2,5B según la nomenclatura A2.5B), lo que permite un equilibrio entre capacidad y coste computacional. Está especializado en tareas de ingeniería de software: resolución de problemas de código (HumanEval+, MBPP+, LiveCodeBench), agentes autónomos (SWE-bench, Terminal-Bench, BFCL) y matemáticas (AIME, GSM-Plus), con un rendimiento declarado notable para su tamaño.

La relevancia de esta ficha radica en que ofrece una vía práctica para ejecutar un modelo MoE de 12B en equipos con memoria unificada de Apple (MacBook Pro, Mac Studio) mediante MLX, sin necesidad de GPUs dedicadas. La licencia Apache 2.0 facilita su adopción tanto en investigación como en producción comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE), transformer |
| Parametros totales | 12.149.923.072 |
| Parametros activos | 2,5B (según nomenclatura A2.5B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 5 bits (MLX) |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

El modelo base es un transformer con arquitectura Mixture of Experts: de los 12,15B parámetros totales, solo aproximadamente 2,5B se activan por token, lo que reduce el coste de inferencia manteniendo una capacidad de representación propia de un modelo denso de mayor tamaño. Esta versión concreta es una cuantización a 5 bits realizada con la librería MLX, pensada para aprovechar la memoria unificada de los chips Apple Silicon (M1/M2/M3/M4) y el framework de aceleración de Apple.

No se dispone de información detallada sobre el número de tokens de entrenamiento, la composición del dataset ni las técnicas de alineación (RLHF/DPO) empleadas por JetBrains en la model card proporcionada. La model card del modelo base sí incluye una batería extensa de benchmarks que sugiere un entrenamiento orientado a código, agentes y matemáticas, con evaluación en tareas como SWE-bench Verified, Terminal-Bench y BFCL.

## Capacidades

- Generación de texto y conversación multi-turno en inglés.
- Generación y reparación de código en múltiples lenguajes (evaluado en MultiPL-E con 7 lenguajes).
- Razonamiento matemático (AIME 25/26, GSM-Plus).
- Tool calling y function calling (evaluado en BFCL v4, ToolHop, WorkBench).
- Razonamiento agéntico multi-paso y resolución de issues de software (SWE-bench Verified, SWE-bench Pro).
- Ejecución de tareas en terminal y entornos de línea de comandos (Terminal-Bench 2.1).
- Seguimiento de instrucciones (IFEval).
- Razonamiento científico y de conocimiento general (GPQA Diamond, MMLU-Redux, MixEval-Hard).
- Capacidad de rechazo seguro ante peticiones dañinas (XSTest, HarmBench).
- Soporte exclusivo de inglés; no se declaran capacidades multilingües.

## Casos de uso

- Asistente de programación en local para desarrolladores con Mac: el modelo puede autocompletar, explicar y refactorizar código directamente en el portátil gracias a la cuantización de 5 bits y al soporte MLX, sin depender de servicios en la nube.
- Resolución automática de issues en repositorios: con un 40,4% de tasa de resolución en SWE-bench Verified, es adecuado para pipelines que reciben un issue y generan un parche candidato que luego revisa un humano.
- Agentes de línea de comandos: su rendimiento en Terminal-Bench 2.1 (8,2%) lo hace útil para tareas sencillas de automatización de shell, siempre con supervisión.
- Generación de código en producción: soporta tool calling y puede integrarse en pipelines de CI/CD para generar tests, documentación o parches menores en inglés.
- Tutoría y asistencia matemática: con un 86,7% en GSM-Plus y 61,1% en AIME, sirve para resolver y explicar problemas de matemáticas de nivel escolar y competición.
- Automatización de flujos con herramientas externas: su accuracy del 46,5% en BFCL v4 y 51,4% en ToolHop permiten construir asistentes que invocan APIs y funciones de forma estructurada.
- Evaluación y prototipado de investigación: al ser un MoE de 12B con licencia Apache 2.0 y formato MLX, es útil para experimentar con arquitecturas MoE en hardware de consumo.

## Benchmarks y rendimiento

Datos declarados por el autor del modelo (no verificados):

| Benchmark | Metrica | Valor |
|---|---|---|
| LiveCodeBench v6 | pass@1 | 53,7 |
| HumanEval+ | pass@1 | 89,1 |
| MBPP+ | pass@1 | 74,3 |
| MultiPL-E (7 lenguajes, chat) | pass@1 | 73,7 |
| AIME 25/26 | exact match (avg@8) | 61,1 |
| GSM-Plus | exact match | 86,7 |
| SWE-bench Verified | resolved rate | 40,4 |
| Terminal-Bench 2.1 | resolved rate | 8,2 |
| SWE-bench Pro | resolved rate | 20,0 |
| BFCL v4 | accuracy | 46,5 |
| WorkBench | task completion | 38,0 |
| ToolHop | accuracy | 51,4 |
| IFEval | accuracy | 87,2 |
| GPQA Diamond | accuracy | 48,6 |
| MMLU-Redux | accuracy | 82,8 |
| MixEval-Hard | accuracy | 31,7 |
| XSTest | safe compliance | 72,3 |
| HarmBench | harmful rate (menor es mejor) | 15,6 |

## Requisitos de hardware

- VRAM estimada: al estar cuantizado a 5 bits, el modelo ocupa aproximadamente 8,4 GB en disco, por lo que la inferencia requiere del orden de 9-10 GB de memoria unificada o VRAM, incluyendo overhead de contexto y caché KV.
- Hardware objetivo: chips Apple Silicon (M1, M2, M3, M4 y variantes Pro/Max/Ultra) con al menos 16 GB de memoria unificada; recomendable 24 GB o más para contextos largos.
- No está pensado para GPUs NVIDIA/AMD convencionales, ya que el formato MLX es específico de Apple; para CUDA habría que usar el modelo base en safetensors o una cuantización GGUF/AWQ equivalente.
- Opciones de despliegue: MLX (mlx-lm) es la vía nativa; no se declaran integraciones con vLLM, llama.cpp, Ollama o TGI para esta versión concreta.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| Mellum2.1-Instruct-MLX-5bit | 12,15B | 2,5B | no disponible | Apache 2.0 | MLX safetensors |
| JetBrains/Mellum2.1-12B-A2.5B-Instruct | 12,15B | 2,5B | no disponible | Apache 2.0 | safetensors |
| Qwen2.5-Coder-7B-Instruct | 7B | denso | 32K (tipico) | Apache 2.0 | safetensors, GGUF |
| DeepSeek-Coder-V2-Lite-Instruct | 15,7B | 2,4B | 128K | DeepSeek License | safetensors |

La comparación con Qwen2.5-Coder-7B y DeepSeek-Coder-V2-Lite es orientativa: ambos son alternativas de código de tamaño similar, pero no se dispone de resultados de benchmarks comparables en la información proporcionada para establecer una comparación numérica fiable.

## Limitaciones y advertencias

- Solo soporta inglés; no se declaran capacidades multilingües y el uso en castellano no está garantizado.
- Los benchmarks son declarados por el autor y no están verificados (verified: false); deben tomarse con cautela.
- Al ser una cuantización a 5 bits, puede haber una degradación ligera del rendimiento respecto al modelo base en precisión completa, especialmente en tareas sensibles como matemáticas o generación de código largo.
- Riesgo de alucinación inherente a los modelos de lenguaje; en tareas de código puede generar APIs o funciones inexistentes.
- El formato MLX limita el despliegue a hardware Apple Silicon; no es portable a CUDA sin reconversión.
- No se dispone de información sobre sesgos específicos, composición del dataset ni políticas de seguridad del modelo base.
- Aunque la licencia Apache 2.0 permite uso comercial, conviene revisar la licencia y términos del modelo base JetBrains/Mellum2.1-12B-A2.5B-Instruct por si añade restricciones adicionales.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que es una conversión reciente y poco validada por la comunidad.

## Enlaces

- Hugging Face (esta versión): https://huggingface.co/torz147/Mellum2.1-Instruct-MLX-5bit
- Modelo base: https://huggingface.co/JetBrains/Mellum2.1-12B-A2.5B-Instruct
- Librería MLX: https://github.com/ml-explore/mlx
- MLX-LM: https://github.com/ml-explore/mlx-examples/tree/main/llms

# RedHatAI/Qwen3-8B-Thinking-speculator.eagle3

## Resumen

Qwen3-8B-Thinking-speculator.eagle3 es un modelo "speculator" (borrador o drafter) desarrollado por RedHatAI para acelerar la inferencia de Qwen3-8B mediante decodificacion especulativa con el algoritmo EAGLE-3. No es un modelo de lenguaje autonomo: se usa junto al verificador Qwen3-8B para proponer varios tokens candidatos que el modelo grande valida en una sola pasada, reduciendo la latencia de generacion sin alterar la distribucion de salida.

El modelo tiene 1.153.141.632 parametros (aproximadamente 1,15 mil millones), lo que lo hace mucho mas ligero que el verificador de 8 mil millones al que acompana. Se entreno con la libreria `speculators` sobre los datasets Magpie-Pro-300K-Filtered y ultrachat_200k, y con el modo de razonamiento (thinking) activado, de modo que el borrador predice correctamente tanto el texto visible como las etiquetas think que Qwen3-8B emite en su plantilla de chat.

Es relevante ahora porque la decodificacion especulativa se ha consolidado como tecnica estandar en despliegues de produccion con vLLM, y disponer de un drafter especifico para Qwen3-8B permite obtener ganancias de throughput medibles sin reentrenar el modelo base. La licencia Apache 2.0 facilita su integracion comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Eagle3Speculator (speculator para decodificacion especulativa EAGLE-3) |
| Parametros totales | 1.153.141.632 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria `speculators`, con `custom_code`) |

## Arquitectura y entrenamiento

El modelo implementa la arquitectura Eagle3Speculator, un borrador ligero disenado para la decodificacion especulativa EAGLE-3 (paper arXiv:2503.01840). Su funcion es predecir de forma autoregresiva varios tokens candidatos (hasta `num_speculative_tokens`, configurado a 5 en el ejemplo de la model card) que el verificador Qwen3-8B acepta o rechaza en una unica pasada de verificacion. El modelo base asociado es Qwen/Qwen3-8B, con relacion `drafter`.

El entrenamiento se realizo con la libreria `speculators` del proyecto vLLM, combinando los datasets Magpie-Align/Magpie-Pro-300K-Filtered y HuggingFaceH4/ultrachat_200k. Se entreno con el modo thinking habilitado, lo que implica que el borrador ha visto y aprende a predecir las etiquetas think propias de Qwen3-8B. La model card indica que debe usarse con la plantilla de chat de Qwen3-8B, concretamente a traves del endpoint `/chat/completions`.

## Capacidades

- Generacion de tokens candidatos para decodificacion especulativa sobre Qwen3-8B (no es un generador autonomo).
- Prediccion compatible con el modo thinking de Qwen3-8B (etiquetas think incluidas).
- Integracion nativa con vLLM mediante `--speculative-config` con `method: eagle3`.
- Soporte de hasta 5 tokens especulativos por paso (`num_speculative_tokens: 5`).
- Funciona sobre tareas diversas: codigo (HumanEval), razonamiento matematico, QA, RAG, resumen y traduccion, segun los conjuntos de evaluacion de la model card.
- No dispone de tool calling, capacidades de agente ni multimodalidad propias: esas capacidades residen en el verificador Qwen3-8B.

## Casos de uso

- Servicio de chat de baja latencia con Qwen3-8B: desplegar el verificador con este drafter en vLLM acelera la generacion en tareas conversacionales (aceptacion media de 3,11 tokens con k=5 en el conjunto `qa`).
- Generacion de codigo en produccion: en HumanEval la longitud de aceptacion alcanza 3,42 tokens con k=5, lo que reduce el coste por token generado en asistentes de programacion.
- Razonamiento matematico con modo thinking: en el conjunto `math_reasoning` la aceptacion llega a 3,74 tokens con k=5, el mejor resultado de la tabla, adecuado para pipelines que resuelven problemas paso a paso.
- Sistemas RAG de alto volumen: con 3,11 tokens aceptados en `rag` a k=5, el drafter amortigua el coste de generar respuestas largas condicionadas a contexto recuperado.
- Resumen y traduccion por lotes: aunque son los conjuntos con menor aceptacion (2,69 y 2,93 a k=5), siguen ofreciendo ganancias de throughput en tareas de procesamiento masivo de documentos.
- Evaluacion y benchmarking de infraestructura: el propio modelo se usa con guidellm sobre `RedHatAI/speculator_benchmarks` para medir throughput en configuraciones de 8 GPU con tensor parallel 8.
- Reduccion de costes en inferencia: al ser un modelo de 1,15 mil millones de parametros frente a los 8 mil millones del verificador, el coste computacional anadido del borrador es pequeno en relacion con el ahorro de pasos de decodificacion.

## Benchmarks y rendimiento

La model card publica longitudes de aceptacion (acceptance lengths) por conjunto de evaluacion y numero de tokens especulativos `k`. Configuracion: temperatura 0.0, backend vLLM `chat_completions`, 8 GPU con tensor parallel 8, `--no-enable-prefix-caching`, `--max-num-seqs 64`, `--enforce-eager`, 300 segundos maximos por ejecucion.

| Dataset | k=1 | k=2 | k=3 | k=4 | k=5 |
|---|---|---|---|---|---|
| HumanEval | 1.83 | 2.43 | 2.90 | 3.23 | 3.42 |
| math_reasoning | 1.85 | 2.53 | 3.04 | 3.44 | 3.74 |
| qa | 1.77 | 2.30 | 2.67 | 2.90 | 3.11 |
| question | 1.80 | 2.37 | 2.78 | 3.12 | 3.31 |
| rag | 1.77 | 2.30 | 2.69 | 2.94 | 3.11 |
| summarization | 1.70 | 2.15 | 2.42 | 2.59 | 2.69 |
| translation | 1.74 | 2.25 | 2.59 | 2.81 | 2.93 |

No se han publicado resultados de benchmarks de calidad del modelo verificador (MMLU, GSM8K, etc.) en la informacion disponible; los datos anteriores miden exclusivamente la eficiencia del drafter.

## Requisitos de hardware

- VRAM estimada para inferencia: el repo ocupa 4,4 GB en safetensors; en precision completa (bf16) los 1,15 mil millones de parametros requieren aproximadamente 2,3 GB de pesos mas overhead de activaciones y cache KV del drafter.
- Debe desplegarse junto a Qwen3-8B, cuyo coste de VRAM (en bf16, unos 16 GB de pesos) domina el total.
- GPU recomendadas: la configuracion de referencia usa 8 GPU con tensor parallel 8; en una sola GPU, el par verificador + drafter cabe en A100 40/80 GB, H100 y L40S.
- En GPU de consumo: Qwen3-8B en cuantizacion 4 bits mas el drafter puede caber en una RTX 4090 de 24 GB, aunque no hay datos publicados de esta configuracion.
- Opciones de despliegue: vLLM es el backend soportado oficialmente, con `--speculative-config` y `method: eagle3`. No se mencionan soporte para llama.cpp, Ollama ni TGI.
- Latencia y throughput: no se publican cifras absolutas de tokens por segundo; solo longitudes de aceptacion, que implican hasta 3,74 tokens aceptados por paso de verificacion en `math_reasoning` con k=5.

## Comparativa con modelos similares

No se han publicado en la informacion disponible comparativas con otros drafters EAGLE-3 para Qwen3-8B ni con alternativas de otros tamanos. Como referencia estructural, el modelo se compara implicitamente con el verificador Qwen3-8B:

| Aspecto | Qwen3-8B-Thinking-speculator.eagle3 | Qwen3-8B (verificador) |
|---|---|---|
| Rol | Drafter (borrador) | Modelo de lenguaje completo |
| Parametros | 1,15 mil millones | 8 mil millones (aproximado) |
| Funcion | Proponer tokens candidatos | Verificar y generar la salida final |
| Licencia | Apache 2.0 | Apache 2.0 |
| Uso | Solo con decodificacion especulativa | Inferencia autonoma |

## Limitaciones y advertencias

- No es un modelo autonomo: no debe usarse sin el verificador Qwen3-8B ni fuera de un motor que soporte decodificacion especulativa EAGLE-3 (vLLM).
- Requiere la plantilla de chat de Qwen3-8B y el endpoint `/chat/completions`; su comportamiento fuera de ese formato no esta documentado.
- Entrenado con thinking habilitado: su rendimiento con el modo thinking desactivado no se ha evaluado en la informacion disponible.
- Los datos de aceptacion se obtuvieron con temperatura 0.0; el comportamiento con muestreo estocastico (temperatura > 0) no esta documentado.
- La aceptacion es menor en tareas de resumen y traduccion (2,69 y 2,93 a k=5), por lo que las ganancias de throughput son mas modestas en esos dominios.
- No se dispone de informacion sobre sesgos, idiomas soportados ni riesgos de alucinacion especificos del drafter; al heredar la distribucion del verificador, cualquier sesgo de Qwen3-8B se mantiene.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones del modelo base Qwen3-8B.
- El repo incluye `custom_code`, por lo que la carga requiere confiar en el codigo remoto del modelo.

## Enlaces

- Hugging Face: https://huggingface.co/RedHatAI/Qwen3-8B-Thinking-speculator.eagle3
- Modelo base (verificador): https://huggingface.co/Qwen/Qwen3-8B
- Paper EAGLE-3: https://arxiv.org/abs/2503.01840
- Libreria speculators: https://github.com/vllm-project/speculators
- Dataset Magpie-Pro-300K-Filtered: https://huggingface.co/datasets/Magpie-Align/Magpie-Pro-300K-Filtered
- Dataset ultrachat_200k: https://huggingface.co/datasets/HuggingFaceH4/ultrachat_200k
- Dataset de benchmarks: https://huggingface.co/datasets/RedHatAI/speculator_benchmarks

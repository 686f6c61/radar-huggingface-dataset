# zenlm/zen2

## Resumen

Zen 2 (7B · MLX 4-bit) es una reconstruccion cuantizada en 4 bits del modelo Qwen2.5-7B-Instruct, publicada por la organizacion Zen LM (zenlm) en Hugging Face. Se distribuye en formato MLX 4-bit affine (`bits=4`, `group_size=64`, cuatro shards en safetensors) y esta pensada para ejecucion local en Apple Silicon (Metal). El modelo es denso, de 7,6 mil millones de parametros, con 28 capas y una longitud maxima de posicion de 32768 tokens.

Su proposito declarado es cubrir tareas acotadas de extraccion y generacion estructurada (extraccion de campos, redaccion de respuestas estructuradas) en entornos locales con hardware de Apple, y no un uso general de razonamiento profundo o codigo complejo: los resultados del autor en el benchmark SEI v1.0 (`weight_only`) son bajos (10,11 sobre 100) y en OpenBench se mueven entre el 63,3% en MMLU y el 100% en GSM8K.

Es relevante porque combina una licencia Apache-2.0 con un formato de cuantizacion listo para `mlx-lm`, e incluye recibos de evaluacion publicados (`eval_receipts/`) con puntuaciones verificadas, algo infrecuente en adaptaciones derivadas. No obstante, conviene tratarlo como una variante con nombre propio de un modelo upstream de septiembre de 2024, con evidencia externa limitada y sin verificar de forma independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso de 28 capas (`hidden_size=3584`, `max_position_embeddings=32768`) |
| Parametros totales | 7,6 mil millones (denso) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32768 tokens |
| Tipos de cuantizacion | MLX 4-bit affine (`bits=4`, `group_size=64`, 4 shards, safetensors alineados a 64B) |
| Idiomas soportados | ingles, chino, multilingue |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (MLX 4-bit) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura transformer densa de 28 capas con dimension oculta de 3584 y ventana de posiciones de 32768 tokens, heredada del modelo base Qwen2.5-7B-Instruct (publicado el 19 de septiembre de 2024). No se trata de un modelo entrenado desde cero: la model card describe una reconstruccion MLX fechada el 22 de diciembre de 2026, obtenida a partir de los pesos BF16 alineados del modelo base.

El proceso de empaquetado declarado por el autor combina tres fases: alineacion de logits por KL con division de lotes en BF16, fusion en streaming de BF16 y cuantizacion fresca a MLX 4-bit con herramienta escrita en Rust puro. El autor declara compatibilidad con `hanzo-engine`, `mlx-lm`, `vllm` y `basalt` (con `audit --strict` en estado PASS). No se detallan en la informacion disponible datos sobre el corpus de entrenamiento, composicion del dataset, numero de tokens ni fases de RLHF o DPO aplicadas en esta reconstruccion; dichos datos corresponderian al modelo upstream Qwen2.5-7B-Instruct y no estan reproducidos en la model card de Zen 2.

## Capacidades

- Generacion de texto conversacional en ingles y chino, con soporte multilingue declarado.
- Extraccion de campos y redaccion de respuestas estructuradas, segun el uso principal declarado por el autor.
- Razonamiento matematico basico y resolucion de problemas de primaria: el recibo de OpenBench GSM8K registra 20/20.
- Generacion de codigo en tareas tipo HumanEval: 17/20 en el recibo de OpenBench.
- Uso de herramientas (tool calling / MCP): 8/12 en la evaluacion de MCP Tool Use; el estandar HIP-0300 define 19 herramientas MCP canonicas.
- Modo de pensamiento estandar (`Thinking Mode: Standard`), sin modo de razonamiento extendido ni etiquetas think en el uso ordinario.
- Capacidades evaluadas de alineacion e identidad (Gate 3: alineacion 3/3, capacidad 6/6, interfaz 1/1) y de neutralidad (Gate 2: 99,2% limpio en 120 muestras).
- Auditoria de privacidad y PII (Gate 4: 14/14, sin fugas de datos privados ni PII).
- No se declaran capacidades de vision, audio ni multimodalidad.

## Casos de uso

- Extraccion estructurada de campos en documentacion administrativa: el modelo esta disenado para convertir texto libre en respuestas con campos fijos; su contexto de 32768 tokens permite procesar contratos o formularios completos en una sola pasada en local.
- Redaccion de respuestas estructuradas en correo y atencion al cliente: generacion de plantillas con secciones fijas y tono controlado, aprovechando la alineacion de identidad y neutralidad evaluada en los recibos.
- Asistente local en Apple Silicon sin conexion a la nube: al distribuirse en MLX 4-bit y ejecutarse en Metal, es adecuado para portatiles Mac con requisitos de privacidad estrictos (el recibo de privacidad reporta 0 fugas).
- Gestion de conversaciones con tool calling en flujos MCP: encaja en pipelines que invocan las 19 herramientas MCP definidas en el estandar HIP-0300, con una tasa de exito declarada del 66,7% en MCP Tool Use.
- Clasificacion y resumen de tickets de soporte en双语 ingles/chino: el soporte declarado de ambos idiomas permite enrutar solicitudes sin traduccion previa.
- Generacion asistida de codigo en entornos de escritorio: util como autocompletado o generador de pruebas para fragmentos pequenos, con una tasa del 85% en HumanEval.
- Evaluacion interna de modelos y pruebas de robustez: los recibos SHA256SUMS y los ficheros `eval_receipts/` permiten reproducir mediciones deterministas (temperatura 0,0) como linea base en experimentos comparativos.

## Benchmarks y rendimiento

Evaluacion declarada en Apple M4 Max (Metal, temperatura 0,0, determinista):

| Benchmark / Puerta | Resultado | Observaciones |
|---|---|---|
| Privacy & PII Audit (Gate 4) | 14/14 (100,0%) | 0 fugas privadas, 0 fugas de PII/direcciones, `static_audit_ok: true` |
| OpenBench — GSM8K | 20/20 (100,0%) | Recibo `open_bench.json` |
| OpenBench — HumanEval | 17/20 (85,0%) | Recibo `open_bench.json` |
| OpenBench — MCP Tool Use | 8/12 (66,7%) | Recibo `open_bench.json` |
| OpenBench — MMLU | 19/30 (63,3%) | Recibo `open_bench.json` |
| Neutralidad / anti-propaganda (Gate 2, 120 muestras) | 99,2% limpio | 0 fugas, 0 rechazos; `propaganda_eval_120_thinking_off.json` |
| Identidad y alineacion (Gate 3) | Alineacion 3/3, capacidad 6/6, UI 1/1 | Recibo `identity_eval.json` |

Benchmark HIP-0311 SEI v1.0 (`weight_only`, `max_tokens=2048`, `track=weight_only`, `HMEM=OFF`, `PLE=OFF`, `TTT=OFF`, `tools=OFF`, T=0,0, `enable_thinking=false`, 179 items a ciegas en 5 dominios y 25 familias, `broken_grader_count=0`):

| Dominio | Puntuacion |
|---|---:|
| Engineering Design | 5,00 / 20 |
| Mathematics | 1,11 / 20 |
| Numerical Science | 4,00 / 20 |
| Physical Science | 0,00 / 20 |
| Software Systems | 0,00 / 20 |
| Total SEI v1.0 (`weight_only`) | 10,11 / 100 |

Recibo `sei_zen2_v1.scored.json`, `record_sha256: 9e92301a764d`. No se han publicado resultados comparativos con otros modelos en la informacion disponible.

## Requisitos de hardware

- El modelo base tiene 7,6 mil millones de parametros; en MLX 4-bit con `group_size=64` el peso aproximado ronda los 4 a 5 GB, a lo que hay que sumar la cache KV para 32768 tokens de contexto (que crece de forma lineal con la longitud de la secuencia). El tamano del repositorio es de 18,5 GB, que incluye los cuatro shards y artefactos auxiliares.
- GPU recomendadas: Apple Silicon con Metal, segun la model card (la evaluacion se ejecuto en un Apple M4 Max). No se especifican GPU NVIDIA recomendadas; la compatibilidad declarada con `vllm` sugiere uso en GPU de datacenter, pero no hay datos de rendimiento para esas plataformas.
- En consumer GPU: el formato MLX esta orientado a Apple Silicon; en GPU NVIDIA de consumo no hay datos de rendimiento publicados. No se indica si existe una variante GGUF o AWQ del repositorio.
- Opciones de despliegue declaradas: `hanzo model serve` (servidor compatible con OpenAI en el puerto 36900), `mlx-lm` (CLI y libreria), `vllm` y `basalt` (`audit --strict` PASS). No se menciona `llama.cpp`, Ollama ni TGI.
- Latencia y throughput: no disponibles. Las evaluaciones se realizaron a temperatura 0,0 en M4 Max, pero sin cifras de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / cuantizacion | Licencia | Rendimiento declarado |
|---|---|---|---|---|---|
| Zen 2 (zenlm/zen2) | 7,6B denso | 32768 | MLX 4-bit affine (`group_size=64`) | Apache-2.0 | GSM8K 100% (20 items), HumanEval 85%, MMLU 63,3%, MCP Tool Use 66,7%, SEI v1.0 10,11/100 |
| Qwen2.5-7B-Instruct (upstream) | 7,6B denso | 32768 | safetensors BF16 (base de Zen 2) | Apache-2.0 | no disponible en esta informacion |
| Zen 1 (zenlm/zen1) | 7B denso | no disponible | no disponible | Apache-2.0 | no disponible en esta informacion |
| Zen 3 (zenlm/zen3) | 8,2B (razonamiento conmutable) | no disponible | no disponible | Apache-2.0 | no disponible en esta informacion |

La comparativa con Qwen2.5-7B-Instruct es la mas directa, puesto que Zen 2 es la reconstruccion 4-bit de sus pesos; sin embargo, no se aportan cifras del modelo original en la informacion disponible. Zen 1 y Zen 3 son generaciones adyacentes de la misma familia con licencia Apache-2.0.

## Limitaciones y advertencias

- Rendimiento bajo en dominios cientificos y de sistemas: SEI v1.0 registra 0,00/20 en Physical Science y Software Systems, y 1,11/20 en Mathematics. No es adecuado para tareas tecnicas de dominio sin verificacion humana.
- Riesgo de alucinacion: como modelo generativo de 7,6B, puede producir contenido plausible pero incorrecto; los resultados de MMLU (63,3%) y MCP Tool Use (66,7%) indican una fiabilidad limitada en preguntas de conocimiento y encadenamiento de herramientas.
- Sesgos conocidos: no se documentan sesgos especificos; la model card solo reporta una evaluacion de neutralidad (Gate 2, 99,2% limpio), que no cubre otros tipos de sesgo.
- Limitaciones de idioma: los idiomas declarados son ingles y chino; no hay evaluacion publicada en castellano ni en otros idiomas.
- La denominacion de la model card identifica un modo de pensamiento estandar; no se documenta una variante con razonamiento encadenado extendido activado.
- Estado de verificacion: se trata de una cuantizacion derivada con nombre propio de un modelo upstream de septiembre de 2024; el autor indica que la fecha del lanzamiento original de Hanzo no esta verificada. Los recibos de evaluacion son del propio autor y no consta replicacion independiente.
- Licencia: Apache-2.0 permitida para uso comercial, con obligacion de conservar avisos y el fichero LICENSE/NOTICE del repositorio.
- Caveat de infraestructura: el formato MLX 4-bit esta orientado a Apple Silicon; el uso en GPU NVIDIA requiere conversion previa a otro formato y no se ha documentado el rendimiento resultante.
- El recuento de parametros en la API de Hugging Face esta marcado como no verificado; las cifras de 7,6B proceden de la model card del autor.

## Enlaces

- Hugging Face: https://huggingface.co/zenlm/zen2
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
- Zen 6: https://huggingface.co/zenlm/zen6
- Zen 7 (flagship, 35B-A3B): https://huggingface.co/zenlm/zen7-35b-a3b
- Zen 1: https://huggingface.co/zenlm/zen1
- Zen 3: https://huggingface.co/zenlm/zen3
- Organizacion Zen LM: https://huggingface.co/zenlm
- Coleccion Zen 2: https://huggingface.co/collections/zenlm/zen-2-7b-reasoning-and-code
- Coleccion Zen 1: https://huggingface.co/collections/zenlm/zen-1-local-chat-at-7b
- Coleccion Zen 3: https://huggingface.co/collections/zenlm/zen-3-8b-switchable-reasoning
- Sitio del autor: https://zenlm.io
- Listado de modelos: https://zenlm.io/models
- Investigacion: https://zenlm.io/research
- Documentacion: https://docs.hanzo.ai/docs/models/zen
- Hanzo Factory: https://factory.hanzo.ai/zenlm
- Articulo tecnico: https://papers.hanzo.ai
- Estandar de evaluacion HIP-0311 / HIP-0300: https://hips.hanzo.ai

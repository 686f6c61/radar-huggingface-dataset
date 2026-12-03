# smolnikov/Ameli-4B-GGUF

## Resumen

Ameli-4B es un modelo de lenguaje multimodal y orientado a agentes, con prioridad declarada por el ruso, desarrollado por Kirill Smolnikov (CapyAgent). Se distribuye bajo licencia Apache-2.0 y esta disponible principalmente en formato GGUF para su uso con llama.cpp. El modelo resuelve tareas de razonamiento en ruso e ingles, seleccion e invocacion de herramientas (tool calling), recuperacion ante errores en flujos agenticos y comprension de imagenes mediante un proyector de vision independiente.

La version publicada en este repositorio es Ameli-4B v0.6-flagship, con 4.326.350.848 parametros totales (aproximadamente 4,3 mil millones) y una longitud de contexto declarada de 262.144 tokens en el formato GGUF. Incorpora un mecanismo Native MTP (multi-token prediction) embebido con 15 tensores y `nextn_predict_layers=1`, pensado para decodificacion especulativa en llama.cpp mediante `--spec-type draft-mtp`.

El interes actual del modelo radica en su combinacion de tamano reducido (apto para GPU de consumo), soporte de contexto muy largo, capacidades multimodales y un entrenamiento especifico para uso agentico y resistencia a inyeccion indirecta de prompts, todo ello con licencia permisiva para uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal con proyector de vision y Native MTP (multi-token prediction); detalles completos de la arquitectura no disponibles |
| Parametros totales | 4.326.350.848 |
| Parametros activos | no disponible (no se declara como MoE) |
| Longitud de contexto | 262.144 tokens (segun model card, formato GGUF) |
| Tipos de cuantizacion | Q4_K_M (2,88 GB), Q8_0 (4,61 GB); proyector de vision en BF16 (676 MB) |
| Idiomas soportados | Ruso (prioritario), ingles |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp); proyector de vision GGUF BF16 |

## Arquitectura y entrenamiento

La model card describe un entrenamiento en dos fases: LoRA SFT durante 1800 pasos y GRPO durante 150 pasos, con fusion posterior de los adaptadores (merged). El objetivo declarado del entrenamiento incluye razonamiento en ruso mediante etiquetas think, seleccion e invocacion de herramientas, recuperacion tras errores y robustez frente a inyeccion indirecta de prompts. No se especifica el numero de tokens de entrenamiento ni la composicion detallada del dataset.

El modelo incorpora un proyector de vision independiente en BF16 (`mmproj-Ameli-4B-BF16.gguf`) para el procesamiento de imagenes, y un modulo Native MTP embebido (`mtp.layers.0`, 15 tensores, `nextn_predict_layers=1`) que habilita decodificacion especulativa en llama.cpp. El repositorio incluye una plantilla de chat limpia (`chat_template.jinja`) y sumas de verificacion SHA256 para validar los ficheros descargados.

## Capacidades

- Generacion de texto y razonamiento en ruso e ingles, con modo de razonamiento mediante etiquetas think.
- Generacion de codigo: resultados declarados de 79,3% en HumanEval y 66,9% en MBPP (pass@1 base).
- Matematicas: 86,13% en GSM8K, 49,6% en MATH-500 y 71,2% en MGSM en ruso.
- Tool calling y function calling: soporte declarado con 80,45% Macro AST y 81,69% Micro AST en BFCL v3 Non-Live.
- Comportamiento agentico multi-paso: seleccion de herramientas, seguridad ante ausencia de herramienta necesaria, recuperacion de errores y ejecucion en sandbox.
- Capacidades multimodales: comprension de imagenes mediante el proyector de vision BF16 (5/5 en la prueba de vision declarada).
- Resistencia a inyeccion indirecta de prompts, segun el entrenamiento declarado.
- Decodificacion especulativa nativa mediante Native MTP en llama.cpp.
- Contexto largo de hasta 262.144 tokens (segun model card).

## Casos de uso

- Asistentes en ruso para atencion al cliente: el modelo puede mantener conversaciones multi-turno con contexto largo (hasta 262.144 tokens) y prioridad declarada por el ruso, lo que lo hace adecuado para soporte en ese idioma.
- Agentes con invocacion de herramientas: con un 80,45% Macro AST en BFCL v3 Non-Live, puede integrarse en flujos que requieran seleccionar y ejecutar funciones externas, como consultas a APIs o bases de datos.
- Automatizacion de tareas con imagenes: el proyector de vision permite procesar capturas, documentos escaneados o imagenes junto con instrucciones textuales en un mismo flujo.
- Generacion de codigo en pipelines: sus resultados en HumanEval (79,3%) y MBPP (66,9%) permiten usarlo para autocompletado o generacion de funciones en entornos de desarrollo, con verificacion posterior.
- Resolucion de problemas matematicos en ruso: con 71,2% en MGSM-ru y 86,13% en GSM8K, es util para tutoria o asistencia en calculo y problemas verbales.
- Despliegue en hardware de consumo: al ocupar 2,88 GB en Q4_K_M, puede ejecutarse en GPU consumer y en CPU mediante llama.cpp, lo que facilita prototipos locales y entornos con recursos limitados.
- Evaluacion de robustez y seguridad: su entrenamiento declarado contra inyeccion indirecta de prompts lo hace candidato para probar defenses en sistemas agenticos.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados), medidos con `llama-server` en NVIDIA L4, `slots=8`, `ctx=65536`, KV-cache f16, `temperature=0.0`, `max_tokens=4096` por defecto, sobre el fichero Q4_K_M.

| Benchmark | Split / volumen | Metrica | Resultado |
|---|---|---|---|
| IFEval | 541 prompts | Prompt Strict / Inst Strict | 61,18% / 70,02% |
| IFEval (Loose) | 541 prompts | Prompt / Inst Loose | 65,06% / 73,62% |
| HumanEval | 164 tareas | pass@1 Base | 79,3% |
| HumanEval+ | 164 tareas | pass@1 Plus | 75,0% |
| MBPP | 378 tareas | pass@1 Base | 66,9% |
| MBPP+ | 378 tareas | pass@1 Plus | 56,1% |
| GSM8K | 1.319 test | Accuracy | 86,13% (1136/1319) |
| MATH-500 | 500 tareas | Accuracy | 49,6% (248/500) |
| MGSM-ru | 250 tareas (ru) | Accuracy | 71,20% (178/250) |
| BFCL v3 Non-Live | 1.240 casos | Macro / Micro AST | 80,45% / 81,69% |

Desglose adicional declarado:

| Benchmark | Categoria / nivel | Resultado |
|---|---|---|
| MATH-500 | L1 / L2 / L3 / L4 / L5 | 79,07% / 73,33% / 49,52% / 48,44% / 25,37% |
| BFCL v3 Non-Live | simple | 91,50% (366/400) |
| BFCL v3 Non-Live | multiple | 92,00% (184/200) |
| BFCL v3 Non-Live | parallel | 71,50% (143/200) |
| BFCL v3 Non-Live | parallel_multiple | 83,50% (167/200) |
| BFCL v3 Non-Live | irrelevance | 63,75% (153/240) |

Pruebas internas declaradas: Agent80 (Q4_K_M) 75/80 (93,8%), con tool_select 24/25, no_tool_safety 19/20, error_recovery 14/15 y sandbox_exec 18/20; identidad 20/20; vision 5/5 en modo normal y con `--spec-type draft-mtp --spec-draft-n-max 3`.

## Requisitos de hardware

- VRAM estimada: aproximadamente 2,9 GB para Q4_K_M y 4,6 GB para Q8_0, mas 676 MB del proyector de vision BF16 en caso de uso multimodal.
- GPU recomendadas: NVIDIA L4 (usada en la evaluacion oficial), A100 o H100 para mayor throughput; RTX 4090 y otras GPU consumer con 8 GB o mas de VRAM son suficientes para Q4_K_M.
- Cabe en GPU de consumo: si, con Q4_K_M en tarjetas de 6-8 GB o superiores; Q8_0 requiere al menos 6 GB libres.
- Opciones de despliegue: llama.cpp (`llama-server`) es el soportado oficialmente; el repositorio incluye instrucciones y sumas SHA256. Otros motores compatibles con GGUF no se detallan en la informacion disponible.
- Latencia y throughput: no disponibles; la model card menciona el uso de decodificacion especulativa con Native MTP (`--spec-type draft-mtp --spec-draft-n-max 3`) sin cifras de velocidad.

## Comparativa con modelos similares

No se han publicado comparaciones con otros modelos en la informacion disponible. Como referencia de categoria, Ameli-4B compite con modelos de ~4B parametros con soporte de tool calling y contexto largo, pero no se dispone de datos comparativos verificables para esta ficha.

| Modelo | Parametros | Contexto | Licencia | Formato |
|---|---|---|---|---|
| Ameli-4B v0.6 | 4,33B | 262.144 | Apache-2.0 | GGUF |
| Alternativas de ~4B | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Los benchmarks son declarados por el autor y no estan verificados (`verified: false` en el model-index).
- El modelo esta orientado al ruso; su rendimiento en castellano u otros idiomas no esta documentado.
- Riesgo de alucinacion inherente a modelos de este tamano, especialmente en matematicas de nivel alto (MATH-500 L5: 25,37%).
- Con `max_tokens=4096` se registraron truncamientos en cadenas de razonamiento largas (69 en MATH-500, 22 en IFEval con contenido vacio); conviene ampliar el limite de tokens en produccion.
- El contexto declarado de 262.144 tokens puede no ser efectivo en todos los motores o configuraciones; la evaluacion oficial uso `ctx=65536`.
- Licencia Apache-2.0 permite uso comercial, pero el autor no ofrece garantias sobre sesgos ni sobre el cumplimiento normativo en dominios regulados.
- No se dispone de informacion sobre la composicion del dataset de entrenamiento, lo que limita la evaluacion de sesgos.
- La decodificacion especulativa con MTP requiere una version de llama.cpp compatible con `--spec-type draft-mtp`.

## Enlaces

- Hugging Face: https://huggingface.co/smolnikov/Ameli-4B-GGUF
- Repositorio de la familia Ameli: https://huggingface.co/smolnikov/ameli
- GitHub: https://github.com/smolnikov-k/ameli
- Benchmarks publicos (JSON): https://huggingface.co/smolnikov/Ameli-4B-GGUF/blob/main/benchmarks_public.json

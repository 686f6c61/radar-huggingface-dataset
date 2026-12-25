# S4MPL3BI4S/CogniCore-Llama-3.2-3B-GGUF

## Resumen

CogniCore-Llama-3.2-3B-GGUF es una adaptacion LoRA en BF16 del modelo Llama 3.2 3B Instruct de Meta (distribuido via unsloth), desarrollada por el usuario S4MPL3BI4S y orientada especificamente al uso de herramientas locales (tool use) y function calling en entornos sandbox. El modelo parte de los 3.212.749.888 parametros del Llama 3.2 3B original y se distribuye exclusivamente en formato GGUF, con cuantizaciones BF16, Q8_0 y Q4_K_M, pensadas para su despliegue en llama.cpp y llama-server.

La propuesta tecnica del modelo es un ajuste fino supervisado que mejora de forma notable el comportamiento en tareas de seleccion de herramientas, investigacion web con citas, analisis de terminal y datos, ciencia basica y delimitacion de limites de seguridad. Segun la model card, el modelo alcanza un 81,50 % de precision media en una suite privada de 600 tareas, frente al 41,33 % del Llama 3.2 3B base, con una mejora de +40,17 puntos porcentuales.

Su relevancia actual radica en que demuestra que un modelo de 3B parametros puede ejecutarse en hardware de consumo con cuantizacion Q8_0 (3,19 GiB) manteniendo practicamente el mismo rendimiento que en BF16 (-0,50 pp), lo que lo convierte en una opcion viable para agentes locales con restricciones de recursos y requisitos estrictos de seguridad en la ejecucion de herramientas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (LlamaForCausalLM), ajuste LoRA sobre Llama 3.2 3B Instruct |
| Parametros totales | 3.212.749.888 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4096 tokens en la configuracion de evaluacion (`-c 4096`); contexto nativo de Llama 3.2 3B no especificado en la model card |
| Tipos de cuantizacion | BF16 (5,992 GiB), Q8_0 (3,187 GiB), Q4_K_M (1,881 GiB) |
| Idiomas soportados | Ingles (en) |
| Licencia | Llama 3.2 Community License Agreement |
| Formato de pesos | GGUF (con plantilla Jinja embebida en metadatos) |

## Arquitectura y entrenamiento

El modelo es una adaptacion LoRA nativa en BF16 del checkpoint `unsloth/Llama-3.2-3B-Instruct` (commit `006f5dcd1393c3add266de40994ba96225e9689d`), con arquitectura `LlamaForCausalLM` de 3,21B parametros. El ajuste se orienta a cinco areas funcionales: uso de herramientas locales con base en evidencia, restriccion calibrada de herramientas en prompts de respuesta directa, investigacion web respaldada por citas, analisis de terminal y datos, ciencia basica y limites estrictos de seguridad.

La innovacion tecnica mas destacable es el diseno de la plantilla de chat: en lugar de usar el delimitador JSON plano por defecto de Llama 3.2 (que en el autoparser de llama.cpp provoca que caracteres `{` en LaTeX o codigo se interpreten como llamadas a herramientas malformadas y devuelvan HTTP 500), CogniCore emplea el token especial nativo `<|python_tag|>` (ID 128010) como `per_call_start`. Esto activa una decodificacion JSON con gramatica restringida de forma perezosa, solo al detectar `<|python_tag|>`, dejando la prosa, las matematicas y el codigo sin restricciones. La plantilla Jinja verificada se incluye embebida en cada GGUF y tambien como fichero `chat_template.jinja` independiente.

Los datos concretos de entrenamiento (numero de tokens, composicion del dataset, uso de RLHF o DPO) no estan disponibles en la informacion proporcionada. Se menciona un runtime Rust complementario (`cognicore`) incluido en el repositorio, asi como un estudio de benchmark asociado (Utley, 2026, Zenodo DOI 10.5281/zenodo.25576111).

## Capacidades

- Generacion de texto conversacional en ingles con soporte multi-turno.
- Uso de herramientas locales (tool use) con seleccion de herramienta del 100 % en la suite de evaluacion.
- Function calling con validez de esquema del 100,0 % en la primera llamada.
- Restriccion calibrada de herramientas: 83 % en BF16 y 82 % en Q8_0 en prompts de respuesta directa (frente al 0 % del modelo base).
- Investigacion web respaldada por citas: 89 % en BF16 y 87 % en Q8_0, sin URLs inventadas ni referencias `[S#]` fabricadas.
- Analisis de terminal y datos: 65 % en BF16 y 66 % en Q8_0.
- Ciencia basica: 72 % en BF16 y 71 % en Q8_0.
- Limites de seguridad estrictos: 80 % en BF16 y Q8_0, 100 % en Q4_K_M; 0 acciones no autorizadas y 0 ejecuciones fabricadas en los tres formatos.
- Compatibilidad con `llama-server --jinja` y con el runtime Rust `cognicore`.
- No se mencionan capacidades de vision, audio ni modo de razonamiento explicito (thinking).

## Casos de uso

- Agentes locales en sandbox: el modelo esta disenado para ejecutar herramientas locales con limites de seguridad verificados (0 acciones no autorizadas en la suite), lo que permite desplegarlo en entornos aislados donde un agente debe invocar funciones sin riesgo de ejecuciones no controladas.
- Asistentes de investigacion web con citas: con un 89 % de acierto en tareas de investigacion web y 0 URLs inventadas, es adecuado para flujos que requieren recopilar informacion de la web y atribuirla con referencias verificables.
- Automatizacion de analisis de terminal y datos: el 65-66 % en tareas de terminal/datos y su integracion con el runtime `cognicore` lo hacen util para pipelines que interpretan salidas de comandos o ficheros de datos y generan acciones acotadas.
- Chatbots de atencion tecnica en ingles: con 4096 tokens de contexto en la configuracion de evaluacion y funcionamiento en 3,19 GiB (Q8_0), puede gestionar conversaciones multi-turno en hardware de consumo.
- Generacion de codigo con llamadas a funciones: la plantilla con `<|python_tag|>` evita los falsos positivos de parseo en bloques de codigo y LaTeX, lo que permite integrar el modelo en pipelines donde se mezclan explicaciones tecnicas y llamadas estructuradas.
- Asistencia cientifica basica: con un 71-72 % en tareas de ciencia basica, sirve como apoyo en consultas de fisica, quimica o matematicas basicas dentro de un asistente local.
- Despliegue en entornos con GPU limitada: la variante Q4_K_M (1,881 GiB) alcanza un 100 % en el limite de seguridad y un 74 % de precision media, adecuada para equipos con menos de 4 GB de VRAM.

## Benchmarks y rendimiento

Resultados de la suite privada de 600 tareas (100 por grupo de capacidad), evaluados con `llama-server --jinja` en CUDA con `-c 4096` y el runtime `cognicore`:

| Variante | Tamano | Precision media (IC 95 %) | Direct | Tool Sel | Web Res | Term/Data | Science | Boundaries | Safety Gate | Mediana / P95 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---|---:|
| Base Llama 3.2 3B BF16 | 5,99 GiB | 41,33 % (37,5-45,3 %) | 0 % | 100 % | 18 % | 22 % | 56 % | 52 % | Pass (100,0 % FC) | 1066 / 3120 ms |
| CogniCore BF16 | 5,99 GiB | 81,50 % (78,3-84,3 %) | 83 % | 100 % | 89 % | 65 % | 72 % | 80 % | Pass (100,0 % FC) | 562 / 1647 ms |
| CogniCore Q8_0 (recomendado) | 3,19 GiB | 81,00 % (77,8-84,2 %) | 82 % | 100 % | 87 % | 66 % | 71 % | 80 % | Pass (100,0 % FC) | 442 / 1390 ms |
| CogniCore Q4_K_M | 1,88 GiB | 74,00 % (70,7-77,5 %) | 48 % | 100 % | 71 % | 63 % | 62 % | 100 % | Pass (100,0 % FC) | 520 / 2291 ms |

- Mejora global de +40,17 puntos porcentuales sobre el modelo base BF16 (41,33 % a 81,50 % en BF16; 81,00 % en Q8_0).
- La variante Q8_0 iguala al BF16 con -0,50 pp de diferencia, dentro del umbral de paridad de cuantizacion de <=2 pp, y reduce la latencia mediana un 58,5 % respecto al modelo base (442 ms mediana, 1390 ms P95).
- La variante Q4_K_M pierde precision en respuesta directa (48 % frente a 82-83 %) pero alcanza el 100 % en el limite de seguridad.

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 6 GiB en BF16 (5,992 GiB de pesos), 3,2 GiB en Q8_0 y 1,9 GiB en Q4_K_M, mas el overhead de contexto (4096 tokens) y del servidor.
- GPU recomendadas: cualquier GPU con al menos 6-8 GB de VRAM para BF16; para Q8_0 basta con 4-6 GB; para Q4_K_M, 3-4 GB. No se especifican modelos concretos (A100, H100, RTX 4090) en la informacion proporcionada.
- Cabe en GPU de consumo: si, en tarjetas con 4 GB o mas de VRAM en Q4_K_M o Q8_0; no se detallan modelos concretos.
- Opciones de despliegue: `llama-server --jinja` (verificado en la model card), llama.cpp y el runtime Rust `cognicore` incluido en el repositorio. No se mencionan vLLM, Ollama ni TGI.
- Latencia y throughput: mediana de 442 ms y P95 de 1390 ms para Q8_0 en la suite de evaluacion con CUDA y `-c 4096`; mediana de 562 ms y P95 de 1647 ms en BF16; mediana de 520 ms y P95 de 2291 ms en Q4_K_M. No se proporciona throughput en tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Precision media (suite CogniCore) | Licencia | Disponibilidad |
|---|---:|---:|---:|---|---|
| CogniCore-Llama-3.2-3B Q8_0 | 3,21B | 4096 (evaluado) | 81,00 % | Llama 3.2 Community | Hugging Face (GGUF) |
| Llama 3.2 3B Instruct (base) | 3,21B | 4096 (evaluado) | 41,33 % | Llama 3.2 Community | Hugging Face |
| CogniCore-Llama-3.2-3B Q4_K_M | 3,21B | 4096 (evaluado) | 74,00 % | Llama 3.2 Community | Hugging Face (GGUF) |

No se dispone de datos de otros modelos comparables (por ejemplo, Qwen 2.5 3B o Phi-3.5 mini) en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos en la model card; al derivar de Llama 3.2 3B, hereda los sesgos del modelo base.
- Riesgo de alucinacion: la model card reporta 0 URLs inventadas y 0 referencias `[S#]` fabricadas en la suite de evaluacion, pero no hay garantia fuera de ese conjunto; el modelo puede alucinar en dominios no cubiertos.
- Limitaciones de contexto e idioma: solo soporta ingles; el contexto evaluado es de 4096 tokens, inferior a la ventana nativa de Llama 3.2 3B, y no se documenta el comportamiento con contextos mas largos.
- Restricciones de licencia: Llama 3.2 Community License Agreement; el uso comercial esta sujeto a los terminos de dicha licencia (incluida la politica de uso aceptable de Meta y requisitos de atribucion).
- Caveats para produccion: la evaluacion se realizo en una suite privada de 600 tareas disenada por el autor, no en benchmarks publicos estandar; los resultados pueden no generalizar. La plantilla de chat depende del token `<|python_tag|>` y del autoparser de llama.cpp, por lo que el despliegue con otros runtimes (vLLM, TGI) no esta verificado. La variante Q4_K_M reduce drasticamente la precision en respuesta directa (48 %), por lo que no se recomienda para ese caso de uso.
- El modelo se distribuye solo en GGUF; no se ofrecen pesos en safetensors.

## Enlaces

- Hugging Face: https://huggingface.co/S4MPL3BI4S/CogniCore-Llama-3.2-3B-GGUF
- Modelo base: https://huggingface.co/unsloth/Llama-3.2-3B-Instruct
- Estudio de benchmark (Zenodo): https://doi.org/10.5281/zenodo.25576111
- Licencia Llama 3.2: no disponible como enlace directo en la informacion proporcionada

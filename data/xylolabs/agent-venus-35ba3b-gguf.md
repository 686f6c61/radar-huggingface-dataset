# Xylolabs/Agent-Venus-35BA3B-GGUF

## Resumen

Agent-Venus-35BA3B-GGUF es la version cuantizada en formato GGUF, preparada por Xylolabs, del modelo multimodal de mezcla de expertos inclusionAI/Agent-Venus-35BA3B, desarrollado por el Venus Team de Ant Group (inclusionAI). El modelo base esta disenado para tareas de agente: uso de herramientas, manejo de ficheros, navegadores, aplicaciones de escritorio y comprension de imagenes, es decir, interaccion con entornos reales y flujos de varios pasos mas que generacion de texto aislada.

Esta variante GGUF permite ejecutar el modelo con llama.cpp (incluido el proyector de imagenes) en hardware de consumo y profesional. Segun los metadatos del Hub, el repositorio contiene 56.376.690.560 parametros almacenados y pesa 253,1 GB en total, al ofrecer siete cuantizaciones (de Q6_K a IQ2_M) junto con una tabla de n-gramas en memoria de host para decodificacion especulativa. La fecha de creacion es el 28 de diciembre de 2026, con una reconstruccion de cinco ficheros el 30 de diciembre de 2026.

Su relevancia actual radica en la combinacion de tres factores: licencia Apache 2.0 compatible con uso comercial, soporte multimodal imagen-texto y un perfil de memoria que, segun el autor, permite ejecutar el modelo en tarjetas de 24 GB con 32K de contexto (Q3_K_M) hasta 48 GB con 256K (Q6_K). La longitud de contexto maxima del modelo base no se detalla en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) multimodal, transformer; tag del Hub "qwen4" |
| Parametros totales | 56.376.690.560 segun metadatos del Hub (denominacion comercial 35B en 3B activos) |
| Parametros activos | 3B (segun la denominacion 35BA3B del modelo base) |
| Longitud de contexto | Configuracion recomendada por el autor: 32K, 64K o 256K segun VRAM; longitud maxima del modelo base no disponible |
| Tipos de cuantizacion | Q6_K, Q5_K_M, Q4_K_M, IQ4_XS, Q3_K_M, IQ3_XXS, IQ2_M (imatrix) |
| Idiomas soportados | Ingles y chino (tags en, zh); el tag arXiv incluye arabe (ar) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizado para llama.cpp) |

Otras especificaciones: biblioteca `gguf`, pipeline `image-text-to-text`, descargas 5168 y 2 likes en el momento de la consulta; 253,1 GB de tamano total del repositorio.

## Arquitectura y entrenamiento

Segun la model card del autor, Agent-Venus es una familia de modelos de mezcla de expertos (MoE) multimodales para trabajar con herramientas, ficheros, navegadores y aplicaciones de escritorio. La denominacion 35BA3B indica una arquitectura MoE con aproximadamente 35B de parametros totales y 3B activos por token, con un proyector de imagenes que llama.cpp carga automaticamente con la opcion `--jinja -ngl 99`. El tag `qwen4` del modelo sugiere una base del ecosistema Qwen4, aunque la informacion disponible no detalla la familia exacta.

El modelo base se presenta como un trabajo sobre "la frontera entre capacidad y seguridad en inteligencia agentica eficiente" (Venus Team, Ant Group), con entrenamiento orientado a completar tareas respetando el alcance de la peticion del usuario. No se proporcionan datos sobre numero de tokens de entrenamiento, composicion del dataset ni si se emplearon RLHF/DPO en la informacion disponible. Existe un informe tecnico arXiv (2612.39625) que podria contener esos detalles, pero no se ha incluido su contenido.

La aportacion especifica de Xylolabs es la cuantizacion con imatrix/Q4_K_M etc. y una tabla de n-gramas residente en memoria de host que actua como verificación deslizante para la decodificacion especulativa. La card reporta divergencia KL respecto al BF16 original sobre ocho textos y tasa Top-1 de coincidencia de siguiente token; por ejemplo, Q4_K_M y Q6_K obtienen Top-1 del 91,40 % y 93,26 % respectivamente.

## Capacidades

- Generacion de texto y razonamiento con modo de pensamiento (`enable_thinking`), que puede desactivarse con `"chat_template_kwargs": {"enable_thinking": false}`.
- Comprension de imagenes junto con texto (entrada image-text-to-text), gracias al proyector de imagenes cargado por llama.cpp.
- Uso de herramientas y function calling (tags `tool-use` y `tool calls`), pensado para agentes que llaman a APIs.
- Automatizacion de ordenador (tag `computer-use`): manejo de aplicaciones de escritorio, navegadores y ficheros.
- Razonamiento de varios pasos adecuado a tareas de agente.
- Soporte multilingue limitado a ingles y chino segun los metadatos.
- Capacidad de generacion de codigo y de consulta de documentos largos, evaluada en las metricas de divergencia KL de la quant.
- Prompt especializado para que un agente de programacion ejecute el modelo con un comando concreto.

## Casos de uso

- Automatizacion de escritorio: el modelo base maneja aplicaciones de escritorio y raton/clics (la card upstream incluye una demo de clics en macOS); en local con llama.cpp, Q4_K_M cabe en una GPU de 32 GB y puede servir como agente de escritorio que ejecuta tareas simuladas o reales segun el permiso del usuario.
- Agente de navegador con vision: el pipeline image-text-to-text permite leer capturas de pantalla de webs y llamar a herramientas, util para extraccion de datos estructurados, monitorizacion de paginas y flujos de compra o rellenado de formularios.
- Asistente de programacion con acceso a ficheros: con tool calling y 32K-256K de contexto, se puede integrar via `llama-server` como backend de un agente que lee, edita y ejecuta codigo en repositorios locales; la licencia Apache 2.0 evita restricciones de uso comercial.
- Documentacion y extraccion sobre documentos largos: la cuant Q6_K con 256K de contexto en 48 GB esta pensada para revisar manuales, contratos o informes extensos junto con imagenes y tablas, una tarea evaluada en la metrica "Long documents".
- Triage de incidencias con imagen y texto: el modelo puede analizar capturas de pantalla de usuarios (errores de aplicacion) y emitir diagnosticos o llamar a herramientas internas en un flujo multi-turno.
- Agentes de investigacion y consulta web: permite combinar busqueda web, lectura de paginas (como imagen o texto) y sintesis en ingles o chino, aprovechando las ventanas de contexto de 64K o mas.
- Despliegue en entornos con GPU modesta: la variante Q3_K_M con 32K de contexto en 24 GB permite ejecutar un MoE multimodal en una RTX 3090/4090 o A5000, util para demos y prototipos sin nube.

## Benchmarks y rendimiento

La card de Xylolabs publica divergencia KL frente al modelo BF16 original sobre ocho textos (menor es mejor) y tasa Top-1 de coincidencia de siguiente token. No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

| Cuant | Tamano de fichero | En memoria de GPU | WikiText-2 | Chat | Held-out | Tool calls | Respuestas propias | Code | Python | Documentos largos | Top-1 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Q6_K | 52,999 GB | 29,761 GB | 0,0340 | 0,0735 | 0,0366 | 0,3053 | 0,0281 | 0,0079 | 0,0118 | 0,0216 | 93,26 % |
| Q5_K_M | 41,849 GB | 25,348 GB | 0,0465 | 0,0908 | 0,0500 | 0,3404 | 0,0374 | 0,0122 | 0,0170 | 0,0336 | 92,48 % |
| Q4_K_M | 35,946 GB | 23,285 GB | 0,0589 | 0,1074 | 0,0681 | 0,4095 | 0,0472 | 0,0197 | 0,0236 | 0,0461 | 91,40 % |
| IQ4_XS | 32,328 GB | 19,667 GB | 0,0907 | 0,1480 | 0,1044 | 0,4656 | 0,0641 | 0,0296 | 0,0377 | 0,0673 | 89,72 % |
| Q3_K_M | 31,693 GB | 19,032 GB | 0,1008 | 0,1629 | 0,1160 | 0,5049 | 0,0727 | 0,0321 | 0,0412 | 0,0746 | 89,31 % |
| IQ3_XXS | 29,205 GB | 16,798 GB | 0,1571 | 0,2403 | 0,1737 | 0,6462 | 0,1192 | 0,0531 | 0,0677 | 0,1174 | 87,02 % |
| IQ2_M | 27,169 GB | 14,762 GB | 0,2385 | 0,3276 | 0,2743 | 0,7664 | 0,1740 | 0,0935 | 0,0993 | 0,1795 | 84,59 % |

El autor compara ademas con ficheros GGUF de otros repositorios con el mismo nombre: en Q6_K, la media de KL de Xylolabs es 0,0649 frente a 0,0654 (la alternativa tiene mas Top-1, 93,35 % vs 93,26 %, y Xylolabs usa un 4 % menos de memoria de GPU); en Q5_K_M la media es 0,0785 frente a 0,0790. Las cifras detalladas se encuentran en `BENCHMARKS.md` y `accuracy-by-size.csv` del repositorio.

## Requisitos de hardware

- VRAM estimada (tabla del autor): 24 GB para Q3_K_M con 32K de contexto; 32 GB para Q5_K_M con 64K; 48 GB para Q6_K con 256K.
- Peso en memoria de GPU por cuantizacion: IQ2_M 14,76 GB; IQ3_XXS 16,80 GB; Q3_K_M 19,03 GB; IQ4_XS 19,67 GB; Q4_K_M 23,29 GB; Q5_K_M 25,35 GB; Q6_K 29,76 GB. El fichero completo es mayor porque incluye la tabla de n-gramas en RAM de host.
- GPU recomendadas por modelo: A100 40/80 GB y H100 para Q6_K con contexto largo; L40S/A6000 (48 GB) o dos GPU de 24 GB son opciones para Q5_K_M; RTX 4090/3090 (24 GB) o A5000 caben con Q4_K_M y contexto reducido o Q3_K_M a 32K.
- Cabe en GPU de consumo: si, en tarjetas de 24 GB con Q3_K_M (32K) o Q4_K_M con contexto mas corto; con 16 GB solo serian viables las cuantizaciones IQ3_XXS o inferiores con contexto muy reducido, algo no confirmado por el autor.
- Despliegue: llama.cpp (`llama-server -hf Xylolabs/Agent-Venus-35BA3B-GGUF:Q4_K_M --jinja -ngl 99 --temp 1.0 --top-p 0.95 --top-k 20`, version b13681 o posterior); compatible con endpoints; vLLM, Ollama o TGI no estan mencionados en la informacion disponible.
- Latencia y throughput: no disponibles. El uso de una tabla de n-gramas en RAM de host sugiere decodificacion especulativa, pero no se publican cifras de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disp. en GGUF | Notas |
|---|---|---|---|---|---|
| Xylolabs/Agent-Venus-35BA3B-GGUF | 56,4B totales / 3B activos (MoE) | 32K-256K segun cuant y VRAM | Apache 2.0 | Si, 7 cuantizaciones | Multimodal; orientado a agentes; cuantizacion con tabla de n-gramas |
| inclusionAI/Agent-Venus-35BA3B | 35BA3B (MoE) | No disponible | Apache 2.0 | No en la info disponible | Modelo base BF16; mismo autor original (Venus Team, Ant Group) |
| inclusionAI/Agent-Venus-125BA6B | 125B totales / 6B activos (segun denominacion) | No disponible | Apache 2.0 | No en la info disponible | Hermano mayor de la misma familia |
| Otras quantizaciones GGUF homonimas citadas por el autor | No disponible | No disponible | No disponible | Si | KL media ligeramente peor en Q6_K y Q5_K_M segun la card |

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la informacion disponible; al entrenarse con datos de ingles y chino, es esperable un rendimiento inferior en otros idiomas.
- Riesgo de alucinacion: no se cuantifica; en tareas de agente con clics y edicion de ficheros, un error se traduce directamente en acciones erroneas sobre el sistema, por lo que conviene ejecutar con permisos restringidos y supervision.
- Contexto e idiomas: la ventana maxima del modelo base no se especifica; las ventanas de 32K/64K/256K dependen de la cuantizacion y de la VRAM disponible. Los idiomas soportados son ingles y chino (tag ar en arXiv sin confirmacion en los metadatos).
- Licencia: Apache 2.0, compatible con uso comercial, pero los cambios de Xylolabs se documentan en `NOTICE`; es necesario revisar que obligaciones de atribucion se aplican.
- Caveats de produccion: la cuantizacion Q3_K_M, IQ4_XS, Q4_K_M, Q5_K_M y Q6_K se reconstruyo el 30 de diciembre de 2026; las descargas anteriores deben repetirse. La degradacion es notable en IQ2_M e IQ3_XXS (KL de 0,24-0,33 en algunos textos y Top-1 por debajo del 85-87 %), lo que las hace poco recomendables para tool calling fiable.
- Compatibilidad: requiere llama.cpp b13681 o posterior; la cuantizacion es solo GGUF, por lo que no se puede usar directamente en frameworks que exijan safetensors.
- El modo de pensamiento consume tokens adicionales y latencia; desactivarlo puede afectar al rendimiento en tareas de agente.

## Enlaces

- Modelo GGUF: https://huggingface.co/Xylolabs/Agent-Venus-35BA3B-GGUF
- Modelo base: https://huggingface.co/inclusionAI/Agent-Venus-35BA3B
- Modelo base, ficha fijada: https://huggingface.co/inclusionAI/Agent-Venus-35BA3B/blob/b462b7c093d38d35e2fb877cf90a160667fc4a34/README.md
- Variante mayor: https://huggingface.co/inclusionAI/Agent-Venus-125BA6B
- Informe tecnico (arXiv): https://arxiv.org/pdf/2612.39625
- Pagina del proyecto: https://www.inclusion-ai.org/Agent-Venus/
- Repositorio GitHub: https://github.com/inclusionAI/Agent-Venus/
- Resultados completos: https://github.com/inclusionAI/Agent-Venus/blob/main/benchmarks/README.md
- Codebook: https://github.com/inclusionAI/Agent-Venus/blob/main/codebook/README.md
- Skill CUA: https://github.com/inclusionAI/Agent-Venus/blob/main/skills/agent-venus-cua/SKILL.md
- Demo de clics macOS: https://github.com/inclusionAI/Agent-Venus/blob/main/skills/agent-venus-cua/references/macos.md#click-demo
- Guia de ejecucion Model Zoo: https://modelzoo.xylolabs.com/m/agent-venus-35ba3b-gguf/
- Repositorio de herramientas de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks de la cuantizacion: https://huggingface.co/Xylolabs/Agent-Venus-35BA3B-GGUF/blob/main/BENCHMARKS.md
- CSV de precision: https://huggingface.co/Xylolabs/Agent-Venus-35BA3B-GGUF/blob/main/accuracy-by-size.csv

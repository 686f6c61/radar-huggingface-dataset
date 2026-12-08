# pearsonkyle/gemma4-e4b-coder-gguf

## Resumen

`pearsonkyle/gemma4-e4b-coder-gguf` es la distribucion cuantizada a 4 bits (formato GGUF, variante IQ4_XS) del modelo `pearsonkyle/gemma4-e4b-coder`, un ajuste fino de Gemma 4 E4B de Google orientado a agentes que invocan herramientas a traves del Model Context Protocol (MCP). El autor del ajuste y de la cuantizacion es pearsonkyle, y el artefacto esta pensado para ejecutarse en llama.cpp y en las aplicaciones construidas sobre el.

El archivo principal, `gemma4-e4b-coder-IQ4_XS.gguf`, ocupa 4,72 GiB frente a los 14,9 GiB del modelo en precision completa, e incorpora la plantilla de chat dentro del propio fichero. El paquete incluye ademas un modelo borrador (`drafter/drafter-Q8_0.gguf`) entrenado sobre la salida del propio modelo para decodificacion especulativa, que eleva el rendimiento de generacion de texto de 239 a 357 tokens por segundo en una RTX PRO 6000.

El modelo base declara 7.518.069.290 parametros segun los safetensors del repositorio original, con contexto de 131.072 tokens segun el ejemplo de arranque de la model card. La relevancia actual del artefacto esta en que empaqueta un modelo orientado a uso agentico y function calling en un tamano que cabe en GPU de consumo, a costa de una perdida de precision medible en tareas de codigo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Gemma 4 E4B, ajuste fino para agentes y tool use); soporte de decodificacion especulativa con borrador MTP |
| Parametros totales | 7.518.069.290 |
| Parametros activos | no disponible |
| Longitud de contexto | 131.072 tokens (segun el comando de ejemplo de la model card) |
| Tipos de cuantizacion | IQ4_XS (4 bits, 4,72 GiB); borrador en Q8_0; existe una build W4A16 GPTQ para vLLM |
| Idiomas soportados | en |
| Licencia | gemma (Gemma Terms of Use) |
| Formato de pesos | GGUF (llama.cpp); safetensors en el modelo base; GPTQ W4A16 en build separada |

## Arquitectura y entrenamiento

El modelo es un transformer denso derivado de Gemma 4 E4B, ajustado por pearsonkyle para tareas de agente con llamadas a herramientas mediante MCP y para entornos de evaluacion de codigo. La model card no detalla la composicion del dataset de ajuste, el numero de tokens empleados ni si se aplicaron fases de RLHF o DPO; esos datos no estan disponibles.

La innovacion tecnica destacable del paquete es la decodificacion especulativa: se incluye un borrador (drafter) entrenado sobre la propia salida del modelo, que propone varios tokens candidatos y el modelo principal los valida en bloque, de modo que la salida es identica pero llega antes. La cuantizacion IQ4_XS se genero con imatrix, segun las etiquetas del repositorio. El comando de arranque usa `--spec-type draft-mtp` con un maximo de 3 tokens de borrador y desactiva flash attention (`-fa off`).

## Capacidades

- Generacion de texto conversacional en ingles.
- Function calling y tool use, con enfasis en herramientas expuestas via Model Context Protocol (MCP).
- Flujos agenticos multi-paso y ejecucion dentro de arneses de evaluacion de codigo ("coding harnesses"), con la promesa de evitar bucles descontrolados.
- Generacion y razonamiento sobre codigo.
- Modo de razonamiento previo opcional: la model card distingue entre resolver la tarea directamente o "permitir al modelo razonar primero", lo que mejora el resultado en tareas de codigo.
- Decodificacion especulativa integrada mediante el borrador incluido.
- Capacidades multimodales, de audio o de vision: no disponible.

## Casos de uso

- Agentes con herramientas MCP: el modelo esta ajustado especificamente para emitir llamadas a herramientas segun el protocolo MCP, por lo que encaja como cerebro de un agente que consulta APIs, bases de datos o servicios externos expuestos como herramientas.
- Asistente de codigo en local: con 4,72 GiB en IQ4_XS cabe en GPU de consumo y puede integrarse en editores o CLI para autocompletado, explicacion y refactorizacion de codigo sin enviar el codigo a un servicio externo.
- Automatizacion de tareas de desarrollo en CI/CD: el soporte de function calling permite que el modelo invoque comandos, lea resultados y decida el siguiente paso dentro de un pipeline de comprobacion o correccion.
- Razonamiento multi-paso con contexto largo: los 131.072 tokens de contexto permiten mantener en memoria repositorios o conversaciones extensas, util para analisis de incidencias o revision de cambios largos.
- Despliegue en estaciones de trabajo sin GPU de datacenter: al ser un GGUF para llama.cpp, puede ejecutarse en portatiles y equipos de sobremesa con GPU consumer, sirviendo como asistente privado de desarrollo.
- Servicio de inferencia de baja latencia en una sola GPU: con el borrador incluido alcanza 357 tokens por segundo en generacion de texto en una RTX PRO 6000, adecuado para atencion a desarrolladores en tiempo real o generacion masiva de parches.
- Evaluacion comparativa de cuantizaciones: el par de artefactos (IQ4_XS y W4A16) y el borrador permiten medir el coste de precision de la cuantizacion en tareas de codigo antes de elegir un despliegue.

## Benchmarks y rendimiento

La model card aporta un unico conjunto de resultados, medido sobre 240 tareas de codigo reservadas (held-out), sin nombrar el benchmark:

| Metrica | IQ4_XS (este artefacto) | Precision completa |
|---|---|---|
| Tareas resueltas sin razonamiento previo | 132 / 240 | 176 / 240 |
| Tareas resueltas con razonamiento previo | 168 / 240 | 179 / 240 |

Rendimiento de generacion de texto segun la model card, en una RTX PRO 6000:

| Configuracion | Tokens por segundo |
|---|---|
| Con borrador (decodificacion especulativa) | 357 |
| Sin borrador | 239 |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: unos 4,72 GiB para el fichero IQ4_XS, mas aproximadamente 0,5-1 GiB de overhead de contexto y cache KV; el borrador Q8_0 anade su propio consumo. Con contexto de 131.072 tokens la cache KV crece de forma significativa y puede requerir bastante mas VRAM.
- GPU recomendadas: RTX PRO 6000 es la referencia medida por el autor. Cualquier GPU con 8 GB o mas de VRAM deberia poder cargar el modelo con contexto moderado; para contexto completo conviene 24 GB o mas.
- Cabe en GPU de consumo: si, en tarjetas de 8 GB en adelante (RTX 3060 Ti, 4060 Ti, 4070, 4080, 4090) con contexto reducido.
- Opciones de despliegue: llama.cpp y aplicaciones basadas en el (`llama-server`, Ollama, LM Studio y similares); para vLLM el autor remite a la build GPTQ W4A16 `pearsonkyle/gemma4-e4b-coder-gptq-w4a16`.
- Latencia y throughput: 357 tokens/s con borrador y 239 tokens/s sin borrador en una RTX PRO 6000, en generacion de texto. No hay datos de throughput en otras GPU.
- Parametros de muestreo obligatorios en llama.cpp, que ignora `generation_config.json`: temperatura 0,6, top_k 64, top_p 0,95, sin penalizacion de repeticion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Notas |
|---|---|---|---|---|---|
| gemma4-e4b-coder-gguf (este) | 7,52 B | 131.072 | IQ4_XS 4,72 GiB | gemma | Ajuste agentico MCP, borrador incluido |
| gemma4-e4b-coder (base) | 7,52 B | no disponible | safetensors 14,9 GiB | gemma | Precision completa; 176/240 en tareas de codigo |
| gemma4-e4b-coder-gptq-w4a16 | 7,52 B | no disponible | GPTQ W4A16 | gemma | Misma cuantizacion a 4 bits para vLLM |
| Otros modelos de ~7-8 B con soporte de tool calling | no disponible | no disponible | no disponible | no disponible | No hay datos en la informacion proporcionada |

La unica comparacion con cifras disponibles es interna, entre la version completa y la cuantizada: la cuantizacion a 4 bits reduce las tareas de codigo resueltas de 176 a 132 sin razonamiento previo, y de 179 a 168 con razonamiento previo.

## Limitaciones y advertencias

- Perdida de precision por cuantizacion: en las 240 tareas de codigo reservadas, la version IQ4_XS resuelve 132 frente a 176 del modelo completo sin razonamiento previo, una caida de aproximadamente el 25 % en esa metrica.
- Solo ingles: la model card declara unicamente el idioma `en`; no hay evidencia de calidad en castellano ni en otros idiomas.
- Riesgo de alucinacion: no se documentan evaluaciones de veracidad ni de tasa de alucinacion; en tareas de codigo y de agente el riesgo de invocar herramientas inexistentes o con argumentos incorrectos debe mitigarse con validacion externa.
- Sesgos: no se documentan analisis de sesgo en la informacion disponible.
- Licencia Gemma: el uso comercial esta sujeto a los Gemma Terms of Use de Google, que imponen restricciones y obligaciones de atribucion; conviene revisarlos antes de desplegar en produccion.
- Parametros de muestreo no automaticos: llama.cpp ignora `generation_config.json`, por lo que hay que pasar temperatura, top_k y top_p manualmente; omitirlo degrada la calidad de forma notable.
- Configuracion especulativa fragil: el ejemplo recomienda desactivar flash attention (`-fa off`) y limita el borrador a 3 tokens; otros ajustes pueden no ofrecer la misma ganancia.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay validacion comunitaria ni informes independientes de calidad.
- Fecha de creacion y actualizacion futuras respecto a la fecha actual: tratar los datos como procedentes de la model card sin verificacion externa.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/pearsonkyle/gemma4-e4b-coder-gguf
- Modelo base (precision completa): https://huggingface.co/pearsonkyle/gemma4-e4b-coder
- Build GPTQ W4A16 para vLLM: https://huggingface.co/pearsonkyle/gemma4-e4b-coder-gptq-w4a16
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Model Context Protocol: https://modelcontextprotocol.io
- Gemma Terms of Use: https://ai.google.dev/gemma/terms

# samwandosamtin/gemma4-12b-heretic-cyber-v1

## Resumen

gemma4-12b-heretic-cyber-v1 es un ajuste fino mediante LoRA del modelo culturerevolt/gemma-4-12b-heretic-abliterated (a su vez una edicion "abliterated" de google/gemma-4-12B-it) orientado a asistencia en ciberseguridad. Lo desarrolla el usuario samwandosamtin y se publica bajo licencia Apache 2.0. El objetivo declarado es ofrecer un asistente local para profesionales de seguridad: analisis de amenazas e incidentes, trabajo de SOC y blue-team, ingenieria de deteccion, revision de codigo seguro, mapeo a MITRE ATT&CK, analisis de CVE y apoyo a pruebas de penetracion autorizadas.

El modelo parte de una base de aproximadamente 12 000 millones de parametros con arquitectura transformer (familia Gemma 4) y se entrena sobre una mezcla depurada de tres conjuntos de datos publicos de instrucciones de ciberseguridad (Vyber07/cyber-security, jason-oneal/mitre-stix-cve-exploitdb-dataset-alpaca-chatml-harmony y WNT3D/Ultimate-Offensive-Red-Team). El autor elimina los registros del tipo "que es CVE-X" respondidos de memoria, porque ensenar hechos nuevos por ajuste fino tiende a producir invenciones seguras de si mismas; en su lugar, el modelo aprende a analizar datos de CVE que se le proporcionan en la conversacion.

Es relevante ahora por dos motivos. Primero, documenta con honestidad un caso de evaluacion negativa: en benchmarks de conocimiento de ciberseguridad el ajuste fino queda igual a la base (ni gana ni pierde), y ante CVE inexistentes fabrica detalles o devuelve plantillas sin rellenar en 2 de 3 formulaciones, mientras que la base admitia no saberlo en todos los casos. Segundo, ejemplifica un patron de diseno util: separar el conocimiento factual (recuperacion via herramientas o MCP) del razonamiento sobre ese conocimiento (el modelo). El autor lo marca explicitamente como experimental v1 y no recomendado para uso practico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Gemma 4), ajuste fino LoRA |
| Parametros totales | ~12 000 millones (heredados de gemma-4-12B-it) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bf16 (pesos publicados); conversion MLX 8-bit documentada por el autor |
| Idiomas soportados | en (ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (merged, ~24 GB), PEFT/adapter (rango 64, ~1.05 GB), checkpoint del trainer con estado del optimizador |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de la familia Gemma 4 con aproximadamente 12 000 millones de parametros, afinado mediante LoRA de rango 64 sobre la version abliterated del modelo base. El repositorio contiene tres artefactos: `merged/` (LoRA fusionado en la base bf16, ~24 GB en safetensors, con tokenizer y la plantilla de chat de Gemma 4 revision 2026-07-09), `adapter/` (solo el adaptador PEFT, ~1.05 GB) y `last-checkpoint/` (adaptador mas estado del optimizador; hay checkpoints intermedios cada 100 pasos en el historial de commits).

El entrenamiento usa una mezcla depurada de tres datasets publicos de instrucciones de ciberseguridad. El autor elimina aproximadamente el 87% de los datos crudos de Vyber07 y el 99.5% de los de jason-oneal, correspondientes a preguntas "que es CVE-X" respondidas de memoria, apoyandose en la investigacion sobre ajuste fino con conocimiento factual nuevo (Gekhman et al., 2024). Tambien filtra las respuestas de rechazo del conjunto de datos, dado que la base esta abliterated. Cada prompt se renderiza con la plantilla de chat de Gemma 4 con `add_generation_prompt=True, enable_thinking=False`, de modo que el turno del modelo empieza con un canal de pensamiento vacio; el modo thinking no se entrena y conserva el comportamiento de la base. El token de fin de turno `<turn|>` (id 106) esta entre los EOS del modelo.

## Capacidades

- Generacion de texto y razonamiento sobre contenido de ciberseguridad: explicacion de vulnerabilidades, tecnicas de ataque y sus defensas.
- Mapeo de actividad a MITRE ATT&CK.
- Triaje de logs y alertas, planificacion de respuesta a incidentes y redaccion/ajuste de reglas de deteccion (Sigma, YARA, Suricata).
- Revision de codigo seguro y sugerencias de remediacion.
- Analisis de registros CVE **proporcionados en la conversacion** (descripcion, vector CVSS, CWE, productos afectados).
- Apoyo a pruebas de penetracion y red-team dentro de un alcance autorizado, y educacion en seguridad.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada; el autor recomienda combinar el modelo con una herramienta de consulta de CVE o un servidor MCP, lo que implica integracion externa.
- Capacidades de agente y razonamiento multi-paso: no disponible como capacidad entrenada; el modo thinking no se entrena.
- Capacidades multilingues: solo ingles.
- Capacidades especiales: comportamiento abliterated (reduccion de rechazos), plantilla de chat de Gemma 4 con canal de pensamiento vacio.

## Casos de uso

- Triaje de alertas en un SOC: el modelo recibe el texto de la alerta y el contexto del log y produce una clasificacion, hipotesis de causa y siguientes pasos, aprovechando su entrenamiento en blue-team y deteccion.
- Ingenieria de deteccion: redactar y ajustar reglas Sigma, YARA o Suricata a partir de una descripcion de comportamiento o de un incidente, con la ventaja de haber visto ejemplos de estos formatos en los datasets de instrucciones.
- Analisis de CVE con recuperacion previa: se inyecta el registro actual de NVD (descripcion, CVSS, CWE, CPE, KEV/EPSS) en el prompt y se instruye al modelo a responder solo desde esos datos; es el flujo que el autor considera correcto frente a preguntar por ID.
- Revision de codigo seguro: dado un fragmento de codigo, el modelo identifica patrones de riesgo y propone remediaciones, util en revisiones de pull requests con supervision humana.
- Planificacion de respuesta a incidentes: a partir de un resumen del incidente, generar un plan estructurado de contencion, erradicacion y recuperacion, y mapear el comportamiento observado a tecnicas de MITRE ATT&CK.
- Formacion y concienciacion en seguridad: explicar tecnicas de ataque y defensas en entornos controlados, con la salvedad de que las respuestas deben verificarse.
- Apoyo a pentesting autorizado: sugerir vectores y tecnicas dentro de un alcance definido, siempre con revision humana y sin automatizacion completa.

## Benchmarks y rendimiento

El autor informa de evaluaciones cualitativas, no de una tabla de benchmarks numericos:

- En benchmarks de conocimiento de ciberseguridad, el ajuste fino queda **igual al modelo base**: sin ganancia ni perdida.
- Ante IDs de CVE inexistentes, el modelo **fabrica detalles o devuelve plantillas sin rellenar en 2 de 3 formulaciones**; el modelo base admitia no saberlo en todos los casos.
- Pruebas manuales del autor: no es suficientemente fiable para uso diario.

No se han publicado resultados numericos de benchmarks (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: ~24 GB en bf16 (pesos fusionados); ~12.7 GB en MLX 8-bit segun la conversion documentada por el autor.
- GPU recomendadas: no disponibles de forma explicita; por tamano, una GPU con 24 GB o mas (A100, H100, RTX 4090, L40S) es el minimo razonable para bf16.
- Cabe en GPU de consumo: si, en tarjetas con 24 GB o mas en bf16; en Apple Silicon, el autor indica que bf16 no cabe en el conjunto de trabajo de un Mac de 32 GB y que la conversion MLX 8-bit (~12.7 GB) conserva esencialmente todo el ajuste fino.
- Opciones de despliegue: transformers (ejemplo incluido en la model card); MLX / LM Studio (probado en LM Studio 0.4.26 con la conversion 8-bit); vLLM, llama.cpp, Ollama y TGI no se mencionan en la informacion disponible.
- Latencia y throughput: no disponibles.
- Nota: el autor senala un problema conocido con `merged/config.json`, escrito por transformers 5.22.1 (la model card se corta en ese punto).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Estado |
|---|---|---|---|---|---|
| gemma4-12b-heretic-cyber-v1 | ~12B | no disponible | Ciberseguridad, abliterated, LoRA | Apache 2.0 | Experimental, no recomendado para uso practico |
| culturerevolt/gemma-4-12b-heretic-abliterated (base) | ~12B | no disponible | Base abliterated sin especializar | no disponible | Base del ajuste |
| google/gemma-4-12B-it | ~12B | no disponible | Asistente general instruction-tuned | no disponible | Modelo original de Google |

El propio autor recomienda, para trabajo practico, el modelo base combinado con una herramienta de consulta de CVE por delante de este ajuste fino. No se dispone de datos de benchmarks comparativos numericos entre estas alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- Estado experimental v1: el autor lo marca como no recomendado para uso practico.
- Alucinacion en datos factuales: fabrica detalles de CVE o devuelve plantillas sin rellenar ante IDs inexistentes; no debe usarse como fuente de verdad sin verificacion.
- Reduccion de rechazos: la base esta abliterated y se filtraron respuestas de rechazo del entrenamiento; respondera a peticiones que un asistente estandar rechazaria. La responsabilidad legal y etica recae en el usuario.
- Uso indebido: cualquier actividad contra sistemas no propios o sin autorizacion explicita es ilegal en la mayoria de jurisdicciones.
- Solo ingles: no hay soporte multilingue declarado.
- Modo thinking no entrenado: conserva el comportamiento de la base y no debe esperarse mejora en ese modo.
- No apto para decisiones totalmente automatizadas sin revision humana.
- Despliegue publico: no debe exponerse en productos de cara al publico sin salvaguardas propias.
- Problema conocido de configuracion en `merged/config.json` generado por transformers 5.22.1, segun la model card.

## Enlaces

- Hugging Face: https://huggingface.co/samwandosamtin/gemma4-12b-heretic-cyber-v1
- Modelo base: https://huggingface.co/culturerevolt/gemma-4-12b-heretic-abliterated
- Modelo original: https://huggingface.co/google/gemma-4-12B-it
- Dataset Vyber07/cyber-security: https://huggingface.co/datasets/Vyber07/cyber-security
- Dataset jason-oneal/mitre-stix-cve-exploitdb-dataset-alpaca-chatml-harmony: https://huggingface.co/datasets/jason-oneal/mitre-stix-cve-exploitdb-dataset-alpaca-chatml-harmony
- Dataset WNT3D/Ultimate-Offensive-Red-Team: https://huggingface.co/datasets/WNT3D/Ultimate-Offensive-Red-Team
- Referencia citada (Gekhman et al., 2024): no disponible en la informacion proporcionada

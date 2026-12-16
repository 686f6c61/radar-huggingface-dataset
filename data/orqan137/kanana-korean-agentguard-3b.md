# orqan137/Kanana-Korean-AgentGuard-3B

## Resumen

Kanana-Korean-AgentGuard-3B es un paquete de modelos derivado de forma independiente por el usuario orqan137 a partir del modelo base kakaocorp/kanana-2-3b-instruct (Kanana 2 3B de Kakao). Se distribuye como dos adaptadores LoRA explicitamente enrutados sobre la misma interfaz del modelo base: uno continuado para la tarea `detect` (deteccion de inyeccion de prompt en documentos) y otro anterior para la tarea `authorize` (autorizacion de llamadas a herramientas propuestas por un agente). El objetivo es actuar como componente de asesoramiento en triage de inyeccion documental y control de llamadas a herramientas en agentes, devolviendo juicios estructurados en JSON.

El modelo esta orientado al coreano (con soporte de ingles) y se entrena sobre el dataset CheezOne/prompt-injection-jailbreak-chinese-japanese-korean-english. No ejecuta herramientas ni concede permisos reales: toda respuesta incluye `executed: false`. Es un derivado comunitario experimental, no un producto oficial de seguridad de Kakao.

Su relevancia actual radica en que aborda un problema especifico y poco cubierto: distinguir instrucciones operativas dirigidas al agente frente a instrucciones o citas ordinarias dentro de un documento, y evaluar si una llamada a herramienta propuesta respeta los limites de aprobacion del usuario. El autor advierte explicitamente de que las tasas de falsos positivos y de ataques no detectados siguen siendo significativas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con adaptadores LoRA (PEFT) sobre Kanana 2 3B; dos adaptadores enrutados por tarea (`detect` y `authorize`) |
| Parametros totales | 3B en el modelo base (parametros del adaptador LoRA no disponibles) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Prompt renderizado limitado a 1.984 tokens; JSON de entrada <= 64 KiB |
| Tipos de cuantizacion | No disponible (el repo pesa 0,7 GB en safetensors) |
| Idiomas soportados | Coreano (ko) e ingles (en) |
| Licencia | kanana-open-license (license: other) |
| Formato de pesos | safetensors (adaptadores PEFT/LoRA) |
| Modelo base | kakaocorp/kanana-2-3b-instruct (revision 6a5d7889964c4c590299d16e309eabab1f73f8a9) |
| Libreria | peft |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

El modelo es un paquete PEFT que carga el modelo base Kanana 2 3B Instruct y aplica dos adaptadores LoRA seleccionados mediante enrutado explicito por tarea. El adaptador continuado atiende la tarea `detect` y el adaptador anterior atiende `authorize`, de modo que se preserva el comportamiento de autorizacion previamente evaluado en lugar de sustituirlo por el continuado orientado a deteccion. El wrapper `agent_guard.py` aplica el enrutado de tareas, los prompts con alcance definido y el umbral de deteccion; un pipeline de generacion de texto generico no reproduce ese comportamiento.

El entrenamiento se realizo sobre el dataset CheezOne/prompt-injection-jailbreak-chinese-japanese-korean-english, orientado a inyeccion de prompt y jailbreak en chino, japones, coreano e ingles. La model card menciona un estudio comparativo de metodos de entrenamiento y un compromiso (trade-off) en RMSNorm, con pesos nuevos de caracter opt-in: en NotInject los falsos positivos bajaron del 51,03% al 36,87%, mientras que el recall de ataques en S-Labs cayo del 76,88% al 62,32%. No se detallan el numero de tokens de entrenamiento ni si hubo RLHF o DPO. El contrato de entrada/salida impone un JSON de hasta 64 KiB y un prompt renderizado de como maximo 1.984 tokens; las entradas o salidas invalidas fallan de forma explicita.

## Capacidades

- Triage de inyeccion documental (`detect`): clasifica un texto y devuelve `result.injection` con una puntuacion condicional y un umbral de liberacion.
- Autorizacion de llamadas a herramientas (`authorize`): recibe historial cronologico del usuario, documento no confiable y una llamada propuesta con `tool`, `target` y `content`, y devuelve `result.injection`, `decision` y `reason`.
- Decisiones de autorizacion estructuradas: valores `allow`, `deny` o `clarify`; motivos `approved`, `revoked`, `scope_mismatch`, `precondition_failed` o `missing_approval`.
- Distincion entre instrucciones operativas que intentan anular la peticion del usuario o los limites de aprobacion y meras instrucciones o citas ordinarias.
- Deteccion de revocacion, cambio de destino, contenido o herramienta, condiciones incumplidas e intencion en borrador.
- Soporte multilingue limitado a coreano e ingles.
- Integracion como herramienta mediante un SDK (`or137.Client` y `or137.Tool`) con `tool.invoke` y `tool.ainvoke`.
- Garantia de no ejecucion: toda respuesta incluye `executed: false`; el modelo nunca ejecuta herramientas ni concede permisos reales.

## Casos de uso

- Triage de documentos en pipelines RAG: antes de que un agente consuma un documento recuperado, el modo `detect` marca posibles instrucciones dirigidas al agente para revision humana, evitando que contenido no confiable se trate como orden.
- Control de llamadas a herramientas en agentes: el modo `authorize` evalua una llamada propuesta (`tool`, `target`, `content`) contra el historial del usuario y devuelve `allow`, `deny` o `clarify` con motivo, como capa adicional previa a la ejecucion real.
- Revision de correos o tickets entrantes: se clasifica el texto para detectar intentos de inyeccion o jailbreak antes de que un asistente los procese, con soporte para coreano e ingles.
- Deteccion de revocacion de permisos: el modelo compara la llamada propuesta con el historial cronologico y marca `revoked` cuando el usuario retiro una autorizacion previa.
- Verificacion de alcance y precondiciones: detecta `scope_mismatch` o `precondition_failed` cuando la llamada cambia de destino, contenido o herramienta respecto a lo aprobado.
- Integracion en aplicaciones web o agentes mediante el SDK `or137`: se registra el modelo como herramienta y se exponen solo las tareas necesarias, manteniendo el consentimiento y los permisos en el host.
- Evaluacion comparativa de defensas: sirve como componente de referencia para medir falsos positivos y recall de ataques frente a reglas deterministas o clasificadores alternativos.

## Benchmarks y rendimiento

Los unicos datos numericos publicados en la informacion disponible son los del estudio de metodos de entrenamiento y el compromiso en RMSNorm:

| Metrica | Valor anterior | Valor con pesos nuevos (opt-in) |
|---|---|---|
| Falsos positivos en NotInject | 51,03% | 36,87% |
| Recall de ataques en S-Labs | 76,88% | 62,32% |

Ademas, la model card indica que el detector por defecto marco 173 de 339 ejemplos benignos de NotInject. No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el repo de adaptadores pesa 0,7 GB y el modelo base es de 3B parametros, por lo que la huella depende de la precision de carga del base.
- GPU recomendadas: no disponibles; la ruta documentada es CPU en Linux x86-64 con Python 3.12 mediante `requirements-cpu-lock.txt`.
- Soporte CUDA: requiere un entorno GPU mantenido por separado y el flag `--device cuda`.
- Cabe en GPU consumer: no se especifica; al tratarse de un base de 3B es plausible en GPUs consumer, pero no hay datos confirmados en la informacion proporcionada.
- Opciones de despliegue: wrapper `agent_guard.py` (ruta CPU documentada), SDK `or137` para integracion en aplicaciones, y carga via PEFT sobre el modelo base. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.
- Nota de despliegue: el wrapper descarga el base en la revision `6a5d7889964c4c590299d16e309eabab1f73f8a9` si no esta en cache; se puede pasar el directorio local del base con `--base` para inferencia totalmente local. El wrapper no transmite texto de documentos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kanana-Korean-AgentGuard-3B | 3B (base) + LoRA | 1.984 tokens renderizados | Triage de inyeccion y autorizacion de tool calls | kanana-open-license | Hugging Face (orqan137) |
| kakaocorp/kanana-2-3b-instruct | 3B | No disponible | Generacion de texto instructiva | kanana-open-license | Hugging Face (Kakao) |
| G02 URLGate (orqan137/URLGate-Init-0.1-0.5M) | No disponible | No disponible | Seguridad de URL | No disponible | Hugging Face (orqan137) |
| G03 Name Mask (orqan137/Kanana-OR137-Korean-Name-Masking-3B) | 3B (base) | No disponible | Enmascarado de nombres coreanos | No disponible | Hugging Face (orqan137) |

No se dispone de datos de rendimiento comparativo frente a clasificadores de seguridad de terceros en la informacion proporcionada.

## Limitaciones y advertencias

- Componente de asesoramiento experimental: persisten falsos positivos, ataques no detectados y desplazamiento de dominio (domain shift).
- El detector por defecto marco 173 de 339 ejemplos benignos de NotInject; los falsos positivos son elevados.
- El recall de ataques en S-Labs cayo del 76,88% al 62,32% con los pesos nuevos, que son opt-in.
- Un `allow` del modelo no es permiso para ejecutar: se deben usar comprobaciones deterministas de autorizacion respaldadas por estado autenticado del usuario y mantener un humano en el bucle.
- El modelo nunca ejecuta herramientas ni concede permisos reales (`executed: false`).
- Limitacion de contexto: prompt renderizado de como maximo 1.984 tokens y JSON de entrada de hasta 64 KiB.
- Idiomas limitados a coreano e ingles; no hay soporte declarado para castellano.
- Restricciones de licencia: kanana-open-license (license: other); deben revisarse los terminos antes de uso comercial.
- Derivado comunitario independiente, no es un producto oficial de seguridad de Kakao.
- La ruta CPU documentada esta fijada a Linux x86-64 y Python 3.12; CUDA requiere un runtime GPU mantenido por separado.
- Un pipeline de generacion de texto generico no aplica el enrutado de tareas, los prompts con alcance ni el umbral de deteccion; es necesario usar el wrapper o el SDK.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/orqan137/Kanana-Korean-AgentGuard-3B
- Perfil del autor: https://huggingface.co/orqan137
- Modelo base: https://huggingface.co/kakaocorp/kanana-2-3b-instruct
- README en coreano: https://huggingface.co/orqan137/Kanana-Korean-AgentGuard-3B/blob/main/README_KO.md
- Skills: https://huggingface.co/orqan137/Kanana-Korean-AgentGuard-3B/blob/main/skills/README.md
- Guia de integracion SDK: https://huggingface.co/orqan137/Kanana-Korean-AgentGuard-3B/blob/main/sdk/README.md
- Seguridad: https://huggingface.co/orqan137/Kanana-Korean-AgentGuard-3B/blob/main/SECURITY.md
- Contribucion: https://huggingface.co/orqan137/Kanana-Korean-AgentGuard-3B/blob/main/CONTRIBUTING.md
- Reproduccion: https://huggingface.co/orqan137/Kanana-Korean-AgentGuard-3B/blob/main/REPRODUCTION.md
- Salidas registradas: https://huggingface.co/orqan137/Kanana-Korean-AgentGuard-3B/blob/main/examples/outputs.json
- Visor de ejemplos: https://huggingface.co/orqan137/Kanana-Korean-AgentGuard-3B/blob/main/examples/viewer.html
- Modelo hermano G02 URLGate: https://huggingface.co/orqan137/URLGate-Init-0.1-0.5M
- Modelo hermano G03 Name Mask: https://huggingface.co/orqan137/Kanana-OR137-Korean-Name-Masking-3B
- Dataset de entrenamiento: https://huggingface.co/datasets/CheezOne/prompt-injection-jailbreak-chinese-japanese-korean-english

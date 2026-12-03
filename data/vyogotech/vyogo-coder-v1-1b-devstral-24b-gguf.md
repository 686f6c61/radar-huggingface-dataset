# vyogotech/Vyogo-Coder-v1.1b-Devstral-24B-GGUF

## Resumen

Vyogo-Coder v1.1b es un ajuste fino (fine-tune) del modelo Devstral-Small-2-24B-Instruct-2512 de Mistral, especializado en el desarrollo de aplicaciones sobre Frappe Framework v16 y ERPNext. Lo publica vyogotech y se distribuye exclusivamente en formato GGUF cuantizado (Q4_K_M y Q8_0), pensado para despliegue autoalojado con llama.cpp u Ollama. El modelo base tiene 23.572.403.200 parámetros (aproximadamente 24B), por lo que se trata de un modelo denso de gran tamano orientado a tareas de codigo y agentes.

El objetivo declarado es ofrecer "fluidez de dominio" sobre el ecosistema Frappe/ERPNext: generacion de DocTypes, tablas hijas, ciclos contables y de stock, APIs REST de Frappe v16, diseno de roles de minimo privilegio y tests unitarios aislados. El autor lo presenta como alternativa autoalojada de coste cero por token bajo licencia Elastic License 2.0, con soporte de tool calling integrado y un kit de skills especificas de Frappe/Vyogo incluido en el repositorio.

Es relevante para equipos que trabajan con ERPNext y quieren mantener esquemas de clientes y logica de negocio propietaria dentro de su propia infraestructura, sin enviar datos a APIs externas. El contexto de servicio recomendado en la documentacion es de 32.768 tokens, configurable en llama.cpp mediante `--ctx-size`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Devstral-Small-2-24B-Instruct-2512); detalles internos del base no disponibles en la informacion proporcionada |
| Parametros totales | 23.572.403.200 (~24B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 32.768 tokens en la configuracion de servicio documentada (`--ctx-size 32768`); contexto nativo del modelo base no disponible |
| Tipos de cuantizacion | Q4_K_M (13,35 GiB) y Q8_0 (23,33 GiB); pesos BF16 solo bajo acceso enterprise |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Elastic License 2.0 (ELv2), etiquetada como `license: other` con `license_name: elastic-2.0` |
| Formato de pesos | GGUF (llama.cpp/Ollama); ModelCar OCI para OpenShift AI |

## Arquitectura y entrenamiento

El modelo es un fine-tune del checkpoint unsloth/Devstral-Small-2-24B-Instruct-2512, que a su vez deriva de la familia Devstral-Small de Mistral, orientada a agentes de codigo. La informacion disponible no detalla la arquitectura interna del transformer base (numero de capas, dimensiones de atencion, tipo de atencion), ni el volumen de tokens de entrenamiento del ajuste fino, ni la composicion exacta del dataset. Tampoco se especifica si se emplearon tecnicas de RLHF, DPO u otras etapas de alineacion posteriores al preentrenamiento.

La innovacion principal no es arquitectonica sino de especializacion de dominio: el ajuste incorpora conocimiento de Frappe Framework v16 y ERPNext (DocTypes, tablas hijas, ciclos contables y de inventario, APIs REST, roles y permisos, tests aislados) y se distribuye con un kit de servicio (`serving/`) que incluye 12 skills de Frappe/Vyogo y configuracion de tool calling. El autor publica informes de evaluacion en `eval_reports/` con metricas propias de fluidez de ecosistema, fiabilidad factual y validez de codigo v16, aunque no se aportan detalles del proceso de entrenamiento ni del dataset.

## Capacidades

- Generacion de codigo Python para Frappe Framework v16: DocTypes, tablas hijas, controladores, hooks y APIs REST.
- Modelado de aplicaciones ERPNext multi-modulo: ciclos contables, inventario, aprobaciones y flujos de negocio.
- Diseno de seguridad: roles de minimo privilegio, Role Profiles y fixtures filtrados.
- Generacion de tests unitarios de Frappe v16 con aislamiento de pruebas.
- Tool calling / function calling integrado, con formato de chat compatible con llama.cpp (`--jinja`) y Ollama.
- Integracion con agentes de codigo: Ollama, llama.cpp, VS Code, OpenHands y MCP.
- Consultas SQL portables: MariaDB para ERPNext v16/HR/CRM y guia para PostgreSQL 16 en cargas v17.
- Respuestas "grounded": el autor afirma que el modelo declara cuando necesita codigo privado del cliente en lugar de inventar esquemas o comandos.
- Capacidades multilingues limitadas al ingles segun la model card.
- No se documentan capacidades de vision, audio ni modo de razonamiento explicito (thinking mode).

## Casos de uso

- Desarrollo de modulos ERPNext a medida: el modelo genera DocTypes, tablas hijas y controladores con la estructura de Frappe v16, lo que reduce el trabajo de andamiaje en proyectos de agencias.
- Migracion y modernizacion de apps Frappe: ayuda a reescribir logica heredada hacia las APIs REST y convenciones de v16, y a preparar consultas portables entre MariaDB y PostgreSQL 16.
- Revision de seguridad de permisos: propone Roles y Role Profiles de minimo privilegio y fixtures filtrados para auditar el acceso a datos sensibles de ERP.
- Generacion de tests en CI/CD: produce tests unitarios aislados de Frappe v16 que pueden integrarse en pipelines para validar cambios antes de desplegar.
- Agente de codigo en el IDE: con tool calling y `--jinja` en llama-server, se conecta a VS Code u OpenHands para tareas multi-paso de refactorizacion dentro del repositorio del cliente.
- Asistencia interna autoalojada: desplegado en un servidor GPU o VPC privada, responde preguntas sobre el esquema y la logica de negocio sin que los datos salgan del perimetro de la empresa.
- Automatizacion de soporte tecnico interno sobre ERPNext: con contexto de 32K tokens puede mantener conversaciones multi-turno con fragmentos de codigo y documentacion del proyecto.

## Benchmarks y rendimiento

Los datos disponibles son metricas propias del autor, no benchmarks estandar de la comunidad (MMLU, HumanEval, GSM8K). Se presentan tal cual, con la salvedad de que no son verificables de forma independiente:

| Metrica (autor) | Resultado | Notas |
|---|---|---|
| Fluidez de ecosistema | 57/58 (98,3%) | Evaluacion propia |
| Fluidez full-stack | 230/245 (93,9%) | Evaluacion propia |
| Fiabilidad factual | 40/40 (99,99% reportado) | Evaluacion propia |
| Fiabilidad estricta | 38/40 (95,0%) | Evaluacion propia |
| Python Frappe v16 valido y aislamiento de tests | 30/30 (99,99% reportado) | Evaluacion propia |
| Preparacion de servicio GGUF en vivo | 16/16 | Q8_0 y Q4_K_M |
| Flujos ERPNext en vivo | 22/22 frente a 11/22 del baseline 24B sin ajustar | Comparacion del autor |

No se han publicado resultados de benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- VRAM para Q4_K_M: aproximadamente 13,35 GiB de pesos; con contexto de 32K y overhead de KV cache, se recomienda una GPU de 24 GB.
- VRAM para Q8_0: aproximadamente 23,33 GiB de pesos; requiere GPU de 48 GB para contexto completo.
- GPU recomendadas por el autor: L4, A10G o RTX 4090 (24 GB) para Q4_K_M; L40S o A6000 (48 GB) para Q8_0.
- Apple Silicon: 24+ GB de memoria unificada para Q4_K_M y 32+ GB para Q8_0.
- Cabe en GPU de consumo: si, RTX 4090 (24 GB) con Q4_K_M.
- Despliegue: Ollama (`ollama run hf.co/vyogotech/...:Q4_K_M`), llama.cpp (`llama-server` con `--jinja -fa on --n-gpu-layers 99`), Red Hat OpenShift AI / KServe con ModelCar OCI. No se documenta soporte de vLLM para los GGUF publicos (los pesos BF16 para vLLM son de acceso enterprise).
- Parametros de muestreo sugeridos por el autor: `--temp 0.15 --min-p 0.01 --repeat-penalty 1.05`.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Vyogo-Coder v1.1b (Devstral-24B) | ~24B | 32K (config. servicio) | Elastic 2.0 | GGUF | Especializado en Frappe v16/ERPNext |
| Devstral-Small-2-24B-Instruct-2512 (base) | ~24B | No disponible | No disponible en la informacion | Safetensors (via unsloth) | Modelo generalista de codigo y agentes; sin especializacion en Frappe |
| Vyogo-Coder v1 (r8c, baseline) | ~24B | No disponible | Elastic 2.0 | GGUF | Version anterior del mismo autor; baseline de comparacion |

No se dispone de datos de benchmarks estandar que permitan una comparacion cuantitativa con alternativas de la misma categoria.

## Limitaciones y advertencias

- Solo soporta ingles segun la model card; el castellano no esta declarado como idioma soportado.
- La licencia Elastic License 2.0 no es una licencia open source: permite uso interno gratuito, pero restringe ofrecer el software como servicio gestionado y ciertas redistribuciones. Revisar el archivo LICENSE antes de uso comercial.
- Los pesos BF16, los derechos de servicio alojado comercial y el fine-tuning requieren contacto con el equipo enterprise del autor.
- Las metricas de rendimiento son autoinformadas por el autor y no han sido verificadas de forma independiente; no hay resultados en benchmarks estandar.
- Riesgo de alucinacion en esquemas, nombres de metodos o comandos de Frappe/ERPNext fuera del dominio de entrenamiento; el autor afirma que el modelo declara cuando necesita codigo privado, pero conviene validar en produccion.
- La especializacion en Frappe v16/ERPNext puede reducir el rendimiento en tareas generales de codigo frente al Devstral base sin ajustar.
- El contexto de servicio documentado es de 32K tokens; el contexto nativo del modelo base no se especifica.
- El modelo se distribuye solo en GGUF; no hay safetensors publicos, lo que limita el uso con vLLM o TGI sin acceso enterprise.
- Sesgos conocidos: no documentados en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/vyogotech/Vyogo-Coder-v1.1b-Devstral-24B-GGUF
- Modelo base: https://huggingface.co/unsloth/Devstral-Small-2-24B-Instruct-2512
- Version anterior (v1 r8c): https://huggingface.co/vyogotech/Vyogo-Coder-v1-Devstral-24B-GGUF
- Contacto enterprise: dev@vyogo.tech
- Imagenes ModelCar (GHCR): ghcr.io/vyogotech/vyogo-coder-modelcar:v1.1b-q4_k_m y ghcr.io/vyogotech/vyogo-coder-modelcar:v1.1b-q8_0
- Informes de evaluacion: directorio `eval_reports/` del repositorio
- Checksums: archivo `SHA256SUMS.txt` del repositorio

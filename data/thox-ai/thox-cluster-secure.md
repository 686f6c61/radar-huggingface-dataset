# Thox-ai/thox-cluster-secure

## Resumen

thox-cluster-secure es una distribucion configurada del modelo Qwen2.5-72B-Instruct de Alibaba Cloud, publicada por Thox-ai bajo su ecosistema MeshStack. No se trata de un modelo entrenado por THOX: los pesos son byte a byte identicos a la distribucion oficial de Qwen (verificado por SHA-256), y el trabajo de THOX se limita a la configuracion del runtime, un system prompt orientado a seguridad, la capa de clustering MeshStack y la documentacion. El modelo se presenta como una opcion para evaluacion en entornos air-gapped y aislados de red, donde toda la inferencia permanece en infraestructura controlada por el usuario.

El modelo base es un transformer denso de 72.000 millones de parametros con una ventana de contexto de 128K tokens. La distribucion se sirve como GGUF cuantizado en Q4_K_M (47 GB) a traves de Ollama, con `num_ctx` configurado a 131072. La relevancia actual reside en su enfoque local-first: permite desplegar un modelo de gran tamano sin dependencia de APIs externas, algo critico para equipos de seguridad que necesitan evaluar tooling de IA en redes aisladas.

Conviene subrayar que la model card incluye una correccion explicita: versiones anteriores atribuian certificaciones ITAR, FedRAMP, FISMA y CMMC que THOX no posee, y declaraban licencia MIT cuando en realidad los pesos estan bajo Qwen Research License (uso exclusivamente no comercial). Esta ficha recoge unicamente lo que la card vigente afirma.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (base Qwen2.5-72B-Instruct) |
| Parametros totales | 72B |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 128K tokens (num_ctx 131072 en la configuracion Ollama) |
| Tipos de cuantizacion | Q4_K_M (GGUF); otras cuantizaciones de Qwen2.5-72B no documentadas en esta card |
| Idiomas soportados | en (segun la card; el modelo base Qwen2.5 es multilingue, pero esta distribucion declara solo ingles) |
| Licencia | Qwen Research License Agreement, uso no comercial unicamente |
| Formato de pesos | GGUF (distribucion Ollama); el repositorio HF solo contiene la model card y una imagen |
| Tamano de la distribucion | 47 GB (listado de Ollama) |
| Despliegue | Inferencia local via Ollama; orquestacion distribuida via MeshStack (componente separado) |
| Clase de despliegue | Endurecida, apta para air-gap, solo on-premises |

## Arquitectura y entrenamiento

La arquitectura subyacente es la del Qwen2.5-72B-Instruct original: un transformer denso decoder-only con 72.000 millones de parametros, entrenado por Alibaba Cloud sobre un corpus multilingue y afinado con instrucciones y preferencias humanas (RLHF/DPO) segun la documentacion publica de Qwen. THOX no ha realizado ningun entrenamiento ni fine-tuning sobre estos pesos; su aportacion es la configuracion del runtime (parametros de Ollama, contexto servido) y un system prompt con enfoque de seguridad.

La innovacion declarada por THOX no es algorítmica sino de infraestructura: MeshStack, una capa de clustering dispositivo a dispositivo disenada para repartir modelos y compartir computo, memoria y carga de trabajo entre dispositivos. La version fisica de esa idea son los pines magneticos MagStack de los dispositivos ThoxNova; la version actual es una malla over-the-air (con solicitudes de patente en tramitacion). No se documentan en la card innovaciones de decodificacion, atencion lineal ni tecnicas de entrenamiento propias.

## Capacidades

- Generacion de texto y razonamiento de proposito general, heredados de Qwen2.5-72B-Instruct.
- Generacion de codigo y resolucion de problemas matematicos, capacidades propias del modelo base.
- Soporte de tool calling y function calling segun las capacidades del modelo base (no verificado de forma independiente en esta distribucion).
- Razonamiento multi-paso y uso en agentes, limitado por la configuracion de runtime de Ollama.
- Capacidades multilingues del modelo base; esta distribucion declara solo ingles en sus metadatos.
- Inferencia completamente local y apta para air-gap: ninguna llamada sale de la infraestructura del usuario.
- System prompt orientado a seguridad, unico diferenciador funcional frente a thox-cluster-scout (mismos pesos, SHA-256 identico).
- No se documentan capacidades de vision ni audio en esta distribucion.

## Casos de uso

- Evaluacion de seguridad de tooling de IA en redes aisladas: el modelo se ejecuta integramente via Ollama sobre infraestructura propia, sin trafico saliente, lo que permite a equipos de seguridad probar asistentes LLM en entornos air-gapped sin exponer datos.
- Analisis de documentos internos sensibles: con 128K tokens de contexto se pueden procesar informes, politicas o logs extensos localmente, manteniendo la confidencialidad del contenido.
- Asistencia a desarrolladores en entornos restringidos: generacion y revision de codigo en estaciones de trabajo sin acceso a Internet, usando el modelo como copiloto local.
- Prototipado de agentes multi-paso on-premises: el soporte de tool calling del modelo base permite construir flujos de automatizacion que consultan herramientas internas sin salir de la red corporativa.
- Investigacion academica sobre inferencia de gran modelo en local: util para estudiar latencia, consumo de memoria y comportamiento de un modelo de 72B cuantizado en Q4_K_M sobre hardware controlado.
- Base para experimentacion con clustering distribuido: combinado con MeshStack, sirve para evaluar el reparto de inferencia entre varios dispositivos, aunque esta capacidad es un componente separado de la descarga.
- Formacion y demos de IA local-first: permite mostrar un LLM de gran tamano funcionando sin dependencia de la nube en talleres o entornos de laboratorio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de MMLU, HumanEval, GSM8K ni comparativas cuantitativas con otros modelos. Cualquier cifra de rendimiento del modelo base Qwen2.5-72B-Instruct deberia consultarse en la documentacion oficial de Qwen, no en esta distribucion.

## Requisitos de hardware

- VRAM estimada: la cuantizacion Q4_K_M ocupa 47 GB, por lo que se necesita al menos esa cantidad de memoria (VRAM o RAM unificada) mas overhead de contexto; con 128K tokens de contexto el consumo adicional es significativo.
- GPU recomendadas: A100 80 GB, H100 80 GB o configuraciones multi-GPU para servir el modelo completo con contexto largo.
- GPU de consumo: no cabe en una RTX 4090 (24 GB) de forma nativa; requeriria offloading parcial a RAM del sistema, con penalizacion severa de latencia.
- Opciones de despliegue: Ollama (via `ollama run Thox-ai/thox-cluster-secure`); el formato GGUF es compatible con llama.cpp, aunque la card solo documenta Ollama. vLLM y TGI no se mencionan para esta distribucion.
- Latencia y throughput: no disponibles en la informacion proporcionada.
- Distribucion multi-dispositivo: MeshStack puede repartir la carga entre dispositivos, pero es un componente separado de esta descarga y no se detallan requisitos ni rendimiento.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| thox-cluster-secure | 72B | 128K | Qwen Research (no comercial) | Ollama + card en HF | Configuracion de Qwen2.5-72B con system prompt de seguridad |
| Qwen2.5-72B-Instruct (upstream) | 72B | 128K | Qwen Research / comercial con licencia | HF, Ollama | Pesos identicos; sin capa de clustering ni prompt de seguridad |
| thox-cluster-scout | 72B | 128K | Qwen Research (no comercial) | Ollama | Mismos pesos (SHA-256 identico); solo difiere el system prompt |
| Llama 3.3 70B Instruct | 70B | 128K | Llama Community License | HF, multiples runtimes | Alternativa de tamano similar con licencia distinta; benchmarks no comparados aqui |

La comparativa se limita a parametros, contexto, licencia y disponibilidad, ya que no hay datos de rendimiento publicados para esta distribucion. Frente al upstream, la unica diferencia funcional es el system prompt y la configuracion; frente a Scout, practicamente ninguna salvo la presentacion.

## Limitaciones y advertencias

- Licencia: los pesos estan bajo Qwen Research License Agreement, uso exclusivamente no comercial. Cualquier uso comercial requiere licencia separada del licenciante. La card corrige explicitamente una declaracion anterior erronea de licencia MIT.
- Sin certificaciones: THOX no posee ni reclama certificacion ITAR, FedRAMP, FISMA, CMMC ni autorizacion para redes clasificadas; las afirmaciones anteriores al respecto fueron retiradas.
- No es un modelo entrenado por THOX: los pesos son identicos al upstream, por lo que hereda todos los sesgos y limitaciones de Qwen2.5-72B-Instruct.
- Riesgo de alucinacion: inherente al modelo base; no se documentan mitigaciones especificas mas alla del system prompt.
- Idioma: la card declara solo ingles, aunque el modelo base es multilingue; el soporte real de otros idiomas no esta verificado en esta configuracion.
- Contexto: aunque se sirven 131072 tokens, la card advierte que la cifra de 32K mostrada en la etiqueta latest de Ollama es un artefacto de visualizacion; el consumo de memoria con contexto completo es elevado.
- Repositorio HF vacio de pesos: el repo de Hugging Face solo contiene la model card y una imagen; el build ejecutable esta en Ollama, lo que complica la auditoria y la reproducibilidad desde HF.
- Dependencia de Ollama: la distribucion esta empaquetada para ese runtime; no se documentan alternativas de despliegue.
- Madurez: 0 descargas y 0 likes en el momento de la consulta; proyecto reciente (creado en octubre de 2026) sin validacion independiente.

## Enlaces

- Model card en Hugging Face: https://huggingface.co/Thox-ai/thox-cluster-secure
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-72B-Instruct
- Ejecucion via Ollama: `ollama run Thox-ai/thox-cluster-secure`
- Ecosistema THOX: https://thox.ai
- Distribucion hermana (mismos pesos): Thox-ai/thox-cluster-scout (referenciada en la card, sin URL directa en la informacion disponible)
- Papers, blogs o demos adicionales: no disponibles en la informacion proporcionada.

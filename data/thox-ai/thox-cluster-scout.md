# Thox-ai/thox-cluster-scout

## Resumen

thox-cluster-scout es una distribucion configurada por Thox-ai del modelo Qwen2.5-72B-Instruct de Alibaba Cloud, empaquetada para inferencia local mediante Ollama y para despliegues sobre MeshStack, la tecnologia de clustering dispositivo-a-dispositivo de THOX. No se trata de un modelo entrenado por THOX: los pesos son byte-identicos a la distribucion upstream de Qwen (verificado por SHA-256 en la revision de la release del 31 de octubre de 2026), y el trabajo propio del autor se limita a la configuracion de runtime, la capa de clustering, el system prompt y la documentacion.

El modelo se posiciona como el tier de escala departamental de la familia MagStack, orientado a equipos que quieren ejecutar un modelo de 72B en infraestructura propia sin depender de APIs en la nube. La distribucion se sirve como GGUF cuantizado en Q4_K_M con un tamano de 47 GB y una ventana de contexto configurada de 131072 tokens (128K), aunque la etiqueta latest de Ollama muestre 32K por un artefacto de visualizacion.

Es relevante ahora porque ejemplifica una tendencia creciente: la redistribucion de modelos abiertos con configuraciones de despliegue especificas para hardware distribuido y entornos on-premises. Conviene advertir que la licencia es la Qwen Research License, de uso exclusivamente no comercial, y que el autor ha retirado de la model card cifras previas de ahorro de costes, productividad y concurrencia por carecer de evidencia de despliegue.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen2.5-72B-Instruct) |
| Parametros totales | 72B |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | 131072 tokens en la configuracion Ollama (128K); 32K en la etiqueta latest por artefacto de visualizacion |
| Tipos de cuantizacion | Q4_K_M (GGUF) en la distribucion publicada |
| Idiomas soportados | 100+ segun catalogo; la model card declara solo en |
| Licencia | Qwen Research License Agreement (uso no comercial) |
| Formato de pesos | GGUF (servido via Ollama); el repositorio de Hugging Face no contiene pesos |
| Tamano de la distribucion | 47 GB (listado de Ollama) |
| Modelo base | Qwen/Qwen2.5-72B-Instruct |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen2.5-72B-Instruct, un transformer decoder-only denso de 72 mil millones de parametros desarrollado por Alibaba Cloud. THOX no ha entrenado ni ajustado estos pesos: la model card es explicita al afirmar que el trabajo propio reside en la capa de clustering MeshStack, la configuracion de runtime, el system prompt y la documentacion, nunca en los pesos. Por tanto, no hay datos propios de entrenamiento, numero de tokens, composicion del dataset ni procesos de RLHF o DPO atribuibles a esta distribucion.

La innovacion declarada por el autor es de despliegue, no de modelado: MeshStack permite distribuir el modelo y compartir computo, memoria y carga de trabajo entre dispositivos, originalmente mediante conexion fisica con pines magneticos (MagStack) y hoy tambien por via inalambrica. Esta capa de orquestacion se distribuye por separado del modelo. La configuracion Ollama sirve el modelo con num_ctx de 131072 tokens y cuantizacion Q4_K_M.

## Capacidades

- Generacion de texto y razonamiento de proposito general, heredados de Qwen2.5-72B-Instruct.
- Analisis de documentos y trabajo con conocimiento de equipo, segun el uso previsto declarado.
- Ventana de contexto larga de 128K tokens en la configuracion servida, adecuada para documentos extensos y conversaciones multi-turno.
- Inferencia local en hardware propio mediante Ollama.
- Orquestacion distribuida multi-dispositivo a traves de MeshStack (componente separado del modelo).
- Soporte multilingue declarado de mas de 100 idiomas en catalogo, aunque la model card solo lista ingles.
- Tool calling, function calling y modo thinking: no disponible en la informacion proporcionada para esta distribucion concreta.

## Casos de uso

- Evaluacion de inferencia local a escala departamental: un equipo puede desplegar el modelo en Ollama sobre servidores propios y medir latencia y calidad reales antes de comprometerse con infraestructura mayor, sin depender de APIs externas.
- Analisis de documentacion interna: con 128K tokens de contexto, el modelo puede procesar manuales, contratos o informes extensos de una sola pasada, manteniendo los datos dentro de la organizacion.
- Pruebas de concepto de computo distribuido: sirve para validar la capa MeshStack agrupando varios dispositivos y repartiendo la carga de un modelo de 72B, util en laboratorios de I+D.
- Investigacion academica no comercial: la licencia Qwen Research permite su uso en proyectos de investigacion y evaluacion, lo que encaja con el uso previsto declarado por el autor.
- Asistencia en conocimiento de equipo: redaccion, resumen y respuesta sobre corpus internos en un entorno controlado on-premises.
- Base para configuraciones especializadas: al ser una distribucion configurada, un equipo puede partir de esta receta (Q4_K_M, num_ctx 131072, system prompt) y adaptarla a su propio hardware o dominio.
- Escenarios de borde y local-first: despliegue en dispositivos ThoxNova o hardware equivalente donde la privacidad y la ausencia de conectividad a la nube son requisitos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que no se reclama ninguna cifra de benchmark, throughput, latencia, concurrencia, uptime, ahorro de costes ni cumplimiento para esta release, y que las cifras anteriores fueron retiradas por falta de evidencia de despliegue.

## Requisitos de hardware

- VRAM estimada para inferencia: la distribucion Q4_K_M ocupa 47 GB, por lo que se necesita al menos esa cantidad de memoria entre GPU y RAM del sistema; no se dispone de cifras oficiales de VRAM minima.
- GPU recomendadas: no disponible en la informacion proporcionada; por tamano, un modelo de 72B en Q4_K_M requiere GPUs de clase profesional con 48 GB o mas de VRAM (por ejemplo, A100 80 GB, H100, o varias GPUs menores agregadas), pero esto es una estimacion por tamano, no un dato del autor.
- Cabe en GPU de consumo: no de forma individual con las tarjetas actuales de 24 GB o menos; requeriria offloading a RAM o agregacion multi-dispositivo.
- Opciones de despliegue: Ollama (via `ollama run Thox-ai/thox-cluster-scout`); MeshStack para orquestacion distribuida (componente separado). Otros runtimes como vLLM, llama.cpp o TGI no estan documentados para esta distribucion.
- Latencia y throughput: no disponible; el autor no reclama cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato / acceso | Notas |
|---|---|---|---|---|---|
| thox-cluster-scout | 72B | 128K (config. Ollama) | Qwen Research (no comercial) | GGUF Q4_K_M via Ollama | Redistribucion configurada de Qwen2.5-72B-Instruct; pesos identicos al upstream |
| Qwen2.5-72B-Instruct | 72B | 128K (hasta 131K) | Qwen Research / Qwen License | Safetensors, GGUF, multiples | Modelo base original de Alibaba Cloud; misma capacidad, sin capa de clustering |
| thox-cluster-secure | 72B | 128K (config. Ollama) | Qwen Research (no comercial) | GGUF Q4_K_M via Ollama | Misma distribucion de pesos (SHA-256 identico); difiere solo en system prompt y presentacion (configuracion enfocada a seguridad) |
| Alternativas de 70B de proposito general | ~70B | variable | variable | variable | No disponible en la informacion proporcionada |

La comparativa mas directa es con el propio Qwen2.5-72B-Instruct: funcionalmente equivalentes en pesos, difieren en el empaquetado, la configuracion de contexto y la capa de despliegue distribuido. thox-cluster-secure es practicamente identico salvo por el system prompt.

## Limitaciones y advertencias

- Licencia restrictiva: los pesos estan bajo la Qwen Research License Agreement, de uso exclusivamente no comercial. Cualquier uso comercial requiere una licencia separada del licenciante. Versiones anteriores de la model card indicaban erroneamente MIT y marketing comercial.
- No es un modelo entrenado por THOX: no debe evaluarse como una mejora sobre Qwen2.5-72B-Instruct; su valor esta en la configuracion y el empaquetado.
- Sin evidencia de rendimiento: el autor ha retirado todas las cifras de benchmark, latencia, throughput, concurrencia, ahorro y cumplimiento por carecer de respaldo. No hay datos que permitan comparar su rendimiento real.
- Repositorio sin pesos: el repositorio de Hugging Face (0.0 GB) solo contiene la model card y una imagen; el build ejecutable esta en Ollama. No es un repositorio de pesos descargables en safetensors.
- Idioma: la model card declara solo ingles, pese a que el catalogo menciona mas de 100 idiomas; el soporte multilingue real no esta verificado para esta configuracion.
- Riesgo de alucinacion: inherente a los modelos de lenguaje de esta clase; no hay evaluaciones especificas publicadas para esta distribucion.
- Sesgos: no documentados en la informacion proporcionada.
- Artefacto de visualizacion de contexto: la etiqueta latest de Ollama muestra 32K aunque la configuracion sirve 131072; conviene verificar el num_ctx efectivo en produccion.
- Dependencia de MeshStack: las capacidades de clustering multi-dispositivo requieren el componente MeshStack, distribuido por separado, y no estan cubiertas por este repositorio.

## Enlaces

- Hugging Face: https://huggingface.co/Thox-ai/thox-cluster-scout
- Build ejecutable en Ollama: https://ollama.com/Thox-ai/thox-cluster-scout
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-72B-Instruct
- Ecosistema THOX: https://thox.ai
- Paper, blog o repositorio adicionales: no disponible en la informacion proporcionada.

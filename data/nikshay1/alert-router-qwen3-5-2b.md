# Nikshay1/alert-router-qwen3.5-2b

## Resumen

alert-router-qwen3.5-2b es un adaptador LoRA sobre el modelo base Qwen 3.5 2B, desarrollado por el usuario Nikshay1 en el contexto del Adaptive Intelligence Challenge de Adaption. Su funcion es muy concreta: recibe una alerta de Prometheus/Grafana en estado de disparo y devuelve la primera llamada a herramienta que un ingeniero de guardia o un agente deberia ejecutar, con los argumentos construidos a partir de la propia alerta. El modelo elige entre siete herramientas del servidor mcp-grafana: query_prometheus, query_loki_logs, search_tempo_traces, query_pyroscope, check_datasources_health, alerting_rules_read y get_current_oncall_users.

El modelo resuelve un problema acotado pero recurrente en operaciones: automatizar el triaje inicial de alertas. En lugar de que un agente generalista tenga que decidir sobre la marcha que consultar primero, este adaptador devuelve una estructura JSON con la herramienta, los argumentos, una lista de siguientes pasos sugeridos y una justificacion breve. La salida incluye consultas PromQL o LogQL ancladas en las etiquetas de la alerta original, lo que reduce el riesgo de consultas genericas o inventadas.

La relevancia del modelo reside en su enfoque de evaluacion: se midio contra reglas de palabras clave y contra el modelo base sin ajustar, con conjuntos de test separados por familias de alertas y por autor de las reglas. Sobre alertas externas de los mixins de Grafana, el adaptador alcanza una precision de herramienta de 0,833 frente a 0,424 del modelo base, con un JSON valido en el 98,5% de los casos. El adaptador tiene un tamano de repositorio de 0,1 GB y licencia Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre transformer decoder (Qwen 3.5 2B) |
| Parametros totales | no disponible (adaptador LoRA; el modelo base es de 2B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT) |

## Arquitectura y entrenamiento

El adaptador se entrena con instruction tuning mediante LoRA sobre todas las proyecciones de atencion y MLP del modelo base Qwen 3.5 2B. La configuracion de LoRA es r=16, alpha=32 y dropout 0, con scheduler coseno. El entrenamiento se realizo con Adaption AutoScientist. El adaptador se distribuye como pesos PEFT en safetensors y requiere cargar el modelo base Qwen/Qwen3.5-2B por separado.

Los datos de entrenamiento son 1.411 reglas de alerta reales procedentes de awesome-prometheus-alerts y kube-prometheus, agrupadas en 122 familias, de las cuales 107 tienen el runbook oficial de diagnostico adjunto. Cada regla se renderiza como una notificacion en estado de disparo con etiquetas concretas (pod, instance, namespace) que respetan los matchers de la regla y rompen su umbral. El etiquetado lo realizaron Claude Sonnet y OpenAI gpt-6.2-sol de forma independiente contra una rubrica escrita; ambos coincidieron en la primera herramienta en el 80,6% de las alertas y en el 85,7% del conjunto externo. Los conjuntos de test conservan solo las alertas con acuerdo entre ambos. El entrenamiento usa las etiquetas de Claude.

Se aplico un rebalanceo porque solo 16 de las 1.197 filas de entrenamiento iniciales eran alertas de pyroscope: cada alerta etiquetada con una herramienta rara se renderizo cuatro veces mas con valores de etiqueta nuevos, y se reescribieron las consultas de la respuesta para que coincidieran. Las alertas de logs recibieron una copia extra y las de metricas ninguna, resultando en 2.184 filas de entrenamiento. La version final (v4) se entreno 5 epocas con lr 4e-4 sobre esas 2.184 filas, con un win rate de 0,900 en AutoScientist.

## Capacidades

- Clasificacion de alertas: dado un aviso de Prometheus/Grafana en estado de disparo, selecciona la primera herramienta adecuada entre siete opciones del ecosistema mcp-grafana.
- Construccion de argumentos: genera los parametros de la herramienta a partir de las etiquetas de la alerta, incluyendo consultas PromQL y LogQL ancladas en nombres de metricas y valores de etiqueta presentes en el aviso.
- Salida estructurada: devuelve un objeto JSON con los campos tool, args, next y why, con una tasa de JSON valido del 100% en el conjunto de familias reservadas y del 98,5% en el conjunto externo.
- Sugerencia de siguientes pasos: el campo next propone herramientas de seguimiento coherentes con el diagnostico inicial.
- Justificacion breve: el campo why explica en una frase por que se elige esa herramienta y esa consulta.
- Tool calling orientado a observabilidad: cubre metricas (query_prometheus), logs (query_loki_logs), trazas (search_tempo_traces), perfiles (query_pyroscope), salud de fuentes de datos (check_datasources_health), reglas de alerta (alerting_rules_read) y guardias (get_current_oncall_users).
- Capacidades multilingues: no disponibles.
- Modo thinking, vision o audio: no disponibles.

## Casos de uso

- Triaje automatico de alertas en guardia: cuando salta una alerta de Prometheus, el adaptador devuelve en una sola llamada la herramienta y la consulta concreta que el ingeniero de guardia deberia ejecutar primero, evitando la busqueda manual entre dashboards y paneles. Es adecuado porque su salida esta anclada a las etiquetas de la alerta y reduce el tiempo hasta la primera consulta util.
- Enrutamiento de alertas en un agente SRE: el adaptador actua como primer paso de un agente mayor que, tras recibir el JSON, ejecuta la herramienta contra mcp-grafana y continua el diagnostico con los pasos sugeridos en el campo next. Su formato JSON estricto facilita el encadenamiento sin parseo defensivo.
- Generacion de consultas LogQL y PromQL contextualizadas: para alertas de logs, el modelo construye selectores de etiqueta y filtros de texto basados en el pod, namespace y contenedor del aviso, lo que sirve como punto de partida para investigaciones manuales o como consulta inicial en un cuaderno de incidentes.
- Clasificacion y priorizacion de alertas en pipelines de notificacion: integrado en un webhook de Alertmanager, el adaptador puede etiquetar cada alerta entrante con la herramienta recomendada y enrutarla al equipo o al runbook correspondiente, aprovechando que su precision se mantiene estable entre familias conocidas y alertas externas (0,838 frente a 0,833).
- Asistencia a equipos de plataforma con reglas propias: al haber sido evaluado contra los mixins de Loki, Tempo y Mimir de Grafana, el adaptador es util en entornos que usan esas reglas de terceros, donde las reglas de palabras clave caen a 0,621 de precision y el adaptador mantiene 0,833.
- Automatizacion de primeros auxilios en incidentes: el campo why y la lista next permiten generar un resumen inicial del incidente y una secuencia de comprobaciones para el canal de incidentes, sin necesidad de que un humano decida la primera consulta.
- Formacion y simulacros de guardia: el adaptador puede usarse para generar respuestas de referencia en ejercicios de on-call, comparando la decision del ingeniero con la herramienta y la consulta propuestas por el modelo.

## Benchmarks y rendimiento

Los resultados se midieron sobre dos conjuntos de test no usados en entrenamiento ni en seleccion de modelo. El primero son 167 alertas de 24 familias completas reservadas, de las mismas fuentes publicas que el entrenamiento. El segundo son 66 alertas externas de los mixins de Loki, Tempo y Mimir de Grafana, de otro autor, eliminando toda regla cuyo nombre aparezca en las fuentes de entrenamiento.

| Modelo | JSON valido | Precision de herramienta | Macro-F1 | Consulta anclada en la alerta |
|---|---|---|---|---|
| Reglas de palabras clave (familias reservadas) | 1,000 | 0,778 | 0,691 | no aplica |
| Qwen 3.5 2B sin ajustar (familias reservadas) | 0,976 | 0,581 | 0,131 | 0,853 |
| Qwen 3.5 2B sin ajustar + rubrica completa en el prompt (familias reservadas) | 0,994 | 0,629 | 0,333 | 0,887 |
| alert-router (familias reservadas) | 1,000 | 0,838 | 0,617 | 0,961 |
| Reglas de palabras clave (alertas externas) | 1,000 | 0,621 | 0,330 | no aplica |
| Qwen 3.5 2B sin ajustar (alertas externas) | 0,970 | 0,424 | 0,171 | 0,797 |
| Qwen 3.5 2B sin ajustar + rubrica (alertas externas) | 1,000 | 0,591 | 0,241 | 0,852 |
| alert-router (alertas externas) | 0,985 | 0,833 | 0,676 | 1,000 |

Ganancias en precision de herramienta con intervalos bootstrap del 95% (4.000 remuestreos):

- Sobre el modelo sin ajustar, familias reservadas: +18,0 a +33,5 puntos.
- Sobre las reglas de palabras clave, alertas externas: +7,6 a +33,3 puntos.
- Sobre las reglas de palabras clave, familias reservadas: -2,4 a +14,4 puntos, no significativo con este tamano de muestra.

El autor advierte que el macro-F1 debe leerse con cautela porque algunas herramientas tienen entre 1 y 3 alertas de test: check_datasources_health tiene 2, query_pyroscope tiene 3, y el conjunto externo tiene 1 alerta de search_tempo_traces. Una sola respuesta puede mover el macro-F1 hasta 20 puntos. La precision de herramienta y los intervalos son las metricas mas estables.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador anade un sobrecoste minimo sobre el modelo base de 2B. En fp16 el modelo base ronda los 4 GB de pesos, por lo que la inferencia completa cabe en GPUs de consumo con 8 GB o mas. En cuantizacion de 4 bits el modelo base puede ocupar alrededor de 1,5-2 GB. El adaptador LoRA en si ocupa una fraccion muy pequena de los 0,1 GB del repositorio.
- GPU recomendadas: cualquier GPU consumer reciente con 8 GB o mas (RTX 3060, RTX 4060, RTX 4070) es suficiente para fp16. Para mayor throughput en produccion, A100, H100 o L40S permiten servir muchas peticiones concurrentes.
- Cabe en GPU consumer: si, en tarjetas de 8 GB o mas en fp16 y en tarjetas de 4-6 GB con cuantizacion.
- Opciones de despliegue: vLLM y TGI para servicio de alto throughput con soporte de adaptadores LoRA; llama.cpp y Ollama para despliegue local si se fusiona el adaptador con el modelo base o se convierte a GGUF; transformers con peft para cargar el adaptador directamente sobre el modelo base.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Precision de herramienta (alertas externas) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| alert-router-qwen3.5-2b | adaptador sobre 2B | no disponible | 0,833 | Apache-2.0 | Hugging Face y Kaggle |
| Qwen 3.5 2B sin ajustar | 2B | no disponible | 0,424 | no disponible | Hugging Face |
| Reglas de palabras clave | no aplica | no aplica | 0,621 | no disponible | no disponible |

No se dispone de datos de otros adaptadores especializados en triaje de alertas de observabilidad en la informacion proporcionada. La comparativa se limita al modelo base y a las reglas de palabras clave usadas como referencia por el autor.

## Limitaciones y advertencias

- El adaptador solo elige entre siete herramientas de mcp-grafana. No cubre otras herramientas del ecosistema ni APIs fuera de ese conjunto.
- El campo macro-F1 es inestable por el reducido numero de alertas de test para algunas herramientas (check_datasources_health con 2, query_pyroscope con 3, search_tempo_traces con 1 en el conjunto externo).
- La ventaja sobre las reglas de palabras clave en familias reservadas no es estadisticamente significativa con el tamano de muestra actual (-2,4 a +14,4 puntos).
- Los conjuntos de test conservan solo alertas donde Claude y gpt-6.2-sol coincidieron en la primera herramienta, lo que puede excluir casos ambiguos y favorecer un rendimiento aparente mayor.
- El entrenamiento usa las etiquetas de un solo modelo (Claude), lo que puede introducir sesgos sistematicos en la eleccion de herramienta.
- No hay informacion sobre sesgos linguisticos, de dominio o culturales, ni sobre tasas de alucinacion fuera del dominio de alertas.
- No hay datos sobre idiomas soportados; el modelo esta entrenado sobre alertas en ingles y no se ha evaluado su comportamiento en otros idiomas.
- La licencia del adaptador es Apache-2.0, pero los datos de entrenamiento conservan sus licencias originales: las reglas de awesome-prometheus-alerts son CC BY 4.0, las de kube-prometheus y los runbooks son Apache-2.0, y el conjunto de test externo procede de repositorios AGPL-3.0 (Loki, Tempo, Mimir).
- El modelo base Qwen 3.5 2B debe cargarse por separado y su licencia y condiciones de uso son las del modelo base, no las del adaptador.
- El autor probo la aumentacion de datos de Adaption y no la uso: una ejecucion de 500 filas devolvio preguntas y respuestas generales sobre finanzas, WordPress y contrasenas, sin alertas. El ejemplo se conserva en runs/augment-probe/.
- No se han publicado datos de latencia, throughput ni consumo de memoria en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Nikshay1/alert-router-qwen3.5-2b
- Modelo en Kaggle: https://www.kaggle.com/models/nikshay0/alert-router-qwen3-5-2b
- Codigo, datos y predicciones en GitHub: https://github.com/Nikshay1/alert-router
- Rubrica de etiquetado: https://github.com/Nikshay1/alert-router/blob/main/prompts/rubric.md
- Servidor mcp-grafana: https://github.com/grafana/mcp-grafana
- Fuente de alertas awesome-prometheus-alerts: https://github.com/samber/awesome-prometheus-alerts
- Fuente de alertas kube-prometheus: https://github.com/prometheus-operator/kube-prometheus
- Runbooks oficiales: https://github.com/prometheus-operator/runbooks
- Modelo base Qwen 3.5 2B: https://huggingface.co/Qwen/Qwen3.5-2B
- AutoScientist de Adaption: no disponible

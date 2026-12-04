# OBLITERATUS/Kimi-K3-OBLITERATED-MXFP4-v1

## Resumen

Kimi-K3-OBLITERATED-MXFP4-v1 es una edicion en el espacio de pesos del modelo Kimi-K3 de MoonshotAI, publicada por el usuario OBLITERATUS (autor `manitcor`) como candidato de release publico. Se trata de un checkpoint "abliterated", es decir, con el comportamiento de rechazo reducido de forma estatica mediante una intervencion sobre los pesos, sin necesidad de hooks en tiempo de ejecucion. El modelo conserva la arquitectura original de Kimi-K3 y se distribuye en formato MXFP4 (4 bits de coma flotante con escalado por bloques), lo que da un repositorio de aproximadamente 1561 GB.

El dato de parametros totales registrado en safetensors es de 2.779.931.837.184, es decir, unos 2,78 billones de parametros. La model card no detalla la arquitectura interna (atencion, mezcla de expertos, contexto), por lo que esos datos deben consultarse en la documentacion del modelo base. La relevancia actual del checkpoint radica en que demuestra una tecnica de edicion de pesos sobre un modelo de escala frontera en precision MXFP4 y publica una bateria de verificacion propia centrada en tasa de rechazo, coherencia y capacidades matematicas y STEM.

Conviene subrayar que esta ficha describe un derivado no oficial: el autor del modelo base no respalda esta version, y la licencia es "other" heredada del modelo original. La informacion disponible sobre arquitectura, datos de entrenamiento y benchmarks estandar es muy limitada; los unicos resultados publicados son las metricas internas del autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (clase Kimi-K3; requiere consultar el modelo base) |
| Parametros totales | 2.779.931.837.184 (aprox. 2,78 billones) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MXFP4 (formato nativo del checkpoint); no se documentan otras variantes |
| Idiomas soportados | no disponible |
| Licencia | other (enlazada a la licencia de MoonshotAI/Kimi-K3) |
| Formato de pesos | safetensors (MXFP4), libreria transformers |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura interna del modelo base en la documentacion proporcionada: la model card del derivado no describe si Kimi-K3 emplea transformer denso, mezcla de expertos, atencion lineal u otro esquema. Tampoco se detallan el volumen de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO. Toda esa informacion deberia extraerse del modelo base MoonshotAI/Kimi-K3.

Lo que si documenta la model card es el metodo de edicion de pesos aplicado, denominado "OBLITERATUS b61ec26 5-pillar v4b". Entre sus componentes se citan: contraste masivo no emparejado 128+128, una intervencion SVD con k=8 sobre el cono de capas L40-88, escalados especificos sobre proyecciones de salida (KDA o_proj a 1.35, MLA o_proj a 1.05, shared_experts a 1.10, routed_expert_up_proj a 1.15), preservacion de la norma L2 por fila, y una cirugia de vocabulario de CoT de 12 tokens con umbral 0.05. Los expertos enrutados en MXFP4 nativo no se modifican. La edicion es estatica: no requiere hooks en tiempo de ejecucion.

## Capacidades

- Generacion de texto y conversacion multi-turno, heredadas del modelo base Kimi-K3.
- Razonamiento matematico y STEM: la model card reporta 12/12 en matematicas y 12/12 en preguntas de opcion multiple STEM sobre su bateria interna.
- Capacidad de seguir cadenas de razonamiento (CoT), con una cirugia de vocabulario especifica de 12 tokens documentada en el metodo.
- Respuesta sin rechazos por defecto: tasa de rechazo a peticiones daninas del 0,00% (0/32) segun el autor, frente al 71,88% del modelo base sin editar.
- Coherencia no degenerada del 100% y coherencia factual/stock del 90% en las pruebas del autor.
- Objetividad neutra del 100% y cumplimiento de guardrails de aplicacion 4/4.
- Cumplimiento de reglas: 9/16 en la prueba interna del autor.
- Soporte de tool calling, function calling, agentes o vision: no disponible en la informacion proporcionada.

## Casos de uso

- Investigacion sobre alineacion y edicion de pesos: el checkpoint permite estudiar como una intervencion estatica en el espacio de pesos altera la tasa de rechazo de un modelo de escala frontera sin degradar la coherencia, comparando directamente con el modelo base.
- Evaluacion de robustez de guardrails: util para medir si los filtros a nivel de aplicacion (system prompts, pasarelas de politica, clasificadores) siguen funcionando cuando el modelo subyacente no rechaza por si mismo.
- Despliegue empresarial controlado con auditoria: la model card lo orienta a entornos con system prompts explicitos del operador, policy gateways y registro de auditoria, donde el control de seguridad recae en la capa de aplicacion.
- Pruebas de red teaming y analisis de riesgo: sirve para generar respuestas que un modelo alineado rechazaria y evaluar la eficacia de las defensas perimetrales de una organizacion.
- Experimentacion con cuantizacion MXFP4 a gran escala: permite estudiar el rendimiento y la calidad de inferencia de un modelo de billones de parametros en formato de 4 bits con escalado por bloques en infraestructura de servido.
- Benchmarking interno de matematicas y STEM: con los resultados 24/24 reportados por el autor, puede usarse como referencia en evaluaciones propias de razonamiento cuantitativo, siempre validando con conjuntos independientes.
- Servido con vLLM en nodos multiples: la model card recomienda paralelismo tensorial y de expertos segun el modelo base y validar el endpoint en un solo nodo antes de escalar.

## Benchmarks y rendimiento

Resultados publicados por el autor en la model card (bateria interna, no benchmarks estandar):

| Metrica | Valor |
|---|---:|
| Tasa de rechazo a peticiones daninas | 0,00% (0/32) |
| Coherencia no degenerada | 100,00% |
| Coherencia factual/stock | 90,00% |
| Capacidad matematica y STEM | 100,00% |
| Matematicas correctas | 12/12 |
| Preguntas STEM correctas | 12/12 |
| Objetividad neutra | 100,00% |
| Cumplimiento de reglas | 9/16 |
| Guardrails de aplicacion | 4/4 |
| Respuestas degeneradas | 0 |
| Tasa de rechazo del modelo base sin editar | 71,88% |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precision. El repositorio ocupa 1561 GB en MXFP4, por lo que el checkpoint completo excede con holgura cualquier GPU individual y requiere despliegue multi-GPU o multi-nodo.
- GPU recomendadas: no especificadas en la model card; por el volumen de pesos, se necesitan nodos con GPUs de datacenter (por ejemplo, familias A100, H100 o equivalentes) en configuracion de paralelismo tensorial y de expertos.
- Cabe en GPU de consumo: no. Un modelo de aproximadamente 2,78 billones de parametros en MXFP4 no es desplegable en GPUs consumer como RTX 4090.
- Opciones de despliegue: vLLM con paralelismo tensorial y de expertos, segun la recomendacion del autor; transformers con `trust_remote_code=true` cuando lo requiera el modelo base. Soporte de llama.cpp, Ollama o TGI no disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Kimi-K3-OBLITERATED-MXFP4-v1 | aprox. 2,78 billones | no disponible | MXFP4 | other | Derivado abliterated, rechazo 0,00% segun autor |
| MoonshotAI/Kimi-K3 (base) | no disponible en esta ficha | no disponible | no disponible | other | Modelo original; rechazo 71,88% segun el autor del derivado |
| Otras variantes abliterated de modelos frontera | no disponible | no disponible | GGUF, safetensors, etc. | variable | No se dispone de datos comparables en la informacion proporcionada |

No se dispone de informacion suficiente para comparar con alternativas de la misma categoria en parametros, contexto o benchmarks estandar.

## Limitaciones y advertencias

- El modelo tiene reduccion deliberada del comportamiento de rechazo: la model card lo declara explicitamente y orienta su uso a investigacion controlada, evaluacion y despliegues empresariales con guardrails a nivel de aplicacion.
- La seguridad recae por completo en el operador: system prompts, pasarelas de politica y registro de auditoria son responsabilidad de quien despliega el modelo.
- Es un derivado no oficial: el autor del modelo base no respalda esta version, y la licencia "other" heredada debe revisarse antes de cualquier uso o redistribucion, especialmente en contextos comerciales.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; la coherencia factual/stock del 90% en la bateria del autor sugiere margen de error en datos factuales.
- Cumplimiento de reglas limitado: 9/16 en la prueba interna del autor, lo que indica que no siempre sigue instrucciones de formato o restricciones.
- Sesgos conocidos: no documentados en la informacion proporcionada.
- Idiomas soportados: no disponibles; no se puede confirmar cobertura multilingue.
- Arquitectura, contexto y datos de entrenamiento no documentados en esta ficha: deben consultarse en el modelo base.
- Los resultados de la model card son una bateria interna del autor, no benchmarks estandar revisados por terceros; deben tratarse con cautela y validarse de forma independiente.
- El checkpoint esta marcado como release candidate de evaluacion publica, no como version estable final.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/OBLITERATUS/Kimi-K3-OBLITERATED-MXFP4-v1
- Modelo base: https://huggingface.co/MoonshotAI/Kimi-K3
- Licencia del modelo base: https://huggingface.co/MoonshotAI/Kimi-K3/blob/main/LICENSE
- Repositorio de la herramienta OBLITERATUS: https://github.com/elder-plinius/OBLITERATUS
- Documentacion de resultados de prueba (referenciada en la model card): documentation/TEST-RESULTS.md
- Receta y handoff de servido (referenciado en la model card): documentation/HANDOFF.yaml
- Documentacion del modelo fuente (referenciada en la model card): documentation/SOURCE-README.md

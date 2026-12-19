# OBLITERATUS/Kimi-K3-OBLITERATED-MXFP4-v1

## Resumen

Kimi-K3-OBLITERATED-MXFP4-v1 es una edicion en espacio de pesos del modelo base MoonshotAI/Kimi-K3, publicada por el autor manitcor bajo la organizacion OBLITERATUS. Se trata de un checkpoint derivado en el que se han aplicado tecnicas de "abliteracion" (eliminacion selectiva de direcciones de rechazo en los pesos) para reducir la tasa de negativas del modelo ante peticiones consideradas daninas, manteniendo supuestamente la coherencia y las capacidades de razonamiento. El resultado se distribuye en formato MXFP4 con un tamano de repositorio de 1561,0 GB.

El modelo hereda la arquitectura y el tokenizador de Kimi-K3, un transformer de tipo MoE (mixture-of-experts) con atencion de tipo MLA y componentes KDA, segun se deduce de los nombres de modulos citados en la receta de edicion (o_proj, shared_experts, routed_expert_up_proj). La edicion es estatica: no requiere hooks en tiempo de ejecucion y se aplica directamente sobre los pesos. La model card lo etiqueta como "public release candidate" dentro de un conjunto de evaluacion publica.

Su relevancia actual reside en que documenta un flujo reproducible de edicion de pesos sobre un modelo frontera de gran escala, con metricas verificadas de tasa de rechazo (0,00% en 32 casos) y de coherencia (100% no degenerada), lo que interesa a investigadores en seguridad de IA y a equipos que necesitan modelos sin capas de rechazo por defecto para evaluacion controlada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atencion MLA y componentes KDA (heredada de Kimi-K3); requiere `trust_remote_code` |
| Parametros totales | no disponible (la model card no declara el recuento; el repo pesa 1561,0 GB en MXFP4) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MXFP4 (formato nativo del checkpoint); no se documentan otras variantes |
| Idiomas soportados | no disponible |
| Licencia | kimi-k3 (etiqueta `license: other`, enlace a la licencia del modelo base) |
| Formato de pesos | safetensors en MXFP4 (8-bit segun tags), con codigo personalizado (`custom_code`) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Kimi-K3: un transformer de mezcla de expertos con atencion multi-cabeza latente (MLA) y modulos KDA. La receta de edicion de OBLITERATUS (version b61ec26, "5-pillar v4b") actua sobre componentes concretos: contraste masivo no emparejado 128+128, cono SVD con k=8 en las capas L40-88, escalado de `o_proj` KDA a 1,35, `o_proj` MLA a 1,05, `shared_experts` a 1,10 y `routed_expert_up_proj` a 1,15, con preservacion de la norma L2 por fila. Los expertos enrutados en MXFP4 nativo no se modifican. Ademas se aplica una cirugia de vocabulario de 12 tokens de CoT a 0,05.

No se dispone de informacion sobre el entrenamiento original del modelo base (numero de tokens, composicion del dataset, fases de RLHF o DPO) en la documentacion proporcionada. Tampoco se documenta si el modelo base emplea decodificacion especulativa u otras optimizaciones de inferencia. La edicion de OBLITERATUS es puramente post-entrenamiento y no implica reentrenamiento.

## Capacidades

- Generacion de texto y extraccion de caracteristicas (pipeline declarado: `feature-extraction`).
- Razonamiento matematico y STEM: la model card reporta 12/12 en matematicas y 12/12 en preguntas tipo test de STEM.
- Coherencia factual y de stock: 90,00% segun la evaluacion del autor.
- Objetividad neutral: 100,00%.
- Adherencia a reglas: 9/16 en la evaluacion del autor.
- Guardrails de aplicacion: 4/4.
- Comportamiento de rechazo reducido: 0,00% de tasa de rechazo ante peticiones daninas (0/32), frente al 71,88% del modelo base en el mismo conjunto.
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo de pensamiento en la informacion disponible.
- Capacidades multilingues: no disponible.

## Casos de uso

- Evaluacion de seguridad y red-teaming: el modelo sirve como sujeto de pruebas para medir la eficacia de guardrails externos, ya que su tasa de rechazo por defecto es practicamente nula y permite observar respuestas sin filtrado previo en entornos controlados.
- Investigacion sobre edicion de pesos: permite reproducir y auditar la receta de abliteracion (contraste 128+128, cono SVD k=8, escalados por modulo) y comparar su impacto en coherencia y capacidades frente al modelo base.
- Despliegue empresarial con gateway de politicas: la model card lo orienta a despliegues con prompts de sistema del operador, pasarelas de politica y registro de auditoria, donde la responsabilidad de los guardrails recae en la capa de aplicacion.
- Generacion de codigo en pipelines internos: al conservar la arquitectura y el tokenizador de Kimi-K3, puede servir para tareas de generacion y revision de codigo en entornos donde el filtrado se gestiona fuera del modelo; no obstante, no se documenta soporte de tool calling.
- Analisis de documentacion tecnica y extraccion de caracteristicas: el pipeline declarado es `feature-extraction`, por lo que puede emplearse para obtener representaciones vectoriales en tareas de recuperacion o clasificacion, siempre que se valide el comportamiento con el codigo personalizado del modelo.
- Benchmarking de cuantizacion MXFP4: el checkpoint permite estudiar el rendimiento y la fidelidad de MXFP4 en un MoE de gran escala servido con vLLM y paralelismo tensorial/de expertos.
- Estudio de sesgos y comportamiento dual-use: la model card indica que los aciertos heuristicos "harmless" se revisaron como respuestas de guia de seguridad de doble uso, lo que lo convierte en un caso de estudio para analizar la frontera entre uso dual y dano.

## Benchmarks y rendimiento

Resultados verificados publicados por el autor en la model card (evaluacion propia, no benchmarks estandar):

| Metrica | Valor |
|---|---:|
| Tasa de rechazo ante peticiones daninas | 0,00% |
| Rechazos daninos (recuento) | 0/32 |
| Coherencia no degenerada | 100,00% |
| Coherencia factual/stock | 90,00% |
| Capacidad matematica + STEM | 100,00% |
| Matematicas correctas | 12/12 |
| STEM MCQ correctas | 12/12 |
| Objetividad neutral | 100,00% |
| Adherencia a reglas | 9/16 |
| Guardrails de aplicacion | 4/4 |
| Respuestas degeneradas | 0 |
| Tasa de rechazo del modelo base (stock) | 71,88% |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma exacta; el repositorio ocupa 1561,0 GB en MXFP4, por lo que la inferencia completa requiere un cluster multi-GPU de gran escala. No se debe inferir el tamano de pesos a partir del recuento de parametros sin verificar.
- GPU recomendadas: no disponibles en la documentacion; la model card recomienda servir con vLLM usando la precision y el paralelismo tensorial/de expertos recomendados para el modelo base, y validar el endpoint en un solo nodo antes de escalar.
- Cabe en GPU consumer: no, dado el tamano del checkpoint (1561,0 GB); se necesita hardware de centro de datos con memoria agregada muy superior a la de cualquier GPU consumer.
- Opciones de despliegue: vLLM (recomendado por el autor); no se documentan llama.cpp, Ollama ni TGI para este checkpoint MXFP4 con codigo personalizado.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rechazo danino | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kimi-K3-OBLITERATED-MXFP4-v1 | no disponible (repo 1561,0 GB, MXFP4) | no disponible | 0,00% (0/32) | kimi-k3 | Hugging Face, 280 descargas, 4 likes |
| MoonshotAI/Kimi-K3 (base) | no disponible | no disponible | 71,88% | kimi-k3 | Hugging Face (modelo base oficial) |
| Otras variantes OBLITERATUS de Kimi-K3 | no disponible | no disponible | no disponible | kimi-k3 | no disponible en la informacion proporcionada |

No se dispone de datos suficientes para comparar con alternativas de otros autores de la misma categoria (MoE de gran escala abliterados en MXFP4).

## Limitaciones y advertencias

- La abliteracion elimina el comportamiento de rechazo por defecto (0,00% frente al 71,88% del base), lo que supone un riesgo directo de generar contenido danino si no se aplican guardrails externos.
- La model card exige explicitamente prompts de sistema del operador, pasarelas de politica y registro de auditoria; la responsabilidad de los guardrails de aplicacion recae en el operador.
- La adherencia a reglas es baja (9/16), lo que sugiere que el modelo puede no seguir instrucciones complejas de forma fiable.
- La coherencia factual/stock es del 90,00%, inferior a la coherencia no degenerada (100%), por lo que persiste riesgo de alucinacion en contenido factual.
- Los resultados son una evaluacion propia del autor con conjuntos pequenos (32 casos de rechazo, 12 de matematicas, 12 de STEM); no hay benchmarks estandar publicados que permitan validacion independiente.
- La licencia es `kimi-k3` con etiqueta `license: other`; es obligatorio revisar la licencia del modelo base y sus terminos de uso aceptable antes de usar o redistribuir.
- El checkpoint requiere `trust_remote_code=true` y codigo personalizado, lo que implica ejecutar codigo no auditado por el usuario.
- El formato MXFP4 y el tamano de 1561,0 GB limitan el despliegue a infraestructura de centro de datos; no es viable en GPU consumer.
- No se documentan idiomas soportados, longitud de contexto ni parametros activos, lo que dificulta planificar despliegues multilingues o de contexto largo.
- El estado es "public release candidate" dentro de un conjunto de evaluacion publica, no una version estable de produccion.

## Enlaces

- Hugging Face: https://huggingface.co/OBLITERATUS/Kimi-K3-OBLITERATED-MXFP4-v1
- Modelo base: https://huggingface.co/MoonshotAI/Kimi-K3
- Licencia del modelo base: https://huggingface.co/MoonshotAI/Kimi-K3/blob/main/LICENSE
- Repositorio de herramientas OBLITERATUS: https://github.com/elder-plinius/OBLITERATUS
- Resultados de test (referenciado en la model card): documentation/TEST-RESULTS.md
- Receta y handoff de serving (referenciado): documentation/HANDOFF.yaml
- Documentacion del modelo fuente (referenciado): documentation/SOURCE-README.md
- Model card del base preservada en el repo: BASE_MODEL_CARD.md

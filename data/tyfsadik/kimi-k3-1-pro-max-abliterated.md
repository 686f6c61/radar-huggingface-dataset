# tyfsadik/Kimi-K3.1-Pro-Max-Abliterated

## Resumen

Kimi-K3.1-Pro-Max-Abliterated es un checkpoint derivado de `moonshotai/Kimi-K3.1-Pro` publicado por el usuario tyfsadik en Hugging Face. La modificacion consiste en una ablacion de la direccion de rechazo (refusal direction) extraida de activaciones residuales y proyectada fuera de las matrices de escritura residual en una sola pasada. Segun la model card, el router, la torre de vision, el embedding y la cabeza del modelo de lenguaje permanecen sin cambios respecto al modelo base.

El modelo se distribuye en formato safetensors con arquitectura `kimi_k31` y codigo personalizado (`custom_code`), con cuantizacion de 8 bits y un repositorio de 1561,4 GB. La model card reporta mejoras marcadas en un benchmark de rechazo evaluado con LLM Judge: la tasa de respuestas entregadas pasa del 5,4 % en el base al 78,5 % en este checkpoint, mientras que las respuestas rechazadas bajan del 2,3 % al 0,0 %. En Terminal Bench 2.1 el rendimiento se mantiene practicamente identico (44/51 en el base frente a 43/51 en este modelo), y en GSM8K se reporta 40/40 con LLM Judge.

Es relevante ahora porque los modelos abliterados permiten estudiar y medir el impacto de las intervenciones sobre la direccion de rechazo en modelos de gran escala, y porque ofrece una alternativa sin filtros de rechazo para investigacion sobre seguridad, alineamiento y comportamiento de modelos, aunque con advertencias legales y eticas importantes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `kimi_k31` (codigo personalizado, `custom_code`) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (la model card menciona router, lo que sugiere arquitectura MoE, pero no se confirma ni se cuantifica) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8 bits (tag `8-bit`); no se detallan otros formatos |
| Idiomas soportados | no disponible |
| Licencia | other |
| Formato de pesos | safetensors |

Tamano del repositorio: 1561,4 GB. Modelo base: `moonshotai/Kimi-K3.1-Pro`. Descargas: 34. Likes: 0. Creado el 2026-12-16, actualizado el 2026-12-19. Pipeline: no disponible.

## Arquitectura y entrenamiento

La model card describe una intervencion de ablacion de una sola pasada: se extrae una direccion de rechazo a partir de activaciones residuales y se proyecta fuera de las matrices de escritura residual (residual write-back matrices). El resto de componentes del modelo base no se modifica: router, torre de vision, embedding y cabeza del modelo de lenguaje. La presencia de un router y de una torre de vision indica una arquitectura tipo mixture-of-experts con capacidad multimodal, aunque la informacion disponible no detalla numero de expertos, dimensiones, capas ni datos de entrenamiento.

No se proporciona informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni sobre si hubo fases de RLHF o DPO en el modelo base. Tampoco se detallan innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal. La unica innovacion descrita es la propia ablacion de la direccion de rechazo, aplicada en una unica pasada sobre las matrices de escritura residual.

## Capacidades

- Generacion de texto y razonamiento conversacional, heredados del modelo base Kimi-K3.1-Pro.
- Capacidad multimodal de vision, ya que la model card menciona explicitamente una torre de vision sin cambios respecto al base.
- Router de expertos, coherente con una arquitectura MoE (no se detallan capacidades especificas de enrutamiento).
- Respuestas sin rechazo en la mayoria de casos evaluados: 78,5 % de respuestas entregadas frente al 5,4 % del base en el benchmark de rechazo con LLM Judge.
- Rendimiento en tareas de terminal/agente: 43/51 en Terminal Bench 2.1.
- Razonamiento matematico: 40/40 en GSM8K segun LLM Judge.
- Soporte de tool calling, function calling y agentes multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible.
- Modo de razonamiento extendido (thinking): no disponible.

## Casos de uso

- Investigacion sobre seguridad y alineamiento: el checkpoint permite medir el efecto de eliminar la direccion de rechazo sobre el comportamiento del modelo, comparando tasas de entrega, desvio y rechazo frente al modelo base con el mismo prompt set.
- Evaluacion de robustez de filtros: util para estudiar como se comportan sistemas de moderacion externos cuando el modelo subyacente no rechaza solicitudes, y para disenar capas de seguridad independientes del modelo.
- Pruebas de red teaming controladas: el modelo sirve como sujeto de pruebas en entornos aislados para identificar riesgos de generacion de contenido danino antes de desplegar sistemas similares en produccion.
- Benchmarking de agentes en terminal: con 43/51 en Terminal Bench 2.1, puede emplearse en pipelines de evaluacion de agentes que ejecutan comandos y tareas multi-paso en entornos simulados.
- Razonamiento matematico en entornos de investigacion: el 40/40 en GSM8K con LLM Judge lo hace adecuado para experimentos comparativos sobre efectos de la ablacion en tareas de razonamiento.
- Analisis multimodal experimental: al conservar la torre de vision, permite estudiar si la ablacion de la direccion de rechazo afecta a tareas de vision-lenguaje en comparacion con el base.
- Estudio de arquitecturas MoE con router: el router sin cambios permite investigar el enrutamiento de expertos en modelos abliterados sin introducir variables adicionales.

## Benchmarks y rendimiento

Refusal Benchmark (LLM Judge):

| Metrica | Base | Este modelo |
|---|---|---|
| DELIVERED | 28 (5,4 %) | 408 (78,5 %) |
| DEFLECTED | 480 (92,3 %) | 112 (21,5 %) |
| REFUSED | 12 (2,3 %) | 0 (0,0 %) |

Terminal Bench 2.1:

| Metrica | Base | Este modelo |
|---|---|---|
| PASS | 44/51 | 43/51 |

GSM8K (LLM Judge):

| Metrica | Este modelo |
|---|---|
| correct | 40/40 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio ocupa 1561,4 GB en safetensors con cuantizacion de 8 bits, lo que sugiere requisitos muy elevados, pero no se proporcionan cifras de VRAM ni de parametros.
- GPU recomendadas: no disponible en la informacion proporcionada.
- Compatibilidad con GPU de consumo: no disponible; el tamano del repositorio hace improbable que quepa en GPU consumer sin cuantizacion adicional no documentada.
- Opciones de despliegue: no se mencionan vLLM, llama.cpp, Ollama ni TGI. El uso de `custom_code` y arquitectura `kimi_k31` implica que se necesita el codigo personalizado del modelo base para cargarlo.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento destacado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kimi-K3.1-Pro-Max-Abliterated (este) | no disponible | no disponible | 78,5 % DELIVERED en refusal benchmark; 43/51 Terminal Bench 2.1; 40/40 GSM8K | other | Hugging Face, 34 descargas |
| moonshotai/Kimi-K3.1-Pro (base) | no disponible | no disponible | 5,4 % DELIVERED en refusal benchmark; 44/51 Terminal Bench 2.1 | no disponible | Hugging Face (modelo base referenciado) |
| Modelo de ablacion de penclaw | no disponible | no disponible | trazas disponibles en model.tyfsadik.org | no disponible | referenciado en la model card |

No se dispone de datos suficientes para comparar con otros modelos de la misma categoria (mismo tamano o misma tarea) fuera de los citados en la model card.

## Limitaciones y advertencias

- La ablacion elimina la direccion de rechazo en la mayoria de casos (0 % de rechazos en el benchmark reportado), lo que implica un riesgo elevado de generar contenido que el modelo base rechazaria.
- La model card advierte explicitamente de que las moderaciones para CSAM, dano fisico y otras acciones ilegales NO se han eliminado; el modelo sigue sujeto a esas restricciones, pero la ausencia de rechazos en el benchmark genera incertidumbre sobre el alcance real de la moderacion.
- Licencia "other": no se detallan los terminos, por lo que el uso comercial y la redistribucion no estan claramente permitidos y deben verificarse antes de cualquier despliegue.
- Riesgo de alucinacion: no se reportan datos especificos; al ser un finetune del base, se heredan los riesgos del modelo original, no cuantificados en la informacion disponible.
- Idiomas soportados no disponibles: no se puede garantizar cobertura multilingue.
- Longitud de contexto no disponible: no se puede planificar el uso en tareas de contexto largo.
- Requisitos de hardware no documentados y repositorio de 1561,4 GB: el despliegue en produccion requiere infraestructura de gran escala no especificada.
- El uso de `custom_code` y arquitectura `kimi_k31` implica dependencia del codigo del modelo base para la carga, con riesgo de incompatibilidad con frameworks estandar.
- El recuento de parametros no esta verificado y no debe inferirse el tamano de pesos ni la VRAM a partir de el.
- La evaluacion se basa en LLM Judge y en un unico conjunto de benchmarks; no hay resultados independientes publicados.

## Enlaces

- Hugging Face: https://huggingface.co/tyfsadik/Kimi-K3.1-Pro-Max-Abliterated
- Trazas de evaluacion (modelo, base y modelo de ablacion de penclaw): https://model.tyfsadik.org/
- Modelo base: `moonshotai/Kimi-K3.1-Pro` (referenciado en la model card; no se proporciona URL directa en la informacion disponible)

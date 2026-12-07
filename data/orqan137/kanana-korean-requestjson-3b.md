# orqan137/Kanana-Korean-RequestJSON-3B

## Resumen

Kanana-Korean-RequestJSON-3B es un modelo generativo especializado en convertir peticiones en coreano en marcos semanticos JSON con la estructura `{"intent": "...", "slots": [{"name": "...", "value": "..."}]}`, empleando las 60 intenciones y 55 tipos de slot del corpus MASSIVE. Lo publica el usuario independiente orqan137 como adaptacion del modelo base kakaocorp/kanana-2-3b-instruct, desarrollado por Kakao. La tarea que resuelve es el analisis de intencion y extraccion de slots (intent detection y slot filling) en una sola pasada generativa, un problema clasico de los asistentes conversacionales.

Tecnicamente es un transformer Qwen3 de 3.180.636.672 parametros (aproximadamente 3,18 mil millones) afinado mediante LoRA de rango 32 sobre las 32 capas del modelo base, con los pesos del adaptador fusionados en un checkpoint BF16 autonomo. No requiere codigo de modelo personalizado: se carga con `AutoModelForCausalLM` y `Qwen3ForCausalLM` estandar.

Su relevancia actual radica en que demuestra una mejora sustancial frente al modelo base sin ajustar en una tarea de estructura fija: el exact frame match pasa del 8,64 % al 70,11 % y la validez de esquema JSON del 62,98 % al 100 %. Es un ejemplo de adaptacion de bajo coste (54 millones de parametros entrenados) para produccion en asistentes de voz o chat en coreano.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only Qwen3 (Qwen3ForCausalLM) |
| Parametros totales | 3.180.636.672 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el repo distribuye pesos BF16; no se documentan GGUF ni otras) |
| Idiomas soportados | coreano (ko) |
| Licencia | kanana-open-license (license: other) |
| Formato de pesos | safetensors (BF16, pesos fusionados) |

## Arquitectura y entrenamiento

El modelo parte de kakaocorp/kanana-2-3b-instruct, un transformer decoder-only de la familia Qwen3 con 3,18 mil millones de parametros. Sobre esa base se entreno un adaptador LoRA de rango 32, alpha 64 y dropout 0,05 aplicado a las proyecciones de atencion q/k/v/o y a las proyecciones MLP gate/up/down en las 32 capas del transformer, lo que suma 54.001.664 parametros entrenables. Los pesos base permanecieron congelados durante el entrenamiento y el adaptador se fusiono posteriormente en un checkpoint BF16 autonomo.

El entrenamiento uso perdida causal LM solo sobre la respuesta, optimizador AdamW, tasa de aprendizaje 1e-4, tamano de lote efectivo 32, 6 epocas y semilla 137. El conjunto de datos deriva de MASSIVE 1.1 coreano con 10.849 filas de entrenamiento, 1.972 de desarrollo y 2.974 de test; se eliminaron solapamientos normalizados de enunciados entre train y desarrollo, y enunciados duplicados. El checkpoint seleccionado (epoca 3) es el de menor perdida de tokens de respuesta en desarrollo. No se empleo RLHF ni DPO, y no se documenta la composicion completa del dataset mas alla de MASSIVE.

## Capacidades

- Generacion de marcos semanticos JSON con intencion y slots a partir de una peticion en coreano.
- Clasificacion de intencion restringida a las 60 etiquetas fijas de MASSIVE.
- Extraccion de slots con 55 tipos predefinidos, preservando el texto literal del enunciado de entrada.
- Salida JSON con esquema validable (claves, tipos y etiquetas permitidas), con 100 % de validez de esquema medida en test.
- Generacion de texto causal estandar heredada del modelo base Qwen3.
- No soporta tool calling ni function calling: el modelo produce el marco semantico, pero la validacion y ejecucion de acciones corresponde a la aplicacion.
- No normaliza fechas ni horas y no resuelve ambiguedad de intencion.
- Capacidad multilingue limitada al coreano; el modelo base podria tener otras lenguas, pero esta adaptacion solo se evalua en coreano.

## Casos de uso

- Analisis de intencion en asistentes de voz coreanos: el modelo convierte la transcripcion de una peticion en un marco JSON que el motor de dialogo consume para decidir la accion, gracias a su entrenamiento especifico sobre el ontologia MASSIVE.
- Extraccion de slots para reservas y consultas: peticiones como consultas de fecha o lugar se descomponen en pares nombre/valor que alimentan APIs de calendario, clima o transporte.
- Preprocesado en pipelines de NLU: se puede usar como capa generativa que sustituye a clasificadores y etiquetadores BIO, con salida JSON directamente validable por el backend.
- Prototipado rapido de asistentes conversacionales en coreano: al cargarse con `AutoModelForCausalLM` estandar y pesos fusionados, se integra en entornos Transformers sin codigo adicional.
- Enrutamiento de peticiones en sistemas de atencion al cliente: la intencion detectada permite derivar la solicitud al departamento o flujo correspondiente con una validacion de esquema previa.
- Generacion de datos etiquetados o aumentacion: el modelo puede producir marcos semanticos consistentes para construir conjuntos de entrenamiento o pruebas de sistemas de dialogo dentro del ontologia MASSIVE.
- Evaluacion de robustez de asistentes: sirve como referencia de adaptacion de bajo coste (LoRA fusionado) frente al modelo base sin ajustar para medir la ganancia de una tarea estructurada.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre MASSIVE 1.1 coreano, test oficial de 2.974 ejemplos, con prompts identicos, decodificacion greedy y limite de 192 tokens de generacion. Los valores son porcentajes.

| Metrica | Kanana original | Este modelo | Cambio (pp) |
|---|---:|---:|---:|
| Precision de intencion | 35,27 | 88,03 | +52,76 |
| F1 macro de intencion | 39,79 | 84,06 | +44,27 |
| F1 micro de pares de slot exactos | 19,38 | 80,26 | +60,88 |
| Exact frame match | 8,64 | 70,11 | +61,47 |
| JSON valido segun esquema | 62,98 | 100,00 | +37,02 |

El intervalo de confianza bootstrap pareado al 95 % para el cambio en exact frame match es [+59,55, +63,21] puntos porcentuales (1.000 remuestreos, semilla 137). Las cinco intenciones con menor F1 son `cooking_query` (0 % con soporte 0), `general_greet` (18,18 % con soporte 1), `music_settings` (25,00 % con soporte 6), `iot_hue_lighton` (50,00 % con soporte 3) y `general_quirky` (60,82 % con soporte 169). El autor advierte que el modelo base se evaluo zero-shot sin decodificacion restringida ni busqueda de prompt, por lo que la comparacion mide la adaptacion a la tarea bajo un prompt fijo y no el mejor flujo alcanzable por la base.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 6,4 GB solo para pesos (2 bytes por parametro sobre 3,18 mil millones), mas overhead de activaciones y cache KV; en la practica conviene reservar 8-10 GB.
- En cuantizacion de 8 bits los pesos ocuparian unos 3,2 GB y en 4 bits unos 1,6 GB, aunque el repositorio no distribuye pesos cuantizados y habria que generarlos con herramientas externas.
- GPU recomendadas: A100, H100 o L40S para despliegue con concurrencia; una RTX 4090 (24 GB) o RTX 3090 (24 GB) cubre holgadamente la inferencia en BF16.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas en BF16 (por ejemplo RTX 3060 Ti, RTX 4060 Ti 16 GB, RTX 4070) y en tarjetas de 6-8 GB con cuantizacion.
- Opciones de despliegue: Transformers con `AutoModelForCausalLM` y `Qwen3ForCausalLM`; el tag `text-generation-inference` y `endpoints_compatible` sugiere compatibilidad con TGI y endpoints gestionados. No se documentan instrucciones para vLLM, llama.cpp u Ollama.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kanana-Korean-RequestJSON-3B | 3,18 mil millones | no disponible | Qwen3 + LoRA fusionado para JSON de intencion/slots | kanana-open-license | Hugging Face (orqan137) |
| kakaocorp/kanana-2-3b-instruct | 3,18 mil millones | no disponible | Modelo base instructivo en coreano | kanana-open-license | Hugging Face (Kakao) |
| Modelos NLU discriminativos tipo BERT coreano | variable (tipicamente 100-300 millones) | limitado | Clasificacion de intencion y etiquetado BIO | variable | Hugging Face |

Frente al modelo base, la diferencia medida esta en la tabla de benchmarks: este checkpoint mejora el exact frame match en mas de 61 puntos porcentuales en la tarea MASSIVE. Frente a clasificadores discriminativos, la ventaja es la salida generativa unificada en JSON, a costa de un tamano mayor y de no normalizar valores. No se dispone de datos de rendimiento de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos: no se documentan analisis de sesgo; al derivar de un modelo coreano y de MASSIVE, puede heredar sesgos del corpus y del modelo base.
- Alucinacion: el modelo puede confundir intenciones, omitir slots o generar valores que no aparecen en la entrada, aunque la validacion de esquema en la aplicacion filtra parte de estos errores.
- Fuera del ontologia MASSIVE el comportamiento no esta garantizado; el autor indica explicitamente que esta pensado para esa ontologia fija.
- No normaliza fechas ni horas, no resuelve ambiguedad de intencion y no llama herramientas; la validacion y ejecucion de acciones recae en la aplicacion.
- Limitacion idiomatica: solo se evalua en coreano; no hay datos de rendimiento en otras lenguas.
- Restricciones de licencia: kanana-open-license (license: other); es necesario revisar los terminos del archivo LICENSE del repositorio antes de un uso comercial.
- Evaluacion limitada: una sola semilla de entrenamiento, sin evaluacion en dominio cruzado ni con trafico de produccion; el autor lo advierte en la model card.
- El modelo base sin ajustar se evaluo zero-shot sin decodificacion restringida, por lo que la comparacion no representa el mejor flujo posible del base.
- Intenciones con bajo rendimiento: `general_greet`, `music_settings`, `iot_hue_lighton` y `general_quirky` muestran F1 bajo, con soporte muy pequeno en algunos casos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/orqan137/Kanana-Korean-RequestJSON-3B
- Modelo base: https://huggingface.co/kakaocorp/kanana-2-3b-instruct
- Dataset MASSIVE: https://huggingface.co/datasets/AmazonScience/massive
- README en coreano: README_KO.md (en el repositorio)
- Guia de reproduccion: REPRODUCE.md (en el repositorio)
- Metricas completas: benchmarks.json (en el repositorio)
- Ejemplos de salida: examples/outputs.json (en el repositorio)
- Notas de version: RELEASE_NOTES.md (en el repositorio)
- Resumen de entrenamiento: training_summary.json (en el repositorio)

# zenvex-hf/lm-token-prune

## Resumen

`lm-token-prune` es un modulo ligero de poda a nivel de token para modelos de lenguaje, publicado por `zenvex-hf` bajo licencia Apache 2.0. Su funcion es puntuar la relevancia (saliencia) de los tokens de un prompt y descartar los de baja saliencia antes de las capas caras de atencion y FFN, lo que reduce el coste computacional de procesar prompts largos.

No se trata de un modelo de lenguaje completo: el repositorio contiene unicamente los pesos del scorer y su configuracion, sin los pesos del LLM al que se aplica. Esto lo convierte en un componente reutilizable que se acopla a un modelo existente, y no en un modelo desplegable por si mismo.

Su relevancia actual reside en la compresion de contexto: con ventanas de contexto cada vez mayores y modelos MoE o transformer con coste cuadratico en atencion, un modulo de poda a nivel de token con un `keep_ratio` configurable permite ajustar el equilibrio entre fidelidad y velocidad sin reentrenar el modelo base. El proyecto se distribuye como estado de PyTorch estandar en `fp32` y no incluye datos de contexto, idiomas ni tamanos de modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modulo de poda de tokens (scorer) para LLMs; arquitectura del modelo base no disponible |
| Parametros totales | No disponible (solo se publican pesos del scorer y su configuracion) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible (depende del LLM al que se aplique) |
| Tipos de cuantizacion | No disponible; pesos publicados en `fp32` |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | State dict de PyTorch (`pytorch` library_name) |

## Arquitectura y entrenamiento

La model card describe un modulo de pruning a nivel de token: un scorer que asigna una puntuacion de saliencia a cada token del prompt y descarta los que quedan por debajo con un ratio de retencion configurable (`keep_ratio`). La poda se aplica antes de las capas de atencion y FFN, de modo que las operaciones costosas se ejecutan sobre una secuencia mas corta. El modulo no incluye los pesos de un LLM; se distribuye como artefacto separado (weights del scorer + config).

No se proporciona informacion sobre el dataset de entrenamiento, el numero de tokens utilizados, la composicion del corpus, el proceso de optimizacion (RLHF, DPO u otro), ni sobre innovaciones tecnicas adicionales como atencion lineal o decodificacion especulativa. La model card solo indica que el flujo de trabajo se apoya en los scripts `lm_token_prune/train.py` y `lm_token_prune/test.py` para entrenar y evaluar el scorer localmente.

## Capacidades

- Puntuacion de saliencia de tokens de un prompt y descarte de los de baja relevancia.
- Ajuste fino del trade-off fidelidad/eficiencia mediante el parametro `keep_ratio`.
- Integracion como paso previo a las capas de atencion y FFN de un LLM existente.
- Flujo de entrenamiento y evaluacion reproducible mediante scripts de PyTorch (`train.py`, `test.py`).
- Artefacto independiente del modelo base (pesos del scorer + config).
- No se documentan capacidades de generacion de texto, razonamiento, codigo, matematicas, vision, tool calling, agents o multilingue, por tratarse de un modulo de poda y no de un LLM.

## Casos de uso

- Compresion de prompts largos en produccion: aplicar el scorer sobre prompts de cientos o miles de tokens para retener solo los relevantes antes de las capas caras, reduciendo el numero de tokens procesados por atencion.
- Reduccion de coste en inferencia con APIs de LLM: insertar el modulo en el pipeline cliente para recortar el prompt antes de enviarlo, manteniendo un ratio de retencion calibrado por caso de uso.
- RAG con contexto extenso: descartar los fragmentos de documento con baja saliencia antes de la generacion, de modo que el modelo atienda solo a las secciones mas relevantes.
- Ajuste de latencia en entornos de poca VRAM: reducir la longitud efectiva de la secuencia para que el modelo base quepa en GPUs consumer con ventanas de contexto largas.
- Evaluacion comparativa de estrategias de compresion: usar `test.py` para medir el impacto de distintos valores de `keep_ratio` sobre tareas de evaluacion del LLM base.
- Antesala de la decodificacion especulativa o drafting: al reducir la longitud del prompt, se reduce tambien el coste de la fase de prefill en pipelines de generacion.
- Experimentacion en investigacion: prototipar estrategias de saliencia de tokens sin necesidad de reentrenar el modelo base, aprovechando que el modulo se distribuye por separado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El modulo publicado solo contiene los pesos del scorer; el consumo total viene determinado por el LLM base al que se aplique.
- GPU recomendadas: no disponible. Depende del LLM base; el modulo es lo suficientemente ligero como para ejecutarse en la misma GPU que el modelo base.
- Cabe en GPU consumer: no disponible como dato especifico; depende del LLM base. Al reducir la longitud efectiva de la secuencia, el modulo puede facilitar que modelos base con prompts largos quepan en GPUs como la RTX 4090.
- Opciones de despliegue: integracion en PyTorch nativo (scripts `train.py` y `test.py`); no se documentan integraciones con vLLM, llama.cpp, Ollama, TGI ni otras.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se han podido identificar en la informacion disponible modelos comparables de poda de tokens o compresion de contexto con datos verificables de parametros, contexto, rendimiento, licencia y disponibilidad. La tabla se deja indicada con los campos no disponibles.

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `zenvex-hf/lm-token-prune` | Modulo de poda de tokens | No disponible (solo scorer) | Depende del LLM base | Apache 2.0 | Hugging Face |
| Alternativas comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- No es un LLM: no genera texto ni responde consultas; necesita un modelo base al que aplicar la poda.
- No se documenta el impacto de la poda sobre la calidad de la salida del LLM base; es necesario evaluarlo con `test.py` en la tarea concreta.
- Riesgo de perdida de informacion: un `keep_ratio` bajo puede eliminar tokens relevantes para la tarea, especialmente en prompts donde la informacion clave aparece en tokens perifericos.
- No se especifican sesgos conocidos, idiomas soportados, ni comportamiento en dominios concretos (codigo, matematicas, multilingue).
- La licencia Apache 2.0 permiten uso comercial, pero no se documentan condiciones adicionales, ni si el uso del scorer implica restricciones del LLM base sobre el que se aplique.
- No hay datos publicados de benchmarks, latencia o throughput, ni integraciones de despliegue validadas.
- El estado del repositorio (0 descargas, 0 likes, creado y actualizado el 2026-12-29) sugiere una publicacion reciente y sin validacion comunitaria; conviene evaluar su robustez antes de integrarlo en produccion.
- La model card no detalla el metodo de entrenamiento del scorer ni el origen de los datos de saliencia, lo que limita la capacidad de auditar su comportamiento.

## Enlaces

- Hugging Face: https://huggingface.co/zenvex-hf/lm-token-prune

# pruna-test/test-save-tiny-random-llama4-smashed

## Resumen

`pruna-test/test-save-tiny-random-llama4-smashed` es un checkpoint de texto de la familia Llama 4 (`llama4_text` en Transformers) publicado por la organizacion `pruna-test` el 2 de octubre de 2025 y actualizado el 25 de diciembre de 2026. El nombre y la model card indican que se trata de un modelo de test de tamano minimo con pesos inicializados de forma aleatoria ("tiny-random"), generado para validar el flujo de guardado y carga de la libreria de optimizacion Pruna. No es un modelo entrenado para producir texto coherente.

El checkpoint cuenta con 6.519.792 parametros totales segun los metadatos del Hub y se distribuye en formato `safetensors` con integracion nativa en `transformers` y compatibilidad con endpoints. La configuracion de compresion almacenada en `smash_config.json` tiene todos los metodos de optimizacion desactivados (`awq`, `gptq`, `hqq`, `llm_int8`, `torchao`, `torch_compile`, `kvpress`, etc. a `false`), con `batch_size: 1` y `device: "cpu"`, lo que confirma que el artefacto sirve como fixture de pruebas del pipeline de Pruna y no como modelo de produccion.

Su relevancia es, por tanto, instrumental: permite a desarrolladores e investigadores comprobar la compatibilidad de Pruna con la arquitectura Llama 4, la serializacion en `safetensors` y la carga mediante `PrunaModel.from_pretrained` sin coste computacional. Para cualquier tarea real de generacion de texto debe sustituirse por un modelo Llama 4 entrenado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Llama 4 de texto (`llama4_text`), transformer con pesos aleatorios |
| Parametros totales | 6.519.792 |
| Parametros activos | no disponible (no se indica configuracion MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (todos los metodos de compresion de Pruna desactivados en `smash_config.json`) |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Libreria | transformers |
| Pipeline | text-generation |
| Tamano del repositorio | 0.0 GB (segun metadatos del Hub) |
| Etiquetas | transformers, safetensors, llama4_text, text-generation, pruna-ai, endpoints_compatible, region:us |
| Descargas | 2.558 |
| Likes | 0 |
| Fecha de creacion | 2025-10-02T16:46:42.000Z |
| Ultima actualizacion | 2026-12-25T00:55:04.000Z |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura `llama4_text` implementada en Transformers, es decir, un transformer decoder-only con atencion por cabezas y capas de MLP, pero con pesos generados aleatoriamente en lugar de entrenados. El identificador hace referencia al checkpoint base `hf-internal-testing/tiny-random-llama4`, un fixture de la suite de tests de Transformers que reduce el numero de capas y dimensiones ocultas para acelerar la validacion. Con 6.519.792 parametros totales, el checkpoint es varios ordenes de magnitud menor que un Llama 4 real.

No se dispone de informacion sobre datos de entrenamiento, numero de tokens, composicion del dataset, etapas de RLHF o DPO, ni innovaciones tecnicas como atencion lineal o decodificacion especulativa. La unica informacion de proceso es que el artefacto se genero con la libreria Pruna (`pip install pruna`) y que la configuracion de "smash" se guarda en `smash_config.json`. En ese fichero todas las banderas de optimizacion estan a `false` y las funciones de carga se limitan a `transformers`, lo que implica que el checkpoint no incorpora poda, cuantizacion, cache acelerado ni compilacion.

## Capacidades

- Generacion de texto a nivel de interfaz: el pipeline `text-generation` esta declarado y el modelo puede invocarse con la API estandar de Transformers, pero al tener pesos aleatorios la salida no es linguistica ni coherente.
- Compatibilidad con `transformers` y con `PrunaModel.from_pretrained`, lo que permite usarlo como fixture en tests de carga y serializacion.
- Compatibilidad con endpoints del Hub (`endpoints_compatible`), util para validar despliegues de infraestructura.
- Soporte de tool calling, function calling, agentes, razonamiento multi-paso y modo "thinking": no disponible.
- Capacidades multilingues: no disponibles.
- Vision, audio y otras modalidades: no disponibles; el modelo es exclusivamente de texto.
- Capacidades de cuantizacion o aceleracion aplicadas: ninguna (todas las banderas de `smash_config.json` a `false`).

## Casos de uso

- Test de regresion de la libreria Pruna: cargar el checkpoint con `PrunaModel.from_pretrained("pruna-test/test-save-tiny-random-llama4-smashed")` y verificar que el pipeline de guardado y recarga de `smash_config.json` funciona sin errores en arquitecturas Llama 4.
- Validacion de integracion con Transformers: ejecutar `AutoModelForCausalLM` sobre `llama4_text` con un modelo de 6,5 M de parametros para comprobar que la version de Transformers soporta la arquitectura antes de migrar a checkpoints grandes.
- Pruebas de CI/CD de infraestructura de inferencia: desplegar el checkpoint en un endpoint para comprobar enrutado, autenticacion, limites de payload y formatos de respuesta con un coste de computo minimo en CPU.
- Desarrollo de tooling de serializacion: comparar el comportamiento de carga entre `transformers` y `PrunaModel` para detectar discrepancias en la aplicacion de optimizaciones antes de pasar a modelos de produccion.
- Docencia y formacion en optimizacion de modelos: ilustrar el esquema de `smash_config.json` y el efecto de activar metodos como `awq`, `gptq` o `torch_compile` sobre un modelo pequeno que cabe en cualquier portatil.
- Benchmarking de overhead de carga: medir tiempos de `from_pretrained` y de inicializacion de `PrunaModel` con un checkpoint de 6,5 M de parametros, aislando el coste fijo del framework frente al coste proporcional al tamano del modelo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Al tratarse de un modelo con pesos aleatorios de 6.519.792 parametros, cualquier metrica de calidad linguistica (MMLU, HumanEval, GSM8K, etc.) careceria de sentido.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 100 MB en precision completa (6,5 M de parametros a 32 bits son unos 26 MB de pesos, mas activaciones y overhead del runtime). Cabe en CPU sin GPU dedicada.
- GPU recomendadas: ninguna en concreto; el checkpoint esta configurado con `device: "cpu"` en `smash_config.json`. Funciona en cualquier GPU consumer (RTX 3060, RTX 4090), en A100/H100 y en entornos sin GPU.
- Cabe en consumer GPU: si, en cualquier GPU consumer, y tambien en CPU y en entornos Raspberry Pi-class.
- Opciones de despliegue: `transformers` con `AutoModelForCausalLM`; `PrunaModel.from_pretrained` para aplicar la configuracion de Pruna; el tag `endpoints_compatible` indica soporte en Hugging Face Inference Endpoints. No se menciona soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Uso previsto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `pruna-test/test-save-tiny-random-llama4-smashed` | 6.519.792 | no disponible | Fixture de test de Pruna sobre Llama 4 texto | no disponible | Hugging Face Hub |
| `hf-internal-testing/tiny-random-llama4` | no disponible en la informacion proporcionada | no disponible | Fixture de test de Transformers para `llama4_text` | no disponible | Hugging Face Hub |
| Llama 4 (modelos de produccion de Meta) | no disponible en la informacion proporcionada | no disponible | Generacion de texto y multimodal de produccion | no disponible | no disponible |

La comparacion con modelos Llama 4 de produccion no es directa: el checkpoint aqui descrito comparte arquitectura nominal (`llama4_text`) pero no escala, datos de entrenamiento ni calidad de generacion. La unica alternativa estrictamente equivalente es el fixture original de `hf-internal-testing`, del que este artefacto deriva.

## Limitaciones y advertencias

- Pesos aleatorios: el modelo no produce texto coherente ni utilizable en tareas reales; su nombre incluye "tiny-random" por ese motivo.
- Licencia no disponible: no se especifica termino legal alguno, por lo que el uso comercial no puede asumirse permitido sin consultar al autor.
- Idiomas no declarados: no hay garantia de soporte de castellano, ingles ni ningun otro idioma.
- Tamano de contexto no disponible: la configuracion exacta de `max_position_embeddings` no se publica en la informacion proporcionada.
- Riesgo de alucinacion: total, al no existir conocimiento aprendido; cualquier salida es ruido estadistico.
- Sesgos conocidos: no disponibles; al no estar entrenado no hay sesgos derivados de datos, pero tampoco hay alineacion ni filtros.
- Uso en produccion: desaconsejado. El checkpoint es un fixture de test; cualquier despliegue orientado a usuarios debe sustituirse por un Llama 4 entrenado o por un modelo de la misma clase validado.
- Configuracion de Pruna vacia: todas las optimizaciones de `smash_config.json` estan a `false`, de modo que la carga con `PrunaModel` no aportara aceleracion ni compresion real respecto a una carga estandar con `transformers`.
- Sin datos de benchmarks ni de evaluacion de seguridad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/pruna-test/test-save-tiny-random-llama4-smashed
- Modelo base de referencia: https://huggingface.co/hf-internal-testing/tiny-random-llama4?library=transformers
- Repositorio de Pruna: https://github.com/PrunaAI/pruna
- Documentacion de Pruna: https://docs.pruna.ai/en/stable/
- Twitter de Pruna AI: https://twitter.com/PrunaAI
- GitHub de Pruna AI: https://github.com/PrunaAI
- LinkedIn de Pruna AI: https://www.linkedin.com/company/93832878/admin/feed/posts/?feedType=following
- Discord de Pruna AI: https://discord.gg/JFQmtFKCjd
- Reddit de Pruna AI: https://www.reddit.com/r/PrunaAI/

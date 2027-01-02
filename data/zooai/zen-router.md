# zooai/zen-router

## Resumen

Zen Router es un modelo de clasificacion y enrutamiento de prompts de 0,6B parametros desarrollado por el Zen AI Team (Hanzo AI) y distribuido en la edicion Zoo Labs Foundation bajo licencia Apache 2.0. Su funcion es leer una peticion y decidir, en un unico forward pass, a que modelo del catalogo conviene enviarla en funcion de la tarea detectada y de los objetivos de coste, latencia y calidad del llamante.

El modelo parte del backbone congelado zen-embedding-0.6B (arquitectura Zen 3, transformer causal denso con 596M parametros, hidden de 1024 y 28 capas) y anade unas cabezas de enrutamiento de aproximadamente 1,2 MB. Emite tres salidas: la clase de tarea (code, reasoning, math, creative, vision, long-context, cheap-chat o general), una distribucion sobre los 28 modelos del catalogo de enrutamiento y un embedding de caracteristicas para adaptacion personalizada por usuario.

Es relevante porque el enrutamiento entre modelos es una pieza cada vez mas habitual en gateways de inferencia: permite reducir coste y latencia sin degradar la calidad, y con una ventana de contexto de 32K tokens y objetivos de latencia de menos de 50 ms en CPU y menos de 10 ms en Metal a Q4 puede ejecutarse delante de cada peticion en dispositivos de borde. El estado publicado es experimental y los pesos se mantienen disponibles para reproducibilidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder-pooled router sobre backbone transformer causal denso congelado (Zen 3, ZenForCausalLM), con cabezas de enrutamiento |
| Parametros totales | 0,6B (596M de backbone congelado) + ~1,2 MB de cabezas de enrutamiento |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32K tokens |
| Tipos de cuantizacion | GGUF Q4_K_M y MLX (script make quantize); fp32 en entrenamiento |
| Idiomas soportados | ingles y chino (en, zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers); tambien GGUF y MLX generados por el tooling del repo |

## Arquitectura y entrenamiento

La arquitectura es un router de tipo encoder-pooled: se toma el ultimo estado oculto agregado (pooled) del backbone causal congelado y se pasan por tres cabezas entrenables. La primera clasifica la tarea dentro de la taxonomia de hanzo-router (code, reasoning, math, creative, vision, long-context, cheap-chat y general). La segunda produce una distribucion sobre el catalogo de modelos, dimensionada dinamicamente a partir de training/catalog.yaml (28 clases en las ejecuciones registradas, frente a 7 en el scaffold inicial). La tercera genera un embedding compacto que consume un bandit contextual para personalizar el enrutamiento por usuario sin reentrenar. Ademas existe un modo generativo entrenado para decodificar una unica etiqueta de ruta restringida (con atributos model y level) pensado para gateways que solo permiten texto de entrada y salida.

El entrenamiento consta de dos etapas. Primero, SFT sobre pares (prompt, tarea y mejor modelo) construidos a partir de perfiles de evaluacion y telemetria del gateway, donde cada peticion enrutada devuelve coste, latencia y calidad realizados al registro que sirve como etiquetas. Segundo, ajuste por recompensa con GRPO sobre el objetivo quality - lambda*cost - mu*latency, el mismo que usa el SLO del servidor. Se documentan dos ejecuciones reales sobre un Apple M4 Max (128 GB, PyTorch 2.12.1, Transformers 5.13.0, MPS, fp32). La Run A realizo un fine-tune completo sobre 5.455 filas unicas derivadas de logs locales (4.364 de entrenamiento y 1.091 de holdout); la Run B, publicada, parte del backbone congelado y combina las filas locales con un corpus agentico privado no redistribuido. Los pesos publicados corresponden a la Run B.

## Capacidades

- Clasificacion de tarea en ocho categorias: code, reasoning, math, creative, vision, long-context, cheap-chat y general.
- Enrutamiento a un catalogo de 28 modelos con decodificacion bajo restricciones de SLO (techo de coste, presupuesto de latencia y suelo de calidad).
- Generacion de un embedding de caracteristicas para adaptacion online mediante bandit contextual, sin reentrenamiento.
- Modo generativo con decodificacion restringida de una unica etiqueta de ruta para integraciones del tipo texto a texto.
- Capacidades multilingues limitadas a ingles y chino.
- Ejecucion en un unico forward pass por peticion, con objetivo de latencia menor de 50 ms en CPU y menor de 10 ms en Metal a Q4.
- Alimentacion del catalogo: anadir un modelo enrutables requiere una fila nueva en catalog.yaml, sin cambios de codigo.

## Casos de uso

- Gateway de inferencia multi-proveedor: el modelo se coloca delante de cada peticion y selecciona el modelo del catalogo que mejor se ajusta al techo de coste y al presupuesto de latencia del llamante, con menos de 50 ms de sobrecoste en CPU.
- Reduccion de coste en atencion al cliente automatizada: clasifica la peticion y envia las consultas simples al modelo mas barato (categoria cheap-chat) y las complejas a modelos frontera, manteniendo el suelo de calidad configurado.
- Enrutamiento de tareas de codigo en herramientas de desarrollo: detecta la clase code y dirige la peticion al modelo con mejor rendimiento en generacion de codigo, con el catalogo actualizado via catalog.yaml.
- Clasificacion de prompts en pipelines de datos: util para etiquetar datasets por tipo de tarea con un modelo de 0,6B que cabe en dispositivos de borde.
- Personalizacion de rutas por usuario: el embedding de caracteristicas alimenta un bandit contextual que aprende las preferencias de coste y calidad de cada usuario sin reentrenar el modelo.
- Despliegue en dispositivos de borde y gateways con interfaz solo textual: el modo generativo con etiqueta de ruta restringida permite integrarlo donde no hay acceso a logits.
- Seleccion rapida de modelo en entornos de evaluacion: la salida de distribucion sobre el catalogo sirve como base para comparar estrategias de enrutamiento midiendo regret frente a un oraculo.

## Benchmarks y rendimiento

Los unicos datos publicados corresponden a la Run A (fine-tune completo, no son los pesos publicados) sobre 1.091 ejemplos de holdout:

| Metrica | Run A (holdout, n=1.091) | Referencia |
|---|---|---|
| Precision de tarea (task_acc) | 0,824 | no disponible |
| Precision de ruta (route_acc) | 0,961 | linea base por mayoria: 94,2% |
| Top-3 de ruta | 0,999 | no disponible |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. Los propios autores advierten que el route_acc de la Run A apenas supera la linea base por mayoria (94,2%, ya que claude-opus-4-8 concentra el 94,6% de las etiquetas) y que la cabeza de ruta solo emitio 2 de los 24 modelos, por lo que ese resultado refleja memorizacion de etiquetas y no habilidad de enrutamiento. No hay metricas publicadas de la Run B.

## Requisitos de hardware

- El backbone tiene 596M parametros: en fp16 ocupa aproximadamente 1,2 GB de VRAM y en Q4 alrededor de 0,4 GB, mas el pequeno overhead de las cabezas (1,2 MB).
- Cabe ampliamente en GPU de consumo: RTX 3060, RTX 4090, RTX 5090, y en hardware Apple unificado; los autores lo midieron en un Apple M4 Max con 128 GB.
- Por tamano tambien es viable en CPU; el objetivo declarado es menos de 50 ms por peticion en CPU y menos de 10 ms en Metal a Q4.
- Opciones de despliegue: transformers (libreria declarada, endpoint compatible), llama.cpp y Ollama con los GGUF Q4_K_M generados por el repo, y MLX; no hay datos publicados sobre vLLM o TGI.
- Latencia media y throughput (peticiones por segundo) no disponibles fuera de los objetivos declarados.

## Comparativa con modelos similares

No se han encontrado en la informacion disponible modelos comparables de enrutamiento con catalogos y licencias verificables. Como referencia estructural, este router se apoya en el backbone zen-embedding-0.6B del mismo autor, pero no hay datos de rendimiento publicados de ese backbone como router.

| Modelo | Parametros | Contexto | Enrutamiento sobre catalogo | Licencia | Datos publicados |
|---|---|---|---|---|---|
| zooai/zen-router | 0,6B (backbone congelado) + 1,2 MB cabezas | 32K | Si (28 modelos) | Apache 2.0 | Run A parcial; Run B sin metricas |
| zenlm/zen-embedding-0.6B | 0,6B | no disponible | No (es backbone de embeddings) | Apache 2.0 | no disponible |
| Alternativas de enrutamiento de terceros | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Estado experimental: los autores mantienen los pesos solo para reproducibilidad; no hay garantia de soporte ni de mantenimiento.
- Los datos de entrenamiento estan muy desbalanceados: en la Run A, claude-opus-4-8 supone el 94,6% de las etiquetas, 19 de los 28 modelos del catalogo tienen cero filas y las clases vision y creative no tienen ejemplos. Esto sesga el enrutamiento hacia el modelo dominante.
- La calidad usada como etiqueta es un proxy constante de 1.0, la latencia se registra como 0 porque no estaba en los logs, y la tarea se asigna mediante una heuristica de palabras clave; las etiquetas de recompensa son por tanto aproximadas.
- La Run B incorpora un corpus agentico privado no redistribuido, lo que impide reproducir exactamente los pesos publicados.
- Riesgo de sobreajuste al catalogo de 28 modelos: cualquier modelo nuevo fuera de catalog.yaml no sera considerado por la cabeza de ruta hasta reentrenar.
- Idiomas limitados a ingles y chino; el comportamiento en castellano no esta documentado.
- Licencia Apache 2.0: permite uso comercial, pero los pesos derivan de un backbone congelado del mismo autor y conviene revisar los terminos del modelo base zenlm/zen-router.
- No hay benchmarks estandar publicados; cualquier decision de produccion deberia basarse en una evaluacion propia de precision de ruta y regret frente a un oraculo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/zooai/zen-router
- Modelo base: https://huggingface.co/zenlm/zen-router
- Backbone de embeddings: https://huggingface.co/zenlm/zen-embedding-0.6B
- Coleccion Zen Router: https://huggingface.co/collections/zenlm/zen-router-model-selection
- Zen LM: https://zenlm.io
- Zoo Labs Foundation: https://zoo.ngo
- Red de investigacion: https://zoo.network
- Paper referenciado en los tags (arXiv:2403.12031): https://arxiv.org/abs/2403.12031

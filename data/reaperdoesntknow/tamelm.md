# reaperdoesntknow/TameLM

## Resumen

TameLM es un checkpoint de lenguaje de tipo TAMELM publicado por el usuario reaperdoesntknow en Hugging Face. Se presenta explicitamente como un modelo conceptual de investigacion que explora una configuracion arquitectonica concreta, no como un modelo listo para produccion. La implementacion combina atencion enrutada (routed attention), atencion de profundidad (depth attention) y una mezcla de expertos sin descarte (dropless MoE), e incluye pesos, configuracion, tokenizer y codigo de modelado propio en `modeling_tamelm.py`.

El modelo tiene 1.431.506.840 parametros totales segun los safetensors del repositorio, con 12 capas, dimension de embedding de 768, 32 cabezas de consulta y solo 2 cabezas clave/valor. La configuracion declara 16 expertos con top-k 2, dimension oculta de experto de 1536 y una longitud maxima de secuencia de 8192 tokens. El vocabulario es de 49152 entradas y el dtype configurado es float32.

Su relevancia es fundamentalmente experimental: documenta una arquitectura no estandar (tipo `tamelm_two_axis` con soporte de fold/unfold reasoning) y sirve como material de estudio para quienes investigan variantes de atencion y MoE. La model card advierte de forma explicita que los nombres de arquitectura y los campos de configuracion describen la implementacion, no capacidades de razonamiento demostradas ni resultados de benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TAMELM (tipo `tamelm_two_axis`), transformer con routed attention, depth attention y MoE dropless |
| Parametros totales | 1.431.506.840 |
| Parametros activos | no disponible (16 expertos, top-k 2; no se publica el recuento activo) |
| Longitud de contexto | 8192 tokens (maximo configurado) |
| Tipos de cuantizacion | no disponible (pesos publicados en float32) |
| Idiomas soportados | no disponible |
| Licencia | no disponible (no se declara licencia en el repositorio) |
| Formato de pesos | safetensors, con codigo de modelado propio (`modeling_tamelm.py`) |

Otros datos de configuracion: 12 capas, dimension de embedding 768, 32 cabezas de consulta, 2 cabezas clave/valor, dimension oculta de experto 1536, depth dimension 256, 8 cabezas de profundidad, 4 slots de profundidad, backend de atencion `flex`, backend de expertos `grouped`, vocabulario 49152, dtype configurado float32, version de Transformers registrada 5.5.0 y `use_cache` desactivado.

## Arquitectura y entrenamiento

La arquitectura es un transformer causal con innovaciones en dos ejes. Por un lado, la atencion enrutada y la atencion de profundidad introducen un mecanismo de procesamiento por capas con slots de profundidad (4 slots, 8 cabezas, dimension 256) que se aparta de la atencion estandar. Por otro, la capa de mezcla de expertos es dropless, con 16 expertos, top-k 2 y dimension oculta de 1536, lo que implica que ningun token se descarta en el enrutamiento. La configuracion usa atencion con backend `flex` (FlexAttention) y expertos con backend `grouped` (GEMM agrupado), con alternativas densas de referencia implementadas en el codigo.

El export incluye ademas la implementacion `FoldUnfoldReasoning`, con `reasoning_mode="fold_unfold"`, 3 pasos de razonamiento, 2 slots, 4 cabezas, lectura directa, un fold inicial, revisita completa y sesgo de posicion relativa, junto con embeddings sinusoidales y 2 bancos de expertos con bank top-k 2. La model card insiste en que estos son ajustes arquitectonicos, no resultados de razonamiento medidos.

No se documenta la receta de entrenamiento: se desconocen los datasets y sus licencias, el preprocesado, la duracion o el numero de tokens, los hiperparametros del optimizador, el hardware y los criterios de seleccion de checkpoints. Tampoco se indica si hubo RLHF, DPO u otra fase de alineamiento. La model card no afirma ningun resultado de evaluacion ni mejora comparativa.

## Capacidades

- Generacion de texto autoregresiva mediante `AutoModelForCausalLM`, con pipeline `text-generation`.
- Implementacion de atencion enrutada y atencion de profundidad como mecanismo central del modelo.
- Mezcla de expertos dropless con 16 expertos y top-k 2, con backend agrupado opcional.
- Modo de razonamiento fold/unfold configurable (3 pasos, revisita completa, sesgo de posicion relativa).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible como capacidad demostrada; existe el modo fold/unfold a nivel arquitectonico.
- Capacidades multilingues: no disponible.
- Vision, audio u otras modalidades: no disponible.
- Modo thinking explicito: no disponible.

## Casos de uso

- Investigacion de arquitecturas de atencion: el modelo permite estudiar en la practica como se comporta la atencion enrutada y de profundidad frente a la atencion estandar, cargando el checkpoint y el codigo propio en un entorno controlado.
- Experimentacion con MoE dropless: sirve para analizar el enrutamiento con 16 expertos y top-k 2, medir el reparto de carga entre expertos y comparar con variantes densas incluidas en la implementacion.
- Estudio del modo fold/unfold: la configuracion de razonamiento con 3 pasos y revisita completa permite reproducir y analizar este mecanismo en tareas de juguete.
- Pruebas de integracion de codigo custom en Transformers: el `auto_map` con `TAMEConfig` y `TAMELM` sirve para validar flujos de carga con `trust_remote_code` y fijado de revisiones.
- Benchmarking de backends: con backends `flex` y `grouped` y alternativas densas, es util para comparar rendimiento de FlexAttention y GEMM agrupado en distintas GPU.
- Docencia y divulgacion: como ejemplo didactico de arquitectura no estandar con configuracion documentada, adecuado para explicar routed attention, depth attention y MoE.
- Prototipado de generacion de texto a pequena escala: con 1.430 millones de parametros y contexto de 8192 tokens, puede usarse en experimentos internos de generacion, siempre con verificacion independiente de las salidas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card afirma explicitamente que no se declaran puntuaciones de benchmark, mejoras comparativas ni garantias de preparacion para produccion.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos en float32 ocupan aproximadamente 5,7 GB (1.431.506.840 parametros x 4 bytes); el repositorio completo pesa 11,5 GB, por lo que hay que prever espacio adicional para tokenizer, codigo y posibles copias.
- En float16/bfloat16, la estimacion ronda los 2,9 GB de pesos, aunque no se documenta una conversion oficial a estos formatos.
- GPU recomendadas: no disponible. Cualquier GPU con al menos 8 GB de VRAM deberia poder alojar los pesos en float32, pero el modelo no ha sido validado para inferencia segun la propia model card.
- Cabe en GPU de consumo: previsiblemente si en tarjetas con 8 GB o mas (RTX 3060, RTX 4060, RTX 4070, RTX 4090), si bien no hay validacion publicada.
- Opciones de despliegue: Transformers con `trust_remote_code=True` es la via documentada; no se mencionan vLLM, llama.cpp, Ollama ni TGI, y el codigo custom hace improbable su soporte directo sin adaptacion.
- Latencia y throughput: no disponible. La configuracion declara `use_cache: false`, lo que puede penalizar la generacion autoregresiva.
- Aceleracion opcional: CUDA FlexAttention y Triton grouped-GEMM, con compatibilidad dependiente del runtime, el hardware y los paquetes instalados.

## Comparativa con modelos similares

No disponible. La model card no identifica modelos comparables y la informacion proporcionada no incluye alternativas de la misma categoria con datos verificables de parametros, contexto, rendimiento o licencia.

## Limitaciones y advertencias

- Modelo de investigacion: la model card lo describe como concepto arquitectonico, sin garantias de calidad, razonamiento ni preparacion para produccion.
- Sin receta de entrenamiento publicada: se desconocen datasets, licencias de datos, numero de tokens, optimizador y hardware.
- Sin evaluacion reproducible: no hay benchmarks, comparativas ni informe de evaluacion.
- Riesgo de alucinacion y sesgo: la model card advierte de que las salidas pueden ser incorrectas, sesgadas o inseguras y deben verificarse de forma independiente antes de usarse en decisiones relevantes.
- Licencia no declarada: no hay licencia a nivel de repositorio; debe confirmarse con el propietario antes de redistribuir o desplegar. Las notas de terceros no constituyen una licencia global del checkpoint.
- Codigo custom: requiere ejecucion remota (`trust_remote_code`), por lo que conviene revisar `modeling_tamelm.py` y fijar una revision concreta del repositorio.
- Sin garantia de inferencia: no se ha validado una receta de carga y generacion de extremo a extremo.
- Contexto configurado frente a contexto probado: el limite de 8192 tokens es un ajuste de configuracion, no una medida de calidad en contexto largo.
- Idiomas no documentados: no se especifican los idiomas soportados ni su calidad.
- Cache desactivada: `use_cache: false` puede afectar al rendimiento en generacion larga.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/reaperdoesntknow/TameLM
- Ficheros del repositorio: https://huggingface.co/reaperdoesntknow/TameLM/tree/main
- Configuracion publicada: https://huggingface.co/reaperdoesntknow/TameLM/blob/main/config.json
- Implementacion del modelo: https://huggingface.co/reaperdoesntknow/TameLM/blob/main/modeling_tamelm.py

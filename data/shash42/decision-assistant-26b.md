# shash42/decision-assistant-26b

## Resumen

`decision-assistant-26b` es un adaptador LoRA de rango 64 publicado por el usuario `shash42` sobre el modelo base `thinkingmachines/Inkling-2-Mini`, orientado a forecasting calibrado en dominios de noticias, Reddit y ciencia. No es un modelo completo: el repositorio (2,97 GB) contiene únicamente los pesos del adaptador (`adapter_model.safetensors` y `adapter_config.json`), sin tokenizador, sin pesos base y sin estado del optimizador. El nombre del repositorio hace referencia al tamaño del modelo base, no al del adaptador.

El adaptador se exportó desde la plataforma Tinker en el paso 600 de un entrenamiento por refuerzo (RL) y actualiza las proyecciones de atención, los expertos enrutados y la cabeza de salida (`lm_head`). Está pensado para ejecutarse contra el modelo base alojado en Tinker vía API compatible con OpenAI, o bien fusionarse localmente con Transformers 5.27.1 mediante un script experimental que mapea los nombres de tensor propios de Tinker.

Su relevancia es acotada pero específica: es un ejemplo de adaptador LoRA entrenado con RL para una tarea de predicción probabilística con incertidumbre explícita, distribuido como delta de pesos reutilizable sobre un modelo MoE grande. La ausencia de licencia declarada y de documentación de idiomas limita su uso en producción sin verificación adicional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre modelo base MoE `thinkingmachines/Inkling-2-Mini` |
| Parametros totales | No disponible (adaptador LoRA de rango 64; el nombre "26b" referencia al modelo base) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el ejemplo local usa BF16; no se documentan GGUF ni cuantizaciones de 4/8 bits) |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | safetensors (`adapter_model.safetensors`, 2,97 GB) + `adapter_config.json` |
| Libreria | peft |
| Rango LoRA | 64 (`lora_alpha` no especificado en la informacion disponible) |
| Modulos actualizados | Atencion, expertos enrutados y cabeza de salida (`train_attn`, `train_mlp`, `train_unembed`) |
| Modelo base | `thinkingmachines/Inkling-2-Mini` (checkpoint post-trained, no Mini-Base) |
| Paso de entrenamiento | RL step 600 (exportado desde Tinker) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 64 que se aplica sobre un modelo base con arquitectura MoE (expertos enrutados), según se deduce de las referencias a "routed experts" y a factores LoRA compartidos entre expertos. Los tensores del adaptador siguen la nomenclatura de Tinker (`wq_du`, `wk_dv`, `wv_dv`, `wo_ud`, `wr_du`, `gate_attn`) y comparten algunos factores LoRA entre expertos, lo que impide una carga automática estándar con PEFT: el script local debe expandir los factores compartidos por lotes y plegar la actualización en los pesos base en memoria.

El entrenamiento se realizó con refuerzo (RL) y se exportó en el paso 600 desde Tinker. Los dominios de entrenamiento declarados son noticias, Reddit y ciencia, con el objetivo de producir pronósticos calibrados. No se documentan el número de tokens, la composición exacta del dataset, ni si hubo fases de SFT o DPO previas. Tampoco se especifica la innovación técnica del modelo base (tipo de atención, mecanismo de enrutamiento de expertos, etc.), más allá de la existencia de sesgo de posición relativa (`relative_position_bias`) y de una cabeza `lm_head` con filas de vocabulario rellenadas (padding) que el script recorta.

## Capacidades

- Forecasting calibrado con explicación explícita de incertidumbre (el ejemplo de la model card pide pronosticar el efecto de duplicar la frecuencia de autobuses sobre la demanda durante seis meses).
- Razonamiento de varios pasos con control de esfuerzo de razonamiento mediante el parámetro `reasoning_effort` (valor de ejemplo: 0.5) en la API de Tinker.
- Generación de texto en formato chat compatible con OpenAI (`/v1/chat/completions`).
- Soporte de `max_completion_tokens` (ejemplo: 4096) para acotar la longitud de respuesta.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Tool calling / function calling: no documentado.
- Capacidades de agente, visión o audio: no documentadas.
- Modo de razonamiento extendido: no se menciona explícitamente; solo el parámetro `reasoning_effort`.

## Casos de uso

- Pronóstico de impacto de políticas públicas: el modelo está entrenado para forecasting calibrado, por lo que puede recibir una intervención descrita en lenguaje natural (por ejemplo, duplicar la frecuencia de autobuses) y devolver una predicción con su intervalo de incertidumbre, útil en unidades de análisis de políticas.
- Análisis de tendencias en noticias y redes sociales: dado su entrenamiento en News y Reddit, puede usarse para estimar la evolución de temas de actualidad a partir de titulares o hilos, siempre que se ejecute contra el modelo base en Tinker.
- Evaluación de hipótesis científicas: el dominio Science del entrenamiento permite pedir pronósticos sobre resultados experimentales o replicaciones y obtener una estimación probabilística en lugar de una respuesta categórica.
- Investigación en RL para calibración: el adaptador y su configuración LoRA (rango 64, módulos de atención, MLP y unembed) sirven como punto de partida reproducible para estudiar cómo el RL afecta a la calibración de pronósticos en modelos MoE.
- Integración en pipelines de decisión con API compatible con OpenAI: al exponerse vía Tinker con el formato `/v1/chat/completions`, puede conectarse a orquestadores existentes que ya hablan con la API de OpenAI, usando el path del sampler como valor de `model`.
- Experimentación local con Transformers: para equipos con aceleradores de gran memoria (aproximadamente 53 GB en BF16 solo para los pesos base), el script de fusión permite probar el adaptador sin credenciales de Tinker, aunque el propio autor advierte que la generación local completa no se ha probado.
- Docencia y reproducción de técnicas LoRA sobre MoE: el mapeo de tensores Tinker a Transformers documentado en la model card es un recurso práctico para entender cómo se comparten factores LoRA entre expertos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia local: aproximadamente 53 GB solo para los pesos base en BF16, más espacio para carga, tensores temporales y caché de generación. El ejemplo local no soporta offload a disco.
- GPU recomendadas: no se especifican modelos concretos; por el presupuesto de memoria, se requiere un acelerador con al menos ~64 GB (por ejemplo, A100 80 GB o H100 80 GB) para mantener los pesos residentes en BF16.
- GPU de consumo: no cabe en RTX 4090 (24 GB) ni en tarjetas de 48 GB sin cuantización, y no se documentan cuantizaciones alternativas.
- Opciones de despliegue: Tinker (servicio gestionado de Thinking Machines, con `tinker==0.43.0` y `requests`), o Transformers 5.27.1 con `torch`, `accelerate`, `safetensors`, `pillow` y `torchvision` para la fusión local experimental. No se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. La API de Tinker usa un timeout de 300 segundos en el ejemplo y `max_completion_tokens` de 4096.
- Nota de coste: subir el adaptador, crear un sampler y generar texto en Tinker puede incurrir en cargos y requiere crédito suficiente y acceso a Inkling 2 Mini.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye datos de rendimiento ni especificaciones detalladas de modelos comparables de la misma categoría (adaptadores LoRA para forecasting sobre modelos MoE). El único punto de referencia explícito es el modelo base `thinkingmachines/Inkling-2-Mini`, del que tampoco se ofrecen parámetros, contexto ni benchmarks en la información disponible.

## Limitaciones y advertencias

- Licencia no disponible: sin licencia declarada no puede asumirse uso comercial permitido; es necesario contactar con el autor o consultar la licencia del modelo base.
- Idiomas no disponibles: no se documenta qué idiomas soporta el adaptador ni el modelo base.
- El repositorio contiene solo el adaptador: no incluye pesos base, tokenizador ni estado del optimizador; descargarlo sin el modelo base no permite inferencia.
- Carga local no estándar: el adaptador usa nombres de tensor de Tinker y comparte factores LoRA entre expertos, por lo que un `AutoPeftModel` estándar fallará; se requiere el script de mapeo y expansión por lotes.
- Generación local no verificada: el autor indica que el mapeo se comprobó contra todas las formas de tensor con Transformers 5.27.1, pero que la generación local completa no se ha probado; la fusión en BF16 y las diferencias de serving pueden alterar las salidas.
- Checkpoint base incorrecto: debe usarse el checkpoint post-trained de Inkling-2-Mini; el Mini-Base tiene pesos distintos y el adaptador no aplicaría correctamente.
- Riesgo de alucinación: no se documentan evaluaciones de calibración ni de tasas de error; el objetivo declarado es forecasting calibrado, pero no hay métricas publicadas que lo respalden.
- Sesgos: el entrenamiento se limita a News, Reddit y Science; el comportamiento fuera de esos dominios no está caracterizado.
- Dependencia de Tinker: la vía principal de ejecución requiere `TINKER_API_KEY`, acceso al modelo base y crédito, lo que introduce dependencia de un servicio externo y posibles costes.
- Recorte de vocabulario: el script local recorta filas de vocabulario rellenadas en `lm_head`; errores en ese paso pueden corromper la cabeza de salida.
- Sin soporte de offload a disco en el ejemplo local, lo que excluye despliegues en máquinas con menos memoria que los pesos.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia comunitaria de uso ni validación independiente.

## Enlaces

- Hugging Face: https://huggingface.co/shash42/decision-assistant-26b
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Documentación de Tinker (importación de checkpoints): https://tinker-docs.thinkingmachines.ai/tinker/howto/checkpoints/
- Endpoint de chat de Tinker: https://tinker.thinkingmachines.dev/services/tinker-prod/oai/api/v1/chat/completions

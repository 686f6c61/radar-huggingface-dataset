# reaperdoesntknow/DualMind-TKD-Agentic-1.7B

## Resumen

DualMind TKD Agentic 1.7B es un modelo de lenguaje de 1.720 millones de parametros derivado de Qwen/Qwen3-1.7B mediante un proceso de destilacion de conocimiento en dos etapas. Lo desarrolla Convergent Intelligence LLC (bajo el alias reaperdoesntknow en Hugging Face) y combina una primera fase de destilacion matematica guiada por topologia con una segunda fase de especializacion en agentes y function calling mediante LoRA fusionado. El objetivo es transferir comportamiento de razonamiento matematico desde un profesor mayor (Qwen3-8B) y anadir capacidades de llamada a herramientas en un modelo pequeno.

La relevancia del modelo reside en su metodologia: la primera etapa no se limita a una destilacion supervisada convencional, sino que incorpora senales estructurales como la discrepancia entre distribuciones del profesor, la topologia de transiciones y diagnosticos de energia de hueco, con una ponderacion por fases Explore/Examine/Response. La segunda etapa aplica LoRA sobre el dataset Hermes de function calling, enmascarando la perdida para que solo se supervise la salida del asistente y las llamadas a herramientas, y mezclando replay matematico para mitigar el olvido catastrofico.

Se trata de un modelo de investigacion, no de un modelo validado para produccion: el autor no reclama resultados formales de benchmarks y advierte explicitamente de que deben ejecutarse evaluaciones externas antes de un uso real. Su tamano compacto (1.7B) y su licencia marcada temporalmente como "other" condicionan su adopcion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen3) |
| Parametros totales | 1.720.574.976 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible en la informacion proporcionada (pesos en safetensors, compatibles con cuantizacion estandar de transformers) |
| Idiomas soportados | ingles (en) |
| Licencia | other (base Qwen3-1.7B en Apache-2.0; dataset de calculo sin licencia clara) |
| Formato de pesos | safetensors |
| Modelo base | Qwen/Qwen3-1.7B |
| Tamano del repositorio | 31.0 GB |
| Descargas | 1.865 |
| Likes | 1 |
| Fecha de creacion | 2026-07-12 |
| Ultima actualizacion | 2026-12-12 |

## Arquitectura y entrenamiento

El modelo parte de la arquitectura transformer decoder-only de Qwen3-1.7B y se entrena en dos etapas secuenciales. La etapa 1 realiza un fine-tuning de modelo completo con un objetivo que combina entropia cruzada supervisada con destilacion del profesor Qwen3-8B mediante una seleccion dispersa de top-k y cola de la distribucion. Sobre el dataset 0xZee/dataset-CoT-Advanced-Calculus-268 se anaden senales estructurales: discrepancia entre distribuciones del profesor, topologia de transiciones, diagnosticos de energia de hueco y una supervision ponderada por fases Explore/Examine/Response. El proposito declarado es transferir comportamiento de razonamiento matematico, poniendo presion adicional en derivacion, verificacion y transiciones de razonamiento con alta discrepancia.

La etapa 2 especializa el modelo en agentes y function calling usando NousResearch/hermes-function-calling-v1. Se aplica LoRA y posteriormente se fusionan los pesos, de modo que el repositorio contiene el modelo standalone sin necesidad de un adaptador PEFT separado. La supervision se limita a las salidas del asistente y a las llamadas a herramientas: los esquemas de herramientas, los mensajes de usuario y los resultados de herramientas se ven como contexto pero se excluyen de la perdida directa. Se mezcla replay matematico durante esta etapa para reducir el olvido catastrofico. El autor no documenta el numero de tokens de entrenamiento ni la composicion detallada de las mezclas.

## Capacidades

- Generacion de texto conversacional en ingles.
- Razonamiento matematico y tecnico, con enfasis en derivacion y verificacion segun el diseno de la etapa 1.
- Function calling y tool use estructurado, entrenado sobre el dataset Hermes.
- Generacion de llamadas a herramientas que un runtime externo debe parsear y ejecutar; el modelo no ejecuta herramientas por si mismo.
- Soporte para bucles de agente de multiples pasos, siempre que el entorno externo anada los resultados de las herramientas a la conversacion y reinvoque al modelo.
- Capacidad de continuar entrenamiento supervisado o con optimizacion de preferencias.
- No se documentan capacidades de vision, audio ni modo de razonamiento explicito con etiquetas think en la informacion disponible.

## Casos de uso

- Experimentacion en seleccion de herramientas: el modelo puede usarse para comparar estrategias de eleccion de herramienta en entornos controlados, ya que fue entrenado especificamente sobre esquemas de function calling y el investigador puede medir aciertos de seleccion con runtimes propios.
- Investigacion en destilacion guiada por topologia: sirve como caso de estudio reproducible de la metodologia TKD, permitiendo analizar como las senales estructurales afectan al razonamiento matematico de un modelo pequeno.
- Prototipado de bucles de agente: con un runtime que parsee la llamada, ejecute la herramienta y reinvoque al modelo, se puede construir un agente multi-paso para tareas acotadas de recuperacion de informacion o calculo.
- Tutoria matematica supervisada: el modelo puede generar derivaciones paso a paso en ingles para calculo avanzado, siempre con revision humana dado el riesgo de derivaciones incorrectas o respuestas contradictorias.
- Punto de partida para fine-tuning posterior: al ser un modelo de 1.7B con pesos safetensors y sin adaptador requerido, es adecuado como base para entrenamiento supervisado o DPO en dominios especificos con recursos limitados.
- Evaluacion comparativa de retencion: util para estudiar el olvido catastrofico en modelos pequenos, comparando el rendimiento matematico antes y despues de la especializacion agentica con replay.
- Despliegue en entornos con GPU de gama consumer para pruebas de concepto de function calling, dado el reducido numero de parametros.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor declara explicitamente que esta release no reclama resultados formales de benchmarks y que solo se realizaron monitorizacion de perdida en conjuntos retenidos y pruebas cualitativas de generacion.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (fp32): aproximadamente 6,9 GB solo para pesos, mas overhead de activaciones y cache KV.
- VRAM estimada en fp16/bf16: aproximadamente 3,4 GB para pesos, con overhead adicional segun longitud de contexto.
- VRAM estimada en cuantizacion de 8 bits: aproximadamente 1,7 GB para pesos.
- VRAM estimada en cuantizacion de 4 bits: aproximadamente 0,9 GB para pesos.
- Cabe en GPU consumer: si, en tarjetas con 8 GB o mas en fp16 (por ejemplo RTX 3060 Ti, RTX 4060, RTX 3070) y en tarjetas con 4-6 GB en cuantizacion de 4 bits.
- GPU recomendadas para produccion: A100, H100 o L40S para mayor throughput; RTX 4090 para desarrollo y pruebas.
- Opciones de despliegue: transformers (soporte nativo declarado), text-generation-inference (tag endpoints_compatible), y previsiblemente llama.cpp, Ollama y vLLM mediante conversion a GGUF o carga directa, aunque estas ultimas no se confirman en la informacion disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DualMind TKD Agentic 1.7B | 1,72B | no disponible | Matematicas + function calling | other | Hugging Face |
| Qwen/Qwen3-1.7B | 1,72B | no disponible | Modelo base generalista | Apache-2.0 | Hugging Face |
| Qwen/Qwen3-8B | 8B | no disponible | Generalista, profesor en la destilacion | Apache-2.0 | Hugging Face |
| NousResearch/Hermes (familia) | variable | no disponible | Function calling | Apache-2.0 (segun la model card) | Hugging Face |

La comparativa se limita a los modelos citados en la informacion proporcionada; no se dispone de datos de rendimiento comparativo entre ellos en esta ficha.

## Limitaciones y advertencias

- El dataset de matematicas de origen es pequeno, lo que limita la cobertura del razonamiento aprendido.
- Las trazas de razonamiento sinteticas o generadas pueden contener derivaciones incorrectas o respuestas finales contradictorias.
- El formato correcto de una llamada a herramienta no garantiza que la herramienta seleccionada sea la adecuada.
- Las salidas de herramientas externas deben tratarse como entrada no confiable.
- El replay matematico reduce el olvido pero no demuestra retencion; no hay evidencia publicada de que las capacidades matematicas se mantengan tras la etapa 2.
- El modelo no ha sido establecido como seguro para acciones autonomas de alto impacto, medicas, financieras o legales.
- Solo soporta ingles declarado; el rendimiento en castellano no esta documentado.
- La licencia esta marcada como "other" porque el dataset de calculo avanzado no exponia una declaracion clara de licencia al preparar la model card; debe confirmarse antes de cualquier uso comercial o redistribucion.
- No hay benchmarks externos publicados de matematicas, function calling, retencion o seguridad; el autor recomienda ejecutarlos antes de produccion.
- Riesgo de alucinacion inherente a un modelo de 1.7B entrenado con datos sinteticos y sin evaluacion formal.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/reaperdoesntknow/DualMind-TKD-Agentic-1.7B
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
- Profesor de destilacion: https://huggingface.co/Qwen/Qwen3-8B
- Dataset de calculo avanzado: https://huggingface.co/datasets/0xZee/dataset-CoT-Advanced-Calculus-268
- Dataset de function calling: https://huggingface.co/datasets/NousResearch/hermes-function-calling-v1

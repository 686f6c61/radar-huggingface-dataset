# WhirlwindAI/MathSupra-85M-SFT-Cached

## Resumen

MathSupra-85M-SFT-Cached es un fork de inferencia optimizada del modelo SupraLabs/MathSupra-85M-SFT, publicado por WhirlwindAI. Se trata de un modelo de generacion de texto de 85,1 millones de parametros orientado a matematicas, con arquitectura hibrida que combina capas de atencion GQA con capas recurrentes GDN-2 y convolucion causal. La modificacion principal respecto al modelo original es la introduccion de un sistema de cache hibrida que mantiene estados persistentes para atencion, capas recurrentes y convolucion, evitando recalcular estados durante la generacion autoregresiva.

El modelo no ha sido reentrenado: los pesos, tokenizador y arquitectura originales se mantienen intactos, y solo se ha modificado la ruta de generacion para explotar el cache. Segun la model card, esta optimizacion reduce el tiempo de generacion en un benchmark GSM8K de 2916 s a 99 s, un speedup de 29,45x, con una precision practicamente identica (1,74% frente a 1,82% de exact match flexible). Ademas, corrige el mapeo de indices de vocabulario en top-p y soporta criterios de parada.

Es relevante para desarrolladores que necesitan desplegar modelos pequenos de razonamiento matematico en entornos con recursos limitados, donde el cuello de botella es la latencia de decodificacion y no la capacidad del modelo. Al estar bajo licencia Apache 2.0 y con un tamano de repositorio de 0,2 GB, es facil de integrar en pipelines locales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido: 8 capas Gated GQA + 24 capas GDN-2 (recurrentes), con convolucion causal |
| Parametros totales | 85.135.291 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; el repo ocupa 0,2 GB) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (custom_code) |

## Arquitectura y entrenamiento

El modelo emplea un decoder hibrido con dos tipos de capas: 8 capas de Gated Grouped-Query Attention (GQA) y 24 capas GDN-2 de naturaleza recurrente, complementadas con convolucion causal. La innovacion del fork consiste en mantener tres estados persistentes durante la generacion: cache KV para las 8 capas de atencion, cache de estado recurrente para las 24 capas GDN-2, y estado persistente de convolucion causal. Ademas, aplica actualizaciones incrementales de RoPE y proyeccion de vocabulario limitada al ultimo token, lo que evita recalcular la proyeccion completa en cada paso.

No se ha realizado entrenamiento adicional en este fork: los pesos, tokenizador y arquitectura son identicos al modelo base SupraLabs/MathSupra-85M-SFT. La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si el modelo base uso RLHF o DPO. El sufijo SFT del modelo base sugiere ajuste supervisado, pero no se proporcionan detalles del proceso.

## Capacidades

- Generacion de texto autoregresiva con decodificacion optimizada mediante cache hibrida.
- Razonamiento matematico, segun indica el tag `math` y la evaluacion en GSM8K.
- Generacion conversacional (tag `conversational`).
- Soporte de criterios de parada en la generacion (stop criteria), corregido en este fork.
- Mapeo correcto de indices de vocabulario en top-p (corregido en este fork).
- No se documentan capacidades de tool calling, function calling, agentes, vision, audio ni modo de pensamiento.
- Capacidades multilingues: no disponibles.

## Casos de uso

- Evaluacion rapida de razonamiento matematico en local: el modelo cabe en cualquier GPU de consumo y, gracias al cache hibrido, permite iterar sobre prompts y configuraciones de decodificacion con latencias muy bajas en comparacion con el modelo base.
- Prototipado de asistentes matematicos para entornos educativos: con 85M de parametros y licencia Apache 2.0, se puede desplegar en un portatil o en un contenedor pequeno para generar explicaciones paso a paso de problemas aritmeticos.
- Servicio de generacion de bajo coste en CPU o GPU integrada: el tamano reducido (0,2 GB en disco) y la cache de estado permiten ejecutar inferencia en hardware modesto, util para demos o pruebas internas.
- Generacion de datos sinteticos para fine-tuning: el modelo puede producir borradores de soluciones matematicas a gran velocidad (29,45x mas rapido que el original en GSM8K) para filtrar y curar datasets posteriores.
- Integracion en pipelines de evaluacion con lm-evaluation-harness: la model card documenta compatibilidad con la version 0.4.13, por lo que se puede usar como baseline reproducible en experimentos comparativos.
- Investigacion sobre arquitecturas hibridas atencion-recurrencia: al exponer explicitamente caches separadas para GQA, GDN-2 y convolucion, sirve como referencia para estudiar el impacto de cada estado en la latencia y en la calidad de la generacion.
- Componente de un sistema mayor como generador de candidatos: por su velocidad, puede actuar como primer filtro en un pipeline de razonamiento donde un modelo mayor valida o refina las respuestas.

## Benchmarks y rendimiento

Evaluacion en GSM8K con 5-shot, decodificacion greedy, BF16, batch size 32, maximo 256 tokens nuevos, seed 42, lm-evaluation-harness 0.4.13:

| Metrica | Original | Cached |
|---|---:|---:|
| Exact match (flexible) | 1,74% | 1,82% |
| Respuestas correctas | 23/1319 | 24/1319 |
| Tiempo de generacion | 2916 s | 99 s |
| Speedup | 1x | 29,45x |

La model card advierte que la precision es comparable bajo este protocolo de evaluacion, pero los resultados no establecen equivalencia numerica exacta. No se han publicado otros benchmarks (MMLU, HumanEval, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. Con 85,1M de parametros en BF16, los pesos ocupan aproximadamente 170 MB; el estado de cache (KV de 8 capas + estado recurrente de 24 capas + convolucion) anade una cantidad no cuantificada en la model card.
- GPU recomendadas: no se especifican. Por tamano, el modelo cabe en cualquier GPU consumer moderna (RTX 3060, RTX 4090, etc.) y probablemente en GPUs integradas.
- Cabe en GPU consumer: si, por el tamano de pesos (0,2 GB de repositorio), aunque no se documenta el consumo exacto de VRAM con cache activa.
- Opciones de despliegue: no se documentan explicitamente; requiere `custom_code` y la implementacion de cache hibrida propia del fork, por lo que no es directamente compatible con stacks estandar sin adaptacion. No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: en GSM8K 5-shot con batch 32 en BF16, 99 s para 1319 ejemplos, lo que equivale a aproximadamente 13,3 ejemplos por segundo en ese protocolo concreto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento GSM8K (5-shot) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| WhirlwindAI/MathSupra-85M-SFT-Cached | 85,1M | no disponible | 1,82% exact match flexible | apache-2.0 | Hugging Face |
| SupraLabs/MathSupra-85M-SFT | 85,1M | no disponible | 1,74% exact match flexible | no disponible en la informacion | Hugging Face |

No se dispone de datos de otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Precision muy baja en GSM8K (1,82% exact match flexible): el modelo falla en la gran mayoria de problemas matematicos de ese benchmark, por lo que no es adecuado para tareas matematicas exigentes sin validacion posterior.
- La model card indica explicitamente que la equivalencia numerica exacta con el modelo original no esta establecida; solo se afirma que la precision es comparable bajo el protocolo evaluado.
- Requiere `custom_code` y la implementacion especifica de cache hibrida del fork, lo que limita la portabilidad a frameworks estandar.
- No se documentan sesgos conocidos, idiomas soportados ni longitud de contexto.
- Riesgo de alucinacion: no cuantificado en la informacion disponible, pero esperable en un modelo de 85M de parametros.
- Licencia Apache 2.0: permite uso comercial con atribucion y cumplimiento de sus terminos.
- El fork no ha sido reentrenado, por lo que hereda cualquier limitacion del modelo base SupraLabs/MathSupra-85M-SFT.
- El repositorio tiene pocas descargas (357) y likes (5), lo que sugiere baja validacion comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/WhirlwindAI/MathSupra-85M-SFT-Cached
- Modelo base: https://huggingface.co/SupraLabs/MathSupra-85M-SFT

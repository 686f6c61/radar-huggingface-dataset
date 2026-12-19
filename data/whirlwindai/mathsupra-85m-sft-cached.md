# WhirlwindAI/MathSupra-85M-SFT-Cached

## Resumen

MathSupra-85M-SFT-Cached es un fork de inferencia optimizada de SupraLabs/MathSupra-85M-SFT, un modelo de generacion de texto orientado a matematicas con 85,1 millones de parametros. Lo publica WhirlwindAI y mantiene sin cambios la arquitectura, el tokenizador y los pesos del modelo original: no se ha realizado ningun entrenamiento adicional. Su proposito es acelerar la generacion autoregresiva mediante un esquema de cache hibrida que combina KV cache para capas de atencion y cache de estado recurrente para capas GDN-2.

La relevancia del modelo radica en la mejora de rendimiento reportada: en GSM8K 5-shot con decodificacion greedy en BF16 y batch de 32, el tiempo de generacion baja de 2916 s a 99 s, un factor de 29,45x, con una precision aggregate comparable (1,82% frente a 1,74% de exact match flexible). Es un modelo pequeno, con licencia Apache 2.0, pensado para entornos con recursos limitados y para servir como base experimental de arquitecturas hibridas con cache de estado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida: 8 capas Gated GQA con KV cache y 24 capas GDN-2 con cache de estado recurrente (tags: gdn2, hybrid-cache) |
| Parametros totales | 85.135.291 (85,1 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos publicados en safetensors, presumiblemente BF16) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 0,2 GB) |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura hibrida de tipo decoder: 8 capas de atencion Gated GQA con KV cache convencional y 24 capas GDN-2 (Gated Delta Network de segunda generacion) con cache de estado recurrente, mas una cache de estado de convolucion causal. La optimizacion de WhirlwindAI anade posicionamiento incremental de RoPE, proyeccion de vocabulario solo sobre el ultimo token y una ruta de generacion cacheada que corrige el mapeo de indices de vocabulario en top-p y soporta criterios de parada. No se realizo entrenamiento adicional sobre el modelo base.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en el modelo original SupraLabs/MathSupra-85M-SFT. La evaluacion publicada del fork corresponde a la revision original `6b8ff97c73526fbfbc5eaeaafa6a10c97f2b7088`.

## Capacidades

- Generacion de texto autoregresiva con pipeline `text-generation` y formato conversacional.
- Especializacion en tareas matematicas (tag `math`), con evaluacion en GSM8K.
- Soporte de inferencia incremental mediante cache hibrida (KV cache + estado recurrente + estado de convolucion causal).
- Proyeccion de vocabulario restringida al ultimo token para reducir coste computacional por paso.
- Criterios de parada en la ruta de generacion cacheada.
- Soporte de decodificacion top-p corregida en la ruta cacheada.
- No se documentan capacidades de tool calling, agentes, vision, audio ni modo de razonamiento extendido.

## Casos de uso

- Evaluacion de arquitecturas hibridas con estado recurrente: el modelo sirve como banco de pruebas para medir el impacto de la cache hibrida frente a la atencion completa en tareas de generacion.
- Servicio de generacion de bajo coste en CPU o GPU de gama baja: con 85 M de parametros y un repo de 0,2 GB, puede desplegarse en entornos con VRAM muy limitada para tareas de texto acotadas.
- Prototipado de pipelines de razonamiento matematico: util para validar formatos de prompt y metricas antes de escalar a modelos mayores, aunque la precision en GSM8K es muy baja (1,82%).
- Investigacion sobre decodificacion especulativa y caches incrementales: la implementacion cacheada permite comparar tiempos de generacion con y sin cache bajo el mismo protocolo (seed 42, greedy, BF16).
- Generacion conversacional de texto en aplicaciones embebidas: el tag `conversational` y el tamano reducido permiten integrarlo en demos o asistentes locales sin infraestructura dedicada.
- Reproduccion de benchmarks con lm-evaluation-harness: la model card documenta la configuracion exacta (5-shot, batch 32, 256 tokens nuevos, lm-evaluation-harness 0.4.13), lo que facilita la replicacion de resultados.

## Benchmarks y rendimiento

Evaluacion en GSM8K, 5-shot, decodificacion greedy, BF16, batch size 32, 256 tokens nuevos maximos, seed 42, lm-evaluation-harness 0.4.13:

| Metrica | Original | Cached |
|---|---:|---:|
| Exact match (flexible) | 1,74% | 1,82% |
| Respuestas correctas | 23/1319 | 24/1319 |
| Tiempo de generacion | 2916 s | 99 s |
| Speedup | 1x | 29,45x |

La model card advierte que la precision aggregate es comparable bajo este protocolo, pero que esto no establece equivalencia numerica exacta.

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 0,2 GB en BF16 para los pesos (85,1 M de parametros); la cache de estado recurrente y KV anade un consumo adicional no cuantificado en la informacion disponible.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente por tamano; no se especifican modelos concretos en la documentacion.
- Cabe en GPU consumer: si, con amplio margen, dado el tamano del modelo.
- Opciones de despliegue: no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI; el modelo usa `custom_code` y una ruta de generacion cacheada propia, por lo que requiere cargar el codigo personalizado del repositorio.
- Latencia y throughput: el unico dato publicado es el tiempo de generacion en GSM8K (99 s para 1319 ejemplos con batch 32 en BF16, frente a 2916 s del original).

## Comparativa con modelos similares

No se han publicado comparativas con modelos alternativos en la informacion disponible. El unico punto de comparacion documentado es el modelo base SupraLabs/MathSupra-85M-SFT, con identicos parametros (85,1 M), arquitectura y licencia Apache 2.0, pero sin la ruta de inferencia cacheada; la diferencia medida es el speedup de 29,45x en GSM8K.

## Limitaciones y advertencias

- Precision muy baja en GSM8K (1,82% de exact match flexible, 24/1319 respuestas correctas): no es adecuado para tareas matematicas en produccion sin validacion adicional.
- La equivalencia numerica exacta entre la ruta original y la cacheada no esta establecida; solo se reporta una precision aggregate comparable.
- No se dispone de informacion sobre sesgos, idiomas soportados ni longitud de contexto, lo que limita la evaluacion de riesgos.
- Requiere `custom_code` y confianza remota para cargar el modelo, con el riesgo de seguridad que implica ejecutar codigo del repositorio.
- La ruta de generacion cacheada corrige el mapeo de indices de vocabulario en top-p; conviene verificar el comportamiento de muestreo frente a la version original.
- Licencia Apache 2.0: permite uso comercial con atribucion, pero el modelo deriva de SupraLabs/MathSupra-85M-SFT, cuyos terminos deben respetarse igualmente.
- El modelo tiene 0 descargas y 1 like en el Hub en el momento de la consulta, por lo que carece de validacion comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/WhirlwindAI/MathSupra-85M-SFT-Cached
- Modelo base: https://huggingface.co/SupraLabs/MathSupra-85M-SFT

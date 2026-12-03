# Privoid-ai/Privoid-TinyStories-30M-GGUF

## Resumen

Privoid-TinyStories-30M-GGUF es la distribucion en formato GGUF del modelo Privoid-TinyStories-30M, un modelo de lenguaje de 29,9 millones de parametros entrenado desde cero por Privoid-ai. El modelo esta disenado especificamente para la generacion de historias cortas en ingles, siguiendo el paradigma del dataset TinyStories de Microsoft Research, y se distribuye en cuantizaciones F16 y Q8_0 listas para su uso con llama.cpp.

Este repositorio no contiene el modelo base, sino sus pesos cuantizados para inferencia local. El modelo original fue construido integramente por Privoid (tokenizador propio, codigo de modelo propio y entrenamiento desde pesos aleatorios), lo que lo diferencia de las versiones de TinyStories publicadas por Microsoft Research, con las que el autor establece comparaciones en la model card del modelo base.

Por su tamano reducido (aproximadamente 0,1 GB en el repositorio) y su licencia Apache 2.0, el modelo esta orientado a experimentacion, prototipado rapido, docencia y despliegue en entornos con recursos muy limitados, no a tareas de produccion de proposito general. La informacion disponible sobre arquitectura detallada, datos de entrenamiento y benchmarks es limitada en esta ficha de cuantizacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo transformer de lenguaje, segun el paradigma TinyStories; detalles no especificados) |
| Parametros totales | 29.893.120 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | F16, Q8_0 |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (para llama.cpp) |

## Arquitectura y entrenamiento

La model card de esta ficha de cuantizacion no detalla la arquitectura interna del modelo. El modelo base fue entrenado desde cero por Privoid-ai, con tokenizador propio, codigo de modelo propio y entrenamiento desde pesos aleatorios, segun se indica en la descripcion del repositorio. El autor remite a la pagina del modelo base para los detalles de entrenamiento y la comparacion con los modelos TinyStories de Microsoft Research.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion exacta del dataset, ni sobre si se aplicaron tecnicas de RLHF o DPO. El paradigma TinyStories sugiere un entrenamiento sobre un corpus de historias cortas sinteticas en ingles, pero este dato no se confirma de forma explicita en la informacion proporcionada.

## Capacidades

- Generacion de texto narrativo corto en ingles (historias estilo "Once upon a time").
- Generacion de texto autoregresiva compatible con llama.cpp.
- Inferencia local en CPU y GPU mediante llama-cli y el ecosistema llama.cpp.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidad multilingue limitada al ingles.
- No se documentan capacidades de vision, audio ni modo de razonamiento extendido.

## Casos de uso

- Experimentacion y docencia: el modelo permite ilustrar el ciclo completo de generacion de texto con llama.cpp en un equipo modesto, gracias a su tamano de 30 MB en Q8_0 y su licencia permisiva.
- Prototipado de pipelines de generacion narrativa: sirve para validar integraciones con llama.cpp y herramientas compatibles antes de escalar a modelos mayores.
- Pruebas de cuantizacion y benchmarking de infraestructura: al ser un modelo pequeno, permite medir latencia y throughput de llama.cpp en distintos hardware sin coste apreciable.
- Generacion de historias sinteticas para pruebas: util para producir texto de relleno narrativo en entornos de test o demostraciones.
- Educacion en IA: adecuado para talleres introductorios sobre modelos de lenguaje, tokenizacion y entrenamiento desde cero.
- Despliegue en entornos con recursos minimos: puede ejecutarse en dispositivos con muy poca memoria, lo que lo hace apto para demos embebidas o contenedores ligeros.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 60 MB en F16 y 32 MB en Q8_0 para los pesos; el consumo real de memoria anade el contexto y el overhead de llama.cpp.
- GPU recomendadas: cualquier GPU con al menos 1 GB de memoria libre es suficiente; el modelo cabe holgadamente en GPU integradas y de gama baja.
- Cabe en cualquier GPU de consumo actual e incluso en CPU; no requiere GPU dedicada.
- Opciones de despliegue: llama.cpp (llama-cli, llama-server), y herramientas compatibles con GGUF como Ollama o LM Studio, aunque la model card solo verifica llama.cpp.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Privoid-TinyStories-30M-GGUF | 29,9 M | no disponible | apache-2.0 | GGUF en Hugging Face |
| TinyStories de Microsoft Research | no disponible en esta informacion | no disponible | no disponible en esta informacion | no disponible en esta informacion |
| Otros modelos TinyStories de la comunidad | no disponible | no disponible | no disponible | no disponible |

La model card del modelo base indica que existe una comparacion con los modelos TinyStories de Microsoft Research, pero los datos concretos de esa comparacion no se incluyen en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo de 29,9 M de parametros: capacidad muy limitada para tareas de razonamiento, codigo o conocimiento general; no apto para produccion de proposito general.
- Entrenado exclusivamente en ingles; no se garantiza un comportamiento correcto en castellano ni en otros idiomas.
- Riesgo de alucinacion y de incoherencia narrativa fuera del dominio de historias cortas.
- No se documentan sesgos especificos, pero al derivar de un corpus de historias sinteticas puede reproducir patrones estereotipados del genero.
- La licencia Apache 2.0 permite uso comercial, pero la ausencia de benchmarks y de documentacion de entrenamiento limita la evaluacion de riesgos en produccion.
- La model card solo verifica la carga de los ficheros en llama.cpp; otros runners GGUF no estan validados por el autor.
- No se especifica la longitud de contexto soportada, lo que impide planificar aplicaciones con contexto largo.

## Enlaces

- Repositorio GGUF: https://huggingface.co/Privoid-ai/Privoid-TinyStories-30M-GGUF
- Modelo base: https://huggingface.co/Privoid-ai/Privoid-TinyStories-30M
- llama.cpp: https://github.com/ggml-org/llama.cpp

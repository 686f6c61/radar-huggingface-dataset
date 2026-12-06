# SpaceTimee/Suri-Qwen-3.8-27B-Uncensored-MLX

## Resumen

Suri Qwen 3.8 27B Uncensored MLX es una cuantizacion en 4 bits para Apple MLX de Suri-Qwen-3.8-27B-Uncensored, un modelo derivado de la familia Qwen 3.8 (tag `qwen3_5`) con 26.895.993.856 parametros reales segun los safetensors del repositorio. Lo publica el usuario SpaceTimee (Space Time) bajo el nombre comercial "Suri Qwen" y su proposito declarado es ofrecer una variante "sin censura" o "desalineada" del modelo base, es decir, con las capas de rechazo y alineacion de seguridad atenuadas o eliminadas.

El modelo se distribuye en formato MLX con pesos safetensors cuantizados a 4 bits, con un repositorio de 15,2 GB, lo que lo hace ejecutable en equipos Apple Silicon con memoria unificada de gama alta. La model card esta redactada en chino, declara soporte para chino e ingles, y el pipeline asignado es `image-text-to-text`, aunque la informacion disponible no detalla modulo de vision ni arquitectura multimodal concreta.

Su relevancia es acotada pero clara: cubre un nicho de experimentacion con modelos desalineados en el ecosistema MLX, que hasta hace poco tenia menos oferta de variantes de gran tamano que el ecosistema GGUF. No obstante, la documentacion tecnica publicada es minima y no hay benchmarks ni detalles de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen 3.8, tag `qwen3_5`); detalles no disponibles |
| Parametros totales | 26.895.993.856 (26,9 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits (MLX); otras cuantizaciones no disponibles |
| Idiomas soportados | chino (zh), ingles (en) |
| Licencia | no disponible |
| Formato de pesos | safetensors (MLX, 4 bits) |
| Tamano del repositorio | 15,2 GB |
| Libreria | mlx |
| Pipeline declarado | image-text-to-text |
| Modelo base | SpaceTimee/Suri-Qwen-3.8-27B-Uncensored |
| Descargas / likes | 65 / 2 |
| Fecha de creacion | 2026-09-26 |

## Arquitectura y entrenamiento

La informacion disponible solo permite afirmar que se trata de un transformer de la familia Qwen 3.8 con aproximadamente 27.000 millones de parametros, convertido a MLX y cuantizado a 4 bits. El tag `qwen3_5` sugiere una generacion intermedia dentro de la linea Qwen, pero no se publican detalles sobre numero de capas, dimension oculta, mecanismo de atencion (estandar, GQA, atencion lineal) ni si incorpora mezcla de expertos.

No hay informacion sobre el dataset de entrenamiento, el numero de tokens, la composicion de datos, ni sobre el proceso de desalineacion aplicado para obtener la variante "uncensored". Tampoco se documenta si hubo RLHF, DPO, abliteration u otra tecnica de eliminacion de rechazos. La model card unicamente incluye parametros de muestreo recomendados: temperatura 0,7-1,0, top_p 0,8-0,95 y repetition penalty 1-1,1.

## Capacidades

- Generacion de texto conversacional en chino e ingles, segun los idiomas declarados.
- Respuestas sin las capas habituales de rechazo del modelo alineado original (comportamiento "uncensored" declarado por el autor).
- Pipeline declarado `image-text-to-text`: la etiqueta sugiere capacidad de entrada imagen-texto, pero no se documenta el modulo de vision ni sus caracteristicas.
- Soporte de tool calling / function calling: no disponible en la informacion.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion.
- Modo thinking o etiquetas think: no disponible en la informacion.
- Capacidades multilingues mas alla de zh/en: no disponible.

## Casos de uso

- Experimentacion con modelos desalineados en Apple Silicon: el formato MLX 4 bits permite cargar un modelo de 27 B en un Mac con memoria unificada suficiente y estudiar el comportamiento del modelo sin filtros de rechazo en entornos controlados de investigacion.
- Investigacion sobre seguridad y alineacion: util como contrapunto para comparar respuestas de un modelo desalineado frente al modelo base alineado en tareas de red teaming y evaluacion de robustez.
- Generacion creativa sin restricciones tematicas: escritura de ficcion, guiones o narrativa con temas sensibles donde el modelo alineado rechazaria la peticion, siempre con revision humana posterior.
- Prototipado local de asistentes conversacionales en chino e ingles: el modelo puede servir para validar flujos multi-turno en un Mac antes de migrar a infraestructura de servidor.
- Traduccion y adaptacion de contenido entre chino e ingles: apropiado por los dos idiomas declarados, con la advertencia de que no hay evaluacion de calidad publicada.
- Evaluacion comparativa de cuantizaciones: al existir la version base sin cuantizar, permite medir la perdida de calidad que introduce la cuantizacion a 4 bits en MLX frente a los pesos originales.
- Docencia y demostraciones de tecnicas de desalineacion: ilustra de forma practica que es un modelo "uncensored" y como se distribuye una variante cuantizada para hardware de consumo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: el repositorio pesa 15,2 GB en 4 bits, por lo que se necesita al menos ese espacio mas overhead de ejecucion; en la practica, un Mac con 24 GB de memoria unificada es el minimo razonable y 32 GB o mas es lo recomendable.
- GPU compatibles: exclusivamente Apple Silicon (M1, M2, M3, M4 y variantes Pro/Max/Ultra) por el uso de la libreria MLX; no es ejecutable directamente en CUDA sin conversion.
- Cabe en GPU de consumo: si, en equipos Apple con memoria unificada suficiente; no en GPUs NVIDIA de consumo con 8-16 GB sin conversion a otro formato y cuantizacion adicional.
- Opciones de despliegue: `mlx-lm` para inferencia y servidor local; conversion a GGUF mediante herramientas de la comunidad para llama.cpp u Ollama, no documentada por el autor.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Suri-Qwen-3.8-27B-Uncensored-MLX | 26,9 B | no disponible | MLX 4 bits | no disponible | Variante desalineada, solo Apple Silicon |
| SpaceTimee/Suri-Qwen-3.8-27B-Uncensored | 26,9 B | no disponible | safetensors | no disponible | Modelo base sin cuantizar del que deriva esta version |
| Qwen 3.8 27B (original) | ~27 B | no disponible | safetensors | no disponible en la informacion | Modelo alineado de referencia de la misma familia |
| Variantes uncensored GGUF de la familia Qwen | ~27 B | no disponible | GGUF | no disponible | Alternativa para llama.cpp/Ollama en hardware no Apple |

La comparativa se limita a la informacion disponible; no hay datos de rendimiento publicados que permitan comparar calidad entre estas variantes.

## Limitaciones y advertencias

- Modelo desalineado: la eliminacion de rechazos implica que puede generar contenido danino, ilegal o sexualmente explicito; no es apto para aplicaciones de cara al publico sin filtros externos.
- Licencia no disponible: no se puede confirmar si el uso comercial esta permitido; hay que contactar con el autor antes de cualquier despliegue productivo.
- Documentacion tecnica minima: sin contexto declarado, sin detalles de arquitectura, sin benchmarks y sin informacion sobre el proceso de desalineacion.
- Riesgo de alucinacion: no evaluado; al no haber benchmarks, no se puede acotar la fiabilidad factua.
- Idiomas limitados: solo chino e ingles declarados; el rendimiento en castellano no esta verificado.
- Exclusivo de MLX: requiere hardware Apple Silicon o conversion manual a otros formatos, lo que limita su portabilidad.
- Cuantizacion a 4 bits: puede degradar la coherencia y el razonamiento frente al modelo base sin cuantizar, especialmente en tareas de codigo y matematicas.
- Etiqueta `image-text-to-text` sin documentacion: no se puede asumir capacidad de vision real sin verificacion.
- Modelo con muy poca traccion (65 descargas, 2 likes): sin validacion por parte de la comunidad y con riesgo de errores no detectados.
- Fecha de creacion futura respecto al conocimiento disponible: conviene verificar la vigencia y procedencia de los pesos antes de usarlos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/SpaceTimee/Suri-Qwen-3.8-27B-Uncensored-MLX
- Modelo base: https://huggingface.co/SpaceTimee/Suri-Qwen-3.8-27B-Uncensored
- Perfil del autor en linux.do: https://linux.do/u/spacetime
- Contacto del autor: Zeus6_6@163.com (QQ: 902575634)
- Paper, blog o demo oficial: no disponible

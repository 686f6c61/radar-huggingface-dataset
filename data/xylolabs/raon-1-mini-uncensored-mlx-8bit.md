# Xylolabs/Raon-1-mini-Uncensored-MLX-8bit

## Resumen
Raon-1-mini-Uncensored-MLX-8bit es una version cuantizada a 8 bits en formato MLX del modelo KRAFTON/Raon-1-mini, publicada por Xylolabs. Se trata de un modelo de generacion de texto y conversacional con arquitectura MoE, afinado con tecnicas de abliteration para eliminar mecanismos de rechazo, orientado a despliegue local en hardware Apple Silicon. El repositorio ocupa 30,6 GB y se distribuye bajo licencia Apache 2.0 con acceso restringido (gated), lo que exige aceptar las condiciones en Hugging Face antes de la descarga. Por su naturaleza cuantizada y su libreria MLX, esta pensado para inferencia en Mac con chip de la serie M, no para servidores GPU tradicionales. Los idiomas declarados son coreano e ingles, y su base es el modelo MoE KRAFTON/Raon-1-mini.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | MoE (transformer disperso), formato MLX |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8-bit (MLX quantized) |
| Idiomas soportados | coreano (ko), ingles (en) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento
El modelo deriva de KRAFTON/Raon-1-mini, su modelo base, y ha sido convertido y cuantizado a 8 bits para la libreria MLX de Apple. Los tags confirman una arquitectura MoE ("moe"), pero la informacion disponible no detalla el numero de expertos, parametros totales ni activos, ni la composicion exacta del dataset de entrenamiento. La variante "Uncensored" implica una fina modificacion mediante abliteration para reducir los comportamiento de rechazo del modelo original. Tampoco se documentan en la informacion disponible detalles de RLHF, DPO, tokens de entrenamiento ni innovaciones tecnicas concretas del pipeline de entrenamiento.

## Capacidades
- Generacion de texto y conversacion multi-turno.
- Capacidades de razonamiento derivadas del modelo base MoE.
- Soporte multilingue limitado a coreano e ingles.
- Modo "uncensored": respuestas sin rechazo en dominios que normalmente estarian restringidos por filtros de seguridad, segun el etiquetado abliterated.
- Compatibilidad con MLX, lo que permite ejecucion optimizada en Apple Silicon.
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo thinking en la informacion disponible.

## Casos de uso
- Asistentes conversacionales locales en Mac: el modelo puede ejecutarse mediante MLX en chips Apple Silicon, ofreciendo conversacion en ingles y coreano sin dependencia de la nube.
- Investigacion sobre seguridad y alineacion: el tag abliterated permite estudiar el impacto de la eliminacion de mecanismos de rechazo comparando frente al modelo base KRAFTON/Raon-1-mini.
- Evaluacion de cuantizacion 8-bit: util para medir el impacto en calidad de una cuantizacion MLX a 8 bits sobre un MoE base.
- Prototipado de aplicaciones en coreano: el soporte de coreano lo hace adecuado para pruebas de generacion de texto en ese idioma.
- Experimentos academicos de desbloqueo de capacidades: al no filtrar respuestas, sirve para escenarios de analisis donde el modelo base rechaza las consultas.
- Despliegue offline en escritorio: el formato MLX y el acceso gated lo orientan a entornos controlados sin conectividad externa.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- Si bien el recuento de parametros no esta verificado y no debe inferirse del tamano del repo, el repositorio ocupa 30,6 GB en pesos 8-bit MLX; como guia general, la inferencia requiere memoria unificada de al menos 32 GB en Apple Silicon para cargar el modelo sin compresion adicional, aunque no se confirma en la informacion disponible.
- GPU recomendadas: chips Apple Silicon de la serie M (M1 Pro/Max, M2 Pro/Max, M3 Pro/Max, M4 Pro/Max) con memoria unificada suficiente. No hay constancia de soporte en GPU NVIDIA/AMD con MLX.
- No es un modelo apto para consumer GPU NVIDIA: el formato es especifico de MLX.
- Opciones de despliegue: libreria MLX (mlx_lm) en macOS. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Raon-1-mini-Uncensored-MLX-8bit | no disponible | no disponible | apache-2.0 | MLX safetensors | gated |
| KRAFTON/Raon-1-mini (base) | no disponible | no disponible | no disponible | no disponible | no disponible |
| Otros MoE abliterated (p. ej. variantes uncensored de Mixtral, Qwen-MoE) | no disponible | no disponible | no disponible | GGUF, safetensors | publica |

Nota: la informacion disponible no permite establecer comparaciones cuantitativas con alternativas; se indican solo los datos confirmados.

## Limitaciones y advertencias
- El tag "abliterated/uncensored" implica la eliminacion de filtros de seguridad, con el consiguiente riesgo de generar contenido inapropiado, peligroso o no alineado. No deberia usarse en produccion publica sin moderacion adicional.
- Riesgo de alucinacion no evaluado en la informacion disponible.
- Soporte idiomatico limitado a coreano e ingles; el castellano no figura entre los idiomas declarados.
- Acceso restringido (gated): requiere aceptar condiciones en Hugging Face, lo que puede impedir su uso comercial automatico sin revision de la licencia y terminos de acceso.
- Licencia Apache 2.0, aunque el acceso gated añade restricciones contractuales independientes.
- El modelo esta cuantizado a 8 bits, con posible perdida de calidad frente al base sin evaluar.
- Requiere libreria MLX, por lo que solo es susceptible de ejecutarse en macOS con Apple Silicon; no hay ruta de despliegue en servidores GPU estandar documentada.
- El recuento de parametros no esta verificado y no se debe inferir el tamano de manera directa del tamano del repositorio.

## Enlaces
- Hugging Face: https://huggingface.co/Xylolabs/Raon-1-mini-Uncensored-MLX-8bit
- Modelo base: https://huggingface.co/KRAFTON/Raon-1-mini
- Libreria MLX: https://github.com/ml-explore/mlx
- No se han encontrado papers, blogs, repos o demos adicionales en la informacion disponible.

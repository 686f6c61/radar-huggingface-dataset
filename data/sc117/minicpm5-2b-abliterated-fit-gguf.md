# SC117/MiniCPM5-2B-abliterated-FIT-GGUF

## Resumen

MiniCPM5-2B-abliterated-FIT-GGUF es una cuantizacion GGUF del modelo MiniCPM5-2B de OpenBMB, publicada por el usuario SC117. Se trata de una variante "abliterated", es decir, una version en la que se han eliminado (ablacionado) direcciones de rechazo en el espacio de activaciones para reducir las negativas del modelo a responder determinadas peticiones. Sobre esa variante se aplica el pipeline FIT-GGUF, una capa de planificacion de cuantizacion a nivel de tensor construida sobre llama.cpp que persigue contratos de fidelidad verificados en lugar de presets fijos.

El modelo base es un transformer denso de aproximadamente 2.500 millones de parametros con una ventana de contexto declarada de 128K tokens, orientado a inferencia en dispositivo (on-device). Esta publicacion ofrece cuatro niveles de fidelidad ("tiers") que ocupan entre 1,14 y 1,46 GiB por archivo, lo que la hace especialmente interesante para despliegues en hardware de consumo y entornos con memoria muy limitada.

La relevancia actual radica en dos factores: por un lado, la posibilidad de ejecutar un modelo de contexto largo en CPU o GPU modesta; por otro, la metodologia FIT-GGUF, que documenta verificaciones de divergencia KL y de coincidencia de token top-1 frente al modelo en BF16, un nivel de trazabilidad poco habitual en cuantizaciones comunitarias.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base MiniCPM5-2B de OpenBMB); pesos en formato GGUF |
| Parametros totales | 2.516.756.480 (2,52 mil millones) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 128K tokens (segun model card del autor) |
| Tipos de cuantizacion | Cuatro tiers FIT-GGUF de fidelidad creciente, entre 1,14 GiB y 1,46 GiB por archivo; niveles concretos de bits por peso no disponibles |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (compatible con llama.cpp) |
| Tamano del repositorio | 15,3 GB |
| Modelo base | openbmb/MiniCPM5-2B |
| Herramienta de cuantizacion | FIT-GGUF v0.3.3 (capa de planificacion sobre llama.cpp) |
| Fecha de creacion | 10 de septiembre de 2026 |
| Ultima actualizacion | 11 de diciembre de 2026 |
| Descargas | 3.462 |

## Arquitectura y entrenamiento

El modelo subyacente es un transformer denso de 2,52 mil millones de parametros desarrollado por OpenBMB, disenado para ejecucion en dispositivo con una ventana de contexto de 128K tokens. No se dispone de informacion detallada sobre el numero de tokens de entrenamiento, la composicion del dataset ni la existencia de fases de RLHF o DPO en la informacion proporcionada.

La contribucion tecnica de esta publicacion no esta en el entrenamiento sino en la cuantizacion. El pipeline FIT-GGUF planifica la asignacion de bits por tensor de forma determinista y verifica cada archivo entregado contra su referencia en BF16, comprobando dos criterios: una divergencia KL macro por debajo del ancla del tier y una tasa de coincidencia de token top-1 por encima de un umbral calibrado para el modelo. El autor declara validacion de prediccion de tamano con delta cero (puerta G2) y advierte explicitamente de que no reclama un optimo universal de calidad, sino contratos de fidelidad verificados. La variante abliterated corresponde al intento numero 68 segun la model card, e implica la supresion de direcciones de activacion asociadas al rechazo.

## Capacidades

- Generacion de texto conversacional en ingles y chino.
- Razonamiento y respuesta multi-turno con ventana de contexto de hasta 128K tokens.
- Ejecucion local en dispositivo mediante llama.cpp, sin dependencia de servicios en la nube.
- Cuatro niveles de fidelidad seleccionables segun el compromiso entre tamano y calidad.
- Comportamiento "uncensored" por la ablacion aplicada: menor tendencia a rechazar peticiones.
- Compatibilidad con endpoints (tag endpoints_compatible) para integracion en servicios.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades de vision, audio o modo thinking: no disponibles en la informacion proporcionada.

## Casos de uso

- Asistentes locales en dispositivos con poca memoria: con archivos de 1,14 a 1,46 GiB, el modelo cabe en telefonos de gama alta, Raspberry Pi con 4-8 GB de RAM o mini-PC, permitiendo un asistente conversacional totalmente offline.
- Procesamiento de documentos largos en el borde: la ventana de 128K tokens permite resumir contratos, informes o transcripciones extensas sin fragmentacion, en entornos donde no se puede enviar datos a la nube.
- Generacion de texto en ingles y chino para aplicaciones de traduccion o redaccion bilingue: el modelo cubre ambos idiomas de forma nativa, adecuado para herramientas de soporte a la localizacion.
- Prototipado rapido de chatbots: la licencia Apache-2.0 y el formato GGUF permiten integrar el modelo en demos con llama.cpp u Ollama en minutos, sin coste de licencia.
- Investigacion sobre alineacion y seguridad: la variante abliterated sirve como objeto de estudio para medir el efecto de la ablacion en las tasas de rechazo y en la calidad general, comparandola con el modelo base.
- Evaluacion de tecnicas de cuantizacion: los cuatro tiers con verificacion KL y same-top permiten a investigadores comparar el impacto de la fidelidad de cuantizacion en tareas concretas con una linea base reproducible.
- Filtrado y clasificacion de contenido en pipelines locales: su tamano reducido permite desplegar varias instancias en paralelo en una sola GPU de consumo para tareas de etiquetado o moderacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card unicamente reporta metricas internas del proceso de cuantizacion (divergencia KL macro y tasa de coincidencia top-1 frente a BF16 por tier), sin valores numericos concretos en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada: aproximadamente 1,5-2,5 GB para los pesos en los tiers de 1,14-1,46 GiB, mas el espacio para la cache KV, que crece con la longitud de contexto y puede superar los pesos en contextos cercanos a 128K tokens.
- GPU recomendadas: cualquier GPU con 4 GB o mas de VRAM; RTX 3060, RTX 4060, RTX 4090, A100 o H100 funcionan sin problema, aunque el modelo esta claramente sobredimensionado para estas ultimas.
- GPU de consumo: si, cabe en practicamente cualquier GPU de consumo de los ultimos diez anos, e incluso en GPUs integradas con memoria compartida suficiente.
- CPU: viable en CPU gracias a llama.cpp; se recomienda al menos 4 GB de RAM libre, con rendimiento aceptable en procesadores modernos de 8 nucleos.
- Opciones de despliegue: llama.cpp, Ollama (previa conversion o importacion del GGUF), servidores compatibles con endpoints; vLLM y TGI no soportan GGUF de forma nativa generalizada, por lo que requeririan el modelo base en safetensors.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| MiniCPM5-2B-abliterated-FIT-GGUF (este) | 2,52B | 128K | Apache-2.0 | GGUF | Cuatro tiers verificados, variante abliterated |
| openbmb/MiniCPM5-2B (base) | 2,52B | 128K | Apache-2.0 | safetensors | Modelo original sin ablacion ni cuantizacion FIT |
| Qwen2.5-1.5B-Instruct | 1,54B | 32K | Apache-2.0 | safetensors, GGUF | Alternativa de tamano similar con ecosistema amplio |
| Llama-3.2-1B-Instruct | 1,24B | 128K | Llama 3.2 Community | safetensors, GGUF | Menor numero de parametros, contexto comparable |

Los datos de rendimiento comparativo no estan disponibles en la informacion proporcionada; la comparacion se limita a parametros, contexto, licencia y formato.

## Limitaciones y advertencias

- La ablacion puede degradar capacidades generales y aumentar la probabilidad de respuestas inapropiadas o daninas; no se han publicado evaluaciones de calidad tras la ablacion.
- Riesgo de alucinacion inherente a un modelo de 2,5B parametros, especialmente en tareas de conocimiento factual y razonamiento complejo.
- Soporte limitado a ingles y chino; el rendimiento en castellano no esta documentado y probablemente sea deficiente.
- La ventana de 128K debe validarse en la practica: la calidad en contextos muy largos no esta verificada y el consumo de memoria de la cache KV crece de forma significativa.
- Aunque la licencia Apache-2.0 permite uso comercial, el caracter "uncensored" traslada al desplegador la responsabilidad sobre el filtrado y la moderacion del contenido generado.
- La cuantizacion introduce perdida de fidelidad; los tiers mas pequenos (1,14 GiB) pueden mostrar degradacion notable en tareas sensibles, aunque el autor reporta verificacion KL y same-top.
- La informacion sobre tool calling, agentes y otras capacidades avanzadas no esta disponible, por lo que no deben asumirse en produccion sin pruebas previas.
- El repositorio ocupa 15,3 GB, lo que implica descargar todos los tiers si se clona completo; conviene descargar solo el archivo necesario.

## Enlaces

- Hugging Face: https://huggingface.co/SC117/MiniCPM5-2B-abliterated-FIT-GGUF
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-2B
- README en chino: https://huggingface.co/SC117/MiniCPM5-2B-abliterated-FIT-GGUF/blob/main/README.zh-CN.md
- Repositorio FIT-GGUF: https://github.com/Scorp1o117/FIT-GGUF
- Banner del proyecto: https://huggingface.co/SC117/MiniCPM5-2B-abliterated-FIT-GGUF/resolve/main/assets/fit-gguf-banner.png

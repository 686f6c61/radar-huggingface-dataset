# Xylolabs/Sico-GUI-4B-GGUF

## Resumen

Sico-GUI-4B-GGUF es la distribucion cuantizada en formato GGUF del modelo multimodal Sico-GUI-4B desarrollado por Microsoft Sico. Se trata de un agente de interfaz grafica (GUI agent) especializado en Android que observa la pantalla del telefono mediante capturas y emite acciones estructuradas (tap, type, scroll, navigate, answer) para completar tareas de extremo a extremo. El modelo base se fine-tuneo a partir de Qwen3.5-4B a lo largo de siete rondas de un proceso de co-evolucion datos-modelo, una metodologia de bucle cerrado en la que las interacciones del modelo generan nuevos datos de entrenamiento que refinan la siguiente iteracion.

Esta publicacion concreta, obra de Xylolabs, ofrece los pesos convertidos y cuantizados con una tecnica que combina Full-Hessian Block-OBS e Intra-Block GPTQ, e incluye el proyector multimodal `mmproj-BF16.gguf` necesario para el procesamiento de imagenes. El paquete cubre un rango amplio de cuantizaciones, desde IQ2_M (1,58 GB) hasta Q8_0 (4,48 GB), lo que permite desplegar el modelo en hardware muy diverso, incluidos equipos de consumo.

La relevancia de esta ficha radica en que facilita el uso local de un agente GUI multimodal de 4.205.751.296 parametros con una ventana de contexto de 262.144 tokens, licencia MIT y metricas de degradacion por cuantizacion medidas contra una referencia BF16 en GPU completa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LM multimodal decoder-only (imagen + texto → texto) |
| Parametros totales | 4.205.751.296 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | IQ2_M, IQ3_XXS, IQ3_XS, Q3_K_M, IQ3_M, IQ4_XS, IQ4_NL, Q4_K_M, Q5_K_M, Q6_K, Q8_0 |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (incluye `mmproj-BF16.gguf` para vision) |
| Modelo base | microsoft/Sico-GUI-4B (fine-tune de Qwen/Qwen3.5-4B) |
| Metodo de cuantizacion | Full-Hessian Block-OBS + Intra-Block GPTQ (con imatrix) |
| Tamano del repo | 29,8 GB |
| Entradas | Tarea del usuario (texto), captura de pantalla actual, resumenes de pasos previos |
| Salidas | Bloque de razonamiento y resumen de paso, seguido de un bloque tool-call con accion JSON etiquetada en XML |
| Fecha de publicacion | 5 de diciembre de 2026 |

## Arquitectura y entrenamiento

El modelo base Sico-GUI-4B es un transformador decoder-only multimodal que procesa imagenes y texto para generar texto. Deriva de Qwen3.5-4B y fue entrenado por Microsoft Sico entre octubre y noviembre de 2026 mediante siete rondas de co-evolucion datos-modelo. Cada ronda acopla dos procesos: por un lado, un modelo mas fuerte explora tareas y produce trayectorias que se convierten en ejemplos de entrenamiento; por otro, esas trayectorias actualizan el State Machine Graph (SMG) de cada aplicacion, generando tareas de correccion y cobertura, asi como datos sinteticos de capacidad para la siguiente ronda. El computo total fue de 8 GPU NVIDIA H20 durante 3,4 dias repartidos entre las siete rondas.

La innovacion principal no reside en la arquitectura de atencion sino en el paradigma de entrenamiento: el modelo actua como agente sobre Android, recibe capturas de pantalla y resumenes de pasos previos, y emite un bloque de razonamiento seguido de una unica accion estructurada en JSON con etiquetas XML. Esta publicacion GGUF aplica una cuantizacion avanzada con metrica de divergencia KL frente a la referencia BF16 en GPU completa, lo que permite elegir el nivel de compresion segun el compromiso aceptable entre tamano y fidelidad.

## Capacidades

- Razonamiento multimodal sobre capturas de pantalla de Android: interpreta la UI, identifica elementos interactivos y planifica el siguiente paso.
- Emision de acciones GUI estructuradas: tap, type, scroll, navigate y answer, codificadas como JSON dentro de un bloque tool-call con etiquetas XML.
- Razonamiento multi-paso con memoria de contexto: recibe resumenes de pasos anteriores para mantener coherencia en tareas largas.
- Ventana de contexto de 262.144 tokens, adecuada para trayectorias extensas y multiples capturas acumuladas.
- Capacidad de agente autonomo: completa tareas de extremo a extremo en el dispositivo sin intervencion humana por paso.
- Soporte de tool calling mediante el esquema de accion JSON/XML descrito en la model card.
- Procesamiento de imagen y texto combinados (pipeline image-text-to-text) mediante el proyector `mmproj-BF16.gguf`.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- No se documenta modo thinking explicito ni soporte de audio.

## Casos de uso

- Automatizacion de pruebas de aplicaciones Android: el agente recorre flujos de la app emitiendo taps y scrolls reales, lo que permite generar pruebas de regresion end-to-end sin scripts manuales y con contexto suficiente para cubrir flujos largos.
- Asistente de accesibilidad en el telefono: interpreta la pantalla y ejecuta acciones en nombre de usuarios con dificultades motoras o visuales, traduciendo instrucciones en lenguaje natural a secuencias de toques y escritura.
- RPA movil para operaciones de negocio: automatiza tareas repetitivas como rellenar formularios, consultar estados de pedidos o navegar entre pantallas de apps corporativas, aprovechando la ventana de 262.144 tokens para mantener el historial de la sesion.
- Agente de soporte guiado por capturas: el usuario envia una captura del problema y el modelo propone y ejecuta los pasos de resolucion dentro de la app, con razonamiento visible en el bloque de resumen.
- Generacion de datos de entrenamiento para agentes GUI: al ser un modelo abierto con licencia MIT, puede desplegarse localmente para producir trayectorias etiquetadas que alimenten pipelines de entrenamiento propios.
- Despliegue en entornos con requisitos de privacidad: al ejecutarse en local con llama.cpp u Ollama, las capturas de pantalla y los datos del usuario no salen del dispositivo, lo que encaja en sectores regulados.
- Investigacion en co-evolucion datos-modelo: sirve como referencia reproducible para estudiar el efecto de la cuantizacion en un agente GUI, gracias a las metricas KL publicadas por nivel de compresion.

## Benchmarks y rendimiento

Evaluacion del modelo base en AndroidWorld (116 tareas), tasa de exito en porcentaje. Los resultados de Sico-GUI son la media de tres ejecuciones del checkpoint final; los de Base, la media de tres ejecuciones. La informacion proporcionada solo incluye parcialmente la tabla (la fila de 2B queda truncada y no se incluyen las de 4B y 9B).

| Modelo | Qwen3.5 (Base) | Sico-GUI | Delta |
|---|---:|---:|---:|
| Sico-GUI-0.8B | 12,4 | 29,0 | +16,7 |
| Sico-GUI-2B | 12,1 | 41,1 | no disponible (dato truncado) |
| Sico-GUI-4B | no disponible | no disponible | no disponible |
| Sico-GUI-9B | no disponible | no disponible | no disponible |

Metricas de fidelidad de cuantizacion frente a la referencia BF16 en GPU completa (KL en WikiText-2 y en chat, top-1 de acuerdo y acierto en Ans7):

| Cuantizacion | Tamano | WikiText-2 KL | top-1 | Chat KL | Held-out KL | top-1 | Ans7 |
|---|---:|---:|---:|---:|---:|---:|---:|
| IQ2_M | 1,58 GB | 0,323347 | 72,92% | 0,326866 | 0,302638 | 75,40% | 5/7 |
| IQ3_XXS | 1,90 GB | 0,147295 | 81,84% | 0,162959 | 0,136951 | 83,37% | 7/7 |
| IQ3_XS | 1,97 GB | 0,132618 | 82,78% | 0,146472 | 0,121225 | 84,30% | 6/7 |
| Q3_K_M | 2,07 GB | 0,102208 | 84,76% | 0,114052 | 0,097359 | 85,22% | 6/7 |
| IQ3_M | 2,26 GB | 0,082597 | 86,00% | 0,097127 | 0,075497 | 86,96% | 6/7 |
| IQ4_XS | 2,43 GB | 0,036981 | 90,90% | 0,047838 | 0,034470 | 91,13% | 6/7 |
| IQ4_NL | 2,71 GB | 0,031695 | 91,78% | 0,036927 | 0,026775 | 92,22% | 6/7 |
| Q4_K_M | 2,73 GB | 0,027114 | 92,21% | 0,032966 | 0,023646 | 92,85% | 6/7 |
| Q5_K_M | 3,28 GB | 0,007478 | 95,94% | 0,014745 | 0,006645 | 96,08% | 6/7 |
| Q6_K | 3,68 GB | 0,003774 | 97,18% | 0,006540 | 0,002962 | 97,12% | 6/7 |
| Q8_0 | 4,48 GB | 0,001720 | 98,13% | 0,004830 | 0,001417 | 98,23% | 6/7 |

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente el tamano del archivo GGUF mas el proyector `mmproj-BF16.gguf`. Orientativo: 1,58 GB (IQ2_M), 2,73 GB (Q4_K_M), 4,48 GB (Q8_0), a los que se suma el peso del proyector y el contexto KV cache.
- La ventana de 262.144 tokens implica una cache KV considerable si se usa contexto largo; para despliegues reales conviene limitar `n_ctx` al tamanio necesario.
- GPU de consumo: cabe holgadamente en tarjetas de 8 GB (RTX 3060, RTX 4060) con cuantizaciones Q4_K_M o superiores; con 6 GB es viable IQ3_M o IQ4_XS. En 4 GB solo caben las cuantizaciones IQ2/IQ3 mas agresivas.
- GPU profesionales: A100, H100 y H20 sin problema; tambien util para servir multiples instancias en una sola GPU grande.
- Opciones de despliegue: llama.cpp, Ollama y cualquier runtime compatible con GGUF que soporte el modelo base microsoft/Sico-GUI-4B y el proyector multimodal. vLLM y TGI no se mencionan en la informacion disponible para esta version GGUF.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---:|---|---|---|---|
| Sico-GUI-4B (este, GGUF) | 4,2B | 262.144 | Agente GUI Android multimodal | MIT | GGUF en HF |
| Sico-GUI-2B | no disponible | no disponible | Agente GUI Android multimodal | MIT | HF (familia) |
| Sico-GUI-9B | no disponible | no disponible | Agente GUI Android multimodal | MIT | HF (familia) |
| Sico-GUI-0.8B | no disponible | no disponible | Agente GUI Android multimodal | MIT | HF (familia) |

No se dispone en la informacion proporcionada de datos de modelos de otros desarrolladores (por ejemplo, agentes GUI moviles de la competencia) para una comparativa cruzada; por tanto, la comparacion se limita a la propia familia Sico-GUI.

## Limitaciones y advertencias

- Dominio restringido: el modelo esta especializado en GUI de Android; su rendimiento fuera de esa tarea (texto general, codigo, matematicas) no esta documentado y probablemente sea inferior al de su base Qwen3.5-4B.
- Riesgo de alucinacion de acciones: puede emitir taps o navegaciones sobre elementos inexistentes o mal identificados; en produccion conviene validar el JSON de accion y aplicar reintentos o supervision.
- Idiomas soportados no declarados en la model card; no se garantiza un comportamiento multilingue correcto.
- La cuantizacion introduce degradacion medible: IQ2_M cae a 72,92% de top-1 en WikiText-2 y 75,40% en held-out, frente a 98,13% y 98,23% de Q8_0. Para uso serio se recomienda Q4_K_M o superior.
- El tamano del repo (29,8 GB) incluye todas las cuantizaciones; descargar solo el archivo necesario.
- Licencia MIT permite uso comercial, pero el autor no ofrece garantias; verificar el cumplimiento de las politicas de las apps automatizadas (muchas prohiben la automatizacion en sus terminos de servicio).
- La evaluacion en AndroidWorld del modelo 4B no esta incluida en la informacion disponible, por lo que no se puede confirmar su tasa de exito absoluta.
- Fecha de publicacion futura respecto a la mayoria de runtimes actuales: es necesario un runtime que soporte explicitamente microsoft/Sico-GUI-4B.

## Enlaces

- Repositorio GGUF: https://huggingface.co/Xylolabs/Sico-GUI-4B-GGUF
- Modelo base: https://huggingface.co/microsoft/Sico-GUI-4B
- Modelo origen de la familia: https://huggingface.co/Qwen/Qwen3.5-4B
- Familia Sico-GUI en Hugging Face: https://huggingface.co/collections/microsoft/sico-gui-6b1266389a3bc20e7a9c1de4
- Sico-GUI-0.8B: https://huggingface.co/microsoft/Sico-GUI-0.8B
- Sico-GUI-2B: https://huggingface.co/microsoft/Sico-GUI-2B
- Sico-GUI-9B: https://huggingface.co/microsoft/Sico-GUI-9B
- Paper Sico-GUI: https://github.com/microsoft/Sico/blob/main/docs/papers/sico-gui.pdf
- Repositorio GitHub de Sico: https://github.com/microsoft/Sico
- Harness de entrenamiento: https://github.com/microsoft/Sico/tree/main/evolution/model-evolver/sico-gui
- Publicacion de Microsoft Research sobre evolucion agentica: https://www.microsoft.com/en-us/research/publication/agentic-evolution-from-self-improving-agents-to-co-evolving-human-ai-systems/
- AndroidWorld (benchmark): https://github.com/google-research/android_world

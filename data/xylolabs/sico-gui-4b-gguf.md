# Xylolabs/Sico-GUI-4B-GGUF

## Resumen

Sico-GUI-4B-GGUF es la version cuantizada en formato GGUF de Sico-GUI-4B, un agente multimodal de interfaz grafica para Android desarrollado por Microsoft Sico. El modelo observa la pantalla del telefono mediante capturas de imagen y ejecuta acciones estructuradas (tap, type, scroll, navigate, answer) para completar tareas de extremo a extremo. Esta publicacion, mantenida por Xylolabs, convierte los pesos originales a cuantizaciones compatibles con llama.cpp, incluyendo los ficheros de proyeccion multimodal `mmproj-BF16.gguf` y `mmproj-Q8_0.gguf`.

El modelo base cuenta con 4.205.751.296 parametros (aproximadamente 4B, de ahi 4.205.751.296 en metadatos del Hub) y una longitud de contexto de 262.144 tokens, lo que permite gestionar tareas GUI largas con historial de pasos previos. La arquitectura es un LM multimodal decoder-only (imagen + texto a texto) afinado a partir de Qwen3.5-4B mediante siete rondas de co-evolucion datos-modelo.

La relevancia actual radica en que ofrece un agente GUI local y cuantizado, ejecutable en GPUs de consumo (la cuantizacion Q8_0 cabe en 8 GB con 32K de contexto), con licencia MIT y bajo un esquema de entrenamiento iterativo donde las interacciones del modelo alimentan la siguiente ronda de datos. El repositorio acumula 23.587 descargas desde su creacion el 5 de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Multimodal decoder-only LM (imagen + texto a texto), base Qwen/Qwen3.5-4B |
| Parametros totales | 4.205.751.296 (aproximadamente 4B) |
| Parametros activos | No disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | IQ2_M, IQ3_XXS, IQ3_XS, Q3_K_M, IQ3_M, IQ4_XS, IQ4_NL, Q4_K_M, Q5_K_M, Q6_K, Q8_0; proyeccion multimodal en BF16 y Q8_0; cuantizacion con OBS/GPTQ e imatrix |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

Sico-GUI-4B es un modelo multimodal decoder-only que recibe como entrada la tarea del usuario en texto, la captura de pantalla actual y resumenes de los pasos previos, y produce un bloque de razonamiento, un resumen de paso y un bloque de llamada a herramienta con una accion JSON etiquetada en XML. El modelo base declarado es Qwen/Qwen3.5-4B, y el ajuste se realizo a partir de el.

El entrenamiento se llevo a cabo entre octubre y noviembre de 2026 sobre 8 GPUs NVIDIA H20 durante 3,4 dias en total repartidos en siete rondas de co-evolucion datos-modelo, un bucle cerrado en el que las interacciones del modelo generan los datos de la siguiente ronda y el modelo actualizado se refina con esos datos. El modelo se publico el 4 de diciembre de 2026. La version GGUF fue cuantizada con OBS/GPTQ e imatrix y evaluada frente a BF16 en WikiText-2, chat y texto reservado mediante divergencia KL y acuerdo top-1.

## Capacidades

- Agente GUI multimodal para Android: observa capturas de pantalla y emite acciones estructuradas (tap, type, scroll, navigate, answer).
- Llamada a herramientas (tool calling): salida con un bloque de llamada a herramienta que contiene una accion JSON etiquetada en XML.
- Razonamiento por pasos: genera un bloque de razonamiento y un resumen de paso antes de la accion.
- Gestion de tareas de extremo a extremo con historial de pasos previos.
- Contexto muy largo de 262.144 tokens para trazas de interaccion extensas.
- Procesamiento de imagen junto con texto (pipeline image-text-to-text).
- Capacidades conversacionales (tag `conversational`).
- Soporte de inferencia con llama.cpp, con `--jinja` para plantillas de chat y ficheros `mmproj` para la parte multimodal.
- No se dispone de informacion sobre soporte multilingue ni sobre capacidades de audio o vision general fuera del ambito GUI.

## Casos de uso

- Automatizacion de tareas en Android: el agente recibe una tarea en lenguaje natural y opera la aplicacion emitiendo taps, texto y desplazamientos; su contexto de 262.144 tokens le permite mantener trazas largas sin perder el hilo.
- Pruebas de regresion de interfaz movil: ejecutar flujos repetitivos de QA sobre aplicaciones Android y registrar las acciones emitidas como evidencia.
- Asistencia al usuario mediante agentes GUI locales: desplegar el modelo en un telefono o servidor cercano con una cuantizacion Q4_K_M o Q8_0 para completar tareas sin conexion.
- Rellenado de formularios y navegacion en apps empresariales: combinar captura de pantalla y tarea de texto para rellenar campos y navegar entre pantallas.
- Investigacion sobre co-evolucion datos-modelo: reproducir el bucle de siete rondas usando el modelo como agente base y recolectar interacciones para refinamiento.
- Prototipado de agentes de automatizacion en entornos de consumo: la cuantizacion Q8_0 cabe en 8 GB de VRAM con 32K de contexto, lo que permite experimentar en una GPU de gama media.
- Evaluacion comparativa de cuantizaciones GGUF: los ficheros publicados sirven como caso de estudio para medir la perdida de fidelidad por cuantizacion frente a BF16.

## Benchmarks y rendimiento

La model card publica metricas de fidelidad de cuantizacion frente a BF16, medidas en NVIDIA H200 con llama.cpp (`-ngl 99`) sobre WikiText-2, chat y texto reservado. No son benchmarks de tareas GUI (no hay MMLU, HumanEval, GSM8K ni metricas de exito en tareas Android en la informacion disponible).

| Cuantizacion | Tamano | KL WikiText-2 | top-1 | KL chat | KL reservado | top-1 |
|---|---:|---:|---:|---:|---:|---:|
| IQ2_M | 1,58 GB | 0,323347 | 72,92% | 0,326866 | 0,302638 | 75,40% |
| IQ3_XXS | 1,90 GB | 0,147295 | 81,84% | 0,162959 | 0,136951 | 83,37% |
| IQ3_XS | 1,97 GB | 0,132618 | 82,78% | 0,146472 | 0,121225 | 84,30% |
| Q3_K_M | 2,07 GB | 0,102208 | 84,76% | 0,114052 | 0,097359 | 85,22% |
| IQ3_M | 2,26 GB | 0,082597 | 86,00% | 0,097127 | 0,075497 | 86,96% |
| IQ4_XS | 2,43 GB | 0,036981 | 90,90% | 0,047838 | 0,034470 | 91,13% |
| IQ4_NL | 2,71 GB | 0,031695 | 91,78% | 0,036927 | 0,026775 | 92,22% |
| Q4_K_M | 2,73 GB | 0,027114 | 92,21% | 0,032966 | 0,023646 | 92,85% |
| Q5_K_M | 3,28 GB | 0,007478 | 95,94% | 0,014745 | 0,006645 | 96,08% |
| Q6_K | 3,68 GB | 0,003774 | 97,18% | 0,006540 | 0,002962 | 97,12% |
| Q8_0 | 4,48 GB | 0,001720 | 98,13% | 0,004830 | 0,001417 | 98,23% |

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos van desde 1,58 GB (IQ2_M) hasta 4,48 GB (Q8_0), a los que hay que sumar el fichero de proyeccion multimodal (BF16 o Q8_0), el contexto KV y el overhead de llama.cpp.
- Fits en GPU de consumo: segun la model card, Q8_0 cabe en una GPU de 8 GB con 32K de contexto. Las cuantizaciones Q4_K_M (2,73 GB) y Q5_K_M (3,28 GB) permiten contextos mayores en ese mismo perfil.
- GPUs recomendadas: NVIDIA H200 para las mediciones de referencia publicadas con `-ngl 99`; para produccion, cualquier GPU con al menos 8 GB para Q8_0, y GPUs de 6-8 GB con cuantizaciones Q4_K_M o inferiores.
- Opciones de despliegue: llama.cpp mediante `llama-server -hf Xylolabs/Sico-GUI-4B-GGUF:Q4_K_M --jinja`, con los ficheros `mmproj-BF16.gguf` o `mmproj-Q8_0.gguf` para la entrada de imagen. La tarjeta usa `endpoints_compatible`.
- Latencia y throughput: no disponibles en la informacion proporcionada.
- Tiempo de entrenamiento reportado para el modelo base: 3,4 dias en 8 x NVIDIA H20 (contexto para estimaciones de coste de fine-tuning).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Sico-GUI-4B-GGUF (este) | 4,2B | 262.144 | Agente GUI Android multimodal | MIT | GGUF en Hugging Face |
| Sico-GUI-9B | 9B | No disponible | Agente GUI Android multimodal | MIT (family Sico-GUI) | Hugging Face |
| Sico-GUI-2B | 2B | No disponible | Agente GUI Android multimodal | MIT (family Sico-GUI) | Hugging Face |
| Sico-GUI-0.8B | 0,8B | No disponible | Agente GUI Android multimodal | MIT (family Sico-GUI) | Hugging Face |

No se dispone en la informacion proporcionada de comparativas de rendimiento frente a otras familias de agentes GUI ni de metricas de exito en tareas Android para establecer una comparacion cuantitativa fuera de la propia familia Sico-GUI.

## Limitaciones y advertencias

- Ambito restringido a GUI de Android: la model card describe el modelo como agente para Android basado en capturas de pantalla; no se indica soporte para escritorio, web u otras plataformas.
- Riesgo de alucinacion: como modelo generativo de acciones, puede emitir coordenadas o acciones incorrectas; no se publican tasas de exito en tareas Android en la informacion disponible.
- Idiomas: no se detallan idiomas soportados, por lo que la cobertura multilingue no puede garantizarse.
- Perdida por cuantizacion: las cuantizaciones IQ2_M e IQ3_XS muestran una degradacion notable (72,92% y 82,78% de acuerdo top-1 en WikiText-2) frente a BF16; para tareas sensibles conviene Q5_K_M o superior.
- Licencia MIT: permisiva para uso comercial, con la obligacion de mantener el aviso de copyright y la licencia; los pesos derivan de microsoft/Sico-GUI-4B (tambien MIT).
- Contexto declarado de 262.144 tokens: el uso de contextos muy largos en GPUs de 8 GB reduce el margen de VRAM disponible, aunque la tarjeta afirma que Q8_0 cabe con 32K.
- Evaluacion: lasmetricas publicadas miden fidelidad de cuantizacion, no calidad de ejecucion de tareas GUI; falta validacion independiente en produccion.
- Fecha de publicacion reciente (diciembre de 2026) y estado del repositorio con 0 likes: ecosistema de herramientas y comunidad aun por consolidar.

## Enlaces

- Modelo GGUF: https://huggingface.co/Xylolabs/Sico-GUI-4B-GGUF
- Modelo base: https://huggingface.co/microsoft/Sico-GUI-4B
- Guia de ejecucion Model Zoo: https://modelzoo.xylolabs.com/m/sico-gui-4b-gguf/
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Paper Sico-GUI: https://github.com/microsoft/Sico/blob/main/docs/papers/sico-gui.pdf
- Repositorio Sico: https://github.com/microsoft/Sico
- Harness Sico-GUI: https://github.com/microsoft/Sico/tree/main/evolution/model-evolver/sico-gui
- Coleccion Sico-GUI: https://huggingface.co/collections/microsoft/sico-gui-6b1266389a3bc20e7a9c1de4
- Sico-GUI-0.8B: https://huggingface.co/microsoft/Sico-GUI-0.8B
- Sico-GUI-2B: https://huggingface.co/microsoft/Sico-GUI-2B
- Sico-GUI-9B: https://huggingface.co/microsoft/Sico-GUI-9B
- Qwen3.5-4B (base del modelo): https://huggingface.co/Qwen/Qwen3.5-4B
- Publicacion Microsoft Research: https://www.microsoft.com/en-us/research/publication/agentic-evolution-from-self-improving-agents-to-co-evolving-human-ai-systems/
- Repositorio de cuantizacion Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq

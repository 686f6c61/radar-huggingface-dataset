# Xylolabs/Sico-GUI-9B-GGUF

## Resumen
Sico-GUI-9B-GGUF es la version cuantizada en formato GGUF del modelo multimodal Sico-GUI-9B de Microsoft Sico, un agente de interfaz grafica (GUI agent) disenado para controlar dispositivos Android a partir de capturas de pantalla y texto. Reproducida por Xylolabs mediante cuantizacion OBS/GPTQ, la ficha pone a disposicion de llama.cpp una familia completa de cuantizaciones que van desde IQ2_M (3,52 GB) hasta Q8_0 (9,53 GB), acompanadas de los proyectores multimodales `mmproj-BF16.gguf` y `mmproj-Q8_0.gguf`.

El modelo original se obtiene por ajuste fino de Qwen3.5-9B a lo largo de siete rondas de "co-evolucion dato-modelo", una metodologia de Microsoft Sico en la que las interacciones del propio agente alimentan la siguiente iteracion del entrenamiento. Con 8.953.803.264 parametros (unos 9B), arquitectura transformer decoder-only multimodal (imagen + texto a texto) y una ventana de contexto de 262.144 tokens, Sico-GUI-9B emite un bloque de razonamiento y a continuacion una llamada a herramienta con una accion JSON etiquetada en XML (tap, type, scroll, navigate, answer).

Su relevancia actual radica en la combinacion de tres factores: una licencia MIT permisiva, la disponibilidad de cuantizaciones GGUF de calidad verificada frente a BF16 (con metricas de divergencia KL y acuerdo top-1 publicadas) y un tamano que permite ejecutar un agente GUI multimodal en una GPU de 16 GB. El repositorio acumula 23.496 descargas desde su creacion el 5 de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only multimodal (image + text -> text); base Qwen3.5-9B |
| Parametros totales | 8.953.803.264 (~9B) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | 262.144 tokens (modelo original) |
| Tipos de cuantizacion | IQ2_M, IQ3_XXS, IQ3_XS, Q3_K_M, IQ3_M, IQ4_XS, IQ4_NL, Q4_K_M, Q5_K_M, Q6_K, Q8_0; proyectores mmproj en BF16 y Q8_0 |
| Idiomas soportados | No disponibles en la informacion proporcionada |
| Licencia | MIT |
| Formato de pesos | GGUF (safetensors en el modelo base microsoft/Sico-GUI-9B) |

## Arquitectura y entrenamiento
Sico-GUI-9B es un modelo multimodal decoder-only que hereda la arquitectura de Qwen3.5-9B y aduce las capacidades de percepcion visual necesarias para interpretar capturas de pantalla de Android. El modelo recibe como entrada la tarea del usuario en texto, la captura de pantalla actual y resumenes de los pasos previos; como salida genera un bloque de razonamiento y resumen del paso, seguido de un bloque de llamada a herramienta con una accion JSON etiquetada en XML.

El entrenamiento se enmarca en la metodologia de co-evolucion dato-modelo de Microsoft Sico, que cierra el bucle entre interacciones reales del agente y la refinacion del modelo a traves de siete rondas iterativas. El entrenamiento se realizo entre octubre y noviembre de 2026 sobre 8 GPU NVIDIA H20 durante 4,5 dias agregados en esas siete rondas, y el modelo se publico el 4 de diciembre de 2026. La model card original no detalla el numero de tokens, la composicion del dataset ni si se emplearon tecnicas especificas de RLHF o DPO, por lo que esos datos figuran como no disponibles.

La version GGUF de Xylolabs se genero a partir del commit `39b3cf47132f` del modelo base con cuantizacion OBS/GPTQ e imatrix. Xylolabs publica una matriz de fidelidad frente a BF16 medida en NVIDIA H200 con llama.cpp (`-ngl 99`) sobre WikiText-2, conversacion y texto held-out, lo que permite elegir la cuantizacion en funcion del presupuesto de precision y memoria.

## Capacidades
- Percepcion visual de capturas de pantalla de Android y comprension de la tarea en lenguaje natural.
- Generacion de acciones GUI estructuradas mediante llamadas a herramienta con JSON etiquetado en XML: tap, type, scroll, navigate y answer.
- Razonamiento encadenado por pasos, con un bloque de razonamiento y resumen que precede a cada accion.
- Ejecucion end-to-end de tareas multistep sobre la interfaz del dispositivo, con retroalimentacion de los pasos previos en el contexto.
- Ventana de contexto de 262.144 tokens, util para tareas largas con muchas capturas y resumenes acumulados.
- Soporte de tool calling / function calling (la salida del modelo es precisamente un bloque de llamada a herramienta).
- Conversacion multiturno con rol de agente (tag `conversational`).
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso
- Automatizacion de QA de aplicaciones Android: el agente recorre una app real interpretando capturas y ejecutando acciones (tap, scroll, type) para validar flujos de registro, pago o navegacion antes de cada release.
- Pruebas de regresion end-to-end de interfaz: mediante llamadas a herramienta estandarizadas, los resultados se integran en pipelines de CI/CD para detectar cambios de layout o roturas de flujos.
- Asistencia al usuario por voz o texto: el sistema recibe una instruccion en lenguaje natural y Sico-GUI la traduce en la secuencia de toques y escrituras necesaria, util en apps de accesibilidad para personas con movilidad reducida.
- Robotic process automation (RPA) sobre apps sin API: en escenarios donde un servicio solo expone interfaz movil (por ejemplo, apps bancarias o de administracion), el modelo automatiza tareas repetitivas leyendo la pantalla y emitiendo la accion siguiente.
- Investigacion en agentes GUI: la combinacion de co-evolucion dato-modelo y cuantizaciones GGUF facilita experimentos sobre conjuntos de datos generados por el propio agente, evaluando la mejora iterativa en entorno controlado.
- Despliegue en movil o en el edge con privacidad: las cuantizaciones IQ3_XXS (4,14 GB) e IQ4_XS (5,22 GB) caben en dispositivos de gama alta con memoria unificada, permitiendo ejecutar el agente sin enviar capturas de pantalla a un servicio en la nube.
- Evaluacion de politicas de permisos y aceptacion de terminos en apps: el modelo puede rellenar formularios, marcar casillas o responder dialogos modales mediante acciones `tap` y `answer`, con la trazabilidad de un bloque JSON por paso.

## Benchmarks y rendimiento
La model card de la version GGUF no incluye benchmarks clasicos (MMLU, HumanEval, GSM8K). En su lugar publica metricas de fidelidad de cuantizacion frente a BF16 en H200 con llama.cpp (`-ngl 99`), midiendo divergencia KL (menor es mejor) y acuerdo top-1 (mayor es mejor):

| Cuantizacion | Tamano | WikiText-2 KL | top-1 | Chat KL | Held-out KL | top-1 |
|---|---:|---:|---:|---:|---:|---:|
| IQ2_M | 3,52 GB | 0,199712 | 80,67 % | 0,160298 | 0,186978 | 81,41 % |
| IQ3_XXS | 4,14 GB | 0,094352 | 86,21 % | 0,074334 | 0,089381 | 86,96 % |
| IQ3_XS | 4,25 GB | 0,091607 | 86,22 % | 0,071783 | 0,086133 | 87,30 % |
| Q3_K_M | 4,43 GB | 0,084603 | 86,71 % | 0,067749 | 0,078424 | 87,58 % |
| IQ3_M | 4,83 GB | 0,054202 | 89,22 % | 0,044486 | 0,050598 | 90,08 % |
| IQ4_XS | 5,22 GB | 0,027081 | 93,05 % | 0,019904 | 0,022109 | 93,36 % |
| IQ4_NL | 5,79 GB | 0,019130 | 93,99 % | 0,014631 | 0,017040 | 94,43 % |
| Q4_K_M | 5,79 GB | 0,017789 | 94,66 % | 0,012566 | 0,015337 | 94,88 % |
| Q5_K_M | 6,87 GB | 0,007015 | 96,81 % | 0,004523 | 0,004830 | 96,91 % |
| Q6_K | 7,78 GB | 0,003916 | 97,52 % | 0,002961 | 0,002382 | 97,69 % |
| Q8_0 | 9,53 GB | 0,002765 | 98,32 % | 0,001541 | 0,001251 | 98,23 % |

No se han publicado resultados de benchmarks de tarea (por ejemplo, tasas de exito en benchmarks de agentes GUI) en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: entre 3,52 GB (IQ2_M) y 9,53 GB (Q8_0) solo para pesos, mas el proyector multimodal `mmproj` (BF16 o Q8_0) y el espacio para la cache KV.
- La model card indica que Q8_0 cabe en una GPU de 16 GB con contexto de 32K; cuantizaciones menores como Q4_K_M (5,79 GB) o IQ4_XS (5,22 GB) dejan mas margen para contexto o para ejecucion mixta.
- GPU recomendadas: cualquier GPU consumer con 16 GB o mas (RTX 4080, RTX 4090, RTX 5080) para Q8_0 con 32K; GPUs de 8-12 GB para IQ4_XS o Q4_K_M con contexto reducido.
- Para el modelo base BF16 se requiere aproximadamente el doble de memoria de pesos, por lo que se recomienda H20, H100, H200 o A100 de 80 GB (las mediciones de fidelidad se realizaron en H200).
- Opciones de despliegue: llama.cpp (`llama-server -hf Xylolabs/Sico-GUI-9B-GGUF:Q4_K_M --jinja`), y, segun los tags del repo (`endpoints_compatible`), plataformas de inferencia compatibles con endpoints de Hugging Face; los proyectores `mmproj-*.gguf` son necesarios para la parte visual.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada (no se publican tiempos de token ni de paso de accion).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---:|---:|---|---|
| Xylolabs/Sico-GUI-9B-GGUF (este) | 8,95B | 262.144 (heredado del base) | MIT | GGUF en Hugging Face, llama.cpp |
| microsoft/Sico-GUI-9B (base BF16) | 9B | 262.144 | MIT | Pesos completos en Hugging Face |
| microsoft/Sico-GUI-4B | 4B | No disponible en la informacion proporcionada | MIT | En la coleccion microsoft/sico-gui |
| microsoft/Sico-GUI-2B | 2B | No disponible en la informacion proporcionada | MIT | En la coleccion microsoft/sico-gui |
| microsoft/Sico-GUI-0.8B | 0,8B | No disponible en la informacion proporcionada | MIT | En la coleccion microsoft/sico-gui |

No se dispone de comparativas con otros agentes GUI de otros proveedores en la informacion proporcionada. La familia Sico-GUI en cuatro tamanos permite elegir entre 0,8B y 9B segun el presupuesto de computo, compartiendo metodologia de entrenamiento y licencia MIT.

## Limitaciones y advertencias
- Dominio restringido a Android: el modelo esta disenado especificamente como agente GUI de Android, por lo que no debe esperarse generalizacion a escritorio, web u otros sistemas.
- Riesgo de alucinacion en la interpretacion de capturas: cualquier error de percepcion puede traducirse en una accion `tap` o `type` incorrecta; en produccion se recomienda validacion de la accion o confirmacion en los pasos criticos.
- Sesgos conocidos: no se informa de sesgos en la model card; hereda los del modelo base Qwen3.5-9B.
- Limitaciones de idioma: la informacion proporcionada no detalla los idiomas soportados.
- La cuantizacion introduce degradacion medible: en IQ2_M el acuerdo top-1 con BF16 baja a un 80,67 % en WikiText-2 y un 81,41 % en held-out, lo que puede afectar la fiabilidad de acciones que dependen de texto preciso en pantalla; se recomienda Q4_K_M o superior para producción.
- Dependencia del proyector `mmproj`: sin el `mmproj-*.gguf` adecuado no funciona la parte visual; la eleccion BF16 o Q8_0 afecta al uso de memoria y a la calidad.
- Licencia MIT: permisiva para uso comercial, sin restricciones conocidas, pero se recomienda revisar tambien la licencia del modelo base Qwen3.5-9B.
- El repo de 63,7 GB incluye todas las cuantizaciones; conviene descargar solo la variante necesaria.

## Enlaces
- Repositorio Hugging Face de esta version: https://huggingface.co/Xylolabs/Sico-GUI-9B-GGUF
- Modelo base: https://huggingface.co/microsoft/Sico-GUI-9B
- Coleccion Sico-GUI en Hugging Face: https://huggingface.co/collections/microsoft/sico-gui-6b1266389a3bc20e7a9c1de4
- Variantes de la familia: https://huggingface.co/microsoft/Sico-GUI-0.8B, https://huggingface.co/microsoft/Sico-GUI-2B, https://huggingface.co/microsoft/Sico-GUI-4B
- Paper Sico-GUI: https://github.com/microsoft/Sico/blob/main/docs/papers/sico-gui.pdf
- Repositorio GitHub del proyecto Sico: https://github.com/microsoft/Sico
- Harness de evaluacion: https://github.com/microsoft/Sico/tree/main/evolution/model-evolver/sico-gui
- Publicacion de Microsoft Research: https://www.microsoft.com/en-us/research/publication/agentic-evolution-from-self-improving-agents-to-co-evolving-human-ai-systems/
- Guia de ejecucion en Model Zoo de Xylolabs: https://modelzoo.xylolabs.com/m/sico-gui-9b-gguf/
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Repositorio de herramientas de cuantizacion de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- Modelo base citado en la card: https://huggingface.co/Qwen/Qwen3.5-9B

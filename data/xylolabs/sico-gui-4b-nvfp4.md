# Xylolabs/Sico-GUI-4B-NVFP4

## Resumen

Sico-GUI-4B-NVFP4 es la version cuantizada en NVFP4 (formato de punto flotante de 4 bits con escalas por bloque, orientado a GPUs NVIDIA Blackwell) del modelo multimodal Sico-GUI-4B de Microsoft Sico. El modelo original es un agente GUI para Android que observa la pantalla del telefono mediante capturas y ejecuta acciones estructuradas (tap, type, scroll, navigate, answer) para completar tareas de extremo a extremo. La cuantizacion la publica Xylolabs, usando el formato NVFP4 con pesos redondeados y escalas compartidas entre capas fusionadas en vLLM.

Con 4.000 millones de parametros y una ventana de contexto de 262.144 tokens, Sico-GUI-4B se entrenó mediante un bucle de coevolucion datos-modelo en siete rondas a partir de Qwen3.5-4B. La version NVFP4 reduce el repo a 3,95 GB de pesos, lo que permite desplegarla en una unica GPU NVIDIA DGX Spark con vLLM y el backend `modelopt_fp4`, manteniendo una divergencia KL media de 0,05072 frente al BF16 original.

La relevancia de esta ficha radica en que combina dos lineas de trabajo recientes: agentes GUI multimodales entrenados con datos generados por sus propias interacciones, y cuantizacion NVFP4 lista para servir en produccion con vLLM. Es un caso practico de cuantizacion de un modelo de vision-lenguaje para automatizacion de tareas en dispositivos moviles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LM decoder-only multimodal (imagen + texto -> texto), familia Qwen3.5 |
| Parametros totales | 4B (modelo base); pesos cuantizados de 3,95 GB |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | NVFP4 (W4A16: pesos 4 bits, activaciones 16 bits), redondeo de solo pesos; cuantizacion con modelopt |
| Idiomas soportados | no disponible |
| Licencia | MIT (misma que el checkpoint original de Microsoft) |
| Formato de pesos | safetensors (repo de 4,0 GB) |

## Arquitectura y entrenamiento

Sico-GUI-4B es un modelo de lenguaje decoder-only multimodal de la familia Qwen3.5, afinado por Microsoft Sico para tareas de agente GUI en Android. Recibe como entrada una tarea de usuario en texto, la captura de pantalla actual y resumenes de los pasos previos; produce un bloque de razonamiento y un resumen de paso seguidos de un bloque de llamada a herramienta con una accion JSON etiquetada en XML. El entrenamiento se realizo entre octubre y noviembre de 2026 sobre 8 NVIDIA H20 durante 3,4 dias en total repartidos en siete rondas de coevolucion datos-modelo, un bucle cerrado en el que las interacciones del modelo generan datos que refinan la siguiente iteracion.

La version NVFP4 de Xylolabs aplica cuantizacion de pesos en formato NVFP4 con el flujo de modelopt. Segun la model card, las capas que vLLM fusiona comparten una unica escala, y el archivo solo redondea los pesos (W4A16): las activaciones permanecen en BF16. Con activaciones tambien en 4 bits, la perplejidad en DGX Spark empeora de 16,3 y 20,5 a 17,3 y 21,7 en WikiText-2 y en el conjunto held-out, respectivamente. El 23 de diciembre de 2026 se reemplazo `model.safetensors` y se corrigio la configuracion, por lo que las descargas anteriores a esa fecha deben repetirse.

## Capacidades

- Generacion de acciones GUI estructuradas: tap, type, scroll, navigate y answer, emitidas como JSON etiquetado en XML dentro de un bloque de llamada a herramienta.
- Razonamiento multi-paso: produce un bloque de razonamiento y un resumen de paso antes de cada accion, lo que permite cadenas de decisiones sobre la pantalla.
- Comprension de capturas de pantalla (image-text-to-text) combinada con la instruccion textual del usuario.
- Soporte de tool calling / function calling mediante el esquema de acciones JSON del agente.
- Capacidades de agente: opera de extremo a extremo sobre Android observando el estado actual de la pantalla y el historial resumido.
- Ventana de contexto de 262.144 tokens, adecuada para historiales largos de pasos y capturas previas.
- Capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Automatizacion de pruebas de interfaz en Android: el modelo recibe la captura de la pantalla y la instruccion de la prueba, y emite las acciones tap/type/scroll necesarias para recorrer un flujo de la app; su contexto de 262.144 tokens permite mantener el historial completo de pasos sin truncar.
- Asistentes de accesibilidad: un agente que ejecuta tareas del usuario (rellenar formularios, navegar por menus, responder notificaciones) a partir de capturas de pantalla, util para personas con dificultades motoras.
- RPA movil en produccion: integrado en un pipeline que captura la pantalla, llama al modelo con vLLM y ejecuta la accion JSON devuelta mediante ADB o un framework de instrumentacion, reduciendo el mantenimiento de scripts fragiles basados en coordenadas fijas.
- Agentes autonomos de compra o reserva: el modelo encadena busqueda, seleccion de opciones y confirmacion en apps de comercio, con el bloque de razonamiento registrando la justificacion de cada paso para auditoria.
- Generacion de datos de entrenamiento para otros agentes GUI: las trayectorias producidas por el modelo (capturas, acciones, resumenes) pueden alimentar el siguiente ciclo de coevolucion datos-modelo descrito en el paper de Microsoft Sico.
- Despliegue en hardware de borde: con pesos NVFP4 de 3,95 GB y el backend `modelopt_fp4` de vLLM, el modelo cabe en una unica NVIDIA DGX Spark con `--gpu-memory-utilization 0.8`, lo que permite ejecutar el agente en local sin depender de la nube.
- Evaluacion comparativa de cuantizacion: el repo incluye metricas de divergencia KL y acuerdo top-1 frente a BF16, por lo que sirve como referencia para medir el impacto de NVFP4 en modelos de vision-lenguaje de 4B.

## Benchmarks y rendimiento

Metricas de fidelidad de la cuantizacion frente a BF16, sobre 80 ventanas de WikiText-2, 39 de chat y 40 held-out de 512 tokens, con las escalas que aplica vLLM:

| Cuantizacion | Tamano | WikiText-2 KL | Chat KL | Held-out KL | KL media | Top-1 | Respuestas |
|---|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs NVFP4 (W4A16) | 3,95 GB | 0,04162 | 0,06192 | 0,04861 | 0,05072 | 90,51% | 5/7 (BF16 5/7) |

Perplejidad servida en vLLM sobre NVIDIA DGX Spark:

| Configuracion | Redondeo | Perplejidad WikiText-2 | Perplejidad held-out |
|---|---|---:|---:|
| Xylolabs NVFP4 | solo pesos | 16,3 | 20,5 |
| BF16 | - | 15,7 | 20,1 |
| NVFP4 con activaciones 4 bits | pesos y activaciones | 17,3 | 21,7 |

No se han publicado resultados de benchmarks de tareas GUI (tasa de exito en Android) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos NVFP4 ocupan 3,95 GB; con activaciones BF16 y la ventana de 262.144 tokens, el consumo real depende de la longitud de contexto configurada. La model card usa `--max-model-len 32768`, lo que reduce la memoria de KV cache respecto al maximo.
- GPU recomendadas: NVIDIA DGX Spark (verificado en la model card con vLLM 0.35.0rc1.dev499); el formato NVFP4 esta orientado a GPUs NVIDIA Blackwell.
- GPU de consumo: no disponible; no hay datos sobre compatibilidad con RTX 4090 u otras GPU consumer.
- Opciones de despliegue: vLLM con `--quantization modelopt_fp4` (comando de la model card: `vllm serve Xylolabs/Sico-GUI-4B-NVFP4 --quantization modelopt_fp4 --max-model-len 32768 --gpu-memory-utilization 0.8`). No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Sico-GUI-4B-NVFP4 | 4B | 262.144 | NVFP4 W4A16 | MIT | Hugging Face, vLLM |
| microsoft/Sico-GUI-4B | 4B | 262.144 | BF16 | MIT | Hugging Face |
| microsoft/Sico-GUI-2B | 2B | no disponible | no disponible | MIT | Hugging Face |
| microsoft/Sico-GUI-9B | 9B | no disponible | no disponible | MIT | Hugging Face |

Los tres modelos de la familia Sico-GUI comparten la misma tarea (agente GUI Android) y licencia MIT; la version NVFP4 de 4B es la unica con pesos cuantizados publicados en esta ficha. No se dispone de datos de benchmarks comparativos entre ellos en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible; no se documentan sesgos en la informacion proporcionada.
- Riesgo de alucinacion: el modelo emite acciones JSON estructuradas; una accion incorrecta sobre la pantalla puede modificar estado real del dispositivo, por lo que conviene validar el esquema y limitar las acciones permitidas en produccion.
- Limitaciones de contexto o idioma: los idiomas soportados no estan documentados; el contexto maximo es de 262.144 tokens, pero el ejemplo de despliegue lo limita a 32.768.
- Restricciones de licencia: MIT, sin restricciones conocidas para uso comercial; coincide con la licencia del checkpoint original de Microsoft.
- Caveats para produccion: la cuantizacion NVFP4 solo redondea pesos; con activaciones tambien en 4 bits la perplejidad empeora (17,3 y 21,7 frente a 16,3 y 20,5). El archivo `model.safetensors` se reemplazo el 23 de diciembre de 2026 y la configuracion se corrigio; hay que descargar de nuevo si la copia es anterior. El despliegue verificado usa vLLM 0.35.0rc1.dev499 y una NVIDIA DGX Spark; la compatibilidad con otras GPU no esta documentada.
- El recuento de parametros del repo no esta verificado y no debe usarse para inferir tamano de pesos ni VRAM.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Sico-GUI-4B-NVFP4
- Modelo base: https://huggingface.co/microsoft/Sico-GUI-4B
- Coleccion Sico-GUI: https://huggingface.co/collections/microsoft/sico-gui-6b1266389a3bc20e7a9c1de4
- Sico-GUI-0.8B: https://huggingface.co/microsoft/Sico-GUI-0.8B
- Sico-GUI-2B: https://huggingface.co/microsoft/Sico-GUI-2B
- Sico-GUI-9B: https://huggingface.co/microsoft/Sico-GUI-9B
- Paper Sico-GUI: https://github.com/microsoft/Sico/blob/main/docs/papers/sico-gui.pdf
- Paper de posicionamiento: https://github.com/microsoft/Sico/blob/main/docs/papers/position-paper.pdf
- Repositorio Sico: https://github.com/microsoft/Sico
- Harness del agente: https://github.com/microsoft/Sico/tree/main/evolution/model-evolver/sico-gui
- Base Qwen3.5-4B: https://huggingface.co/Qwen/Qwen3.5-4B
- Repositorio de cuantizacion Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks detallados: https://huggingface.co/Xylolabs/Sico-GUI-4B-NVFP4/blob/main/BENCHMARKS.md
- Datos de precision por tamano: https://huggingface.co/Xylolabs/Sico-GUI-4B-NVFP4/blob/main/accuracy-by-size.csv

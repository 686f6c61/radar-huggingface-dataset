# Xylolabs/Sico-GUI-2B-NVFP4

## Resumen

Sico-GUI-2B-NVFP4 es la version cuantizada en NVFP4 (formato de 4 bits de NVIDIA) de Sico-GUI-2B, un agente multimodal para interfaz grafica de Android desarrollado por Microsoft dentro del proyecto Sico. El modelo observa la pantalla del telefono mediante capturas y emite acciones estructuradas (tap, type, scroll, navigate, answer) en un bloque de tool call con JSON etiquetado en XML, precedido de un bloque de razonamiento. Deriva de Qwen3.5-2B mediante ajuste fino sobre siete rondas de coevolucion datos-modelo, un enfoque iterativo en el que las interacciones del agente alimentan la siguiente ronda de entrenamiento.

La relevancia de esta variante concreta es practica: reduce el checkpoint a 2,46 GB y permite servir el modelo en una GPU de 8 GB con vLLM usando cuantizacion `modelopt_fp4`, algo impensable con el checkpoint BF16 de 2B parametros mas cache de contexto de 262.144 tokens. La cuantizacion es solo de pesos (W4A16), con un acuerdo top-1 del 88,38 % frente a BF16 y una divergencia KL media de 0,06009 sobre ventanas de 512 tokens. La licencia es MIT, igual que el checkpoint original de Microsoft, lo que facilita el uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only multimodal (image + text -> text), base Qwen3.5-2B |
| Parametros totales | 2B (segun la model card del checkpoint original) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 262.144 tokens (32.768 en el ejemplo de despliegue con vLLM) |
| Tipos de cuantizacion | NVFP4 (W4A16, pesos en 4 bits, activaciones en 16 bits) mediante modelopt |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (repo de 2,5 GB) |

## Arquitectura y entrenamiento

El modelo es un LM decoder-only multimodal que consume una tarea de usuario en texto, la captura de pantalla actual y resumenes de los pasos anteriores, y produce un bloque de razonamiento con resumen del paso seguido de un bloque de tool call con una accion JSON etiquetada en XML. No es un MoE: son 2B parametros densos con componente de vision. La model card del checkpoint original describe la arquitectura como "multimodal decoder-only LM (image + text -> text)".

Sico-GUI-2B se obtiene mediante ajuste fino de Qwen3.5-2B a lo largo de siete rondas de coevolucion datos-modelo, con entrenamiento ejecutado entre octubre y diciembre de 2026 sobre 8 x NVIDIA H20. La familia completa incluye variantes de 0,8B, 2B, 4B y 9B. Esta ficha corresponde a la cuantizacion realizada por Xylolabs, publicada el 21 de diciembre de 2026 y actualizada el 28 de diciembre con pesos revisados en los que las capas que vLLM fusiona comparten escala y sin escalas de activacion. El proceso de cuantizacion aplica escalas de peso para 4 bits manteniendo activaciones en BF16; segun el autor, con activaciones tambien en 4 bits la perplejidad empeora (23,9 y 31,8 frente a 22,7 y 28,9 en WikiText-2 y held-out).

## Capacidades

- Razonamiento visual e interpretacion de capturas de pantalla de Android.
- Emision de acciones estructuradas: tap, type, scroll, navigate y answer.
- Tool calling en formato JSON con etiquetas XML dentro de un bloque de tool call.
- Flujo multi-paso con memoria resumida de los pasos anteriores (summaries of previous steps).
- Bloque de razonamiento previo a la accion (modo thinking activable o desactivable).
- Respuesta a tareas de usuario de extremo a extremo, incluyendo preguntas factuales y aritmeticas cortas.
- Capacidad multilingue: no disponible en la informacion proporcionada.

## Casos de uso

- Automatizacion de tareas en Android: el agente recibe una instruccion en lenguaje natural y ejecuta tap, type, scroll y navigate sobre la interfaz nativa, completando tareas de varios pasos sin scripting manual.
- Testing de aplicaciones moviles: se pueden generar recorridos de interaccion automaticos dirigidos por capturas para detectar regresiones de UI, usando el checkpoint de 2,5 GB en GPUs pequenas dentro del pipeline de CI.
- Asistentes de accesibilidad: el modelo puede interpretar la pantalla actual y ejecutar acciones en nombre del usuario, aprovechando la ventana de contexto larga para mantener historial completo de la tarea.
- Gestion de formularios y pagos: con las acciones `type` y `navigate`, el modelo completa formularios y flujos jerarquicos, emitiendo la accion siguiente tras cada captura.
- Investigacion en agentes GUI: sirve como base de bajo coste para experimentar con el ciclo de coevolucion datos-modelo descrito por el proyecto Sico, reentrenando o evaluando sobre trazas propias.
- Despliegue en dispositivos o servidores modestos: con 2,5 GB de pesos y 0,4 GB de cache para 32K de contexto, el modelo cabe en una GPU de 8 GB o en un NVIDIA DGX Spark, lo que habilita agentes locales sin acceso a la nube.
- Extraccion de datos de pantallas: la combinacion de lectura visual y accion `answer` permite responder preguntas sobre el contenido del dispositivo de manera automatizada.

## Benchmarks y rendimiento

Metricas publicadas por el autor de la cuantizacion, comparando con BF16 sobre 80 ventanas de WikiText-2, 39 de chat y 40 held-out de 512 tokens, usando las escalas que vLLM aplica:

| Variante | Tamano | WikiText-2 KL | Chat KL | Held-out KL | Mean KL | Top-1 |
|---|---:|---:|---:|---:|---:|---:|
| Xylolabs NVFP4 (W4A16) | 2,46 GB | 0,04704 | 0,07098 | 0,06226 | 0,06009 | 88,38 % |

| Servido en vLLM | Redondeo | Perplejidad WikiText-2 | Perplejidad held-out |
|---|---|---|---:|---:|
| Xylolabs NVFP4, NVIDIA DGX Spark | solo pesos | 22,7 | 28,9 |
| BF16, NVIDIA DGX Spark | - | 22,0 | 28,0 |

Preguntas cortas sobre hechos y aritmetica (60 en total, DGX Spark, decodificacion greedy, thinking desactivado): NVFP4 acierta 52 y BF16 acierta 55. No hay benchmarks adicionales publicados en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 2,5 GB de pesos + 0,4 GB de cache para 32K de contexto + buffers de vLLM. El autor recomienda planificar una GPU de 8 GB.
- GPU recomendadas: NVIDIA DGX Spark (configuracion validada con vLLM 0.35.0rc1.dev1031); cualquier GPU NVIDIA con soporte NVFP4 (arquitecturas Blackwell) y 8 GB o mas.
- Cabe en GPU consumer: si, dentro de tarjetas NVIDIA compatibles con NVFP4 y con al menos 8 GB; en arquitecturas anteriores sin soporte NVFP4 se necesitaria otra cuantizacion.
- Opciones de despliegue: vLLM con `--quantization modelopt_fp4` (el autor ejecuta `vllm serve Xylolabs/Sico-GUI-2B-NVFP4 --quantization modelopt_fp4 --max-model-len 32768 --gpu-memory-utilization 0.8`). Otras opciones no disponibles en la informacion proporcionada.
- Latencia y throughput: no disponibles; no hay numeros publicados.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---:|---:|---|---|---|
| Xylolabs/Sico-GUI-2B-NVFP4 | 2B | 262.144 (32.768 en el ejemplo de vLLM) | MIT | Hugging Face, 195 descargas | Cuantizado NVFP4, 2,5 GB |
| microsoft/Sico-GUI-2B | 2B | 262.144 | MIT | Hugging Face | Checkpoint BF16 de referencia |
| microsoft/Sico-GUI-0.8B | 0,8B | no disponible | MIT | Hugging Face | Variante pequena de la misma familia |
| microsoft/Sico-GUI-4B | 4B | no disponible | MIT | Hugging Face | Variante mayor de la misma familia |

No se dispone de datos de rendimiento comparativo entre las variantes de la familia Sico-GUI en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos: no documentados en la informacion disponible; depende en ultima instancia del entrenamiento de Qwen3.5-2B y de los datos de interaccion del proyecto Sico.
- Alucinacion: el modelo puede emitir acciones mal dirigidas o respuestas incorrectas; en la prueba de 60 preguntas cortas acierta 52 frente a 55 de BF16, lo que indica una perdida pequena pero no nula al cuantizar.
- Contexto: aunque la ficha original declara 262.144 tokens, el ejemplo de despliegue limita a 32.768 y la cache de contexto escala con la ventana; con ventanas mayores aumenta el consumo de memoria.
- Idioma: no hay informacion sobre idiomas soportados; el bloque de razonamiento y las acciones pueden verse afectados en entornos no ingleses.
- Licencia: MIT, permisiva para uso comercial, pero conviene conservar los avisos del original de Microsoft.
- Cuantizacion W4A16 solo en pesos: activar cuantizacion tambien en activaciones degrada la perplejidad a 23,9 / 31,8 segun el autor.
- Compatibilidad: el checkpoint esta actualizado el 28 de diciembre de 2026 con escalas compartidas para capas fusionadas por vLLM; versiones anteriores a esa fecha pueden no cargar correctamente.
- Advertencia sobre parametros: el recuento de parametros de la ficha de Hugging Face esta marcado como no verificado; el dato de 2B procede de la model card del checkpoint original.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Sico-GUI-2B-NVFP4
- Modelo base: https://huggingface.co/microsoft/Sico-GUI-2B
- Coleccion Sico-GUI: https://huggingface.co/collections/microsoft/sico-gui-6b1266389a3bc20e7a9c1de4
- Sico-GUI-0.8B: https://huggingface.co/microsoft/Sico-GUI-0.8B
- Sico-GUI-4B: https://huggingface.co/microsoft/Sico-GUI-4B
- Sico-GUI-9B: https://huggingface.co/microsoft/Sico-GUI-9B
- Repositorio GitHub del proyecto Sico: https://github.com/microsoft/Sico
- Harness de Sico-GUI: https://github.com/microsoft/Sico/tree/main/evolution/model-evolver/sico-gui
- Paper de Sico-GUI: https://github.com/microsoft/Sico/blob/main/docs/papers/sico-gui.pdf
- Position paper de Sico: https://github.com/microsoft/Sico/blob/main/docs/papers/position-paper.pdf
- Guia de ejecucion Model Zoo: https://modelzoo.xylolabs.com/m/sico-gui-2b-nvfp4/
- vLLM: https://github.com/vllm-project/vllm
- Repositorio de herramientas Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq

# Xylolabs/Sico-GUI-4B-NVFP4

## Resumen

Sico-GUI-4B-NVFP4 es una cuantizacion NVFP4 (4 bits en pesos, W4A16) de microsoft/Sico-GUI-4B, un modelo multimodal de tipo decoder-only para agentes de interfaz grafica en Android desarrollado por Microsoft Sico. El modelo observa la pantalla del telefono mediante capturas y emite acciones estructuradas (tap, type, scroll, navigate, answer) para completar tareas de extremo a extremo. Esta variante, publicada por Xylolabs el 21 de diciembre de 2026, reduce el checkpoint BF16 original a 3,95 GB de pesos con el objetivo de abaratar el despliegue en inferencia.

El modelo base se fine-tuning desde Qwen3.5-4B a lo largo de siete rondas de co-evolucion dato-modelo, un bucle cerrado en el que las trayectorias del agente alimentan un grafo de maquinas de estados (SMG) por aplicacion que genera nuevas tareas de correccion y cobertura para la siguiente ronda. La familia Sico-GUI se publica en cuatro tamanos (0,8B, 2B, 4B y 9B); esta ficha cubre la variante de 4B cuantizada, con una longitud de contexto declarada de 262.144 tokens, licencia MIT y compatibilidad con el pipeline image-text-to-text de transformers.

Es relevante ahora porque permite ejecutar un agente GUI multimodal de 4B en hardware de consumo o en nodos compactos como NVIDIA DGX Spark con vLLM, manteniendo segun el autor una divergencia KL media de 0,05072 frente a BF16 y un 90,51 % de acuerdo top-1 sobre las ventanas evaluadas, ademas de 5/7 respuestas correctas, identico al checkpoint BF16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LM multimodal decoder-only (imagen + texto a texto), derivado de Qwen3.5-4B |
| Parametros totales | 4B (según el nombre del modelo; recuento sin verificar en la variante cuantizada) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 262.144 tokens en el modelo base; la receta de despliegue recomienda `--max-model-len 32768` |
| Tipos de cuantizacion | NVFP4 W4A16 (pesos en 4 bits con escalas de peso, activaciones aproximadas a 16 bits); tan solo se redondean los pesos |
| Idiomas soportados | no disponible |
| Licencia | MIT (coincide con el checkpoint original de Microsoft Sico-GUI-4B) |
| Formato de pesos | safetensors (libreria transformers, cuantizacion modelopt) |

## Arquitectura y entrenamiento

El modelo base Sico-GUI-4B es un LM multimodal decoder-only que recibe como entrada la tarea del usuario en texto, la captura de pantalla actual y resumenes de los pasos previos, y emite un bloque de razonamiento y resumen de paso seguido de un bloque de llamada a herramienta con una accion JSON etiquetada en XML. Parte de Qwen3.5-4B y se ha entrenado entre octubre y noviembre de 2026 sobre 8 GPU NVIDIA H20 durante 3,4 dias repartidos en siete rondas de co-evolucion dato-modelo: en cada ronda un modelo mas fuerte explora mas trayectorias, estas enriquecen el SMG de cada aplicacion y generan tareas de correccion y cobertura que alimentan la siguiente iteracion.

La variante NVFP4 es una cuantizacion de solo pesos: se redondean los pesos a 4 bits con escalas de peso aplicadas por vLLM, y el autor advierte que, si tambien se cuantizan las activaciones a 4 bits, la perplejidad empeora (17,3 y 21,7 frente a 16,3 y 20,5 en WikiText-2 y held-out respectivamente en DGX Spark). Las capas que vLLM fusiona comparten una sola escala. No se documenta en la informacion disponible el uso de RLHF o DPO en el entrenamiento del modelo base.

## Capacidades

- Agencia GUI multimodal sobre Android: observa capturas de pantalla y ejecuta acciones tap, type, scroll, navigate y answer.
- Razonamiento de varios pasos: emite un bloque de razonamiento y resumen de paso antes de la llamada a herramienta.
- Tool calling estructurado: las acciones se expresan como JSON dentro de un bloque de tool-call etiquetado en XML.
- Trabajo sobre estados previos: acepta resumenes de pasos anteriores para encadenar tareas largas.
- Contexto extenso: el modelo base declara 262.144 tokens, util para historiales de pasos amplios.
- Entrada de imagen y texto; no se documentan capacidades de audio ni de video.
- Capacidades multilingues: no disponible.
- Modo de razonamiento explicito: el formato de salida incluye un bloque de pensamiento; la model card no menciona etiquetas think.

## Casos de uso

- Automatizacion de tareas en dispositivos Android: el modelo recibe capturas y produce secuencias de acciones para completar flujos como configurar ajustes o rellenar formularios, aprovechando su entrenamiento especifico en el dominio GUI.
- Asistentes de accesibilidad: traduce instrucciones en lenguaje natural en trayectorias de navegacion sobre el telefono, con resumenes de paso que permiten auditar lo ejecutado.
- Testing de aplicaciones moviles: sirve como agente que recorre pantallas y valida flujos de UI de forma autonoma antes de un lanzamiento, con la ventaja de su ventana de 32768 tokens en la receta recomendada para conservar historial de pasos.
- Extraccion estructurada de informacion: la salida JSON en bloques etiquetados en XML facilita parsear acciones y resultados en pipelines posteriores.
- Despliegue en nodos compactos: con 3,95 GB de pesos, vLLM sobre una NVIDIA DGX Spark ejecuta el modelo con `--quantization modelopt_fp4`, adecuado para demos locales de agentes GUI.
- Investigacion en co-evolucion dato-modelo: el checkpoint permite reproducir el bucle SMG del proyecto Sico y generar trayectorias nuevas sobre apps concretas.
- Etiquetado o generacion de datos de interaccion: las trayectorias del agente pueden alimentar un modelo interno propio en un ciclo de mejora continua, segun el enfoque del proyecto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks tipo MMLU, HumanEval o GSM8K en la informacion disponible. El autor unicamente reporta metricas de fidelidad de cuantizacion frente a BF16.

| Metrica | Xylolabs NVFP4 (W4A16) | BF16 |
|---|---:|---:|
| Tamano | 3,95 GB | - |
| KL WikiText-2 (80 ventanas de 512 tokens) | 0,04162 | - |
| KL chat (39 ventanas) | 0,06192 | - |
| KL held-out (40 ventanas) | 0,04861 | - |
| KL media | 0,05072 | - |
| Acuerdo top-1 | 90,51 % | - |
| Respuestas correctas | 5/7 | 5/7 |
| Perplejidad WikiText-2 (DGX Spark, solo pesos) | 16,3 | 15,7 |
| Perplejidad held-out (DGX Spark, solo pesos) | 20,5 | 20,1 |
| Perplejidad WikiText-2 (NVFP4 con activaciones 4 bits) | 17,3 | - |
| Perplejidad held-out (NVFP4 con activaciones 4 bits) | 21,7 | - |

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos ocupan 3,95 GB en NVFP4; con cache KV y overhead del servidor se deberia reservar un margen adicional, aunque no se detalla un valor concreto en la informacion disponible.
- GPU recomendadas: NVIDIA DGX Spark (probado por el autor con vLLM 0.35.0rc1.dev499). El soporte de NVFP4 requiere aceleradores con esa capacidad; no se documentan pruebas en A100, H100 ni RTX 4090.
- GPU consumer: cabe teoricamente en tarjetas con 8 GB o mas por tamano de pesos, pero la cuantizacion NVFP4 limita la compatibilidad a hardware con soporte nativo; no hay datos publicados de ejecucion en RTX 4090.
- Despliegue: vLLM con `--quantization modelopt_fp4 --max-model-len 32768`. No se documentan recetas para llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. El entrenamiento del modelo base se realizo en 8 NVIDIA H20 durante 3,4 dias, dato relevante solo para reproduccion de entrenamiento.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---:|---:|---|---|---|
| Xylolabs/Sico-GUI-4B-NVFP4 | 4B | 262.144 (recomendado 32.768) | MIT | Hugging Face, 82 descargas, 0 likes | Cuantizacion NVFP4 de Sico-GUI-4B, 3,95 GB |
| microsoft/Sico-GUI-4B | 4B | 262.144 | MIT | Hugging Face | Checkpoint BF16 original, referencia de calidad |
| microsoft/Sico-GUI-2B | 2B | no disponible | MIT | Hugging Face | Variante mas ligera de la misma familia |
| microsoft/Sico-GUI-9B | 9B | no disponible | MIT | Hugging Face | Variante mayor de la misma familia |

No se dispone de comparativas con agentes GUI de otros fabricantes en la informacion proporcionada.

## Limitaciones y advertencias

- Ambito restringido a agentes GUI de Android; no se documentan capacidades generales de chat, codigo o matematicas mas alla de lo heredado de Qwen3.5-4B.
- La cuantizacion introduce degradacion medible: perplejidad de 16,3 frente a 15,7 en WikiText-2 y 20,5 frente a 20,1 en held-out en DGX Spark; usar activaciones en 4 bits empeora aun mas (17,3 y 21,7).
- Las metricas de calidad publicadas se basan en ventanas de 512 tokens (80 de WikiText-2, 39 de chat y 40 held-out) y 7 preguntas de evaluacion, una muestra pequena; no sustituyen una evaluacion propia en la tarea objetivo.
- El despliegue con NVFP4 depende de vLLM y del flag `modelopt_fp4`; no hay recetas alternativas documentadas y la compatibilidad con otras GPU no esta verificada.
- El modelo fue actualizado el 23 de diciembre de 2026 reemplazando pesos y configuracion; quien lo haya descargado antes debe revisar la version.
- No se publican datos de sesgos, idiomas soportados ni riesgos de alucinacion especificos para este checkpoint.
- La licencia MIT permite uso comercial, pero el agente actua sobre interfaces reales de dispositivos, por lo que la responsabilidad sobre las acciones ejecutadas recae en quien lo despliega.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Sico-GUI-4B-NVFP4
- Modelo base: https://huggingface.co/microsoft/Sico-GUI-4B
- Familia Sico-GUI en Hugging Face (coleccion): https://huggingface.co/collections/microsoft/sico-gui-6b1266389a3bc20e7a9c1de4
- Sico-GUI-0.8B: https://huggingface.co/microsoft/Sico-GUI-0.8B
- Sico-GUI-2B: https://huggingface.co/microsoft/Sico-GUI-2B
- Sico-GUI-9B: https://huggingface.co/microsoft/Sico-GUI-9B
- Modelo Qwen3.5-4B: https://huggingface.co/Qwen/Qwen3.5-4B
- Repositorio GitHub del proyecto Sico: https://github.com/microsoft/Sico
- Paper Sico-GUI: https://github.com/microsoft/Sico/blob/main/docs/papers/sico-gui.pdf
- Position paper del proyecto Sico: https://github.com/microsoft/Sico/blob/main/docs/papers/position-paper.pdf
- Codigo del harness Sico-GUI: https://github.com/microsoft/Sico/tree/main/evolution/model-evolver/sico-gui
- Repositorio de cuantizacion de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmark detallado: https://huggingface.co/Xylolabs/Sico-GUI-4B-NVFP4/blob/main/BENCHMARKS.md
- Datos por tamano: https://huggingface.co/Xylolabs/Sico-GUI-4B-NVFP4/blob/main/accuracy-by-size.csv

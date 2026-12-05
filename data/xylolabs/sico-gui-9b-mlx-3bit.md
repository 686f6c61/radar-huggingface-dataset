# Xylolabs/Sico-GUI-9B-MLX-3bit

## Resumen

Sico-GUI-9B-MLX-3bit es una cuantizacion en 3 bits del modelo multimodal microsoft/Sico-GUI-9B, publicada por Xylolabs en formato MLX para su ejecucion en hardware Apple Silicon. El modelo original, desarrollado por Microsoft Sico, es un agente GUI para Android que observa la pantalla del telefono mediante capturas y emite acciones estructuradas (tap, type, scroll, navigate, answer) para completar tareas de extremo a extremo. Esta version cuantizada reduce el peso del repositorio a 5,9 GB manteniendo el codificador visual en BF16.

El modelo base se construye sobre Qwen3.5-9B y se afina mediante un proceso de co-evolucion datos-modelo a lo largo de siete rondas, con un contexto de 262.144 tokens y licencia MIT. La relevancia de esta ficha radica en que permite ejecutar un agente GUI de 9B en equipos con memoria unificada moderada, algo impensable con los pesos en BF16, a costa de una degradacion medible en la divergencia KL respecto a la referencia.

La cuantizacion emplea una tecnica de dos pasadas con OBS y refit Gauss-Seidel, y el autor publica metricas de fidelidad frente al modelo BF16 de referencia en GPU completa, lo que permite evaluar con rigor el coste de comprimir a 3 bits.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only multimodal (imagen + texto a texto) |
| Parametros totales | 9.409.813.744 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | 3 bits (esta publicacion); el autor publica tambien 4, 6 y 8 bits |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors en formato MLX (libreria mlx) |

## Arquitectura y entrenamiento

El modelo base es un transformer decoder-only multimodal que procesa como entrada la tarea del usuario en texto, la captura de pantalla actual y resumenes de pasos previos, y genera un bloque de razonamiento, un resumen de paso y un bloque de llamada a herramienta con una accion JSON etiquetada en XML. Deriva de Qwen3.5-9B y se afino durante octubre y noviembre de 2026 con 8 GPU NVIDIA H20 durante 4,5 dias repartidos en siete rondas de co-evolucion datos-modelo. En cada ronda, un modelo mas fuerte explora trayectorias que enriquecen el grafo de maquina de estados (SMG) de cada aplicacion, generando nuevas tareas de correccion y cobertura y datos de capacidad sintetizados para la siguiente ronda.

La cuantizacion de esta publicacion concreta aplica 3 bits con un esquema de dos pasadas que combina OBS (Optimal Brain Surgeon) y refit Gauss-Seidel, manteniendo el codificador visual en BF16. El autor reporta metricas de fidelidad medidas contra la referencia BF16 en GPU completa, con un control de auto-KL de 0,000000.

## Capacidades

- Generacion de acciones GUI estructuradas sobre Android: tap, type, scroll, navigate y answer, emitidas como JSON etiquetado en XML.
- Razonamiento multimodal: interpreta capturas de pantalla junto con la tarea textual y el historial de pasos.
- Bloque de razonamiento explicito antes de cada accion, con resumen de paso.
- Soporte de tool calling mediante el bloque de llamada a herramienta con accion JSON.
- Ejecucion de tareas de multiples pasos de extremo a extremo en aplicaciones Android.
- Contexto largo de 262.144 tokens, adecuado para historiales extensos de interaccion.
- Capacidades multilingues: no disponible.

## Casos de uso

- Automatizacion de pruebas de aplicaciones Android: el modelo puede ejecutar flujos de usuario definidos en AndroidWorld o en suites propias, emitiendo taps y escrituras sobre capturas reales, lo que permite regresion funcional sin scripts fragiles.
- Asistentes de accesibilidad en movil: dado que observa la pantalla y actua en nombre del usuario, puede completar tareas repetitivas (rellenar formularios, navegar menus) para personas con dificultades motoras, con el contexto largo para mantener el hilo de la tarea.
- Agentes de operaciones en dispositivos de prueba: integrado en granjas de telefonos, el modelo puede encadenar tareas multi-paso (configurar ajustes, instalar apps, verificar estados) y reportar el resultado mediante el bloque answer.
- Extraccion de informacion desde interfaces: el modelo puede navegar una app hasta una pantalla concreta y responder preguntas sobre su contenido, combinando vision y razonamiento.
- Generacion de datos de entrenamiento para agentes GUI: al ejecutarse en local sobre Apple Silicon, sirve para explorar trayectorias y enriquecer grafos de estado sin depender de GPU en la nube.
- Prototipado en portatiles Mac: con 5,9 GB de pesos, un desarrollador puede validar prompts, formatos de accion y flujos de agente en su equipo antes de desplegar la version BF16 en produccion.
- Investigacion en co-evolucion datos-modelo: la version 3 bits permite iterar rapidamente sobre el bucle de recogida de trayectorias y refinamiento en hardware de sobremesa.

## Benchmarks y rendimiento

El autor publica metricas de fidelidad de la cuantizacion frente a la referencia BF16 en GPU completa. No se han publicado resultados de benchmarks de tarea (AndroidWorld) para esta version cuantizada en la informacion disponible; los datos de AndroidWorld corresponden al modelo base.

| Cuantizacion | Tamano | WikiText-2 KL | top-1 | Chat KL | Held-out KL | top-1 |
|---|---:|---:|---:|---:|---:|---:|
| 3 bits | 5,89 GB | 0,084763 | 86,85 % | 0,089093 | 0,080437 | 87,86 % |
| 4 bits | 6,57 GB | 0,027531 | 92,18 % | 0,026796 | 0,026708 | 92,83 % |
| 6 bits | 8,19 GB | 0,003467 | 97,21 % | 0,002962 | 0,003047 | 97,55 % |
| 8 bits | 10,43 GB | 0,001109 | 98,39 % | 0,001074 | 0,000842 | 98,60 % |

Rendimiento del modelo base en AndroidWorld (116 tareas, tasa de exito en %):

| Modelo | Qwen3.5 (base) | Sico-GUI | Delta |
|---|---:|---:|---:|
| Sico-GUI-0.8B | 12,4 | 29,0 | +16,7 |
| Sico-GUI-2B | 12,1 | 41,1 | +29,0 |
| Sico-GUI-4B | 37,4 | 54,3 | +17,0 |
| Sico-GUI-9B | 45,4 | 61,5 | +16,1 |

## Requisitos de hardware

- VRAM o memoria unificada estimada: unos 5,9 GB solo para los pesos en 3 bits; anade margen para el codificador visual en BF16, la cache KV y el runtime MLX.
- Hardware objetivo: Apple Silicon con memoria unificada (serie M). No esta pensado para GPU NVIDIA, ya que el formato es MLX.
- Cabe en equipos consumer Apple con 16 GB o mas de memoria unificada; con 8 GB el margen es muy ajustado dado el contexto largo.
- Despliegue: runtime MLX con soporte para microsoft/Sico-GUI-9B. Para el modelo base en GPU, el autor reporta vLLM 0.24.0 con Transformers 5.12.
- Latencia y throughput: no disponibles para esta version cuantizada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---:|---|---|---|---|
| Xylolabs/Sico-GUI-9B-MLX-3bit | 9,4B | 262.144 | MLX safetensors 3 bits | MIT | Esta ficha; fidelidad top-1 86,85 % frente a BF16 |
| microsoft/Sico-GUI-9B | 9B | 262.144 | BF16 | MIT | Referencia; 61,5 % en AndroidWorld |
| microsoft/Sico-GUI-4B | 4B | no disponible | BF16 | MIT | 54,3 % en AndroidWorld |
| Xylolabs/Sico-GUI-9B-MLX-4bit (misma familia) | 9,4B | 262.144 | MLX safetensors 4 bits | MIT | 6,57 GB, top-1 92,18 % |

## Limitaciones y advertencias

- La cuantizacion a 3 bits degrada la fidelidad de forma notable: la divergencia KL en WikiText-2 es de 0,0848 y la concordancia top-1 baja al 86,85 %, frente al 97,21 % del 6 bits. Para produccion conviene valorar 4 o 6 bits.
- No hay resultados de AndroidWorld publicados para esta version cuantizada; el 61,5 % corresponde al modelo BF16 y no es trasladable directamente.
- El modelo esta especializado en GUI Android; no es un modelo de proposito general y su uso fuera de ese dominio no esta respaldado por la evaluacion.
- Riesgo de alucinacion en la identificacion de elementos de pantalla y en la secuencia de acciones, con impacto directo en tareas reales sobre el dispositivo.
- Idiomas soportados no disponibles; no se puede garantizar el comportamiento en castellano.
- Restricciones de licencia: MIT permite uso comercial, pero se heredan las condiciones del modelo base microsoft/Sico-GUI-9B.
- Requiere un runtime MLX compatible con la arquitectura del modelo base; la disponibilidad de dicha version no esta confirmada en la informacion proporcionada.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion comunitaria independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Sico-GUI-9B-MLX-3bit
- Modelo base: https://huggingface.co/microsoft/Sico-GUI-9B
- Coleccion Sico-GUI: https://huggingface.co/collections/microsoft/sico-gui-6b1266389a3bc20e7a9c1de4
- Paper Sico-GUI: https://github.com/microsoft/Sico/blob/main/docs/papers/sico-gui.pdf
- Repositorio Sico: https://github.com/microsoft/Sico
- Harness de codigo: https://github.com/microsoft/Sico/tree/main/evolution/model-evolver/sico-gui
- Publicacion Microsoft Research: https://www.microsoft.com/en-us/research/publication/agentic-evolution-from-self-improving-agents-to-co-evolving-human-ai-systems/
- AndroidWorld: https://github.com/google-research/android_world
- Qwen3.5-9B: https://huggingface.co/Qwen/Qwen3.5-9B
- vLLM: https://github.com/vllm-project/vllm

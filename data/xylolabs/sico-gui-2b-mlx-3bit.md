# Xylolabs/Sico-GUI-2B-MLX-3bit

## Resumen

Sico-GUI-2B-MLX-3bit es una cuantizacion de 3 bits en formato MLX del modelo multimodal Sico-GUI-2B, desarrollado por Microsoft Sico y publicado originalmente el 4 de diciembre de 2026. La conversion la firma Xylolabs, que aplica un esquema de cuantizacion con encoder de vision en BF16 y un proceso de refit de dos pasadas basado en OBS (Optimal Brain Surgeon) y Gauss-Seidel. El resultado pesa 1,75 GB frente a los aproximadamente 4 GB del modelo en BF16, lo que permite ejecutarlo en equipos Apple Silicon con memoria unificada limitada.

El modelo original es un agente de interfaz grafica para Android: recibe la tarea del usuario en texto, la captura de pantalla actual y resumenes de pasos previos, y emite un bloque de razonamiento seguido de una llamada a herramienta con una accion JSON (tap, type, scroll, navigate, answer). Esta construido sobre Qwen3.5-2B y afinado a lo largo de siete rondas de co-evolucion datos-modelo, con un contexto de 262.144 tokens y licencia MIT.

La relevancia de esta version cuantizada radica en que hace viable desplegar localmente un agente GUI de 2B parametros en portatiles Apple, a costa de una perdida de fidelidad medible: la divergencia KL frente al BF16 es de 0,135 en WikiText-2 y el top-1 cae al 81,45 %, muy por debajo del 4 bits (88,77 %) o el 6 bits (95,31 %). Es, por tanto, una opcion de compromiso entre tamano y calidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only multimodal (imagen + texto a texto), derivado de Qwen3.5-2B |
| Parametros totales | 2.213.241.664 (2,2B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | 3 bits (esta version); el autor publica tambien 4, 6 y 8 bits |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (formato MLX) |

## Arquitectura y entrenamiento

El modelo base es un decoder-only multimodal que procesa capturas de pantalla junto con texto. La version cuantizada conserva el encoder de vision en BF16 y aplica cuantizacion de 3 bits al resto de pesos mediante un refit de dos pasadas con OBS y Gauss-Seidel, una tecnica de compresion post-entrenamiento que minimiza el error de reconstruccion capa a capa. Los pesos resultantes se empaquetan en safetensors para la libreria MLX.

El entrenamiento original de Sico-GUI-2B se realizo en siete rondas de co-evolucion datos-modelo sobre 8 GPU NVIDIA H20 durante 3,2 dias en total, con un ciclo cerrado en el que las trayectorias generadas por el modelo alimentan un grafo de maquina de estados (SMG) por aplicacion que genera nuevas tareas y datos de correccion. No se especifica en la informacion disponible el volumen de tokens ni la composicion exacta del dataset, ni si se empleo RLHF o DPO.

## Capacidades

- Razonamiento multimodal sobre capturas de pantalla de Android.
- Emision de acciones estructuradas en JSON etiquetado con XML: tap, type, scroll, navigate y answer.
- Tool calling / function calling mediante el bloque de accion estructurado.
- Razonamiento multi-paso con resumenes de pasos previos como contexto.
- Comprension de tareas en lenguaje natural y descomposicion en acciones.
- Generacion de un bloque de razonamiento y un resumen de paso antes de la accion.
- Ventana de contexto de 262.144 tokens, adecuada para historiales largos de interaccion.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Automatizacion de pruebas de aplicaciones Android: el modelo puede ejecutar flujos de UI de extremo a extremo emitiendo acciones sobre capturas, util para regresion en pipelines de CI sobre emuladores.
- Asistente de accesibilidad en movil: interpreta la pantalla y ejecuta acciones dictadas por el usuario (rellenar formularios, navegar menus) en dispositivos donde se prioriza el consumo de memoria.
- Agente GUI local en Apple Silicon: al pesar 1,75 GB, cabe en portatiles con memoria unificada de 8 GB o mas, permitiendo prototipado sin GPU dedicada.
- Investigacion en agentes GUI: sirve como referencia cuantizada para comparar el impacto de la precision numerica en la tasa de exito de tareas sobre AndroidWorld.
- Orquestacion de tareas repetitivas de movil: lectura de pantallas, pulsaciones y entradas de texto en flujos como configuracion de apps o gestion de notificaciones.
- Evaluacion de tecnicas de cuantizacion: el repositorio publica metricas KL y top-1 por nivel de bits, util para estudiar el compromiso tamano-calidad en modelos multimodales pequenos.

## Benchmarks y rendimiento

Metricas de fidelidad de la cuantizacion frente a la referencia BF16 en GPU completa (control de auto-KL 0,000000), publicadas por el autor:

| Cuantizacion | Tamano | WikiText-2 KL | Top-1 | Chat KL | Held-out KL | Top-1 | Ans7 |
|---|---:|---:|---:|---:|---:|---:|---:|
| 3 bits | 1,75 GB | 0,135475 | 81,45 % | 0,194375 | 0,135396 | 81,19 % | - |
| 4 bits | 1,88 GB | 0,044413 | 88,77 % | 0,064657 | 0,045332 | 89,16 % | - |
| 6 bits | 2,19 GB | 0,005921 | 95,31 % | 0,006376 | 0,006089 | 95,29 % | - |
| 8 bits | 2,66 GB | 0,001369 | 97,77 % | 0,001343 | 0,001313 | 97,94 % | - |

Tasa de exito (%) en AndroidWorld (116 tareas) del modelo base original, media de tres ejecuciones:

| Modelo | Qwen3.5 (base) | Sico-GUI | Delta |
|---|---:|---:|---:|
| Sico-GUI-0.8B | 12,4 | 29,0 | +16,7 |
| Sico-GUI-2B | 12,1 | 41,1 | +29,0 |
| Sico-GUI-4B | 37,4 | 54,3 | +17,0 |
| Sico-GUI-9B | 45,4 | 61,5 | +16,1 |

No se han publicado resultados de benchmarks de la version cuantizada a 3 bits sobre AndroidWorld en la informacion disponible; las cifras de AndroidWorld corresponden al modelo BF16 de referencia.

## Requisitos de hardware

- VRAM/memoria estimada: 1,75 GB de pesos; con overhead de runtime, en torno a 2,5-3 GB de memoria unificada.
- GPU recomendadas: Apple Silicon (M1, M2, M3, M4 y variantes Pro/Max) por el backend MLX; no es compatible con CUDA de forma nativa.
- Cabe en GPU de consumo: si, en cualquier Mac con 8 GB o mas de memoria unificada; no esta pensado para GPU NVIDIA.
- Opciones de despliegue: libreria MLX; el modelo base original reporta resultados con vLLM 0.24.0 y Transformers 5.12.1, pero esta version cuantizada esta orientada a MLX.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---:|---|---|---|
| Sico-GUI-2B-MLX-3bit | 2,2B | 262.144 | MLX safetensors 3 bits | MIT | Esta ficha; top-1 81,45 % frente a BF16 |
| Sico-GUI-2B (BF16) | 2B | 262.144 | safetensors | MIT | Referencia; 41,1 % en AndroidWorld |
| Sico-GUI-4B | 4B | no disponible | safetensors | MIT | 54,3 % en AndroidWorld, mayor coste de memoria |
| Sico-GUI-0.8B | 0,8B | no disponible | safetensors | MIT | 29,0 % en AndroidWorld, menor huella |

## Limitaciones y advertencias

- La cuantizacion a 3 bits degrada notablemente la fidelidad: top-1 del 81,45 % y KL de 0,135 frente al BF16, con riesgo de errores en acciones GUI que requieren precision.
- No hay resultados publicados de la version 3 bits sobre AndroidWorld; la tasa de exito real en tareas puede ser inferior al 41,1 % del modelo completo.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion en la interpretacion de pantallas y en la seleccion de acciones, especialmente con capturas ambiguas o poco legibles.
- Dependencia del backend MLX: no se ejecuta de forma nativa en GPU NVIDIA ni en entornos CUDA estandar.
- El modelo esta especializado en Android; su uso fuera de ese dominio (escritorio, web) no esta validado.
- Idiomas soportados no especificados; el rendimiento multilingue no esta garantizado.
- Licencia MIT permite uso comercial, pero conviene verificar los terminos del modelo base Qwen3.5-2B y de microsoft/Sico-GUI-2B.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: ecosistema de validacion practicamente inexistente.

## Enlaces

- Hugging Face (esta version): https://huggingface.co/Xylolabs/Sico-GUI-2B-MLX-3bit
- Modelo base: https://huggingface.co/microsoft/Sico-GUI-2B
- Coleccion Sico-GUI: https://huggingface.co/collections/microsoft/sico-gui-6b1266389a3bc20e7a9c1de4
- Paper Sico-GUI: https://github.com/microsoft/Sico/blob/main/docs/papers/sico-gui.pdf
- Repositorio GitHub Sico: https://github.com/microsoft/Sico
- Harness de codigo: https://github.com/microsoft/Sico/tree/main/evolution/model-evolver/sico-gui
- Publicacion Microsoft Research: https://www.microsoft.com/en-us/research/publication/agentic-evolution-from-self-improving-agents-to-co-evolving-human-ai-systems/
- AndroidWorld: https://github.com/google-research/android_world
- Qwen3.5-2B: https://huggingface.co/Qwen/Qwen3.5-2B
- vLLM: https://github.com/vllm-project/vllm

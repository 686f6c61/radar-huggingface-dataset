# Xylolabs/Sico-GUI-0.8B-Tenstorrent-Tensix

## Resumen

Sico-GUI-0.8B-Tenstorrent-Tensix es una versión cuantizada en formato block-floating-point (bfp4 y bfp8) del modelo multimodal microsoft/Sico-GUI-0.8B, un agente de interfaz gráfica para Android desarrollado por Microsoft Sico. La variante, publicada por Xylolabs, prepara tanto el codificador de visión como el modelo de lenguaje para ejecutarse directamente sobre la arquitectura Tensix de Tenstorrent Blackhole mediante los pesos bfp4/ y bfp8/ que incluye el repositorio.

El modelo base se deriva de Qwen3.5-0.8B y ha sido ajustado mediante siete rondas de coevolución datos-modelo; recibe como entrada una tarea en texto, una captura de pantalla y los resúmenes de los pasos previos, y emite un bloque de razonamiento, un resumen del paso y una llamada a herramienta con una acción JSON etiquetada en XML (tap, type, scroll, navigate, answer). Su ventana de contexto de 262.144 tokens permite mantener el historial completo de una interacción larga con el dispositivo.

Es relevante porque cubre dos huecos habituales: un agente de GUI extremadamente compacto (0,8B parámetros) con razonamiento estructurado, y una distribución lista para hardware no GPU de Tenstorrent, con métricas de paridad frente a la referencia en CPU. Su licencia MIT y su tamaño lo hacen candidato a despliegue embebido y a investigación sobre agentes móviles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LM multimodal decoder-only (imagen + texto -> texto), revisión Qwen3.5-0.8B |
| Parametros totales | 0,8B |
| Parametros activos | no disponible |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | BFP4 y BFP8 (block floating point para matriz de decoder y codificador de visión); embeddings, norms, convoluciones y cabeza de salida en BF16 |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (carpetas bfp4/ y bfp8/) |

## Arquitectura y entrenamiento

El modelo base es un transformer decoder-only multimodal con codificador de visión: acepta la tarea del usuario en texto, la captura de pantalla actual y resúmenes de pasos anteriores, y produce razonamiento, resumen del paso y una acción en JSON etiquetada en XML. Se inicializa desde Qwen/Qwen3.5-0.8B y se entrena entre septiembre y noviembre de 2026 sobre 8 × NVIDIA H20 durante 1,5 días repartidos en 7 rondas de un ciclo de coevolución datos-modelo (Data-Model Co-Evolution) donde un modelo más fuerte genera trayectorias que alimentan los grafos de máquina de estados por aplicación y los nuevos conjuntos de tareas.

La variante de Xylolabs añade cuantización GPTQ en formato block floating point sobre 150 matrices del modelo de lenguaje y 50 del codificador de visión, manteniendo BF16 en capas sensibles. El README declara métricas de recuperación frente a la referencia: para bfp4, PCC mínima de 0,991182 (LLM) y 0,990767 (visión) con L2 relativa media 0,11516 y 0,11586; para bfp8, PCC mínima de 0,999961 en ambos subsistemas y L2 relativa media 0,00765 y 0,00767.

## Capacidades

- Generacion de texto y razonamiento en un bloque explícito antes de la acción.
- Comprension de capturas de pantalla de Android (input image-text-to-text).
- Planificacion de acciones de GUI en pasos: tap, type, scroll, navigate y answer emitidos como JSON en etiquetas XML.
- Emision de un resumen de paso que sirve de memoria de trabajo para el siguiente turno.
- Llamada a herramienta estructurada (un tool-call por turno) compatible con agentes multi-paso.
- Ventana de 262.144 tokens para mantener historial extenso de pantallas y resúmenes.
- Despliegue directo en Tenstorrent Blackhole (p300c) mediante tensix-runner con kernels personalizados, con dos niveles de cuantizacion (bfp4 y bfp8).

## Casos de uso

- Automatizacion de pruebas end-to-end en Android: el modelo recibe la captura del emulador y ejecuta una tarea de varias pantallas, emitiendo un action JSON por paso, util para regresiones nocturnas de CI sin escritura manual de scripts.
- Agente de asistencia remota para usuarios: integrado en una app de soporte, interpreta la pantalla actual, redacta un resumen y propone la accion siguiente (abrir ajustes, escribir texto, navegar), con la ventana de 262K tokens como memoria completa de la sesion.
- Prototipos de automatizacion de tareas repetitivas en dispositivo: extraer datos de formularios, rellenar campos o responder mensajes con "answer" cuando el paso requiere texto al usuario.
- Investigacion en coevolucion datos-modelo: la familia Sico-GUI publica el harness y los grafos de estados, y los pesos bfp4/bfp8 permiten reproducir la paridad de capa en chips Tensix sin conexion a GPU.
- Evaluacion de agentes de GUI en entornos sin GPU: ejecutado sobre un TT-QuietBox 2, permite benchmark offline con decodificacion traced y medicion de energia por token.
- Fine-tuning ligero o rival de bajo coste: el mLM de 0,8B cabe en un solo chip y sirve como base para derivar variantes especificas de aplicacion (banca, mensajeria) con etiquetas de acción propias.

## Benchmarks y rendimiento

El README proporciona datos de rendimiento en hardware Tenstorrent Blackhole (TT-QuietBox 2), un único p300c a 180 W TDP, con decodificacion traced, max_seq=4224 y usuario único:

| Carpeta | Chips | pp512 (tok/s) | tg128 d0 (tok/s) | tg128 d4096 (tok/s) | tg512 sostenido (tok/s) | Potencia (W) | Energia (J/tok) | Paridad vs ref CPU |
|---|---:|---:|---:|---:|---:|---:|---:|---|
| bfp4/ | 1 | 5.778,84 | 222,36 | 217,20 | 253,15 | 46,8 | 0,185 | 32/32 greedy (min layer PCC 0,999976) |
| bfp8/ | 1 | 8.889,22 | 187,41 | 179,42 | 203,35 | 52,9 | 0,260 | 32/32 greedy (min layer PCC 0,999978) |

No se han publicado resultados de benchmarks de calidad como MMLU, HumanEval o GSM8K en la información disponible.

## Requisitos de hardware

- Ejecucion objetivo declarada: un chip Tenstorrent Blackhole p300c a 180 W TDP, en configuracion TT-QuietBox 2.
- Software: tensix-runner (fuente 2026-12-15) con tensix-kernels, invocacion tipo `tensix-runner run bfp4 --kernels --image screen.png --prompt "..."`.
- Tamaño del repositorio: 3,4 GB en conjunto (bfp4 y bfp8); no se detalla el tamaño por rama.
- VRAM estimada para inferencia en GPU: no disponible.
- GPU recomendadas: no disponibles.
- Cabe en GPU consumer: no disponible.
- Otros motores de despliegue (vLLM, llama.cpp, Ollama, TGI): no disponibles para esta variante Tensix; el README solo documenta tensix-runner.
- Throughput de referencia en p300c: 187–222 tok/s en decodificacion, 5.779–8.889 tok/s en prefill pp512 segun cuantizacion; 0,185–0,260 J/tok.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---:|---:|---|---|---|
| Sico-GUI-0.8B (base) | 0,8B | 262.144 | MIT | HF (microsoft/Sico-GUI-0.8B) | Pesos originales en BF16/estandar |
| Sico-GUI-0.8B-Tenstorrent-Tensix | 0,8B | 262.144 | MIT | HF (Xylolabs) | bfp4/bfp8 para Blackhole |
| Sico-GUI-2B | no disponible | no disponible | no disponible | HF (microsoft/Sico-GUI-2B) | Misma familia, mayor tamano |
| Sico-GUI-4B / 9B | no disponible | no disponible | no disponible | HF (microsoft/Sico-GUI-4B, -9B) | Misma familia, mayor tamano |

No se dispone en la informacion proporcionada de comparaciones con otros agentes de GUI de tamaño similar.

## Limitaciones y advertencias

- El modelo esta entrenado para GUI de Android; su uso fuera de ese dominio (web, escritorio) no esta validado.
- Emite una unica accion por turno; tareas complejas requieren bucle externo de agente.
- La cuantizacion BFP4 genera una perdida de fidelidad medible (Min Output PCC ~0,991 y L2 relativa media ~0,115) frente a la referencia; evaluar antes de usar en entornos criticos.
- No actualmente publicado en la informacion disponible: idiomas soportados ni restricciones de seguridad.
- Riesgo de alucinacion de elementos de interfaz y de acciones erroneas; el agente aplica acciones reales sobre el dispositivo, por lo que conviene confinamiento y confirmacion para acciones destructivas.
- El codigo de tensix-runner se referencia con fuente fechada 2026-12-15: verificar compatibilidad de versiones de kernel.
- Projecto comunitario independiente; no afiliado ni patrocinado por Tenstorrent Inc. Tenstorrent, Tensix, Blackhole y Wormhole son marcas de Tenstorrent Inc.
- No se detalla el tipo de licencia MIT sobre los pesos derivados: verificar la cadena de licencia respecto a Qwen/Qwen3.5-0.8B antes de redistribuir.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Sico-GUI-0.8B-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/microsoft/Sico-GUI-0.8B
- Documentacion de Sico-GUI: https://modelzoo.xylolabs.com/m/sico-gui-0.8b-tenstorrent-tensix/
- Repositorio tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Repositorio tensix-kernels: https://github.com/XylolabsInc/tensix-kernels
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Paper Sico-GUI: https://github.com/microsoft/Sico/blob/main/docs/papers/sico-gui.pdf
- Colección Sico-GUI: https://huggingface.co/collections/microsoft/sico-gui-6b1266389a3bc20e7a9c1de4
- Proyecto Sico (GitHub): https://github.com/microsoft/Sico
- Harness del modelo: https://github.com/microsoft/Sico/tree/main/evolution/model-evolver/sico-gui
- Publicación Microsoft Research: https://www.microsoft.com/en-us/research/publication/agentic-evolution-from-self-improving-agents-to-co-evolving-human-ai-systems/
- Qwen3.5-0.8B base: https://huggingface.co/Qwen/Qwen3.5-0.8B

# Xylolabs/Sico-GUI-4B-MLX-3bit

## Resumen

Sico-GUI-4B-MLX-3bit es una cuantizacion en 3 bits del modelo multimodal microsoft/Sico-GUI-4B, publicada por Xylolabs para su uso con la libreria MLX de Apple (mlx-lm y mlx-vlm). El modelo original, desarrollado por Microsoft Research dentro del proyecto Sico, es un agente de interfaz grafica (GUI agent) para Android que observa la pantalla del telefono mediante capturas y emite acciones estructuradas (tap, type, scroll, navigate, answer) para completar tareas de forma autonoma. Esta version reduce el peso del repositorio a 2,9 GB manteniendo el codificador visual en BF16.

La relevancia de esta ficha radica en que permite ejecutar localmente en hardware Apple Silicon un agente GUI de 4B parametros con una ventana de contexto de 262.144 tokens, algo poco habitual en modelos de esta categoria. La cuantizacion se ha realizado con el metodo OBS (Optimal Brain Surgeon) y se publica bajo licencia MIT, lo que facilita su integracion en prototipos y productos comerciales.

El modelo base se entreno sobre Qwen3.5-4B mediante siete rondas de co-evolucion datos-modelo, una metodologia en la que las trayectorias generadas por el agente alimentan la siguiente iteracion de datos de entrenamiento. Esta version cuantizada es una conversión de pesos, no un modelo nuevo: conserva las capacidades del original pero con la perdida de precision inherente a 3 bits.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only multimodal (imagen + texto a texto), base Qwen3.5-4B |
| Parametros totales | 4B (modelo base); recuento del repo sin verificar |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | 3 bits (esta version); existen variantes MLX de 4, 6 y 8 bits del mismo autor |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (MLX), codificador visual en BF16 |
| Tamano del repo | 2,9 GB |
| Libreria | mlx (mlx-lm, mlx-vlm) |
| Metodo de cuantizacion | OBS (Optimal Brain Surgeon) |
| Modelo base | microsoft/Sico-GUI-4B (commit 4761338ce00b) |
| Fecha de publicacion | 5 de diciembre de 2026 |

## Arquitectura y entrenamiento

El modelo original es un transformer decoder-only multimodal que procesa como entrada la tarea del usuario en texto, la captura de pantalla actual y resumenes de pasos previos, y genera un bloque de razonamiento, un resumen del paso y un bloque de llamada a herramienta con una accion JSON etiquetada en XML. Deriva de Qwen3.5-4B y se afino durante siete rondas de co-evolucion datos-modelo: en cada ronda un modelo mas fuerte explora trayectorias, estas enriquecen el grafo de maquina de estados (SMG) de cada aplicacion, y de ahi se sintetizan tareas de correccion y cobertura para la siguiente iteracion. El entrenamiento se realizo entre octubre y noviembre de 2026 con 8 GPU NVIDIA H20 durante 3,4 dias en total.

Esta version concreta es una cuantizacion post-entrenamiento a 3 bits realizada con OBS, que ajusta los pesos para minimizar la divergencia respecto al modelo en BF16. El codificador visual se mantiene en BF16 para preservar la calidad de la representacion de las capturas de pantalla, que es critica en un agente GUI. No se documentan innovaciones adicionales de decodificacion o atencion en la informacion disponible.

## Capacidades

- Comprension de capturas de pantalla de Android y razonamiento sobre el estado de la interfaz.
- Generacion de acciones estructuradas: tap, type, scroll, navigate y answer.
- Razonamiento multi-paso con resumen de pasos previos para mantener el hilo de la tarea.
- Tool calling mediante bloques JSON etiquetados en XML.
- Ejecucion autonoma de tareas de extremo a extremo en aplicaciones moviles.
- Ventana de contexto de 262.144 tokens, adecuada para historiales largos de interaccion.
- Capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Automatizacion de pruebas de aplicaciones Android: el modelo puede recorrer flujos de la app emitiendo taps y scrolls sobre capturas reales, sustituyendo scripts de UI fragiles por un agente que se adapta a cambios de layout.
- Asistencia a usuarios en movil: integrado en una capa de accesibilidad, puede ejecutar instrucciones en lenguaje natural ("configura el modo avion", "envia este mensaje") observando la pantalla en cada paso.
- RPA movil en entornos empresariales: automatizar tareas repetitivas en apps corporativas (registro de gastos, aprobacion de formularios) con un agente que razona sobre el estado de la UI en lugar de depender de coordenadas fijas.
- Generacion de datos de entrenamiento para agentes GUI: desplegado en bucle, sus trayectorias pueden alimentar el grafo de maquina de estados y servir para afinar modelos posteriores, siguiendo la metodologia del proyecto Sico.
- Evaluacion de accesibilidad: detectar pantallas donde la jerarquia visual o los controles resultan ambiguos para un agente, como senal de problemas de usabilidad.
- Prototipado local en Mac: gracias a la cuantizacion MLX de 3 bits, investigadores pueden experimentar con el agente en un portatil Apple Silicon sin GPU dedicada, antes de escalar a despliegues mayores.
- Investigacion en co-evolucion datos-modelo: usar el modelo como generador de trayectorias en un pipeline de mejora iterativa, ya que el paper documenta el bucle completo.

## Benchmarks y rendimiento

Resultados de fidelidad de la cuantizacion medidos por Xylolabs en NVIDIA H200 con mlx-lm frente a BF16:

| Variante | Tamano | WikiText-2 KL | Top-1 | Chat KL | Held-out KL | Top-1 |
|---|---:|---:|---:|---:|---:|---:|
| 3 bits (esta) | 2,93 GB | 0,114312 | 84,54 % | 0,137352 | 0,104636 | 85,06 % |
| 4 bits | 3,25 GB | 0,040179 | 90,58 % | 0,050589 | 0,036278 | 91,25 % |
| 6 bits | 4,08 GB | 0,004768 | 96,45 % | 0,005332 | 0,004465 | 96,33 % |
| 8 bits | 5,14 GB | 0,001266 | 98,14 % | 0,001242 | 0,001087 | 98,24 % |

Evaluacion del modelo base en AndroidWorld (116 tareas), tasa de exito en %:

| Modelo | Qwen3.5 (base) | Sico-GUI | Delta |
|---|---:|---:|---:|
| Sico-GUI-0.8B | 12,4 | 29,0 | +16,7 |

Los resultados de AndroidWorld para las variantes de 2B, 4B y 9B no estan disponibles en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada: el repo pesa 2,9 GB, por lo que la inferencia requiere aproximadamente 3-4 GB de memoria unificada o VRAM, mas el overhead de activaciones y contexto.
- Hardware objetivo: Apple Silicon (M1, M2, M3, M4 y superiores) mediante MLX; el modelo esta pensado para memoria unificada, no para GPU CUDA.
- Cabe en GPU de consumo: si, en cualquier Mac con al menos 8 GB de memoria unificada; en GPU NVIDIA consumer requeriria conversion a otro formato, no soportado directamente por esta publicacion.
- Despliegue: mlx-lm y mlx-vlm. Ejemplo: `mlx_lm.generate --model Xylolabs/Sico-GUI-4B-MLX-3bit --prompt "Hello"`.
- Latencia y throughput: no disponibles en la informacion proporcionada.
- Nota: los benchmarks de fidelidad se midieron en H200, pero eso no implica que el modelo se ejecute en CUDA; es una comparacion de precision, no de rendimiento.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Enfoque |
|---|---|---:|---|---|---|
| Sico-GUI-4B-MLX-3bit | 4B | 262.144 | MLX safetensors 3 bits | MIT | Agente GUI Android |
| Sico-GUI-4B (original) | 4B | 262.144 | safetensors BF16 | MIT | Agente GUI Android |
| Sico-GUI-2B | 2B | no disponible | safetensors | MIT | Agente GUI Android |
| Sico-GUI-9B | 9B | no disponible | safetensors | MIT | Agente GUI Android |

No se dispone de datos de benchmarks comparativos frente a otros agentes GUI de la competencia en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion a 3 bits degrada la fidelidad: la concordancia top-1 cae al 84,54 % en WikiText-2 frente al 98,14 % de la variante de 8 bits; para tareas que requieran precision alta conviene usar 4, 6 u 8 bits.
- El modelo esta especializado en Android; no se garantiza su comportamiento en otras plataformas moviles o de escritorio.
- Riesgo de alucinacion en la identificacion de elementos de la interfaz: una accion mal dirigida puede tener efectos irreversibles en el dispositivo.
- No hay informacion sobre sesgos, composicion del dataset ni cobertura idiomatica; se desconoce el rendimiento en idiomas distintos del ingles.
- Aunque la licencia es MIT, conviene revisar las condiciones del modelo base Qwen3.5-4B y del proyecto Sico antes de un despliegue comercial.
- El formato MLX limita el despliegue a hardware Apple; no es directamente compatible con vLLM, TGI o llama.cpp.
- Requiere supervision humana en produccion: un agente que emite taps y type sobre una pantalla real puede ejecutar acciones no deseadas si el contexto es ambiguo.
- El recuento de parametros del repo no esta verificado; no debe usarse para inferir VRAM.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Sico-GUI-4B-MLX-3bit
- Modelo base: https://huggingface.co/microsoft/Sico-GUI-4B
- Variante MLX 4 bits: https://huggingface.co/Xylolabs/Sico-GUI-4B-MLX-4bit
- Variante MLX 6 bits: https://huggingface.co/Xylolabs/Sico-GUI-4B-MLX-6bit
- Variante MLX 8 bits: https://huggingface.co/Xylolabs/Sico-GUI-4B-MLX-8bit
- Paper Sico-GUI: https://github.com/microsoft/Sico/blob/main/docs/papers/sico-gui.pdf
- Repositorio Sico: https://github.com/microsoft/Sico
- Harness de codigo: https://github.com/microsoft/Sico/tree/main/evolution/model-evolver/sico-gui
- Coleccion Sico-GUI en Hugging Face: https://huggingface.co/collections/microsoft/sico-gui-6b1266389a3bc20e7a9c1de4
- Publicacion Microsoft Research: https://www.microsoft.com/en-us/research/publication/agentic-evolution-from-self-improving-agents-to-co-evolving-human-ai-systems/
- AndroidWorld: https://github.com/google-research/android_world
- Modelo base Qwen3.5-4B: https://huggingface.co/Qwen/Qwen3.5-4B

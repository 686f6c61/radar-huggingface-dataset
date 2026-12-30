# Xylolabs/Sico-GUI-9B-MLX-8bit

## Resumen

Sico-GUI-9B-MLX-8bit es la version cuantizada a 8 bits en formato MLX del modelo multimodal Sico-GUI-9B de Microsoft, un agente GUI disenado especificamente para Android. El modelo observa la pantalla del telefono mediante capturas de pantalla y ejecuta acciones estructuradas (tap, type, scroll, navigate, answer) para completar tareas de usuario de extremo a extremo. Esta variante, publicada por Xylolabs, permite ejecutar el modelo en hardware Apple Silicon mediante las librerias mlx-lm y mlx-vlm, con el codificador de vision mantenido en BF16.

El modelo original deriva de Qwen3.5-9B y se ha afinado a lo largo de siete rondas de co-evolucion datos-modelo, una metodologia en la que las interacciones del modelo alimentan la siguiente iteracion de datos de entrenamiento. Con 9.000 millones de parametros y una ventana de contexto de 262.144 tokens, Sico-GUI-9B esta pensado para automatizacion de tareas en moviles, pruebas de interfaz y agentes conversacionales que operan sobre entornos Android.

La relevancia de esta version cuantizada radica en que reduce el peso del modelo a 10,43 GB manteniendo una divergencia KL media de 0,0003 frente al original en BF16 y un 99,19 % de acuerdo top-1, lo que la hace viable en equipos Apple con memoria unificada moderada para desarrollo, evaluacion y despliegue local de agentes GUI.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LM multimodal decoder-only (imagen + texto a texto), basado en Qwen3.5-9B y cuantizado con OBS para MLX |
| Parametros totales | 9B (segundo el modelo base; el recuento de parametros del repositorio no esta verificado) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | 8-bit MLX (tambien existen versiones de 3, 4 y 6 bits publicadas por el mismo autor) |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | MLX safetensors (codificador de vision en BF16) |

## Arquitectura y entrenamiento

El modelo base Sico-GUI-9B es un LM multimodal decoder-only que toma como entrada una tarea de usuario en texto, una captura de pantalla actual y resumenes de pasos previos, y produce un bloque de razonamiento y resumen del paso seguido de un bloque de llamada a herramienta con una accion JSON etiquetada en XML. Se entreno entre octubre y noviembre de 2026 sobre 8 GPU NVIDIA H20 durante 4,5 dias en total, repartidos en siete rondas, y se publico el 4 de diciembre de 2026.

El entrenamiento sigue el enfoque de co-evolucion datos-modelo del proyecto Sico: en cada ronda, un modelo mas fuerte explora trayectorias adicionales que enriquecen el grafo de maquina de estados (SMG) de cada aplicacion y generan mas tareas de entrenamiento, refinando el modelo para la siguiente iteracion. Esta variante MLX aplica cuantizacion de 8 bits con el metodo OBS de Xylolabs; segun la model card, se corrigieron los nombres de los tensores de vision en los shards 2 y 3 el 22 de diciembre de 2026, por lo que conviene descargar la version posterior a esa fecha.

## Capacidades

- Comprension de imagenes: analisis de capturas de pantalla de Android como entrada multimodal.
- Ejecucion de acciones GUI estructuradas: tap, type, scroll, navigate y answer mediante JSON en etiquetas XML.
- Razonamiento explicito por pasos: genera un bloque de razonamiento y un resumen del paso antes de cada accion.
- Gestion de contexto largo: hasta 262.144 tokens para mantener el historial de pasos y resumenes de interacciones previas.
- Flujo de trabajo agente de multiples pasos: apto para tareas que requieren secuencias de interacciones encadenadas.
- Capacidad conversacional (pipeline image-text-to-text).
- No se especifican capacidades de tool calling generico, audio ni otros modos fuera del dominio GUI.

## Casos de uso

- Automatizacion de pruebas de interfaz en Android: el modelo puede observa capturas de pantalla y emitir taps o desplazamientos para recorrer flujos de la aplicacion, sustituyendo scripts fragiles de UI testing.
- Agentes de asistencia en movil: ejecucion de tareas tipo "configura el Wi-Fi" o "envia un mensaje a X" a partir de la captura de pantalla actual, con el contexto de 262.000 tokens para conservar la historia de la sesion.
- Evaluacion de agentes GUI en local: investigadores pueden ejecutar el modelo en Apple Silicon con mlx-vlm para reproducir o comparar trayectorias sin depender de infraestructura en la nube.
- Generacion de trayectorias sinteticas de interaccion: el modelo puede producir secuencias de acciones anotadas que sirvan como datos de entrenamiento para otros agentes o para construir grafos de maquina de estados de aplicaciones.
- Prototipado de asistentes de accesibilidad: un agente que lee la pantalla y describe o ejecuta controles para usuarios con dificultades motrices, gracias a la combinacion de vision y salida estructurada.
- Integracion en pipelines de automatizacion de dispositivos virtuales: en entornos CI con emuladores Android, el modelo actua como controlador basado en vision que se conecta via el harness de codigo publicado por Microsoft.
- Analisis de capturas con decisiones: el bloque de razonamiento permite auditar por que un agente realizo una accion concreta, util en entornos de depuracion y cumplimiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La model card solo incluye metricas de fidelidad de la cuantizacion frente al original en BF16:

| Cuantizacion | Tamano | WikiText-2 KL | Chat KL | Held-out KL | Mean top-1 |
|---|---:|---:|---:|---:|---:|
| Xylolabs MLX 3-bit | 5,89 GB | 0,0848 | 0,0991 | 0,0812 | 87,45 % |
| Xylolabs MLX 4-bit | 6,57 GB | 0,0282 | 0,0361 | 0,0276 | 92,51 % |
| Xylolabs MLX 6-bit | 8,19 GB | 0,0043 | 0,0041 | 0,0035 | 97,10 % |
| **Xylolabs MLX 8-bit** | **10,43 GB** | **0,0003** | **0,0003** | **0,0002** | **99,19 %** |

Nota de la model card: la version de 3 bits interpreto erroneamente el interruptor de Wi-Fi en una captura de Android; las otras tres versiones lo leyeron correctamente.

## Requisitos de hardware

- Almacenamiento: 10,43 GB para los pesos en 8-bit MLX; el repositorio ocupa 10,4 GB.
- Memoria para inferencia: el peso de los tensores a 8 bits ronda los 10,4 GB; hay que anadir el codificador de vision en BF16 y las memorias KV para 262.144 tokens de contexto, por lo que el consumo real supera ampliamente ese tamano.
- Hardware objetivo: Apple Silicon (serie M), ya que la libreria es MLX; no es compatible con CUDA ni con llama.cpp/Ollama directamente.
- Equipos recomendados: Mac con memoria unificada de 16 GB o superior para prompt corto; 32 GB o mas si se necesita contexto largo o ejecucion estable.
- Opciones de despliegue: mlx-lm y mlx-vlm (segun la model card). No aplica vLLM, TGI ni llama.cpp para este formato.
- Latencia y throughput: no disponibles en la informacion proporcionada.
- En GPU de consumo NVIDIA: no disponible para este formato; habria que usar el modelo base en BF16 o una cuantizacion GGUF equivalente, que no aparece en la informacion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---:|---|---|---|
| Xylolabs/Sico-GUI-9B-MLX-8bit | 9B (base) | 262.144 | MLX safetensors 8-bit | MIT | Hugging Face, Apple Silicon |
| Xylolabs/Sico-GUI-9B-MLX-6bit | 9B (base) | 262.144 | MLX 6-bit, 8,19 GB | MIT | Hugging Face, Apple Silicon |
| Xylolabs/Sico-GUI-9B-MLX-4bit | 9B (base) | 262.144 | MLX 4-bit, 6,57 GB | MIT | Hugging Face, Apple Silicon |
| microsoft/Sico-GUI-9B | 9B | 262.144 | BF16 original | MIT | Hugging Face |
| Sico-GUI-0.8B / 2B / 4B | 0,8B-4B | No disponible | No disponible | MIT | Hugging Face |

Para modelos comparables fuera de la familia Sico-GUI no se dispone de datos en la informacion proporcionada; no se han publicado resultados de benchmarks que permitan una comparativa de rendimiento con otras alternativas.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion: la model card documenta al menos un caso de mala lectura visual (el interruptor de Wi-Fi en Android con la version de 3 bits), lo que indica sensibilidad a errores de interpretacion de capturas.
- Dominio restringido: el modelo esta especializado en GUI Android; su uso fuera de ese dominio (texto general, razonamiento matematico o codigo) no esta evaluado.
- Idiomas: no se han declarado idiomas soportados.
- Cuantizacion: la segunda ronda de descargas deberia ser posterior al 22 de diciembre de 2026 para incluir la correccion de los nombres de tensores de vision en los shards 2 y 3.
- Licencia MIT, sin restricciones para uso comercial, pero el autor advierte que los pesos se convierten y cuantizan desde microsoft/Sico-GUI-9B.
- El recuento de parametros del repositorio no esta verificado y no debe usarse para inferir el tamano ni la VRAM necesaria.
- No hay garantia de que las metricas KL reportadas capturen el comportamiento agentico completo; solo miden la fidelidad frente al original en BF16.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Sico-GUI-9B-MLX-8bit
- Modelo base: https://huggingface.co/microsoft/Sico-GUI-9B
- Modelo Qwen3.5-9B: https://huggingface.co/Qwen/Qwen3.5-9B
- Variante 3-bit: https://huggingface.co/Xylolabs/Sico-GUI-9B-MLX-3bit
- Variante 4-bit: https://huggingface.co/Xylolabs/Sico-GUI-9B-MLX-4bit
- Variante 6-bit: https://huggingface.co/Xylolabs/Sico-GUI-9B-MLX-6bit
- Guia de ejecucion (Model Zoo): https://modelzoo.xylolabs.com/m/sico-gui-9b-mlx-8bit/
- Repositorio mlx-vlm de Neywa-Labs: https://github.com/Neywa-Labs/mlx-vlm
- Repositorio Tensix BFP GPTQ de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- Paper Sico-GUI: https://github.com/microsoft/Sico/blob/main/docs/papers/sico-gui.pdf
- Repositorio Sico: https://github.com/microsoft/Sico
- Harness Sico-GUI: https://github.com/microsoft/Sico/tree/main/evolution/model-evolver/sico-gui
- Coleccion Sico-GUI en Hugging Face: https://huggingface.co/collections/microsoft/sico-gui-6b1266389a3bc20e7a9c1de4
- Publicacion Microsoft Research: https://www.microsoft.com/en-us/research/publication/agentic-evolution-from-self-improving-agents-to-co-evolving-human-ai-systems/
- Familia Sico-GUI-0.8B: https://huggingface.co/microsoft/Sico-GUI-0.8B
- Familia Sico-GUI-2B: https://huggingface.co/microsoft/Sico-GUI-2B
- Familia Sico-GUI-4B: https://huggingface.co/microsoft/Sico-GUI-4B

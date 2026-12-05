# VisualInference/Lumine2-EN-MLX-6bit

## Resumen

Lumine2-EN es un agente generalista para videojuegos desarrollado por LumineResearch: un modelo vision-lenguaje de 9.700 millones de parametros construido sobre Qwen3.5-9B que observa la pantalla y emite acciones de teclado y raton, razonando en ingles cuando la interfaz del juego esta en ingles. Esta publicacion concreta, de VisualInference, es una cuantizacion de 6 bits en formato MLX para Apple Silicon, pensada para ejecutarse en Macs con 16 GB de memoria unificada mediante la libreria mlx-vlm.

El modelo resuelve el problema de la interaccion autonoma con entornos graficos: en lugar de generar texto libre, produce secuencias estructuradas con marcadores especiales que codifican desplazamiento de raton, rueda y pulsaciones de teclas, ademas de bloques de pensamiento intermedios. Incorpora el esquema de memoria SASH (marcos recientes mas episodios de razonamiento) y prompts de sistema especificos por juego.

La relevancia de esta build es practica: reduce los pesos de 18,0 GiB en bf16 a 7,6 GiB, lo que permite inferencia local en hardware de consumo de Apple sin GPU dedicada, manteniendo el torre de vision en bf16 y cuantizando solo el modelo de lenguaje a 6 bits con tamano de grupo 64. No existe build de 4 bits por decision deliberada del autor, ya que las recetas uniformes de 4 bits alteraban respuestas correctas en las pruebas de humo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer vision-lenguaje (base Qwen3.5-9B) con torre de vision y cabecera MTP de una capa (excluida en esta build) |
| Parametros totales | 9.409.813.744 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 6 bits, tamano de grupo 64 (modelo de lenguaje); torre de vision en bf16 |
| Idiomas soportados | Ingles y chino |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors en formato MLX (mlx-vlm) |

## Arquitectura y entrenamiento

El modelo es un vision-lenguaje multimodal construido sobre la base Qwen3.5-9B, con una torre de vision que procesa fotogramas de pantalla y un modelo de lenguaje que genera tanto razonamiento intermedio como acciones. La salida se estructura mediante tokens especiales (`<|action_start|>`, `<|action_sep|>`, `<|action_end|>`, `<|thought_start|>` y sus cierres), que codifican desplazamiento de raton, rueda y teclas. El esquema de memoria SASH combina marcos recientes con episodios de razonamiento previos para mantener coherencia temporal a lo largo de la partida.

El modelo original incluye una cabecera MTP (multi-token prediction) de una capa que puede usarse como borrador especulativo. En esta build MLX se ha omitido deliberadamente: usada como drafter con `--draft-kind mtp` en un M4 Pro aceptaba el 60% de los borradores pero reducia la velocidad de decodificacion de 35,6 a 22,9 tok/s, por lo que su eliminacion es una optimizacion neta. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Generacion de acciones de juego: emite secuencias estructuradas de teclado, raton y rueda en el formato de marcadores especiales del modelo.
- Razonamiento intermedio: produce bloques de pensamiento antes de la accion mediante etiquetas think y marcadores `<|thought_start|>`.
- Memoria de episodios: integra el esquema SASH con marcos recientes y razonamientos previos para mantener contexto de partida.
- Comprension de imagenes: describe contenido visual, incluyendo texto en pantalla y formas geometricas (verificado en la prueba de humo).
- Generacion de codigo: produce funciones completas en Python (verificado con `merge_intervals`).
- Razonamiento matematico: resuelve problemas verbales paso a paso con notacion matematica.
- Capacidades multilingues: responde en ingles y chino, y traduce entre ellos (verificado con una frase sobre una biblioteca).
- Conversacion general: responde a preguntas de chat e imagen ordinarias, no solo a tareas de juego.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes multi-paso: si, orientado especificamente a control de entornos graficos.
- Capacidades de audio: no disponibles.

## Casos de uso

- Agentes de juego autonomos en local: el modelo observa fotogramas de pantalla y emite acciones de teclado y raton, adecuado para prototipar agentes que juegan en una Mac sin GPU dedicada gracias a sus 7,6 GiB de pesos.
- Investigacion en agentes visuales: sirve como banco de pruebas para estudiar razonamiento multi-paso sobre entornos graficos, con la ventaja de ejecutarse en hardware de consumo y facilitar la reproducibilidad.
- Automatizacion de pruebas de interfaz grafica: puede interpretar capturas de pantalla y generar secuencias de entrada para validar flujos de UI, aunque requiere supervision por su naturaleza de control real del sistema.
- Asistente multimodal de escritorio: responde preguntas sobre imagenes y texto en ingles y chino, util para tareas de descripcion visual o extraccion de informacion de capturas.
- Generacion de codigo asistida: produce funciones Python completas y puede integrarse en flujos de desarrollo local en Mac para tareas de autocompletado o generacion de utilidades.
- Tutoria matematica: resuelve problemas verbales mostrando el razonamiento paso a paso, apropiado para herramientas educativas que requieran explicaciones detalladas.
- Traduccion y asistencia bilingue ingles-chino: genera y traduce frases entre ambos idiomas, util en herramientas de soporte o documentacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. La model card unicamente reporta mediciones de la prueba de humo y de velocidad de decodificacion:

| Metrica | Valor |
|---|---|
| Pesos en disco | 7,6 GiB |
| Bits por peso | 6,79 |
| Mac minima | 16 GB |
| Velocidad de decodificacion | 35,6 tok/s (Mac mini M4 Pro, 48 GB, greedy) |
| Memoria pico (prueba de humo) | 8,7 GiB |
| Aceptacion de borradores MTP | 60% (con caida de velocidad a 22,9 tok/s) |

La perdida en datos reservados (held-out loss) frente al original y las comprobaciones de tareas estan pendientes de publicacion segun el autor.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 8,7 GiB de pico en la prueba de humo; Mac minima de 16 GB.
- GPU recomendadas: Apple Silicon (M-series) con memoria unificada; medido en Mac mini M4 Pro con 48 GB.
- Cabe en GPU de consumo: si, en Macs de 16 GB o mas; no aplica a GPUs NVIDIA por el formato MLX.
- Opciones de despliegue: mlx-vlm (libreria oficial de esta build); el servidor en tiempo real y el cliente Windows del repositorio original apuntan a CUDA y no cubren esta build.
- Latencia y throughput: 35,6 tok/s de decodificacion en M4 Pro con decodificacion greedy; entre 35,6 y 38,4 tok/s segun la prueba de humo.
- Alternativas de cuantizacion: existe una build de 5 bits (6,6 GiB, 41,3 tok/s, 7,7 GiB de pico) en el mismo espacio de nombres.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Lumine2-EN MLX 6bit (esta build) | 9,41 B | No disponible | MLX safetensors, 6 bits | Apache 2.0 | Hugging Face, 13 descargas |
| Lumine2-EN MLX 5bit | 9,41 B (aprox.) | No disponible | MLX safetensors, 5 bits | Apache 2.0 | Hugging Face |
| Lumine2-EN bf16 original | 9,7 B | No disponible | safetensors bf16 | Apache 2.0 | Hugging Face |

No se dispone de informacion sobre otros agentes de juego multimodales comparables en la documentacion proporcionada.

## Limitaciones y advertencias

- El modelo envia entrada real del sistema operativo cuando lo controla el cliente de LumineResearch: debe ejecutarse en una maquina dedicada y bajo supervision.
- Uso prohibido para hacer trampas en videojuegos en linea, segun indicacion explicita de los autores.
- El razonamiento se realiza en ingles; el soporte de otros idiomas se limita a ingles y chino.
- Riesgo de alucinacion en descripciones de imagenes y en razonamiento matematico no cuantificado en la informacion disponible.
- Las cuantizaciones de 4 bits (grupo 64 y 32) y la receta mixta 4/6 bits se descartaron por introducir errores en las respuestas de la prueba de humo; no se publicaron.
- Esta build no incluye la cabecera MTP, por lo que no puede usarse como drafter especulativo.
- El bucle de control del juego (servidor en tiempo real y cliente Windows) del repositorio original esta orientado a CUDA; esta build solo proporciona el modelo en Mac.
- No se han publicado datos de perdida en datos reservados ni de rendimiento en tareas frente al original.
- Sesgos conocidos: no documentados en la informacion proporcionada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/VisualInference/Lumine2-EN-MLX-6bit
- Modelo base original: https://huggingface.co/LumineResearch/Lumine2-EN
- Build de 5 bits: https://huggingface.co/VisualInference/Lumine2-EN-MLX-5bit
- Repositorio GitHub de Lumine2: https://github.com/LumineResearch/Lumine2
- Libreria mlx-vlm: https://github.com/Neywa-Labs/mlx-vlm
- Licencia del modelo base: https://huggingface.co/LumineResearch/Lumine2-EN/blob/main/README.md#license

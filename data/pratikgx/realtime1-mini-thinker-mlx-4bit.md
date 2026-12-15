# pratikgx/realtime1-mini-thinker-mlx-4bit

## Resumen

Realtime1-Mini-Thinker es un modelo de audio a texto desarrollado por Fish Audio, disenado como agente de voz que acepta audio en bruto y genera texto. Utiliza una arquitectura propia denominada `fish_omni`, con un componente MoE de 36.000 millones de parametros totales y 3.000 millones activos, y una torre de texto basada en Qwen3.5-35B-A3B. Soporta ingles y chino.

La ficha corresponde a un port comunitario no oficial a MLX en cuantizacion de 4 bits, creado por el usuario pratikgx para ejecutar el modelo en Apple Silicon. El port cuantiza los pesos del modelo de lenguaje a 4 bits (grupo 64, con routers y gates de expertos compartidos en 8 bits, lo que da una media real de unos 4,5 bits por peso) y mantiene el codificador de audio en bf16. Los pesos convertidos ocupan 19,5 GB y el codificador de audio 1,3 GB.

Es relevante porque Fish Audio no habia publicado builds oficiales en MLX ni GGUF, y este port permite inferencia local de un agente de voz de 36B en Macs con Apple Silicon, con tiempos de primer token de entre 153 ms y 437 ms segun la duracion del clip y una velocidad de generacion de unos 105 tokens por segundo en un M5 Pro de 64 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `fish_omni` (MoE con torre de texto basada en Qwen3.5-35B-A3B y codificador de audio causal) |
| Parametros totales | 36.000 millones (segun la model card del port) |
| Parametros activos | 3.000 millones |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits MLX (afina, grupo 64); routers y gates de expertos compartidos en 8 bits; codificador de audio en bf16 |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | Fish Audio Community License 1.1 |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

El modelo base emplea una arquitectura MoE propia de Fish Audio llamada `fish_omni`, con 36.000 millones de parametros totales y 3.000 millones activos por token. La torre de texto deriva de Qwen3.5-35B-A3B y se combina con un codificador de audio causal que procesa la entrada de audio. El port a MLX mantiene el codificador de audio en bf16 (1,3 GB en `audio_encoder.safetensors`) y cuantiza el modelo de lenguaje a 4 bits con `mlx_lm.convert`, dejando routers y gates de expertos compartidos en 8 bits. La cabeza de prediccion multi-token no se incluye en el port, por lo que no hay decodificacion especulativa.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. El modelo incluye un modo de razonamiento (thinking) activado por defecto, que puede desactivarse con la opcion `--think` del runner incluido en el repositorio.

## Capacidades

- Generacion de texto a partir de audio en bruto (audio-text-to-text), incluyendo transcripcion literal de clips de audio.
- Modo de razonamiento (thinking) activado por defecto, con etiquetas think en la salida cuando esta activo.
- Soporte de tool calling y function calling, validado por el autor del port en clips sinteticos.
- Capacidad de agente de voz en un solo turno: el modelo procesa el clip completo y genera la respuesta de texto.
- Capacidades multilingues limitadas a ingles y chino.
- No incluye deteccion de fin de turno; Fish Audio distribuye un detector separado (`fishaudio/realtime1-mini-atd`).
- No incluye vision, generacion de audio ni salida de audio: es un modelo de audio de entrada y texto de salida.

## Casos de uso

- Transcripcion de reuniones y notas de voz: el modelo transcribe clips de audio con precision literal; en las pruebas del port, un clip de 57 segundos se transcribio palabra por palabra en 2,5 segundos, lo que lo hace adecuado para pipelines de actas y resumenes posteriores.
- Agentes de voz para atencion al cliente: el modelo acepta audio en bruto y genera texto con soporte de tool calling, por lo que puede integrarse en flujos donde el usuario habla y el sistema consulta APIs o bases de datos antes de responder.
- Asistentes por voz en local para Mac: al ejecutarse en Apple Silicon con MLX y un pico de memoria de unos 22 GB, permite prototipar agentes de voz sin enviar audio a servicios en la nube, relevante para entornos con requisitos de privacidad.
- Automatizacion de tareas por voz en escritorio: con tool calling y modo thinking, el modelo puede interpretar una orden hablada y emitir llamadas a funciones para ejecutar acciones en el sistema.
- Evaluacion e investigacion de modelos de voz: el port sirve como banco de pruebas para estudiar el comportamiento de un MoE de 36B en tareas de audio a texto y comparar cuantizaciones (4 bits frente a 8 bits, con resultados publicados en el dataset de benchmarks del autor).
- Procesamiento de audio en lote con requisitos de baja latencia: con tiempos de primer token de 153 ms para clips de 8,4 segundos y 437 ms para clips de 57 segundos, es viable en escenarios interactivos donde la respuesta debe empezar casi de inmediato.
- Clasificacion y extraccion de informacion a partir de audio: el modelo puede responder preguntas sobre el contenido de un clip o extraer datos estructurados mediante tool calling.

## Benchmarks y rendimiento

El autor del port publica mediciones en un Mac mini M5 Pro de 64 GB con MLX 0.32.4 y mlx-lm 0.32.2, en cuantizacion de 4 bits, thinking desactivado, decodificacion greedy y medianas de 3 ejecuciones tras un calentamiento:

| Medida | Resultado |
|---|---|
| Tiempo hasta el primer token, clip de 8,4 s | 153 ms |
| Tiempo hasta el primer token, clip de 57 s | 437 ms |
| Tiempo hasta el primer token, clip de tool call de 3,5 s | 257 ms |
| Velocidad de generacion | unos 105 tok/s |
| Memoria pico (reportada por MLX) | unos 22 GB |
| Transcripcion de clip de 57 s | 2,5 s, palabra por palabra |
| Thinking activado (por defecto), inicio de respuesta | 1,32 s |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: unos 22 GB de pico en MLX con cuantizacion de 4 bits, segun las mediciones del autor en un M5 Pro de 64 GB.
- GPU recomendadas: Apple Silicon con al menos 32 GB de memoria unificada para margen; el autor midio en un Mac mini M5 Pro de 64 GB. No hay soporte CUDA en este port, que depende de MLX.
- Cabe en GPU de consumo: si, en Macs con Apple Silicon de gama alta (M-series Pro/Max/Ultra con 32 GB o mas). No es ejecutable en GPUs NVIDIA consumer con este port, al estar orientado a MLX.
- Opciones de despliegue: mlx-lm 0.32.2 con mlx 0.32.4, mediante el runner `run_audio.py` incluido en el repositorio. No hay builds GGUF ni soporte para vLLM, TGI, llama.cpp u Ollama en la informacion disponible.
- Latencia y throughput: 153-437 ms hasta el primer token segun la duracion del clip, unos 105 tok/s de generacion y 2,5 s para transcribir un clip de 57 s, medidos en un M5 Pro de 64 GB.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Realtime1-Mini-Thinker (port MLX 4-bit) | 36B totales / 3B activos | no disponible | audio a texto | Fish Audio Community License 1.1 | Hugging Face, solo MLX |
| fishaudio/realtime1-mini-thinker (base) | 36B totales / 3B activos | no disponible | audio a texto | Fish Audio Community License 1.1 | Hugging Face, runtime oficial de Fish Audio |
| fishaudio/realtime1-mini-atd | no disponible | no disponible | deteccion de fin de turno | no disponible | Hugging Face |

No se dispone de datos de benchmarks comparativos entre el port y el modelo base, ni de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Port no oficial: no esta hecho, patrocinado ni respaldado por Fish Audio, y no se ha verificado bit a bit contra la implementacion de referencia. La correccion se comprobo mediante precision de transcripcion y validez de llamadas a herramientas en unos pocos clips sinteticos limpios.
- El clip completo se codifica de una vez, a diferencia del stack de produccion en streaming de Fish Audio; no es adecuado para streaming en tiempo real sin adaptaciones.
- No detecta el fin de turno; requiere el detector separado `fishaudio/realtime1-mini-atd`.
- La cabeza de prediccion multi-token no esta incluida, por lo que no hay decodificacion especulativa en este port.
- Licencia restrictiva: uso de investigacion y no comercial permitido; uso comercial solo con ingresos anuales inferiores a 500.000 USD; ofrecer un servicio de inferencia alojado requiere una licencia separada de Fish Audio. Cualquier redistribucion debe conservar la licencia y el aviso.
- Solo soporta ingles y chino; no hay datos sobre el comportamiento en otros idiomas.
- Riesgo de alucinacion no cuantificado en la informacion disponible; al ser un modelo de audio a texto, los errores de transcripcion en audio ruidoso pueden propagarse a la respuesta.
- Dependencia de Apple Silicon y de versiones concretas de MLX y mlx-lm (0.32.4 y 0.32.2); no hay soporte CUDA ni GGUF en este port.
- El shim `fish_omni_shim.py` copia un modulo dentro de mlx-lm, lo que puede romperse con actualizaciones de la libreria.

## Enlaces

- Repositorio del port: https://huggingface.co/pratikgx/realtime1-mini-thinker-mlx-4bit
- Modelo base: https://huggingface.co/fishaudio/realtime1-mini-thinker
- Detector de fin de turno: https://huggingface.co/fishaudio/realtime1-mini-atd
- Dataset de benchmarks del autor: https://huggingface.co/datasets/pratikgx/fish-realtime1-mini-m5-pro-mac-mini-bench

# Youssofal/Qwen3.8-27B-MTPLX-Optimized-Speed-FP16

## Resumen

Qwen3.8-27B-MTPLX-Optimized-Speed-FP16 es un empaquetado cuantizado del modelo Qwen/Qwen3.8-27B preparado por el usuario Youssofal para ejecutarse en Macs con Apple Silicon (M1 y M2) mediante el runtime MTPLX. El modelo base, desarrollado por Qwen (Alibaba Cloud), es un transformer denso de 27.000 millones de parametros orientado a programacion, razonamiento y comprension de imagenes, con una ventana de contexto de 262.144 tokens y una cabeza de prediccion adicional (draft head) para decodificacion especulativa.

Este empaquetado aplica cuantizacion mixta: la mayor parte de los pesos se redondea a 4 bits en grupos de 32, mientras que las partes mas sensibles (tabla de palabras, capa de salida, 48 matrices de salida de la atencion lineal y los ultimos 8 bloques feed-forward) se mantienen a 8 bits, y las convoluciones, normas y el tower de vision (333 tensores) permanecen en FP16. El resultado ocupa 20,70 GB, lo que permite ejecutar el modelo en Macs de 32 GB (ajustado) y de 64 GB o mas con holgura, manteniendo una fidelidad alta frente al original en BF16 (KL media de 0,0220 en textos de codigo y 0,012 en textos mixtos, con un 96,0% de coincidencia en el token mas probable).

Su relevancia radica en que hace viable un modelo denso de 27B con vision y tool calling en hardware de consumo Apple sin necesidad de GPUs de centro de datos, aprovechando la decodificacion especulativa del draft head nativo del modelo para acelerar la generacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso con atencion lineal y cabeza de prediccion multi-token (draft head) para decodificacion especulativa; tower de vision incluido |
| Parametros totales | 27.000 millones (modelo base Qwen/Qwen3.8-27B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 262.144 tokens (planificado por MTPLX: 262.144 en 64 GB o mas, 8.192 en 32 GB) |
| Tipos de cuantizacion | 4 bits en grupos de 32 (mayoria), 8 bits en capas sensibles, FP16 en convoluciones, normas y vision tower; draft head a 4 bits en grupos de 64 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato MTPLX/MLX para Apple Silicon) |

## Arquitectura y entrenamiento

El modelo base Qwen3.8-27B es un transformer denso de 27.000 millones de parametros en el que todos los parametros participan en cada token, lo que lo hace mas lento que un modelo Mixture-of-Experts de tamano equivalente. Incorpora atencion lineal en parte de sus capas y una cabeza de borrador (draft head) propia, con la que MTPLX genera hasta tres tokens especulativos por paso; cada token borrador se verifica con el modelo completo mediante la regla de rechazo exacta, de modo que la distribucion de salida del modelo no se altera. El modelo base se distribuye con tower de vision y soporte de entrada image-text-to-text.

La cuantizacion de este empaquetado se aplica de forma selectiva: los pesos se redondean a 4 bits en bloques de 32 elementos, con excepcion de la tabla de palabras, la capa de salida, las 48 matrices de salida de la atencion lineal y los ultimos 8 bloques feed-forward, que se conservan a 8 bits. Las convoluciones, las capas de normalizacion y los 333 tensores del tower de vision permanecen en FP16. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO en la informacion proporcionada.

## Capacidades

- Generacion de texto y conversacion multi-turno.
- Razonamiento y resolucion de problemas, con niveles de esfuerzo de razonamiento configurables (low, medium, xhigh).
- Generacion y edicion de codigo, con soporte de escritura de archivos completos y modificaciones puntuales.
- Comprension de imagenes (pipeline image-text-to-text, tower de vision incluido).
- Tool calling / function calling, con edicion de codigo como llamada a herramienta.
- Uso como agente en entornos de programacion asistida: integracion documentada con Claude Code, Codex, OpenCode, pi y hermes.
- Decodificacion especulativa con hasta tres tokens borrador verificados por el modelo completo.
- El modelo base tiene una ventana de contexto de 262.144 tokens; el limite efectivo depende de la memoria disponible en el Mac.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Asistente de programacion local en MacBook Pro: el modelo soporta tool calling y edicion de archivos como llamada a herramienta, integrándose en flujos tipo Claude Code o Codex sin salida a la nube y con contexto de hasta 262.144 tokens en equipos de 64 GB o mas.
- Refactorizacion de archivos grandes: con una ventana de 262.144 tokens puede recibir un fichero de cientos de lineas y devolverlo con cambios puntuales en una sola pasada; el autor reporta velocidades de hasta 122 tokens por segundo en tareas de reescritura en su gemelo BF16.
- Generacion de codigo nuevo en entornos de desarrollo: adecuado para autocompletado de funciones o modulos completos en pipelines locales, con la ventaja de privacidad total al ejecutarse en la maquina del desarrollador.
- Agentes multi-paso: la combinacion de tool calling, contexto largo y esfuerzo de razonamiento configurable permite cadenas de llamadas a herramientas en tareas de depuracion o analisis de repositorios.
- Analisis de imagenes y capturas: el tower de vision permite describir pantallas, diagramas o capturas de error junto con preguntas tecnicas, en el flujo image-text-to-text.
- Chat tecnico de larga duracion: sesiones de conversacion extensas con hasta 262.144 tokens de historial en equipos de 64 GB, o de 8.192 tokens en equipos de 32 GB.
- Servidor local compatible con API OpenAI y Anthropic: con `mtplx serve` el modelo expone ambas APIs en `127.0.0.1:8000`, lo que permite conectar cualquier cliente compatible sin modificar el codigo de la aplicacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El autor si publica metricas de fidelidad de la cuantizacion frente al original en BF16 y velocidades de generacion en su gemelo BF16 sobre un M5 Max.

Fidelidad de cuantizacion frente a Qwen/Qwen3.8-27B en BF16:

| Pack | Descarga | Bits | KL media en codigo | KL media en textos mixtos | Coincidencia top-1 |
|---|---:|---|---:|---:|---:|
| Bare Speed FP16 | 16,31 GB | 4 bits | 0,0376 | no medido | no medido |
| Optimized Speed FP16 (este) | 20,70 GB | 4 bits, partes sensibles 8 bits | 0,0220 | 0,012 | 96,0% |
| Optimized Quality FP16 | 29,97 GB | 8 bits | 0,00105 | 0,0005 | 99,3% |

Velocidad en tokens por segundo (M5 Max, 128 GB de memoria, MTPLX 3.2.0, gemelo BF16):

| Tarea | Tokens por segundo |
|---|---:|
| Archivo de 300 lineas reescrito con cinco cambios | 122 |
| Edicion como llamada a herramienta | 114 |
| Codigo nuevo | 41 |
| Respuesta de chat | 23 |

## Requisitos de hardware

- Tamano del paquete descargado: 20,70 GB. El repo ocupa 22,5 GB.
- Memoria unificada requerida: 64 GB o mas para funcionar con holgura; 32 GB es un ajuste apretado segun el autor. Por debajo de 32 GB el autor recomienda otros paquetes (Bonsai 2 27B o Qwen 3.5 9B).
- Chips soportados: M1 y M2 (esta variante FP16 esta pensada para M1/M2; para M3, M4 o M5 existe la variante no FP16). Modelos mencionados: M1 Max, M1 Ultra, M2 Max, M2 Ultra, MacBook Pro, Mac Studio.
- Sistema operativo: macOS 14 o posterior; requiere el runtime MTPLX actual.
- No esta disenado para GPU discretas (NVIDIA, AMD); el formato es MLX/MTPLX especifico de Apple Silicon. Opciones de despliegue en otras plataformas: no disponibles.
- Contexto efectivo segun memoria: 8.192 tokens en 32 GB; 262.144 tokens en 64 GB o mas.
- Despliegue: aplicacion MTPLX de escritorio, CLI `mtplx start`, `mtplx serve` (expone API OpenAI y Anthropic en `127.0.0.1:8000`) o `pip install mtplx`.
- Latencia y throughput: no se han medido en M1 ni M2 con este paquete. Como referencia, el gemelo BF16 alcanza entre 23 y 122 tokens por segundo en un M5 Max segun la tarea (cifras detalladas en la seccion de benchmarks).
- Parametros de muestreo por defecto: temperature 1.0, top-p 0.95, top-k 20.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Salida por token | Licencia | Plataforma | Tamano en disco |
|---|---|---|---|---|---|---|
| Qwen3.8-27B-MTPLX-Optimized-Speed-FP16 | 27.000 millones (denso) | 262.144 | 122 t/s (reescritura, M5 Max, gemelo BF16) | Apache 2.0 | Apple Silicon (M1/M2) | 20,70 GB |
| Qwen3.8-27B-MTPLX-Optimized-Quality-FP16 | 27.000 millones (denso) | 262.144 | no disponible | Apache 2.0 | Apple Silicon (M1/M2) | 29,97 GB |
| Qwen3.8-27B-MTPLX-Bare-Speed-FP16 | 27.000 millones (denso) | 262.144 | no disponible | Apache 2.0 | Apple Silicon (M1/M2) | 16,31 GB |
| Qwen4-35B-A3B-MTPLX-Bare-Speed-FP16 | 35.000 millones en el modelo (MoE) | no disponible | no disponible | no disponible | Apple Silicon | no disponible |
| Qwen3.5-9B-MTPLX-Optimized-Speed-FP16 | 9.000 millones | no disponible | no disponible | no disponible | Apple Silicon (16 a 31 GB) | no disponible |

## Limitaciones y advertencias

- El modelo es denso: los 27.000 millones de parametros se activan en cada token, por lo que es mas lento que un MoE de tamano comparable.
- La cuantizacion a 4 bits introduce degradacion medible: KL media de 0,0220 en textos de codigo y 96,0% de coincidencia en el token mas probable, frente a 0,00105 y 99,3% del paquete de 8 bits. Para tareas que requieran maxima fidelidad se recomienda la variante Optimized Quality FP16.
- En equipos de 32 GB el contexto maximo se reduce a 8.192 tokens; en 32 GB el paquete es, segun el autor, un ajuste apretado.
- No se han publicado mediciones de velocidad reales en M1 ni M2; las cifras de rendimiento provienen de un M5 Max, que es mas rapido que cualquier M1 o M2.
- El paquete depende del runtime MTPLX y de macOS 14 o superior; no es portable a otros backends (vLLM, llama.cpp, Ollama, TGI) en su formato actual.
- Riesgo de alucinacion: no se han publicado evaluaciones especificas; al ser un modelo de lenguaje de 27B cuantizado, persiste el riesgo habitual, agravado por la cuantizacion.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Idiomas soportados: no disponibles en la informacion proporcionada.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones del modelo base Qwen/Qwen3.8-27B y de los componentes del runtime MTPLX.
- La model card esta truncada en la informacion disponible; pueden existir advertencias adicionales del autor no recogidas aqui.
- El modelo es un empaquetado de terceros (Youssofal) no oficial de Qwen; la calidad de la cuantizacion no esta avalada por el fabricante del modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/Youssofal/Qwen3.8-27B-MTPLX-Optimized-Speed-FP16
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Runtime MTPLX: https://mtplx.com
- Comparativa de MTPLX: https://mtplx.com/compare/
- Variante Optimized Speed: https://huggingface.co/Youssofal/Qwen3.8-27B-MTPLX-Optimized-Speed
- Variante Optimized Quality: https://huggingface.co/Youssofal/Qwen3.8-27B-MTPLX-Optimized-Quality
- Variante Optimized Quality FP16: https://huggingface.co/Youssofal/Qwen3.8-27B-MTPLX-Optimized-Quality-FP16
- Variante Bare Speed FP16: https://huggingface.co/Youssofal/Qwen3.8-27B-MTPLX-Bare-Speed-FP16
- Variante Bonsai 2 27B: https://huggingface.co/Youssofal/Ternary-Bonsai-2-27B-MTPLX-Optimized-Speed
- Qwen3.5 9B FP16: https://huggingface.co/Youssofal/Qwen3.5-9B-MTPLX-Optimized-Speed-FP16
- Qwen4 35B-A3B: https://huggingface.co/Youssofal/Qwen4-35B-A3B-MTPLX-Bare-Speed-FP16

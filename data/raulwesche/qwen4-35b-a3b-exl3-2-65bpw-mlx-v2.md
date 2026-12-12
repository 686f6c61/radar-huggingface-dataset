# raulwesche/Qwen4-35B-A3B-EXL3-2.65bpw-MLX-V2

## Resumen

Qwen4-35B-A3B-EXL3-2.65bpw-MLX-V2 es una cuantizacion de un modelo base de la familia Qwen4, concretamente el checkpoint Qwen/Qwen4-35B-A3B, un transformer con mezcla de expertos (MoE) de 35.000 millones de parametros totales y aproximadamente 3.000 millones activos por token. La ficha corresponde al artefacto publicado por el usuario raulwesche, no al modelo original de Qwen, y su proposito es ofrecer una receta de inferencia de texto autocontenida para Apple Silicon usando MLX con cuantizacion EXL3.

El paquete combina un backbone denso cuantizado a Q6 (grupo de 64) con expertos enrutados a 2,5 bits, prediccion multi-token nativa (MTP) y una tabla Engram mapeada en memoria con K=4. Ocupa unos 25,94 GB en el repositorio, incluyendo los ficheros EXL3 originales, los dos shards principales, el fichero Engram y un fichero Q6 adicional de 1,156 GB.

Es relevante porque demuestra tecnicas de cuantizacion mixta (bits por peso efectivos de 2,65 para el payload de expertos y proyecciones densas, 2,71 contando escalas y tensores auxiliares) orientadas a ejecutar un MoE de 35B en hardware de consumo de Apple, con decodificacion especulativa mediante MTP y soporte de contexto largo en pruebas piloto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (base Qwen4-35B-A3B); bundle MLX con backbone denso Q6 y expertos enrutados EXL3 a 2,5 bits |
| Parametros totales | 35B (modelo base); payload cuantizado medido sobre 33.634.467.840 parametros para el calculo de bpw |
| Parametros activos | Aproximadamente 3B (segun el sufijo A3B del modelo base) |
| Longitud de contexto | No disponible de forma explicita; la model card menciona pruebas con entradas de 18.938 y 131.154 tokens y una ventana configurada no detallada |
| Tipos de cuantizacion | EXL3 2,5 bits (expertos enrutados), Q6 grupo 64 (160 proyecciones densas), FP16 para escalas y sesgos; 2,65 bpw de payload y 2,71 bpw contando auxiliares |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (bundle MLX-EXL3 con manifiesto mlx-exl3-v2.json) |

## Arquitectura y entrenamiento

El modelo base es un transformer con mezcla de expertos de 35B totales y unos 3B activos, segun la nomenclatura A3B. El artefacto publicado no es un reentrenamiento: es una conversion de pesos BF16 a un bundle MLX. La version V2 sustituye 160 proyecciones densas fusionadas en las 40 capas del backbone, empaquetando atencion (incluido el indexador QSA), GDN y expertos compartidos directamente desde los tensores BF16 originales a MLX Q6 afín con grupo de 64. La conversion expande BF16 a FP32 antes de cuantizar y almacena escalas y sesgos en FP16. La V1, en cambio, reconstruia esas proyecciones desde su checkpoint EXL3.

Los expertos enrutados a 2,5 bits, la prediccion multi-token nativa, la cabeza de lenguaje y la tabla Engram K=4 mapeada en memoria se mantienen sin cambios respecto a la version anterior. El calculo de 2,65 bpw corresponde a `(32.212.254.720 × 2,5 + 1.422.213.120 × 6) / 33.634.467.840 = 2,647995` para el payload de expertos y proyecciones densas directas; contando escalas, sesgos y tensores auxiliares EXL3 asciende a 2,706578 bpw. No se documentan en la informacion disponible los datos de entrenamiento del modelo base (numero de tokens, composicion del dataset, RLHF/DPO), por lo que deben consultarse en la model card de Qwen/Qwen4-35B-A3B.

La innovacion tecnica destacable es la combinacion de cuantizacion mixta por tipo de tensor, decodificacion especulativa con MTP de profundidad 2 y una tabla Engram mapeada en memoria para recuperacion de informacion. El runtime requiere un checkout especifico de mlx-exl3 (commit 60500c6) mas un parche; el runtime sin parchear no reconoce este bundle.

## Capacidades

- Generacion de texto con modo thinking desactivable mediante `chat_template_kwargs.enable_thinking`.
- Razonamiento multi-turno con contexto largo: la model card reporta recuperacion de un identificador en 18.938 tokens de entrada y, en un runtime experimental, en 131.154 tokens.
- Tool calling y function calling: el servidor paso una llamada de herramienta con booleano tipado, con y sin streaming.
- Salida estructurada JSON: las pruebas de secuencia y JSON fueron superadas en V2.
- Generacion de codigo: la model card menciona pruebas de aserciones Python, con fallos documentados en ensayos anteriores de V2.
- Decodificacion especulativa nativa mediante MTP con `draft_tokens=2`.
- Servidor compatible con API OpenAI en `127.0.0.1:8091` con identificador de modelo `qwen4-exl3-v2`.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Vision: el bundle excluye el modulo de vision del calculo de bpw, pero no se documenta soporte funcional de vision en esta receta.

## Casos de uso

- Asistente local en Mac para desarrollo: el servidor expone una API compatible con OpenAI en el puerto 8091, lo que permite apuntar clientes y scripts existentes al modelo sin cambiar el codigo de integracion. Adecuado por su formato de despliegue autocontenido y su licencia Apache 2.0.
- Recuperacion sobre documentos largos: con entradas verificadas de hasta 131.154 tokens en el runtime experimental, el modelo puede localizar identificadores concretos dentro de corpus extensos. Util para busqueda semantica asistida en local.
- Automatizacion de tool calling en flujos de agentes: el paso de pruebas con llamadas de herramienta tipadas y streaming lo hace apto para orquestadores que requieran function calling fiable en un entorno sin conexion.
- Generacion de codigo en pipelines locales: las pruebas de aserciones Python y JSON permiten integrarlo en tareas de generacion y validacion de fragmentos de codigo, con cautela por los fallos documentados en ensayos previos.
- Prototipado de agentes multi-paso en Apple Silicon: la decodificacion especulativa con MTP y la reutilizacion de prefijo (0,100 s en la continuacion tras el prefiltrado de 131.154 tokens) reducen la latencia en conversaciones encadenadas.
- Evaluacion de tecnicas de cuantizacion: el bundle sirve como referencia reproducible para medir perplejidad y rendimiento de esquemas EXL3 mixtos frente a Q6 y BF16 en hardware Apple.
- Inferencia privada en estacion de trabajo: al ejecutarse integramente en local con MLX, evita el envio de datos a servicios externos, adecuado para entornos con requisitos de confidencialidad.

## Benchmarks y rendimiento

Resultados publicados en la model card, medidos en un Mac Studio M4 Max de 128 GB, un proceso nuevo por version, thinking desactivado, MTP profundidad 2 y prefiltrado de 4.096 tokens. Son slices piloto originales, no datos held-out nuevos.

| Prueba | V1 | V2 |
|---|---:|---:|
| Perplejidad stdlib de Python (8.129 objetivos) | 1,8658 | 1,8527 |
| Perplejidad WikiText-2 raw test (8.192 objetivos) | 9,3491 | 9,3078 |
| Memoria MLX activa tras carga | 13,865 GB | 13,795 GB |
| Pico MLX durante carga | 17,147 GB | 15,988 GB |
| Escritura tecnica (tokens / tok/s del motor) | 1.641 / 104,5 | 2.090 / 110,2 |

Pruebas adicionales de la V2: recuperacion de un identificador desde 18.938 tokens de entrada (22,22 s de solicitud y 0,119 s en el turno siguiente), suite de pruebas del runtime con 211 tests superados y reconstruccion Q6 que coincide con los 480 tensores empaquetados. En un experimento separado de prefiltrado sobre 16.466 tokens, cambiar el tamano de chunk de 1.024 a 4.096 redujo el tiempo medio hasta el primer token de 29,40 a 19,76 s, con pico de memoria MLX de 16,20 a 17,43 GB. En el runtime experimental, la recuperacion a 131.154 tokens tardo 183,46 s y la continuacion con reutilizacion de prefijo 0,100 s hasta el primer token, con pico inicial de 21,82 GB. El autor advierte que una sola arranque por brazo no establece una ventaja general de velocidad o calidad.

## Requisitos de hardware

- Memoria: pico MLX de 15,988 GB durante la carga y 13,795 GB activos en el Mac Studio M4 Max de 128 GB de referencia. Para entradas de 131.154 tokens el pico inicial sube a 21,82 GB.
- Almacenamiento: aproximadamente 25,94 GB de descarga, con dos shards principales de 14.153.033.334 bytes, un fichero Engram de 10.560.262.040 bytes y un fichero Q6 de 1.155.599.265 bytes.
- GPU: disenado para Apple Silicon con MLX. No se documenta soporte para GPU NVIDIA (A100, H100, RTX 4090) en esta receta.
- Hardware de consumo: requiere un Mac con memoria unificada suficiente; el pico de carga de casi 16 GB sugiere que un equipo de 24 GB o mas podria alojarlo, aunque la model card solo valida 128 GB.
- Despliegue: servidor propio del bundle en `127.0.0.1:8091` mediante `./scripts/serve_v2.sh`, con runtime mlx-exl3 parcheado, mlx 0.32.5 y mlx-lm 0.32.2. No es compatible con vLLM, llama.cpp, Ollama ni TGI segun la model card.
- Ajuste de memoria: `PREFILL_STEP_SIZE=1024 ./scripts/serve_v2.sh` reduce el uso temporal de memoria frente al valor por defecto de 4.096 tokens.
- Rendimiento: 110,2 tok/s en escritura tecnica y tiempos hasta el primer token de 19,76 s con prefiltrado de 4.096 tokens sobre 16.466 tokens de entrada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-EXL3-2.65bpw-MLX-V2 | 35B totales, ~3B activos | No disponible | EXL3 2,5 bits + Q6 | Apache 2.0 | Hugging Face, solo Apple Silicon |
| Qwen/Qwen4-35B-A3B (base) | 35B totales, ~3B activos | No disponible | BF16 | Apache 2.0 | Hugging Face |
| Qwen4-35B-A3B-EXL3-2.56bpw (V1) | 35B totales, ~3B activos | No disponible | EXL3 2,56 bpw | Apache 2.0 | Hugging Face |

No se dispone de datos de benchmarks de terceros ni de otros modelos de la misma categoria en la informacion proporcionada para establecer una comparativa de rendimiento mas amplia.

## Limitaciones y advertencias

- El artefacto es una cuantizacion no oficial; el autor es raulwesche y no Qwen. La calidad y el comportamiento pueden diferir del modelo base BF16.
- Requiere un runtime especifico: mlx-exl3 en el commit 60500c6 mas un parche. El runtime sin parchear no reconoce el bundle y cargar solo el subdirectorio `exl3/` devuelve los pesos originales sin las mejoras de V2.
- Solo Apple Silicon y MLX: no es un checkpoint compatible con Transformers estandar, GGUF ni ExLlamaV3.
- Los resultados de perplejidad y velocidad proceden de slices piloto con un solo arranque por version; el autor advierte que no establecen una ventaja general.
- Se documentan fallos previos de codigo y tool calling en ensayos anteriores de V2, aunque la version liberada supero las pruebas de herramienta tipada y JSON.
- La validacion de contexto largo se limita a una unica prueba de recuperacion, no a una evaluacion de calidad general en ventana completa.
- Riesgo de alucinacion y sesgos: no documentados en la informacion disponible; deben asumirse los del modelo base.
- Idiomas soportados no especificados; no se garantiza un rendimiento multilingue equivalente al del checkpoint original.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y los terminos de Qwen deben verificarse por separado antes de producción.
- El calculo de bpw excluye embeddings, Engram, cabeza, MTP, vision, routers, normas y tensores no relacionados; no debe interpretarse como el tamano total dividido por parametros.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/raulwesche/Qwen4-35B-A3B-EXL3-2.65bpw-MLX-V2
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Version V1: https://huggingface.co/raulwesche/Qwen4-35B-A3B-EXL3-2.56bpw
- Receta para Mac (V2): https://github.com/Weschera/Qwen4-35B-A3B-EXL3-2.56bpw-Mac
- Runtime mlx-exl3 parcheado: https://github.com/Weschera/mlx-exl3/tree/60500c62e989f2bf30ca020741ce58102b91f6e1
- Manifiesto y checksums: https://huggingface.co/raulwesche/Qwen4-35B-A3B-EXL3-2.65bpw-MLX-V2/blob/main/mlx-exl3-v2.json
- Comprobaciones medidas: https://github.com/Weschera/Qwen4-35B-A3B-EXL3-2.56bpw-Mac/blob/main/evidence/v2-checks.json
- Scripts de conversion: https://github.com/Weschera/Qwen4-35B-A3B-EXL3-2.56bpw-Mac/tree/main/scripts

# YTan2000/Qwen3.8-27B-MLX-tqLLM

## Resumen
Qwen3.8-27B-MLX-tqLLM es un reempaquetado en formato GGUF de los pesos cuantizados a 4 bits del modelo Qwen3.8-27B (publicados originalmente por mlx-community), preparado por YTan2000 para la libreria de inferencia tqLLM sobre Apple Silicon. El modelo resuelve un problema de infraestructura: permite ejecutar en chips Apple (Metal) los pesos MLX 4-bit sin recuantizar, junto con un drafter DFlash2 para decodificacion especulativa y una variante opcional con indexadores QSA que habilita atencion dispersa a partir de 48K claves.

La relevancia reciente viene de sus cifras de rendimiento publicadas en M5 Pro de 48 GB: 51,9 tok/s a 8K de contexto, 38,9 tok/s a 128K y 27,5 tok/s a 256K, con decodificacion exacta (`--exact on`). Requiere tqLLM 1.4.1 o superior. La arquitectura, la longitud de contexto nativa y el numero exacto de parametros del modelo base no estan documentados en la informacion disponible; los metadatos del Hub indican 1.924.404.480 parametros de pesos y un repositorio de 33,0 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (transformers derivado de Qwen3.8-27B; soporta QSA, atencion dispersa a partir de 48K claves) |
| Parametros totales | No disponible en la model card; metadatos del Hub: 1.924.404.480 parametros de pesos (repositorio de 33,0 GB) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible en la model card; el ejemplo oficial arranca con `--context 70000` y los benchmarks cubren hasta 256K |
| Tipos de cuantizacion | 4 bits (pesos MLX 4-bit reempaquetados a GGUF); indexadores QSA en FP16 |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (tres archivos: modelo base, drafter DFlash2 y variante con QSA) |

## Arquitectura y entrenamiento
El repositorio no entrena un modelo propio: repaqueta los pesos cuantizados a 4 bits de `mlx-community/Qwen3.8-27B-4bit` en el layout GGUF que lee tqLLM en Apple Silicon, sin recuantizar. Incluye tres artefactos: `Qwen3.8-27B-MLX-4bit.gguf` (modelo, con el mismo esquema de codigos que la version MLX), `Qwen3.8-27B-DFlash2-MLX-4bit.gguf` (drafter DFlash2 de z-lab en 4 bits, para decodificacion especulativa) y `Qwen3.8-27B-MLX-4bit-QSA.gguf` (modelo mas los 16 indexadores QSA de higa2515/Qwen3.8-27B-QSA-BF16 en FP16, que activan atencion dispersa por encima de 48K claves).

La innovacion tecnica principal es la integracion de QSA (referencia arXiv 2608.30320) con decodificacion especulativa exacta: `--exact on` garantiza que cada texto generado coincide con decodificacion uno a uno. Hay que tener en cuenta que el archivo QSA cambia el texto de salida (la salida especulativa sigue igualando a la decodificacion plana de ese mismo archivo) y `--qsa-from N|off` controla el umbral de activacion. Datos de entrenamiento, dataset y proceso de alineacion (RLHF/DPO) no disponibles.

## Capacidades
- Generacion de texto conversacional (pipeline `conversational`, `endpoints_compatible`).
- Decodificacion especulativa con drafter DFlash2, con garantia de salida exacta respecto a decodificacion clasica.
- Atencion dispersa (QSA) a partir de 48K claves, lo que permite contextos muy largos en memoria unificada.
- Contexto medio de ejecucion documentado de hasta 70K en el ejemplo oficial y probado hasta 256K en los benchmarks.
- Razonamiento, codigo, matematicas, tool calling y capacidades multilingues: no disponibles en la informacion proporcionada (se heredarian del modelo base, no documentadas aqui).

## Casos de uso
- Inferencia local en Mac: ejecutar un modelo de 4 bits con hasta 70K de contexto mediante `tqserve` en un M5 Pro de 48 GB, con 51,9 tok/s a 8K y 38,9 tok/s a 128K.
- Procesado de documentos largos: analisis de contratos, informes o libros completos aprovechando contextos de 64K-256K con el archivo QSA, donde la decodificacion se mantiene en 45,7 tok/s a 64K y 49,6 tok/s a 128K.
- Asistentes conversacionales locales en Mac: el modelo declara pipeline conversacional y `endpoints_compatible`, lo que permite integrarlo como endpoint OpenAI-compatible sin salir del equipo.
- Generacion de codigo asistida en escritorio: con decodificacion exacta y spec decoding se obtiene velocidad interactiva sin sacrificar reproducibilidad.
- Prototipado de aplicaciones de agentes en Apple Silicon: el contexto largo y la atencion dispersa reducen el coste de mantener historiales extensos y resultados de herramientas.
- Evaluacion comparativa de motores de inferencia: el repositorio publica tablas comparativas frente a TensorFold 1.2.1 y Splash 1.4.0, util para decidir el runtime en produccion local.
- Investigacion sobre atencion dispersa y decodificacion especulativa: permite probar QSA y DFlash2 en un entorno real con umbral configurable (`--qsa-from`).

## Benchmarks y rendimiento
Métricas de decodificacion (tok/s) en M5 Pro de 48 GB, una request, greedy, `--exact on`:

| Contexto | 8K | 16K | 32K | 64K | 128K | 256K |
|---|---|---|---|---|---|---|
| tqLLM 1.4.1 | 51,9 | 62,1 | 56,1 | 48,8 | 38,9 | 27,5 |
| tqLLM 1.4.1, archivo QSA | denso | denso | denso | 45,7 | 49,6 | no disponible |
| TensorFold 1.2.1 | 61,0 | 54,4 | 49,9 | 41,4 | 34,7 | no cabe |
| Splash 1.4.0 | 60,8 | 62,4 | 48,4 | 43,9 | 35,9 | 24,5 |

Observacion: TensorFold domina en 8K y 16K; tqLLM y el archivo QSA mejoran a partir de 64K, con la mayor ventaja en 128K (49,6 frente a 34,7 y 35,9) y en 256K (27,5 frente a 24,5). No se publican resultados de benchmarks academicos (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware
- Memoria: el ejemplo de la model card usa un M5 Pro con 48 GB de memoria unificada y contexto de 70.000 tokens; TensorFold no cabe en 256K en ese hardware.
- Peso del repositorio: 33,0 GB (incluye los tres GGUF).
- Equipo recomendado: Apple Silicon (Metal) con al menos 48 GB de memoria unificada para contextos de 70K+; no disponibles requisitos para GPUs NVIDIA/AMD.
- GPU consumer: el modelo esta orientado exclusivamente a Apple Silicon; no hay informacion sobre compatibilidad con RTX u otras GPU consumer.
- Motores de despliegue: tqLLM 1.4.1 (tqllm.com) con `tqserve`; el drafter DFlash2 se pasa con `-md`.
- Latencia/throughput conocidos: 51,9-62,1 tok/s a 8K-16K y hasta 27,5 tok/s a 256K en M5 Pro de 48 GB.

## Comparativa con modelos similares

| Modelo/motor | Tipo | Contexto | Rendimiento (128K) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-27B-MLX-tqLLM (tqLLM 1.4.1) | Repack GGUF 4-bit | hasta 256K (bench) | 38,9 tok/s (49,6 con QSA) | Apache-2.0 | Hugging Face |
| TensorFold 1.2.1 | Motor/runtime | no cabe a 256K en 48 GB | 34,7 tok/s | No disponible | No disponible |
| Splash 1.4.0 | Motor/runtime | hasta 256K | 35,9 tok/s | No disponible | No disponible |
| mlx-community/Qwen3.8-27B-4bit | Modelo base cuantizado | No disponible | No aplica (pesos, no runtime) | No disponible | Hugging Face |

## Limitaciones y advertencias
- Requiere tqLLM 1.4.1 o superior; la guia de instalacion remite a docs/guides/mac.md.
- El archivo con QSA modifica la salida de texto respecto a decodificacion densa; la garantia de exactitud solo se aplica contra la decodificacion plana del mismo archivo.
- Compatibilidad limitada a Apple Silicon: no hay informacion sobre uso en GPUs NVIDIA/AMD.
- Licencia Apache-2.0 en el repack; la licencia de mlx-community/Qwen3.8-27B-4bit y de Qwen3.8-27B no se detalla en la informacion disponible, por lo que conviene verificar antes de uso comercial.
- No hay datos publicados de sesgo, riesgo de alucinacion, idiomas soportados ni benchmarks de calidad; los detalles de infraestructura de 33 GB exigen espacio y memoria unificada suficiente.
- La model card no documenta la longitud de contexto nativa del modelo base; el techo real depende del motor y de la memoria disponible.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/YTan2000/Qwen3.8-27B-MLX-tqLLM
- Modelo base: https://huggingface.co/mlx-community/Qwen3.8-27B-4bit
- Drafter DFlash2: z-lab/Qwen3.8-27B-DFlash2 (referencia citada en la model card)
- Indexadores QSA: higa2515/Qwen3.8-27B-QSA-BF16 (referencia citada en la model card)
- Paper QSA: arXiv 2608.30320
- Motor tqLLM: tqllm.com
- Guia de Mac: docs/guides/mac.md

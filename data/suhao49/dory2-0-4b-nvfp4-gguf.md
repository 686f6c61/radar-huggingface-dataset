# suhao49/Dory2.0-4B-NVFP4-GGUF

## Resumen

Dory2.0-4B-NVFP4-GGUF es un conjunto de cuantizaciones no oficiales en formato GGUF del modelo NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16, un modelo de lenguaje de 4.116.202.928 parámetros (aproximadamente 4,1 mil millones) desarrollado por NVIDIA. Las cuantizaciones han sido producidas por el usuario suhao49 en una única GPU RTX 5070 mediante búsqueda de escalas por bloques y corrección de errores al estilo GPTQ, y emplean el formato NVFP4 (punto flotante de 4 bits nativo de las GPU Blackwell de NVIDIA).

El modelo subyacente presenta una arquitectura recurrente con número de bucles configurable (parámetro `dory2.num_loops`, con valor recomendado 2) y una caché KV recurrente por bucle (`dory2.recurrent_kv_cache_mode=per_loop`), lo que lo distingue de los transformers convencionales. El repositorio ofrece tres variantes GGUF de tamaños comprendidos entre 2,59 GB y 2,92 GB, lo que permite ejecutar un modelo de 4B en hardware de consumo con requisitos de memoria muy reducidos.

La relevancia de esta ficha radica en su utilidad práctica para desarrolladores que quieran desplegar Dory 2.0 en local con llama.cpp sin depender de las cuantizaciones oficiales de NVIDIA, que ocupan 4,64 GB y obtienen una divergencia KL de 0,0204 frente al modelo BF16, mientras que la variante mix de 2,92 GB logra 0,0074. El modelo está orientado a generación de texto en inglés y no ha sido evaluado con benchmarks de precisión.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Recurrente con bucles configurables (parámetro `dory2.num_loops`), caché KV recurrente por bucle |
| Parametros totales | 4.116.202.928 (~4,1B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada (el ejemplo de ejecución usa `--ctx-size 4096`) |
| Tipos de cuantizacion | NVFP4 puro (76% de pesos en NVFP4), NVFP4 mixto (56% y 20% de pesos en NVFP4, con Q5_K y Q6_K para las matrices más sensibles) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | OpenMDW-1.1 (heredada del modelo base) |
| Formato de pesos | GGUF (llama.cpp) |

Variantes disponibles en el repositorio:

| Archivo | Tamano | KL frente a BF16 | Pesos en NVFP4 |
|---|---|---|---|
| `Dory2.0-4B-NVFP4-pure-2.59GB.gguf` | 2,59 GB | 0,0198 | 76% |
| `Dory2.0-4B-NVFP4-mix-2.70GB.gguf` | 2,70 GB | 0,0136 | 56% |
| `Dory2.0-4B-NVFP4-mix-2.92GB.gguf` | 2,92 GB | 0,0074 | 20% |

## Arquitectura y entrenamiento

El modelo base es NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16, de aproximadamente 4,1 mil millones de parámetros. La model card de la cuantización indica que la arquitectura emplea un mecanismo recurrente con un número de bucles configurable (`dory2.num_loops`, con valor recomendado 2 en el ejemplo de ejecución) y una caché KV recurrente por bucle (`dory2.recurrent_kv_cache_mode=per_loop`). No se proporcionan en la información disponible detalles sobre el número de capas, dimensiones de atención, composición del dataset de entrenamiento, número de tokens vistos ni si se aplicaron técnicas de RLHF o DPO.

La innovación técnica destacable de esta publicación no reside en el modelo base, sino en el proceso de cuantización: las tres variantes GGUF se generaron en una RTX 5070 mediante búsqueda de escalas por bloques y corrección de errores al estilo GPTQ. La variante "pure" cuantiza a NVFP4 el 76% de los pesos, mientras que las variantes "mix" reservan Q5_K y Q6_K para las matrices que más degradación sufren en 4 bits, reduciendo la divergencia KL frente al BF16. La medición de KL se realizó con 2 bucles sobre 40 fragmentos de 1.024 tokens de Wikipedia, inglés general y código, separados del texto de calibración.

## Capacidades

- Generación de texto conversacional en inglés, con plantilla de chat compatible con `--jinja`.
- Modo de razonamiento activable mediante la opción `--reasoning on` en llama-server (etiquetas think).
- Ejecución local en llama.cpp mediante un fork específico que añade soporte para la arquitectura Dory 2.0 y para NVFP4.
- Soporte de cuantización NVFP4 con escalas por bloques y corrección de errores GPTQ.
- Compatible con endpoints (`endpoints_compatible` según los tags del Hub).
- Capacidades multilingües: limitadas al inglés según los metadatos.
- No se documentan en la información disponible capacidades de visión, audio, tool calling ni agentes multi-paso.

## Casos de uso

- Despliegue local en GPU de consumo: la variante mix de 2,70 GB permite ejecutar un modelo de 4,1B en una RTX 5070 o similar con `-ngl 999` para descargar todas las capas en VRAM, manteniendo una divergencia KL de 0,0136 frente al BF16.
- Servidor de chat ligero con llama-server: el ejemplo de la model card arranca `llama-server` en `127.0.0.1:8080` con `--ctx-size 4096`, `--parallel 1` y `--flash-attn on`, adecuado para prototipos de asistentes conversacionales en inglés.
- Evaluación de técnicas de cuantización: los tres archivos con sus valores de KL (0,0198, 0,0136 y 0,0074) sirven como referencia reproducible para comparar NVFP4 puro frente a esquemas mixtos con Q5_K/Q6_K.
- Integración en pipelines de generación de texto en inglés: al ser compatible con la librería llama.cpp y con endpoints, puede conectarse a aplicaciones existentes que consuman una API compatible con OpenAI.
- Experimentación con arquitecturas recurrentes: los parámetros `dory2.num_loops` y `dory2.recurrent_kv_cache_mode` permiten estudiar el compromiso entre calidad y coste computacional variando el número de bucles.
- Sustitución de cuantizaciones oficiales más pesadas: la variante mix de 2,92 GB iguala o mejora la KL de la NVFP4 oficial de NVIDIA (0,0074 frente a 0,0204) con un 37% menos de tamaño (2,92 GB frente a 4,64 GB).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de precisión (MMLU, HumanEval, GSM8K u otros) en la información disponible. La model card indica explícitamente que estos archivos no han pasado por benchmarks de accuracy.

La única métrica publicada es la divergencia KL frente al modelo BF16, medida con 2 bucles sobre 40 fragmentos de 1.024 tokens:

| Modelo / archivo | Tamano | KL frente a BF16 |
|---|---|---|
| `Dory2.0-4B-NVFP4-pure-2.59GB.gguf` | 2,59 GB | 0,0198 |
| `Dory2.0-4B-NVFP4-mix-2.70GB.gguf` | 2,70 GB | 0,0136 |
| `Dory2.0-4B-NVFP4-mix-2.92GB.gguf` | 2,92 GB | 0,0074 |
| NVFP4 GGUF oficial de NVIDIA | 4,64 GB | 0,0204 |
| Q4_K_XL de maternion | 2,92 GB | 0,0084 |

Menor KL indica mayor fidelidad al modelo original.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 2,59 GB y 2,92 GB de pesos, más la caché KV y el overhead de llama.cpp; con `--ctx-size 4096` y `--flash-attn on` el consumo total debería situarse en torno a 3-4 GB en las variantes más pequeñas.
- GPU recomendadas: RTX 5070 (probada por el autor en Windows), cualquier GPU Blackwell con soporte NVFP4 nativo; el fork de llama.cpp incluye soporte NVFP4 para Metal de Apple, aunque no se ha probado en Mac.
- Cabe en GPU de consumo: sí, en tarjetas con al menos 4-6 GB de VRAM.
- Opciones de despliegue: llama.cpp (fork con soporte Dory 2.0, compilado desde código fuente siguiendo las instrucciones de NVIDIA), llama-server; no se mencionan vLLM, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles en la información proporcionada.
- Nota importante: Dory 2.0 no está incluido en ninguna release oficial de llama.cpp, por lo que las aplicaciones basadas en la versión estándar pueden no cargar estos archivos; es necesario compilar el fork.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calidad (KL vs BF16) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Dory2.0-4B-NVFP4-mix (este repo, 2,92 GB) | ~4,1B | No disponible | 0,0074 | OpenMDW-1.1 | GGUF no oficial, requiere fork |
| Dory2.0-4B-NVFP4 oficial de NVIDIA (4,64 GB) | ~4,1B | No disponible | 0,0204 | OpenMDW-1.1 | GGUF oficial de NVIDIA |
| Dory2.0-4B Q4_K_XL de maternion (2,92 GB) | ~4,1B | No disponible | 0,0084 | OpenMDW-1.1 | GGUF comunitario |
| Dory2.0-4B-BF16 (modelo base) | ~4,1B | No disponible | 0 (referencia) | OpenMDW-1.1 | Safetensors en el Hub |

No se dispone de información sobre modelos comparables de otros fabricantes en la documentación proporcionada.

## Limitaciones y advertencias

- Cuantización no oficial: no está producida ni respaldada por NVIDIA; el autor lo indica explícitamente en la model card.
- Sin benchmarks de precisión: la fidelidad se ha medido únicamente mediante divergencia KL; no hay datos de MMLU, HumanEval, GSM8K ni tareas downstream.
- Requiere un fork de llama.cpp: la versión estándar no soporta la arquitectura Dory 2.0, lo que complica el despliegue en producción y en herramientas que empaquetan llama.cpp.
- Soporte NVFP4 limitado: probado solo en Windows con RTX 5070; el soporte Metal para Apple Silicon está presente en el fork pero no ha sido verificado.
- Idioma: el modelo está etiquetado únicamente en inglés (`en`); no se garantiza un rendimiento adecuado en castellano u otros idiomas.
- Riesgo de alucinación: no se han publicado evaluaciones de fiabilidad factual; como cualquier modelo de 4B cuantizado a 4 bits, puede generar contenido incorrecto con seguridad aparente.
- Licencia OpenMDW-1.1: es una licencia de pesos abiertos que debe revisarse antes de uso comercial; la model card no detalla restricciones adicionales.
- Longitud de contexto no documentada: el ejemplo de ejecución usa 4096 tokens, pero no se especifica el máximo soportado por el modelo base.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia comunitaria de uso ni validación independiente.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/suhao49/Dory2.0-4B-NVFP4-GGUF
- Modelo base en BF16: https://huggingface.co/nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16
- GGUF oficial de NVIDIA: https://huggingface.co/nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-GGUF
- Licencia OpenMDW-1.1: https://openmdw.ai/license/1-1/

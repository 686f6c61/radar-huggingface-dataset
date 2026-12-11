# Xylolabs/Llama-3.1-8B-Tensix-BFP4-Down8

## Resumen

Llama-3.1-8B-Tensix-BFP4-Down8 es una cuantizacion del modelo meta-llama/Llama-3.1-8B realizada por Xylolabs para su ejecucion en aceleradores Tenstorrent Tensix (Wormhole y Blackhole). El modelo conserva la arquitectura original de Llama 3.1 (transformer denso de 8.030.261.248 parametros) y aplica cuantizacion en bloque de coma flotante (block floating point, BFP) sobre las matrices de atencion y MLP, manteniendo el resto de pesos en bf16. El objetivo es reducir la huella de memoria y adaptar los pesos al formato de tiles nativo de los NPU Tensix.

La variante BFP4 almacena las proyecciones de atencion y las matrices gate y up del MLP en bfloat4_b, mientras que la proyeccion down del MLP se mantiene en bfloat8_b (de ahi el sufijo Down8) y el resto de pesos en bf16. El repositorio incluye cuatro carpetas: bfp4, bfp4-packed, bfp8 y bfp8-packed, con tamanos empaquetados de 6,967 GB, 6,985 GB, 9,517 GB y 9,535 GB respectivamente. La carpeta bfp4 es la que corresponde a la variante BFP4-Down8.

Es relevante porque ofrece una via practica para desplegar un Llama 3.1 de 8B en hardware Tenstorrent con perdida de calidad medida (KL medio de 0,03860 frente a BF16 en el formato BFP4), y porque el autor publica los scripts de empaquetado y verificacion en abierto. No obstante, se trata de un modelo preentrenado sin plantilla de chat, orientado a continuacion de texto y no a instrucciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Llama 3.1), decoder-only |
| Parametros totales | 8.030.261.248 |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada de Llama 3.1-8B: 128.000 tokens, no confirmado en esta ficha) |
| Tipos de cuantizacion | BFP4 (bfloat4_b en atencion y MLP gate/up, bfloat8_b en MLP down, resto bf16); BFP8 (bfloat8_b en atencion y MLP, resto bf16); versiones packed en tiles Tensix |
| Idiomas soportados | en, de, fr, it, pt, hi, es, th (segun model card); el campo language del repo indica solo en |
| Licencia | Llama 3.1 Community License (con Acceptable Use Policy) |
| Formato de pesos | safetensors; carpetas bfp4, bfp4-packed, bfp8, bfp8-packed (estas dos ultimas en tiles Tensix) |

## Arquitectura y entrenamiento

El modelo es una cuantizacion del Llama-3.1-8B original de Meta, por lo que mantiene su arquitectura transformer decoder-only con atencion multi-cabeza agrupada (GQA) y las innovaciones de la familia Llama 3.1. No se ha reentrenado: los pesos proceden del modelo base y solo se han transformado numericamente mediante cuantizacion en bloque de coma flotante, un esquema que comparte exponente por bloque de valores y resulta natural para las unidades de computo Tensix.

La informacion proporcionada no detalla el proceso de calibracion ni el dataset empleado para la cuantizacion, mas alla de que la metrica KL se evalua sobre 8.184 posiciones de texto en ingles y coreano (WikiText-2 test y Wikipedia en coreano), en texto plano y con un limite de KL medio de 1,5 veces la referencia Q4_K_M. Tampoco se documentan datos de entrenamiento originales, RLHF o DPO, que corresponden al modelo base de Meta y no a esta cuantizacion. La innovacion tecnica destacable es el empaquetado en tiles Tensix (carpetas -packed), que almacena los pesos como bytes de tile y se carga con tensix-runner (commit 1cd8d64 o posterior); el autor verifica que los valores packed coinciden tensor a tensor con los de la carpeta grid, salvo el signo del cero (-0.0 se carga como +0.0).

## Capacidades

- Generacion y continuacion de texto en modo preentrenado (sin plantilla de chat).
- Razonamiento y conocimiento general heredados del Llama 3.1-8B base.
- Generacion de codigo y matematicas (capacidades del modelo base, no evaluadas especificamente en esta cuantizacion).
- Soporte multilingue segun la model card: ingles, aleman, frances, italiano, portugues, hindi, espanol y tailandes.
- Ejecucion en NPU Tenstorrent Tensix (Wormhole, Blackhole) mediante ttnn y tt-metal.
- Carga en transformers con dtype bfloat16 y device_map auto para inspeccion o inferencia en GPU/CPU.
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo thinking en la informacion disponible.

## Casos de uso

- Despliegue en hardware Tenstorrent: cargar la carpeta bfp4 o bfp4-packed en una NPU Wormhole o Blackhole para ejecutar inferencia de un Llama 3.1-8B con menor huella de memoria que la version bf16, aprovechando el formato de tiles nativo.
- Evaluacion de cuantizacion BFP: comparar la perdida de calidad (KL medio 0,03860 en BFP4 frente a 0,00095 en BFP8) para decidir que formato usar en produccion segun tolerancia y presupuesto de memoria.
- Investigacion en aceleradores: usar los scripts pack_tensix.py y verify_grid.py para validar el empaquetado y la fidelidad numerica de los pesos en tiles Tensix.
- Generacion de texto por lotes sin instrucciones: al ser un modelo preentrenado, sirve para tareas de continuacion, completado y generacion de texto en pipelines offline donde no se requiere dialogo.
- Prototipado en transformers: cargar la carpeta bfp4 en GPU con dtype bfloat16 para inspeccionar pesos, medir perplejidad o servir como referencia antes de portar a Tensix.
- Base para ajuste fino o evaluacion comparativa: partir de esta cuantizacion para estudiar el impacto de BFP4 en tareas concretas frente al modelo original en bf16.
- Inferencia multilingue en ingles, espanol, aleman, frances, italiano, portugues, hindi y tailandes, segun los idiomas declarados en la model card.

## Benchmarks y rendimiento

| Formato | Tamano empaquetado (GB) | KL medio a BF16 |
|---|---|---|
| BFP4 (bfp4) | 6,967 | 0,03860 |
| BFP4 packed (bfp4-packed) | 6,985 | 0,03860 |
| BFP8 (bfp8) | 9,517 | 0,00095 |
| BFP8 packed (bfp8-packed) | 9,535 | 0,00095 |

La metrica KL se calcula sobre 8.184 posiciones de texto en ingles y coreano (WikiText-2 test y Wikipedia en coreano) y el limite de aceptacion es 1,5 veces la KL media de la referencia Q4_K_M. No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible; el autor remite a BENCHMARKS.md del repositorio para la comparacion completa con rivales.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 43,4 GB en total; cada carpeta individual pesa entre 6,967 GB (bfp4) y 9,535 GB (bfp8-packed). En transformers con dtype bfloat16 la carga requiere aproximadamente el tamano de los pesos en bf16 mas overhead, por lo que se recomienda GPU con 16-24 GB o superior.
- GPU recomendadas: A100, H100 o RTX 4090 para la carga en transformers; el destino principal son NPU Tenstorrent Wormhole y Blackhole.
- Cabe en GPU consumer: si, con 16 GB o mas de VRAM para la carpeta bfp4 en bf16, aunque el formato esta pensado para Tensix.
- Opciones de despliegue: transformers (carga directa), ttnn/tt-metal (Tensix), tensix-runner (commit 1cd8d64 o posterior) para las carpetas packed. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Llama-3.1-8B-Tensix-BFP4-Down8 (este) | 8,03 B | no disponible | safetensors BFP4/BFP8 | Llama 3.1 | Cuantizado para Tensix, KL 0,03860 |
| meta-llama/Llama-3.1-8B | 8,03 B | 128.000 (segun modelo base) | safetensors bf16 | Llama 3.1 | Modelo original sin cuantizar |
| Referencia Q4_K_M (mencionada por el autor) | 8,03 B | no disponible | GGUF | Llama 3.1 | Usada como umbral de KL en la evaluacion |

No se dispone de comparativas con otros modelos cuantizados para Tensix en la informacion proporcionada.

## Limitaciones y advertencias

- Es un modelo preentrenado: continua texto y no tiene plantilla de chat, por lo que no responde a instrucciones sin ajuste previo.
- La cuantizacion BFP4 introduce una perdida de calidad medible (KL medio 0,03860 frente a BF16), mayor que la de BFP8 (0,00095); conviene validar en la tarea concreta antes de produccion.
- El campo language del repositorio indica solo "en", mientras que la model card lista ocho idiomas; existe ambiguedad sobre el soporte multilingue real.
- No se documentan sesgos, riesgos de alucinacion ni evaluaciones de seguridad especificas de esta cuantizacion; se heredan los del modelo base.
- La licencia Llama 3.1 Community License impone restricciones de uso comercial y una Acceptable Use Policy que deben revisarse antes de desplegar.
- El formato esta orientado a NPU Tensix; fuera de ese hardware el rendimiento y la compatibilidad no estan garantizados.
- Las carpetas packed requieren tensix-runner 1cd8d64 o posterior; versiones anteriores pueden no cargarlas correctamente.
- No se documentan latencia ni throughput, por lo que no se puede estimar el coste operativo en produccion con los datos disponibles.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Llama-3.1-8B-Tensix-BFP4-Down8
- Modelo base: https://huggingface.co/meta-llama/Llama-3.1-8B
- Repositorio de codigo: https://github.com/XylolabsInc/tensix-bfp-gptq
- tensix-runner: https://github.com/XylolabsInc/tensix-runner/tree/1cd8d64fb829993e939e63bf24aa222678e4f3c6
- Documentacion Tenstorrent: https://docs.tenstorrent.com
- Benchmarks del autor: BENCHMARKS.md en el repositorio de Hugging Face
- Licencia: https://huggingface.co/Xylolabs/Llama-3.1-8B-Tenstorrent-Tensix/blob/main/LICENSE

# nuspy/DeepSeek-V4.1-Flash-1214-abliterated-Mix-256G-Basalt

## Resumen

DeepSeek-V4.1-Flash-1214-abliterated-Mix-256G-Basalt es un empaquetado en formato Basalt (`.basalt`, version 2) del modelo cuantizado GGUF `orcarouter/DeepSeek-V4.1-Flash-1214-abliterated-GGUF`, que a su vez deriva de `deepseek-ai/DeepSeek-V4.1-Flash-1214` (MIT) con la direccion de rechazo eliminada mediante abliteracion. El paquete lo publica el usuario `nuspy` y anade al modelo cuantizado el drafter DSpark (decodificacion especulativa) y el proyector de vision de la misma release, todo en un unico archivo de 355.811.575.350 bytes (331,4 GiB).

Se trata de un modelo MoE (mixture of experts) de la familia DeepSeek V4.1 Flash, en su variante de fecha 1214, con cuantizacion mixta por capa denominada Mix-256G. La relevancia practica del paquete es que agrupa en un solo fichero los pesos no expertos, los expertos enrutados, la tabla de n-gramas (engram, en IQ4_NL), el drafter y el proyector de vision, de modo que un motor Basalt puede cargarlo directamente con lectura desde SSD de los expertos que no caben en VRAM.

No se dispone de informacion publicada sobre el numero de parametros totales, la longitud de contexto, los idiomas soportados ni resultados de benchmarks o de tasa de rechazo tras la abliteracion; la model card del autor indica explicitamente que la calidad (perplejidad, divergencia KL) y la tasa de rechazo no se han medido todavia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mixture of experts) con expertos enrutados, tabla de n-gramas (engram) y drafter DSpark para decodificacion especulativa |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Mix-256G (cuantizacion mixta por capa en los expertos enrutados); IQ4_NL en la tabla engram; Q8_0 en el drafter DSpark; Q8_0 y Q5_K en 15 tensores del compresor de atencion y del indexer (`attn_compressor_kv`, `attn_compressor_gate`, `indexer.attn_q_b`) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | Basalt (`.basalt`, version 2); derivado de GGUF |
| Tamano del archivo | 355.811.575.350 bytes (331,4 GiB) |
| SHA-256 | `8d9b3847cecaea6011b1cb9d6b3d72aec3d961925c84f68b36fa2bc893a11b0e` |
| Libreria | basalt |
| Modelo base | `deepseek-ai/DeepSeek-V4.1-Flash-1214` y `orcarouter/DeepSeek-V4.1-Flash-1214-abliterated-GGUF` |

## Arquitectura y entrenamiento

El modelo subyacente es un transformer MoE de DeepSeek-AI (familia V4.1 Flash, release 1214). El paquete Basalt conserva los pesos tal como los publica el GGUF de origen: no hay reconversion a BF16 salvo el reempaquetado. El archivo se organiza en secciones: `experts` (212,35 GiB, expertos enrutados con cuantizacion mixta por capa), `engram` (103,00 GiB, tabla de n-gramas en IQ4_NL leida por filas desde disco con `--ple-io direct`), `dspark/gguf` (7,41 GiB, drafter DSpark en Q8_0), `gguf` (7,23 GiB, pesos no expertos), `vision/mmproj` (0,91 GiB, proyector de vision) y secciones pequenas de tablas, layout de expertos, tokenizer, plantilla de chat y metadatos.

La innovacion destacable del paquete es la integracion del drafter DSpark para decodificacion especulativa y del proyector de vision en el mismo fichero, junto con un esquema de carga pensado para modelos que no caben en una sola GPU: los expertos se distribuyen entre VRAM, RAM y lectura bajo demanda desde SSD. La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO. La variante abliterated elimina la direccion de rechazo de los pesos originales; el proceso de abliteracion lo realiza `orcarouter`, no el autor del empaquetado.

## Capacidades

- Generacion de texto en un modelo MoE de gran escala (familia DeepSeek V4.1 Flash).
- Capacidad de vision: el paquete incluye el proyector `vision/mmproj` de la misma release.
- Decodificacion especulativa mediante el drafter DSpark incluido en el archivo.
- Razonamiento multi-paso y agentes: capacidades propias de la familia DeepSeek V4.1, aunque no se documentan en la informacion disponible.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Modo abliterated: el modelo responde a peticiones que el modelo original rechaza. No se ha medido la tasa de rechazo resultante.

## Casos de uso

- Investigacion sobre abliteracion y seguridad: comparar el comportamiento del modelo original frente a la variante sin direccion de rechazo en tareas de evaluacion de sesgos y refusal, usando el mismo prompt y midiendo la tasa de aceptacion.
- Despliegue en un unico servidor con VRAM limitada: el formato Basalt permite cargar el modelo con 32 GB de VRAM y 128 GB de RAM, manteniendo 1.120 expertos en VRAM, unos 86 GiB en RAM y leyendo 9.760 expertos desde SSD bajo demanda, lo que hace viable servir un MoE de este tamano sin un cluster de GPUs.
- Procesamiento de prompts largos con prefill acelerado: el drafter DSpark y el prefill medido a 476 tokens/s sobre un prompt de 15.435 tokens lo hacen adecuado para tareas de resumen o analisis de documentos extensos, siempre que el contexto del modelo base lo permita.
- Experimentacion con modelos de vision: el proyector `vision/mmproj` incluido permite tareas de comprension de imagen en el mismo fichero, sin un segundo despliegue.
- Evaluacion comparativa de cuantizaciones: el paquete Mix-256G permite comparar perplejidad y divergencia KL frente a otras cuantizaciones del mismo modelo base (aun no medidas por el autor).
- Entornos de investigacion sin restricciones de contenido: analisis de contenido sensible o generacion de texto sin rechazos, asumiendo la responsabilidad de uso que advierte la model card.
- Benchmarking de motores de inferencia: el fichero sirve como carga de prueba para medir rendimiento de motores Basalt con lectura directa de expertos desde SSD.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La model card indica que la perplejidad, la divergencia KL y la tasa de rechazo no se han medido.

Unicas mediciones disponibles, con `basalt-bench` (build Basalt-Plus `f18ff0f65d`), RTX 5090 a 600 W, 128 GB de RAM, archivo en SSD y `--ple-io direct --ram-reserve-mib 20480`:

| Metrica | Valor | Test |
|---|---:|---|
| Prefill | 476 tokens/s | un prompt de 15.435 tokens |
| Decode | 8,9 tokens/s | fixture `conv`, 879 tokens, una ejecucion |

Distribucion de memoria en esa maquina: 1.120 expertos en VRAM, unos 86 GiB del archivo en RAM y 9.760 expertos leidos desde SSD bajo demanda. Son ejecuciones unicas en una sola maquina.

## Requisitos de hardware

- VRAM: el modelo no cabe en una sola GPU. La medicion de referencia usa 32 GB de VRAM (RTX 5090) con 128 GB de RAM y lectura de expertos desde SSD.
- GPU recomendadas: NVIDIA Blackwell (RTX 50 series) segun la model card; la medicion se hizo en una RTX 5090 a 600 W.
- RAM: 128 GB en la configuracion medida; sin `--ple-io direct` el motor bloquea la tabla engram en RAM y no cabe en 128 GB.
- Almacenamiento: SSD, con los 331,4 GiB del archivo y lectura bajo demanda de 9.760 expertos.
- Software: build de Basalt que lea Q8_0 y Q5_K para `attn_compressor_kv`, `attn_compressor_gate` e `indexer.attn_q_b`; ninguna release upstream de Basalt lo soporta todavia (se uso un build Basalt-Plus, commit `f18ff0f65d`, no publicado).
- Comando de ejecucion: `basalt serve DeepSeek-V4.1-Flash-1214-abliterated-Mix-256G.basalt --ple-io direct --ram-reserve-mib 20480`.
- Opciones de despliegue alternativas (vLLM, llama.cpp, Ollama, TGI): no disponibles para este formato; el archivo es especifico de Basalt.
- Latencia y throughput: prefill 476 tokens/s y decode 8,9 tokens/s en la configuracion medida.

## Comparativa con modelos similares

No se dispone de datos de parametros, contexto ni rendimiento de los modelos comparables en la informacion proporcionada, por lo que la comparativa cuantitativa no esta disponible. Como referencias de la misma familia y del mismo linaje:

| Modelo | Formato | Licencia | Relacion |
|---|---|---|---|
| `deepseek-ai/DeepSeek-V4.1-Flash-1214` | pesos originales | MIT | Modelo base sin abliterar |
| `orcarouter/DeepSeek-V4.1-Flash-1214-abliterated-GGUF` | GGUF | MIT (heredada) | Variante abliterated y cuantizada de origen |
| `nuspy/DeepSeek-V4.1-Flash-1214-abliterated-Mix-256G-Basalt` | Basalt v2 | MIT | Empaquetado del anterior con drafter y proyector |

## Limitaciones y advertencias

- Modelo abliterated: responde a peticiones que el modelo original rechaza; el usuario es responsable del uso. La tasa de rechazo no se ha medido.
- Calidad no evaluada: no hay mediciones de perplejidad ni de divergencia KL frente al modelo original; la abliteracion y la cuantizacion Mix-256G pueden degradar el rendimiento.
- Compatibilidad de software: ninguna release upstream de Basalt puede cargar el archivo todavia; requiere un build que lea Q8_0 y Q5_K en tres proyecciones concretas.
- Requisitos de hardware elevados: no cabe en una GPU consumer; necesita 32 GB de VRAM, 128 GB de RAM y SSD, con decode de 8,9 tokens/s.
- Sin datos de contexto, idiomas ni parametros: no se puede planificar el uso en produccion sin esas cifras.
- Sin soporte de motores estandar: al ser formato Basalt, no es desplegable en vLLM, llama.cpp, Ollama ni TGI.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion: no evaluado en la informacion disponible.
- Restricciones de licencia: MIT, que permite uso comercial, pero la responsabilidad sobre el contenido generado por la variante abliterated recae en el usuario.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; el pipeline no esta disponible.

## Enlaces

- Hugging Face: https://huggingface.co/nuspy/DeepSeek-V4.1-Flash-1214-abliterated-Mix-256G-Basalt
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- GGUF abliterated de origen: https://huggingface.co/orcarouter/DeepSeek-V4.1-Flash-1214-abliterated-GGUF
- Motor y formato Basalt: https://github.com/jesdga95/basalt

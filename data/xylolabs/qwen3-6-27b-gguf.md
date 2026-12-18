# Xylolabs/Qwen3.6-27B-GGUF

## Resumen

Xylolabs/Qwen3.6-27B-GGUF es una coleccion de pesos cuantizados en formato GGUF del modelo base Qwen/Qwen3.6-27B, publicada por Xylolabs para su uso con llama.cpp y otros motores compatibles con GGUF. El repositorio incluye el modelo de texto y dos proyectores de vision opcionales, lo que permite ejecutar tareas multimodales pasando el proyector mediante la opcion `--mmproj` en llama.cpp. El modelo cuenta con 26.895.998.464 parametros (aproximadamente 26,9 mil millones) y esta orientado a generacion de texto conversacional.

La relevancia de esta publicacion radica en que ofrece cuantizaciones con metricas de fidelidad explicitas frente a los pesos de referencia en BF16: el autor reporta divergencia KL y acuerdo top-1 sobre WikiText-2 y un conjunto held-out para las variantes Q8_0, Q6_K y Q4_K_M. Ademas, el archivo Q4_K_M no incluye la capa MTP (multi-token prediction), lo que reduce su tamano y facilita su despliegue en GPUs de consumo de 24 GB.

La licencia es Apache 2.0, heredada del modelo base, y el repositorio esta etiquetado para los idiomas ingles y coreano. El proyecto esta pensado para desarrolladores que necesitan ejecutar localmente un modelo de ~27B con requisitos de memoria acotados y sin depender de infraestructura en la nube.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Qwen/Qwen3.6-27B; pesos en GGUF) |
| Parametros totales | 26.895.998.464 (~26,9B) |
| Parametros activos | no disponible |
| Longitud de contexto | 32K con Q4_K_M y Q6_K; 128K con Q8_0 (segun tabla de hardware del autor) |
| Tipos de cuantizacion | Q8_0, Q6_K, Q4_K_M |
| Idiomas soportados | en, ko |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |
| Tamano del repo | 210,3 GB |
| Tamano por cuantizacion | Q8_0: 28,596 GB; Q6_K: 22,431 GB; Q4_K_M: 16,817 GB |
| Proyectores de vision | dos proyectores opcionales (usar con `--mmproj`) |
| Capa MTP | ausente en Q4_K_M |
| Libreria | gguf / llama-cpp |

## Arquitectura y entrenamiento

El modelo base es Qwen/Qwen3.6-27B, del que este repositorio es una conversion a GGUF y cuantizacion. La informacion disponible no detalla la arquitectura interna del modelo base (tipo de transformer, atencion, composicion del dataset de entrenamiento, numero de tokens ni si se aplico RLHF o DPO), por lo que estos datos deben consultarse en la model card del modelo base.

La innovacion tecnica destacable de esta publicacion es el proceso de cuantizacion con metrica de fidelidad publicada. El autor reporta que los pesos de referencia eran BF16 y ofrece divergencia KL y acuerdo top-1 frente a esos pesos:

| Cuantizacion | Tamano | WikiText-2 KL | Top-1 | Held-out KL | Top-1 |
|---|---:|---:|---:|---:|---:|
| Q8_0 | 28,596 GB | 0,002932 | 98,770% | 0,000940 | 98,873% |
| Q6_K | 22,431 GB | 0,005024 | 97,873% | 0,002893 | 97,833% |
| Q4_K_M | 16,817 GB | 0,015047 | 95,569% | 0,019468 | 95,510% |

Ademas, el repositorio incluye dos proyectores de vision opcionales que permiten procesar imagenes con llama.cpp. La cuantizacion Q4_K_M omite la capa MTP, lo que explica su menor tamano frente a las demas variantes.

## Capacidades

- Generacion de texto conversacional en ingles y coreano.
- Razonamiento y generacion de codigo (capacidades heredadas del modelo base Qwen3.6-27B; no se detallan en la informacion disponible).
- Soporte multimodal de imagenes mediante los dos proyectores de vision opcionales, activables con `--mmproj` en llama.cpp (requiere usar Q8_0 o Q6_K).
- Modo de razonamiento configurable: la linea de ejemplo usa `--reasoning off`, lo que indica que el modelo soporta activar o desactivar el modo de razonamiento (etiquetas think del modelo base).
- Compatible con endpoints (`endpoints_compatible` en los tags del Hub).
- Soporte de plantillas de chat mediante `--jinja` en llama.cpp.
- No se dispone de informacion sobre tool calling, function calling ni capacidades de agentes en la documentacion proporcionada.

## Casos de uso

- Asistente conversacional local en ingles o coreano: el modelo puede gestionar conversaciones multi-turno con una ventana de 32K tokens usando Q4_K_M o Q6_K, adecuado para entornos donde los datos no deben salir de la maquina.
- Analisis de imagenes en local: usando Q8_0 o Q6_K junto con uno de los proyectores de vision (`--mmproj`), se pueden procesar imagenes en llama.cpp sin servicios externos, por ejemplo para extraer texto de capturas o describir documentos escaneados.
- Despliegue en estaciones de trabajo con GPU de 24 GB: el archivo Q4_K_M (16,8 GB) cabe en una RTX 4090 con contexto de 32K, lo que permite ejecutar un modelo de ~27B en hardware de consumo.
- Prototipado de aplicaciones de generacion de texto: al ser compatible con endpoints y con llama.cpp, se puede integrar en pipelines de prueba con `llama-cli` o servidores compatibles con la API de OpenAI.
- Generacion de codigo asistida en local: el modelo base Qwen3.6-27B esta orientado a tareas de codigo; la cuantizacion Q6_K ofrece un 97,9% de acuerdo top-1 con BF16, suficiente para autocompletado y explicacion de codigo en entornos de desarrollo.
- Evaluacion comparativa de cuantizaciones: los datos de KL y top-1 publicados permiten a investigadores medir el impacto de la cuantizacion en sus propias tareas antes de elegir entre Q4_K_M, Q6_K y Q8_0.
- Inferencia con contexto largo: la variante Q8_0 soporta 128K tokens en 48 GB de memoria, util para resumir documentos extensos o analizar repositorios de codigo completos.

## Benchmarks y rendimiento

El autor publica metricas de fidelidad de cuantizacion frente a pesos BF16 de referencia (ver tabla en la seccion de arquitectura y entrenamiento). No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia segun la tabla del autor:
  - 24 GB: Q4_K_M (16,8 GB) con contexto de 32K.
  - 32 GB: Q6_K (22,4 GB) con contexto de 32K.
  - 48 GB: Q8_0 (28,6 GB) con contexto de 128K.
- GPU recomendadas: no disponibles de forma explicita; por memoria, Q4_K_M cabe en una RTX 4090 (24 GB); Q6_K requiere GPUs de 32 GB o mas (por ejemplo, A100 40 GB o H100); Q8_0 con 128K requiere 48 GB o mas.
- Cabe en GPU de consumo: si, Q4_K_M en GPUs de 24 GB como la RTX 4090.
- Opciones de despliegue: llama.cpp (build especifico enlazado por el autor o posterior), `llama-cli` con `--jinja` y `--reasoning off`, y cualquier runtime compatible con GGUF y endpoints.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de especificaciones de modelos comparables en la informacion proporcionada. La unica comparativa publicada por el autor es entre las propias cuantizaciones del repositorio (Q8_0, Q6_K y Q4_K_M) frente a los pesos BF16 de referencia, recogida en la seccion de arquitectura y entrenamiento.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada; deben consultarse en la model card del modelo base Qwen/Qwen3.6-27B.
- Riesgo de alucinacion: no cuantificado en la documentacion; como todo modelo generativo de ~27B, existe riesgo de generar contenido incorrecto, especialmente en dominios especializados.
- Limitaciones de idioma: el repositorio solo declara soporte para ingles y coreano; el rendimiento en castellano no esta verificado.
- La cuantizacion Q4_K_M pierde aproximadamente un 4,4% de acuerdo top-1 frente a BF16 y su divergencia KL es unas cinco veces mayor que la de Q8_0; para tareas sensibles a la precision conviene usar Q6_K o Q8_0.
- Q4_K_M no incluye la capa MTP, por lo que no dispone de esa capacidad de prediccion multi-token.
- Las capacidades de vision requieren Q8_0 o Q6_K y un proyector `--mmproj`; no funcionan con Q4_K_M segun las instrucciones del autor.
- Requiere un build de llama.cpp igual o posterior al commit enlazado por el autor; builds antiguos pueden no cargar los archivos.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero deben cumplirse las condiciones de la licencia (atribucion y aviso de cambios).
- El repositorio ocupa 210,3 GB en total; la descarga completa puede ser inviable en discos pequenos, por lo que conviene descargar solo la cuantizacion necesaria.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Qwen3.6-27B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-27B
- Build de llama.cpp recomendado: https://github.com/ggml-org/llama.cpp/tree/cd959bae99ff4bed22bef2604f45241c09bbb8c8
- Benchmarks completos: BENCHMARKS.md en el repositorio del modelo
- Repositorio Xylolabs (referenciado en la model card): https://github.com/XylolabsInc/tensix-bfp-gptq

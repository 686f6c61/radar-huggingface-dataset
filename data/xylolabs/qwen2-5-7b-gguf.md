# Xylolabs/Qwen2.5-7B-GGUF

## Resumen

Xylolabs/Qwen2.5-7B-GGUF es una cuantizacion en formato GGUF del modelo base Qwen2.5-7B, publicado por Xylolabs. El modelo original lo desarrollo el equipo Qwen de Alibaba, y esta version empaqueta los pesos en un unico fichero Q4_K_M de 4,683 GB pensado para ejecutarse con llama.cpp. La relevancia practica esta en que permite desplegar un transformer de 7.615.616.512 parametros en GPU de consumo y en equipos con memoria unificada, manteniendo la ventana de contexto de 128K que anuncia el autor en su tabla de recomendaciones de hardware.

El repositorio se limita a la conversion y cuantizacion de los pesos BF16 originales; no incluye ajuste fino, RLHF ni modificaciones de arquitectura. La model card documenta la perdida de fidelidad de cada nivel de cuantizacion mediante divergencia KL y top-1 sobre WikiText-2 y un conjunto held-out, lo que permite elegir el fichero segun el compromiso entre tamano y calidad.

Se trata de un modelo base (no instruct), por lo que su uso natural es la continuacion de texto y el ajuste fino posterior, no el dialogo directo. La licencia Apache 2.0 del modelo original se mantiene, lo que facilita el uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5), pesos cuantizados a GGUF |
| Parametros totales | 7.615.616.512 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 128K segun la tabla de hardware del autor; valor nativo de Qwen2.5-7B no verificado en la informacion disponible |
| Tipos de cuantizacion | Q4_K_M publicado; la model card compara ademas Q8_0, Q6_K, Q5_K_M y Q3_K_M de llama.cpp |
| Idiomas soportados | en, ko (segun metadatos del repo) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (fichero Qwen2.5-7B-Q4_K_M.gguf, 4,683 GB) |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen2.5-7B, un transformer decoder-only de 7.615.616.512 parametros. Esta publicacion no aporta informacion sobre el corpus de entrenamiento, el numero de tokens, la composicion del dataset ni si hubo fases de RLHF o DPO; esos detalles corresponden a la release original de Qwen y no se reproducen en esta model card. Tampoco se documentan innovaciones de inferencia como decodificacion especulativa o atencion lineal.

La contribucion tecnica del repositorio es la conversion a GGUF y la cuantizacion a Q4_K_M, acompanada de una evaluacion de fidelidad frente a los pesos BF16 de referencia. La tabla publicada muestra la divergencia KL y el top-1 de cada nivel de cuantizacion: Q8_0 alcanza 0,001140 de KL y 98,123% de top-1 en WikiText-2, Q6_K baja a 0,003983 y 96,627%, Q5_K_M a 0,009130 y 95,392%, y Q4_K_M a 0,028921 y 91,828%. En el conjunto held-out, Q4_K_M registra 0,017853 de KL y 92,814% de top-1. Q3_K_M cae a 0,092205 de KL y 86,279% de top-1, lo que marca un limite practico claro para esa cuantizacion.

## Capacidades

- Generacion de texto y continuacion de secuencias: el modelo es un base model, por lo que funciona mejor con un prefijo de texto que con instrucciones conversacionales.
- Razonamiento y conocimiento general heredados de Qwen2.5-7B; no se documentan evaluaciones especificas en esta ficha.
- Generacion de codigo y matematicas: capacidad propia del modelo base Qwen2.5-7B, sin datos de benchmark en la informacion disponible.
- Soporte de tool calling o function calling: no disponible; el modelo base no incorpora plantilla de herramientas.
- Soporte de agentes y razonamiento multi-paso: no disponible de forma nativa en un base model.
- Capacidades multilingues: los metadatos declaran en y ko; el resto de idiomas de Qwen2.5-7B no se confirma en esta publicacion.
- Capacidad especial: ninguna declarada; no hay modo thinking, vision ni audio.
- Ejecucion con llama.cpp mediante llama-completion y el flag -no-cnv para continuacion de texto.

## Casos de uso

- Continuacion de texto en local: con llama-completion y un prefijo guardado en prompt.txt, el modelo completa documentos o parrafos en estaciones de trabajo sin conexion, aprovechando el fichero de 4,7 GB.
- Ajuste fino posterior sobre pesos cuantizados: no es el flujo recomendado para QLoRA, pero el modelo sirve como referencia para comparar la calidad de un fine-tune contra el base original en tareas de dominio.
- Generacion de datos sinteticos a escala: el bajo coste de despliegue en una RTX 4090 permite producir grandes volumenes de texto de dominio general para filtrado o aumento de datasets.
- Prototipado de pipelines de NLP: integracion en scripts de llama.cpp para tareas de completado, resumen extractivo o normalizacion de texto antes de pasar a un modelo mayor.
- Evaluacion de cuantizaciones: el repositorio incluye metricas de KL y top-1 por nivel, lo que lo convierte en un banco de pruebas para medir el impacto de Q4_K_M frente a Q8_0 en una tarea concreta.
- Despliegue en hardware con memoria unificada: la tabla del autor cubre DGX Spark, Mac Studio M5 Max y M5 Ultra con 128K de contexto, util para entornos de desarrollo sin GPU dedicada.
- Servicio de completado en CPU o GPU modestas: llama.cpp permite ejecutar el modelo en portatiles y servidores sin acelerador, con latencia mayor pero sin dependencia de CUDA.

## Benchmarks y rendimiento

La model card solo publica metricas de fidelidad de cuantizacion, no benchmarks de tareas (MMLU, HumanEval, GSM8K). Se reproducen a continuacion los datos disponibles.

| Cuantizacion | Tamano | WikiText-2 KL | WikiText-2 top-1 | Held-out KL | Held-out top-1 |
|---|---:|---:|---:|---:|---:|
| llama.cpp Q8_0 | 8,099 GB | 0,001140 | 98,123% | 0,001147 | 98,098% |
| llama.cpp Q6_K | 6,254 GB | 0,003983 | 96,627% | 0,003555 | 96,343% |
| llama.cpp Q5_K_M | 5,445 GB | 0,009130 | 95,392% | 0,006340 | 95,618% |
| Q4_K_M | 4,683 GB | 0,028921 | 91,828% | 0,017853 | 92,814% |
| llama.cpp Q3_K_M | 3,808 GB | 0,092205 | 86,279% | 0,063137 | 87,343% |

No se han publicado resultados de benchmarks de tareas en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 4,7 GB de pesos en Q4_K_M; el consumo real depende de la longitud de contexto y del backend de llama.cpp.
- GPU recomendadas segun el autor: RTX 4090 y RTX 3090 (24 GB), RTX 5090 (32 GB), RTX 6000 Ada o 2 x 24 GB (48 GB), H100 (80 GB), RTX PRO 6000 Blackwell (96 GB), H200 (141 GB), B200 (192 GB) y B300 (288 GB), todas con contexto de 128K.
- Cabe en GPU de consumo: si, en RTX 4090, RTX 3090 y RTX 5090 con el fichero Q4_K_M.
- Memoria unificada: DGX Spark (128 GB), Mac Studio M5 Max (128 GB), Mac Studio M5 Ultra (256 GB y 512 GB).
- Opciones de despliegue: llama.cpp con la build enlazada en la model card; el tag endpoints_compatible sugiere compatibilidad con endpoints de Hugging Face, aunque no se detalla en el README.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Xylolabs/Qwen2.5-7B-GGUF | 7.615.616.512 | 128K segun autor | GGUF Q4_K_M | Apache 2.0 | Cuantizacion de Qwen2.5-7B con metricas de fidelidad |
| Qwen/Qwen2.5-7B | 7.615.616.512 | no disponible en esta ficha | safetensors BF16 | Apache 2.0 | Modelo base original, referencia de calidad |
| Qwen2.5-7B-Instruct | no disponible en esta ficha | no disponible en esta ficha | safetensors, GGUF de terceros | Apache 2.0 | Variante ajustada para instrucciones y dialogo |

No se dispone de datos de rendimiento en tareas para comparar directamente con alternativas de la misma categoria.

## Limitaciones y advertencias

- Es un modelo base, no un modelo instruct: no sigue instrucciones de forma fiable y puede producir continuaciones incoherentes en formato conversacional.
- La cuantizacion Q4_K_M introduce una perdida medible de fidelidad: 91,828% de top-1 en WikiText-2 frente al 98,123% de Q8_0, con KL de 0,028921 frente a 0,001140.
- Riesgo de alucinacion inherente a un modelo de lenguaje de 7B sin ajuste por preferencias; no se documentan mitigaciones.
- Idiomas: los metadatos solo declaran en y ko; el comportamiento en castellano no esta verificado en esta publicacion.
- La ventana de 128K aparece en la tabla de hardware del autor, pero no se acompana de una evaluacion de degradacion de calidad a contextos largos.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias sobre los pesos cuantizados; se recomienda citar la release original de Qwen2.5-7B.
- El repositorio tiene 680 descargas y 0 likes en el momento de la consulta, con un historico de actualizaciones muy reciente (primera release el 2026-11-15); la madurez del proyecto es baja.
- No se documentan sesgos especificos ni evaluaciones de seguridad para esta cuantizacion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Qwen2.5-7B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B
- Build de llama.cpp referenciada: https://github.com/ggml-org/llama.cpp/tree/cd959bae99ff4bed22bef2604f45241c09bbb8c8
- Repositorio del autor: https://github.com/XylolabsInc/tensix-bfp-gptq
- Licencia: https://huggingface.co/Xylolabs/Qwen2.5-7B-GGUF/blob/main/LICENSE
- Grafico de KL por tamano: https://huggingface.co/Xylolabs/Qwen2.5-7B-GGUF/resolve/main/accuracy-mean-kl-dark.png
- Grafico de top-1 por tamano: https://huggingface.co/Xylolabs/Qwen2.5-7B-GGUF/resolve/main/accuracy-top1-dark.png

# Xylolabs/Mistral-7B-Instruct-v0.3-GGUF

## Resumen

Xylolabs/Mistral-7B-Instruct-v0.3-GGUF es una coleccion de cuantizaciones en formato GGUF del modelo Mistral-7B-Instruct-v0.3, publicado por Xylolabs para su uso con llama.cpp sobre CUDA, Metal o CPU. El modelo base es un transformer decoder-only de 7.248 millones de parametros desarrollado por Mistral AI, ajustado para seguir instrucciones y con soporte de ventana de contexto extendida hasta 32K tokens en v0.3.

El problema que resuelve este repo es practico: ofrecer variantes cuantizadas (Q5_K_M, Q4_K_M, IQ4_XS e IQ4_XS-imat) con metricas de fidelidad frente al BF16 de referencia medidas con llama-perplexity sobre WikiText-2, de modo que un desarrollador pueda elegir el compromiso entre tamano en disco y degradacion de calidad. El repo ocupa 17,4 GB, incluye graficas de divergencia KL y acuerdos top-1, y publica un CSV con comparativas frente a cuantizadores de terceros.

Es relevante ahora porque permite ejecutar un modelo instructivo de 7B con contexto de hasta 32K en GPUs de 8 GB o en Apple Silicon, con instrucciones reproducibles (commit minimo de llama.cpp, flags de llama-cli/llama-server) y con datos cuantitativos de fidelidad en lugar de afirmaciones genericas. La licencia Apache 2.0 se mantiene, lo que facilita el uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Mistral 7B Instruct v0.3) |
| Parametros totales | 7.248.023.552 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | hasta 32.768 tokens (32K, segun la model card del repo) |
| Tipos de cuantizacion | Q5_K_M (5,14 GB), Q4_K_M (4,37 GB), IQ4_XS sin imatrix (3,95 GB), IQ4_XS-imat (3,91 GB); el repo declara cuantizaciones GGUF adicionales en BENCHMARKS.md |
| Idiomas soportados | en, ko (etiquetas del Hub); el modelo base de Mistral esta orientado principalmente a ingles |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo subyacente es un transformer decoder-only denso de Mistral AI, con 7.248 millones de parametros y pesos en BF16 como referencia. El repo no incluye informacion sobre el corpus de preentrenamiento, el numero de tokens vistos ni el proceso de ajuste (SFT, DPO o RLHF) del modelo base; esos datos corresponden a la model card original de Mistral, enlazada desde este repositorio.

La aportacion tecnica del repo reside en la cuantizacion: se han generado cuantizaciones GGUF con y sin matriz de importancia (imatrix) y se han medido frente al GGUF BF16 de referencia mediante `llama-perplexity` con `-ngl 99`, sobre WikiText-2 en ventanas de `80x512` y sobre texto reservado en `40x512`. Los resultados publicados indican que IQ4_XS-imat (3,91 GB) reduce la divergencia KL media a 0,01906 con un 93,79 % de acuerdo top-1, muy cerca de Q4_K_M (4,37 GB, KL 0,01916, top-1 93,99 %), mientras que Q5_K_M (5,14 GB) alcanza KL 0,00665 y 96,36 % de acuerdo top-1. La variante IQ4_XS sin imatrix empeora a KL 0,02416 y 93,11 %.

## Capacidades

- Generacion de texto conversacional en turnos multiples con plantilla de chat compatible con `--jinja`.
- Seguimiento de instrucciones y razonamiento de uso general propio de un modelo instructivo de 7B.
- Generacion de codigo y resolucion de tareas de programacion sencillas o de tamano medio.
- Conocimiento y aritmetica de nivel basico a intermedio, limitado por el tamano del modelo.
- Ventana de contexto extensa: la model card indica contexto de hasta 32K con Q5_K_M.
- Ejecucion compatible con llama.cpp en CUDA, Metal y CPU, y con servidor HTTP mediante `llama-server`.
- Compatibilidad con endpoints (etiqueta `endpoints_compatible` del Hub).
- No se declaran capacidades multimodales (vision, audio) ni tool calling o function calling en la informacion disponible.
- Idiomas declarados: ingles y coreano; no se declara soporte explicito de castellano.

## Casos de uso

- Asistente conversacional local en estaciones de trabajo: con Q5_K_M (5,1 GB) se puede servir en una GPU de 8 GB o en Apple Silicon con contexto de hasta 32K, adecuado para chat multi-turno sobre documentos internos.
- Generacion de codigo en entornos sin nube: el modelo puede integrarse en un flujo local mediante `llama-server` y consumirse con la API compatible de OpenAI que expone, sin enviar codigo a servicios externos.
- Procesamiento de documentos largos con presupuesto reducido: la ventana de 32K permite tareas de resumen y extraccion sobre textos que exceden los 4K tokens, usando IQ4_XS-imat (3,91 GB) cuando la memoria es critica.
- Prototipado rapido de aplicaciones de IA generativa: las cuantizaciones Q4_K_M e IQ4_XS permiten iterar en portatiles con GPU consumer y comparar fidelidad frente a BF16 con los datos de KL publicados.
- Despliegue en CPU para entornos embebidos o servidores sin GPU: llama.cpp ejecuta las cuantizaciones Q4_K_M e IQ4_XS en CPU, con la contrapartida de mayor latencia.
- Evaluacion de pipelines de cuantizacion: el repo publica BENCHMARKS.md y accuracy-by-size.csv, utiles como referencia para equipos que comparan esquemas GGUF frente a cuantizadores de terceros.
- Traduccion o atencion en ingles y coreano: para flujos en esos dos idiomas, con la advertencia de que el modelo no declara soporte de castellano.

## Benchmarks y rendimiento

La model card del repo publica unicamente metricas de fidelidad de la cuantizacion frente al BF16 de referencia, no resultados de benchmarks de tarea (MMLU, HumanEval, GSM8K, etc.).

| Cuantizacion | Tamano | KL media vs BF16 | Acuerdo top-1 vs BF16 |
|---|---:|---:|---:|
| Xylolabs Q5_K_M | 5,14 GB | 0,00665 | 96,36 % |
| Xylolabs Q4_K_M | 4,37 GB | 0,01916 | 93,99 % |
| Xylolabs IQ4_XS (sin imatrix) | 3,95 GB | 0,02416 | 93,11 % |
| Xylolabs IQ4_XS-imat | 3,91 GB | 0,01906 | 93,79 % |

Medicion: `llama-perplexity` con `-ngl 99`, WikiText-2 en `80x512` y texto reservado en `40x512`, frente a GGUF BF16 de referencia.

No se han publicado resultados de benchmarks de tarea (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 4 GB para IQ4_XS-imat (3,91 GB de pesos), 4,4 GB para Q4_K_M y 5,2 GB para Q5_K_M, mas memoria para la cache KV; a contexto 32K la cache KV de un 7B con GQA es apreciable y puede exigir mas memoria.
- La model card indica que el modelo cabe en GPUs de 8 GB o superiores y en Macs con Apple Silicon usando `Mistral-7B-Instruct-v0.3-Q5_K_M.gguf` (5,1 GB) con hasta 32K de contexto.
- GPUs recomendadas: no disponible de forma explicita; los datos de la model card apuntan a GPUs consumer de 8 GB (por ejemplo, RTX 3060 8 GB, RTX 4060 8 GB, RTX 3070/4070) como minimo viable en CUDA, y A100/H100 no aportan ventaja significativa a este tamano salvo por mayor contexto o concurrencia.
- Cabe en GPU consumer: si, en modelos de 8 GB o mas; en 6 GB solo con cuantizaciones IQ4_XS y contexto reducido.
- Opciones de despliegue: llama.cpp (`llama-cli`, `llama-server`), con commit `cd959bae99ff4bed22bef2604f45241c09bbb8c8` o posterior; otros runtimes compatibles con GGUF (por ejemplo, Ollama o servidores GGUF) no se mencionan en la informacion disponible.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---:|---:|---|---|---|
| Xylolabs Mistral-7B-Instruct-v0.3-GGUF | 7,248 B | hasta 32K | KL vs BF16 de 0,00665 (Q5_K_M) a 0,02416 (IQ4_XS sin imatrix) | Apache 2.0 | Hugging Face (repo GGUF, 17,4 GB) |
| mistralai/Mistral-7B-Instruct-v0.3 (BF16) | 7,248 B | 32K | referencia BF16 | Apache 2.0 | Hugging Face |
| Mistral-7B-Instruct-v0.2 (BF16) | 7.241 B | 32K | benchmarks de tarea: no disponibles en la informacion proporcionada | Apache 2.0 | Hugging Face |
| Cuantizaciones GGUF de terceros del mismo modelo | 7,248 B | 32K | el repo incluye comparativas en BENCHMARKS.md, pero los valores concretos no estan en la informacion proporcionada | Apache 2.0 | Hugging Face |

No se dispone de comparativas de benchmarks de tarea frente a otros 7B (Llama 3.1 8B, Qwen 7B, etc.) en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos: los heredados del modelo base; la model card del repo no documenta evaluaciones de sesgo ni de toxicidad.
- Riesgo de alucinacion: propio de un modelo de 7.248 millones de parametros; sin evaluacion publicada en este repo.
- Idiomas: el Hub declara solo en y ko; no hay soporte declarado de castellano, y el modelo base esta orientado al ingles.
- Contexto: la ventana de 32K a 32K tokens depende de configurar `-c` correctamente y del presupuesto de memoria KV; no se han publicado mediciones de rendimiento en contexto largo.
- Cuantizacion: las variantes Q4 e IQ4 introducen degradacion medible (KL hasta 0,02416 en IQ4_XS sin imatrix); para tareas sensibles a precision conviene Q5_K_M o BF16.
- Licencia: Apache 2.0 permite uso comercial, con los requisitos habituales de la licencia; el repo indica que la copia de la licencia esta en `LICENSE`.
- Produccion: la model card exige un commit minimo de llama.cpp, lo que implica dependencias de version del runtime; no se declaran pruebas de carga ni concurrencia.
- No se declara soporte de tool calling, function calling, agentes ni capacidades multimodales; cualquier flujo de ese tipo requiere validacion adicional.
- El modelo no se ha publicado con evaluaciones de seguridad ni de robustez en la informacion disponible.

## Enlaces

- Repo GGUF en Hugging Face: https://huggingface.co/Xylolabs/Mistral-7B-Instruct-v0.3-GGUF
- Modelo base: https://huggingface.co/mistralai/Mistral-7B-Instruct-v0.3
- Guia Model Zoo de Xylolabs (en el README): https://modelzoo.xylolabs.com/m/mistral-7b-instruct-v0.3-gguf/
- llama.cpp (ggml-org): https://github.com/ggml-org/llama.cpp
- BENCHMARKS.md (en el repo): ./BENCHMARKS.md
- accuracy-by-size.csv (en el repo): ./accuracy-by-size.csv
- Grafica de divergencia KL media: https://huggingface.co/Xylolabs/Mistral-7B-Instruct-v0.3-GGUF/resolve/main/accuracy-mean-kl-dark.png
- Grafica de acuerdo top-1: https://huggingface.co/Xylolabs/Mistral-7B-Instruct-v0.3-GGUF/resolve/main/accuracy-top1-dark.png

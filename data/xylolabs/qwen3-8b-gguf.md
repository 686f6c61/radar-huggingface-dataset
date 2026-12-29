# Xylolabs/Qwen3-8B-GGUF

## Resumen
Xylolabs/Qwen3-8B-GGUF es el repositorio de cuantizaciones GGUF del modelo Qwen3-8B de Alibaba Qwen, preparadas por Xylolabs para su uso con llama.cpp en CUDA, Metal o CPU. Ofrece 19 archivos de cuantizacion (desde Q8_0 de 8,71 GB hasta IQ1_S de 2,12 GB) generados a partir de los pesos BF16 originales, con metricas de fidelidad frente a la referencia.

El modelo subyacente tiene 8.190.735.360 parametros y una ventana de contexto nativa de 32.768 tokens ampliable a 131.072 vía RoPE scaling, segun la documentacion de Qwen3. La relevancia inmediata es practica: permite ejecutar un modelo de 8B con calidad cercana a FP16 (Q8_0 logra un 98,29% de acuerdo Top-1 con WikiText-2 y KL de 0,0015) en hardware de consumo, y descender hasta 2,1 GB para entornos con memoria muy limitada, con intercambios de precision medidos de forma explicita.

El repositorio acumula 26.999 descargas y esta etiquetado con licencia Apache 2.0, lo que facilita su integracion en productos comerciales. Incluye ademas matrices de importancia (imatrix) y curvas de divergencia KL por tamano, algo poco habitual en repositorios de cuantizacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base Qwen/Qwen3-8B) |
| Parametros totales | 8.190.735.360 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 32.768 tokens en configuracion nativa; 131.072 con RoPE scaling (segun Qwen3) |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M, Q4_K_S, IQ4_NL, IQ4_XS, IQ4_XS-imat, Q3_K_M, IQ3_M, IQ3_S, IQ3_XXS, Q2_K, IQ2_M, IQ2_S, IQ2_XS, IQ2_XXS, IQ1_M, IQ1_S |
| Idiomas soportados | Ingles y coreano (metadatos del repo); el modelo base Qwen3 soporta mas de 100 idiomas |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento
El modelo base Qwen3-8B es un transformer denso de la familia Qwen3, con atencion completa y un modo de razonamiento explicito activado mediante etiquetas think en la plantilla de chat (el flag `--jinja` de llama.cpp es necesario para aplicar dicha plantilla correctamente). Qwen3 se entreno con un pipeline que incluye preentrenamiento a gran escala, ajuste supervisado, RL y aprendizaje por destilacion de razonamiento; las cifras exactas de tokens y la composicion del dataset no estan disponibles en la informacion proporcionada.

La contribucion especifica de Xylolabs es la cuantizacion: generationes de pesos GGUF calibradas con matrices de importancia `Qwen3-8B-2m.imatrix` y `Qwen3-8B-imat.imatrix` (10,70 MB cada una) para las variantes IQ. Las mediciones se realizan contra los pesos BF16 de referencia con `-ngl 99 -c 512` sobre WikiText-2 (80 chunks), un conjunto held-out (40 chunks) y un conjunto conversacional (40 chunks), reportando divergencia KL media y acuerdo Top-1.

## Capacidades
- Generacion de texto conversacional en formato chat, con etiquetas think para razonamiento paso a paso.
- Razonamiento matematico y logico (modo thinking de Qwen3).
- Generacion y explicacion de codigo en multiples lenguajes.
- Instrucciones multi-turno con contexto largo (hasta 32.768 tokens nativos).
- Soporte de tool calling / function calling segun la plantilla de chat del modelo base.
- Capacidad multilingue heredada de Qwen3 (mas de 100 idiomas en el modelo base; el repo declara en y ko).
- Capacidades de agente y razonamiento multi-paso mediante el modo thinking.
- Ejecucion en CPU, CUDA y Metal gracias al formato GGUF.
- Ajuste de tamano por precision: 19 variantes permiten elegir el equilibrio exacto entre huella de memoria y fidelidad.

## Casos de uso
- Atencion al cliente automatizada: el modelo gestiona conversaciones multi-turno con 32K tokens de contexto, suficiente para incluir historial e informacion de cuenta; la variante Q5_K_M (5,85 GB) cabe en una GPU de 8-12 GB.
- Asistente de codigo en local: con soporte de tool calling puede integrarse en flujos de edicion asistida y revision de PRs; Q4_K_M (5,03 GB) es el punto de equilibrio habitual en estaciones de desarrollo con RTX 4060/4070.
- Orquestacion de agentes sobre un endpoint local: el repositorio esta marcado como `endpoints_compatible`, de modo que puede servirse con llama.cpp server o vLLM-compatible y usarse en pipelines de agentes con herramientas externas.
- Procesamiento de documentos largos en entornos sin GPU: la variante Q3_K_M (4,12 GB) o IQ3_M (3,90 GB) permite ejecutar inferencia en CPU sobre 8 GB de RAM aplicando Map-Reduce sobre documentos.
- Razonamiento matematico en asistencia educativa: el modo thinking de Qwen3 permite desglosar pasos; Q6_K (6,73 GB) conserva un 96,75% de acuerdo Top-1, adecuado cuando la precision importa mas que la velocidad.
- Despliegue en dispositivos edge o portatiles antiguos: IQ2_M (3,05 GB) o IQ2_S (2,87 GB) reducen la huella a niveles de portatil con 8 GB de RAM; el precio es un 78,64% de acuerdo Top-1 en IQ2_M y 74,83% en IQ2_S, aceptable en tareas de resumen o clasificacion.
- Prototipado rapido de un chatbot en castellano: aunque el repo declara en y ko, el modelo base Qwen3 soporta mas de 100 idiomas; se recomienda Q4_K_M y evaluar la calidad en castellano antes de produccion.

## Benchmarks y rendimiento
Las metricas publicadas se centran en fidelidad de cuantizacion frente a BF16, no en benchmarks de tarea (MMLU, HumanEval, GSM8K no se reportan en la informacion disponible).

| Quant | Tamano | Wiki KL | Held KL | Chat KL | Top-1 |
|---|---:|---:|---:|---:|---:|
| Q8_0 | 8,710 GB | 0,0015 | 0,0013 | 0,0014 | 98,29% |
| Q6_K | 6,726 GB | 0,0046 | 0,0042 | 0,0045 | 96,75% |
| Q5_K_M | 5,851 GB | 0,0078 | 0,0059 | 0,0066 | 96,03% |
| Q4_K_M | 5,028 GB | 0,0254 | 0,0231 | 0,0233 | 93,35% |
| Q4_K_S | 4,801 GB | 0,0289 | 0,0261 | 0,0264 | 93,12% |
| IQ4_XS | 4,581 GB | 0,0277 | 0,0241 | 0,0284 | 93,07% |
| IQ4_NL | 4,793 GB | 0,0333 | 0,0310 | 0,0312 | 92,54% |
| IQ4_XS-imat | 4,562 GB | 0,0350 | 0,0321 | 0,0347 | 92,35% |
| Q3_K_M | 4,124 GB | 0,0882 | 0,0980 | 0,0721 | 88,17% |
| IQ3_M | 3,896 GB | 0,1066 | 0,1060 | 0,1027 | 87,06% |
| IQ3_S | 3,790 GB | 0,1068 | 0,1062 | 0,1103 | 86,86% |
| IQ3_XXS | 3,370 GB | 0,1684 | 0,1676 | 0,1471 | 83,23% |
| Q2_K | 3,282 GB | 0,1941 | 0,1845 | 0,2879 | 82,55% |
| IQ2_M | 3,052 GB | 0,2832 | 0,3063 | 0,2589 | 78,64% |
| IQ2_S | 2,865 GB | 0,3992 | 0,4228 | 0,3809 | 74,83% |
| IQ2_XS | 2,696 GB | 0,4652 | 0,5661 | 0,4389 | 72,95% |
| IQ2_XXS | 2,490 GB | 0,6952 | 0,7837 | 0,6300 | 67,39% |
| IQ1_M | 2,256 GB | 1,1772 | 1,2976 | 1,1383 | 57,23% |
| IQ1_S | 2,116 GB | 1,9046 | 2,0081 | 1,6795 | 47,27% |

Observacion: Q4_K_M e IQ4_XS ofrecen un punto dulce solido (KL ~0,025 con Top-1 superior al 93%). Por debajo de 3 GB, la degradacion es pronunciada (IQ2_M cae al 78,6%).

## Requisitos de hardware
- VRAM estimada: aproximadamente igual al tamano del archivo mas el KV-cache. Q8_0 (8,71 GB) cabe en una GPU de 16 GB con contexto de 32K segun el autor; Q5_K_M (5,85 GB) cabe en 8-12 GB; Q4_K_M (5,03 GB) en 8 GB con contexto moderado.
- GPU recomendadas: RTX 4090 (24 GB) para Q8_0 con contexto largo; RTX 4070/4080 (12-16 GB) para Q5_K_M/Q6_K; RTX 4060 o GPUs de 8 GB para Q4_K_M con contexto corto.
- Cabe en consumer GPU: si, desde 8 GB (Q4_K_M) o incluso 6 GB (Q3_K_M) con reduccion de contexto.
- GPU de datacenter: A100 y H100 soportan sin problema cualquier variante y permiten contextos extensos; la ventaja practica de esta familia es el despliegue en consumer.
- Opciones de despliegue: llama.cpp (`llama-cli`, `llama-server`), Ollama y forks compatibles con GGUF como text-generation-webui o LM Studio.
- Latencia y throughput: no disponibles en la informacion proporcionada; dependen del hardware y de la variante elegida.
- Comando de referencia del autor: `llama-cli -hf Xylolabs/Qwen3-8B-GGUF:Q5_K_M --jinja -c 8192 -ngl 99`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Qwen3-8B-GGUF | 8,19B | 32.768 (hasta 131.072) | 19 variantes GGUF con metricas KL | Apache 2.0 | HF, 26.999 descargas |
| Qwen/Qwen3-8B (original) | 8,19B | 32.768 | safetensors BF16 FP8, GPTQ, AWQ | Apache 2.0 | HF oficial |
| Qwen2.5-7B-Instruct GGUF (repos de terceros) | ~7,6B | 32.768 | GGUF sin metricas publicadas de cuantizacion | Apache 2.0 | HF multiples |
| Llama-3.1-8B-Instruct GGUF | 8,03B | 131.072 | GGUF de terceros | Llama License | HF |

Diferencial de esta propuesta: el autor publica KL y Top-1 por cada variante, algo que rara vez acompanana a los repositorios GGUF comunitarios. Frente a Qwen3-8B original, sacrifica algo de fidelidad (Q8_0: 98,29% Top-1) a cambio de ejecucion CPU/Metal.

## Limitaciones y advertencias
- Los benchmarks publicados miden fidelidad frente a BF16, no rendimiento en tareas (MMLU, HumanEval, etc.); la calidad en uso real es equivalente a Qwen3-8B menos la perdida de cuantizacion.
- Las variantes IQ1 e IQ2 sufren degradacion severa (Top-1 por debajo del 80% desde IQ2_M, y 47,27% en IQ1_S); desaconsejadas para tareas generativas de precision.
- El repo declara solo en y ko; aunque Qwen3 soporta mas de 100 idiomas, la calidad en castellano no esta medida y debe validarse antes de produccion.
- Riesgo de alucinacion tipico de los modelos 8B y del modo thinking activado en tareas abiertas; en tareas sensibles conviene verificar heuristicamente y limitar tool calling.
- El modo thinking consume tokens adicionales; en produccion con restricciones de latencia puede requerir desactivacion via plantilla.
- Licencia Apache 2.0 sin restricciones conocidas para uso comercial, pero el copyright del cuantizador se declara como Jiyong Youn (hletrd), Xylolabs Inc.; conservar el fichero LICENSE.
- Tamano del repo de 79,0 GB: no descargar en bloque, sino el fichero de la variante deseada.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Qwen3-8B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
- Guia del Model Zoo de Xylolabs: https://modelzoo.xylolabs.com/m/qwen3-8b-gguf/
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Organizacion Xylolabs en GitHub: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks detallados y CSV: referenciados como BENCHMARKS.md y accuracy-by-size.csv dentro del propio repositorio.

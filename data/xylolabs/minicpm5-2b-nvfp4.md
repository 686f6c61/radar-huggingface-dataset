# Xylolabs/MiniCPM5-2B-NVFP4

## Resumen

MiniCPM5-2B-NVFP4 es una cuantizacion en formato NVFP4 del modelo openbmb/MiniCPM5-2B, publicada por Xylolabs. Se trata de un checkpoint de pesos de 4 bits (FP4) generados con ModelOpt, pensados para acelerar la inferencia en GPUs NVIDIA sin requerir reentrenamiento del modelo original. El modelo base es un transformer de tipo llama con 2.516.756.480 parametros, orientado a generacion de texto conversacional.

La relevancia de esta publicacion reside en el metodo de cuantizacion empleado: Full-Hessian Block-OBS combinado con GPTQ intra-bloque y grupos de 16 pesos, ademas de escalas FP4 globales compartidas entre proyecciones fusionadas por vLLM. El autor reporta una divergencia minima frente al modelo BF16 en pruebas de generacion greedy y una calidad (KL en WikiText-2 de 0,036 con W4A16) que supera ligeramente a un Q4_K_M estandar de llama.cpp en su conjunto de evaluacion.

El checkpoint ocupa 2,185 GB, lo que lo hace desplegable en GPUs de consumo con suficiente memoria, aunque la aceleracion nativa W4A4 requiere hardware Blackwell. La licencia es Apache 2.0, heredada de la revision upstream fijada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo llama (derivada de openbmb/MiniCPM5-2B) |
| Parametros totales | 2.516.756.480 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el ejemplo de servicio usa `--max-model-len 1024`) |
| Tipos de cuantizacion | NVFP4 (W4A16 y W4A4), grupos de 16 pesos, escalas FP4 globales compartidas |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (compatible con transformers y vLLM) |

## Arquitectura y entrenamiento

El modelo es una cuantizacion del checkpoint openbmb/MiniCPM5-2B fijado en la revision `42433e90dad9`. No se trata de un modelo entrenado desde cero, sino de una compresion post-entrenamiento: los pesos originales en BF16 se convierten a FP4 mediante Full-Hessian Block-OBS y GPTQ intra-bloque con grupos de 16 pesos. Las proyecciones que vLLM fusiona comparten sus escalas FP4 globales, lo que simplifica el despliegue en ese motor de inferencia.

El autor no detalla en la model card la composicion del dataset de calibracion ni el proceso de entrenamiento del modelo base (numero de tokens, RLHF/DPO, etc.); esa informacion corresponderia a la model card upstream de openbmb, que no se incluye en los datos proporcionados. La innovacion tecnica destacable es el esquema de cuantizacion NVFP4 con soporte de kernel `HummingNvFp4LinearKernel` en vLLM 0.34.0 sobre Hopper para GEMM weight-only FP4 con activaciones BF16, y aceleracion nativa W4A4 en Blackwell.

## Capacidades

- Generacion de texto conversacional en formato chat (pipeline `text-generation`, tag `conversational`).
- Generacion de texto general y respuestas multi-turno, segun el uso previsto del modelo base.
- Compatibilidad con `text-generation-inference` y endpoints compatibles (tag `endpoints_compatible`).
- Capacidades especificas de razonamiento, codigo, matematicas, vision o tool calling: no disponibles en la informacion proporcionada (dependen del modelo base upstream, no documentadas aqui).
- Capacidades multilingues: no disponibles.
- No se documenta modo thinking ni etiquetas think en la informacion proporcionada.

## Casos de uso

- Despliegue de bajo coste en produccion: al ocupar 2,185 GB, el checkpoint permite servir un modelo de 2,5B parametros en una unica GPU con memoria limitada, reduciendo el coste por instancia frente a pesos BF16.
- Inferencia en GPUs de consumo: adecuado para prototipos y demos locales en tarjetas con 8-12 GB de VRAM, usando vLLM con `--quantization modelopt_fp4`.
- Chatbots conversacionales ligeros: el pipeline conversacional y el formato chat del modelo base permiten construir asistentes de atencion al cliente o soporte interno con baja latencia.
- Servicio con vLLM y TGI: los tags `text-generation-inference` y `endpoints_compatible` facilitan integrarlo en infraestructuras de serving existentes sin reescribir el stack.
- Evaluacion de tecnicas de cuantizacion: util como referencia para comparar NVFP4 frente a GGUF Q4_K_M en tareas de generacion (el autor incluye comparativas de KL y top-1).
- Aceleracion en Blackwell: en hardware NVIDIA Blackwell se puede aprovechar la ruta W4A4 nativa para maximizar throughput en cargas de generacion de texto.
- Experimentacion academica: modelo pequeno y cuantizado para estudiar el impacto de la cuantizacion FP4 en la calidad de generacion con recursos modestos.

## Benchmarks y rendimiento

Datos reportados por el autor en la model card (auto-KL frente a BF16 en GPU completa; W4A4 con activaciones FP4 simuladas):

| Cuantizacion | Tamano | WikiText-2 KL | Top-1 | Chat KL | Top-1 | Held-out KL | Top-1 | KL medio | Respuestas greedy |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs NVFP4-W4A16 | 2,185 GB | 0,036070 | 90,57% | 0,058705 | 90,27% | 0,054247 | 88,82% | 0,049674 | 23/33 + 6/7 |
| Xylolabs NVFP4-W4A4 | 2,185 GB | 0,127233 | 82,08% | 0,172782 | 82,77% | 0,167827 | 79,66% | 0,155947 | 26/33 + 7/7 |

Comparativa del autor: W4A16 obtuvo 29/40 con KL medio 0,049674 frente a llama.cpp Q4_K_M con 28/40 y KL medio 0,078209. En pruebas de generacion greedy, el numero de tokens coincidentes antes de divergir del BF16 fue de 8 y 3 en dos prompts. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el checkpoint ocupa 2,185 GB en disco; en inferencia se anade la cache KV y overhead del runtime, por lo que se recomienda al menos 4-6 GB de VRAM para contextos cortos.
- GPU recomendadas: NVIDIA Hopper (validado con vLLM 0.34.0 y `HummingNvFp4LinearKernel`) para W4A16; NVIDIA Blackwell para aceleracion nativa W4A4.
- GPU de consumo: cabe en tarjetas con 8 GB o mas (por ejemplo RTX 3060/4060 en adelante), aunque la ruta FP4 nativa depende de la generacion de la GPU.
- Despliegue: vLLM con `--quantization modelopt_fp4` (comando documentado: `vllm serve Xylolabs/MiniCPM5-2B-NVFP4 --quantization modelopt_fp4 --max-model-len 1024`); compatible con transformers y text-generation-inference segun tags.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/MiniCPM5-2B-NVFP4 | 2,52B | no disponible | NVFP4 (W4A16/W4A4) | Apache 2.0 | Hugging Face |
| openbmb/MiniCPM5-2B (base) | 2,52B | no disponible | BF16 | Apache 2.0 | Hugging Face |
| llama.cpp Q4_K_M (referencia del autor) | no disponible | no disponible | GGUF Q4_K_M | no disponible | no disponible |

La comparativa se limita a la referencia incluida por el autor (Q4_K_M de llama.cpp, con KL medio 0,078209 frente a 0,049674 del NVFP4-W4A16). No se dispone de datos de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion FP4 introduce perdida de calidad: el KL medio de 0,049674 (W4A16) y 0,155947 (W4A4) implica divergencia respecto al BF16, mayor en la ruta W4A4.
- La aceleracion nativa W4A4 requiere NVIDIA Blackwell; en Hopper solo se dispone de la ruta weight-only W4A16.
- Solo se validaron dos prompts greedy en la prueba de coherencia del autor; la evidencia empirica de calidad es limitada.
- No se documentan idiomas soportados ni sesgos conocidos; deben consultarse en la model card upstream de openbmb.
- Riesgo de alucinacion inherente a los modelos de lenguaje pequenos, no cuantificado en la informacion disponible.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar la revision upstream fijada y los avisos de atribucion incluidos.
- El contexto maximo no esta documentado; el ejemplo de servicio limita a 1024 tokens, lo que puede ser insuficiente para tareas de contexto largo.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: sin validacion comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/MiniCPM5-2B-NVFP4
- Modelo base upstream: https://huggingface.co/openbmb/MiniCPM5-2B
- Revision upstream fijada: https://huggingface.co/openbmb/MiniCPM5-2B/tree/42433e90dad95123ab87729fd7011e7110629556
- Model card upstream: https://huggingface.co/openbmb/MiniCPM5-2B/blob/42433e90dad95123ab87729fd7011e7110629556/README.md
- Repositorio del autor (referenciado en la card): https://github.com/XylolabsInc/tensix-bfp-gptq

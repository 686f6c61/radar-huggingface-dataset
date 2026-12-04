# RedHatAI/Meta-Llama-3-8B-Instruct-quantized.w8a8

## Resumen

Meta-Llama-3-8B-Instruct-quantized.w8a8 es una version cuantizada a INT8 (pesos y activaciones) del modelo Meta-Llama-3-8B-Instruct de Meta, publicada por Neural Magic (actualmente integrada en Red Hat) bajo el identificador RedHatAI. El objetivo es reducir los requisitos de memoria y aumentar el rendimiento de inferencia sin degradar de forma apreciable la calidad respecto al modelo original en precision BF16.

La cuantizacion W8A8 reduce a la mitad el espacio en disco (de aproximadamente 16 GB a 9,1 GB) y la VRAM necesaria, y aproximadamente duplica el throughput de las multiplicaciones de matrices en GPUs con soporte de kernels INT8. Segun la model card, el modelo obtiene una puntuacion media de 68,66 en OpenLLM v1 frente a 68,54 del modelo sin cuantizar, es decir, practicamente sin perdida de calidad medible.

Esta pensado para casos de uso de chat tipo asistente en ingles, con despliegue en produccion mediante vLLM o transformers. Es relevante para equipos que quieren servir un Llama 3 de 8B en una sola GPU con menor coste de memoria y mayor throughput, manteniendo la licencia Llama 3 del modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Meta-Llama-3) |
| Parametros totales | 8.030.261.248 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base Llama 3 soporta 8.192 tokens) |
| Tipos de cuantizacion | W8A8: pesos INT8 simetricos estaticos por canal, activaciones INT8 simetricas dinamicas por token; GPTQ; lm_head sin cuantizar |
| Idiomas soportados | ingles (unico idioma declarado) |
| Licencia | Llama 3 (llama3) |
| Formato de pesos | safetensors (compressed-tensors), compatible con transformers y vLLM |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only denso de 8.030 millones de parametros, derivado directamente de meta-llama/Meta-Llama-3-8B-Instruct. No se ha reentrenado: la unica transformacion es la cuantizacion post-entrenamiento de los operadores lineales de los bloques del transformer. Las capas de embedding, normalizacion y la cabeza de salida (lm_head) quedan excluidas de la cuantizacion, lo que preserva la precision en la proyeccion final del vocabulario.

La cuantizacion se realizo con el algoritmo GPTQ implementado en la libreria llm-compressor, con un factor de damping del 1 % y un conjunto de calibracion de 256 secuencias de 8.192 tokens aleatorios. Los pesos usan un esquema simetrico estatico por canal de salida y las activaciones un esquema simetrico dinamico por token calculado en tiempo de ejecucion. El resultado se empaqueta en el formato compressed-tensors, que permite a vLLM seleccionar kernels INT8 optimizados. No se aplico RLHF ni DPO adicional en esta version; conserva el ajuste por instrucciones del modelo base de Meta.

## Capacidades

- Generacion de texto conversacional en ingles, orientada a uso tipo asistente.
- Razonamiento general y respuesta a instrucciones heredadas de Llama 3 Instruct.
- Generacion de codigo y resolucion de problemas matematicos basicos e intermedios (capacidades del modelo base).
- Soporte de plantilla de chat con roles system, user y assistant y token de terminacion `<|eot_id|>`.
- Integracion con vLLM, incluido el servidor compatible con la API de OpenAI.
- Inferencia con kernels INT8 que aceleran el calculo matricial en GPUs compatibles.
- No soporta vision, audio, tool calling nativo declarado ni modo de razonamiento explicito en la informacion disponible.

## Casos de uso

- Chat de asistencia en produccion: el modelo gestiona conversaciones multiturno en ingles con la plantilla de chat de Llama 3 y puede servirse con vLLM usando la API compatible con OpenAI, lo que facilita sustituir backends existentes sin reescribir clientes.
- Despliegue en una sola GPU: al ocupar aproximadamente la mitad de VRAM que la version BF16, permite servir el modelo en GPUs de 16-24 GB y reducir coste por instancia en entornos cloud.
- Generacion de codigo asistida: util para autocompletado, explicacion de fragmentos y generacion de tests en pipelines de desarrollo, con latencia menor gracias a los kernels INT8.
- Resumen y reescritura de documentos en ingles: adecuado para procesar lotes de textos cortos y medianos donde el throughput importa mas que la maxima calidad posible.
- Clasificacion y extraccion de informacion: uso del modelo como base para tareas de etiquetado, extraccion de entidades o respuesta a preguntas sobre documentos en ingles.
- Prototipado e investigacion: permite experimentar con un Llama 3 de 8B en hardware modesto, comparando resultados frente al modelo sin cuantizar para validar la perdida de calidad en el dominio propio.
- Backend de agentes simples: aunque no declara tool calling nativo, puede integrarse en bucles de agente que parseen la salida de texto para decidir acciones.

## Benchmarks y rendimiento

| Benchmark | Este modelo (W8A8) | Meta-Llama-3-8B-Instruct (BF16) |
|---|---|---|
| OpenLLM v1 (media) | 68,66 | 68,54 |

No se han publicado en la informacion disponible resultados desglosados por tarea (MMLU, HumanEval, GSM8K) para esta version cuantizada. La model card solo reporta la media agregada de OpenLLM v1.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 9-10 GB en INT8 W8A8 (pesos de 8 GB mas overhead de activaciones y cache KV).
- El modelo BF16 equivalente requiere aproximadamente 16 GB, por lo que la cuantizacion reduce el requisito cerca del 50 %.
- GPUs recomendadas: A100, H100, L40S y cualquier GPU con soporte de kernels INT8 en vLLM. Tambien funciona en RTX 4090 y RTX 3090, donde cabe con holgura.
- Cabe en GPUs de consumo con 12 GB o mas de VRAM (RTX 3060 12 GB, RTX 4070, RTX 4080), siempre que se use un backend que soporte W8A8.
- Opciones de despliegue: vLLM (recomendado, con soporte de compressed-tensors y servidor OpenAI-compatible) y transformers con `AutoModelForCausalLM`. No se garantiza compatibilidad con llama.cpp u Ollama en formato GGUF para esta variante W8A8.
- Throughput: la model card indica aproximadamente 2x de mejora en el calculo de multiplicaciones de matrices frente a BF16 en GPUs con kernels INT8; no se proporcionan cifras absolutas de tokens por segundo ni latencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Calidad reportada |
|---|---|---|---|---|---|
| RedHatAI/Meta-Llama-3-8B-Instruct-quantized.w8a8 | 8,03B | no disponible (base 8.192) | W8A8 INT8 | Llama 3 | OpenLLM v1: 68,66 |
| meta-llama/Meta-Llama-3-8B-Instruct | 8,03B | 8.192 | BF16 | Llama 3 | OpenLLM v1: 68,54 |
| Mistral-7B-Instruct-v0.3 | 7,2B | 32.768 | BF16 | Apache 2.0 | no disponible en esta ficha |
| Qwen2-7B-Instruct | 7,6B | 131.072 | BF16 | Apache 2.0 | no disponible en esta ficha |

La ventaja principal frente al Llama 3 8B original es el menor consumo de memoria y mayor throughput con calidad practicamente identica. Frente a Mistral y Qwen de tamano similar, la diferencia clave es la licencia: Llama 3 impone restricciones de uso comercial que Apache 2.0 no tiene.

## Limitaciones y advertencias

- Solo soporta ingles de forma declarada; el uso en otros idiomas queda fuera del alcance previsto por el autor.
- La cuantizacion INT8 puede introducir degradaciones en tareas especificas no reflejadas en la media de OpenLLM; conviene validar en el dominio propio.
- Riesgo de alucinacion inherente al modelo base Llama 3 8B, especialmente en preguntas factuales y contextos largos.
- Sesgos heredados de los datos de entrenamiento de Llama 3; no se ha realizado un analisis de sesgo especifico para esta version cuantizada.
- La licencia Llama 3 impone restricciones de uso comercial, requisitos de atribucion y limitaciones para empresas con mas de 700 millones de usuarios mensuales.
- El contexto maximo no se documenta en la model card de esta version; se asume el del modelo base (8.192 tokens), pero debe verificarse antes de usarlo en produccion.
- No se declara soporte de tool calling nativo ni de modo de razonamiento explicito.
- El backend recomendado es vLLM; otros backends pueden no aprovechar los kernels INT8 o no cargar el formato compressed-tensors correctamente.

## Enlaces

- Hugging Face: https://huggingface.co/RedHatAI/Meta-Llama-3-8B-Instruct-quantized.w8a8
- Modelo base: https://huggingface.co/meta-llama/Meta-Llama-3-8B-Instruct
- Licencia Llama 3: https://llama.meta.com/llama3/license/
- Paper GPTQ: https://arxiv.org/abs/2210.17323
- Libreria llm-compressor: https://github.com/vllm-project/llm-compressor
- Documentacion de vLLM: https://docs.vllm.ai/en/latest/
- Open LLM Leaderboard: https://huggingface.co/spaces/open-llm-leaderboard/open_llm_leaderboard

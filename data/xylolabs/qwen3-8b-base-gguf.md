# Xylolabs/Qwen3-8B-Base-GGUF

## Resumen

Qwen3-8B-Base-GGUF es una cuantización en formato GGUF del modelo base Qwen3-8B-Base, publicada por Xylolabs. El modelo original lo desarrolla el equipo Qwen de Alibaba, y esta versión empaqueta los pesos en un único fichero Q4_K_M de 5,028 GB pensado para ejecutarse con llama.cpp. El modelo resuelve el problema de desplegar un transformer denso de 8.190 millones de parámetros en hardware de consumo o en GPUs de datacenter con memoria limitada, manteniendo una divergencia baja respecto a los pesos de referencia en BF16.

Se trata de un modelo base, no instruido: no incorpora ajuste por instrucciones ni plantilla de chat, por lo que su uso natural es la continuación de texto y el ajuste fino posterior (fine-tuning) o el desarrollo de aplicaciones que construyan su propio pipeline de prompting. El contexto declarado en la model card es de 32K tokens para el fichero cuantizado. La licencia es Apache 2.0, lo que permite uso comercial sin restricciones adicionales más allá de las del modelo original.

La relevancia de esta ficha está en que combina un modelo de referencia concreto (Qwen3-8B-Base, informe técnico arXiv 2505.09388) con una cuantización medida y documentada: el autor publica métricas de divergencia KL y precisión top-1 frente a BF16, algo poco habitual en repositorios GGUF y útil para decidir si la pérdida de calidad es aceptable en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3), sin mezcla de expertos |
| Parametros totales | 8.190.735.360 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32K tokens (según model card del fichero cuantizado) |
| Tipos de cuantizacion | Q4_K_M (fichero publicado); el autor menciona otras variantes en BENCHMARKS.md pero no se detallan aquí |
| Idiomas soportados | en, ko (según metadatos del Hub) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); pesos de referencia en BF16 |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen3-8B-Base, un transformer denso de la familia Qwen3 con 8.190 millones de parámetros. La información proporcionada no detalla la composición del dataset de entrenamiento, el número de tokens vistos ni si hubo fases de RLHF o DPO; para esos datos hay que remitirse al informe técnico Qwen3 (arXiv 2505.09388) citado en la model card. Al ser un modelo base, no se ha sometido a ajuste por instrucciones ni a alineación conversacional.

La innovación técnica de esta publicación no está en la arquitectura, sino en el proceso de cuantización. El autor indica que la variante Q4_K_M fue actualizada el 2026-12-06 con técnicas OBS/GPTQ, y publica métricas de calidad frente a los pesos BF16 de referencia: divergencia KL de 0,022178 en WikiText-2 con top-1 del 91,779%, y divergencia KL de 0,011114 en un conjunto held-out con top-1 del 94,539%. También se menciona el uso de imatrix (matriz de importancia) en las etiquetas del repositorio, lo que sugiere cuantización guiada por importancia de activaciones.

## Capacidades

- Generación de texto autoregresiva y continuación de texto; es un modelo base, sin modo chat ni instrucciones.
- Razonamiento y conocimiento general heredados del modelo Qwen3-8B-Base original.
- Capacidad de código y matemáticas en tanto que modelo de lenguaje general, aunque sin datos de benchmarks publicados en esta ficha.
- Soporte multilingüe limitado según metadatos: inglés y coreano declarados; el resto de idiomas no está confirmado en la información disponible.
- No se documenta soporte de tool calling ni function calling en esta versión base.
- No se documenta modo thinking ni etiquetas think en esta versión base.
- No se documenta visión ni audio.
- Compatible con endpoints (etiqueta endpoints_compatible) y con el ecosistema llama.cpp.

## Casos de uso

- Ajuste fino específico de dominio: al ser un modelo base con licencia Apache 2.0, se puede partir de él para entrenar tareas concretas (clasificación, extracción, resumen) con datasets propios, sin las restricciones de un modelo instruido.
- Generación de texto asistida en local: con 5 GB de pesos Q4_K_M cabe en una RTX 4090 o 3090 de 24 GB y permite ejecutar continuación de texto en estaciones de trabajo sin conexión.
- Prototipado de pipelines de prompting: útil para investigadores que quieran construir su propia plantilla de instrucciones y evaluar el comportamiento del modelo base antes de pasar a la variante instruida.
- Evaluación de cuantizaciones: las métricas KL y top-1 publicadas permiten usar este fichero como referencia para comparar otras cuantizaciones del mismo modelo en términos de fidelidad frente a BF16.
- Despliegue en entornos con memoria unificada: la model card lista Mac Studio M5 Max/Ultra y DGX Spark con 128 GB o más, lo que facilita ejecución en equipos de escritorio de gama alta con contexto de 32K.
- Servicio de generación de texto en GPU de datacenter: con una H100 de 80 GB o una B200 de 192 GB se puede servir con llama.cpp y contexto completo de 32K, útil para tareas de continuación de documentos largos.
- Investigación en interpretabilidad y análisis lingüístico: al no tener sesgo de alineación conversacional, es adecuado para estudiar distribuciones de probabilidad del modelo base sobre corpus controlados.

## Benchmarks y rendimiento

Los únicos datos publicados en la información disponible son las métricas de fidelidad de la cuantización frente a BF16, no benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.).

| Metrica | Q4_K_M (5,028 GB) |
|---|---|
| WikiText-2 KL | 0,022178 |
| WikiText-2 top-1 | 91,779% |
| Held-out KL | 0,011114 |
| Held-out top-1 | 94,539% |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 5 GB para los pesos Q4_K_M, más overhead de contexto KV; con 32K de contexto el consumo adicional depende de la implementación y de la GPU, pero la model card asocia el fichero a equipos desde 24 GB.
- GPU recomendadas según la model card: RTX 4090 / RTX 3090 (24 GB), RTX 5090 (32 GB), RTX 6000 Ada o 2 x 24 GB (48 GB), H100 (80 GB), RTX PRO 6000 Blackwell (96 GB), B200 (192 GB), B300 (288 GB).
- Cabe en GPU de consumo: sí, en RTX 4090, 3090 y 5090 con contexto de 32K según la tabla del autor.
- Memoria unificada: Mac Studio M5 Max (128 GB), Mac Studio M5 Ultra (256 GB y 512 GB) y DGX Spark (128 GB).
- Opciones de despliegue: llama.cpp (build concreto enlazado en la model card, commit cd959bae99ff4bed22bef2604f45241c09bbb8c8 o posterior), con el binario `llama-completion`. No se documentan vLLM, TGI ni Ollama en la información disponible.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Xylolabs/Qwen3-8B-Base-GGUF (esta ficha) | 8,19B | 32K | GGUF Q4_K_M | Apache 2.0 | Cuantización medida con KL y top-1 |
| Qwen/Qwen3-8B-Base (original) | 8,19B | no disponible en esta ficha | BF16 (safetensors) | Apache 2.0 | Pesos de referencia; requiere más VRAM |
| Otras cuantizaciones GGUF de Qwen3-8B-Base | 8,19B | variable | GGUF | Apache 2.0 | El autor menciona rivales en BENCHMARKS.md, pero no se detallan aquí |

No se dispone de datos de benchmarks de tareas para comparar rendimiento entre estas opciones en la información proporcionada.

## Limitaciones y advertencias

- Es un modelo base: no sigue instrucciones ni mantiene formato conversacional; usarlo como asistente requiere ajuste fino o un pipeline de prompting específico.
- Idiomas declarados limitados a inglés y coreano en los metadatos; el rendimiento en castellano no está verificado en la información disponible.
- Riesgo de alucinación inherente a los modelos de lenguaje; al no estar alineado, puede generar contenido factualmente incorrecto sin señales de calibración.
- Sesgos potenciales heredados del corpus de entrenamiento del modelo original; no se documentan evaluaciones de sesgo en esta ficha.
- La cuantización Q4_K_M introduce una pérdida medible frente a BF16 (KL 0,022 en WikiText-2, top-1 91,779%); para tareas sensibles a la fidelidad conviene evaluar variantes de mayor precisión.
- El contexto de 32K está asociado al fichero cuantizado en la model card; no se confirma si el modelo base soporta contextos mayores.
- La licencia Apache 2.0 permite uso comercial, pero conviene revisar también los términos del modelo original Qwen3-8B-Base y del informe técnico citado.
- El repositorio tiene 0 likes y 1747 descargas en el momento de la consulta; es una publicación de un tercero, no del equipo Qwen, por lo que la garantía de mantenimiento depende del autor.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Qwen3-8B-Base-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B-Base
- Informe técnico Qwen3: https://arxiv.org/abs/2505.09388
- llama.cpp (build referenciado): https://github.com/ggml-org/llama.cpp/tree/cd959bae99ff4bed22bef2604f45241c09bbb8c8
- Repositorio del autor (assets): https://github.com/XylolabsInc/tensix-bfp-gptq
- BENCHMARKS.md del repositorio: https://huggingface.co/Xylolabs/Qwen3-8B-Base-GGUF/blob/main/BENCHMARKS.md

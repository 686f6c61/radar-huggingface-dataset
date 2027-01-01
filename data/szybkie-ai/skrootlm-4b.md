# szybkie-ai/SkrootLM-4B

## Resumen

SkrootLM-4B es un ajuste fino experimental de Qwen3.5-4B publicado por szybkie-ai, con 4.659.865.088 parametros y pesos en 16 bits. El modelo se presenta como un fine-tune multimodal (pipeline image-text-to-text) que emplea una "notacion compacta" de razonamiento antes de responder, es decir, un modo de pensamiento interno que precede a la respuesta final.

Su relevancia actual radica en ser un modelo de 4B entrenado para razonar con una notacion abreviada propia, lo que reduce el coste de tokens de razonamiento respecto a cadenas de pensamiento largas. Al derivar de Qwen3.5-4B conserva el soporte multimodal, la compatibilidad con transformers y el ecosistema de despliegue de la familia Qwen3.5 (vLLM con parser de razonamiento, GGUF, MLX).

La licencia Apache 2.0 permite uso comercial sin restricciones de copyleft. El autor recomienda ejecutarlo con thinking activado, temperature 1.0, top-p 0.95 y top-k 20, y en bfloat16 porque algunos valores exceden el rango de float16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text), derivada de Qwen3.5-4B; detalles internos no disponibles |
| Parametros totales | 4.659.865.088 |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | 65.536 tokens (max-model-len recomendado en vLLM) |
| Tipos de cuantizacion | 16-bit (bfloat16 recomendado); GGUF y MLX 4-bit publicados como repos complementarios |
| Idiomas soportados | no disponible en la model card |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (16-bit); GGUF y MLX 4-bit en repos separados |

## Arquitectura y entrenamiento

El modelo es un fine-tune del modelo base Qwen/Qwen3.5-4B, de aproximadamente 4.660 millones de parametros. La model card no detalla la composicion del dataset de entrenamiento, el numero de tokens utilizados ni si se aplico RLHF o DPO; tampoco describe si el ajuste fue SFT con datos de razonamiento compacto o una combinacion de SFT y preferencias. El pipeline declarado en el Hub es text-generation, aunque los tags incluyen image-text-to-text, lo que indica que el modelo base y/o el fine-tune conservan capacidad de entrada multimodal (imagen y texto).

La innovacion tecnica destacada por el autor es el "pensamiento en notacion compacta": el modelo emite una secuencia abreviada de razonamiento antes de la respuesta, en lugar de una cadena de pensamiento convencional en lenguaje natural. No se especifica la gramatica exacta de esa notacion. El autor recomienda usar el parser de razonamiento `qwen3` en vLLM, lo que sugiere que la notacion compacta se expresa mediante etiquetas think en el formato que espera ese parser. No se documentan tecnicas adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto y razonamiento paso a paso mediante notacion compacta antes de responder.
- Capacidad multimodal heredada del modelo base (entrada de imagen y texto segun los tags del Hub, no detallada en la model card).
- Generacion de codigo: no documentada explicitamente en la model card, pero plausible en la familia Qwen3.5; no disponible como afirmacion verificada.
- Modo de razonamiento ("thinking") activado, con parametros de muestreo recomendados: temperature 1.0, top-p 0.95, top-k 20 y presence penalty 1.5.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible de forma explicita; el modo thinking suguiere capacidad para tareas de varios pasos.
- Capacidades multilingues: no disponibles (el campo de idiomas del Hub esta vacio).
- No se mencionan capacidades de audio ni de generacion de imagen.

## Casos de uso

- Razonamiento con coste reducido de tokens: en pipelines de agentes donde el presupuesto de tokens de razonamiento es critico, la notacion compacta libera ventana de contexto de 65.536 tokens para el historial y las herramientas.
- Evaluacion comparativa de modeos de razonamiento: el autor ofrece un demo en navegador que muestra SkrootLM-4B frente al Qwen3.5-4B base, util para investigar si la notacion compacta mejora o degrada la precision.
- Servicio de inferencia en vLLM: el comando documentado con `--reasoning-parser qwen3` permite desplegarlo como endpoint compatible con la API de OpenAI, con particion entre razonamiento y respuesta final.
- Prototipado local en Mac o estaciones con poca VRAM: el repo MLX 4-bit permite ejecutar el modelo en hardware Apple, y la version GGUF permite hacerlo con llama.cpp u Ollama.
- Pipeline RAG multimodal: dado el pipeline image-text-to-text, puede usarse para responder sobre documentos que combinen texto e imagenes, con el razonamiento interno separado en las etiquetas think.
- Base para ajustes finos propios: los pesos completos de 16 bits publicados y la licencia Apache 2.0 permiten cuantizar o reentrenar sin restricciones legales, algo poco habitual en modelos derivados de familias con licencias restrictivas.
- Analisis de codigo con justificacion abreviada: si se confirma el rendimiento en codigo, la notacion compacta permite explicar decisiones tecnicas con menos tokens en herramientas de revision de código.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Peso completo en 16 bits: 9,3 GB de repositorio, por lo que la inferencia en bfloat16 requiere alrededor de 10-11 GB de VRAM solo en pesos, mas el espacio de la cache KV para el contexto usado.
- Contexto largo: con la ventana maxima de 65.536 tokens, la cache KV crece de forma notable; para exprimir el contexto completo hacen falta GPUs con 24 GB o mas (por ejemplo RTX 4090, L40S, A100/H100).
- Cuantizacion 4-bit (GGUF / MLX): el modelo puede caber en GPUs consumer con 6-8 GB de VRAM en configuraciones 4-bit y contextos moderados, y en Apple Silicon con memoria unificada.
- GPUs recomendadas: A100 40/80 GB o H100 para servido en produccion con contexto largo y lotes grandes; RTX 4090 o L4/L40S para cargas menores; vLLM como motor principal.
- Opciones de despliegue: vLLM (`--reasoning-parser qwen3`), transformers en bfloat16, llama.cpp/Ollama/LM Studio con la version GGUF, MLX con la version 4-bit, y TGI por compatibilidad con transformers (no verificado).
- Latencia y throughput: no disponibles en la informacion proporcionada.
- Advertencia de precision: no usar float16, ya que algunos valores exceden su rango; usar bfloat16 o una cuantizacion explicita.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Multimodal | Formato | Disponibilidad |
|---|---|---|---|---|---|---|
| SkrootLM-4B | 4,66 B | 65.536 | Apache 2.0 | Si (tags image-text-to-text) | safetensors 16-bit, GGUF, MLX 4-bit | Hugging Face |
| Qwen3.5-4B (base) | ~4 B | no disponible en esta ficha | no disponible en esta ficha | Si (segun tags) | safetensors | Hugging Face |
| Otros modelos de ~4 B con razonamiento | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa se limita al modelo base, ya que no se dispone de datos de benchmark ni de especificaciones de alternativas en la informacion proporcionada. Frente al base, SkrootLM-4B anade la notacion compacta de razonamiento y parametros de muestreo recomendados, pero no hay evidencia publicada de ganancias de precision.

## Limitaciones y advertencias

- Modelo experimental: el autor lo etiqueta explicitamente como fine-tune experimental y no publica evaluaciones; no conviene usarlo en produccion critica sin validacion propia.
- Riesgo de alucinacion: no hay datos de evaluacion de fidelidad ni de tasas de alucinacion; el razonamiento en notacion compacta, ademas, es menos auditable por humanos que una cadena de pensamiento en lenguaje natural.
- Idiomas: el campo de idiomas del Hub esta vacio y la model card no los detalla; el rendimiento en espanol no esta verificado.
- Precisión numerica: los pesos no son seguros en float16 por desbordamiento de algunos valores; usar bfloat16.
- Muestreo obligado: la recomendacion de temperature 1.0, top-p 0.95, top-k 20 y presence penalty 1.5 indica que el modelo no esta pensado para decodificacion greedy o determinista; ajustar esos parametros puede degradar la calidad.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero la licencia enlazada es la del modelo base Qwen3.5-4B; conviene revisar que no haya condiciones adicionales en el repo del base.
- Adopcion baja: 97 descargas y 1 like en el momento de la consulta, sin comunidad ni soporte conocidos.
- Sin resultados de benchmarks ni de throughput: las decisiones de despliegue deberan basarse en pruebas propias.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/szybkie-ai/SkrootLM-4B
- Version GGUF: https://huggingface.co/szybkie-ai/SKROOT-LM-4B-GGUF
- Version MLX 4-bit: https://huggingface.co/szybkie-ai/SKROOT-LM-4B-MLX-4bit
- Demo en navegador: https://www.szybkie.ai/en/skroot-lm/
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen3.5-4B/blob/main/LICENSE

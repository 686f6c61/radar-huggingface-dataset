# richardyoung/Qwen2.5-7B-Instruct-heretic1x-code-GGUF

## Resumen

Qwen2.5-7B-Instruct-heretic1x-code-GGUF es una cuantizacion en formato GGUF de un derivado del modelo Qwen2.5-7B-Instruct, publicado por el usuario richardyoung en Hugging Face. El modelo base es richardyoung/Qwen2.5-7B-Instruct-heretic1x-code, una variante "heretic" y "abliterated" del instructivo original de Alibaba Qwen, lo que implica que se ha aplicado una tecnica de modificacion de pesos orientada a eliminar el comportamiento de rechazo (refusal) aprendido durante el alineamiento. Sobre esa base se ha realizado un ajuste adicional orientado a codigo, segun indica el sufijo "code" del nombre.

El resultado es un modelo de 7.615.616.512 parametros (aproximadamente 7,6 mil millones) con arquitectura transformer densa, distribuido en cuantizaciones GGUF para su uso con llama.cpp, Ollama y otros runners compatibles. El repositorio ocupa 32,3 GB e incluye multiples niveles de cuantizacion, generados con la tecnica imatrix segun las etiquetas del autor.

La relevancia de esta ficha radica en su caracter de modelo "uncensored" para investigacion: elimina las restricciones de rechazo del modelo original, lo que lo hace util para estudiar comportamientos del alineamiento, pero tambien plantea riesgos claros de seguridad y responsabilidad en produccion. El acceso esta restringido (gated) y requiere aceptar condiciones en Hugging Face. La licencia declarada es Apache 2.0, heredada del Qwen2.5 original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Qwen2.5-7B-Instruct) |
| Parametros totales | 7.615.616.512 (aproximadamente 7,6 B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (el Qwen2.5-7B-Instruct original soporta 32.768 tokens nativos, ampliables; no confirmado para esta variante) |
| Tipos de cuantizacion | GGUF con multiples niveles generados mediante imatrix (niveles concretos no especificados en la informacion) |
| Idiomas soportados | Ingles (segun etiqueta del repositorio); el modelo base Qwen2.5 soporta multiples idiomas, no confirmado para esta variante |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); el modelo base en safetensors esta en el repo richardyoung/Qwen2.5-7B-Instruct-heretic1x-code |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen2.5-7B-Instruct: un transformer decoder-only denso con atencion por consultas agrupadas (GQA), normalizacion RMSNorm y activacion SwiGLU, disenado originalmente por Alibaba Qwen. Sobre ese modelo se aplico primero una tecnica "heretic" o "abliterated", que modifica los pesos para suprimir la direccion de rechazo aprendida durante el alineamiento por RLHF, sin reentrenar desde cero. Posteriormente se realizo un ajuste adicional orientado a codigo, segun el sufijo del nombre.

No se dispone en la informacion proporcionada de detalles sobre el numero de tokens de entrenamiento, la composicion del dataset de ajuste ni si se emplearon tecnicas como DPO o RLHF en la fase "code". La generacion de las cuantizaciones GGUF se realizo con imatrix, una tecnica que calibra la cuantizacion usando una matriz de importancia derivada de un corpus de calibracion, lo que suele mejorar la calidad respecto a cuantizaciones sin calibracion a igualdad de bits.

## Capacidades

- Generacion de texto conversacional multi-turno, heredada del Qwen2.5-7B-Instruct.
- Generacion y asistencia en codigo, reforzada por el ajuste "code" del modelo base.
- Razonamiento y matematicas de nivel medio, propio de un modelo de 7 B.
- Comportamiento sin rechazo (uncensored): responde a peticiones que el modelo original rechazaria, lo que es relevante para investigacion sobre alineamiento.
- Soporte de tool calling y function calling: probable por herencia del Qwen2.5-Instruct, no confirmado explicitamente para esta variante.
- Capacidades multilingues: el Qwen2.5 original es multilingue, pero la etiqueta del repositorio solo declara ingles; no confirmado.
- Sin capacidades de vision ni audio (modelo puramente de texto).

## Casos de uso

- Investigacion sobre alineamiento y refusal: permite estudiar como la supresion de la direccion de rechazo afecta a las respuestas del modelo en dominios sensibles, comparando con el Qwen2.5-7B-Instruct original en experimentos controlados.
- Evaluacion de tecnicas de abliteration: sirve como caso de estudio para medir la degradacion de capacidades (MMLU, HumanEval) tras la modificacion de pesos, frente al modelo base sin modificar.
- Desarrollo de asistentes de codigo en local: las cuantizaciones GGUF permiten ejecutarlo con llama.cpp u Ollama en equipos sin GPU dedicada, para autocompletado y explicacion de codigo en entornos de desarrollo personales.
- Prototipado rapido de chatbots: su formato GGUF y compatibilidad con Ollama facilitan desplegar un asistente conversacional en una maquina de sobremesa para pruebas de concepto.
- Generacion de texto creativo sin filtros: util en investigacion sobre sesgos y en tareas creativas donde el rechazo del modelo original resulta un obstaculo, siempre en entornos controlados.
- Analisis de robustez de filtros de seguridad: empleado como modelo adversario para probar sistemas de moderacion y clasificadores de contenido en pipelines de investigacion.
- Fine-tuning posterior sobre la base safetensors: el modelo base sin cuantizar permite ajustes adicionales con LoRA para dominios especificos antes de recuantizar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 4-5 GB en cuantizacion Q4_K_M, 6-7 GB en Q6_K y 8-9 GB en Q8_0 (estimacion orientativa para un modelo de 7,6 B; los niveles exactos publicados no se detallan en la informacion).
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070/4080/4090 para cuantizaciones altas; A100 o H100 solo si se busca throughput elevado con batching.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas en cuantizaciones Q4, y en 12-16 GB para cuantizaciones mayores.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, y servidores compatibles con GGUF como llama-cpp-python; vLLM y TGI no soportan GGUF de forma nativa generalizada, por lo que para esos runners habria que usar el modelo base en safetensors.
- Latencia y throughput: no disponibles en la informacion proporcionada; en una RTX 4090 con Q4 se puede esperar un rendimiento interactivo (decenas de tokens por segundo), pero no hay datos confirmados.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen2.5-7B-Instruct-heretic1x-code-GGUF (este) | 7,6 B | No disponible | Apache 2.0 | GGUF | Variante uncensored con ajuste de codigo, acceso restringido |
| Qwen2.5-7B-Instruct (original) | 7,6 B | 32.768 tokens nativos | Apache 2.0 | safetensors, GGUF | Modelo de referencia con alineamiento estandar |
| Qwen2.5-Coder-7B-Instruct | 7,6 B | 32.768 tokens nativos | Apache 2.0 | safetensors, GGUF | Especializado en codigo, con alineamiento intacto |
| Llama-3.1-8B-Instruct | 8 B | 128.000 tokens | Llama 3.1 Community License | safetensors, GGUF | Alternativa de tamano similar con contexto mucho mayor |

## Limitaciones y advertencias

- Modelo uncensored: la supresion del rechazo elimina barreras de seguridad, por lo que puede generar contenido danino, ilegal o sesgado. No apto para produccion orientada al publico sin capas de moderacion externas.
- Riesgo elevado de alucinacion: como todo modelo de 7 B, y potencialmente agravado por la modificacion de pesos, que puede degradar capacidades de razonamiento y veracidad.
- Idiomas: solo se declara ingles; el multilingueismo del Qwen2.5 original puede haberse visto afectado por el ajuste y no esta confirmado.
- Contexto: no se confirma la longitud de contexto soportada tras las modificaciones; conviene verificar antes de usarlo con prompts largos.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias y el acceso esta restringido (gated), lo que implica aceptar terminos adicionales en Hugging Face.
- La naturaleza "abliterated" puede introducir artefactos en la coherencia y en el seguimiento de instrucciones; se recomienda evaluar con benchmarks propios antes de cualquier uso serio.
- No usar en aplicaciones medicas, legales o financieras sin supervision humana.

## Enlaces

- Hugging Face (GGUF): https://huggingface.co/richardyoung/Qwen2.5-7B-Instruct-heretic1x-code-GGUF
- Modelo base (safetensors): https://huggingface.co/richardyoung/Qwen2.5-7B-Instruct-heretic1x-code
- Qwen2.5-7B-Instruct original: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
- Repositorio llama.cpp: https://github.com/ggml-org/llama.cpp
- Ollama: https://ollama.com
- Paper referenciado en las etiquetas (arxiv:2612.06691): https://arxiv.org/abs/2612.06691

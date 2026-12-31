# PhysShell/Huihui-Qwen4-35B-A3B-abliterated

## Resumen

Huihui-Qwen4-35B-A3B-abliterated es una version "abliterada" (sin mecanismos de rechazo) del modelo Qwen/Qwen4-35B-A3B, publicada por el usuario PhysShell en Hugging Face. Se trata de un modelo multimodal de tipo image-text-to-text con arquitectura MoE (Mixture of Experts), segun indica el tag `qwen4_moe`, y con un total de 56.823.261.843 parametros en los pesos. El proceso de abliteration elimina las direcciones de activacion asociadas a los rechazos, de modo que el modelo responde a peticiones que el modelo base declinaria.

La relevancia de esta ficha radica en que documenta una variante no oficial de un modelo Qwen de cuarta generacion, distribuida bajo licencia Apache 2.0 y con un pipeline de vision-lenguaje. El repositorio pesa 136,5 GB e incluye un directorio `abliterated-patch-all` con ficheros de parche que permiten ajustar la intensidad de la ablacion sobre las capas 0-39 del modelo base. No se dispone de informacion sobre la longitud de contexto, los idiomas soportados ni los datos de entrenamiento en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (tag `qwen4_moe`), transformer multimodal image-text-to-text |
| Parametros totales | 56.823.261.843 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; se menciona uso con Ollama) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo deriva de Qwen/Qwen4-35B-A3B, un modelo MoE multimodal de Qwen con capacidad de procesar imagen y texto. La arquitectura concreta (numero de expertos, capas, mecanismo de atencion) no se detalla en la informacion disponible; el tag `qwen4_moe` confirma la naturaleza MoE y el pipeline `image-text-to-text` confirma el soporte multimodal. El numero de parametros totales reportado por los metadatos del Hub es de 56.823.261.843, aunque el nombre del modelo indica 35B-A3B, lo que sugiere 35.000 millones de parametros totales y 3.000 millones activos; esta discrepancia no se aclara en la model card.

El entrenamiento original de Qwen4-35B-A3B no se describe en la informacion proporcionada. La modificacion realizada por el autor consiste en una ablitation (eliminacion de direcciones de rechazo) aplicada sobre las capas 3-31 (indexadas desde 0), segun la nota de la model card. El directorio `abliterated-patch-all` contiene ficheros de parche para las capas 0-39 que permiten ajustar manualmente la fuerza de la ablacion, y no puede cargarse ni ejecutarse directamente. No se indica si hubo RLHF, DPO ni datos de entrenamiento adicionales.

## Capacidades

- Generacion de texto conversacional en formato chat.
- Procesamiento de imagen y texto (pipeline image-text-to-text).
- Razonamiento con modo de pensamiento: el codigo de ejemplo de la model card detecta etiquetas think y contabiliza los tokens de pensamiento.
- Capacidad de respuesta sin rechazos (uncensored) gracias a la ablacion.
- Soporte de tool calling y agentes: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible.
- Capacidades de audio: no disponible.

## Casos de uso

- Investigacion sobre seguridad y alineacion: el modelo permite estudiar el comportamiento de un LLM sin mecanismos de rechazo, comparando sus respuestas con las del modelo base Qwen4-35B-A3B para analizar que direcciones de activacion controlan los rechazos.
- Generacion de contenido creativo sin filtros: para proyectos editoriales o de ficcion que requieren respuestas sin censura automatica, siempre que el operador asuma la responsabilidad legal y etica del contenido generado.
- Analisis de imagen y texto en entornos controlados: al ser un modelo image-text-to-text, puede usarse para describir imagenes o responder preguntas sobre ellas en pipelines internos donde no se apliquen politicas de moderacion del proveedor.
- Evaluacion de robustez de filtros: integrado en un banco de pruebas para medir como los sistemas de moderacion externos detectan contenido generado por modelos abliterados.
- Experimentos de ajuste de ablacion: los parches de `abliterated-patch-all` permiten a investigadores variar la fuerza de la ablacion por capas y estudiar el compromiso entre utilidad y rechazo.
- Despliegue local con Ollama: la model card indica que puede ejecutarse con `ollama run huihui_ai/Qwen4-abliterated`, lo que facilita pruebas en estaciones de trabajo con GPU consumer.
- Generacion de codigo y matematicas: no hay evidencia en la informacion proporcionada de que el modelo mantenga estas capacidades tras la ablacion; debe validarse empiricamente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Con 56.823.261.843 parametros, en bfloat16 los pesos ocuparian aproximadamente 113,6 GB; en cuantizacion de 8 bits, unos 56,8 GB; en 4 bits, unos 28,4 GB (estimaciones calculadas a partir del numero de parametros, no publicadas por el autor).
- GPU recomendadas: no disponible en la informacion proporcionada. Por tamano, un despliegue en precision completa requeriria multiples GPU de clase A100/H100 de 80 GB; en cuantizacion 4 bits podria caber en una RTX 4090 de 24 GB solo si el modelo activo y el overhead lo permiten, lo cual no esta confirmado.
- Cabe en GPU consumer: no confirmado; la model card menciona Ollama, pero no especifica requisitos de VRAM.
- Opciones de despliegue: transformers (codigo de ejemplo con `AutoModelForCausalLM`, `bfloat16` y `device_map="auto"`), Ollama (`huihui_ai/Qwen4-abliterated`). No se mencionan vLLM, TGI ni llama.cpp.
- Latencia y throughput estimados: no disponible. El codigo de ejemplo incluye un `TextStreamer` personalizado que mide latencia del primer token y tokens por segundo, pero no se publican valores.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Huihui-Qwen4-35B-A3B-abliterated | 56.823.261.843 (total) | no disponible | apache-2.0 | Variante abliterada, multimodal, sin rechazos |
| Qwen/Qwen4-35B-A3B | no disponible | no disponible | no disponible | Modelo base original, con rechazos |
| Otras variantes abliteradas de huihui-ai | no disponible | no disponible | no disponible | La model card referencia `huihui-ai/Huihui-Qwen4-35B-A3B-abliterated` y `huihui_ai/Qwen4-abliterated` en Ollama |

No se dispone de datos de rendimiento ni de contexto para establecer una comparativa cuantitativa con alternativas de la misma categoria.

## Limitaciones y advertencias

- La ablacion elimina los rechazos, por lo que el modelo puede generar contenido danino, ilegal o eticamente problematico; el operador debe implementar moderacion externa si lo despliega en produccion.
- La ablacion solo se aplico a las capas 3-31 (indexadas desde 0); el comportamiento en el resto de capas no esta documentado.
- Existe una discrepancia entre el nombre del modelo (35B-A3B) y el numero de parametros reportado por el Hub (56.823.261.843), lo que dificulta estimar requisitos de hardware con precision.
- El repositorio pesa 136,5 GB, lo que implica costes significativos de almacenamiento y descarga.
- No se dispone de informacion sobre idiomas soportados, longitud de contexto ni sesgos conocidos.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias sobre el comportamiento del modelo tras la ablacion.
- El directorio `abliterated-patch-all` contiene parches que no pueden cargarse directamente; su uso requiere seguir el README especifico.
- Riesgo de alucinacion: no evaluado en la informacion disponible; al ser una modificacion no oficial, no hay garantias de calidad respecto al modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/PhysShell/Huihui-Qwen4-35B-A3B-abliterated
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio de abliteration: https://github.com/Sumandora/remove-refusals-with-transformers
- README de parches: https://huggingface.co/huihui-ai/Huihui-Qwen4-35B-A3B-abliterated/blob/main/abliterated-patch-all/README-safetensors-patch.md
- Directorio de parches: https://huggingface.co/huihui-ai/Huihui-Qwen4-35B-A3B-abliterated/tree/main/abliterated-patch-all
- Ollama: https://ollama.com/huihui_ai/Qwen4-abliterated
- Repositorio de Ollama: https://github.com/ollama/ollama/releases

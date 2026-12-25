# reaperdoesntknow/Disctil-Qwen3-1.7B

## Resumen
Disctil-Qwen3-1.7B es un ajuste fino por SFT de reaperdoesntknow/DiStil-Qwen3-1.7B-uncensored, a su vez derivado de la familia Qwen3 de 1.7B. Lo publica reaperdoesntknow, cuenta de investigacion asociada a Convergent Intelligence LLC, y se presenta como el nodo refinado con "Discrepancy Calculus" (DISC) dentro de una cadena de destilacion propia denominada DistilQwen. El problema que aborda es el de la destilacion de conocimiento de un profesor mayor (Qwen3-30B-A3B) hacia una variante de 1.7B de marca y orientada a despliegue en borde, legitimando un ajuste adicional de tipo SFT sobre un modelo base ya destilado.

El repositorio ocupa 4.1 GB en safetensors, declara 2.031.739.904 parametros y emplea Transformers, TRL (v0.29.1), PyTorch 2.10.0+cu128, Datasets 4.0.0 y Tokenizers 0.22.2. La ficha del autor no proporciona datos de contexto, idiomas ni licencia, lo que condiciona su evaluacion. Es relevante ahora como artefacto de estudio de destilacion a escala 1.7B con formato de dialogos multi-turno, pero tambien como ejemplo de model card con afirmaciones teoricas y metadatos incompletos que conviene contrastar antes de usar en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivado de Qwen3 (no disponible el detalle interno) |
| Parametros totales | 2.031.739.904 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en BF16 segun la metainformacion del portafolio) |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Modelo base | reaperdoesntknow/DiStil-Qwen3-1.7B-uncensored |
| Metodo de entrenamiento | SFT (TRL 0.29.1) |
| Tamano del repositorio | 4.1 GB |

## Arquitectura y entrenamiento
El modelo es un fine-tuning supervisado (SFT) de reaperdoesntknow/DiStil-Qwen3-1.7B-uncensored, que a su vez procede de una destilacion de conocimiento desde Qwen3-30B-A3B segun describe el autor en la seccion del portafolio DistilQwen. El ajuste se ejecuto con TRL 0.29.1 sobre Transformers 5.0.0, PyTorch 2.10.0+cu128, Datasets 4.0.0 y Tokenizers 0.22.2. La model card menciona explicitamente etiquetas think de Qwen3 dentro de la cadena general DistilQwen, pero no documenta los datos de entrenamiento concretos de este nodo (numero de tokens, composicion, mezcla de dialogos, ni uso de RLHF o DPO, que no se reportan).

La model card introduce un marco matemático propio, Discrepancy Calculus, con un operador de discrepancia definido como limite de una integral media local, y referencia un teorema de meta-discrepancia (Th. 11.15) que justificaria no aplicar optimizacion "suave" clasica al espacio de pesos. Este marco procede de un articulo "On the Formal Analysis of Discrepancy Calculus" (CIx, 2026). No hay evidencia verificable en la informacion proporcionada de que ese procedimiento haya dado lugar a modificaciones de arquitectura o de decodificacion concretas; todo lo descrito es una justificacion metodologica.

## Capacidades
- Generacion de texto conversacional multi-turno: el ejemplo de la model card usa el pipeline de Transformers con la lista de mensajes [{role, content}], indicando soporte del formato de dialogo.
- Destilacion de capacidades de un profesor mayor (Qwen3-30B-A3B) segun la cadena de la coleccion DistilQwen.
- Orientacion a despliegue en borde ("edge") y a inferencia en CPU o GPU pequena, segun las etiquetas del repositorio.
- Posible modo de razonamiento o etiquetas think, heredado de la serie Qwen3, mencionado en la ficha del portafolio.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades agente y multi-step: no disponible.
- Vision, audio o multimodal: no disponible.
- Idiomas soportados: no disponibles.

## Casos de uso
- Prototipado conversacional en local: cargando el modelo con transformers.pipeline("text-generation", device="cuda"), se puede montar un asistente de chat pequeño que quepa en una GPU de 6 a 8 GB en BF16 o en cuantizacion posterior, util para pruebas rapidas del pipeline antes de pasar a un modelo mayor.
- Despliegue en borde o dispositivos con recursos limitados: con 2.031.739.904 parametros, el modelo es candidato a ejecutarse en portatiles o mini-PCs con GPU integrada mediante llama.cpp u Ollama, previa conversion a GGUF (no se publica formato cuantizado, habria que generarlo).
- Estudio de destilacion y SFT: el repositorio es un punto intermedio de una cadena de destilacion documentada en "Structure Over Scale" (DOI 10.57967/hf/8165), util para reproducir ablaciones de profesor y metodo.
- Evaluacion de model cards no estandarizadas: el repositorio documenta un marco de "Discrepancy Calculus" sin detalles verificables; puede usarse como caso de estudio de como auditar metadatos incompletos de licencia e idiomas en el Hub.
- Generacion de respuestas encadenadas a partir de un primer turno: el ejemplo de la model card propone preguntas abiertas del tipo "si pudieras elegir viajar al pasado o al futuro una sola vez"; sirve para evaluar coherencia de respuestas largas sin necesidad de planificar agentes.
- Microservicios de texto con inferencia rapida en CUDA: al soportar text-generation-inference y ethernet endpoints (etiqueta endpoints_compatible), puede servirse en TGI o vLLM para pruebas de carga internas, aunque el contexto real no esta documentado y habria que medirlo.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye tablas de MMLU, HumanEval, GSM8K ni comparativas con los otros nodos de la coleccion; solo cita descargas en el Hub (2.154 descargas del repositorio proporcionado).

## Requisitos de hardware
- VRAM estimada en BF16: 2.031.739.904 parametros x 2 bytes = 4,06 GB solo de pesos, mas cache KV; con overhead, del orden de 5 a 6 GB para uso conversacional corto.
- VRAM estimada en cuantizacion 4 bits: del orden de 1,2 a 1,5 GB de pesos mas overhead, aunque el repo no publica GGUF y habria que generarlo.
- GPU recomendadas: A100 40/80 GB, H100 80 GB (holgadas), RTX 4090 24 GB, RTX 3090 24 GB; tambien cabe en RTX 4060 Ti 16 GB y 4070 12 GB sin problemas en BF16.
- Cabe en GPU de consumo: si, en cualquier GPU con 6 GB o mas en BF16; en 4 bits, en GPUs integradas o de 4 GB.
- Opciones de despliegue: transformers, text-generation-inference (etiqueta text-generation-inference) y vLLM (al ser un transformer estandar); llama.cpp u Ollama requieren conversion a GGUF manual.
- Latencia y throughput: no disponibles; no hay medidas publicadas.
- Hardware declarado para la serie DistilQwen en la model card: H100.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Descargas reportadas | Notas |
|---|---|---|---|---|---|
| Disctil-Qwen3-1.7B (este) | 2.031.739.904 | no disponible | no disponible | 2.154 | SFT sobre DiStil-Qwen3-1.7B-uncensored |
| Qwen3-1.7B-Coder-Distilled-SFT | no disponible | no disponible | no disponible | 1.677 | Mismo autor; orientado a codigo |
| Qwen3-1.7B-Thinking-Distil | no disponible | no disponible | no disponible | 1.903 | Mismo autor; orientado a razonamiento |
| DiStil-Qwen3-1.7B-uncensored | no disponible | no disponible | no disponible | 1.602 | Modelo base de este nodo, BF16 |
| TopologicalQwen | no disponible | no disponible | no disponible | 1.974 | Mismo autor; metodologia distinta |

Comparativa con modelos de la competencia (por ejemplo, Qwen3-1.7B oficial o destilaciones comunitarias de Llama): no disponible en la informacion proporcionada, al no haber datos de contexto, licencia ni benchmarks de ninguno de los modelos listados.

## Limitaciones y advertencias
- Licencia no disponible: la model card solo indica "licence: license" en el frontmatter, sin texto legal; no es seguro asumir uso comercial.
- Idiomas no declarados: no se puede garantizar un buen comportamiento en castellano ni en otros idiomas sin evaluacion propia.
- Longitud de contexto no documentada: aunque la serie Qwen3 suele soportar contextos largos, no hay dato confirmado para este nodo.
- Procedencia "uncensored": el modelo base es una variante sin censura de la cadena DiStil; puede producir contenido no filtrado y requiere moderacion adicional en produccion.
- Afirmaciones matematicas no verificadas: el marco "Discrepancy Calculus" y el teorema de meta-discrepancia no cuentan con implementacion publica ni resultados de ablacion en la informacion disponible; no deberian asumirse como mejoras demostradas de rendimiento.
- Sin benchmarks ni evaluaciones de seguridad: no hay datos de alucinacion, sesgos ni toxicidad.
- Etiqueta generated_from_trainer y formato SFT: el modelo responde en formato de chat, pero la ficha no detalla la plantilla exacta de turnos ni si conserva el modo de razonamiento con etiquetas think.
- Repositorio de 4.1 GB para 2.03B parametros implica pesos en BF16 y posiblemente ficheros auxiliares; la conversion a cuantizaciones ligeras no esta disponible de origen.
- Riesgo de sobreajuste al conjunto SFT: no se reportan curvas de perdida ni evaluacion posterior; en la model card solo aparece el enlace al TensorBoard del autor.

## Enlaces
- Hugging Face: https://huggingface.co/reaperdoesntknow/Disctil-Qwen3-1.7B
- Modelo base: https://huggingface.co/reaperdoesntknow/DiStil-Qwen3-1.7B-uncensored
- Coleccion DistilQwen: https://huggingface.co/collections/reaperdoesntknow/distilqwen-69bf40ec669117e3f069ef1c
- Repositorio TRL: https://github.com/huggingface/trl
- Paper "Structure Over Scale" (DOI 10.57967/hf/8165): https://doi.org/10.57967/hf/8165
- Paper "Three Teachers to Dual Cognition" (DOI 10.57967/hf/8184): https://huggingface.co/reaperdoesntknow/DualMind_Methodolgy
- Paper "Discrepancy Calculus" (DOI 10.57967/hf/8194): https://huggingface.co/reaperdoesntknow/Discrepancy_Calculus
- Modelo destacado de la coleccion: https://huggingface.co/reaperdoesntknow/Qwen3-1.7B-Coder-Distilled-SFT
- Otros nodos: https://huggingface.co/reaperdoesntknow/TopologicalQwen, https://huggingface.co/reaperdoesntknow/Qwen3-1.7B-Thinking-Distil, https://huggingface.co/reaperdoesntknow/DistilQwen3-1.7B-uncensored, https://huggingface.co/reaperdoesntknow/Qwen3-1.7B-Distilled-30B-A3B

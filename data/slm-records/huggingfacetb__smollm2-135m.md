# SLM-Records/HuggingFaceTB__SmolLM2-135M

## Resumen

SmolLM2-135M es el miembro mas pequeno de la familia SmolLM2, un conjunto de modelos de lenguaje compactos desarrollados por Hugging Face junto con un grupo de colaboradores academicos. Esta variante concreta es un duplicado alojado en el repositorio SLM-Records del checkpoint base HuggingFaceTB/SmolLM2-135M. Con 134.515.008 parametros y una longitud de contexto base de 8.192 tokens, esta disenado para ejecutarse en dispositivos con recursos muy limitados, incluidos moviles y CPUs sin GPU dedicada.

El modelo resuelve el problema de disponer de un generador de texto autonomo y ligero para tareas de autocompletado, clasificacion, extraccion y prototipado, sin los requisitos de memoria de modelos de miles de millones de parametros. Se entrena sobre 2 billones de tokens y esta publicado bajo licencia Apache 2.0, lo que facilita su integracion comercial.

Es relevante ahora porque el trabajo de Hugging Face se centra en demostrar que una buena curatoria de datos permite que modelos de 135M parametros compitan con modelos previos del mismo tamano en tareas de conocimiento y razonamiento, y porque su peso minimo lo convierte en una opcion practica para inferencia en local y experimentacion rapida.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder |
| Parametros totales | 134.515.008 |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | 8.192 tokens (según la evaluate SmolLM2-135M-8k del autor; no confirmado en la ficha del repositorio duplicado) |
| Tipos de cuantizacion | no disponible (solo se documenta ejecucion en precision completa y bfloat16/float16) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura transformer decoder de tipo llama (familia de configuracion llama en transformers), en precision bfloat16 durante el entrenamiento. Se entrena con 2 billones de tokens a partir de una mezcla de datasets diversos: FineWeb-Edu, DCLM y The Stack, junto con datasets filtrados propios que el autor menciona pero no detalla. El entrenamiento se realizo con 64 GPUs H100 y el framework nanotron de Hugging Face.

Para la version instructiva, de la que deriva este checkpoint, se aplica primero un ajuste supervisado (SFT) con datasets publicos y propios, y despues Direct Preference Optimization (DPO) usando UltraFeedback. El autor menciona ademas que el modelo instructivo soporta reescritura de texto, resumen y function calling, aunque esta ultima capacidad se indica expresamente solo para la variante de 1.7B. No se documentan tecnicas como decodificacion especulativa ni atencion lineal en esta informacion.

## Capacidades

- Generacion de texto en ingles con completado de secuencias.
- Capacidades basicas de razonamiento y conocimiento, mejoradas respecto a SmolLM1.
- Seguimiento de instrucciones en la variante instructiva (IFEval de 29,9 frente a 17,2 del modelo anterior).
- Reescritura de texto y resumen segun el autor.
- Aritmetica muy limitada: GSM8K de 1,4 en 5-shot, practicamente incapaz de resolver problemas de matematicas de varios pasos.
- No se documenta soporte de vision, audio ni tool calling para esta variante de 135M.
- No se documenta modo de pensamiento ni etiquetas think en la model card.
- Sin capacidad multilingue declarada: el unico idioma soportado es ingles.

## Casos de uso

- Autocompletado de texto y generacion de borradores en local: con 134,5M de parametros y pesos safetensors de tamano reducido, el modelo cabe en un movil o en una CPU y puede usarse para asistencia de escritura sin conexion, aunque la calidad sera limitada.
- Clasificacion y etiquetado de texto en pipelines de bajo coste: el modelo puede generar etiquetas o respuestas cortas como paso previo a modelos mayores, aprovechando su baja latencia.
- Prototipado rapido de aplicaciones de lenguaje: sirve para validar pipelines con transformers, TGI o endpoints compatibles antes de escalar a variantes de 360M o 1.7B, manteniendo la misma API.
- Extraccion de campos estructurados simples: en tareas de relleno de plantillas o generacion de JSON corto, su ventana de 8.192 tokens permite procesar documentos medianos en memoria minima.
- Experimentacion academica y estudios de eficiencia: es un checkpoint util para medir throughput, cuantizacion y latencia en entornos de investigacion sin infraestructura GPU grande.
- Generacion de texto para juguetes o interfaces de bajo consumo: aplicaciones interactivas en navegador o dispositivos embebidos donde el presupuesto de memoria es estricto.
- Fine-tuning ligero con LoRA: por su tamano, permite adaptar el modelo a dominios especificos en una sola GPU consumer, aunque la calidad final estara acotada por el tamano base.

## Benchmarks y rendimiento

Datos publicados en la model card del autor para el modelo base y el instructivo, en evaluacion zero-shot salvo indicacion:

| Metrica | SmolLM2-135M-8k | SmolLM-135M |
|---|---|---|
| HellaSwag | 42,1 | 41,2 |
| ARC (media) | 43,9 | 42,4 |
| PIQA | 68,4 | 68,4 |
| MMLU (cloze) | 31,5 | 30,2 |
| CommonsenseQA | 33,9 | 32,7 |
| TriviaQA | 4,1 | 4,3 |
| Winogrande | 51,3 | 51,3 |
| OpenBookQA | 34,6 | 34,0 |
| GSM8K (5-shot) | 1,4 | 1,0 |

| Metrica | SmolLM2-135M-Instruct | SmolLM-135M-Instruct |
|---|---|---|
| IFEval (media prompt/inst) | 29,9 | 17,2 |
| MT-Bench | 1,98 | 1,68 |
| HellaSwag | 40,9 | 38,9 |
| ARC (media) | 37,3 | 33,9 |
| PIQA | 66,3 | 64,0 |
| MMLU (cloze) | 29,3 | 28,3 |
| BBH (3-shot) | 28,2 | 25,2 |
| GSM8K (5-shot) | 1,4 | 1,4 |

## Requisitos de hardware

- VRAM para inferencia en precision completa bfloat16: aproximadamente 723,56 MB de huella de memoria segun la propia model card para el checkpoint cargado, mas overhead de activaciones y tokenizador.
- Con cuantizacion a 8 bits o 4 bits no documentada en la ficha, podria reducirse a unos cientos de MB, pero no se aportan cifras oficiales.
- GPU recomendadas: no requiere GPU; funciona en CPU. En GPU consumer es trivial: cualquier RTX, GTX o iGPU con suficiente memoria puede ejecutarlo.
- Cabe en GPU consumer y en dispositivos integrados; el tamano del repo es de 0,3 GB.
- Opciones de despliegue: transformers (documentado por el autor), text-generation-inference (etiqueta tgi en el Hub) y endpoints compatibles. Para llama.cpp, Ollama o vLLM no se acredita disponibilidad en la informacion proporcionada.
- Latencia y throughput: no disponibles; no se publican mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento destacado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SmolLM2-135M | 134,5M | 8.192 | MMLU 31,5; IFEval 29,9 (instruct) | Apache 2.0 | Hugging Face |
| SmolLM-135M | 135M aprox. | no disponible | MMLU 30,2; IFEval 17,2 (instruct) | Apache 2.0 | Hugging Face |
| SmolLM2-360M | 360M aprox. | no disponible en esta ficha | no disponible | Apache 2.0 | Hugging Face |
| Otros modelos comparables de 100-200M | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa directa mas solida es con SmolLM1-135M: SmolLM2 mejora en MMLU (+1,3), IFEval (+12,7 en instructivo) y BBH (+3,0 en instructivo). No se dispone de datos de modelos de otros fabricantes en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo entiende y genera principalmente en ingles; no se garantiza calidad en castellano ni en otros idiomas.
- Riesgo alto de alucinacion y errores factuales por el tamano reducido; el autor advierte que debe usarse como herramienta de asistencia, no como fuente definitiva.
- Rendimiento aritmetico practicamente nulo: GSM8K de 1,4 indica incapacidad para resolver problemas de matematicas multi-paso.
- Sesgos heredados de los datasets de entrenamiento (FineWeb-Edu, DCLM, The Stack, UltraFeedback), no evaluados en la ficha.
- El context window de 8.192 aparece asociado al nombre SmolLM2-135M-8k en los benchmarks del autor; no se confirma en la ficha del repositorio duplicado SLM-Records.
- Licencia Apache 2.0 permite uso comercial, pero este repositorio es un duplicado de terceros (SLM-Records) con 0 descargas y 0 likes; para produccion se recomienda usar el checkpoint original de HuggingFaceTB y verificar la integridad de los pesos.
- No se documenta soporte de tool calling en esta variante; esa capacidad se restringe a la de 1.7B.
- No hay informacion sobre cuantizaciones oficiales ni rendimiento en vLLM, llama.cpp u Ollama.

## Enlaces

- Repositorio en Hugging Face (duplicado): https://huggingface.co/SLM-Records/HuggingFaceTB__SmolLM2-135M
- Paper SmolLM2: https://arxiv.org/abs/2502.02737
- Dataset SFT: https://huggingface.co/datasets/HuggingFaceTB/smol-smoltalk
- Dataset DPO UltraFeedback: https://huggingface.co/datasets/HuggingFaceH4/ultrafeedback_binarized
- Dataset function calling: https://huggingface.co/datasets/argilla/Synth-APIGen-v0.1
- Codigo de fine-tuning: https://github.com/huggingface/alignment-handbook/tree/main/recipes/smollm2
- Framework de entrenamiento nanotron: https://github.com/huggingface/nanotron/tree/main
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- Herramienta de evaluacion lighteval: https://github.com/huggingface/lighteval

# sag-uniroma2/FrameLLaMA-3.1-8B-Instruct-FN17-Multilingual

## Resumen

FrameLLaMA-3.1-8B-Instruct-FN17-Multilingual es un ajuste fino con LoRA (fusionado en los pesos base) de Llama-3.1-8B-Instruct, desarrollado por el grupo SAG de la Universidad de Roma Tor Vergata, especializado en semantica de marcos (frame semantics) y razonamiento semantico multilingue. Resuelve el problema de la transferencia cross-lingual de conocimiento FrameNet: el modelo aprende a responder preguntas sobre marcos, elementos de marco y unidades lexicas definidos en FrameNet 1.7 en ingles, italiano y urdu de forma conjunta.

El modelo es el principal de la publicacion "Multilingual Frame-Semantic Adaptation for Cross-Lingual Semantic Reasoning" (Findings of EACL 2027). Se entrena sobre aproximadamente 828.000 instancias de instruccion (unos 276.000 por idioma), derivadas de 1.221 marcos de FrameNet y 40 familias de tareas. Su relevancia actual radica en que demuestra que el entrenamiento conjunto multilingue en datos derivados de FrameNet mejora la inferencia de lenguaje natural (NLI) y la respuesta a preguntas en idiomas con recursos limitados como el urdu, frente al modelo base.

La arquitectura es la de Llama-3.1-8B-Instruct (transformer decoder-only con 8.000 millones de parametros, ventana de contexto de 128.000 tokens en el modelo base), adaptada con LoRA de rango 8 sobre las proyecciones de auto-atencion. El checkpoint distribuido tiene los pesos LoRA fusionados en el modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.1), con adaptacion LoRA fusionada |
| Parametros totales | Aproximadamente 8.000 millones (modelo base Llama-3.1-8B-Instruct) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 128.000 tokens en el modelo base; el ejemplo de la model card usa max_model_len=4096 |
| Tipos de cuantizacion | No disponible en la model card (la libreria transformers admite cuantizacion en carga) |
| Idiomas soportados | Ingles (en), italiano (it), urdu (ur) |
| Licencia | Llama 3.1 Community License |
| Formato de pesos | safetensors (libreria transformers); tamano del repositorio 16,1 GB |

## Arquitectura y entrenamiento

El modelo se construye sobre meta-llama/Llama-3.1-8B-Instruct, un transformer decoder-only denso con Grouped-Query Attention y RoPE. La adaptacion consiste en un LoRA de rango 8 con alpha 8 y dropout 0,1 aplicado unicamente a las proyecciones de auto-atencion, cuyos pesos se fusionan posteriormente en el modelo base para producir el checkpoint publicado. No se han publicado detalles sobre tecnicas adicionales como decodificacion especulativa o atencion lineal en la informacion disponible.

El conjunto de entrenamiento, `train_multilingual.json` del dataset sag-uniroma2/FrameLLaMA-Multilingual-Instructions, contiene aproximadamente 828.000 instancias: unas 276.000 por cada idioma (ingles, italiano y urdu). Cada instancia tiene los campos Instruction, Question, Answer y Task Family, y cubre 1.221 marcos de FrameNet 1.7 y 40 familias de tareas (definiciones de marcos, elementos de marco, unidades lexicas, ejemplos anotados, relaciones entre marcos), con preguntas abiertas, de tipo si/no y de opcion multiple. Los textos en italiano y urdu son traducciones automaticas en las que los nombres de FrameNet (por ejemplo, `Killing`, `Victim`) se mantienen sin traducir. No se menciona en la informacion disponible el uso de RLHF o DPO.

## Capacidades

- Razonamiento semantico con semantica de marcos (FrameNet 1.7): identificar marcos, elementos de marco, unidades lexicas y relaciones entre marcos.
- Inferencia de lenguaje natural (NLI) multilingue en ingles, italiano y urdu, con recuperacion de etiquetas de entailment, contradiccion o neutralidad.
- Respuesta a preguntas (question answering) sobre premisas textuales en los tres idiomas.
- Generacion de texto instructivo en formato de preguntas y respuestas sobre contenido de FrameNet.
- Capacidad multilingue limitada a los tres idiomas presentes en el entrenamiento: en, it y ur.
- No se documenta soporte de tool calling, function calling ni capacidades de agente o multi-step reasoning en la informacion disponible.
- No se documentan capacidades de vision, audio ni modo de razonamiento interno en la informacion disponible.

## Casos de uso

- Clasificacion de NLI multilingue en produccion: el modelo responde con una unica letra (E, C o N) a partir de un prompt fijo, lo que permite integraciones de bajo coste en pipelines de evaluacion de consistencia textual en ingles, italiano y urdu.
- Anotacion asistida de roles semanticos con marcos de FrameNet: sirve para pre-anotar automaticamente marcos, elementos de marco y unidades lexicas sobre textos antes de una revision humana en corpus anotados con FrameNet.
- Sistemas de busqueda y recuperacion con semantica de marcos: se puede usar para enriquecer indices con etiquetas de marco y relacionar consultas y documentos a nivel semantico, aprovechando los 1.221 marcos cubiertos.
- Evaluacion comparativa de transferencia cross-lingual en investigacion: funciona como referencia para medir hasta que punto el conocimiento en ingles se transfiere a italiano y urdu tras un entrenamiento multilingue conjunto.
- Respuesta a preguntas extractivas en contextos multilingues: con el ejemplo de la model card, se puede construir un componente QA que devuelva span o respuesta a partir de una premisa y una pregunta en los tres idiomas.
- Educacion y soporte sobre ontologias linguisticas: permite construir un asistente que explique definiciones de marcos y relaciones entre marcos a estudiantes de linguistica computacional en los tres idiomas.
- Filtrado de contenido y deteccion de inconsistencias: la salida controlada de tres etiquetas facilita la moderacion basada en NLI, por ejemplo para detectar si una afirmacion contradice una premisa de referencia.

## Benchmarks y rendimiento

Resultados de exactitud en NLI (decodificacion greedy con vLLM), segun las tablas 2 y 5 del articulo:

| Setting | Modelo | XNLI-EN | XNLI-UR | MT-MNLI-IT | MT-MNLI-UR | Avg. |
|---|---|---:|---:|---:|---:|---:|
| Zero-shot | Base Llama-3.1-8B-Instruct | 0,62 | 0,51 | 0,58 | 0,43 | 0,54 |
| Zero-shot | Este modelo | 0,71 | 0,53 | 0,63 | 0,46 | 0,58 |
| Three-shot | Base Llama-3.1-8B-Instruct | 0,69 | 0,58 | 0,65 | 0,48 | 0,60 |
| Three-shot | Este modelo | 0,77 | 0,58 | 0,67 | 0,49 | 0,63 |

Resultados de QA en SQuAD (Exact Match / F1):

| Modelo | Ingles | Italiano | Urdu |
|---|---|---|---|
| Base | 0,27 / 0,42 | 0,22 / 0,39 | 0,16 / 0,42 |
| Este modelo | 0,57 / 0,74 | 0,45 / 0,63 | 0,16 / 0,44 |

Las evaluaciones se realizaron con decodificacion greedy mediante vLLM. No hay mas resultados de benchmarks en la informacion proporcionada.

## Requisitos de hardware

- Por tamano (8.000 millones de parametros), la inferencia en precision completa (fp16/bf16) requiere aproximadamente 16 GB de VRAM solo para pesos, mas espacio para cache KV; cuantizado a 4 bits se situa alrededor de 5-6 GB de VRAM.
- GPU recomendadas para fp16: A100 40GB/80GB, H100, L40S, A10G; en consumer, RTX 4090 (24 GB) y RTX 3090 (24 GB) son suficientes para fp16 con contexto moderado.
- Si cabe en consumer GPU: si, en GPU de 24 GB en fp16 y en practicamente cualquier GPU de 8-12 GB con cuantizacion de 4 o 8 bits.
- Opciones de despliegue: vLLM (usado en la model card con `max_model_len=4096`), transformers, y por compatibilidad con la arquitectura Llama 3.1 tambien llama.cpp, Ollama y TGI (estos ultimos no se documentan en la model card, pero el tag text-generation-inference esta presente).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Rendimiento NLI (zero-shot, avg.) |
|---|---|---|---|---|---|
| FrameLLaMA-3.1-8B-Instruct-FN17-Multilingual | 8B | 128K (base); 4K en el ejemplo | Llama 3.1 Community License | Hugging Face (repo 16,1 GB, 0 descargas) | 0,58 (XNLI-EN 0,71; XNLI-UR 0,53; MT-MNLI-IT 0,63; MT-MNLI-UR 0,46) |
| Llama-3.1-8B-Instruct (base) | 8B | 128K | Llama 3.1 Community License | Hugging Face, ampliamente adoptado | 0,54 (XNLI-EN 0,62; XNLI-UR 0,51; MT-MNLI-IT 0,58; MT-MNLI-UR 0,43) |
| FrameLLaMA (version solo inglesa, ACL 2026) | 8B | No disponible | Llama 3.1 Community License | GitHub https://github.com/crux82/FrameLLaMA | No disponible en la informacion proporcionada |

La comparativa se limita a los modelos mencionados en la informacion; no hay datos sobre otros modelos multilingues de tamano equivalente en la documentacion disponible.

## Limitaciones y advertencias

- Uso fuera de tarea: el modelo esta afinado especificamente para tareas derivadas de FrameNet y NLI/QA; su comportamiento como asistente generico no esta evaluado y puede degradarse.
- Idiomas: solo se entrenaron ingles, italiano y urdu; el resto de idiomas de Llama 3.1 no se benefician del ajuste y no hay evaluacion de la degradacion en ellos.
- Traducciones automaticas: los textos en italiano y urdu del dataset son traducciones automaticas con nombres de FrameNet sin traducir, lo que puede introducir ruido y errores de anotacion.
- Formato de prompt: la model card indica usar el prompt plano sin plantilla de chat; usar la plantilla conversacional puede alterar el formato de salida (letras E/C/N) esperado por los pipelines de evaluacion.
- Riesgo de alucinacion: el modelo puede generar etiquetas o respuestas incorrectas sobre marcos y relaciones; en tareas NLI la salida controlada de un caracter reduce el espacio de error, pero la accuracy dista de ser perfecta (por ejemplo, 0,53 en XNLI-UR zero-shot).
- Licencia: derivado de Llama 3.1 y sujeto a la Llama 3.1 Community License; para uso comercial hay que cumplir sus condiciones (entre ellas la atribucion "Built with Llama" y restricciones especificas de la licencia).
- Repositorio con 0 descargas y 0 likes: modelo reciente y de investigacion, sin validacion comunitaria; conviene revisar los resultados del articulo antes de usarlo en produccion.
- No hay documentacion sobre cuantizacion oficial ni sobre latencia/throughput en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/sag-uniroma2/FrameLLaMA-3.1-8B-Instruct-FN17-Multilingual
- Dataset de entrenamiento: https://huggingface.co/datasets/sag-uniroma2/FrameLLaMA-Multilingual-Instructions
- Repositorio GitHub: https://github.com/crux82/FrameLLaMA-Multilingual
- Configuracion de entrenamiento: https://github.com/crux82/FrameLLaMA-Multilingual/tree/main/configs/adaptation
- Paper (Findings of EACL 2027): *Multilingual Frame-Semantic Adaptation for Cross-Lingual Semantic Reasoning*, Shahid Iqbal Rai, Roberto Basili, Danilo Croce
- Trabajo previo solo en ingles (ACL 2026): https://aclanthology.org/2026.acl-short.55/
- Codigo del trabajo previo: https://github.com/crux82/FrameLLaMA
- Modelo base: https://huggingface.co/meta-llama/Llama-3.1-8B-Instruct
- Licencia Llama 3.1: https://www.llama.com/llama3_1/license/
- vLLM: https://github.com/vllm-project/vllm

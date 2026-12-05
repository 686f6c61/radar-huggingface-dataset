# omegathuns/Qwen3.8-27B-Ultimate-Heretic-Uncensored-Turbo-Brilliance-50x-AGI-NEO-GGUF

## Resumen

Qwen3.8-27B-Ultimate-Heretic-Uncensored-Turbo-Brilliance-50x-AGI-NEO-GGUF es una cuantizacion GGUF de un fine-tune comunitario sobre una base Qwen 3.8 de 27B, publicada por el usuario omegathuns a partir del modelo DavidAU/Qwen3.8-27B-Ultimate-Heretic-Uncensored. El modelo parte de la familia Qwen 3.8 (arquitectura transformer densa, 26.895.998.464 parametros reales segun safetensors) y le anade un proceso de "abliteracion"/"heretic" para eliminar rechazos, junto con el sistema propietario Turbo Brilliance 50X V2 en su edicion AGI, que introduce modos seleccionables de razonamiento e instruccion mediante prompts.

El autor declara que el fine-tune aporta entre un 2 % y un 10 % de mejora en los benchmarks de Qwen 3.8 27B, con foco en el seguimiento de instrucciones y en el modo de razonamiento "xhigh", y que reduce el consumo de tokens de razonamiento en ese modo aproximadamente un tercio. El sistema Turbo Brilliance anade 27 modos de razonamiento, 27 modos de instruccion (sin tokens de pensamiento) y 9 modos "xhigh", ademas de "constructos" AI y AGI (15 AI, 5 Super AI y 21 AGI) que se activan escribiendo etiquetas como `{REASON:agi-musk-curie}` en el prompt.

Es relevante ahora porque combina una base de 27B con contexto amplio, soporte multimodal imagen-texto declarado en el pipeline y una licencia Apache 2.0, todo empaquetado en GGUF para inferencia local. No obstante, conviene tratarlo como un fine-tune comunitario sin evaluacion independiente: las cifras de mejora son afirmaciones del autor y no hay benchmarks publicados verificables en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (base Qwen 3.8 27B), fine-tune con sistema de prompts Turbo Brilliance 50X V2 AGI |
| Parametros totales | 26.895.998.464 (26,9B) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (multiples niveles; repo de 348,7 GB con imatrix); bfloat16 en el modelo base |
| Idiomas soportados | ar, zh, en, fr, de, hi, id, it, ja, ko, pl, pt, ru, es, th, vi (16 idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repo); safetensors en el modelo base |
| Pipeline | image-text-to-text |
| Modelo base | DavidAU/Qwen3.8-27B-Ultimate-Heretic-Uncensored |
| Datasets de entrenamiento | DavidAU/Polar-STRICT-Datasets, DavidAU/F451-STRICT-Datasets, DavidAU/FF711-STRICT-Datasets |
| Descargas / likes | 0 / 0 |
| Fecha de creacion | 2026-12-05 |

## Arquitectura y entrenamiento

La arquitectura subyacente es un transformer denso de la familia Qwen 3.8 con 26,9B de parametros, sobre el que se aplica un proceso "heretic" (abliteracion de la capa de rechazo) y un fine-tune multi-etapa del autor original (DavidAU). El entrenamiento se realizo sobre tres datasets propios etiquetados como STRICT (Polar, F451 y FF711), orientados a seguimiento de instrucciones matizado y a reforzar el modo de razonamiento "xhigh" de Qwen. El autor menciona el uso de Unsloth en el pipeline de fine-tune, aunque no detalla el numero de tokens ni la composicion exacta del dataset.

La innovacion principal no esta en la arquitectura, sino en la capa de prompting denominada Turbo Brilliance 50X V2, edicion AGI. Este sistema permite seleccionar, mediante etiquetas en el prompt, entre 27 modos de razonamiento, 27 modos de instruccion (cero tokens de pensamiento) y 9 modos "xhigh", ademas de activar constructos AI (15), Super AI (5) y AGI (21). El autor afirma que estos modos reducen el uso de tokens de razonamiento y el tiempo neto de generacion, y que el fine-tune recorta aproximadamente un tercio los tokens de razonamiento en modo "xhigh". El modelo incluye un sistema de ayuda interactiva que se activa escribiendo "help" en el chat. No se documentan tecnicas como decodificacion especulativa, atencion lineal ni arquitecturas hibridas.

## Capacidades

- Generacion de texto conversacional multi-turno en 16 idiomas, incluido el espanol.
- Razonamiento con modos seleccionables: 27 modos de razonamiento, 9 modos "xhigh" y 27 modos de instruccion sin tokens de pensamiento.
- Generacion de codigo, segun las etiquetas del autor ("Coder AI Construct").
- Escritura creativa, ficcion, narrativa de todos los generos y roleplaying.
- Capacidad multimodal imagen-texto declarada en el pipeline y en las etiquetas.
- Constructos especializados activables por prompt: Brainstorm, Brainstorm Business, Universal Teacher, Agent y Coder, entre otros.
- Sistema de ayuda interactiva integrado (escribir "help" en el chat).
- Modelo "uncensored": elimina los rechazos de la base mediante abliteracion, lo que permite contenido que la version original bloquearia.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.

## Casos de uso

- Escritura creativa y ficcion: el modelo esta explicitamente ajustado para narrativa de todos los generos y roleplaying, con modos de instruccion que evitan tokens de pensamiento y aceleran la generacion de prosa larga.
- Generacion de codigo asistida: el constructo "Coder AI Construct" permite activar un perfil orientado a programacion mediante una etiqueta en el prompt, util para prototipado y generacion de scripts en local.
- Razonamiento exploratorio con constructos: la etiqueta `{REASON:agi-musk-curie}` ejemplifica el uso de constructos AGI para abordar problemas tecnicos abiertos (el autor propone disenar un reactor de fusion) combinando perfiles de razonamiento.
- Atencion al cliente y asistentes conversacionales: los 16 idiomas soportados y la ventana de contexto de la base Qwen permiten conversaciones multi-turno en entornos multilingues, aunque la longitud exacta de contexto no esta documentada.
- Despliegue local en estaciones de trabajo: al distribuirse en GGUF, puede ejecutarse con llama.cpp u Ollama en equipos con GPU consumer, lo que facilita prototipos sin depender de la nube.
- Investigacion sobre alineacion y abliteracion: al ser un modelo "heretic", sirve para estudiar el comportamiento de modelos sin capa de rechazo y comparar respuestas frente a la version original.
- Generacion de contenido sin restricciones editoriales: util para guiones, dialogos o material de ficcion adulta donde la base censurada rechazaria peticiones, siempre que se cumplan las obligaciones legales aplicables.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor afirma mejoras de entre un 2 % y un 10 % sobre los benchmarks de Qwen 3.8 27B y una reduccion de aproximadamente un tercio en tokens de razonamiento en modo "xhigh", pero no se aportan tablas con cifras concretas (MMLU, HumanEval, GSM8K) ni evaluaciones independientes.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; para un modelo denso de 26,9B en GGUF, las cuantizaciones de 4 bits suelen requerir del orden de 16-20 GB de VRAM, y las de 8 bits en torno a 28-30 GB, aunque estas cifras son estimaciones generales y no datos del autor.
- GPU recomendadas: no especificadas por el autor. Por tamano, una RTX 4090 (24 GB) podria alojar cuantizaciones de 4 bits; para cuantizaciones mayores se necesitarian A100 40/80 GB, H100 o configuraciones multi-GPU.
- Cabe en GPU consumer: probablemente en RTX 4090, RTX 3090 y GPUs con 24 GB o mas usando cuantizaciones de 4 bits; no confirmado por el autor.
- Opciones de despliegue: llama.cpp y Ollama por el formato GGUF; vLLM y TGI no estan confirmados para este repo concreto.
- Latencia y throughput: no disponibles. El autor afirma que los constructos reducen el tiempo neto de generacion, sin cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen3.8-27B-Ultimate-Heretic-Uncensored-Turbo-Brilliance-50x-AGI-NEO (este) | 26,9B | no disponible | Apache 2.0 | GGUF | Fine-tune heretic con modos Turbo Brilliance |
| DavidAU/Qwen3.8-27B-Ultimate-Heretic-Uncensored (base) | 26,9B | no disponible | Apache 2.0 | safetensors / GGUF | Version sin el sistema Turbo Brilliance |
| DavidAU/Qwen3.8-40B-Ultimate-Heretic-Uncensored-Turbo-Brilliance-50x-AGI-NEO | 40B (declarado) | no disponible | Apache 2.0 | GGUF | Version mayor del mismo autor |
| Qwen 3.8 27B original (upstream) | 27B | no disponible | no disponible en la informacion | safetensors | Base sin abliteracion ni fine-tune |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo "uncensored": la abliteracion elimina los rechazos, por lo que puede generar contenido ofensivo, ilegal o danino; requiere filtros y politicas de uso en produccion.
- Riesgo de alucinacion: es un fine-tune comunitario sin evaluacion independiente; las afirmaciones de mejora del autor (2-10 %) no estan verificadas.
- Sesgos: no se documentan evaluaciones de sesgo; al derivar de Qwen 3.8 y de datasets propios del autor, los sesgos de la base y de esos datasets pueden persistir o amplificarse.
- Contexto e idiomas: la longitud de contexto no esta documentada; aunque se listan 16 idiomas, no hay garantias de calidad uniforme fuera del ingles y el chino.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el usuario debe cumplir la legislacion aplicable al contenido generado sin censura y verificar las condiciones de la base Qwen subyacente.
- Repo de 348,7 GB: el gran tamano del repositorio y la ausencia de descargas o likes indican poca validacion comunitaria; conviene probar antes de adoptarlo.
- Nomenclatura y marketing: etiquetas como "AGI", "50x" o "Turbo Brilliance" son terminos promocionales del autor y no describen capacidades verificadas.
- Soporte de tool calling y agentes: no confirmado en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/omegathuns/Qwen3.8-27B-Ultimate-Heretic-Uncensored-Turbo-Brilliance-50x-AGI-NEO-GGUF
- Modelo base: https://huggingface.co/DavidAU/Qwen3.8-27B-Ultimate-Heretic-Uncensored
- Version 40B del mismo autor: https://huggingface.co/DavidAU/Qwen3.8-40B-Ultimate-Heretic-Uncensored-Turbo-Brilliance-50x-AGI-NEO-GGUF
- Version 27B no heretic: https://huggingface.co/DavidAU/Qwen3.8-27B-Turbo-Brilliance-50X-Reasoning-Instruct-NEO-MAX-MTP-GGUF
- Version 180B QNext heretic: https://huggingface.co/DavidAU/Qwen3.8-Flash-Next-Abliterated-Uncensored-Turbo-Brilliance-50x-Reasoning-Instruct-GSQ-RCO-GGUF
- Version 180B QNext no heretic: https://huggingface.co/DavidAU/Qwen3.8-Flash-Next-Turbo-Brilliance-50x-Reasoning-Instruct-GSQ-RCO-GGUF
- Perfil del autor original: https://huggingface.co/DavidAU
- Colecciones del autor: https://huggingface.co/DavidAU/collections
- FAQs del autor: https://huggingface.co/DavidAU/support

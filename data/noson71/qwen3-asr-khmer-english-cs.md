# noson71/Qwen3-ASR-Khmer-English-CS

## Resumen

Qwen3-ASR-Khmer-English-CS es un adaptador LoRA (PEFT) sobre el modelo base Qwen/Qwen3-ASR-1.7B, desarrollado por el usuario noson71. Su objetivo es especializar un sistema de reconocimiento automatico del habla (ASR) en el par de idiomas jemer-ingles, con enfasis en el fenomeno del code-switching (alternancia de idiomas dentro de una misma conversacion), habitual en hablantes bilingues de Camboya. El modelo base Qwen3-ASR-1.7B aporta la arquitectura y el conocimiento multilingue previo; el adaptador ajusta los pesos para mejorar la transcripcion en este escenario concreto.

El modelo se distribuye como adaptador LoRA en formato safetensors (repo de 0.1 GB), lo que implica que para inferencia hay que cargar el modelo base Qwen3-ASR-1.7B y aplicar el adaptador encima. La licencia es Apache 2.0 y el acceso esta restringido (gated) en Hugging Face, requiriendo aceptar las condiciones del repositorio. Los idiomas declarados son jemer (km) e ingles (en).

Es relevante para equipos que necesiten transcripcion de audio bilingue jemer-ingles en entornos de atencion al cliente, medios o transcripcion de reuniones, donde los modelos ASR genericos suelen degradarse notablemente al cambiar de idioma a mitad de frase. El autor reporta CER sobre varios conjuntos de evaluacion, aunque los valores no estan verificados de forma independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre Qwen3-ASR-1.7B (modelo base ASR) |
| Parametros totales | no disponible (adaptador LoRA; el modelo base tiene 1.7B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | jemer (km), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El artefacto publicado es un adaptador LoRA entrenado con la libreria PEFT sobre el modelo Qwen/Qwen3-ASR-1.7B. No se publican en la informacion disponible detalles sobre la arquitectura interna del modelo base mas alla de su identificador, ni sobre el numero de tokens de audio utilizados, la composicion exacta del dataset de entrenamiento, ni si se aplicaron tecnicas de RLHF o DPO. El ajuste se orienta especificamente al reconocimiento de habla con alternancia jemer-ingles, segun indican las etiquetas del repositorio (code-switching, khmer, english).

La innovacion principal respecto al modelo base es la especializacion en code-switching: se espera que el adaptador mejore la coherencia de transcripcion cuando el hablante cambia de idioma dentro de una misma emision. No se documentan en la informacion proporcionada innovaciones adicionales como decodificacion especulativa, atencion lineal o mecanismos hibridos.

## Capacidades

- Reconocimiento automatico del habla (ASR) para audio en jemer e ingles.
- Transcripcion de habla con code-switching jemer-ingles (alternancia de idiomas en una misma frase).
- Salida de transcripcion en texto (pipeline automatic-speech-recognition).
- Capacidad multilingue limitada a los dos idiomas declarados (km, en).
- No se documentan capacidades de tool calling, function calling, agentes, vision ni audio mas alla del propio ASR en la informacion disponible.

## Casos de uso

- Transcripcion de reuniones bilingues en Camboya: el adaptador esta especializado en code-switching jemer-ingles, por lo que resulta adecuado para actas de reuniones donde los participantes alternan ambos idiomas.
- Atencion al cliente en centros de contacto: permite transcribir llamadas de soporte en las que el cliente mezcla jemer e ingles, facilitando el analisis posterior de calidad y la generacion de resumenes.
- Subtitulado de contenido audiovisual: util para subtitular videos, entrevistas o programas donde los hablantes cambian de idioma, reduciendo la necesidad de correccion manual.
- Documentacion clinica o legal dictada: transcripcion de notas de voz donde el profesional usa terminologia en ingles dentro de una frase en jemer.
- Investigacion linguistica: analisis de corpus de habla bilingue para estudiar patrones de code-switching, aprovechando la salida de transcripcion del modelo.
- Pipeline de minutas automaticas: integracion del ASR con un LLM posterior para resumir conversaciones transcritas en entornos bilingues.

## Benchmarks y rendimiento

Resultados declarados por el autor del modelo (no verificados de forma independiente):

| Conjunto de evaluacion | Metrica | Valor |
|---|---|---|
| FLEURS Khmer (test, km_kh) | CER | 21.63 |
| FLEURS English (test, en_us) | CER | 60.08 |
| Khmer-English Code-Switch (test, Panhapich/khmer-english-codeswitch-tts) | CER | 9.31 |
| khm-asr-open (test, rinabuoy/khm-asr-open) | CER | 20.47 |
| km-speech-corpus (test, seanghay/km-speech-corpus) | CER | 21.87 |

No se han publicado en la informacion disponible resultados comparativos con otros modelos ni metricas adicionales (WER, BLEU, etc.).

## Requisitos de hardware

- VRAM estimada: no disponible de forma especifica para el adaptador; al cargar el modelo base de 1.7B en precision FP16 se estiman del orden de 3-4 GB de VRAM, y en cuantizacion de 8 bits o 4 bits menos aun (estimacion orientativa, no confirmada en la informacion).
- GPU recomendadas: no disponible en la informacion proporcionada; por el tamano del modelo base, una GPU consumer moderna (por ejemplo, RTX 3060 o superior) seria suficiente en teoria.
- Cabe en GPU consumer: probablemente si, dado el tamano del modelo base (1.7B), aunque no se confirma en la informacion.
- Opciones de despliegue: no disponible; al ser un adaptador PEFT, requiere cargar el modelo base Qwen3-ASR-1.7B y aplicar el adaptador con la libreria peft.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye datos de otros modelos ASR comparables para jemer-ingles, ni resultados de benchmarks frente a alternativas.

## Limitaciones y advertencias

- Acceso restringido (gated): es necesario aceptar las condiciones en Hugging Face para descargar el modelo.
- Requiere cargar el modelo base Qwen/Qwen3-ASR-1.7B ademas del adaptador; no es un modelo autonomo.
- Los valores de CER publicados no estan verificados de forma independiente y proceden del propio autor.
- El CER en FLEURS English es elevado (60.08), lo que sugiere un rendimiento limitado en ingles puro fuera del contexto de code-switching.
- Idiomas limitados a jemer e ingles; no se garantiza un comportamiento correcto en otros idiomas.
- Riesgo de alucinacion y errores de transcripcion en audio con ruido, acentos marcados o terminologia especializada.
- No se documentan sesgos conocidos ni restricciones adicionales de licencia mas alla de Apache 2.0.
- No se dispone de informacion sobre el dataset de entrenamiento, lo que dificulta evaluar la cobertura y posibles sesgos.

## Enlaces

- Hugging Face: https://huggingface.co/noson71/Qwen3-ASR-Khmer-English-CS
- Modelo base: https://huggingface.co/Qwen/Qwen3-ASR-1.7B
- Dataset FLEURS: https://huggingface.co/datasets/google/fleurs
- Dataset Khmer-English Code-Switch: https://huggingface.co/datasets/Panhapich/khmer-english-codeswitch-tts
- Dataset khm-asr-open: https://huggingface.co/datasets/rinabuoy/khm-asr-open
- Dataset km-speech-corpus: https://huggingface.co/datasets/seanghay/km-speech-corpus

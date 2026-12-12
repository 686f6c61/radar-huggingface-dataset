# tysirai/CLIP4STR-B-Synth-STR

## Resumen

CLIP4STR-B-Synth-STR es un modelo de reconocimiento de texto en escena (STR, scene text recognition) publicado por el usuario tysirai en Hugging Face. Se trata de un modelo de vision-lenguaje especializado en transcribir texto contenido en imagenes naturales a cadenas de texto, una tarea distinta de la generacion de lenguaje general. El nombre sugiere una variante del enfoque CLIP4STR con backbone de tamano "B" (base) entrenada sobre datos sinteticos (MJSynth y SynthText).

El modelo resuelve el problema de leer texto en fotografias del mundo real: senalizacion, matricula, rotulos, carteles o capturas, incluyendo condiciones dificiles como perspectiva, iluminacion o desenfoque. Con 158.256.318 parametros totales y un repositorio de 0,6 GB en formato safetensors, es un modelo compacto orientado a inferencia eficiente en tareas de OCR de linea de texto.

Es relevante porque ofrece una variante base de CLIP4STR preentrenada solo con datos sinteticos, lo que sirve como punto de partida (baseline) reproducible para evaluar el salto que aporta el preentrenamiento con datos reales. La model card declara resultados en el benchmark de STR de TysirAI frente a once conjuntos de evaluacion, aunque sin verificacion independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CLIP4STR (encoder visual tipo CLIP con decodificador de texto para reconocimiento de escena); detalles exactos no disponibles |
| Parametros totales | 158.256.318 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de imagen a texto, no de contexto de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (codigo y pesos); datos de entrenamiento: desconocido |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo pertenece a la familia CLIP4STR, un enfoque de reconocimiento de texto en escena que combina un encoder visual basado en CLIP con un decodificador de texto autorregresivo, segun la referencia arXiv:2305.14014 asociada a las etiquetas del repositorio. El sufijo "B" indica un backbone de tamano base, y "Synth" indica que el entrenamiento se realizo sobre los conjuntos sinteticos MJSynth y SynthText, que son los corpus de preentrenamiento habituales en STR.

No se dispone de informacion detallada sobre el numero de tokens, la composicion exacta del dataset, el uso de RLHF/DPO (no aplicable en esta tarea) ni innovaciones especificas de decodificacion mas alla de lo que implica la arquitectura CLIP4STR. La model card no documenta el proceso de entrenamiento mas alla de los datasets citados.

## Capacidades

- Reconocimiento de texto en escena: transcribe lineas de texto contenidas en imagenes a cadenas de caracteres (tarea image-to-text).
- Manejo de texto en condiciones variadas: la evaluacion incluye conjuntos con texto irregular (IC15), curvo (Union14M-L benchmark_curve), artistico y multi-orientado.
- Reconocimiento de texto en imagenes de documentos y capturas (TextZoom, IIIT5K, SVT, IC03, IC13).
- Reconocimiento de digitos y texto en imagenes tipo SVHN.
- No soporta tool calling, function calling ni razonamiento multi-paso: no es un modelo de lenguaje general.
- Capacidades multilingues: no disponibles (la model card no las declara; el entrenamiento sintetico tipico de MJSynth/SynthText es predominantemente en ingles).
- No dispone de modo de razonamiento (thinking), vision general, audio ni generacion libre de texto.

## Casos de uso

- Digitalizacion de documentos escaneados: el modelo transcribe lineas de texto de imagenes de documentos, adecuado por su entrenamiento en IIIT5K, SVT, IC03, IC13 y TextZoom, con precision declarada superior al 92 % en varios de ellos.
- Lectura de senalizacion y rotulos: util para extraer texto de fotografias de carteles o letreros; su rendimiento en SVT (94,44 % de word accuracy) lo respalda para texto de escena relativamente limpio.
- Procesamiento de matriculas y texto corto: puede emplearse en pipelines de lectura de cadenas cortas, aunque el rendimiento en SVHN (68,78 %) aconseja validacion previa en el dominio concreto.
- Automatizacion de entrada de datos desde capturas: integrable en flujos que convierten imagenes de pantalla o formularios en texto estructurado, dado su bajo coste computacional (158 M de parametros).
- Preprocesamiento para pipelines de OCR a mayor escala: puede actuar como reconocedor de linea dentro de un sistema con deteccion de texto previa, combinando deteccion + reconocimiento.
- Baseline de investigacion en STR: sirve como referencia sintetica para medir la mejora de variantes entrenadas con datos reales, gracias a su licencia Apache-2.0 y su tamano reducido.
- Filtrado y moderacion de contenido visual: extraccion de texto de imagenes para clasificacion posterior en sistemas de moderacion o indexacion.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados de forma independiente). Word accuracy y 1 - NED (normalized edit distance):

| Dataset | Word accuracy (%) | 1 - NED (%) |
|---|---|---|
| IIIT5K | 96,97 | 99,10 |
| SVT | 94,44 | 97,48 |
| IC03 | 95,32 | 96,91 |
| IC13 | 95,16 | 97,18 |
| IC15 | 83,82 | 92,24 |
| SVTP | 90,54 | 95,22 |
| CUTE80 | 94,44 | 97,48 |
| SVHN | 68,78 | 70,12 |
| COCO-Text-V2 (valid) | 69,15 | 81,01 |
| TextZoom | 92,20 | 95,96 |
| Union14M-L curve | 70,98 | 87,44 |
| Union14M-L multi-oriented | 26,00 | 39,99 |
| Union14M-L artistic | 63,33 | no disponible en el extracto |

Los resultados muestran un rendimiento solido en conjuntos de texto regular y limpio, y una caida marcada en texto multi-orientado (26,00 %) y en escenas complejas como COCO-Text-V2 y SVHN.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; con 158 M de parametros en precision completa (fp32) el peso ronda los 0,6 GB, por lo que la inferencia cabe holgadamente en GPUs de consumo.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM es suficiente en la practica; tarjetas como RTX 3060, RTX 4060, RTX 4090 o superiores, asi como A100/H100 para lotes grandes.
- Cabe en GPU de consumo: si, con margen amplio.
- Opciones de despliegue: la libreria declarada es "tysirai" (no estandar); no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI, que ademas no aplican a un modelo de vision especializado.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CLIP4STR-B-Synth-STR | 158,3 M | no aplica | Ver tabla de benchmarks (declarados) | Apache-2.0 | Hugging Face |
| Otras variantes CLIP4STR | no disponible | no disponible | no disponible | no disponible | no disponible |
| Modelos OCR generales (p. ej. TrOCR, PaddleOCR) | no disponible en esta ficha | no aplica | no disponible | varian | amplia |

No se dispone de datos comparativos verificados con alternativas concretas en la informacion proporcionada; la comparativa queda limitada a la categoria funcional (reconocimiento de texto en escena).

## Limitaciones y advertencias

- Sesgos conocidos: al entrenarse con MJSynth y SynthText, el modelo hereda el sesgo hacia texto en ingles y tipografias sinteticas; el rendimiento en otros idiomas o alfabetos no esta documentado.
- Riesgo de alucinacion: como todo modelo generativo de texto, puede producir transcripciones plausibles pero incorrectas, especialmente en texto borroso o de baja resolucion.
- Limitaciones de contexto o idioma: no es un modelo de lenguaje; no procesa contexto textual largo ni conversaciones. El rendimiento cae drasticamente en texto multi-orientado (26,00 % de word accuracy) y en escenas no controladas (COCO-Text-V2, 69,15 %).
- Restricciones de licencia: pesos y codigo bajo Apache-2.0 permiten uso comercial, pero la licencia de los datos de entrenamiento figura como "desconocido", lo que conviene revisar antes de un despliegue comercial.
- Caveats para produccion: los benchmarks son declarados por el autor y no estan verificados; la libreria "tysirai" no es estandar, lo que puede complicar la integracion; el modelo solo reconoce lineas de texto, por lo que requiere un detector de texto previo en pipelines completos.

## Enlaces

- Hugging Face: https://huggingface.co/tysirai/CLIP4STR-B-Synth-STR
- Paper de referencia (arXiv:2305.14014): https://arxiv.org/abs/2305.14014
- Resultados del leaderboard STR de TysirAI: https://huggingface.co/datasets/tysirai/STR-Leaderboard-results/tree/2026.6
- Dataset MJSynth: no disponible enlace directo en la informacion proporcionada
- Dataset SynthText: no disponible enlace directo en la informacion proporcionada

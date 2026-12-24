# showf/hebnikud-v9

## Resumen
HebNikud v9 es un modelo de transcripción grafema-fonema (G2P) para hebreo, con salida de vocalización (nikud) y acento léxico, distribuido en formato ONNX y licencia Apache-2.0. Lo publica el usuario de Hugging Face `showf` y se trata de un fine-tuning de `notmax123/RenikudPlus` (creado por Maxim Melichov), con el que mantiene una interfaz exacta de cuatro entradas (`input_ids`, `attention_mask`, `speaker`, `target_speaker`), lo que permite sustituirlo sin cambios en código.

Su utilidad está en la cadena de texto a voz (TTS) en hebreo: el texto hebreo se escribe sin vocales y contiene homógrafos cuya pronunciación solo se resuelve por contexto. El modelo reconstruye el nikud y el acento para que un sintetizador produzca una lectura correcta. Según la model card, alcanza el 73,08 % de coincidencia exacta con el evaluador oficial de `MILIM-Bench` (1.653 casos), el mejor resultado entre modelos de pesos abiertos citados, y se ejecuta en torno a 9 ms por frase en una sola GPU.

El repositorio ocupa 0,9 GB e incluye dos exportaciones (FP16 de ~619 MB e INT8 de ~312 MB). El autor indica que el modelo ha sido sustituido por `kolai-he/KolAI-Nikud` (versión v10c) y que este repositorio se conserva solo como referencia y sin actualizaciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (exportación ONNX de un modelo de secuencia derivado de RenikudPlus; grafo de 4 entradas) |
| Parametros totales | No disponible |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | FP16 (solo pesos) e INT8 dinámica |
| Idiomas soportados | Hebreo (`he`) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (`hebnikud-v9-fp16.onnx`, `hebnikud-v9-int8.onnx`) |

## Arquitectura y entrenamiento
La información disponible no detalla la arquitectura interna del modelo base `RenikudPlus`; lo que sí se documenta es la interfaz de inferencia: un grafo ONNX de cuatro entradas (`input_ids`, `attention_mask`, `speaker`, `target_speaker`), acompañado del wrapper de referencia `renikud_onnx.py`, con la clase `G2P` y un método `phonemize()`. El autor reporta paridad de 0/9 diferencias frente a la exportación FP32 en PyTorch tanto en FP16 como en INT8.

El entrenamiento se realizó, según la model card, exclusivamente sobre datos públicos: corpus abiertos de hebreo, textos abiertos de Torá y Halajá de Sefaria, Wikipedia y habla en hebreo, y frases propias de homógrafos y de IVR, con deduplicación estricta y sin solapamiento declarado con los bancos de evaluación, incluido `MILIM-Bench`. No se indica el número de tokens, la composición porcentual de los datos ni si hubo etapas de ajuste por preferencias.

## Capacidades
- Vocalización de texto y transcripción a fonemas para TTS.
- Resolución de homógrafos hebreos y clasificación de acento léxico.
- Evaluación de frases léxicas críticas, homógrafos y dominios específicos (Halajá, Shas, IVR según la model card).
- Sustitución directa de `RenikudPlus` en la misma tubería, sin cambios en el llamador.
- Inferencia en CPU (INT8) y en GPU (FP16 con `CUDAExecutionProvider`).
- No dispone de tool calling, ni capacidades de agente, ni visión, ni audio; el modelo no es conversacional.

## Casos de uso
- Nivelación de texto para TTS en hebreo: antes de enviar texto a un sintetizador, el modelo reconstruye nikud y acento para que la prosodia y la lectura de homógrafos sean correctas.
- Sistemas de IVR en hebreo: las respuestas generadas por plantilla o por texto libre suelen contener nombres y palabras ambiguas; el G2P asegura una pronuncia coherente en la locución.
- Lectura automatizada de textos religiosos: los corpus de Torá, Halajá y Shas contienen terminología con reglas de lectura propias; el modelo se entrenó con datos abiertos de Sefaria y se evalúa en esos dominios (12,68 % WER en Halakha/Shas/IVR según la model card).
- Accesibilidad y lectores de pantalla en hebreo: el texto sin vocales se vocaliza antes de pasar al motor de voz para mejorar la inteligibilidad.
- Análisis lingüístico y curación de corpus: investigación sobre normalización, acento y ambigüedad léxica en hebreo con un modelo de pesos abiertos y licencia permisiva.
- Postprocesado de transcripciones o subtítulos: textos sin nikud generados por otros sistemas se anotan para su reutilización en doblaje o locución.
- Módulo de bajo coste en servidores modestos: la exportación INT8 (~312 MB) permite desplegar el componente G2P en CPU dentro de un contenedor pequeño.

## Benchmarks y rendimiento

| Modelo | MILIM-Bench Exact (1.653) | gt.tsv PER | gt.tsv WER | Halakha/Shas/IVR WER (200) | Ear Traps y homógrafos WER (48) | Frases críticas |
|---|---:|---:|---:|---:|---:|---:|
| `phonikud` (abierto) | 43,3 % | — | — | — | — | — |
| `thewh1teagle/renikud` (abierto) | 54,5 % | 2,93 % | 13,67 % | 22,49 % | 17,70 % | — |
| `notmax123/RenikudPlus` (abierto) | 70,72 % | 2,21 % | 10,44 % | 18,24 % | 13,10 % | 2 / 7 |
| `showf/hebnikud-v8` (abierto) | 72,41 % | 2,14 % | 10,05 % | 15,44 % | 8,85 % | 6 / 7 |
| **`showf/hebnikud-v9` (abierto)** | **73,08 %** | **2,12 %** | **10,09 %** | **12,68 %** | **7,43 %** | **7 / 7** |

La model card cita además comparaciones frente a modelos cerrados: `Gemini 3.1 Pro` (72,1 %), `GPT-6 Astra` (71,2 %) y `Claude Fable 5` (68,2 %) en el mismo evaluador. Esos datos proceden únicamente del autor y no se han podido verificar de forma independiente. La throughput declarada es de aproximadamente 9 ms por frase en una sola GPU.

## Requisitos de hardware
- GPU: la exportación FP16 (~619 MB) está pensada para `CUDAExecutionProvider`; cabe holgadamente en cualquier GPU con 1-2 GB de VRAM libres, incluidas GTX/RTX de gama media y entrada, y en aceleradores de datacenter (A100, H100, L4) donde ocupa una fracción mínima.
- CPU: la exportación INT8 (~312 MB) permite inferencia en CPU, adecuada para portátiles y contenedores sin GPU.
- Frameworks de despliegue: ONNX Runtime (Python) mediante el wrapper `renikud_onnx.py`; no se documentan conversiones a GGUF, Ollama o vLLM, ni un servidor HTTP de referencia.
- Latencia y throughput: ~9 ms por frase en GPU según el autor; no hay medidas publicadas para CPU ni cifras de peticiones por segundo.
- Memoria y latencia específicas por cuantización no están desglosadas en la información disponible.

## Comparativa con modelos similares

| Modelo | Licencia | Formato | MILIM-Bench Exact | Estado |
|---|---|---|---|---|
| `showf/hebnikud-v9` | Apache-2.0 | ONNX (FP16/INT8) | 73,08 % | Sustituido por `KolAI-Nikud` |
| `kolai-he/KolAI-Nikud` (v10c) | Apache-2.0 | ONNX, mismo formato de 4 entradas | No disponible | Sucesor recomendado |
| `notmax123/RenikudPlus` | No disponible en esta ficha | No disponible | 70,72 % | Modelo base |
| `showf/hebnikud-v8` | No disponible en esta ficha | No disponible | 72,41 % | Versión anterior |
| `thewh1teagle/renikud` | No disponible en esta ficha | No disponible | 54,5 % | Alternativa abierta |
| `phonikud` | No disponible en esta ficha | No disponible | 43,3 % | Alternativa abierta |

## Limitaciones y advertencias
- Obsoleto: el autor declara el repositorio sustituido por `kolai-he/KolAI-Nikud` (v10c) y sin mantenimiento futuro; para nuevos desarrollos conviene revisar el sucesor.
- Dominio limitado: solo hebreo y solo tarea G2P/vocalización; no es un modelo de lenguaje general ni admite instrucciones.
- Riesgo de error en homógrafos y nombres propios fuera de los dominios entrenados; el propio benchmark muestra un 7,43 % de WER en la batería de homógrafos.
- Los resultados de COVID paridad (0/9) y de benchmark son afirmaciones del autor en la model card, no verificadas de forma independiente; la comparación con modelos cerrados también proviene del autor.
- No se documenta el número de parámetros, la ventana de contexto ni los detalles arquitectónicos, lo que dificulta estimar comportamiento con entradas largas.
- La tarjeta indica ausencia de datos privados de clientes, pero no se describe el proceso de auditoría de no solapamiento con los bancos de evaluación.
- Requiere integrar el wrapper `renikud_onnx.py` o replicar el contrato de 4 entradas del grafo ONNX; no es un modelo de uso directo con `transformers`.
- La licencia Apache-2.0 permite uso comercial, siempre que se conserven avisos y se cumpla la atribución a `RenikudPlus` y a su autor original.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/showf/hebnikud-v9
- Sucesor: https://huggingface.co/kolai-he/KolAI-Nikud
- Modelo base: https://huggingface.co/notmax123/RenikudPlus
- Versión anterior: https://huggingface.co/showf/hebnikud-v8
- Autor de RenikudPlus y BlueTTS: https://github.com/maxmelichov
- Proyecto BlueTTS: https://github.com/maxmelichov/BlueTTS
- Portal y pila de IA en hebreo (HebNikud + HebVoice TTS + HebSTT): https://showf68.github.io/
- Alternativa open-weights citada: https://huggingface.co/thewh1teagle/renikud

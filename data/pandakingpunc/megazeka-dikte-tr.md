# pandakingpunc/megazeka-dikte-tr

## Resumen

Megazeka-Dikte v1.6 es un adaptador LoRA (QLoRA) en turco sobre el modelo base `unsloth/Qwen3.5-4B`, desarrollado por el usuario pandakingpunc. Su funcion es el post-procesado de dictado: limpia el texto transcrito por herramientas ASR como Whisper o el dictado de Windows, eliminando muletillas, repeticiones, titubeos y palabras cortadas, y corrigiendo ortografia y puntuacion sin alterar el significado, el tono ni la informacion.

El adaptador se publica bajo licencia CC BY-NC-SA 4.0, con un tamano de repositorio de 0,2 GB, y esta orientado exclusivamente a turco. Incorpora un mecanismo de notas de usuario en el mensaje de sistema que permite corregir nombres mal transcritos (por ejemplo, mapear una pronunciacion erronea a un termino tecnico concreto), lo que resulta util para vocabulario especifico de proyectos.

Su relevancia actual radica en que aborda un problema practico poco cubierto por modelos generalistas: la limpieza fiel de transcripciones de voz en turco, con un enfoque conservador que preserva la intencion del hablante incluso cuando este se autocorrige durante el dictado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (QLoRA, r=16, alfa=32) sobre transformer Qwen3.5-4B |
| Parametros totales | No disponible (adaptador de 0,2 GB; el modelo base Qwen3.5-4B tiene 4B) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible en el adaptador; existe version GGUF publicada |
| Idiomas soportados | Turco (tr) |
| Licencia | CC BY-NC-SA 4.0 |
| Formato de pesos | safetensors (PEFT) y GGUF (repo separado) |

## Arquitectura y entrenamiento

El adaptador se entrena mediante QLoRA con rango 16 y alfa 32 sobre el modelo base `unsloth/Qwen3.5-4B`, un transformer de 4.000 millones de parametros. El conjunto de entrenamiento consta de 14.672 ejemplos sinteticos generados a partir de 3.800 parrafos limpios escritos por IA y 438 terminos (87 de ellos reservados solo para test), degradados de forma basada en reglas con el script `src/kirlet.py` para simular transcripciones ASR reales con muletillas, repeticiones y errores.

El entrenamiento se ejecuto en una Colab Pro L4 durante 1.834 pasos en 2 horas y 24 minutos, alcanzando la mejor perdida de validacion en el paso 1.500 (0,01253). El modo de razonamiento se desactiva en la plantilla de chat con `enable_thinking=False`, lo que indica que el modelo base soporta etiquetas think y que el adaptador se evalua sin ellas.

## Capacidades

- Limpieza de transcripciones ASR en turco: elimina muletillas ("ee", "ii"), frases de relleno ("Oyle.", "Yani."), repeticiones y palabras cortadas.
- Resolucion de autocorrecciones: cuando el hablante rectifica ("...yok vazgectim..."), conserva la ultima version enunciada.
- Correccion ortografica y de puntuacion preservando significado, tono e informacion.
- Correccion de nombres propios y terminos tecnicos mal transcritos mediante notas inyectadas en el mensaje de sistema (por ejemplo, "Klod Kod dersem Claude Code").
- Generacion de texto conversacional en turco con plantilla de chat Qwen.
- No se documentan capacidades de tool calling, agentes, vision ni audio en la informacion disponible.

## Casos de uso

- Post-procesado de dictado por voz en turco: integrar el adaptador en un pipeline que reciba la salida de Whisper o del dictado de Windows y devuelva texto limpio y puntuado, adecuado para notas, correos o documentacion.
- Notas personales y bases de conocimiento: el modelo corrige nombres de herramientas y servicios (Obsidian, Raycast, GitHub, Vercel) cuando se proporcionan como notas de sistema, lo que facilita mantener consistencia terminologica en notas tecnicas.
- Actas y resumenes de reuniones: al eliminar muletillas y titubeos de transcripciones largas, el texto resultante es mas legible para revision humana o para alimentar un resumidor posterior.
- Entrada de texto para aplicaciones de escritorio: la aplicacion Windows publicada por el autor sugiere su uso como capa de limpieza en herramientas de dictado locales.
- Accesibilidad: personas que dictan por limitaciones motoras obtienen texto punteado y limpio sin necesidad de editar manualmente cada transcripcion.
- Normalizacion de vocabulario de dominio: con notas de sistema que definan un glosario (nombres de clientes, productos, acronimos), el adaptador corrige transcripciones erroneas de forma consistente en un flujo de trabajo concreto.
- Generacion de subtitulos o transcripciones para contenido en turco: mejora la calidad de subtitulos automaticos antes de su publicacion.

## Benchmarks y rendimiento

Los resultados publicados por el autor miden WER (Word Error Rate) en conjuntos de prueba propios:

| Version | kor1 WER | kor2 WER | kor2 autocorreccion WER | Test sintetico WER |
|---|---:|---:|---:|---:|
| v1 | 0,112 | 0,192 | 0,517 | — |
| v1.1 | 0,057 | 0,072 | 0,129 | — |
| v1.2 | 0,059 | 0,123 | 0,292 | — |
| v1.3 | 0,071 | 0,138 | 0,356 | 0,043 |
| v1.4 | 0,061 | 0,085 | 0,187 | 0,011 |
| v1.5 | 0,053 | 0,057 | 0,095 | 0,012 |
| v1.6 | 0,070 | 0,073 | 0,136 | 0,013 |

Resultados agregados en 5 conjuntos reales no publicados (WER medio): v1.4 0,159 frente a v1.6 0,155. En el conjunto `gercek`, v1.6 obtiene 0,141 (0,097 en version aproximada) con 26/28 notas correctas, frente a 0,152 (0,096) y 27/28 de v1.4. En `gercek2`, v1.4 obtuvo 0,168 (0,103) con 21/2 notas (dato parcial en la informacion disponible).

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; al cargar el modelo base Qwen3.5-4B en precision completa se requieren aproximadamente 8-10 GB, y en cuantizacion de 4 bits alrededor de 3-4 GB, mas el adaptador LoRA (0,2 GB).
- GPU recomendadas: el entrenamiento se realizo en una NVIDIA L4 (Colab Pro); para inferencia son adecuadas GPUs consumer como RTX 3090 o RTX 4090, y GPUs de datacenter como A100 o H100.
- Cabe en GPU consumer: si, con cuantizacion de 4 bits en GPUs de 8 GB o superiores; en precision completa requiere al menos 12 GB.
- Opciones de despliegue: PEFT con transformers (segun el ejemplo de la model card), llama.cpp u Ollama mediante la version GGUF publicada en `pandakingpunc/megazeka-dikte-tr-GGUF`. No se documenta soporte para vLLM o TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Megazeka-Dikte v1.6 (este) | Adaptador sobre Qwen3.5-4B | No disponible | Limpieza de dictado en turco | CC BY-NC-SA 4.0 | Hugging Face (PEFT y GGUF) |
| Qwen3.5-4B base | 4B | No disponible | Modelo generalista multilingue | No disponible en la informacion | Hugging Face |
| Whisper (ASR) | Variable (tiny a large) | No aplica (audio) | Transcripcion de voz | MIT (segun version) | OpenAI / Hugging Face |

No se dispone de datos de benchmarks comparativos con modelos equivalentes de limpieza de dictado en turco en la informacion proporcionada.

## Limitaciones y advertencias

- Licencia CC BY-NC-SA 4.0: prohibido el uso comercial sin autorizacion; cualquier uso derivado debe compartirse bajo la misma licencia.
- Error conocido documentado: ante "toplanti 09.30 da yok 10.15 te baslayacakmis", el modelo v1.6 devuelve "Toplanti 09.30 da yok, 10.15 te baslayacakmis." en lugar de la version correcta "Toplanti 10.15'te baslayacakmis.", es decir, no siempre resuelve correctamente las autocorrecciones con horas.
- El modelo esta especializado exclusivamente en turco; no se garantiza su comportamiento en otros idiomas.
- Depende del modelo base Qwen3.5-4B: hereda sus sesgos y riesgos de alucinacion, aunque la tarea esta acotada a limpieza de texto.
- El conjunto de evaluacion es mayoritariamente sintetico y propio del autor; los resultados en dominios muy distintos pueden degradarse.
- El uso de notas de sistema para corregir nombres es una funcionalidad dependiente del prompt; sin notas, los nombres mal transcritos no se corrigen.
- No se documentan salvaguardas adicionales frente a contenido sensible en las transcripciones procesadas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/pandakingpunc/megazeka-dikte-tr
- Version GGUF: https://huggingface.co/pandakingpunc/megazeka-dikte-tr-GGUF
- Repositorio GitHub: https://github.com/pandakingpunc/megazeka-dikte
- Aplicacion Windows: https://github.com/pandakingpunc/megazeka-dikte-app
- Dataset de entrenamiento: https://huggingface.co/datasets/pandakingpunc/megazeka-dikte-tr-pairs
- Modelo base: https://huggingface.co/unsloth/Qwen3.5-4B
- Configuracion de entrenamiento: https://github.com/pandakingpunc/megazeka-dikte/blob/main/configs/v16-q35-4b.json
- Plantilla de chat Qwen: https://huggingface.co/unsloth/Qwen3.5-4B/blob/main/chat_template.jinja
- Codigo de formato de mensajes: https://github.com/pandakingpunc/megazeka-dikte/blob/main/src/ortak.py

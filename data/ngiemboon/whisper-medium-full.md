# ngiemboon/whisper-medium-full

## Resumen

Whisper Medium Full — Ngiemboon es un ajuste fino completo del modelo de reconocimiento automatico del habla `openai/whisper-medium` de OpenAI, adaptado especificamente para la transcripcion de ngiemboon (codigo ISO `nnh`), una lengua bantu de las Grassfields de Camerun con tono fonemico. Lo desarrolla el usuario `ngiemboon` en el marco del proyecto MENKIN, orientado a ASR de lenguas de bajos recursos, y resuelve el problema de que los modelos Whisper originales son practicamente inutiles en esta lengua: el modelo zero-shot sobre el mismo conjunto de test ronda el 100 % de WER.

El modelo es un transformer encoder-decoder con 763.857.920 parametros (aproximadamente 764 M), ajustado por completo sin adaptadores (no LoRA) y con pesos EMA. Se entreno sobre unas 40 horas de audio transcrito del corpus unificado MENKIN, que combina lectura de AfriLang, Common Voice 27.0 y grabaciones de estudio para TTS. El resultado es un WER del 22,71 % en el conjunto de test, muy por debajo del 32,2 % que alcanza una variante whisper-small con LoRA.

Es relevante porque demuestra que un ajuste fino completo de Whisper medium sobre un corpus modesto pero bien curado y con ortografia canonica normalizada (incluyendo marcas de tono y caracteres especiales) puede llevar una lengua de bajos recursos de un rendimiento inutilizable a un rendimiento utilizable, con una seleccion de checkpoint honesta guiada por WER de desarrollo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper medium), ajuste fino completo con pesos EMA |
| Parametros totales | 763.857.920 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio de 30 s propia de Whisper medium) |
| Tipos de cuantizacion | no disponible en la informacion proporcionada |
| Idiomas soportados | ngiemboon (nnh) |
| Licencia | cc-by-4.0 |
| Formato de pesos | safetensors |
| Modelo base | openai/whisper-medium |
| Entrada | audio mono a 16 kHz |
| Salida | texto en ortografia canonica ngiemboon con marcas de tono |
| Tamano del repositorio | 3,1 GB |
| Hardware de entrenamiento | 2x RTX 3090 |
| Framework | torch 2.14.1+cu126, transformers 5.22.2, peft 0.21.2, datasets 5.2.0 |

## Arquitectura y entrenamiento

La arquitectura es la de Whisper medium: un transformer encoder-decoder con atencion estandar, preentrenado por OpenAI sobre datos multilingues. En este repositorio se realiza un ajuste fino completo (full fine-tune), sin adaptadores ni LoRA, en precision bf16, con batch efectivo de 16 y un scheduler de warmup lineal. Se emplean pesos EMA para la seleccion final del checkpoint. El entrenamiento se detuvo por early stopping segun el WER de desarrollo: el mejor checkpoint fue la epoca 6 (WER dev 0,2185) y la ejecucion se detuvo tras la epoca 7 al subir el WER dev a 0,2280 y mostrar la perdida de entrenamiento sintomas de memorizacion.

Los datos proceden del corpus unificado MENKIN de ngiemboon: aproximadamente 40 horas de audio transcrito con 19.832 clips de entrenamiento, que combinan lectura de AfriLang, Common Voice 27.0 en `nnh` y grabaciones de estudio para TTS. El preprocesado convierte todo a mono 16 kHz y normaliza a NFC la ortografia canonica, preservando marcas de tono, longitud vocalica, nasalizacion y las letras ɛ ɔ ʉ ŋ ɨ ÿ ẅ ʼ. La particion train/dev/test es disjunta por frase (CV, AfriLang) y disjunta por hablante (fuente TTS). El conjunto de test consta de 967 clips (2,02 h) que nunca se usaron para entrenamiento ni ajuste. No se menciona en la informacion disponible el uso de RLHF ni DPO.

## Capacidades

- Transcripcion de voz a texto en ngiemboon (nnh) a partir de audio mono de 16 kHz.
- Generacion de texto en ortografia canonica con marcas de tono, longitud vocalica, nasalizacion y caracteres especiales (ɛ ɔ ʉ ŋ ɨ ÿ ẅ ʼ).
- Reconocimiento de habla leida y de habla espontanea dentro de los dominios representados en el corpus (AfriLang, Common Voice, fuente TTS).
- Uso como canal de texto (Ch1) dentro del sistema de correccion MENKIN.
- No dispone de soporte documentado de tool calling, function calling, agentes, vision, audio de entrada mas alla del ASR, ni modo de razonamiento explicito.
- Capacidad multilingue limitada: el modelo esta especializado en ngiemboon y no se documenta su comportamiento en otras lenguas.

## Casos de uso

- Transcripcion de corpus linguisticos: investigadores pueden transcribir grabaciones de ngiemboon con marcas de tono para analisis fonologico y lexicografico, aprovechando que el modelo preserva la ortografia canonica normalizada.
- Documentacion de lengua en peligro: equipos de revitalizacion linguistica pueden digitalizar entrevistas y material oral en ngiemboon con un WER del 22,71 %, reduciendo el trabajo manual de transcripcion.
- Subtitulado y archivo de medios: radios comunitarias o productoras pueden generar transcripciones de contenido hablado en ngiemboon para archivo y accesibilidad.
- Componente de sistemas de correccion ASR: el modelo actua como canal de texto en el sistema MENKIN, donde sus salidas se combinan con otras fuentes para reducir errores.
- Investigacion en ASR de bajos recursos: sirve como referencia reproducible de ajuste fino completo de Whisper medium sobre ~40 h de audio, con particiones disjuntas por frase y hablante documentadas.
- Prototipado de asistentes de voz en ngiemboon: desarrolladores pueden integrar el modelo como etapa de reconocimiento en pipelines de voz a texto para aplicaciones locales, siempre que el audio sea limpio y del dominio cubierto.
- Evaluacion comparativa de tecnicas de adaptacion: util para contrastar full fine-tune frente a LoRA (whisper-small + LoRA alcanza 32,2 % de WER en el mismo test) en lenguas con tono.

## Benchmarks y rendimiento

Resultados de WER y CER en el conjunto de test retenido (967 clips, 2,02 h):

| Metrica | Global | AfriLang | Common Voice | Fuente TTS |
|---|---|---|---|---|
| WER | 0,2271 | 0,2127 | 0,2776 | 0,2907 |
| CER | 0,0975 | 0,0993 | 0,0851 | 0,1042 |

Evolucion del WER de desarrollo por epoca:

| Epoca | WER dev |
|---|---|
| 1 | 0,3511 |
| 2 | 0,3056 |
| 3 | 0,2741 |
| 4 | 0,2360 |
| 5 | 0,2322 |
| 6 | 0,2185 |
| 7 | 0,2280 |

Referencias comparativas aportadas por el autor en el mismo test: whisper-small zero-shot ronda el 100 % de WER (inutilizable) y whisper-small con LoRA alcanza 32,2 % de WER y 14,0 % de CER. El WER de test (0,2271) es coherente con el WER de desarrollo (0,2185), lo que indica que la seleccion de checkpoint no sobreajusto al conjunto de desarrollo.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 764 M parametros, en fp16 el modelo ocupa aproximadamente 1,5 GB de pesos, a lo que hay que sumar memoria para activaciones y audio.
- GPU recomendadas: el autor entreno con 2x RTX 3090; para inferencia, una GPU consumer con 8 GB o mas deberia ser suficiente, aunque no se documenta oficialmente.
- Cabe en GPU consumer: si, previsiblemente en tarjetas tipo RTX 3060/3070/4060/4090, si bien la informacion proporcionada no confirma requisitos minimos.
- Opciones de despliegue: al ser un modelo Whisper en safetensors, es compatible con el ecosistema transformers; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / audio | WER en test nnh | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ngiemboon/whisper-medium-full | 763.857.920 | ventana Whisper medium (30 s) | 0,2271 | cc-by-4.0 | Hugging Face |
| whisper-small + LoRA (referencia del autor) | no disponible | ventana Whisper small | 0,3220 | no disponible | no disponible |
| openai/whisper-medium zero-shot | 763.857.920 | ventana Whisper medium (30 s) | ~1,0 (inutilizable) | MIT (modelo base) | Hugging Face |
| openai/whisper-small zero-shot | no disponible | ventana Whisper small | ~1,0 (inutilizable) | MIT (modelo base) | Hugging Face |

Los datos de WER de las alternativas provienen de la propia model card del autor; el resto de campos no disponibles no se documentan en la informacion proporcionada.

## Limitaciones y advertencias

- No es adecuado para audio con ruido intenso ni para dialectos no representados en los datos de entrenamiento, segun el propio autor.
- El WER global del 22,71 % implica que aproximadamente una de cada cuatro palabras se transcribe mal; en Common Voice y en la fuente TTS el WER sube al 27,76 % y 29,07 % respectivamente.
- Riesgo de alucinacion y de sustituciones propias de los modelos Whisper, especialmente en segmentos con silencio, ruido o habla solapada; no se documenta mitigacion especifica.
- Especializado en una unica lengua (ngiemboon); no se garantiza comportamiento correcto en otras lenguas ni en code-switching.
- La licencia cc-by-4.0 permite uso comercial con atribucion, pero conviene revisar las condiciones del modelo base y de los corpus de origen (Common Voice, AfriLang) antes de desplegar en produccion.
- El corpus de entrenamiento es limitado (~40 h) y la particion es disjunta por frase y hablante, pero no se documenta una evaluacion fuera de dominio.
- El modelo esta pensado como canal de texto dentro del sistema MENKIN; su uso aislado en produccion requiere validacion adicional.
- La model card indica que el paper esta en preparacion, por lo que puede haber cambios en la documentacion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ngiemboon/whisper-medium-full
- Modelo base: https://huggingface.co/openai/whisper-medium
- Common Voice (corpus de origen): https://commonvoice.mozilla.org/
- No se han proporcionado enlaces al paper, blog o repositorio del proyecto MENKIN en la informacion disponible.

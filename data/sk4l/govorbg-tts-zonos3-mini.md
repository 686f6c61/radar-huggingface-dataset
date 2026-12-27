# sk4l/GovorBG-TTS-ZONOS3-Mini

## Resumen
GovorBG-TTS-ZONOS3-Mini es un modelo de sintesis de voz (text-to-speech) expresivo en bulgaro con mezcla de codigo (code-switching) bulgaro-ingles, desarrollado por el usuario sk4l y obtenido mediante fine-tuning de Zyphra/ZONOS3-Mini-hf. Resuelve un problema concreto: disponer de TTS bitexto de alta calidad nativa a 44,1 kHz para bulgaro, con prosodia natural, stress lexico movil, emocion inferida del propio texto y clonacion de voz zero-shot, algo escaso en el ecosistema open source para lenguas balcanicas. Su relevancia actual radica en que es un modelo de 1.041.465.640 parametros totales de arquitectura Mixture-of-Experts (aproximadamente 100M activos segun la model card) con licencia Apache 2.0 totalmente permisiva para uso comercial, y con pesos disponibles en safetensors bajo transformers y pesos nativos ZONOS3 para despliegue CUDA/sglang. El contexto y los datos de entrenamiento se detallan abajo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) sobre Zyphra/ZONOS3-Mini, con codec ZAC-1 a 44,1 kHz y encoder de hablante MECT-B2 |
| Parametros totales | 1.041.465.640 (metadatos del Hub); model card: 886M LM MoE |
| Parametros activos | ~100M por token |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos safetensors y pth nativos sin cuantizacion publicada) |
| Idiomas soportados | Bulgaro (bg) e ingles (en), con code-switching inline BG+EN |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers) y model.pth en native_lm/ |

## Arquitectura y entrenamiento
El modelo parte de Zyphra/ZONOS3-Mini, un modelo MoE con 886M parametros de LM y aproximadamente 100M activos por token, acoplado a un codec de audio ZAC-1 a 44,1 kHz y a un encoder de hablante MECT-B2 congelado durante el fine-tuning para preservar la capacidad de clonacion universal de voz. La salida es audio nativo a 44,1 kHz, lo que evita resampling y permite calidad de estudio en sintesis.

El fine-tuning se realizo con SFT completo durante 3 epocas y seleccion mediante "model soup" 50/50 de las epocas 2 y 3. El corpus comprende 243,87 horas (171,58 h de habla bulgara de estudio diversa, 70,0 h de nvidia/hifitts-2 en ingles y 2,29 h reservadas para evaluacion), divididas en 96.719 clips con verificacion dual por ASR (discrepancia inferior al 0,5% de caracteres) y sin pausas problematicas. Se aplico un 50% de dropout de condicionamiento acustico para que la emocion y la entonacion se infieran directamente del texto y su puntuacion, sin necesidad de un LLM director externo. La model card no informa sobre uso de RLHF o DPO.

## Capacidades
- Sintesis de voz expresiva en bulgaro a 44,1 kHz con prosodia y stress lexico movil.
- Inferencia automatica de emocion y tono (enfado, sorpresa, tristeza, calidez, orgullo, sarcasmo, interrogacion) a partir de texto plano y puntuacion, sin etiquetas ni LLM director.
- Clonacion de voz zero-shot a partir de una referencia limpia de 5 a 10 segundos.
- Code-switching bulgaro-ingles e ingles nativo (terminos como Kubernetes, deploy-на, pull request, meeting-а).
- Normalizador búlgaro incluido (bg_normalizer.py): fechas, horas, divisas (лв., €, $), porcentajes, fracciones, numeros romanos y abreviaturas cotidianas y de cocina (с.л., ч.л., гр., мг., кг., мл., л., °C, ул., бул., д-р), con normalizacion de sonoridad de -18 dB RMS y pico de -1 dBFS.
- No dispone de tool calling, razonamiento multi-paso ni capacidades de vision o audio de entrada; es un modelo unicamente de texto a voz.

## Casos de uso
- Atencion al cliente en búlgaro: generar respuestas habladas naturales y emotivas a partir de texto, con la voz de un agente concreto clonado a partir de 5-10 s de grabacion, gracias a la clonacion zero-shot y al modelado de tono inferido del texto.
- Locucion automatica de noticias y contenidos editoriales: la calidad nativa 44,1 kHz y el normalizador búlgaro incluido (fechas, divisas, porcentajes, numeros romanos) permiten pasar texto de redaccion a audio de emision con sonoridad calibrada a -18 dB RMS.
- Audiolibros y ficcion con personajes: la inferencia de emociones como enfado, tristeza, sorpresa o sarcasmo sin etiquetas permite leer dialogos complejos manteniendo la intencion del texto original.
- Contenido tecnico con code-switching: integracion en tutoriales y videos para desarrolladores donde aparecen terminos ingleses en frases búlgaras (Kubernetes, pull request, deploy), resuelto con el soporte BG+EN inline.
- Sistemas de megafonia y anuncios en comercios o transporte bulgaros: generacion offline de avisos con fechas, horas y precios en лв. correctamente verbalizados mediante el normalizador.
- Accesibilidad y lectores de pantalla para usuarios búlgaros: transformacion de texto largo en audio expresivo y comprensible, con vistas a dispositivos moviles donde el modelo MoE de bajo numero de parametros activos ayuda a acotar coste de inferencia.
- Prototipado de asistentes de voz bilingues para la region de los Balcanes: base Apache 2.0 sobre la que hacer fine-tuning adicional o desplegar directamente en entornos CUDA y sglang mediante los pesos nativos incluidos.

## Benchmarks y rendimiento
Los siguientes datos son los declarados por el autor del modelo en su model-index, no verificados de forma independiente. La evaluacion corresponde a GovorBG TTS Eval v1 (50 prompts, hablantes no vistos, referencias limpias a 44,1 kHz):

| Metrica | Valor |
|---|---|
| BG Round-Trip WER (normalizado en digitos, GovorBG v3 STT) | 5,32% |
| Emotion prompts WER | 3,81% |
| BG+EN code-switching WER | 5,07% |
| English regression WER | 4,05% |
| Held-out expressive acoustic loss (nats/frame) | 6,261 |
| Corte prematuro sospechoso (recuento) | 0 |

La model card menciona ademas una mejora del WER en ingles nativo de 5,41% a 4,05% tras el fine-tuning. No se han publicado tablas comparativas frente a modelos de TTS de terceros en la informacion disponible.

## Requisitos de hardware
- VRAM estimada: no disponible de forma oficial. Con 1.041.465.640 parametros (886M en la parte LM), una inferencia en fp32 rondaria aproximadamente 4 GB de pesos mas activaciones; en bf16/fp16 aproximadamente 2 GB mas overhead. Son estimaciones orientativas, no cifras publicadas.
- GPU recomendadas: no disponible en la model card; el autor menciona soporte de despliegue en CUDA y sglang con los pesos nativos (native_lm/model.pth).
- Compatibilidad con GPU de consumo: por el tamano de parametros, el modelo deberia caber en GPUs de consumo modernas (por ejemplo serie RTX 30/40 con 8 GB o mas), pero no hay confirmacion oficial ni requisitos de VRAM documentados.
- Opciones de despliegue: transformers con safetensors (pipeline text-to-speech), pesos nativos ZONOS3 con CUDA/sglang. No se referencia soporte de llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares
No se han proporcionado datos de modelos comparables en la informacion disponible. El modelo base Zyphra/ZONOS3-Mini es el referente directo mas cercano, dado que esta ficha es un fine-tuning del mismo; cualquier otra alternativa de TTS en bulgaro no dispone de cifras publicadas en el material consultado.

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| GovorBG-TTS-ZONOS3-Mini | 1.041.465.640 totales, ~100M activos | No disponible | bg, en | Apache 2.0 | Fine-tuning para búlgaro con code-switching |
| Zyphra/ZONOS3-Mini-hf | 886M LM MoE, ~100M activos | No disponible | No disponible | Apache 2.0 | Modelo base del que deriva el fine-tuning |
| TTS alternativos en bulgaro | No disponible | No disponible | No disponible | No disponible | Sin datos en la informacion proporcionada |

## Limitaciones y advertencias
- Sesgos y alucinaciones: no hay documentacion de sesgos; al ser un modelo de TTS el riesgo de "alucinacion" equivale a errores de pronunciacion o prosodia, y los WER declarados (3,81%-5,32%) indican que sigue existiendo margen de error perceptible.
- Los resultados de benchmarks son declarados por el autor y figuran como no verificados (verified: false) en el model-index; deben tomarse como orientativos.
- El modelo solo cubre bulgaro e ingles; el soporte es desequilibrado hacia el bulgaro (171,58 h frente a 70,0 h en ingles) y el ingles funciona como lengua secundaria con regresion controlada.
- La clonacion de voz zero-shot exige una referencia limpia de 5-10 s; referencias ruidosas o demasiado cortas pueden degradar la similitud. La clonacion conlleva implicaciones eticas y legales de consentimiento que el desarrollador debe gestionar.
- La licencia Apache 2.0 permite uso comercial sin restricciones, pero se recomienda revisar obligaciones de atribucion y la procedencia de las voces clonadas.
- No se documentan requisitos de VRAM, latencia ni throughput; para produccion conviene medir el rendimiento en el hardware objetivo antes de comprometer SLAs.
- El modelo incluye codigo personalizado (custom_code) en transformers; habra que confiar en el repositorio remoto al cargarlo con trust_remote_code, con el riesgo de seguridad que implica.
- El modelo tiene apenas 0 descargas y 0 likes en el momento de la ficha, por lo que su grado de validacion por la comunidad es minimo.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/sk4l/GovorBG-TTS-ZONOS3-Mini
- Modelo base: https://huggingface.co/Zyphra/ZONOS3-Mini-hf
- Dataset de evaluacion referenciado: no disponible como enlace directo (GovorBG TTS Eval v1)
- Corpus de ingles referenciado: nvidia/hifitts-2 (mencionado en la model card; sin enlace incluido en la informacion disponible)
- Audio demos: rutas locales a samples/ dentro del repositorio del modelo en Hugging Face
- Papers, blogs y repositorios adicionales: no disponibles en la informacion proporcionada

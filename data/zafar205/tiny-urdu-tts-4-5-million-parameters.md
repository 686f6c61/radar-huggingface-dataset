# zafar205/tiny-urdu-tts-4.5-million-parameters

## Resumen

tiny-urdu-tts es un modelo de sintesis de voz (text-to-speech) en urdu romanizado desarrollado por el usuario independiente zafar205. Se trata de un fine-tune completo del modelo ingles tiny-voca de n4ze3m, con solo 4,5 millones de parametros y un peso de aproximadamente 21 MB, lo que lo convierte en una propuesta orientada explicitamente a la inferencia en CPU y en navegador sin GPU ni servidor.

El modelo resuelve un nicho concreto: la sintesis de voz en urdu cuando la entrada se escribe en caracteres latinos (roman urdu), un formato muy extendido en mensajeria y redes sociales en Pakistan. Acepta texto como "aap kaise hain?" y genera audio mono a 24 kHz con una unica voz masculina identificada como M2.

Su relevancia actual reside en el tamano y el formato: se distribuye como ONNX para onnxruntime y onnxruntime-web, lo que permite integrarlo en aplicaciones web y dispositivos de bajos recursos. La calidad declarada por el autor es un word error rate del 6,9% medido con Whisper large-v3 sobre frases no vistas, frente al 2,2% de grabaciones reales, un dato que sitúa el modelo en un rango usable pero con margen de mejora claro.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo TTS derivado de tiny-voca; no se detalla la topologia interna) |
| Parametros totales | 4.545.739 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (se distribuye en ONNX y checkpoint PyTorch; no se documentan variantes cuantizadas) |
| Idiomas soportados | Urdu romanizado (ur); unos 100 prestamos del ingles comunes |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (model.onnx) y PyTorch (inference.pt) |
| Frecuencia de muestreo de salida | 24 kHz mono |
| Voces | Una voz masculina (M2) |
| Entrada | IDs de fonemas generados por un fonemizador basado en reglas para roman urdu |
| Tamano del repositorio | 0,1 GB |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna del modelo base tiny-voca, mas alla de describirlo como un modelo TTS ingles pequeno. Lo que si se documenta es el proceso de adaptacion: un fine-tune completo de los 4,5 millones de parametros sobre 5.000 clips (aproximadamente 8 horas de audio) del dataset UrduTTS de kaab4321, durante 25.000 pasos en una GPU de Kaggle. El autor senala que la calidad mejoro al ampliar el conjunto de 1.000 a 5.000 clips, pasando de un WER del 9,6% al 6,9%.

El pipeline de inferencia no consume texto directamente: el texto en roman urdu se convierte en fonemas mediante un fonemizador basado en reglas incluido en el repositorio de GitHub, y el modelo recibe IDs de fonemas junto con tensores auxiliares. Las entradas ONNX son `tokens` y `stress` (int64 de forma [1, N]), `voice` (int64 de forma [1]) y los parametros de control `speed`, `pitch_shift` y `pitch_range` (float32 de forma [1]); la salida es `audio` (float32 de forma [1, samples]). Para el alineamiento se utilizo facebook/wav2vec2-lv-60-espeak-cv-ft. No se documenta el uso de RLHF, DPO ni tecnicas de decodificacion especulativa.

## Capacidades

- Sintesis de voz a partir de texto en urdu romanizado, con salida de audio mono a 24 kHz.
- Control de velocidad, desplazamiento de tono (pitch shift) y rango de tono mediante parametros de entrada.
- Seleccion de voz mediante el parametro `voice` (actualmente una unica voz, M2).
- Lectura de numeros en palabras urdu (por ejemplo, "mere 25 dost hain").
- Pronunciacion de aproximadamente 100 prestamos del ingles comunes adaptados a la fonetica urdu (computer, mobile, doctor, hello, thanks).
- Marcado de consonantes retroflejas mediante mayusculas T, D y R dentro de palabra (por ejemplo, "baRa" frente a "bura").
- Inferencia en CPU y en navegador mediante onnxruntime y onnxruntime-web, sin GPU ni clave de API.
- No soporta tool calling, function calling, razonamiento multi-paso ni otras capacidades de modelos de lenguaje, al ser un modelo puramente TTS.
- No soporta la escritura urdu (script arabe-persa) como entrada.

## Casos de uso

- Accesibilidad web en Pakistan: integrar el modelo en ONNX Web para leer en voz alta contenido escrito en roman urdu directamente en el navegador, sin backend ni coste de API, gracias a sus 21 MB de peso.
- Aplicaciones de mensajeria y asistentes de voz: convertir respuestas de texto en roman urdu a audio en el propio dispositivo, apropiado por la baja huella de memoria y la ejecucion en CPU.
- Kioscos y dispositivos embebidos: desplegar sintesis de voz en hardware sin GPU (Raspberry Pi o similares) usando onnxruntime, con latencia reducida al no requerir red.
- Prototipado rapido de productos de voz para el mercado pakistani: el checkpoint `inference.pt` permite seguir afinando el modelo con tiny-voca sobre nuevos hablantes o dominios.
- Contenido educativo y de divulgacion: generar narraciones de material didactico escrito en roman urdu para consumo en movil, donde el tamano del modelo es determinante.
- Pruebas de concepto de TTS multilingue de bajo coste: servir como base para experimentos de adaptacion a otros idiomas con recursos limitados, dado el bajo coste de entrenamiento observado (25.000 pasos en una GPU de Kaggle).
- Lectura de notificaciones y avisos en aplicaciones moviles: sintetizar mensajes cortos en roman urdu en el terminal del usuario, sin enviar texto a servidores externos por motivos de privacidad.

## Benchmarks y rendimiento

| Metrica | Valor | Condiciones |
|---|---|---|
| Word error rate (WER) | 6,9% | Whisper large-v3 sobre frases no vistas |
| WER con 1.000 clips de entrenamiento | 9,6% | Misma evaluacion, conjunto reducido |
| WER de grabaciones reales (referencia) | 2,2% | Audio humano real |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible, al no tratarse de un modelo de lenguaje. Tampoco se documentan medidas de latencia ni throughput.

## Requisitos de hardware

- VRAM estimada: no aplica en la practica; el modelo pesa unos 21 MB y esta pensado para CPU. En GPU, el consumo seria inferior a 1 GB.
- GPU recomendadas: ninguna necesaria. Cualquier GPU moderna puede ejecutarlo, pero no aporta ventaja significativa frente a CPU.
- Cabe en cualquier GPU de consumo e incluso en dispositivos moviles y navegadores.
- Opciones de despliegue: onnxruntime (CPU), onnxruntime-web (navegador), y PyTorch con el checkpoint `inference.pt` para reentrenamiento mediante tiny-voca.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Idioma | Formato | Licencia | Enfoque |
|---|---|---|---|---|---|
| tiny-urdu-tts (este modelo) | 4,5 M | Urdu romanizado | ONNX, PyTorch | Apache-2.0 | CPU y navegador |
| tiny-voca (modelo base) | No disponible | Ingles | No disponible | Apache-2.0 | TTS ligero |
| Alternativas TTS multilingues de gran tamano (p. ej. familia XTTS) | Cientos de millones | Multiples, incluido urdu | PyTorch | Licencias variables | Calidad alta, requiere GPU |

No se dispone de datos de benchmarks comparativos directos entre estos modelos en la informacion proporcionada. La comparativa se limita a tamano, idioma, formato y licencia.

## Limitaciones y advertencias

- Entrenado con unas 8 horas de audio de un unico hablante, por lo que cabe esperar errores de pronunciacion y un tono ligeramente roboticos.
- Solo cubre alrededor de 100 prestamos del ingles comunes; el resto de palabras inglesas se leen con reglas de ortografia urdu.
- La ortografia del roman urdu es variable, lo que puede provocar lecturas incorrectas de algunas palabras.
- No admite entrada en escritura urdu (script arabe-persa).
- Voz unica masculina (M2), sin variedad de hablantes.
- Riesgo de artefactos y prosodia limitada en frases largas o con puntuacion atipica, dado el reducido conjunto de entrenamiento.
- No se documentan sesgos especificos, aunque al derivar de un modelo ingles y entrenarse con un unico hablante puede reproducir sesgos de pronunciacion y de registro de ese hablante.
- Licencia Apache-2.0: permite uso comercial, pero conviene verificar las condiciones del dataset UrduTTS y del modelo base tiny-voca antes de un despliegue en produccion.
- Para produccion, el WER del 6,9% implica una tasa de error perceptible; se recomienda evaluacion propia sobre el dominio objetivo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/zafar205/tiny-urdu-tts-4.5-million-parameters
- Demo web: https://web-hazel-seven-89.vercel.app/
- Codigo en GitHub: https://github.com/Zafar205/tiny-urdu
- Modelo base tiny-voca: https://github.com/n4ze3m/tiny-voca
- Dataset UrduTTS: https://huggingface.co/datasets/kaab4321/UrduTTS
- Modelo de alineamiento: https://huggingface.co/facebook/wav2vec2-lv-60-espeak-cv-ft

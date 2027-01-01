# zafar205/tiny-urdu-tts-4.5-million-parameters

## Resumen

tiny-urdu-tts es un modelo de síntesis de voz (text-to-speech) para roman urdu desarrollado por el usuario zafar205, construido como un fine-tuning completo del modelo base tiny-voca de n4ze3m (originalmente en inglés). Con apenas 4,5 millones de parámetros y un tamaño de repositorio de 0,1 GB, está diseñado para ejecutarse en CPU o directamente en el navegador mediante ONNX, sin necesidad de GPU, servidor ni clave de API.

El modelo resuelve un problema concreto: la ausencia de opciones ligeras y abiertas de TTS para urdu en formato romanizado, un idioma con escasa representación en el ecosistema de modelos abiertos. Recibe texto en roman urdu (por ejemplo, "aap kaise hain?"), lo convierte a fonemas mediante un fonemizador basado en reglas y genera audio mono a 24 kHz con una única voz masculina etiquetada como M2.

Su relevancia actual radica en la combinación de tamaño mínimo (21 MB), licencia Apache 2.0 y despliegue on-device, lo que lo hace apto para aplicaciones web, dispositivos de baja capacidad y entornos sin conectividad. El autor reporta una tasa de error de palabras del 6,9 % medida con Whisper large-v3 sobre frases no vistas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo TTS derivado de tiny-voca; el autor no detalla la arquitectura interna) |
| Parametros totales | 4.545.739 (4,5 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo TTS, sin ventana de contexto textual publicada) |
| Tipos de cuantizacion | No disponible (se distribuye en ONNX float32 y checkpoint PyTorch; no se documentan cuantizaciones int8/int4) |
| Idiomas soportados | Roman urdu (ur); aproximadamente 100 préstamos comunes del inglés |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (model.onnx), PyTorch (inference.pt), configuración en model.json / config.json |
| Frecuencia de muestreo de salida | 24 kHz mono |
| Voz | Una voz masculina de urdu (M2) |
| Entrada | IDs de fonemas (el texto roman urdu debe pasar antes por el fonemizador del repositorio) |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo. Se sabe que deriva de tiny-voca, un modelo TTS en inglés de n4ze3m con licencia Apache 2.0, y que el proceso de adaptación consistió en un fine-tuning completo de los 4,5 millones de parámetros sobre 5.000 clips (aproximadamente 8 horas de audio) del dataset UrduTTS (kaab4321/UrduTTS), durante 25.000 pasos en una GPU de Kaggle. Para el alineamiento se empleó facebook/wav2vec2-lv-60-espeak-cv-ft.

El pipeline de inferencia recibe IDs de fonemas generados por un fonemizador basado en reglas incluido en el repositorio de GitHub del autor. Las entradas del modelo ONNX son `tokens` y `stress` (int64, forma [1, N]), `voice` (int64, forma [1]), y `speed`, `pitch_shift` y `pitch_range` (float32, forma [1]); la salida es `audio` (float32, forma [1, samples]). El control de velocidad y tono es ajustable en tiempo de inferencia.

## Capacidades

- Síntesis de voz a partir de texto en roman urdu, con una voz masculina (M2).
- Salida de audio mono a 24 kHz.
- Conversión de números a palabras en urdu ("mere 25 dost hain" se lee como palabras urdu).
- Pronunciación de aproximadamente 100 palabras inglesas comunes adaptadas a la fonética urdu ("computer", "mobile", "doctor", "hello", "thanks").
- Marcado de consonantes retroflejas mediante mayúsculas internas (T, D, R): "baRa" frente a "bura".
- Ajuste de velocidad, tono y rango tonal mediante parámetros de inferencia.
- Ejecución en navegador y en CPU mediante onnxruntime / onnxruntime-web.
- No soporta tool calling, agentes ni razonamiento multi-paso (es un modelo TTS).
- No soporta visión, audio de entrada ni modo de razonamiento.

## Casos de uso

- Aplicaciones web de accesibilidad: el modelo cabe en 21 MB y se ejecuta en el navegador con onnxruntime-web, por lo que puede leer en voz alta contenido en roman urdu sin backend ni coste de servidor.
- Dispositivos embebidos y de borde: al ejecutarse en CPU con un footprint de 0,1 GB, es viable en Raspberry Pi o dispositivos IoT para avisos y notificaciones en roman urdu.
- Atención al cliente en roman urdu: puede integrarse en chatbots que respondan en roman urdu para usuarios de Pakistán que escriben en ese alfabeto latino, generando audio en el cliente.
- Herramientas educativas de aprendizaje de urdu: los ejercicios de lectura romanizada pueden convertirse a audio con pronunciación controlada, ajustando velocidad y tono.
- Prototipado rápido de interfaces de voz: la disponibilidad de ONNX y de un checkpoint PyTorch permite iterar en local sin infraestructura GPU.
- Sistemas de avisos y megafonía de bajo coste: mensajes predefinidos o generados dinámicamente en roman urdu para aplicaciones de salud, transporte o comercio local.
- Kioscos y applets sin conectividad: al no requerir API ni conexión a internet, encaja en entornos offline (por ejemplo, terminales de punto de venta con mensajes en roman urdu).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks comparativos con otros modelos en la información disponible. El único dato de calidad reportado por el autor es una tasa de error de palabras (word error rate) del 6,9 % medida con Whisper large-v3 sobre frases no vistas, frente al 9,6 % obtenido con 1.000 clips de entrenamiento; las grabaciones reales puntúan 2,2 %.

| Métrica | Resultado |
|---|---|
| Word error rate (Whisper large-v3, frases no vistas) | 6,9 % |
| Word error rate con 1.000 clips de entrenamiento | 9,6 % |
| Word error rate sobre grabaciones reales | 2,2 % |

## Requisitos de hardware

- VRAM estimada: no aplica en ejecución CPU; en GPU, el checkpoint PyTorch de 4,5 M de parámetros ocupa del orden de decenas de MB (el repositorio completo pesa 0,1 GB).
- GPU recomendadas: no se requiere GPU; cualquier CPU moderna es suficiente. Para fine-tuning, el autor empleó una GPU de Kaggle.
- Cabe en cualquier GPU de consumo y en hardware sin GPU: el modelo ONNX de 21 MB se ejecuta en CPU y en navegador.
- Opciones de despliegue: onnxruntime (CPU), onnxruntime-web (navegador), PyTorch con el repositorio tiny-voca para reentrenamiento. No se documenta integración con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible; el autor no publica mediciones.

## Comparativa con modelos similares

No se dispone de datos comparativos de otros modelos TTS para urdu o roman urdu en la información proporcionada. Como referencia del modelo base:

| Modelo | Parámetros | Idioma | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| tiny-urdu-tts | 4,5 M | Roman urdu | Apache 2.0 | ONNX, PyTorch | Hugging Face (zafar205/tiny-urdu-tts-4.5-million-parameters) |
| tiny-voca (base) | No disponible en la información | Inglés | Apache 2.0 | No disponible | GitHub (n4ze3m/tiny-voca) |
| Otros TTS para urdu | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Entrenado con unas 8 horas de audio de un único hablante, por lo que cabe esperar errores de pronunciación y un timbre ligeramente robótico.
- En inglés solo se soportan alrededor de 100 préstamos comunes; el resto de palabras inglesas se leen con reglas de ortografía urdu.
- La ortografía del roman urdu varía entre hablantes, por lo que algunas palabras pueden pronunciarse de forma incorrecta.
- No se soporta la escritura urdu (اردو) como entrada; solo roman urdu.
- El modelo toma IDs de fonemas, no texto crudo: es obligatorio usar el fonemizador del repositorio para obtener resultados correctos.
- Una sola voz (M2): no hay variedad de voces ni control de género o estilo.
- No hay datos publicados sobre sesgos del modelo ni sobre evaluación en dominios distintos al del dataset UrduTTS.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones del dataset UrduTTS y del modelo base tiny-voca antes de desplegar en producción.
- No se documentan cuantizaciones ni mediciones de latencia, por lo que el rendimiento en producción debe validarse por el usuario.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/zafar205/tiny-urdu-tts-4.5-million-parameters
- Demo web: https://web-hazel-seven-89.vercel.app/
- Repositorio de código: https://github.com/Zafar205/tiny-urdu
- Modelo base tiny-voca: https://github.com/n4ze3m/tiny-voca
- Dataset UrduTTS: https://huggingface.co/datasets/kaab4321/UrduTTS
- Modelo de alineamiento: https://huggingface.co/facebook/wav2vec2-lv-60-espeak-cv-ft
- Fonemizador y cliente web: https://github.com/Zafar205/tiny-urdu/blob/main/web/lib/urdu.ts
- Interfaz de ejemplo: https://github.com/Zafar205/tiny-urdu/blob/main/web/app/page.tsx

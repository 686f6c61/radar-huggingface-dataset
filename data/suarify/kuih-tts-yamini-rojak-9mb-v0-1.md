# Suarify/kuih-tts-yamini-rojak-9mb-v0.1

## Resumen
kuih-tts-yamini-rojak-9mb-v0.1 es un modelo de sintesis de voz (TTS) distribuido en formato ONNX cuantizado a int8 con un tamano de 9,27 MB, desarrollado por Suarify dentro del proyecto Kuih TTS. Genera una unica voz femenina de referencia llamada Yamini, orientada al habla "rojak", es decir, mezcla de ingles, malayo (BM) y chino mandarin (ZH) en una misma frase. El modelo combina una etapa textual y una etapa de audio con arquitectura GAN (etapa de sonido), afinadas directamente sobre unos 2.000 clips clonados de la voz de referencia, con la que se busca un modelo ultraligero desplegable en entornos con recursos muy limitados.

Su relevancia radica en el peso: es un modelo de apenas 9,27 MB que produce audio a 24 kHz mono con control de velocidad, tono y rango tonal, un perfil adecuado para dispositivos embebidos, apps moviles o demos en navegador. Incluye evaluacion ASR con CER sobre diez frases de prueba, con una mediana de 0,00 y peor caso de 0,118 en ingles local. El autor advierte explicitamente de que la calidad todavia no ha sido verificada auditivamente de forma manual por el propio responsable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TTS de dos etapas (etapa de texto + etapa de audio GAN), variante directa afinada desde la voz de referencia v0.2 |
| Parametros totales | no disponible (peso ONNX int8 de 9,27 MB) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica en el sentido de ventana de tokens de LLM; entradas de texto por frase) |
| Tipos de cuantizacion | int8 (formato ONNX) |
| Idiomas soportados | ingles local (EN_LOCAL), malayo (BM), chino mandarin de Malasia (ZH_MY) y mezclas EN+BM, ZH+EN, ZH+BM y triple MIX |
| Licencia | Apache-2.0, con excepciones por licencias upstream declaradas en el repositorio (por ejemplo CC BY-SA 4.0 para lexicones de Wiktionary o hokkien, CC BY 4.0 para fuentes en cantonés) |
| Formato de pesos | ONNX (`yamini_v1_int8.onnx`) |

## Arquitectura y entrenamiento
El modelo sigue una ruta directa de dos etapas: una etapa de texto que convierte la entrada en identificadores de vocabulario (v1.1, tras aplicar la capa local indicada por el autor) y una etapa de sonido con arquitectura GAN que sintetiza la waveform. La etapa de audio fue afinada sobre aproximadamente 2.000 clips clonados de la voz de Yamini (cuenta de Kaggle "seanlon") partiendo de la voz de referencia v0.2. El entrenamiento de la etapa de sonido se limito a 110 minutos de tiempo de computo, acumulando 2.651 pasos, con una `held_spec_loss` que descendio de 4,36 a 2,27.

La entrada del modelo incluye `input_ids` (int64, forma [1,T]), `speed` (float32, factor de velocidad), `pitch` (float32, semitonos de subida o bajada; por defecto 0) y `range` (float32, control de movimiento tonal; 1 normal, 0,5 mas plano, 1,5 mas vivo). El postfiltro de ecualizacion (`--eq`) se implementa en `synth.py` y no dentro del ONNX: `match` aplica una curva ajustada por voz sobre 120 clips retenidos con huecos de hasta 1 dB, `bright` anade unos 3 dB en torno a 3,2 kHz y `off` deja la salida en bruto. La salida es audio mono a 24 kHz.

## Capacidades
- Sintesis de voz en una unica voz femenina de referencia (Yamini) a partir de texto.
- Soporte de habla mixta o "rojak": combinaciones de ingles, malayo y chino mandarin dentro de una misma frase.
- Control de velocidad de habla por parametro (`speed`).
- Control de tono en semitonos (`pitch`) y de variacion tonal (`range`).
- Postfiltros de ecualizacion configurables (`match`, `bright`, `off`).
- Ejecucion ligera con ONNX Runtime, compatible con CPU.
- No se declara soporte de tool calling, agentes ni capacidades multimodales; no disponible.
- No se declara soporte de seleccion de hablante ni de clonacion en inferencia; la voz queda fijada al modelo.

## Casos de uso
- Atender llamadas de atencion al cliente en Malasia con mezcla de ingles, malayo y chino mandarin: el modelo sintetiza frases como "Terima kasih kerana menghubungi kami, ada apa yang boleh saya bantu?" con CER de 0,000 en la muestra publicada, un caso realista para menus de IVR en empresas de la region.
- Anuncios y avisos publicos en autobuses o comercios con mensajes mezclados: la muestra `BUS` obtuvo CER 0,000, por lo que es util para locuciones cortas donde se necesita una voz natural y ligera que corra en un equipo sin GPU.
- Demos interactivas en navegador: al pesar 9,27 MB en int8 y ejecutarse con ONNX Runtime, puede integrarse en una aplicacion web o Electron como componente de lectura de texto sin un backend de inferencia pesado.
- Asistencia a la conduccion o navegacion: las muestras `EN_LOCAL` ("Can you call me back later? I'm driving now.") obtuvieron CER 0,000, un escenario realista para avisos de trafico o recordatorios viales en dispositivos de poca memoria.
- Automatizacion de contenido en redes sociales para publicos trilingues malasios: la mezcla ZH+EN y EN+BM permite narrar publicaciones escritas en rojak sin recortar o traducir las frases.
- Lectura de notificaciones o mensajes de voz en apps de mensajeria: con voz unica pero control de pitch y speed, se puede ajustar la locucion para mensajes cortos de chat con carga ligera por sintesis.
- Generacion de audiolibros o podcasts cortos en BM o ZH_MY: CER de 0,000 en varias frases de prueba indica fidelidad suficiente para contenido informativo con revision humana.
- Prototipado de interfaces de voz en investigacion: el paquete ligero y la licencia Apache-2.0 permiten integrarlo en experimentos academicos de TTS o de evaluacion ASR en mezcla de idiomas.

## Benchmarks y rendimiento

El autor publica evaluacion CER sobre diez frases retenidas, con postfiltro de ecualizacion desactivado y mediana de CER de 0,00:

| Idioma | CER mediano | Frase representativa |
|---|---|---|
| BM | 0,0 | Saya akan sampai dalam lima belas minit, tunggu sekejap ya. |
| EN_LOCAL | 0,118 | Eh boss, the parcel already reach or not ah? |
| EN_LOCAL | 0,0 | Can you call me back later? I'm driving now. |
| ZH_MY | 0,0 | 这个周末我们一起去吃海南鸡饭吧。 |
| ZH_MY | 0,0 | 请问你们几点开门？ |
| MIX_EN_BM | 0,045 | Tolong check email dulu, I need the report by petang ni. |
| MIX_ZH_EN | 0,0 | 你明天有空吗？我们可以meeting一下。 |
| MIX_ZH_BM | 0,0 | 这个地方很cantik，下次我们再来。 |
| MIX_TRI | 0,056 | 我已经send给你了, tolong semak, then reply me okay? |
| BUS | 0,0 | Terima kasih kerana menghubungi kami, ada apa yang boleh saya bantu? |

Estos resultados reflejan unicamente inteligibilidad medida por ASR, no calidad perceptiva. No se han publicado resultados de benchmarks comparativos con otros modelos TTS en la informacion disponible.

## Requisitos de hardware
- VRAM: practicamente nula en modelo completo (ONNX int8 de 9,27 MB); el consumo en RAM es del orden de decenas de MB, dominado por el runtime de ONNX y las librerias de audio.
- GPU: no requiere GPU; funciona en CPU. No hay guias especificas para A100, H100 o RTX 4090 en la informacion disponible.
- Cabe en cualquier GPU de consumo e incluso en dispositivos sin GPU (moviles, Raspberry Pi, navegador).
- Despliegue: via ONNX Runtime con Python (`onnxruntime`, `soundfile`, `numpy`, `misaki==0.9.4` y los segmentadores de fonemas para mandarin), ejecutando `synth.py`. No se mencionan soportes de vLLM, llama.cpp, Ollama o TGI, que no aplican a un TTS.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros (peso) | Idiomas | Licencia | Formato | Rendimiento declarado |
|---|---|---|---|---|---|
| kuih-tts-yamini-rojak-9mb-v0.1 | 9,27 MB int8 | EN, BM, ZH y mezclas rojak | Apache-2.0 con excepciones upstream | ONNX | CER mediano 0,00 en 10 frases retenidas; peor caso 0,118 |
| Piper TTS (referencia general) | Tipicamente 5-100 MB | Multiples | MIT / varios | ONNX | No disponible en esta informacion; no comparable |
| Coqui XTTS v2 | Del orden de cientos de MB a GB | Multiples | Licencia Coqui con restricciones | PyTorch | No disponible en esta informacion |
| Meta MMS-TTS | Del orden de cientos de MB | Multiples (incluye malayo) | CC BY-NC 4.0 | PyTorch | No disponible en esta informacion |

Los valores de los modelos comparados se anotan como referencia general de categoria, no extraidos de una evaluacion necesaria para esta ficha. La principal diferencia del modelo de Suarify es el peso (9,27 MB), la especializacion en rojak de Malasia y la licencia Apache-2.0.

## Limitaciones y advertencias
- El propio autor declara que el modelo aun no ha sido verificado auditivamente ("not yet ear-checked by the owner"); la calidad perceptiva no esta validada por escucha humana.
- Voz unica: solo esta disponible la voz femenina Yamini; no es un modelo multi-hablante ni de clonacion en inferencia.
- No se declara sesgo de entrenamiento, pero el dataset de 2.000 clips clonados proviene de una cuenta de Kaggle y no esta descrito en composicion; riesgo no evaluado de sesgo de acento o estilo.
- Riesgo de alucinacion en IA generativa: en TTS se traduce en artefactos o pronunciaciones incorrectas, especialmente en ingles local (CER 0,118 en una de las frases) y en codigos mixtos sin cobertura (CER 0,045 y 0,056 en muestras mixtas).
- El postfiltro de ecualizacion vive en el codigo Python (`synth.py`) y no dentro del ONNX; integrarlo mal degrada la salida.
- El archivo `yamini_v1_int8.onnx` no se distribuye en el repo Git (ignorado por `.gitignore`); hay que copiarlo manualmente segun las instrucciones del autor, lo que complica el despliegue automatizado.
- Instalacion fragil: el autor pide `misaki==0.9.4` y utilidades de segmentacion de mandarin no presentes en el repo; versiones diferentes probablemente rompan la inferencia.
- Licencia: Apache-2.0 en pesos y codigo, pero con excepciones por licencias upstream (por ejemplo CC BY-SA 4.0 para lexicones y CC BY 4.0 para fuentes en cantonés). Hay que revisar `LICENSE` y `NOTICE` del repositorio GitHub antes de uso comercial.
- Sin garantia: el autor explicita que el modelo se entrega AS IS, sin responsabilidad por uso.
- Rendimiento de idiomas fuera de EN_LOCAL, BM y ZH_MY no disponible; no se recomienda para uso multilingue fuera de esos codigos.
- No se declaran pruebas de velocidad, latencia ni estabilidad en produccion; el modelo tiene muy pocas descargas (0) y no hay comunidad que haya validado resultados.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/Suarify/kuih-tts-yamini-rojak-9mb-v0.1
- Repositorio GitHub del proyecto: https://github.com/suarify/kuih-tts
- Cuenta del autor en Hugging Face: https://huggingface.co/Suarify
- Muestras de audio publicadas en la model card: https://huggingface.co/Suarify/kuih-tts-yamini-rojak-9mb-v0.1/resolve/main/samples/01_BM.wav (y sucesivas 02 a 10)
- Cuenta de Kaggle de la voz de referencia: https://www.kaggle.com/seanlon

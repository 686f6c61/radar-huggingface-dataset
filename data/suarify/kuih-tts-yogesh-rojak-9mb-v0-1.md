# Suarify/kuih-tts-yogesh-rojak-9mb-v0.1

## Resumen

kuih-tts-yogesh-rojak-9mb-v0.1 es un modelo de síntesis de voz (TTS) en formato ONNX int8 de 9,27 MB, con una voz femenina concreta ("Yogesh", inicializada como voz de referencia con K 64) que sintetiza texto en un registro "rojak", es decir, malayo (BM), inglés y chino mandarín, incluyendo mezclas de los tres idiomas en una misma frase. Lo publica el usuario Suarify en Hugging Face, asociado al proyecto suarify/kuih-tts, con licencia Apache-2.0 y sin necesidad de token ni acceso privado.

A diferencia de un modelo generativo de texto, este artefacto es un generador acústico: la etapa de texto se resuelve con un vocabulario propio v1.1 y, según la model card, la etapa de sonido (GAN) se ha ajustado desde la voz de referencia v0.2 sobre unas 2.000 muestras clonadas de referencia y un límite temporal de entrenamiento de 110 minutos (2.651 pasos). El modelo acepta controles de velocidad, tono y rango de entonación, y la salida es audio mono a 24 kHz.

Su relevancia es práctica: el peso int8 de 9 MB permite desplegar TTS multilingüe malayo/inglés/chino en entornos con poquísima memoria, incluidos navegador, móvil o CPU, y evaluar su calidad mediante CER con ASR sobre frases aisladas. La model card advierte de que la calidad todavía no ha sido validada a oído por el propietario.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TTS en dos etapas: etapa de texto (vocabulario v1.1, K 64) y etapa de sonido basada en GAN, exportada a ONNX e cuantizada a int8 |
| Parametros totales | No disponibles (peso int8 de 9,27 MB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (TTS por frase; entrada `input_ids` int64 [1,T]) |
| Tipos de cuantizacion | int8 (ONNX) |
| Idiomas soportados | Malayo (BM), inglés (incluida variante local EN_LOCAL) y chino mandarín (ZH_MY), con mezclas EN/BM/ZH |
| Licencia | Apache-2.0 (con excepciones de licencias upstream declaradas en el repo) |
| Formato de pesos | ONNX (`yogesh_v1_int8.onnx`, no incluido en el repo git) |

## Arquitectura y entrenamiento

La model card describe una ruta directa de dos etapas: una etapa de texto que convierte los `input_ids` (vocabulario v1.1 tras una capa local) en representación intermedia, y una etapa de sonido basada en GAN que sintetiza la onda de audio. La etapa de sonido se ha afinado desde la voz de referencia v0.2 sobre aproximadamente 2.000 clips clonados de referencia de la voz Yogesh (cuenta de Kaggle `seanlon`), con un tope de 110 minutos y 2.651 pasos, y una pérdida de espectro "held_spec_loss" que baja de 4,36 a 2,27.

El modelo admite controles explícitos en la entrada: `speed` (1 = normal, >1 más rápido), `pitch` (semitonos arriba/abajo, por defecto 0) y `range` (movimiento de tono: 1 normal, 0,5 más plano, 1,5 más vivo). El ajuste `--eq` es un posfiltro posterior en `synth.py`, no está dentro del ONNX: `match` aplica una curva por voz ajustada sobre 120 clips retenidos (huecos ≤ ~1 dB entre estudiante y clon), `bright` añade ~3 dB en torno a 3,2 kHz y `off` devuelve la salida cruda. El resultado se entrega a 24 kHz mono.

## Capacidades

- Síntesis de voz femenina a partir de texto en malayo, inglés (variante local) y chino mandarín.
- Síntesis de frases mezcladas o code-switching EN/BM, ZH/EN, ZH/BM y trilíngüe (MIX_TRI).
- Control de velocidad de habla, tono (semitonos) y rango de entonación.
- Posfiltrado de ecualización por voz (`match`, `bright`, `off`).
- Entrada de texto con segmentación específica para mandarín (requiere herramientas de segmentación y fonemas de mandarín en `misaki==0.9.4`).
- Ejecución en ONNX Runtime sin GPU obligatoria y sin token de Hugging Face.
- No dispone de tool calling, razonamiento agéntico, visión, audio de entrada ni función de conversación; es exclusivamente texto a voz.

## Casos de uso

- Atención al cliente en Malasia/Singapur: mensajes de bienvenida y respuesta automática con frases mezcladas EN/BM o ZH/EN, aprovechando que la CER retenida medida en la categoría BUS es 0,0 en la frase de ejemplo.
- Anuncios y avisos en comercio local: generación de avisos bilingües (p. ej. "这个周末我们一起去吃海南鸡饭吧。" o "Tolong check email dulu, I need the report by petang ni.") con un peso de 9 MB desplegable en un reproductor o en un dispositivo empotrado.
- Asistentes de voz embebidos y aplicaciones móviles: el modelo cabe en memoria de un móvil o en CPU sin GPU, y el cliente ONNX Runtime es multiplataforma (pip install onnxruntime).
- Audiolibros o boletines breves en registro "rojak": lectura de titulares y noticias con cambios de idioma dentro de la misma locución, ajustando `speed` y `range` para adecuarse al ritmo.
- Pruebas de accesibilidad en interfaces web: generación de respuestas habladas para lectores de pantalla o formularios en los tres idiomas cubiertos, usando el posfiltro `match` para uniformidad de timbre.
- Evaluación de viabilidad de TTS de bajo coste en investigación: repo de 0,0 GB, licencia Apache-2.0 y CER medidos con ASR permiten comparar rápidamente el modelo frente a alternativas más pesadas antes de decidir un despliegue.
- Prototipado de voces y clonación: la model card indica que la voz parte de "Yogesh" como inicializador de voz de referencia; sirve como base para afinado sobre un corpus pequeño (el ejemplo usa 2.000 clips y 110 minutos).

## Benchmarks y rendimiento

La model card informa de CER (evaluación con ASR, `--eq off`) sobre 10 frases de texto, con mediana 0,00:

| Idioma/mezcla | CER | Frase de ejemplo |
|---|---|---|
| BM | 0,188 | Saya akan sampai dalam lima belas minit, tunggu sekejap ya. |
| EN_LOCAL | 0,118 | Eh boss, the parcel already reach or not ah? |
| ZH_MY | 0,0 | 这个周末我们一起去吃海南鸡饭吧。 |
| MIX_EN_BM | 0,0 | Tolong check email dulu, I need the report by petang ni. |
| MIX_ZH_EN | 0,0 | 你明天有空吗？我们可以meeting一下。 |
| MIX_ZH_BM | 0,0 | 这个地方很cantik，下次我们再来。 |
| MIX_TRI | 0,056 | 我已经send给你了, tolong semak, then reply me okay? |
| BUS | 0,0 | Terima kasih kerana menghubungi kami, ada apa yang boleh saya bantu? |
| EN_LOCAL | 0,0 | Can you call me back later? I'm driving now. |
| ZH_MY | 0,0 | 请问你们几点开门？ |

No se han publicado resultados de benchmarks comparativos frente a otros modelos TTS (p. ej. MOS, MCD o CER sobre corpus estándar) en la información disponible. La model card indica que la evaluación a oído del propietario no se ha realizado todavía ("Not yet ear-checked by the owner").

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: no se especifica; el archivo int8 ocupa 9,27 MB y el runtime es ONNX Runtime, por lo que cabe en menos de 1 GB de memoria total del proceso (estimación conservadora basada en el tamaño del peso).
- GPU recomendadas: no disponibles. El modelo no declara requisitos de GPU; el ejemplo de uso es de CPU con `onnxruntime`.
- Cabe en GPU de consumo (RTX 4090, RTX 3060, etc.) y en CPU de móvil o portátil sin problema por tamaño; el cuello de botella será la velocidad de generación, que no se ha publicado.
- Opciones de despliegue: ONNX Runtime (`pip install onnxruntime soundfile numpy misaki==0.9.4` más utilidades de segmentación y fonemas de mandarín) con el script `synth.py`; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un TTS ONNX).
- Latencia y throughput estimados: no disponibles (no se publican tiempos de generación ni RTF).

## Comparativa con modelos similares

No se han encontrado modelos comparables en la información proporcionada; la model card no cita alternativas de TTS. Como referencia estructural, este modelo es un TTS int8 de 9 MB con soporte de code-switching EN/BM/ZH; no se dispone de datos para comparar parámetros, contexto, rendimiento ni disponibilidad con otros modelos de la misma categoría.

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| kuih-tts-yogesh-rojak-9mb-v0.1 | No disponible (9,27 MB int8) | No aplica (TTS por frase) | CER medio 0,00-0,188 en 10 frases | Apache-2.0 | Hugging Face, público |
| Alternativa 1 | No disponible | No disponible | No disponible | No disponible | No disponible |
| Alternativa 2 | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- La propia model card indica que la calidad no ha sido comprobada a oído por el propietario; las métricas se limitan a 10 frases y CER con ASR, sin MOS ni evaluación perceptual.
- Los benchmarks son de muestra muy reducida (10 frases, con CER mediano 0,00 y casos de 0,118-0,188 en BM y EN_LOCAL); no constituyen una evaluación representativa de un corpus completo.
- El archivo `yogesh_v1_int8.onnx` no está en el repositorio git (los `*.onnx` están ignorados); hay que obtenerlo por otra vía (la model card apunta a una ruta local `D:\VoiceAITRaining\Yogesh\yogesh_v1\`), lo que complica la reproducibilidad y la descarga directa.
- El tamaño del repositorio en Hugging Face aparece como 0,0 GB, coherente con la ausencia de los pesos.
- Requiere dependencias concretas y fijadas (`misaki==0.9.4` y herramientas de segmentación y fonemas de mandarín), lo que puede presentar problemas de instalación.
- La model card advierte de licencias upstream con condiciones propias (por ejemplo CC BY-SA 4.0 de Wiktionary o de léxicos hokkien, y CC BY 4.0 de fuentes cantonés); conviene revisar `LICENSE` y `NOTICE` del repositorio GitHub suarify/kuih-tts antes de uso comercial.
- No hay garantía: el modelo se ofrece "AS IS" sin garantía de ningún tipo, expresa o implícita.
- Limitaciones idiomáticas: el alcance declarado es BM, inglés local y ZH_MY, incluidas mezclas; no se declaran otros idiomas ni contextos largos.
- Sesgos y alucinaciones: no se documentan sesgos conocidos; al ser un TTS de una única voz femenina no se cubren otras voces ni acentos.
- La salida se fija a 24 kHz mono; la ecualización `match` o `bright` es un posfiltro del script, no parte del modelo, y debe aplicarse manualmente si se quiere ese timbre.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Suarify/kuih-tts-yogesh-rojak-9mb-v0.1
- Repositorio GitHub del proyecto: https://github.com/suarify/kuih-tts
- Muestras de audio del modelo (en la propia model card):
  - https://huggingface.co/Suarify/kuih-tts-yogesh-rojak-9mb-v0.1/resolve/main/samples/01_BM.wav
  - https://huggingface.co/Suarify/kuih-tts-yogesh-rojak-9mb-v0.1/resolve/main/samples/07_MIX_TRI.wav
  - https://huggingface.co/Suarify/kuih-tts-yogesh-rojak-9mb-v0.1/resolve/main/samples/08_BUS.wav
- No se han encontrado papers, blogs ni demos adicionales en la información disponible.

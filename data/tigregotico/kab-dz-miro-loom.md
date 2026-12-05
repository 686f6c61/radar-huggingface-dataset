# TigreGotico/kab-DZ-miro-loom

## Resumen

kab-DZ-miro-loom es un modelo de síntesis de voz (text-to-speech) para el idioma cabilio (kabyle, código ISO `kab`), desarrollado por TigreGotico. Se trata de un modelo VITS (Variational Inference with adversarial learning for end-to-end Text-to-Speech) exportado a formato GGUF que integra en un único fichero tanto la red neuronal generadora de audio como el front-end de conversión de ortografía a IPA (orthography2ipa), un intérprete Lua con las reglas compiladas del cabilio argelino (kab-DZ). El modelo deriva del checkpoint original de Phoonnx (Phoonnx/phoonnx_kab-DZ_miro_o2i) y está pensado para ejecutarse sobre el motor loom (loom-py-rt 1.0.0 o loom.cpp).

El modelo resuelve el problema de disponer de TTS offline y ligero para una lengua de bajos recursos como el cabilio, con un total de 15.634.371 parámetros y un tamaño de repositorio de 0,1 GB. Al empaquetar el front-end fonémico junto con la red VITS, elimina la dependencia de librerías externas de normalización: la entrada es texto cabilio en ortografía latina y la salida es audio a 22050 Hz.

Su relevancia radica en la portabilidad (un solo fichero GGUF, ejecutable en CPU de portátil con un factor de tiempo real de 0,039) y en la verificación de paridad frente a la voz ONNX original, con correlación de forma de onda de 0,99999999 y WER de ASR de 0,360 frente a 0,372 del modelo de referencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VITS (text-to-speech end-to-end, generativa adversarial) con front-end orthography2ipa (intérprete Lua) |
| Parametros totales | 15.634.371 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (una invocación procesa una única frase) |
| Tipos de cuantizacion | no disponible (fichero GGUF ya empaquetado; no se documentan variantes) |
| Idiomas soportados | cabilio (kab, ortografía latina kab-DZ) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (`kab-DZ-miro-tts.gguf` y `kab-DZ-miro.gguf`) |

## Arquitectura y entrenamiento

El modelo es un VITS, una arquitectura de síntesis de voz end-to-end que combina un codificador de texto, un predictor de duración, un flujo normalizador y un decodificador generativo entrenado con pérdidas adversariales y de coincidencia espectral. El checkpoint exportado corresponde al paso 1.950.648 (época 2.499) del entrenamiento original de Phoonnx, exportado mediante loom-exporter con la opción `--phonemizer`. El fichero `kab-DZ-miro-tts.gguf` integra los grafos VITS, el intérprete o2i y la representación intermedia (IR) kab-DZ; el fichero alternativo `kab-DZ-miro.gguf` contiene la misma voz y las mismas reglas kab-DZ (revisión `sha256:95d07b55...`, orthography2ipa 7.147.0a1) pero está pensado para loom.cpp con el fonemizador leído desde el propio fichero.

No se documentan en la información disponible detalles sobre el corpus de entrenamiento (número de tokens, horas de audio, composición del dataset) ni sobre el uso de RLHF/DPO, algo esperable en un modelo TTS. La innovación técnica destacable es el empaquetado del front-end fonémico dentro del GGUF: el modelo declara su propia frecuencia de muestreo y ejecuta las reglas de conversión ortografía→IPA sin normalización de texto adicional, ya que el cabilio no la requiere. Se verificó la paridad del front-end con 2000 frases de Common Voice Kabyle (2000 idénticas frente a `orthography2ipa.transcribe`) y la paridad de audio con 50 frases (50 idénticas frente a los ids de phoonnx, misma semilla).

## Capacidades

- Síntesis de voz a partir de texto cabilio en ortografía latina, con salida de audio a 22050 Hz.
- Conversión de ortografía a IPA (fonemización) expuesta como operación independiente (`phonemize`).
- Generación determinista controlable mediante semilla (`seed`), lo que permite reproducibilidad.
- Ejecución offline en CPU sin dependencias de servicios en la nube.
- Integración en dos motores: loom-py-rt 1.0.0 (Python) y loom.cpp (CLI).
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso (no es un modelo de lenguaje).
- No soporta visión, audio de entrada ni modo thinking.
- Capacidad multilingüe limitada exclusivamente al cabilio (kab).

## Casos de uso

- Lectura de contenido en cabilio para accesibilidad: convertir artículos, noticias o documentación en cabilio a audio para personas con discapacidad visual o para consumo en formato pódcast, aprovechando que el modelo funciona offline en CPU.
- Locución para aplicaciones móviles y de escritorio: integrar el GGUF en una app que necesite voz sintética en cabilio sin conectividad, con un factor de tiempo real de 0,039 en CPU de portátil.
- Preservación lingüística y corpus orales: generar audio de referencia para proyectos de documentación del cabilio, usando la operación `phonemize` para obtener transcripciones IPA verificables.
- Sistemas de navegación y avisos por voz: producir mensajes cortos (una frase por llamada) en cabilio para interfaces de voz embebidas, dado el bajo consumo de recursos del modelo.
- Doblaje y postproducción de vídeo en cabilio: sintetizar frases sueltas para insertar en vídeos educativos o divulgativos, controlando la semilla para mantener coherencia entre tomas.
- Investigación en TTS de bajos recursos: servir como referencia reproducible (paridad verificada con phoonnx) para comparar nuevas arquitecturas o métodos de cuantización en lenguas minorizadas.
- Pruebas de ASR en cabilio: generar pares texto-audio controlados para evaluar sistemas de reconocimiento de voz, como se hizo con el conformer de NVIDIA en la model card.

## Benchmarks y rendimiento

| Prueba | Resultado |
|---|---|
| IPA del fichero frente a `orthography2ipa.transcribe(text, "kab-DZ")`, 2000 frases de Common Voice Kabyle | 2000 idénticas |
| Audio desde texto frente a audio desde ids de phoonnx, misma semilla, 50 frases | 50 idénticas |
| WER de ASR (NVIDIA Kabyle conformer), 50 frases | 0,360 (voz ONNX de phoonnx: 0,372) |
| Factor de tiempo real en CPU de portátil | 0,039 |
| Correlación de forma de onda frente a phoonnx con escalas de ruido a 0, 24 frases | 0,99999999, misma longitud |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; con 15,6 M de parámetros el modelo es muy ligero y cabe holgadamente en cualquier GPU consumer, aunque la model card solo documenta ejecución en CPU.
- GPU recomendadas: no disponible; cualquier GPU con soporte para el motor loom sería suficiente, pero no se especifican modelos concretos.
- Cabe en GPU consumer: sí, por tamaño (15,6 M de parámetros, repositorio de 0,1 GB), aunque no se documenta soporte GPU explícito.
- Opciones de despliegue: loom-py-rt 1.0.0 (Python, vía `loom.Model.from_file`) y loom.cpp (CLI `loom_cli --model ... --prompt ... --out ...`). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: factor de tiempo real de 0,039 en CPU de portátil (aproximadamente 25 veces más rápido que tiempo real).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TigreGotico/kab-DZ-miro-loom | 15,6 M | una frase por llamada | WER ASR 0,360; RTF 0,039 | Apache 2.0 | GGUF, loom |
| Phoonnx/phoonnx_kab-DZ_miro_o2i | no disponible | no disponible | WER ASR 0,372 | no disponible | ONNX |
| Otros TTS para cabilio | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Los dígitos no se leen: el fichero no incluye normalización de texto y el motor descarta los dígitos. Hay que escribir los números como palabras o expandirlos antes de la llamada.
- Una invocación procesa una única frase: el motor no divide el prompt en oraciones, por lo que para obtener las pausas de la voz de phoonnx hay que llamar una vez por frase.
- El fichero `kab-DZ-miro.gguf` no está firmado; el motor solo lo carga con `LOOM_VERIFY=warn`.
- Riesgo de alucinación no aplicable en el sentido habitual de los LLM, pero sí de artefactos acústicos o pronunciaciones erróneas fuera de la distribución de entrenamiento.
- Sesgos conocidos: no documentados en la información disponible; al entrenarse con Common Voice y datos de Phoonnx, puede reflejar los sesgos de acento y demografía de esas fuentes.
- Limitación de idioma: solo cabilio (kab); no admite otros idiomas ni code-switching.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene revisar la licencia del modelo base Phoonnx/phoonnx_kab-DZ_miro_o2i, que no se detalla en la información disponible.
- Para producción: fijar la versión del motor (loom-py-rt 1.0.0) y verificar el sha256 del GGUF, ya que el comportamiento depende del runtime y de la revisión de las reglas o2i.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/TigreGotico/kab-DZ-miro-loom
- Modelo base (Phoonnx): https://huggingface.co/Phoonnx/phoonnx_kab-DZ_miro_o2i
- Repositorio orthography2ipa: https://github.com/TigreGotico/orthography2ipa
- loom-exporter (issues #101, #105, #106): https://github.com/loom-ai-org/loom-exporter
- Motor loom-py-rt: `pip install loom-py-rt==1.0.0`

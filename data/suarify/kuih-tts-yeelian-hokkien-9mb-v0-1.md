# Suarify/kuih-tts-yeelian-hokkien-9mb-v0.1

## Resumen

kuih-tts-yeelian-hokkien-9mb-v0.1 es un modelo de síntesis de voz (TTS) en formato ONNX int8 de 9,27 MB, publicado por el usuario Suarify. Genera voz femenina en hokkien (variante de Singapur y Malasia) a partir de texto en hanzi, y no soporta inglés, malayo ni mandarín. Su nombre interno, yeelian_v1, indica que deriva de la voz Yeeling con una capa fonética específica de hokkien.

El modelo se construyó con destilación: un modelo maestro de TTS en hokkien clonó la voz de referencia de Yeeling sobre 2.000 líneas; un verificador ASR filtró esas muestras hasta dejar 1.121 líneas con tasa de error de carácter (CER) ≤ 0,35 (mediana 0,30); y el estudiante se afinó sobre ellas, con la etapa de texto detenida a los 8 minutos y la etapa de sonido entrenada 60 minutos. Por su tamaño y licencia Apache-2.0, es relevante para despliegues ligeros de TTS en hokkien sin GPU, algo poco cubierto en modelos abiertos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (pipeline TTS en dos etapas: etapa de texto y etapa de sonido) |
| Parametros totales | No disponible (peso int8 ONNX de 9,27 MB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Int8 (ONNX) |
| Idiomas soportados | Hokkien (variante Singapur/Malasia); no soporta ingles, malayo ni mandarin |
| Licencia | Apache-2.0 (con componentes de terceros: CC BY-SA 4.0, MERaLiON Public Licence v3) |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

El modelo sigue un esquema en dos etapas (texto y sonido) heredado de la voz Yeeling, adaptado con una capa fonética específica de hokkien. La entrada es `input_ids` de tipo int64 con forma [1,T] generados por `frontend/hokkien_layer.py`, junto con los controles flotantes `speed`, `pitch` y `range`. El front end convierte hanzi en sílabas de hokkien con tonos usando el diccionario Minnan del Ministerio de Educación de Taiwán (vía `hokkien_g2p.py`) más vocabulario de Singapur y Malasia. Los tonos 1/2/3/5 reutilizan marcas tonales del modelo de mandarín y los tonos 4/7/8 usan marcas nuevas (ids 26-28).

El entrenamiento consistió en tres pasos: un modelo maestro de TTS en hokkien clonó la voz de Yeeling sobre 2.000 líneas; un ASR verificador (MERaLiON-3-3B-ASR) transcribió cada clip y se conservaron 1.121 con CER ≤ 0,35; y el estudiante se afinó sobre esas líneas, con la etapa de texto detenida anticipadamente a los 8 minutos y la etapa de sonido entrenada 60 minutos (held_spec_loss de 3,96 a 2,38). No se indica uso de RLHF ni DPO. La salida es audio mono a 24 kHz.

## Capacidades

- Síntesis de voz femenina en hokkien a partir de texto en hanzi (variante Singapur/Malasia).
- Control de velocidad (`speed`), tono en semitonos (`pitch`) y rango entonativo (`range`).
- Conversión G2P (grafema a fonema) integrada con léxico de hokkien de Taiwán y vocabulario SG/MY (por ejemplo, 巴剎, 咖啡).
- Inferencia en ONNX int8 con onnxruntime, sin necesidad de GPU.
- No incluye tool calling, agentes ni capacidades de visión o audio de entrada.
- No soporta inglés, malayo ni mandarín.

## Casos de uso

- Amenizar contenido educativo en hokkien: leer frases cortas o textos escolares generados en hanzi con la voz femenina y controles de velocidad para adaptar el ritmo a estudiantes principiantes.
- Accesibilidad de bajo coste: integrar TTS en dispositivos sin GPU o en navegador para leer notificaciones o textos en hokkien con un runtime ONNX de 9 MB.
- Prototipos de asistentes de voz en Singapur y Malasia: generar respuestas habladas en hokkien dentro de una app móvil usando el modelo como salida de un pipeline de texto, con control de tono y velocidad.
- Locución de audioguías o cartelería hablada: sintetizar guiones turísticos breves en hanzi para lengua hokkien, dado el tamaño reducido que permite empaquetar el modelo en kioscos o puntos de información.
- Generación de datos para investigación lingüística: producir muestras de voz controladas (pitch, speed) para estudios fonéticos o para validar otros sistemas ASR de hokkien.
- Prueba de integración en aplicaciones de transcripción inversa: usar las muestras generadas para comprobar un ASR en hokkien y detectar variantes ortográficas (por ejemplo, 这/即), ya que el propio autor documenta estos desajustes.

## Benchmarks y rendimiento

El autor reporta calidad sobre 125 líneas de hokkien no vistas en entrenamiento, evaluadas con MERaLiON-3-3B-ASR en CER normalizada a chino simplificado:

| Metrica | Valor |
|---|---|
| CER mediana, 125 lineas hold-out | 0,40 |
| CER mediana, clips del maestro | 0,30 |
| Lineas con CER ≤ 0,35 | 54 de 125 |
| Lineas de 5 caracteres o menos | CER mediana superior a 1 (18 de 125 lineas mal reconocidas) |

Parte del error procede de variantes ortográficas de hokkien que el ASR escribe de forma distinta (这/即, 啥物/啥乜), no de mala pronunciación. El autor indica que las salidas no han sido revisadas a oído por el propietario. No se han publicado resultados comparativos con otros modelos TTS en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos ocupan 9,27 MB en int8, por lo que cabe en CPU y en cualquier GPU con memoria mínima; el consumo real de memoria del runtime no se declara.
- GPU recomendadas: no disponibles; por tamaño, cualquier GPU consumer, incluidas RTX 3000/4000 de gama baja o incluso sin GPU, con onnxruntime.
- Cabe en GPU consumer: sí, y en CPU.
- Opciones de despliegue: onnxruntime; el autor no menciona vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tamano | Idioma | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| kuih-tts-yeelian-hokkien-9mb-v0.1 | 9,27 MB int8 ONNX | Hokkien SG/MY | Apache-2.0 | Hugging Face publica | Voz derivada del maestro MERaLiON-OmniVoice-Hokkien-TTS |
| MERaLiON-OmniVoice-Hokkien-TTS | No disponible en la informacion | Hokkien | MERaLiON Public Licence v3 | Hugging Face | Modelo maestro; licencia distinta de Apache-2.0 |
| paradee-hokkien-tts (G2P componente) | No disponible | Hokkien | Apache-2.0 | Repositorio de terceros | Aporta G2P y léxico, no comparable como TTS completo |

No se dispone de datos de comparación de calidad frente a alternativas.

## Limitaciones y advertencias

- Solo habla hokkien; no genera inglés, malayo ni mandarín.
- Calidad limitada: CER mediana de 0,40 en hold-out, y las líneas de cinco caracteres o menos presentan CER mediana superior a 1, con confusiones del ASR hacia inglés o malayo.
- Parte del error es ortográfico (variantes de escritura del hokkien), no fonético.
- Las muestras no han sido verificadas a oído por el propietario, según la model card.
- Licencia Apache-2.0 para pesos y código, pero con componentes de terceros: léxico CC BY-SA 4.0 y audio maestro sujeto a MERaLiON Public Licence v3; revisar `LICENSE` y `NOTICE` del repositorio antes de uso comercial.
- La voz se construyó sobre audio generado por otro modelo, lo que puede implicar obligaciones de atribución y uso.
- Número de descargas y likes cero en el momento de la consulta; comunidad y soporte mínimos.
- No se declaran sesgos específicos, idiomas adicionales ni contexto limitado por ventana, ya que es un TTS y no un modelo de lenguaje.

## Enlaces

- Hugging Face: https://huggingface.co/Suarify/kuih-tts-yeelian-hokkien-9mb-v0.1
- Muestras de audio: https://huggingface.co/Suarify/kuih-tts-yeelian-hokkien-9mb-v0.1/resolve/main/samples/01_HK.wav (y 02 a 10 sincronizados en la model card)
- Repositorio GitHub: https://github.com/suarify/kuih-tts
- Modelo maestro MERaLiON-OmniVoice-Hokkien-TTS: https://huggingface.co/MERaLiON/MERaLiON-OmniVoice-Hokkien-TTS
- Licencia MERaLiON: https://huggingface.co/MERaLiON/MERaLiON-OmniVoice-Hokkien-TTS/resolve/main/MERaLiON-Public-Licence-v3.pdf
- G2P de hokkien (paradee): sivasub987/paradee-hokkien-tts
- Diccionario Minnan de Taiwán: g0v/moedict-data-twblg

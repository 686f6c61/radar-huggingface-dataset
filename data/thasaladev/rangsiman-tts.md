# thasaladev/rangsiman-tts

## Resumen

Rangsiman TTS es un modelo de síntesis de voz (text-to-speech) especializado en tailandés, desarrollado por el usuario thasaladev y publicado en Hugging Face. Se trata de un fine-tune de Supertone/supertonic-3, reentrenado desde los pesos originales con datos que permiten uso comercial, a diferencia de las versiones anteriores v1.0 y v1.1, que empleaban corpus no comerciales (TSync2 y Porjai) y han sido retiradas.

El modelo se distribuye en formato ONNX cuantizado a int8 con un tamaño de 102,5 MB, lo que lo hace apto para inferencia en dispositivo (on-device) y en CPU. Ofrece 10 voces (5 femeninas y 5 masculinas) y un CER medio en tailandés de 0,116 sobre 80 frases evaluadas con Whisper-medium. La versión actual es 2.0-preview y prioriza la viabilidad comercial frente a la precisión de v1.1 (CER 0,088), con un mayor número de errores de pronunciación y una velocidad de inferencia menor.

Su relevancia radica en ser una alternativa de TTS tailandés con licencia OpenRAIL-M que permite uso comercial explícito, algo poco común en modelos de voz para este idioma, y con un tamaño reducido que facilita el despliegue en entornos con recursos limitados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (fine-tune de Supertone/supertonic-3; pipeline text-to-speech con encoder de texto, predictor de duración, estimador vectorial y vocoder) |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | int8 ONNX (weight-only int8 en el estimador vectorial; los cuatro ficheros ONNX comprimidos a int8) |
| Idiomas soportados | Tailandés (evaluado); inglés, coreano y vietnamita cargan pero no están evaluados en esta versión |
| Licencia | BigScience OpenRAIL-M (uso comercial permitido con restricciones de uso) |
| Formato de pesos | ONNX (int8); frontend en Python y JSON de fonemas |

## Arquitectura y entrenamiento

El modelo es un fine-tune de Supertone/supertonic-3. Según la model card, los pesos de `text_encoder.onnx`, `duration_predictor.onnx` y `vector_estimator.onnx` fueron modificados mediante fine-tuning, y los cuatro ficheros ONNX (incluido el vocoder) se comprimieron a int8. El estimador vectorial se almacena como weight-only int8; el autor indica que la cuantización dinámica int8 es más rápida pero degradó la precisión en una prueba con un checkpoint anterior (CER 0,144 frente a 0,115).

El entrenamiento se realizó íntegramente desde los pesos originales de Supertonic-3, sin usar pesos de v1.0 ni v1.1. Los datos empleados fueron: Common Voice 17.0 Thai (51.324 clips, 46,5 h, CC0 1.0); voz sintética tailandesa generada con MOSS-TTS v1.5 (10.259 clips, 15,8 h, Apache-2.0) a partir de texto de Common Voice; y latentes de ensayo generados con Supertonic-3 original (1.500 clips, 1,6 h, OpenRAIL-M). El encoder de voz se entrenó desde pesos aleatorios sobre Common Voice Thai y la salida de Supertonic-3. No se utilizaron TSync2 (CC BY-NC-SA) ni Porjai (CC BY-SA), y se excluyeron las voces TH1, TH2, fahsai y tawannoi de v1.1 por proceder de esos corpus.

## Capacidades

- Síntesis de voz en tailandés con 10 voces (5 femeninas: mali, fah, dao, pim, nam; 5 masculinas: tawan, khun, krit, nont, chai).
- Conversión de grafemas a fonemas (G2P) tailandesa incluida en el repositorio (`rangsiman_g2p.py`, `thai_frontend.py`, `rangsiman_phonemes.json`), obligatoria para la entrada en tailandés.
- Control de velocidad mediante el parámetro `speed` (valor por defecto 1.0 para tailandés).
- Selección de voz por nombre en inglés, nombre en tailandés o ID de Supertonic-3 mediante `get_voice_style()`.
- Carga de otros idiomas de Supertonic-3 (inglés, coreano, vietnamita) aunque sin evaluación en esta versión.
- Inferencia en CPU con un factor de tiempo real aproximado de 0,20 (unas 5 veces más rápido que tiempo real en Apple M4 Pro).
- No se documentan capacidades de tool calling, agentes, visión, audio de entrada ni modo de razonamiento.

## Casos de uso

- Atención al cliente automatizada en tailandés: el modelo puede generar respuestas habladas para sistemas IVR o asistentes telefónicos gracias a su bajo coste computacional y a la disponibilidad de 10 voces para segmentar por género o estilo.
- Lectura de contenidos en aplicaciones móviles: con 102,5 MB en int8 ONNX, puede integrarse en apps para leer noticias, artículos o mensajes en voz alta sin depender de la nube.
- Sistemas de accesibilidad: conversión de texto a voz para personas con discapacidad visual en entornos tailandeses, ejecutándose en CPU sin GPU dedicada.
- Generación de audiolibros y pódcast sintéticos: el control de velocidad y la variedad de voces permiten producir narraciones con múltiples personajes, siempre que se declare que el contenido es generado por máquina según la licencia.
- Anuncios y avisos en transporte público o comercios: síntesis de avisos dinámicos (precios, horarios, direcciones) con pronunciación de números y cantidades, como se muestra en el ejemplo de la model card con "ราคา 1,250 บาท".
- Prototipado de asistentes de voz para investigación en PLN tailandés: el modelo sirve como componente TTS en pipelines de diálogo o en la generación de datasets sintéticos de voz.
- Localización de contenidos para el mercado tailandés: conversión de guiones a audio para vídeos, tutoriales o material educativo con licencia que permite uso comercial.

## Benchmarks y rendimiento

La model card proporciona el CER (character error rate) medido con Whisper-medium sobre 80 frases tailandesas, en ONNX int8 y con `speed=1.0`. 60 de las frases son de Common Voice (held-out), por lo que los resultados no son comparables con los de 20 frases de la tarjeta de v1.1.

| Voz | ID | Género | CER v2.0-preview | CER v1.1 |
|---|---|---|---|---|
| mali มะลิ | F1 | Femenina | 0,068 | 0,061 |
| fah ฟ้า | F2 | Femenina | 0,078 | 0,058 |
| dao ดาว | F3 | Femenina | 0,128 | 0,196 |
| pim พิม | F4 | Femenina | 0,117 | 0,069 |
| nam น้ำ | F5 | Femenina | 0,105 | 0,073 |
| tawan ตะวัน | M1 | Masculina | 0,076 | 0,062 |
| khun คุณ | M2 | Masculina | 0,151 | 0,097 |
| krit กฤต | M3 | Masculina | 0,178 | 0,082 |
| nont นนท์ | M4 | Masculina | 0,119 | 0,079 |
| chai ชัย | M5 | Masculina | 0,137 | 0,107 |
| **Media** | | | **0,116** | **0,088** |

Voces recomendadas por el autor: mali, fah y tawan. krit y khun son las más débiles. En velocidad, el modelo tarda aproximadamente 0,64 s por frase en CPU (Apple M4 Pro), con un factor de tiempo real de 0,20; v1.1 tardaba unos 0,22 s (0,07) en la misma máquina.

## Requisitos de hardware

- VRAM estimada: no aplica para inferencia en CPU; el modelo ocupa 102,5 MB en disco en int8 ONNX y puede ejecutarse íntegramente en RAM del sistema.
- GPU recomendadas: no se especifican; el modelo está diseñado para CPU. Cualquier GPU con soporte ONNX Runtime podría ejecutarlo, pero no hay datos de rendimiento en GPU.
- Cabe en cualquier equipo consumer: el tamaño de 102,5 MB permite ejecución en portátiles, Raspberry Pi y dispositivos móviles con CPU moderna.
- Opciones de despliegue: ONNX Runtime a través del paquete `supertonic` y el código Python incluido en el repositorio (`rangsiman_tts.py`). No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo de lenguaje.
- Latencia y throughput: aproximadamente 0,64 s por frase en Apple M4 Pro, factor de tiempo real de 0,20 (unas 5 veces más rápido que tiempo real). No hay datos para otras plataformas.
- Dependencias: `supertonic`, `huggingface_hub`, `pythainlp` y `pythaitts` (Apache-2.0).

## Comparativa con modelos similares

| Modelo | Idioma principal | Tamaño | Licencia | Uso comercial | CER tailandés |
|---|---|---|---|---|---|
| Rangsiman TTS 2.0-preview | Tailandés | 102,5 MB (int8 ONNX) | OpenRAIL-M | Sí, con restricciones | 0,116 (media, 10 voces) |
| Rangsiman TTS v1.1 (retirado) | Tailandés | No disponible | No comercial (datos NC) | No | 0,088 (media) |
| Supertone/supertonic-3 | Multilingüe (incluye tailandés) | No disponible | OpenRAIL-M | Sí, con restricciones | No disponible en la información proporcionada |

No se dispone de datos sobre otros modelos TTS tailandeses comparables en la información proporcionada.

## Limitaciones y advertencias

- Errores de pronunciación más frecuentes que en v1.1, especialmente con las voces krit, khun y chai.
- Los tonos del tailandés no se han medido en esta versión y no ha sido valorada por hablantes nativos.
- El tailandés debe pasar obligatoriamente por el G2P incluido; las letras tailandesas en bruto no son una entrada soportada.
- Los demás idiomas de Supertonic-3 (inglés, coreano, vietnamita) cargan pero no han sido evaluados en esta versión.
- Licencia OpenRAIL-M con restricciones de uso: no se permite suplantar a personas sin consentimiento, publicar contenido generado sin indicar que es generado por máquina, ni usar el modelo para delitos, acoso, difamación o discriminación. Si se distribuye el modelo o un derivado, o se ofrece como servicio, deben transmitirse las mismas restricciones y una copia de la licencia.
- Las versiones v1.0 y v1.1 están retiradas y se entrenaron con datos no comerciales; las copias de ellas, incluidas las del historial del repositorio, pueden no ser utilizables comercialmente.
- El frontend incluido (`rangsiman_tts.py`, `rangsiman_g2p.py`, `thai_frontend.py`, `rangsiman_phonemes.json`) es CC0 1.0; PyThaiNLP y PyThaiTTS son Apache-2.0, y el diccionario de FastThaiG2P se construyó con entradas de Wiktionary (CC BY-SA), aunque el diccionario no se incluye en el repositorio.
- Al ser una versión preview, la precisión y la velocidad pueden cambiar en futuras revisiones.
- Riesgo de alucinación acústica o artefactos en entradas largas o mal segmentadas: no se documenta el comportamiento con textos extensos.

## Enlaces

- Hugging Face: https://huggingface.co/thasaladev/rangsiman-tts
- Modelo base: https://huggingface.co/Supertone/supertonic-3
- Dataset Common Voice 17.0: https://huggingface.co/datasets/mozilla-foundation/common_voice_17_0
- FastThaiG2P (mencionado en la model card): https://github.com/awslabs/FastThaiG2P

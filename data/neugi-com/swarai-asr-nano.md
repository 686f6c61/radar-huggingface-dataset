# neugi-com/swarai-asr-nano

## Resumen

SWARAI ASR Nano es el nombre de empaquetado e integración que NeuGI (fundada por Rangga Prayoga Hermawan) da al componente de reconocimiento de voz local del paquete de voz SWARAI Duplex Nano System dentro de MotherShip. No es un modelo nuevo: los pesos subyacentes son OpenAI Whisper tiny multilingüe, redistribuidos sin modificar en su conversión ggml q5_1 publicada por el proyecto whisper.cpp. El repositorio contiene un único archivo binario de 30,66 MiB (32.152.673 bytes) cuyo SHA-256 coincide con el ETag del archivo original `ggml-tiny-q5_1.bin`, por lo que los bytes son idénticos a los de la conversión upstream.

El modelo resuelve el problema de transcripción de voz completamente offline en dispositivos con recursos muy limitados: con unos 137 MB de memoria residente (RSS) medidos en MotherShip, permite ejecutar ASR local sin conexión ni dependencias de servicios en la nube. Está orientado a indonesio e inglés, incluyendo cierto cambio de código entre ambos idiomas, y se ejecuta con whisper.cpp o cualquier runtime capaz de cargar modelos Whisper en formato ggml.

Su relevancia radica en que ejemplifica un patrón de distribución habitual: empaquetar y renombrar un artefacto open source ya existente (Whisper tiny convertido a ggml) para integrarlo en un producto concreto, con atribución explícita y licencia MIT preservada. La contrapartida es una precisión limitada en indonesio (31,82 % de WER en las mediciones internas del autor), lo que lo sitúa como opción para prototipos, comandos de voz o transcripción de bajo riesgo, no para actas o registros con valor legal.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder de Whisper (modelo tiny multilingüe de OpenAI) |
| Parametros totales | No disponible en la información proporcionada (corresponde a Whisper tiny, ~39 M según el modelo base; el dato exacto no se cita en la model card) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible (ventana de audio de 30 segundos propia de Whisper, no confirmada explícitamente en la información proporcionada) |
| Tipos de cuantizacion | q5_1 (formato ggml, cuantización de 5 bits con 1 bit de escala) |
| Idiomas soportados | Indonesio (id) e inglés (en), con cierto cambio de código entre ambos |
| Licencia | MIT (pesos de OpenAI Whisper, conversión ggml de los autores de whisper.cpp) |
| Formato de pesos | ggml binario (`swarai-asr-nano-ggml-q5_1.bin`, 32.152.673 bytes, 30,66 MiB) |

## Arquitectura y entrenamiento

La arquitectura corresponde íntegramente a OpenAI Whisper tiny multilingüe: un transformer encoder-decoder diseñado para transcripción de voz, convertido a formato ggml por el proyecto whisper.cpp y cuantizado a q5_1. NeuGI no entrenó, afinó, destiló ni cuantizó los pesos; su aportación se limita al empaquetado, la integración, el nombrado para el paquete de voz de MotherShip y las mediciones locales reportadas. El archivo redistribuido es byte-idéntico al `ggml-tiny-q5_1.bin` de `ggerganov/whisper.cpp` en el commit `5359861c739e955e79d9a303bcbc70fb988958b1`, verificado mediante SHA-256 (`818710568da3ca15689e31a743197b520007872ff9576237bda97bd1b469c3d7`).

No se dispone de detalles sobre datos de entrenamiento, número de tokens, composición del dataset ni procesos de RLHF o DPO en la información proporcionada, ya que la model card remite a la procedencia upstream de Whisper tiny sin reproducir esos datos. Tampoco se documentan innovaciones técnicas adicionales más allá de la propia cuantización q5_1 de ggml, que reduce el tamaño del archivo a unos 30,7 MiB a cambio de una pequeña pérdida de precisión frente a los pesos originales.

## Capacidades

- Transcripción de voz a texto (automatic-speech-recognition) en local y sin conexión.
- Soporte de indonesio e inglés, incluyendo cierto grado de cambio de código entre ambos idiomas.
- Ejecución con whisper.cpp o cualquier runtime compatible con modelos Whisper en formato ggml.
- Huella de memoria muy reducida: 137 MB de RSS medidos en MotherShip y archivo de 30,66 MiB.
- Integración como mitad "escuchante" del sistema dúplex SWARAI Duplex Nano System, emparejado con la síntesis de voz SWARAI Nano.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión, audio generativo ni modo de pensamiento; al ser un modelo ASR, su única función es la transcripción.

## Casos de uso

- Comandos de voz locales en aplicaciones de escritorio: el modelo transcribe entradas de micrófono en tiempo real con 137 MB de RSS, adecuado para activar acciones simples en un asistente de escritorio sin enviar audio a la nube.
- Subtitulado y transcripción de notas de voz en inglés: con un WER medido del 5,04 % en inglés, es utilizable para resúmenes personales, borradores de actas o búsqueda sobre grabaciones donde el texto no tenga valor probatorio.
- Prototipado de asistentes de voz bilingües indonesio-inglés: permite validar flujos de diálogo dúplex (ASR + TTS) en entornos de desarrollo antes de invertir en modelos Whisper de mayor tamaño.
- Transcripción offline en dispositivos con restricciones de privacidad: al ejecutarse íntegramente en local con whisper.cpp, el audio no sale del equipo, lo que encaja en entornos con requisitos de confidencialidad.
- Etiquetado preliminar de corpus de audio: puede generar transcripciones iniciales de grabaciones en inglés o indonesio que después se revisan manualmente, reduciendo el coste de anotación.
- Integración en pipelines de voz de bajo consumo: con un binario de 30,66 MiB y formato ggml, se puede empaquetar en aplicaciones de escritorio o sistemas embebidos con CPU, sin GPU dedicada.
- Evaluación comparativa de opciones ASR locales: las mediciones internas de NeuGI (WER de 5,04 % en inglés, 31,82 % en indonesio y 21,79 % en mezcla) sirven como referencia para decidir si este tamaño es suficiente frente a modelos Whisper mayores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card incluye únicamente mediciones internas de NeuGI en MotherShip (18 de diciembre de 2026) sobre un conjunto de prueba limitado, que el propio autor advierte que no son un benchmark público ni comparables con resultados publicados de Whisper en corpus estándar:

| Medida | Resultado |
|---|---|
| Word error rate, inglés | 5,04 % |
| Word error rate, indonesio | 31,82 % |
| Word error rate, mezcla indonesio/inglés | 21,79 % |
| Tamaño del archivo del modelo | ~30,7 MiB |
| Memoria residente (RSS) en MotherShip | 137 MB |

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en el uso previsto; el modelo está pensado para ejecutarse en CPU con whisper.cpp. La memoria residente medida es de 137 MB (RSS), y el archivo pesa 30,66 MiB.
- GPU recomendadas: no se especifican en la información proporcionada; whisper.cpp puede ejecutarse en CPU y, opcionalmente, aprovechar GPU, pero no hay datos de rendimiento en GPU.
- Cabe en cualquier GPU consumer y en equipos sin GPU: con 137 MB de RSS, el requisito es mínimo y no se acerca a los límites de ninguna GPU consumer.
- Opciones de despliegue: whisper.cpp (runtime de referencia) o cualquier runtime que cargue modelos Whisper en formato ggml. No se mencionan vLLM, Ollama ni TGI, que no son aplicables a este formato y tarea.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SWARAI ASR Nano (Whisper tiny q5_1) | Whisper tiny (~39 M según modelo base; no confirmado en la card) | No disponible | WER interno: 5,04 % EN, 31,82 % ID, 21,79 % mixto | MIT | Hugging Face, ggml q5_1 |
| OpenAI Whisper tiny (original) | Whisper tiny | No disponible | Referencia upstream; sin datos en la información proporcionada | MIT | OpenAI / Hugging Face |
| Whisper small / medium / large | Mayores que tiny | No disponible | La card indica que los modelos Whisper mayores son sustancialmente más precisos, especialmente en indonesio, a mayor tamaño y coste de cómputo | MIT | OpenAI / whisper.cpp |

La comparativa se limita a la familia Whisper porque la información proporcionada no incluye otros modelos ASR alternativos. Los datos de rendimiento de las alternativas no están disponibles en la información proporcionada.

## Limitaciones y advertencias

- Precisión limitada en indonesio: un WER del 31,82 % en la prueba interna implica que aproximadamente una de cada tres palabras puede ser incorrecta en habla indonesia.
- Las transcripciones deben revisarse por una persona o comprobarse en contexto antes de usarse para cualquier fin consecuente; no deben tratarse como registro literal ni accionar operaciones irreversibles a partir de una transcripción sin verificar.
- Whisper tiny es el modelo más pequeño de la familia Whisper; los modelos mayores son sustancialmente más precisos, especialmente en indonesio, a cambio de mayor tamaño y cómputo.
- La precisión cae con ruido, distancia al micrófono, solapamiento de hablantes y vocabulario de dominio como nombres propios y términos técnicos.
- Licencia MIT: permite uso comercial con preservación de los avisos de copyright y permiso; el repositorio incluye `LICENSE` y `NOTICE` con las atribuciones a OpenAI y a los autores de whisper.cpp y ggml.
- El repositorio no está afiliado ni respaldado por OpenAI ni por los autores de ggml; es un empaquetado de terceros.
- No se documentan sesgos específicos más allá de los propios de Whisper tiny; el riesgo de alucinación en transcripción se manifiesta como palabras o frases insertadas en audio ruidoso o silencioso, no cuantificado en la información disponible.
- El modelo no ha sido entrenado ni ajustado por NeuGI: cualquier mejora o corrección debe buscarse en la familia Whisper completa o en modelos ASR alternativos.

## Enlaces

- Hugging Face: https://huggingface.co/neugi-com/swarai-asr-nano
- Repositorio upstream de conversiones ggml: https://huggingface.co/ggerganov/whisper.cpp
- Proyecto whisper.cpp: https://github.com/ggml-org/whisper.cpp
- NeuGI: https://neugi.com
- Contacto: rangga@neugi.com

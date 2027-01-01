# neugi-com/swarai-asr-nano

## Resumen

SWARAI ASR Nano es un paquete de reconocimiento automatico del habla (ASR) para hardware de borde desarrollado por NeuGI, un laboratorio de IA con sede en Yakarta. Consiste en una conversion a ggml con cuantizacion q5_1 de Whisper tiny de OpenAI, redistribuida sin modificaciones en un unico fichero de 32.152.673 bytes (30,66 MiB) con SHA-256 verificable. Su objetivo es ofrecer entrada de voz totalmente offline en dispositivos con recursos muy limitados: telefonos de gama de entrada, kioscos y pequenos equipos de oficina.

El modelo prioriza Bahasa Indonesia, con soporte de ingles heredado del modelo base. La propuesta de NeuGI es integrarlo como capa de "oido" de bajo coste dentro de su pila local, junto con SMAR Atom (580,8 MB) y SWARAI Nano (32,8 MB). Es relevante ahora porque demuestra un patron de despliegue edge-first: paquetes pequenos, verificables por checksum y ejecutables en CPU sin conexion, a cambio de una precision limitada en indonesio.

La contribucion tecnica de NeuGI se limita al empaquetado, la integracion en su voice pack, la nomenclatura y las mediciones internas. Los pesos son identicos byte a byte a `ggml-tiny-q5_1.bin` publicado por el proyecto whisper.cpp.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper tiny (transformer encoder-decoder) en formato ggml; cuantizacion q5_1 |
| Parametros totales | No disponible en la informacion proporcionada (modelo base: openai/whisper-tiny) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | q5_1 (fichero `swarai-asr-nano-ggml-q5_1.bin`) |
| Idiomas soportados | Indonesio (prioritario) e ingles |
| Licencia | MIT |
| Formato de pesos | ggml binario (compatible con whisper.cpp) |

Datos adicionales: tamano del fichero 32.152.673 bytes (30,66 MiB); SHA-256 `818710568da3ca15689e31a743197b520007872ff9576237bda97bd1b469c3d7`; memoria residente (RSS) medida de 137 MB en MotherShip; tamano del repositorio 0,0 GB.

## Arquitectura y entrenamiento

El modelo es Whisper tiny de OpenAI en su arquitectura transformer encoder-decoder para transcripcion de audio a texto. NeuGI no entreno, ajusto, destilo ni cuantizo los pesos: redistribuye sin cambios la conversion ggml q5_1 publicada en el repositorio `ggerganov/whisper.cpp` bajo el nombre `ggml-tiny-q5_1.bin`, con avisos de licencia preservados en `LICENSE` y atribucion en `NOTICE`.

No se dispone de informacion sobre el corpus de entrenamiento original, el numero de tokens, la composicion del dataset ni si hubo fases de RLHF o DPO; esos datos corresponden al modelo base de OpenAI y no se detallan en la informacion proporcionada. No se menciona ninguna innovacion tecnica adicional mas alla de la cuantizacion q5_1 propia del formato ggml.

## Capacidades

- Transcripcion de voz a texto offline en CPU, sin dependencia de servicios externos.
- Reconocimiento de Bahasa Indonesia como idioma principal e ingles como idioma secundario.
- Ejecucion mediante whisper.cpp o cualquier runtime capaz de cargar modelos Whisper en formato ggml.
- Huella de memoria reducida (137 MB de RSS medidos en MotherShip), apta para entornos con pocos recursos.
- Integracion como entrada de voz en la pila local de NeuGI (MotherShip), emparejada con SMAR Atom y SWARAI Nano.
- Verificacion de integridad por SHA-256 publicado.
- No se documentan capacidades de tool calling, function calling, agentes, razonamiento multi-paso, vision, audio generativo ni modo de pensamiento.

## Casos de uso

- Asistente de voz offline en kioscos y terminales de atencion: el fichero de 30,66 MiB y 137 MB de RSS permiten ejecutar reconocimiento en CPU sin GPU ni red, adecuado para equipos de exhibicion publica donde la privacidad del audio es critica.
- Entrada de voz en telefonos de gama de entrada y PC de oficina antiguos: al no requerir aceleracion grafica y caber en memoria modesta, se puede desplegar en parques de dispositivos sin capacidad para modelos ASR mayores.
- Dictado local en herramientas internas de empresa: transcripcion de notas y formularios en equipos donde no se permite enviar audio a la nube, con revision humana obligatoria por el WER de indonesio.
- Capa de "primer oido" en un pipeline de voz por niveles: el modelo actua como filtro rapido y, cuando la precision importa, se escala a SWARAI ASR (el tier superior de NeuGI) segun los propios planes del autor.
- Prototipado y evaluacion de aplicaciones de voz en indonesio: util para experimentar con whisper.cpp y medir latencia en hardware real antes de invertir en modelos mayores.
- Activacion de comandos de voz cortos en entornos de bajo ruido: con ingles a WER 5,04% en la evaluacion interna, puede usarse para comandos simples o palabras clave con confirmacion posterior.

## Benchmarks y rendimiento

Los datos disponibles son mediciones internas de NeuGI sobre un conjunto de prueba limitado, no comparables con resultados publicados de Whisper en corpus estandar.

| Metrica | Valor | Fuente |
|---|---|---|
| WER, ingles | 5,04% | Evaluacion interna de voz de MotherShip, 18 de diciembre de 2026 |
| WER, indonesio | 31,82% | Misma evaluacion interna, conjunto limitado |
| WER, mezcla indonesio/ingles | 21,79% | Misma evaluacion interna |
| Memoria residente (RSS) | 137 MB | Medicion en MotherShip |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, Common Voice, FLEURS) en la informacion disponible.

## Requisitos de hardware

- Inferencia en CPU sin GPU: el propio autor indica que funciona completamente offline en CPU.
- Memoria: 137 MB de RSS medidos en MotherShip; el fichero de pesos ocupa 30,66 MiB.
- GPU recomendadas: no disponible; el modelo esta orientado a CPU y no se publican requisitos de VRAM.
- Cabe en cualquier GPU de consumo e incluso en microcontroladores o equipos sin GPU, por su tamano de 30,66 MiB.
- Opciones de despliegue: whisper.cpp y cualquier runtime compatible con modelos Whisper en formato ggml. No se mencionan vLLM, Ollama ni TGI.
- Latencia y throughput: no disponible; no se publican cifras de velocidad en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento ASR | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SWARAI ASR Nano (este) | Whisper tiny en ggml q5_1 (numero no disponible) | No disponible | WER interno: 5,04% EN, 31,82% ID, 21,79% mixto | MIT | Publico en Hugging Face, 30,66 MiB |
| ggml-tiny-q5_1.bin (ggerganov/whisper.cpp) | Identicos (mismo fichero, SHA-256 igual) | No disponible | Mismo fichero byte a byte; NeuGI aporta las mediciones internas | MIT | Publico en Hugging Face |
| Whisper tiny original (openai/whisper-tiny) | No disponible en la informacion | No disponible | No disponible | MIT | Publico en Hugging Face / OpenAI |
| SWARAI ASR (tier superior de NeuGI) | No disponible | No disponible | No disponible | No disponible | Mencionado en la model card; sin datos publicados |

Comparativa de datos estandar (FLEURS, Common Voice) no disponible.

## Limitaciones y advertencias

- Precision limitada en indonesio: el propio autor reporta un WER del 31,82% en su evaluacion interna, es decir, aproximadamente una de cada tres palabras puede ser erronea.
- Los WER publicados son mediciones internas sobre un conjunto limitado y no son comparables con resultados de Whisper en corpus estandar; no se ha publicado tabla publica de WER en indonesio para este tier.
- Riesgo de alucinacion y transcripciones incorrectas: los textos generados no deben tratarse como registro literal ni usarse para accionar operaciones irreversibles sin revision humana.
- La precision empeora con ruido, distancia al microfono, solapamiento de hablantes y vocabulario de dominio como nombres propios o terminos tecnicos.
- Whisper tiny es el modelo Whisper mas pequeno; modelos mayores son sustancialmente mas precisos, especialmente en indonesio, a cambio de mayor tamano y computo.
- Idiomas soportados limitados a indonesio e ingles.
- Licencia MIT con avisos de atribucion en `LICENSE` y `NOTICE`; no hay afiliacion ni aval de OpenAI ni de los autores de ggml, y la redistribucion debe preservar esas notificaciones.
- No se documentan datos sobre sesgos, contexto maximo ni comportamiento en produccion de alta concurrencia.
- Repositorio con 0 descargas y 2 likes en el momento de la consulta; ecosistema y soporte comunitario muy reducidos.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/neugi-com/swarai-asr-nano
- Modelo base: https://huggingface.co/openai/whisper-tiny
- Conversion upstream ggml: https://huggingface.co/ggerganov/whisper.cpp
- Proyecto whisper.cpp: https://github.com/ggml-org/whisper.cpp
- Sitio del autor: https://neugi.com
- MotherShip: https://www.neugi.com/#mothership
- Modelos de NeuGI: https://www.neugi.com/models
- Contacto: rangga@neugi.com

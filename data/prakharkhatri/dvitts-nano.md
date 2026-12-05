# prakharkhatri/dvitts-nano

## Resumen

DviTTS-Nano es un sistema de síntesis de voz (text-to-speech) diseñado para ejecutarse íntegramente en CPU, sin GPU y sin PyTorch, orientado a dispositivos móviles y portátiles. Lo desarrolla el autor independiente prakharkhatri y se distribuye como un conjunto de ficheros ONNX junto con un runner de referencia en Python. Es la variante reducida de la familia DviTTS: parte del modelo de lenguaje de 0,5B de Fun-CosyVoice3-0.5B-2512 (FunAudioLLM / Alibaba, Apache 2.0), reentrenado para emitir identificadores del códec IndiCodec y hablar seis lenguas indias además del inglés.

El modelo resuelve el problema del despliegue de TTS neuronal en entornos con recursos limitados: sustituye el stack habitual de PyTorch y GPU por ONNX Runtime, con un total de 140,7 millones de parámetros y un repositorio de 0,7 GB. La arquitectura se compone de una etapa 1 de 110M destilada del modelo de 0,5B, una etapa 2 de flujo de un solo paso y un decodificador de 21M procedente de IndiCodec-Lite.

Su relevancia actual radica en que permite síntesis de voz multilingüe (inglés, hindi, maratí, bengalí, panyabí, guyaratí y oriya) en Android, iOS, escritorio y servidores con el mismo conjunto de ficheros, con 18 voces predefinidas y marca de agua AudioSeal en cada salida. No soporta clonación de voz: esa función requiere el modelo completo de 0,5B.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | TTS en dos etapas: etapa 1 (modelo de lenguaje de 110M destilado de CosyVoice3-0.5B) + etapa 2 (flujo de un paso) + decodificador IndiCodec-Lite de 21M |
| Parámetros totales | 140.729.472 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | ONNX (fp32/fp16 según ficheros del repo, no detallado) y GGUF q8_0 para la etapa 1 (`s1_q8_0.gguf`) |
| Idiomas soportados | en, hi, mr, bn, pa, gu, or |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX, GGUF (etapa 1) |

## Arquitectura y entrenamiento

DviTTS-Nano es un sistema TTS de dos etapas más decodificador. La etapa 1 es un modelo de lenguaje de 110M parámetros destilado del modelo de 0,5B de DviTTS (a su vez basado en Fun-CosyVoice3-0.5B-2512), que genera identificadores discretos del códec IndiCodec. La etapa 2 es un modelo de flujo de un solo paso que convierte esos identificadores en representaciones acústicas, y el decodificador final es IndiCodec-Lite, de 21M de parámetros, que produce la forma de onda. El modelo base de 0,5B fue reentrenado para emitir tokens de IndiCodec y cubrir seis lenguas indias además del inglés.

El resultado se exporta a ONNX para su ejecución con ONNX Runtime, que es el único runtime obligatorio. En x86 (Windows y Linux) la etapa 1 puede ejecutarse opcionalmente sobre llama.cpp a partir del fichero `s1_q8_0.gguf`, en formato de 8 bits, lo que según el autor supone aproximadamente 1,7 veces más velocidad; el runner detecta esta ruta automáticamente si `llama-cpp-python` está instalado. No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Síntesis de voz a partir de texto en inglés y seis lenguas indias (hindi, maratí, bengalí, panyabí, guyaratí y oriya).
- 18 voces predefinidas con nombre, cada una asociada a un idioma y a una fuente según `voices/index.json`.
- Ejecución en CPU sin GPU y sin PyTorch, mediante ONNX Runtime.
- Despliegue multiplataforma con los mismos ficheros: Android, iOS, escritorio y servidores.
- Conversión de números a palabras para la lectura correcta de cifras (dependencias `num2words` e `indic-numtowords`).
- Marcado de agua AudioSeal en todas las salidas de audio.
- Aceleración opcional de la etapa 1 mediante llama.cpp en x86 (formato GGUF q8_0).
- No soporta clonación de voz desde grabaciones propias; esa capacidad requiere el modelo completo DviTTS.

## Casos de uso

- Lectura de notificaciones y accesibilidad en Android: el modelo se ejecuta en la CPU del teléfono sin GPU, por lo que puede integrarse en servicios de lectura de pantalla y aplicaciones de accesibilidad para usuarios con discapacidad visual, con 18 voces preseleccionables.
- Asistentes de voz sin conexión: al no requerir red ni acelerador, permite construir interfaces conversacionales locales en dispositivos con recursos limitados, manteniendo la privacidad del texto sintetizado.
- Atención al cliente automatizada en lenguas indias: cubre hindi, maratí, bengalí, panyabí, guyaratí y oriya con voces nativas, adecuado para mercados regionales de la India donde el despliegue en servidores CPU reduce costes frente a GPU.
- Sistemas de anuncios públicos y transporte: la síntesis en CPU permite generar avisos pregrabados o dinámicos en varias lenguas desde un servidor modesto, con marca de agua para trazabilidad del audio generado.
- Aplicaciones educativas de aprendizaje de idiomas: las 18 voces permiten ofrecer pronunciación en inglés y en seis lenguas indias dentro de una app móvil sin dependencias de servicios en la nube.
- Integración en pipelines de servidor con ONNX Runtime: al ser ficheros ONNX, puede desplegarse junto a otros modelos en el mismo runtime, simplificando la infraestructura y evitando la instalación de PyTorch en producción.
- Prototipado rápido en portátiles: el runner de Python y la ruta opcional con llama.cpp permiten generar muestras de audio en un portátil x86 sin hardware especializado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card únicamente indica que la ruta con llama.cpp sobre la etapa 1 es aproximadamente 1,7 veces más rápida que ONNX Runtime en x86, y que el modelo completo DviTTS (no esta variante) alcanza 0,37 veces el tiempo real en una GPU A10G. No se proporcionan cifras de latencia ni de throughput para DviTTS-Nano.

## Requisitos de hardware

- VRAM estimada: no aplica; el modelo está diseñado para ejecutarse en CPU sin GPU.
- GPU recomendadas: no requiere GPU. La familia completa DviTTS sí recomienda CUDA (A10G como referencia), pero Nano no.
- CPU: cualquier CPU moderna de teléfono, portátil o servidor; el runner acepta un parámetro de número de hilos (`threads=4` en el ejemplo). En x86 la etapa 1 puede acelerarse con llama.cpp.
- Memoria: el repositorio ocupa 0,7 GB; con 140,7M de parámetros en ONNX, la huella en RAM es del orden de cientos de megabytes, aunque no se detalla la cifra exacta.
- Cabe en GPU de consumo: irrelevante, ya que no usa GPU; en cualquier caso, por tamaño cabría en cualquier GPU de consumo.
- Opciones de despliegue: ONNX Runtime (obligatorio), llama.cpp / `llama-cpp-python` (opcional, solo etapa 1 en x86), y el runner de referencia en Python. No se mencionan vLLM, TGI ni Ollama.
- Latencia y throughput: no disponibles, salvo la mejora relativa de 1,7x con llama.cpp en x86.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Ejecución |
|---|---|---|---|---|---|
| DviTTS-Nano | 140,7M (110M + flujo 1 paso + 21M decodificador) | no disponible | en, hi, mr, bn, pa, gu, or | Apache 2.0 | CPU, ONNX Runtime, sin PyTorch |
| DviTTS (modelo completo) | 0,5B etapa 1 + 130M flujo + decodificador IndiCodec | no disponible | en e idiomas indios | Apache 2.0 | GPU CUDA (A10G: 0,37x tiempo real); clonación de voz 3–10 s |
| Fun-CosyVoice3-0.5B-2512 | 0,5B | no disponible | no disponible | Apache 2.0 | GPU, PyTorch |

La comparación principal es con el modelo completo de la misma familia: Nano sacrifica la clonación de voz y parte de la calidad potencial del modelo de 0,5B a cambio de ejecutarse en CPU y en dispositivos móviles. Fun-CosyVoice3-0.5B-2512 es el modelo base del que parte toda la familia.

## Limitaciones y advertencias

- No soporta clonación de voz; solo ofrece las 18 voces predefinidas. Para clonar desde una grabación de 3–10 s hay que usar el modelo completo DviTTS.
- Calidad potencialmente inferior a la del modelo completo de 0,5B, al tratarse de una destilación a 110M con flujo de un solo paso.
- Cobertura lingüística limitada a inglés y seis lenguas indias; no se documentan otras lenguas.
- No se han publicado benchmarks objetivos de calidad (MOS, WER, similitud de hablante) en la información disponible.
- La ruta acelerada con llama.cpp solo está disponible en x86 (Windows y Linux) y requiere instalar `llama-cpp-python` desde una wheel precompilada del mantenedor con sha256 fijado; un `pip install` normal necesita compilador de C++.
- Requiere Python 3.11 o superior, porque ONNX Runtime 1.32 no tiene wheels para Python 3.10.
- Riesgo de alucinación o pronunciación incorrecta en textos con números, siglas o nombres propios; el modelo depende de módulos de conversión de números a palabras para mitigarlo parcialmente.
- Todas las salidas llevan marca de agua AudioSeal, lo que puede ser relevante para flujos que requieran audio sin marcar.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Fun-CosyVoice3-0.5B-2512 y del códec IndiCodec.
- Sesgos conocidos: no documentados en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/prakharkhatri/dvitts-nano
- Modelo completo DviTTS: https://huggingface.co/prakharkhatri/dvitts
- Modelo base Fun-CosyVoice3-0.5B-2512: https://huggingface.co/FunAudioLLM/Fun-CosyVoice3-0.5B-2512
- Códec IndiCodec: https://huggingface.co/prakharkhatri/IndiCodec
- Decodificador IndiCodec-Lite: https://huggingface.co/prakharkhatri/IndiCodec-Lite
- Repositorio y app Android: https://github.com/codeprakhar25/dvitts-nano
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/prakharkhatri/DviTTS-demo
- Página de muestras: https://codeprakhar25.github.io/dvitts/
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Paper (arXiv:2505.17589): https://arxiv.org/abs/2505.17589

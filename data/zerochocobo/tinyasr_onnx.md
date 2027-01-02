# zerochocobo/TinyASR_ONNX

## Resumen

TinyASR ONNX es un paquete de modelos de reconocimiento automático del habla (ASR) convertidos al formato ONNX por el usuario zerochocobo, a partir del proyecto upstream TinyASR (dkaraush/tinyasr, revisión `388ffb2eb7d3ba39d9c6b39272f2d6a47b1dc454`). Se trata de una conversión no oficial: no es un lanzamiento de los autores originales de TinyASR. El repositorio reúne 29 paquetes que cubren 61 idiomas, con pesos de 30 a 49 MB por paquete, pensados para ejecutarse únicamente con ONNX Runtime sin dependencias de frameworks de deep learning pesados.

El modelo resuelve el problema de la transcripción de voz multilingüe en entornos con recursos limitados: al estar en ONNX y con pesos cuantizados a 4 y 8 bits (`MatMulNBits`), puede desplegarse en CPU, dispositivos móviles o entornos edge. La arquitectura subyacente es del tipo encoder-decoder con joiner (esquema RNN-T/Transducer), con un encoder que procesa características acústicas de 80 bandas y un decoder autorregresivo que, junto con el joiner, emite tokens de texto.

Su relevancia actual radica en la combinación de cobertura amplia de idiomas poco representados (desde lenguas eslavas y bálticas hasta hindi, tamil, amhárico, kurdo o mongol) con un tamaño muy reducido por paquete, lo que facilita el despliegue local y la experimentación sin GPU.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Encoder-decoder con joiner (esquema Transducer/RNN-T), exportada a ONNX |
| Parámetros totales | No disponible (pesos de 30 a 49 MB por paquete) |
| Parámetros activos | No disponible |
| Longitud de contexto | No disponible; el decoder usa una ventana de `context` tokens configurable por modelo |
| Tipos de cuantización | 4 bits y 8 bits (`MatMulNBits`) |
| Idiomas soportados | 61 idiomas (ver lista en la model card): pl, cs, sk, nl, sv, nb, da, is, af, hu, fi, et, ro, sq, el, bg, sr, hr, bs, sl, mk, lt, lv, be, tr, az, he, fa, ckb, kmr, hi, mr, ur, bn, gu, pa, si, or, as, ta, te, kn, ml, th, lo, vi, id, ms, km, my, mn, ka, hy, kk, ky, uz, tg, tk, tt, ba, am |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (archivos `encoder.onnx`, `decoder.onnx`, `joiner.<code>.onnx`; los mayores de 32 MiB se dividen en partes `.part000`, `.part001`) |

## Arquitectura y entrenamiento

La arquitectura sigue el esquema encoder-decoder con joiner propio de los modelos Transducer: un `encoder.onnx` que recibe características acústicas de 80 bandas (Kaldi filter banks) y la identificación del idioma, y produce embeddings acústicos (`sound`) con un paso de 40 ms; un `decoder.onnx` que procesa tokens de contexto y, en algunos modelos, mantiene estado recurrente (`h` y `c`); y un `joiner.<code>.onnx` por idioma que combina `sound` y `text` para emitir el siguiente token y el número de pasos (`move`) a avanzar. El joiner incluye metadatos con el número de idioma, el tamaño de contexto, el tamaño de memoria, el máximo de tokens por paso y la lista de piezas (`id piece`).

Los datos de entrenamiento, según lo declarado por el proyecto upstream, son principalmente YODAS v3 (ESPnet, CC BY 3.0). La conversión a ONNX no modifica los pesos: los pesos publicados a 4 y 8 bits se mantienen en esos formatos mediante `MatMulNBits`. No se dispone de información sobre si el entrenamiento upstream incluyó RLHF, DPO u otras técnicas de ajuste por preferencias, ni sobre innovaciones técnicas adicionales como decodificación especulativa.

## Capacidades

- Reconocimiento automático del habla multilingüe en 61 idiomas, con modelos específicos por grupo de idiomas y por idioma.
- Decodificación greedy con búsqueda sobre el joiner: se parte de `context` tokens de silencio y se avanza según el campo `move`.
- Gestión explícita del silencio mediante el token 0 y el parámetro `silence_cost`.
- Entrada de audio a 16 kHz mono, con un segmento de habla por ejecución y aproximadamente 0.8 s de silencio al final.
- Soporte de múltiples idiomas por paquete cuando el joiner incluye varios códigos de idioma.
- Ejecución autónoma con ONNX Runtime (sin framework de deep learning adicional).
- No se documentan capacidades de visión, generación de texto libre, tool calling ni razonamiento multi-paso.

## Casos de uso

- Transcripción local en dispositivos edge: al pesar entre 30 y 49 MB por paquete y ejecutarse en ONNX Runtime, el modelo puede integrarse en aplicaciones de escritorio o móviles para transcribir audio sin enviar datos a la nube.
- Subtitulado de audio en idiomas de Europa del Este y Asia Central: los paquetes específicos para polaco, checo, eslovaco, tártaro, bashkir, kazajo o uzbeko permiten generar transcripciones en lenguas con poca cobertura en modelos comerciales.
- Procesamiento por lotes en CPU en servidores sin GPU: la cuantización a 4 y 8 bits y el formato ONNX permiten ejecutar la inferencia en CPU con memoria reducida, lo que resulta adecuado para pipelines de transcripción masiva.
- Integración en asistentes de voz multilingües: con un joiner por idioma y la entrada `language` en el encoder y decoder, se puede seleccionar el idioma por petición dentro de una misma aplicación.
- Análisis de grabaciones de atención al cliente en idiomas minoritarios: paquetes como el de hindi, maratí y urdu, o el de tamil, telugu, kannada y malayo, cubren mercados con escasa oferta de ASR libre.
- Sistemas de accesibilidad y dictado por voz en escritorio: el tamaño reducido y la licencia Apache 2.0 facilitan distribuir el modelo dentro de aplicaciones de código abierto sin restricciones comerciales.
- Investigación en ASR de bajos recursos: al exponer los componentes encoder, decoder y joiner por separado, el modelo permite estudiar el comportamiento del Transducer y adaptar el pipeline de decodificación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible como cifra oficial; los paquetes ocupados en disco van de 30 a 49 MB, por lo que la huella de memoria en tiempo de ejecución debe ser del mismo orden de magnitud (los pesos se almacenan a 4 y 8 bits).
- GPU recomendadas: no disponibles; el formato ONNX y la cuantización `MatMulNBits` están orientados a ejecución en CPU y edge, aunque ONNX Runtime admite aceleración por GPU.
- Cabe en GPU de consumo: sí, con toda probabilidad dado el tamaño de los pesos (30-49 MB), aunque no se especifica ninguna GPU concreta probada.
- Opciones de despliegue: ONNX Runtime (única dependencia declarada); no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponibles; el paso del encoder es de 40 ms por step, lo que da una indicación del ritmo interno de procesamiento, pero no se publican cifras de rendimiento global.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| TinyASR ONNX (este) | No disponible (30-49 MB por paquete) | No disponible | 61 | Apache 2.0 | ONNX |
| Whisper (OpenAI) | No disponible en la información proporcionada | No disponible | No disponible | No disponible | No disponible |
| Alternativas comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de información suficiente en la fuente para construir una comparativa fiable con modelos alternativos; los datos de Whisper y otros sistemas ASR no están incluidos en la información proporcionada.

## Limitaciones y advertencias

- Es una conversión no oficial: no es un lanzamiento de los autores originales de TinyASR y no cuenta con su respaldo.
- El pipeline de ejecución es manual y específico: exige audio de 16 kHz mono, un único segmento de habla por ejecución, silencio previo y aproximadamente 0.8 s de silencio posterior, además de Kaldi filter banks concretos (80 bandas, sin dither, `snip_edges=false`, `high_freq=-400`).
- Los archivos de más de 32 MiB se almacenan en partes y deben unirse en orden antes de usarse; un error en el ensamblado invalida el modelo.
- No hay datos publicados de benchmarks, latencia ni throughput, por lo que el rendimiento en producción no puede evaluarse a priori.
- La cobertura de idiomas depende del paquete elegido; algunos nombres de archivo listan más idiomas que joiners contiene el paquete.
- Riesgo de alucinación y sesgos: no se documentan evaluaciones de sesgo ni tasas de error por idioma en la información disponible.
- La licencia Apache 2.0 permite uso comercial, pero el modelo upstream declara esa misma licencia para código y archivos de modelo; conviene verificar los términos del proyecto original antes de redistribuir.
- Los datos de entrenamiento (YODAS v3, CC BY 3.0) imponen obligaciones de atribución que deben respetarse en productos derivados.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/zerochocobo/TinyASR_ONNX
- Proyecto upstream TinyASR: https://github.com/dkaraush/tinyasr
- Revisión upstream: `388ffb2eb7d3ba39d9c6b39272f2d6a47b1dc454`
- Dataset YODAS v3 (ESPnet): https://huggingface.co/datasets/espnet/yodas3
- Manifiesto de paquetes con hashes SHA-256: `packs.json` dentro del repositorio

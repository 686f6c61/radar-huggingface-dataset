# Techlm77/nowcaption-models

## Resumen

NowCaption models es una colección de modelos de reconocimiento automático del habla (ASR) en streaming, empaquetados como ONNX int8 para la librería sherpa-onnx. Los desarrolla Techlm77 como motor de subtitulado en vivo para su aplicación de escritorio NowCaption y para NowCaption Web, una demo que ejecuta los mismos modelos directamente en el navegador (Chrome, Edge o Firefox) sin enviar audio a ningún servidor.

La colección cubre 20 idiomas (inglés, chino mandarín, checo, danés, alemán, griego, español, finés, francés, croata, húngaro, italiano, neerlandés, polaco, portugués, rumano, ruso, eslovaco, sueco y ucraniano). El modelo inglés es un fine-tune del FastConformer streaming de NVIDIA (NeMo), con 80 ms de look-ahead, y el resto de idiomas son paquetes específicos por lengua que generan sus propias mayúsculas, puntuación y dígitos.

Su relevancia radica en que ofrecen ASR de baja latencia, cuantizado a int8 y ejecutable en CPU con un solo hilo, lo que permite subtitulado en tiempo real en equipos de consumo y en el navegador, con licencia CC-BY-4.0 en la mayoría de los componentes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FastConformer transducer (streaming, look-ahead 80 ms en inglés); arquitectura del resto de idiomas no disponible |
| Parametros totales | No disponible (tamaño del repo completo: 2.9 GB; modelo chino: 181 MB, 24 capas de encoder) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de streaming por frames, no ventana de contexto textual) |
| Tipos de cuantizacion | int8 (ONNX) |
| Idiomas soportados | en, cs, da, de, el, es, fi, fr, hr, hu, it, nl, pl, pt, ro, ru, sk, sv, uk, zh |
| Licencia | CC-BY-4.0 (el paquete de puntuación en inglés es Apache-2.0) |
| Formato de pesos | ONNX (int8), empaquetado para sherpa-onnx |

## Arquitectura y entrenamiento

El modelo inglés (`english-v4/`) es un fine-tune del modelo FastConformer streaming híbrido de NVIDIA (`stt_en_fastconformer_hybrid_large_streaming_multi`), desarrollado por el equipo NeMo, con 80 ms de look-ahead. Se trata de una arquitectura transducer (RNN-T) orientada a streaming, cuantizada a int8 en formato ONNX para su ejecución en sherpa-onnx.

El resto de idiomas son paquetes independientes por lengua (`nowcaption-<idioma>-vN`) que escriben sus propias mayúsculas, puntuación y dígitos. El modelo chino mandarín v3 es más grande (24 capas de encoder, 181 MB, unos 410 MB de RAM) y genera caracteres chinos simplificados con puntuación de ancho completo; incluye `hotwords.txt` con 50.000 palabras comunes para búsqueda por haz con 2 rutas (hotwords de sherpa-onnx, `cjkchar`, score 0.5). Los detalles de entrenamiento (número de tokens, composición del dataset, RLHF/DPO) no están disponibles en la información proporcionada; cada carpeta incluye un README con detalles de cómo se hizo y con qué datos se entrenó.

## Capacidades

- Reconocimiento automático del habla en streaming con baja latencia (80 ms de look-ahead en inglés).
- Subtitulado en vivo de audio del micrófono, vídeos, llamadas o pestañas del navegador.
- Generación de mayúsculas, puntuación y dígitos en la mayoría de los idiomas (excepto inglés, que usa un paquete de puntuación separado: Edge-Punct-Casing).
- Ejecución en CPU con un solo hilo, sin envío de datos a servidores.
- Ejecución en navegador (Chrome, Edge, Firefox) mediante descarga única del modelo.
- Soporte multilingüe en 20 idiomas.
- Hotwords para sesgo léxico en chino mandarín (50.000 palabras comunes).
- No dispone de tool calling, agentes, visión ni modo de razonamiento (es un modelo ASR, no un LLM).

## Casos de uso

- Subtitulado en vivo en el navegador: NowCaption Web descarga el modelo una vez y genera subtítulos localmente en Chrome, Edge o Firefox, sin cuenta ni servidor, adecuado para accesibilidad en vídeos y reuniones.
- Aplicación de escritorio de subtitulado: la app NowCaption en Linux usa los mismos modelos para transcribir micrófono, llamadas o pestañas en tiempo real con consumo mínimo de CPU.
- Integración en pipelines propios: los modelos ONNX int8 pueden embeberse desde Python, JavaScript o Rust vía sherpa-onnx para añadir transcripción en streaming a aplicaciones existentes.
- Transcripción de reuniones y llamadas: el streaming continuo con baja latencia permite generar actas o subtítulos en directo en 20 idiomas, incluido español (`spanish-v4`).
- Atención al cliente y centros de contacto: transcripción local de llamadas para análisis de calidad o asistencia en vivo sin enviar audio a la nube, cumpliendo requisitos de privacidad.
- Accesibilidad y contenido multimedia: generación de subtítulos para vídeos y directos en múltiples idiomas, con puntuación y mayúsculas automáticas que mejoran la legibilidad.
- Procesamiento en dispositivos con recursos limitados: al ejecutarse en CPU con un hilo y cuantización int8, es apto para equipos de consumo, portátiles y entornos sin GPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM: no aplica; los modelos están diseñados para ejecutarse en CPU (int8 ONNX).
- RAM: el modelo chino mandarín v3 consume aproximadamente 410 MB de RAM; el resto de paquetes no especifican cifra, pero el repo completo ocupa 2.9 GB.
- GPU: no requerida; ejecución en CPU con un solo hilo.
- Cabe en cualquier equipo de consumo, incluidos portátiles y navegadores.
- Opciones de despliegue: sherpa-onnx (Python, JavaScript, Rust y otros), NowCaption (app de escritorio en Linux) y NowCaption Web (navegador).
- Latencia: 80 ms de look-ahead en el modelo inglés; no se especifican cifras de throughput.
- No probado en dispositivos Apple según la model card.

## Comparativa con modelos similares

| Modelo | Tipo | Idiomas | Contexto / look-ahead | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NowCaption models | ASR streaming ONNX int8 (FastConformer transducer) | 20 | 80 ms look-ahead (inglés) | CC-BY-4.0 (puntuación inglés Apache-2.0) | Hugging Face, sherpa-onnx, navegador |
| NVIDIA FastConformer streaming (`stt_en_fastconformer_hybrid_large_streaming_multi`) | ASR streaming (modelo base del inglés) | Inglés | Streaming multi-look-ahead | No disponible en la información | Hugging Face (NeMo) |
| Whisper (OpenAI) | ASR no streaming | Multilingüe | No streaming (procesa ventanas de 30 s) | No disponible en la información | Amplia |

No se dispone de datos de rendimiento comparativos en la información proporcionada.

## Limitaciones y advertencias

- No se han publicado benchmarks, por lo que el rendimiento comparativo frente a otros sistemas ASR no está verificado.
- El modelo inglés depende de un paquete de puntuación separado (Edge-Punct-Casing, Apache-2.0); sin él, la salida puede carecer de mayúsculas y puntuación.
- El modelo chino v3 escribe números mayoritariamente como numerales chinos y palabras latinas tal como se pronuncian, lo que puede requerir postprocesado.
- No está probado en dispositivos Apple; pueden aparecer fallos en ese entorno.
- La licencia CC-BY-4.0 exige atribución; el paquete de puntuación en inglés tiene licencia Apache-2.0, distinta del resto.
- Al ser modelos ASR, no realizan razonamiento, tool calling ni generación de texto libre; su uso está limitado a transcripción.
- Riesgo de errores de transcripción en audio con ruido, acentos marcados o vocabulario especializado; no se documentan tasas de error (WER).
- El repo completo ocupa 2.9 GB, por lo que la descarga inicial en navegador puede ser considerable según el idioma elegido.

## Enlaces

- Hugging Face: https://huggingface.co/Techlm77/nowcaption-models
- Repositorio NowCaption: https://github.com/Techlm77/NowCaption
- Demo web NowCaption Web: https://web.nowcaption.co.uk/
- Issues de NowCaption: https://github.com/Techlm77/NowCaption/issues
- sherpa-onnx: https://github.com/k2-fsa/sherpa-onnx
- Modelo base inglés (NVIDIA FastConformer streaming): https://huggingface.co/nvidia/stt_en_fastconformer_hybrid_large_streaming_multi
- Edge-Punct-Casing: https://github.com/frankyoujian/Edge-Punct-Casing

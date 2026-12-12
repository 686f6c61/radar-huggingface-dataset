# Techlm77/nowcaption-models

## Resumen

NowCaption models es una colección de modelos de reconocimiento automático del habla (ASR) en streaming publicada por el desarrollador Techlm77 bajo el identificador `Techlm77/nowcaption-models`. No se trata de un único modelo, sino de un conjunto de paquetes de idioma que dan soporte al motor de subtítulos en directo NowCaption, disponible tanto como aplicación de escritorio como en versión web (NowCaption Web). El objetivo es ofrecer subtitulado en tiempo real ejecutado íntegramente en el dispositivo del usuario, sin enviar audio a ningún servidor.

Los modelos están empaquetados en formato ONNX con cuantización int8 y diseñados para ejecutarse sobre sherpa-onnx, en CPU y con un solo hilo. La carpeta principal, `english-v4/`, es un ajuste fino (fine-tune) del modelo streaming de NVIDIA FastConformer (`nvidia/stt_en_fastconformer_hybrid_large_streaming_multi`), con una ventana de anticipación (look-ahead) de 80 ms. El resto de carpetas cubre 18 idiomas, entre ellos español, francés, alemán, italiano, portugués, neerlandés, ruso, chino mandarín y varias lenguas escandinavas y de Europa del Este.

La relevancia actual del proyecto radica en su enfoque de privacidad y ligereza: al ejecutarse en local y en CPU, no requiere GPU ni conexión permanente, y el navegador descarga el modelo una sola vez. El repositorio ocupa 2,3 GB en total y la licencia es CC-BY-4.0, lo que permite uso comercial con atribución.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FastConformer streaming (encoder conformer con atención por chunks) con decoder transducer; modelo base de NVIDIA ajustado |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de streaming con look-ahead de 80 ms en `english-v4`) |
| Tipos de cuantizacion | int8 (ONNX) |
| Idiomas soportados | en, cs, da, de, el, es, fi, fr, hu, it, nl, pl, pt, ro, ru, sv, uk, zh (18 idiomas) |
| Licencia | CC-BY-4.0 (el paquete de puntuación inglesa es Apache-2.0) |
| Formato de pesos | ONNX (int8), empaquetado para sherpa-onnx; los paquetes de escritorio se distribuyen como `.tar.gz` con `manifest.json` y `README.txt` |

## Arquitectura y entrenamiento

La carpeta `english-v4/` es un fine-tune del modelo de NVIDIA FastConformer streaming híbrido de gran tamaño (`stt_en_fastconformer_hybrid_large_streaming_multi`), desarrollado por el equipo NeMo. FastConformer es una variante del encoder Conformer que reduce el coste computacional mediante downsampling de la secuencia de entrada, lo que lo hace adecuado para transcripción en streaming con baja latencia. El modelo usa una arquitectura transducer (RNN-T) para la decodificación, y en esta versión se ha fijado un look-ahead de 80 ms para subtitulado en directo.

El paquete `english-punctuation/` no es un modelo ASR sino un modelo de puntuación y capitalización (Edge-Punct-Casing, de frankyoujian), empaquetado por k2-fsa como `sherpa-onnx-online-punct-en-2024-08-06` y distribuido bajo Apache-2.0. Para el resto de idiomas, la model card indica que cada carpeta incluye su propio `README.txt` con la explicación de cómo se generó el modelo, con qué datos se entrenó y bajo qué licencia, pero no se detalla en la información disponible el número de tokens de entrenamiento, la composición exacta de los datasets ni si se aplicaron técnicas de RLHF o DPO (poco habituales en ASR). Tampoco se especifica si los modelos no ingleses derivan del mismo FastConformer o de otras arquitecturas. La innovación técnica destacable es la cuantización int8 para ejecución en CPU monohilo y el diseño para streaming con latencia mínima.

## Capacidades

- Reconocimiento automático del habla en streaming con baja latencia (look-ahead de 80 ms en inglés v4).
- Transcripción en 18 idiomas: inglés, checo, danés, alemán, griego, español, finlandés, francés, húngaro, italiano, neerlandés, polaco, portugués, rumano, ruso, sueco, ucraniano y chino mandarín.
- Generación de mayúsculas, puntuación y dígitos de forma autónoma en la mayoría de paquetes de idioma (checo, danés, neerlandés, finlandés, francés, alemán, griego, húngaro, italiano, polaco, portugués, rumano, ruso, español, sueco, ucraniano).
- Puntuación y capitalización específica para inglés mediante un modelo auxiliar separado (`english-punctuation`).
- Salida en chino mandarín con caracteres simplificados y puntuación de ancho completo (，。？！、：；), números mayoritariamente en numerales chinos y palabras latinas tal como se pronuncian.
- Ejecución en CPU con un solo hilo, sin GPU ni servidor.
- Ejecución en navegador (NowCaption Web): el modelo se descarga una vez y se conserva en el cliente.
- No se documentan en la información disponible capacidades de tool calling, agentes, visión, audio de entrada más allá del habla, ni modo de razonamiento extendido.

## Casos de uso

- Subtitulado en directo de reuniones y videollamadas: el modelo transcribe en streaming con 80 ms de look-ahead en inglés y genera puntuación y mayúsculas, lo que permite mostrar subtítulos legibles en tiempo real sin enviar el audio a la nube.
- Accesibilidad para personas con discapacidad auditiva: al ejecutarse en local y en CPU, puede integrarse en aplicaciones de escritorio o web que ofrezcan subtítulos en 18 idiomas sin depender de conectividad ni de servicios externos.
- Transcripción de clases y conferencias: el soporte de contexto streaming y la baja latencia permiten generar apuntes o subtítulos en vivo en aulas con hardware modesto, incluidos portátiles sin GPU.
- Subtitulado de contenido audiovisual en directo (streaming, eventos): la versión web permite desplegar subtítulos en el navegador del espectador descargando el modelo una sola vez, lo que reduce costes de infraestructura.
- Aplicaciones de dictado y notas de voz multilingües: los paquetes de idioma con puntuación y dígitos autónomos permiten transcribir grabaciones en español, francés, alemán, italiano, portugués, etc., en dispositivos de consumo.
- Herramientas de transcripción para atención al cliente: integrado en un pipeline local, el modelo puede transcribir conversaciones de soporte en tiempo real preservando la privacidad de los datos del cliente, con salida puntuada lista para análisis.
- Investigación en ASR de bajo consumo: al ser modelos int8 ONNX ejecutables en CPU monohilo, sirven como referencia para experimentos de eficiencia y para comparar el rendimiento de FastConformer ajustado frente al modelo original de NVIDIA.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica; los modelos están diseñados para ejecutarse en CPU, no en GPU.
- GPU recomendadas: no se requieren; el diseño apunta a ejecución en CPU con un solo hilo.
- ¿Cabe en consumer GPU? No es el objetivo del proyecto; está pensado para CPU y navegador.
- Opciones de despliegue: sherpa-onnx (librería principal), aplicación de escritorio NowCaption y NowCaption Web. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a modelos ASR de este tipo.
- Latencia y throughput estimados: no disponibles en la información proporcionada; el look-ahead de 80 ms en `english-v4` indica una latencia de streaming baja, pero no se publican cifras de RTF (real-time factor) ni de throughput.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idiomas | Contexto / streaming | Licencia | Formato |
|---|---|---|---|---|---|
| NowCaption models (este) | FastConformer streaming + transducer | 18 | Streaming, look-ahead 80 ms (inglés v4) | CC-BY-4.0 | ONNX int8 |
| nvidia/stt_en_fastconformer_hybrid_large_streaming_multi | FastConformer híbrido streaming | Inglés | Streaming, múltiples look-ahead | CC-BY-4.0 (según modelo base) | NeMo (.nemo) |
| Whisper (OpenAI) | Transformer encoder-decoder | ~99 | No streaming nativo (por chunks) | MIT | PyTorch, GGML, etc. |
| Vosk | Kaldi-based | Decenas | Streaming | Apache-2.0 | Kaldi/ONNX |

La comparación con Whisper es relevante porque este último, aunque multilingüe y ampliamente adoptado, no está diseñado para streaming de baja latencia y requiere procesar ventanas de audio completas. NowCaption se posiciona como alternativa ligera y local para subtitulado en vivo. Frente a Vosk, la ventaja es el uso de FastConformer y la cuantización int8 para CPU. No se dispone de datos de rendimiento comparativo (WER) en la información proporcionada.

## Limitaciones y advertencias

- No se han publicado métricas de calidad (WER, CER) ni benchmarks en la información disponible, por lo que no es posible evaluar su precisión frente a alternativas.
- El modelo principal documentado en detalle es el inglés (`english-v4`); para los otros 17 idiomas no se especifica la arquitectura base ni los datos de entrenamiento en la información disponible.
- El paquete de puntuación inglesa tiene licencia Apache-2.0 distinta del resto (CC-BY-4.0); hay que verificar la licencia de cada carpeta antes de su uso comercial.
- La licencia CC-BY-4.0 exige atribución; es importante conservar los avisos de copyright y de licencia en las redistribuciones.
- Al ser modelos ASR, pueden presentar sesgos hacia determinados acentos, dialectos o condiciones acústicas según los datos de entrenamiento, que no se detallan.
- Riesgo de errores de transcripción y alucinación en audio con ruido, solapamiento de hablantes o vocabulario especializado.
- El chino mandarín usa caracteres simplificados y puntuación de ancho completo; puede no ser adecuado para variantes tradicionales o regionales.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica escasa validación por parte de la comunidad.
- La fecha de creación indicada (2026-12-11) es posterior a la fecha actual, lo que sugiere un posible error en los metadatos del repositorio.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Techlm77/nowcaption-models
- Proyecto NowCaption en GitHub: https://github.com/Techlm77/NowCaption
- Licencias de modelos y datasets: https://github.com/Techlm77/NowCaption/blob/main/MODEL-LICENSES.md
- sherpa-onnx: https://github.com/k2-fsa/sherpa-onnx
- Modelo base de NVIDIA FastConformer: https://huggingface.co/nvidia/stt_en_fastconformer_hybrid_large_streaming_multi
- Edge-Punct-Casing: https://github.com/frankyoujian/Edge-Punct-Casing
- Paquete de puntuación de k2-fsa: `sherpa-onnx-online-punct-en-2024-08-06`

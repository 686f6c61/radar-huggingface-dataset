# Techlm77/nowcaption-models

## Resumen

NowCaption models es una coleccion de modelos de reconocimiento automatico del habla (ASR) en streaming, empaquetados en formato ONNX con cuantizacion int8 para la libreria sherpa-onnx. Los desarrolla Techlm77 como base del proyecto NowCaption, una aplicacion de subtitulado en directo que se ejecuta integramente en el dispositivo del usuario, sin enviar audio a ningun servidor. El modelo ingles es un ajuste fino del FastConformer streaming de NVIDIA (equipo NeMo), con una ventana de look-ahead de 80 ms.

La coleccion cubre 20 idiomas (entre ellos espanol, ingles, frances, aleman, italiano, portugues, chino mandarin, japones, ruso, polaco y arabe/persa), cada uno con su propio paquete de modelos y versiones. El objetivo es ofrecer subtitulado en tiempo real de baja latencia en CPU, incluso en un solo hilo, lo que permite ejecutarlo en portatiles, navegadores (Chrome, Edge, Firefox) y aplicaciones de escritorio en Linux.

Su relevancia actual radica en que demuestra que ASR en streaming de calidad razonable puede correr localmente sin GPU y sin conexion, un caso de uso creciente por privacidad y coste. La licencia CC-BY-4.0 de los modelos de reconocimiento facilita su reutilizacion comercial con atribucion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FastConformer streaming (transducer) para ingles; arquitectura concreta del resto de idiomas no disponible |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (streaming con look-ahead de 80 ms en el modelo ingles) |
| Tipos de cuantizacion | int8 (ONNX) |
| Idiomas soportados | en, cs, da, de, el, es, fa, fi, fr, he, hr, hu, it, ja, nl, pl, pt, ro, ru, sk, sv, uk, zh |
| Licencia | CC-BY-4.0 (modelos ASR); Apache-2.0 para el paquete de puntuacion ingles |
| Formato de pesos | ONNX (int8) |

## Arquitectura y entrenamiento

El modelo ingles `english-v4` es un ajuste fino del modelo FastConformer streaming de NVIDIA (`stt_en_fastconformer_hybrid_large_streaming_multi`), una arquitectura Conformer optimizada para streaming con atencion limitada y look-ahead de 80 ms. El formato transducer (RNN-T) permite decodificacion incremental sin esperar a que termine la frase, lo que habilita subtitulado en tiempo real. Los modelos se distribuyen como ONNX cuantizados a int8 para ejecucion en CPU.

El resto de paquetes por idioma (checo, aleman, frances, espanol, etc.) siguen el mismo esquema de despliegue con sherpa-onnx, pero la model card no detalla sus arquitecturas, datos de entrenamiento ni si derivan tambien de FastConformer. No se dispone de informacion sobre el numero de tokens de entrenamiento, composicion del dataset ni si se aplico RLHF/DPO. El paquete `english-punctuation` usa Edge-Punct-Casing de frankyoujian, empaquetado por k2-fsa, para anadir puntuacion y mayusculas. El modelo chino incluye un fichero `hotwords.txt` con 50.000 palabras comunes para busqueda por haz con 2 rutas y puntuacion 0.5.

## Capacidades

- Reconocimiento automatico del habla en streaming con baja latencia (80 ms de look-ahead en ingles).
- Ejecucion en CPU en un solo hilo, sin GPU ni conexion a red.
- Subtitulado en directo de audio del microfono, videos, llamadas o pestanas del navegador.
- 20 idiomas soportados: ingles, checo, danes, aleman, griego, espanol, persa, finlandes, frances, hebreo, croata, hungaro, italiano, japones, neerlandes, polaco, portugues, rumano, ruso, eslovaco, sueco, ucraniano y chino mandarin.
- Puntuacion y mayusculas propias en la mayoria de idiomas; el chino escribe caracteres simplificados con puntuacion de ancho completo y numeros en numerales chinos.
- El hebreo y el persa escriben de derecha a izquierda; el japones escribe kanji y kana sin espacios.
- Paquete separado de puntuacion y mayusculas para ingles (Edge-Punct-Casing).
- Soporte de hotwords en chino mandarin para sesgar la decodificacion hacia vocabulario comun.
- No se menciona soporte de tool calling, agentes ni vision.

## Casos de uso

- Subtitulado en directo de reuniones y llamadas: el modelo transcribe audio del microfono en tiempo real con 80 ms de look-ahead, sin enviar datos a servidores, adecuado para entornos con requisitos de privacidad.
- Subtitulado de videos y pestanas del navegador: NowCaption Web descarga el modelo una vez y genera subtitulos localmente en Chrome, Edge o Firefox, util para accesibilidad en contenido multimedia.
- Transcripcion de audio en aplicaciones de escritorio Linux: la aplicacion NowCaption usa los mismos modelos para generar subtitulos locales sin dependencias de red.
- Integracion en aplicaciones propias en Python, JavaScript o Rust: los modelos ONNX de sherpa-onnx se pueden incrustar en pipelines de ASR personalizados con ejecucion en CPU.
- Sistemas de accesibilidad para personas con discapacidad auditiva: subtitulado en tiempo real de conversaciones presenciales o videollamadas en 20 idiomas.
- Procesamiento de audio en entornos sin conectividad o con ancho de banda limitado: al ejecutarse en CPU y sin red, es viable en dispositivos edge o portatiles modestos.
- Transcripcion multilingue de contenido en espanol, frances, aleman, portugues, etc.: cada paquete de idioma incluye puntuacion y mayusculas propias, reduciendo postprocesado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM: no aplica; los modelos corren en CPU. El modelo chino v3 ocupa 181 MB en disco y unos 410 MB de RAM.
- GPU recomendadas: no necesarias; el diseno es para CPU en un solo hilo.
- Cabe en cualquier consumer GPU o incluso sin GPU; el requisito real es RAM y CPU.
- Opciones de despliegue: sherpa-onnx (C++, Python, JavaScript, Rust y otros bindings), aplicacion de escritorio NowCaption en Linux y NowCaption Web en navegador.
- Latencia y throughput: look-ahead de 80 ms en el modelo ingles; no se publican cifras de throughput ni latencia para el resto de idiomas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NowCaption models | no disponible | streaming, 80 ms look-ahead (en) | sin benchmarks publicados | CC-BY-4.0 (ASR), Apache-2.0 (puntuacion en) | Hugging Face, sherpa-onnx, web y escritorio |
| NVIDIA FastConformer streaming | no disponible en esta ficha | streaming, 80 ms look-ahead | no disponible | no disponible en esta ficha | Hugging Face (nvidia/stt_en_fastconformer_hybrid_large_streaming_multi) |
| Whisper (OpenAI) | no disponible en esta ficha | no streaming nativo | no disponible en esta ficha | no disponible en esta ficha | no disponible en esta ficha |

La comparativa se limita a los datos disponibles; no se dispone de cifras de rendimiento ni de parametros de los modelos alternativos en la informacion proporcionada.

## Limitaciones y advertencias

- No se han publicado benchmarks, por lo que el rendimiento real (WER, latencia, throughput) no esta cuantificado.
- El modelo ingles es un ajuste fino de un modelo de NVIDIA; la calidad del resto de idiomas no esta documentada con metricas.
- El modelo hebreo es una primera version y escribe sin puntos vocales; el persa tambien es primera version.
- El chino escribe numeros mayoritariamente como numerales chinos y palabras latinas tal como se pronuncian, lo que puede requerir normalizacion posterior.
- No esta probado en dispositivos Apple; el autor pide abrir issues si algo falla.
- La licencia CC-BY-4.0 exige atribucion; el paquete de puntuacion ingles usa Apache-2.0.
- No se detalla la arquitectura ni los datos de entrenamiento de los paquetes por idioma distintos del ingles, lo que dificulta evaluar sesgos o cobertura.
- Al ser modelos de streaming con look-ahead corto, la precision en frases largas o con ruido puede ser inferior a la de modelos no streaming de mayor tamano.

## Enlaces

- Hugging Face: https://huggingface.co/Techlm77/nowcaption-models
- Repositorio NowCaption: https://github.com/Techlm77/NowCaption
- Demo web NowCaption Web: https://web.nowcaption.co.uk/
- sherpa-onnx: https://github.com/k2-fsa/sherpa-onnx
- Modelo base NVIDIA FastConformer streaming: https://huggingface.co/nvidia/stt_en_fastconformer_hybrid_large_streaming_multi
- Edge-Punct-Casing: https://github.com/frankyoujian/Edge-Punct-Casing
- Issues del proyecto: https://github.com/Techlm77/NowCaption/issues

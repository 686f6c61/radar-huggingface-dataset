# Techlm77/nowcaption-models

## Resumen
NowCaption models es una coleccion de modelos de reconocimiento automatico del habla (ASR) en streaming, distribuidos como ONNX int8 para la libreria sherpa-onnx. La desarrolla el autor Techlm77 como motor de NowCaption, una aplicacion de subtitulado en vivo que se ejecuta localmente (escritorio en Linux y version web en navegador), sin enviar audio a ningun servidor. El repositorio agrupa un modelo base en ingles derivado de NVIDIA FastConformer streaming y un conjunto de variantes por idioma (checo, danes, aleman, griego, espanol, persa, finlandes, frances, hebreo, hindi, croata, hungaro, italiano, japones, neerlandes, polaco, portugues, rumano, ruso, eslovaco, sueco, turco, ucraniano y chino mandarin).

Tecnicamente son modelos transducer (RNN-T) con arquitectura FastConformer, cuantizados a int8 y pensados para ejecutarse en CPU con un solo hilo, lo que permite subtitulado en tiempo real en equipos sin GPU. El repositorio ocupa 3,6 GB en total, aunque cada paquete de idioma es mucho menor (por ejemplo, el chino mandarin ocupa 181 MB y consume unos 410 MB de RAM). La relevancia actual reside en que ofrece ASR en streaming multilingue, con puntuacion y mayusculas propias, bajo licencia CC-BY-4.0 y sin dependencia de la nube, lo que facilita el despliegue en entornos con privacidad estricta.

Las variantes usan versionado independiente por idioma (v4 en ingles, frances, aleman, neerlandes e italiano; v8 en portugues; v5 en polaco; v3 en ruso y danes, etc.), y el modelo ingles permite 80 ms de look-ahead. El pipeline declarado es automatic-speech-recognition y los tags incluyen streaming, onnx, int8, fastconformer, transducer y live-captions.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FastConformer transducer (RNN-T) en streaming; modelo ingles: fine-tune de NVIDIA stt_en_fastconformer_hybrid_large_streaming_multi |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (ventana de streaming; 80 ms de look-ahead en la variante inglesa) |
| Tipos de cuantizacion | int8 (ONNX) |
| Idiomas soportados | 26 idiomas: en, cs, da, de, el, es, fa, fi, fr, he, hi, hr, hu, it, ja, nl, pl, pt, ro, ru, sk, sv, tr, uk, zh (tags de modelos por idioma; la lista de idiomas indexados incluye 20) |
| Licencia | CC-BY-4.0 (la variante de puntuacion inglesa, Edge-Punct-Casing, es Apache-2.0) |
| Formato de pesos | ONNX int8 |

## Arquitectura y entrenamiento
La arquitectura declarada es FastConformer transducer, el esquema de NVIDIA NeMo para reconocimiento en streaming, con una ventana de look-ahead de 80 ms en la variante inglesa. Los modelos originales de NVIDIA se han reentrenado (fine-tune) y empaquetado por idioma para ejecutarse con sherpa-onnx; el autor describe el modelo ingles como un fine-tune directo de NVIDIA stt_en_fastconformer_hybrid_large_streaming_multi. No se publican en la informacion disponible datos sobre volumen de tokens, composicion del dataset de entrenamiento ni uso de RLHF o DPO.

La innovacion practica es el empaquetado int8 para ONNX y la optimizacion para inferencia en CPU con un solo hilo, lo que hace viable el subtitulado en tiempo real en navegador y escritorio. La variante de puntuacion inglesa (Edge-Punct-Casing, de frankyoujian, empaquetada por k2-fsa como sherpa-onnx-online-punct-en-2024-08-06) se usa para restaurar mayusculas y signos. El modelo chino mandarin v3 usa 24 capas de encoder y una lista de 50.000 palabras comunes (hotwords.txt) para beam search con 2 caminos (esquema cjkchar, score 0,5) tal como NowCaption lo configura.

## Capacidades
- Reconocimiento automatico del habla en streaming, con subtitulos en vivo y baja latencia (80 ms de look-ahead en ingles).
- Ejecucion local en CPU con un solo hilo; sin envio de audio a servidores.
- Soporte multilingue amplio (26 idiomas declarados) con modelos especificos por idioma.
- Generacion de puntuacion y mayusculas propias en la mayoria de variantes, y de digitos.
- El modelo chino mandarin v3 escribe caracteres chinos simplificados con puntuacion de ancho completo y numeros como numerales chinos.
- El modelo hindi genera Devanagari con la danda (।) como punto final; el hebreo y el persa escriben de derecha a izquierda sin puntos vocales (en hebreo).
- El japones escribe kanji y kana sin espacios, con puntuacion japonesa.
- Uso embebible desde Python, JavaScript, Rust y otros lenguajes mediante sherpa-onnx.
- No incluye tool calling, agentes, vision, audio generativo ni modo de razonamiento.

## Casos de uso
- Subtitulado en vivo en escritorio Linux: la aplicacion NowCaption usa estos modelos para generar subtitulos sobre el audio del sistema con inferencia en CPU, sin conexion a Internet.
- Subtitulado en navegador: la version web carga un modelo una sola vez y subtitula videos, llamadas o pestanas en Chrome, Edge o Firefox (no probado en dispositivos Apple), manteniendo el audio en el dispositivo.
- Transcripcion de reuniones y llamadas privadas: al ejecutarse localmente con un solo hilo de CPU, es adecuado para entornos donde el audio no puede salir de la organizacion.
- Accesibilidad en tiempo real: generacion de subtitulos para personas con discapacidad auditiva en eventos o clases, usando uno de los modelos de idioma correspondiente.
- Integracion en aplicaciones propias: uso via sherpa-onnx desde Python, JavaScript o Rust para anadir ASR de baja latencia sin dependencias de la nube.
- Procesado de audio en dispositivos con recursos limitados: los modelos int8 corren en CPU sin GPU, y la variante china mandarin v3 (181 MB, 410 MB de RAM) es representativa del consumo de un paquete.
- Normalizacion de texto transcrito en ingles: la variante Edge-Punct-Casing restaura mayusculas y puntuacion en salidas de ASR en ingles.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- Inferencia en CPU con un solo hilo; no requiere GPU.
- Memoria: la variante china mandarin v3 consume aproximadamente 410 MB de RAM y ocupa 181 MB en disco; el resto de modelos por idioma no declara cifras concretas.
- GPU recomendadas: no aplica, el diseno objetivo es CPU.
- Cabe en equipos consumer de cualquier gama, incluidos portatiles y, via WebAssembly/JavaScript en navegador, en el navegador del propio dispositivo (no probado en Apple).
- Opciones de despliegue: sherpa-onnx (libreria principal), aplicacion NowCaption en Linux y web.nowcaption.co.uk en navegador.
- Latencia y throughput estimados: no disponible, salvo el look-ahead de 80 ms del modelo ingles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / streaming | Licencia | Disponibilidad |
|---|---|---|---|---|
| NowCaption models | no disponible | streaming, 80 ms look-ahead (ingles) | CC-BY-4.0 | Hugging Face, sherpa-onnx |
| NVIDIA stt_en_fastconformer_hybrid_large_streaming_multi | no disponible | hybrid streaming/multi-lookahead | no disponible en esta ficha | NVIDIA NeMo, Hugging Face |
| Modelos de reconocimiento de idiomas de la coleccion (p. ej. chino mandarin v3) | no disponible | streaming | CC-BY-4.0 | Hugging Face |
| Edge-Punct-Casing (AP) | no disponible | puntuacion en linea | Apache-2.0 | GitHub, sherpa-onnx |

No se dispone de datos de rendimiento para comparar numericamente con alternativas como Whisper o Parakeet; la comparativa se limita a licencia, formato y disponibilidad.

## Limitaciones y advertencias
- No se han publicado benchmarks ni datos de errores (WER) en la informacion disponible.
- La licencia CC-BY-4.0 exige atribucion; el uso comercial esta permitido con esa condicion. La variante de puntuacion Edge-Punct-Casing es Apache-2.0.
- El modelo base en ingles es un fine-tune de un modelo NVIDIA; conviene revisar los terminos de la licencia del modelo original antes de su uso comercial.
- La version web no esta probada en dispositivos Apple; el autor pide abrir issues si algo falla.
- Algunos modelos estan en versiones iniciales (v1), como hebreo, hindi o japones, lo que puede implicar menor calidad que las versiones v4/v8 de otros idiomas.
- Riesgo de alucinacion y errores en nombres propios, terminos tecnicos y numeros, como en cualquier ASR; el chino mandarin v3 escribe numeros como numerales chinos, lo que puede requerir postprocesado.
- El modelo chino depende de un archivo hotwords.txt de 50.000 palabras y una configuracion especifica de beam search para funcionar como en NowCaption; otros usos pueden requerir ajustar esa configuracion.
- No hay datos sobre sesgos por idioma, variedad dialectal ni acento.

## Enlaces
- Hugging Face: https://huggingface.co/Techlm77/nowcaption-models
- Repositorio NowCaption: https://github.com/Techlm77/NowCaption
- Aplicacion web: https://web.nowcaption.co.uk/
- Issues: https://github.com/Techlm77/NowCaption/issues
- Modelo base NVIDIA: https://huggingface.co/nvidia/stt_en_fastconformer_hybrid_large_streaming_multi
- Edge-Punct-Casing: https://github.com/frankyoujian/Edge-Punct-Casing
- sherpa-onnx: https://github.com/k2-fsa/sherpa-onnx

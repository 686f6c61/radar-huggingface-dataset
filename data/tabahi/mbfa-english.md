# Tabahi/mbfa-english

## Resumen

mbfa-english es un codificador de fonemas y alineador forzado de tipo CNN sin contexto, desarrollado por Tabahi dentro del proyecto zerzabar. Corresponde a la variante p4mbfa («latin»), sucesora de CUPE / p3cupe, y su tarea es segmentar y alinear una secuencia conocida de fonemas sobre audio de voz. Cada trama de 5 ms se clasifica usando como maximo 120 ms de audio (campo receptivo de 38,9 ms), de modo que el modelo no puede aprender la fonotactica de ningun idioma.

El modelo tiene 14.875.189 parametros y se distribuye en formato safetensors con libreria PyTorch. Se ha entrenado exclusivamente con ingles (9,1 h aleatorias de LibriTTS train-clean-100), partiendo del tronco de mbfa-fallback, que se entreno con FLEURS en 63 idiomas sin ingles. Las cabezas `ph` (208 etiquetas locales del grupo latin), `phg` (15 grupos foneticos compartidos entre grupos de idioma) y `tone` (22 valores compartidos, presente pero no entrenada) permiten alinear la transcripcion fonemica generada por zerzabar 0.1.7 frente al audio.

Es relevante porque propone un alineador forzado ligero (repo de 0,1 GB) con decodificacion de Viterbi segmental sobre la secuencia de telefonos conocida y refinamiento sub-trama en el cruce de posteriores vecinas, lo que permite obtener limites de telefono con precision de milisegundos sin necesidad de modelos acusticos grandes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN sin contexto (context-free), codificador de fonemas y alineador forzado; decodificacion de Viterbi segmental |
| Parametros totales | 14.875.189 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 120 ms de audio por trama de 5 ms (campo receptivo de 38,9 ms) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (ingles); grupo «latin» de zerzabar |
| Licencia | AGPL-3.0 |
| Formato de pesos | safetensors (checkpoint adicional en PyTorch Lightning, pickle) |

## Arquitectura y entrenamiento

El modelo es un codificador CNN sin contexto que clasifica cada trama de 5 ms a partir de un maximo de 120 ms de audio, con un campo receptivo de 38,9 ms. Dispone de tres cabezas: `ph` con 208 etiquetas locales del grupo latin (incluyendo `<blank>`, `SIL`, `noise` y `<unk>`), `phg` con 15 grupos foneticos compartidos por todos los grupos de idioma y `tone` con 22 valores tambien compartidos, presente pero no entrenada porque ningun idioma del grupo tiene capa tonal. Los limites entre telefonos se obtienen mediante un decodificador de Viterbi segmental sobre la secuencia de telefonos conocida, refinado a precision sub-trama en el cruce de posteriores vecinas.

El entrenamiento usa 9,1 h aleatorias de clips de hasta 8 s de LibriTTS train-clean-100, con noise_level de entrenamiento 0,05 (aproximadamente 26 dB de SNR). El checkpoint corresponde al experimento `me04a`, epoca 3, seleccionado sobre la mitad de ajuste de WildPhonemes (inicios de palabra dentro de 25 ms, ingles, 48 clips) entre 10 epocas. El tronco y la cabeza `phg` provienen de mbfa-fallback (FLEURS, 63 idiomas sin ingles), mientras que `ph_head` y `tone_head` se entrenaron desde cero. Las etiquetas son pronunciaciones de diccionario de zerzabar 0.1.7 (inventario gold `9438371ed6dd`), no transcripciones foneticas de lo realmente pronunciado. TIMIT y Buckeye no se usaron ni para entrenar ni para elegir el checkpoint.

## Capacidades

- Alineacion forzada de audio con una secuencia de fonemas conocida, devolviendo inicio y fin en milisegundos para cada token.
- Reconocimiento y segmentacion de fonemas a nivel de trama de 5 ms.
- Codificacion de audio: `encode(wav)` devuelve los log posteriores por trama de las tres cabezas (`ph`, `phg`, `tone`).
- Entrada de audio mono a 16 kHz.
- Segmentacion con precision sub-trama mediante Viterbi segmental y refinamiento en el cruce de posteriores.
- Soporte de fine-tuning: el checkpoint de entrenamiento permite continuar el entrenamiento o entrenar un nuevo grupo de idioma sobre el tronco y la cabeza `phg` compartida.
- No dispone de generacion de texto, razonamiento, codigo, matematicas, vision, tool calling ni modo de razonamiento.

## Casos de uso

- Generacion de datasets de voz alineados: a partir de grabaciones y su transcripcion, zerzabar produce los fonemas y mbfa-english devuelve los limites temporales de cada telefono, lo que permite construir corpus con etiquetas a nivel de fonema para entrenar modelos TTS o ASR.
- Evaluacion de sistemas TTS: al alinear la salida sintetizada con la secuencia fonemica esperada se pueden medir desviaciones de duracion y detectar telefonos omitidos o desplazados.
- Investigacion fonetica: extraccion de duraciones y limites de telefonos en corpus de habla inglesa (por ejemplo, LibriTTS o Common Voice) para estudios de variacion temporal.
- Control de calidad en pipelines de locucion: verificacion automatica de que una locucion contiene la secuencia de fonemas esperada y localizacion de errores de pronunciacion.
- Preetiquetado para anotacion manual: el alineador propone fronteras con error absoluto medio de 15,02 ms en TIMIT, que un anotador puede revisar en lugar de marcar desde cero.
- Sincronizacion de subtitulos o karaoke a nivel de fonema: los limites sub-trama permiten resaltar texto con precision de milisegundos sobre el audio.
- Base para nuevos grupos de idioma: reutilizando el tronco y la cabeza `phg` de mbfa-fallback se puede entrenar la cabeza `ph` de otro grupo linguistico de zerzabar con un conjunto pequeno de horas (9,1 h en este caso).

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| `wild_acc_25ms_tune` | 63,48 |
| `wild_acc_25ms_holdout` | 58,79 |
| `timit_f1_25ms` | 74,55 |
| `timit_f1_10ms` | 55,76 |
| `timit_abs_err_ms` | 15,02 |

`wild_*`: porcentaje de inicios de palabra colocados dentro de la tolerancia de 25 ms respecto a la referencia revisada por humanos en WildPhonemes (Common Voice, nunca usado en entrenamiento). La mitad de los hablantes eligio el checkpoint (`tune`) y la otra mitad es `holdout` (47 clips). `timit_*`: 400 clips de test de TIMIT (ingles, nunca usados en entrenamiento), fonemizados con zerzabar 0.1.7, alineados forzadamente y comparados con las fronteras manuales de TIMIT; F1 a 25 y 10 ms y error absoluto medio de las fronteras emparejadas, media de dos mitades de los clips.

Comparacion declarada por el autor: en los mismos clips, mbfa-latin obtiene 57,51 en `wild holdout` y 72,84 en TIMIT F1@25ms. La diferencia en WildPhonemes es demasiado pequena para ser concluyente con 47 clips (intervalo del 95 % de -1,8 a +4,7).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; con 14,9 M de parametros y pesos safetensors en un repo de 0,1 GB, la huella es muy reducida y cabe con holgura en cualquier GPU consumer.
- GPU recomendadas: no se especifican; por tamano, cualquier GPU con unos pocos cientos de MB de VRAM es suficiente, incluida una RTX 4090 o GPUs de gama baja.
- Cabe en GPU consumer: si, por el tamano del modelo; no hay datos de consumo medido.
- Opciones de despliegue: inferencia via el paquete Python del repositorio `p4mbfa` (`MbfaAligner.from_pretrained`), con dependencia de PyTorch; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / enfoque | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mbfa-english | 14,9 M | CNN sin contexto, 120 ms por trama de 5 ms | TIMIT F1@25ms 74,55; abs err 15,02 ms | AGPL-3.0 | Hugging Face (Tabahi/mbfa-english) |
| mbfa-latin | no disponible | Mismo grupo latin, multilingue | TIMIT F1@25ms 72,84; wild holdout 57,51 | no disponible | zerzabar / Tabahi |
| mbfa-fallback | no disponible | Tronco entrenado con FLEURS (63 idiomas, sin ingles) | no disponible | no disponible | zerzabar / Tabahi |
| Montreal Forced Aligner / CUPE | no disponible | Alineadores forzados clasicos (referencia del autor) | no disponible | no disponible | no disponible |

No se dispone de cifras de parametros, contexto ni licencia de los modelos alternativos en la informacion proporcionada; la unica comparacion numerica publicada es la de mbfa-latin frente a mbfa-english en WildPhonemes y TIMIT.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan; el entrenamiento se limita a 9,1 h de LibriTTS train-clean-100 (ingles, lectura limpia) con ruido sintetico de ~26 dB SNR, por lo que el comportamiento en dominios muy distintos (habla espontanea, ruido real, acentos marcados) no esta evaluado.
- Riesgo de alucinacion: al ser un alineador forzado sobre una secuencia de telefonos conocida, no genera contenido libre; sin embargo, si la transcripcion fonemica no corresponde al audio, el decodificador de Viterbi forzara una alineacion posible aunque sea incorrecta.
- Limitaciones de contexto o idioma: el contexto acustico es de 120 ms por trama (campo receptivo de 38,9 ms); el modelo solo se ha entrenado en ingles y, aunque zerzabar mapea otros miembros del grupo latin a los mismos tokens, su alineacion en esos idiomas no se ha probado.
- Restricciones de licencia: AGPL-3.0, que impone obligaciones de copyleft y de distribucion del codigo fuente en obras derivadas o en servicios en red; conviene revisar su compatibilidad antes de uso comercial propietario.
- Caveats de produccion: las etiquetas son pronunciaciones de diccionario de zerzabar 0.1.7, no transcripciones foneticas de lo dicho; el checkpoint de fine-tuning es un pickle de PyTorch Lightning y solo debe cargarse si se confia en el repositorio; el modelo es un lanzamiento nuevo (0 descargas, 0 likes) sin pipeline declarado en el Hub.
- La cabeza `tone` esta presente pero no entrenada; no debe usarse para prediccion tonal.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Tabahi/mbfa-english
- Repositorio de codigo: https://github.com/tabahi/bfa_models (carpeta `p4mbfa/`)
- Proyecto zerzabar: https://github.com/tabahi/zerzabar
- Dataset de entrenamiento: https://huggingface.co/datasets/mythicinfinity/libritts

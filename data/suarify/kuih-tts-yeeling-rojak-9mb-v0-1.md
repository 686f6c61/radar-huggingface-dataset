# Suarify/kuih-tts-yeeling-rojak-9mb-v0.1

## Resumen

kuih-tts-yeeling-rojak-9mb-v0.1 es un modelo de sintesis de voz (text-to-speech) publicado por Suarify en Hugging Face. Se trata de un estudiante de 8 millones de parametros (Paredee-8M) destilado a partir de Kokoro-82M-v1.1-zh, ajustado sobre una voz concreta denominada Crystal (teacher-02) y sometido a una etapa adicional de decodificador adversarial de 1.500 pasos. El resultado se exporta como pesos ONNX int8 (con la matriz MatMul_41 mantenida en fp16) con un tamano aproximado de 9,27 MB.

El modelo esta orientado a la sintesis de voz multilingue en registro "rojak", es decir, mezcla de ingles, malayo (BM) y chino (ZH) dentro de una misma frase, y genera audio mono a 24 kHz a partir de `input_ids` (vocabulario de Kokoro v1.1) y un parametro escalar de velocidad. Su relevancia practica reside en el despliegue extremadamente ligero: aproximadamente 19-24 veces tiempo real sobre un unico hilo de CPU, lo que permite inferencia local sin GPU.

El autor califica explicitamente la version como v0.1 y "still fuzzy/buzzy": es un checkpoint aceptado por el propietario, no una version de calidad final. El repositorio tiene 0 descargas y 0 likes en el momento de redactar esta ficha (actualizado el 26 de diciembre de 2026).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Estudiante destilado de tipo Kokoro (arquitectura con decodificador adversarial); detalles completos no disponibles |
| Parametros totales | Aproximadamente 8 millones (Paradee-8M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No distribuida por tokens; ventana de entrada `input_ids` [1, T], longitud maxima no disponible |
| Tipos de cuantizacion | int8 (con MatMul_41 en fp16); exportacion ONNX |
| Idiomas soportados | Ingles, malayo (BM) y chino (ZH) en registro mixto (rojak); no disponible como lista formal de idiomas |
| Licencia | Apache-2.0 (salvo fuentes upstream declaradas: CC BY-SA 4.0, CC BY 4.0, entre otras) |
| Formato de pesos | ONNX (9,27 MB, int8) |
| Frecuencia de salida | 24 kHz mono |
| Entrada | `input_ids` int64 [1, T] (vocabulario Kokoro v1.1) y `speed` float32 [1] |
| Tamano del repositorio | 0,0 GB (en el momento de la consulta) |

## Arquitectura y entrenamiento

El modelo es un estudiante Paradee-8M destilado de Kokoro-82M-v1.1-zh, es decir, una reduccion sustancial de parametros (8 M frente a 82 M) manteniendo el vocabulario y la interfaz de entrada del modelo profesor. Sobre esa base se aplico un ajuste fino con la voz Crystal (teacher-02) y, posteriormente, una etapa de decodificador adversarial de 1.500 pasos. La exportacion final es un grafo ONNX en int8, con excepcion de MatMul_41, que se conserva en fp16 para preservar calidad numerica en esa operacion.

No se detalla en la informacion disponible el numero de tokens del dataset de entrenamiento, la composicion exacta del corpus, ni si hubo etapas de RLHF o DPO. Tampoco se especifican innovaciones como decodificacion especulativa o atencion lineal. El unico informe tecnico citado es `export_report.json`, que contiene las comprobaciones de exportacion y no un benchmark de calidad percibida.

## Capacidades

- Sintesis de voz (TTS) a partir de texto tokenizado con el vocabulario de Kokoro v1.1.
- Generacion de audio mono a 24 kHz con control escalar de velocidad (`speed`).
- Conmutacion de codigo (code-switching) en registro rojak: mezcla de ingles, malayo y chino en una misma frase, con ejemplo en la model card: "我帮你check一下，kalau boleh, I call you back later lah."
- Destilacion de una voz concreta ("Crystal voice"), con 10 muestras de prueba proporcionadas en `samples/`.
- Inferencia en CPU muy eficiente: aproximadamente 19-24x tiempo real sobre un unico hilo.
- No se documentan capacidades de tool calling, agentes, vision, audio de entrada ni modo de razonamiento (thinking mode), por tratarse de un modelo TTS.

## Casos de uso

- **Sintesis de voz local en dispositivos sin GPU**: el modelo corre en ONNX Runtime con un unico hilo de CPU a 19-24x tiempo real, lo que permite integrar TTS en aplicaciones de escritorio o embebidas con una huella de 9,27 MB.
- **Atencion al cliente en entornos multilingues de Malasia/Singapur**: maneja frases mixtas en ingles, malayo y chino (rojak), util en respuestas de soporte que reflejan el habla real de estos mercados.
- **Prototipado rapido de interfaces de voz**: instalacion ligera (`onnxruntime`, `soundfile`, `numpy`, `misaki==0.9.4`, `jieba`, `pypinyin`) y script `synth.py` para validar ideas de producto en minutos.
- **Generacion de avisos y mensajes cortos predefinidos**: gracias al control de velocidad y a la baja latencia en CPU, es viable pre-renderizar o sintetizar bajo demanda locuciones de sistemas de navegacion, notificaciones o accesibilidad.
- **Evaluacion de destilacion de modelos TTS**: util como referencia academica o industrial para estudiar la perdida de calidad al reducir de 82 M a 8 M parametros con cuantizacion int8.
- **Doblaje o previsualizacion de contenido en multiplos idiomas**: al soportar conmutacion de codigo, sirve para borradores de audio de videos o presentaciones orientadas a audiencias bilingues.
- **Investigacion en decodificadores adversariales**: el checkpoint expone una etapa concreta de 1.500 pasos, util para comparar con la etapa previa en estudios de destilacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

El unico metric de rendimiento documentado es la velocidad de inferencia: aproximadamente 19-24x tiempo real en un hilo de CPU. El archivo `export_report.json` recoge comprobaciones de exportacion, pero no se describen en la ficha valores numericos de MOS, WER, CER ni comparativas objetivas con otros modelos TTS.

## Requisitos de hardware

- **VRAM estimada**: no aplica en despliegue estandar; el modelo esta pensado para CPU con ONNX Runtime y pesa 9,27 MB en int8. Consumo de memoria RAM adicional determinado por el runtime y las librerias (`onnxruntime`, `misaki`, `jieba`, `pypinyin`), no cuantificado en la ficha.
- **GPU recomendadas**: ninguna requerida ni recomendada especificamente. Cualquier GPU compatible con ONNX Runtime (CUDA, ROCm, DirectML) podria ejecutarlo, pero no se aportan datos de rendimiento en GPU.
- **Consumer GPU**: cabe con holgura en cualquier GPU consumer, incluida una GTX 1050 o superior, aunque no es necesario su uso.
- **Opciones de despliegue**: ONNX Runtime (opciones de ejecucion en CPU y GPU segun build); no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo. El autor distribuye script `synth.py` y dependencias del ecosistema Kokoro (`misaki==0.9.4`).
- **Latencia y throughput**: aproximadamente 19-24x tiempo real generado por cada segundo de procesamiento en un unico hilo de CPU, con salida a 24 kHz mono.

## Comparativa con modelos similares

| Modelo | Parametros | Salida | Formato | Licencia | Calidad documentada | Disponibilidad |
|---|---|---|---|---|---|---|
| kuih-tts-yeeling-rojak-9mb-v0.1 | ~8 M (int8) | 24 kHz mono | ONNX | Apache-2.0 (con fuentes upstream CC BY / CC BY-SA) | v0.1, "fuzzy/buzzy"; sin benchmarks | Publico en Hugging Face |
| Kokoro-82M-v1.1-zh | 82 M | 24 kHz (familia Kokoro) | No confirmado en esta ficha | Apache-2.0 (familia Kokoro) | Ampliamente usado en comunidad | Publico en Hugging Face |
| Otros TTS multilingues ligeros | No disponible | No disponible | No disponible | No disponible | No disponible | No disponible |

La comparativa objetiva solo puede establecer que kuih-tts es un estudiante de 8 M derivado de Kokoro-82M-v1.1-zh, con cuantizacion int8 y una huella aproximadamente diez veces menor, a cambio de calidad declarada como provisional por el propio autor. No se han encontrado otros modelos TTS ligeros directamente comparables en la informacion proporcionada.

## Limitaciones y advertencias

- **Calidad provisional**: el autor describe explicitamente la version como v0.1 y "still fuzzy/buzzy", y aclara que es un checkpoint aceptado, no una version final. No se recomienda para produccion sin evaluacion previa.
- **Riesgo de alucinacion**: como modelo TTS puede generar artefactos acusticos, omisiones o distorsiones en fonemas, aunque no se documenta una evaluacion especifica.
- **Sesgos conocidos**: no disponibles.
- **Restricciones de licencia**: el modelo esta bajo Apache-2.0, pero la propia licencia excluye fuentes upstream declaradas en NOTICE y LICENSE del repositorio GitHub, con ejemplos citados como CC BY-SA 4.0 (Wiktionary o lexicos de hokkien) y CC BY 4.0 (fuentes en cantonés). Es imprescindible revisar el `NOTICE` del repositorio antes de un uso comercial.
- **Idiomas**: cubre ingles, malayo y chino en registro rojak. No se ha verificado el soporte de otros idiomas, y la calidad en cada uno puede variar sin datos publicados.
- **Contexto de entrada**: no se ha publicado una longitud maxima de frase ni comportamiento en entradas largas.
- **Modelo sin popularidad verificada**: 0 descargas y 0 likes en el momento de la consulta; sin validacion externa de la comunidad.
- **Dependencias especificas**: requiere una version concreta de `misaki` (0.9.4) y librerias adicionales (`jieba`, `pypinyin`, `soundfile`, `numpy`), lo que puede complicar el despliegue en entornos controlados.
- **Audicion**: el modelo fue ajustado a una voz concreta (Crystal), por lo que la variedad de timbres esta limitada a la muestra de 10 audios del directorio `samples/`.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Suarify/kuih-tts-yeeling-rojak-9mb-v0.1
- Repositorio GitHub del proyecto: https://github.com/suarify/kuih-tts
- Archivo de comprobaciones de exportacion: `export_report.json` dentro del repositorio de Hugging Face
- Directorio de muestras de audio: `samples/` dentro del repositorio de Hugging Face

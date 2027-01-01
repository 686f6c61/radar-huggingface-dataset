# shtbdev/tt-v1.1-int4-gguf-onnx

## Resumen

tt-v1.1-int4-gguf-onnx es una conversión no oficial a GGUF y ONNX de TontaubeV1.1-int4, un sistema de texto a voz (TTS) de TontaubeAI desarrollado originalmente por Cremer & Cremer Technologies UG. El paquete reorganiza los cuatro modelos de lenguaje que generan los códigos acústicos discretos (`cb0` a `cb3`) en archivos GGUF cuantizados para llama.cpp, separa las capas de salida e input en grafos ONNX y añade un decodificador DualCodec que convierte los códigos en audio PCM de 24 kHz.

El modelo base ocupa unos 1.409 millones de parámetros en los metadatos del Hub y el repositorio completo ocupa 1,4 GB. El sistema cubre siete idiomas (inglés, alemán, español, francés, italiano, neerlandés y portugués) e incluye diez voces predefinidas empaquetadas en `voices.npz`. Es relevante porque permite ejecutar la inferencia TTS en entornos con llama.cpp y ONNX Runtime sin depender del runtime oficial, aunque requiere un programa orquestador que construya los prompts y ensamble las piezas.

La licencia es la Tontaube Community Model License 1.0, de tipo "other", con condiciones específicas para uso comercial y prestación de servicios de síntesis de voz. Los pesos de DualCodec no están incluidos y deben descargarse por separado.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Cuatro modelos de lenguaje tipo transformer (etiquetado como `qwen3vl` en los GGUF), derivados de Qwen3, que generan códigos discretos; decodificador acústico DualCodec |
| Parámetros totales | 1.409.809.408 (metadatos del Hub) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | Q4_1 en los bloques de 4 bits de los modelos de lenguaje, Q8_0 en las capas de 8 bits y tablas de entrada; int4 en el modelo base |
| Idiomas soportados | Inglés (en), alemán (de), español (es), francés (fr), italiano (it), neerlandés (nl), portugués (pt) |
| Licencia | Tontaube Community Model License 1.0 (other) |
| Formato de pesos | GGUF (`cb0-q4_1.gguf` a `cb3-q4_1.gguf`), ONNX (`head0` a `head3`, `rows0` a `rows3`, `recogniser`, `dualcodec-decoder`) y NPZ (`voices.npz`) |

## Arquitectura y entrenamiento

El sistema descompone la síntesis en cuatro modelos de lenguaje (`cb0` a `cb3`) que escriben secuencialmente los códigos acústicos: `cb0` produce las palabras y los demás añaden el detalle. Los GGUF usan la arquitectura `qwen3vl` porque voz, texto y códigos comparten posiciones; la primera sección de posiciones solo ordena el contexto y las otras tres contienen la posición esperada por el modelo. Las capas de salida se separan en grafos ONNX (`head0` a `head3`) y las matrices de entrada en `rows0.onnx` a `rows3.onnx`, que transforman códigos en filas de entrada mediante la multiplicación de la tabla de códigos DualCodec por una matriz, con el redondeo propio del archivo. El GGUF deja una fila vacía en la matriz de salida.

El decodificador `dualcodec-decoder.onnx` genera audio a 24 kHz a partir de los códigos y lee sus pesos como datos externos ONNX desde `dualcodec_12hz_16384_4096.safetensors`, archivo que no viene en el repositorio. `recogniser.onnx`, derivado de `cb0/cb0_ctc.pt`, lee de vuelta letras inglesas de los códigos de `cb0` para detectar palabras omitidas. `text.json` contiene la tabla de caracteres, estilos de voz e idiomas. El paso de VibeVoice del runtime oficial y su adaptador no están incluidos: el sonido proviene solo de DualCodec. Tampoco se incluye el codificador para crear voces nuevas. No hay datos disponibles sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo original.

## Capacidades

- Síntesis de voz (text-to-speech) en siete idiomas: inglés, alemán, español, francés, italiano, neerlandés y portugués.
- Diez voces predefinidas en `voices.npz`: `marcus`, `madeline`, `frederick`, `hannah` (inglés), `oskar` (alemán), `fernando` (español), `adam` (francés), `andrea` (italiano), `thijs` (neerlandés) y `tiago` (portugués).
- Generación de audio PCM a 24 kHz mediante el decodificador DualCodec.
- Estilos de voz y tabla de idiomas definidos en `text.json`.
- Detección de palabras omitidas en inglés mediante `recogniser.onnx` (CTC sobre los códigos de `cb0`).
- Ejecución de los modelos de lenguaje en llama.cpp en formato GGUF y de las cabezas y decodificador en ONNX Runtime.
- No se documentan capacidades de tool calling, agentes, visión ni audio de entrada en la información disponible.

## Casos de uso

- **Locución de artículos o contenidos largos en castellano**: usar la voz `fernando` para convertir texto en audio de 24 kHz; los cuatro modelos generan los códigos y DualCodec produce la señal de voz.
- **Generación de narraciones multilingües**: el soporte de siete idiomas permite un mismo pipeline con voces específicas por idioma (`oskar` en alemán, `adam` en francés, `andrea` en italiano, `thijs` en neerlandés, `tiago` en portugués), seleccionando el código de idioma en `text.json`.
- **Integración en aplicaciones con llama.cpp y ONNX Runtime**: el repositorio ofrece pesos GGUF cuantizados Q4_1/Q8_0 y cabezas ONNX, lo que permite ejecutar en entornos ya basados en estas dos herramientas sin cargar el runtime oficial.
- **Prototipos de asistentes de voz en local**: combinar los modelos de lenguaje en GGUF con el decodificador ONNX para generar respuestas habladas en investigación, sujeto a la licencia no comercial.
- **Detección de errores de pronunciación en inglés**: `recogniser.onnx` recupera las letras inglesas de los códigos de `cb0` para señalar palabras omitidas durante la generación.
- **Demos de voces predefinidas**: la inclusión de diez muestras de voz en `voices.npz` (MIT) permite reproducir demostraciones sin entrenar voces nuevas ni usar el codificador de voces, que no está incluido.
- **Pruebas de cuantización**: los archivos GGUF permiten comparar la salida del modelo int4 con cuantizaciones Q4_1/Q8_0 y verificar el impacto del redondeo (hasta 0,4 % del peso mayor de la capa en las capas de 8 bits).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- Tamaño del repositorio: 1,4 GB para los pesos GGUF, ONNX y `voices.npz`; los pesos de DualCodec (`dualcodec_12hz_16384_4096.safetensors`, 336 MB) se descargan aparte.
- VRAM estimada: no disponible en la información del modelo; los modelos de lenguaje están cuantizados en Q4_1 con capas Q8_0, por lo que la huella reside en la suma de los cuatro GGUF y del decodificador ONNX (sea la memoria exacta de inferencia no se publica).
- GPU recomendadas: no disponible.
- Cabe en GPU de consumo: no disponible.
- Opciones de despliegue: llama.cpp para los cuatro GGUF; ONNX Runtime para `head0` a `head3`, `rows0` a `rows3`, `recogniser.onnx` y `dualcodec-decoder.onnx` (con `session.model_external_initializers_file_folder_path` apuntando a la carpeta del safetensors de DualCodec). Se necesita un programa adicional que construya los prompts y una las piezas: llama.cpp por sí solo no puede hablar con estos archivos.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de texto a voz con los que contrastar parámetros, contexto, rendimiento, licencia y disponibilidad.

## Limitaciones y advertencias

- Es un modelo derivado no oficial: Cremer & Cremer Technologies UG no lo avala. Se generó a partir de TontaubeAI/TontaubeV1.1-int4 en la revisión `579ed1f5bd45357aeffdf4a76629a593a053cb2f`.
- Los archivos GGUF y ONNX no funcionan por sí solos: requieren un orquestador que construya los prompts y ensamble las salidas; llama.cpp no puede usarlos directamente.
- Los pesos de DualCodec no están incluidos y no tienen licencia declarada. Deben descargarse de Amphion/dualcodec (revisión `a4243540cfb149e38c82dc80dfa5c83d5e0af2a9`) con el nombre y el SHA-256 indicados.
- No se incluye el paso de VibeVoice del runtime oficial ni su adaptador, ni el codificador para crear voces nuevas: solo están disponibles las diez voces predefinidas.
- Desviación de cuantización: en las capas de 8 bits, cada peso cambia como máximo un 0,4 % del peso mayor de su capa; los GGUF no conservan las filas de entrada de códigos (se sustituyen por las matrices de `rows0.onnx` a `rows3.onnx`) y la matriz de salida en cada GGUF es una fila vacía.
- Licencia restrictiva: uso comercial gratuito solo mientras los ingresos anuales del grupo sean inferiores a 200.000 EUR y con la mención "Powered by TontaubeV1"; a partir de esa cifra se necesita licencia comercial. Ofrecer síntesis de voz como servicio exige siempre licencia comercial (se permite una demostración gratuita pequeña). Si la voz es la función principal de un producto, los usuarios finales necesitan su propia licencia. Al redistribuir, hay que conservar la licencia, el manifiesto y los avisos, listar los cambios y no usar "Tontaube" en el nombre del modelo derivado.
- Uso prohibido: fraude y suplantación de la voz de una persona sin permiso de forma engañosa.
- Riesgo de alucinación y sesgos: no se documentan en la información disponible; el `recogniser.onnx` solo cubre inglés para detectar palabras omitidas.
- La detección de palabras omitidas mediante `recogniser.onnx` está limitada al inglés.

## Enlaces

- Hugging Face: https://huggingface.co/shtbdev/tt-v1.1-int4-gguf-onnx
- Modelo base: https://huggingface.co/TontaubeAI/TontaubeV1.1-int4
- DualCodec (pesos): https://huggingface.co/Amphion/dualcodec
- DualCodec (código): https://github.com/jiaqili3/DualCodec
- Repositorio de voces: https://github.com/craitech/tontaube
- Licencia: LICENSE (en el repositorio del modelo)
- Lista de archivos cubiertos: COVERED_FILES.md (en el repositorio del modelo)
- Avisos de terceros: THIRD_PARTY_NOTICES.md (en el repositorio del modelo)
- Licencias de terceros: THIRD_PARTY_LICENSES/QWEN3-APACHE-2.0.txt, THIRD_PARTY_LICENSES/DUALCODEC-MIT.txt, THIRD_PARTY_LICENSES/VOICES-MIT.txt (en el repositorio del modelo)

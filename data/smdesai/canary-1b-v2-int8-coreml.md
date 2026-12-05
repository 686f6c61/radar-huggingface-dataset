# smdesai/canary-1b-v2-int8-coreml

## Resumen

Canary 1B v2 INT8 CoreML es una conversión optimizada para Apple Silicon del modelo de reconocimiento automático del habla (ASR) y traducción de voz `nvidia/canary-1b-v2`, desarrollado originalmente por NVIDIA dentro del framework NeMo. La conversión la firma el usuario `smdesai` y su objetivo es claro: reducir el consumo de memoria en dispositivos Apple manteniendo la precisión del modelo original. Para ello cuantiza los pesos del encoder a INT8 por canal (simétrico lineal) y los descomprime en vuelo sobre el Apple Neural Engine, mientras que el decoder y las proyecciones cross-KV permanecen en FP16.

El modelo base es un `EncDecMultiTaskModel` de aproximadamente 1.000 millones de parámetros que cubre 25 idiomas europeos y ofrece tanto transcripción como traducción de voz a texto. Esta build concreta ocupa 1,10 GB de descarga y reduce el uso de RAM en iOS a 1,2 GB medidos durante la transcripción, frente a los 1,9 GB de la build FP16 de referencia. El encoder tarda unos 36 ms por ventana de 15 segundos en un M3 Max en caliente.

Su relevancia radica en que permite ejecutar un modelo ASR multilingüe de mil millones de parámetros íntegramente en dispositivo, sin conexión a red, en iPhone, iPad y Mac. El paquete incluye preprocesador mel, encoder FastConformer de 32 capas, proyección cross-KV, decoder Transformer con KV-cache y tokenizador SentencePiece, además de un modelo auxiliar CTC opcional para marcas de tiempo a nivel de palabra.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder-decoder: FastConformer (32 capas, d=1024, subsampling 8) + decoder Transformer stateful de 8 capas con KV-cache |
| Parametros totales | ~1B (modelo base); encoder INT8 792 MB en disco, decoder FP16 271 MB, cross-KV 34 MB |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Ventana de audio de 15 s por inferencia (128 bins mel, 16 kHz mono) |
| Tipos de cuantizacion | Encoder INT8 por canal (simetrico lineal); decoder y cross-KV en FP16; build alternativa con encoder de 6 bits (palette g=16) |
| Idiomas soportados | 25: bg, hr, cs, da, nl, en, et, fi, fr, de, el, hu, it, lv, lt, mt, pl, pt, ro, sk, sl, es, sv, ru, uk |
| Licencia | CC-BY-4.0 (atribucion a NVIDIA por el modelo base) |
| Formato de pesos | CoreML (`.mlmodelc`), tokenizador SentencePiece (`.model`) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la del modelo NeMo `EncDecMultiTaskModel` de NVIDIA: un encoder FastConformer de 32 capas con dimensión oculta 1024 y factor de subsampling 8, acoplado a un decoder Transformer autorregresivo de 8 capas con cabeza LM de 16.384 unidades, que opera paso a paso con caché KV. La proyección cross-attention K/V de 8 capas se ejecuta una sola vez por ventana de audio. El front-end es un extractor mel de 128 bins en FP32 que procesa audio mono a 16 kHz en ventanas de 15 segundos.

La conversión a CoreML preserva la geometría de decodificación y el contrato de inferencia del modelo original: mismo preprocesador, mismo tokenizador, mismo layout de paquete. La innovación técnica de esta build consiste en la cuantización INT8 por canal de los pesos del encoder con descompresión en vuelo sobre el Neural Engine, manteniendo activaciones en FP16. Según la model card, la precisión se mantiene dentro del ruido respecto a FP16. No se detallan en la información disponible los datos de entrenamiento del modelo base (número de tokens, composición del dataset, uso de RLHF/DPO), por lo que esos datos deben consultarse en la model card de `nvidia/canary-1b-v2`.

## Capacidades

- Reconocimiento automático del habla (ASR) en 25 idiomas europeos.
- Traducción automática de voz a texto (speech translation) entre los idiomas soportados.
- Inferencia totalmente en dispositivo sobre Apple Neural Engine, sin conexión a red.
- Marcas de tiempo a nivel de palabra mediante el modelo auxiliar CTC opcional (Conformer de 24 capas, resolución de 80 ms) y alineamiento forzado con Viterbi.
- Procesamiento por ventanas de 15 segundos con decoder stateful y caché KV, lo que permite transcribir archivos largos por segmentos.
- Tokenizador SentencePiece de 16.384 piezas compartido entre transcripción y alineamiento.
- No se documentan en la información disponible capacidades de tool calling, agentes o multimodalidad más allá de audio.

## Casos de uso

- Transcripción de reuniones en el dispositivo: la app puede grabar y transcribir conversaciones multilingües sin enviar audio a servidores, usando ventanas de 15 s encadenadas y el decoder con KV-cache para mantener coherencia entre segmentos.
- Subtitulado de vídeo con marcas de tiempo: el modelo CTC auxiliar permite generar subtítulos con tiempos de inicio y fin por palabra (resolución de 80 ms), útil para edición y accesibilidad.
- Traducción de voz en tiempo real: un viajero puede hablar en su idioma y obtener texto traducido a otro de los 25 idiomas soportados, todo localmente en un iPhone.
- Dictado y notas de voz en apps de productividad: la build INT8 cabe en 1,2 GB de RAM en iOS, lo que la hace viable en segundo plano sin agotar memoria del sistema.
- Atención al cliente con transcripción local: empresas que procesan llamadas pueden transcribir en el dispositivo para cumplir requisitos de privacidad y residencia de datos, evitando subir audio a la nube.
- Investigación lingüística de campo: grabación y transcripción de corpus en 25 idiomas europeos en un Mac portátil, sin infraestructura de GPU ni conectividad.
- Accesibilidad: transcripción en vivo para personas con discapacidad auditiva directamente en el dispositivo, con latencia de encoder de ~36 ms por ventana en M3 Max.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (WER, BLEU, MMLU, etc.) en la información disponible. La model card sí aporta métricas de eficiencia y de paridad de precisión:

| Metrica | Valor |
|---|---|
| RAM en iOS durante transcripcion | 1,2 GB (INT8) frente a 1,9 GB (FP16) |
| Descarga | 1,10 GB (sin carpeta `timestamp/`) |
| Latencia del encoder | ~36 ms por ventana de 15 s (M3 Max, en caliente) |
| Latencia en iPhone 17 Pro (iOS 27.2) | ~31 ms por ventana de 15 s en caliente |
| Plan de computo en Neural Engine | 99,9 % del coste estimado en ANE |
| Paridad de marcas de tiempo | 227 palabras en 6 ventanas EN/FR: INT8 desplaza 5 palabras un frame de 80 ms; FP16 desplaza 3; ninguna mas de un frame |
| Coincidencia exacta de timestamps | 55/55 palabras en un clip ingles de 15 s frente a NeMo `timestamps=True` |

## Requisitos de hardware

- Dispositivos Apple con Neural Engine: iPhone, iPad y Mac con Apple Silicon (M1 en adelante); la model card cita mediciones en M3 Max e iPhone 17 Pro.
- RAM: 1,2 GB en iOS durante la transcripción (build INT8); la build FP16 requiere 1,9 GB.
- Almacenamiento: 1,10 GB para el paquete principal; 602 MB adicionales si se descarga el modelo de timestamps INT8.
- No requiere GPU dedicada ni CUDA; el despliegue es mediante CoreML con `MLComputeUnits.cpuAndNeuralEngine`.
- Opciones de despliegue: CoreML en apps iOS/macOS; descarga con `hf download` excluyendo o incluyendo la carpeta `timestamp/`.
- Throughput estimado: no disponible más allá de la latencia del encoder por ventana.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| Canary 1B v2 INT8 CoreML (esta ficha) | ~1B | Ventana de 15 s | 25 | CC-BY-4.0 | CoreML |
| Canary 1B v2 FP16 CoreML | ~1B | Ventana de 15 s | 25 | CC-BY-4.0 | CoreML |
| Canary 1B v2 INT8 full CoreML | ~1B | Ventana de 15 s | 25 | CC-BY-4.0 | CoreML |
| Canary 180M Flash CoreML | ~180M | Ventana de 15 s | no disponible | CC-BY-4.0 (heredada) | CoreML |

Dentro de la familia de builds del mismo autor, esta versión INT8 del encoder ofrece el mejor equilibrio entre memoria (1,2 GB) y fidelidad de pesos, mientras que la build `int8full` baja a 1,0 GB a costa de cuantizar también el decoder, y la `pal6-int8` llega a 910 MB con encoder de 6 bits. La build de 180M Flash reduce el tamaño a 470 MB pero con menor capacidad. No se dispone de datos de benchmarks comparativos de precisión entre estas builds en la información proporcionada.

## Limitaciones y advertencias

- Solo funciona en hardware Apple con Neural Engine; no es desplegable en GPUs NVIDIA, AMD ni en CPU x86 convencional.
- La ventana de audio es de 15 segundos por inferencia; audios más largos requieren segmentación y ensamblado externo.
- El modelo base puede presentar sesgos lingüísticos y culturales heredados de sus datos de entrenamiento; no se documentan análisis de sesgo específicos en la información disponible.
- Riesgo de alucinación en pasajes con ruido, acentos no representados o audio de baja calidad, común en modelos ASR generativos.
- La licencia CC-BY-4.0 exige atribución a NVIDIA; es apta para uso comercial pero requiere cumplir las condiciones de atribución.
- Las marcas de tiempo requieren descargar y ejecutar el modelo CTC auxiliar, lo que añade 602 MB y coste de cómputo.
- La cuantización INT8 introduce pequeñas desviaciones en los tiempos de palabra (hasta un frame de 80 ms en los casos medidos).
- No se documentan capacidades de tool calling, agentes ni procesamiento multimodal más allá de audio.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/smdesai/canary-1b-v2-int8-coreml
- Modelo base: https://huggingface.co/nvidia/canary-1b-v2
- Build FP16 de referencia: https://huggingface.co/smdesai/canary-1b-v2-coreml
- Build de encoder 6 bits: https://huggingface.co/smdesai/canary-1b-v2-pal6-coreml
- Build INT8 completa: https://huggingface.co/smdesai/canary-1b-v2-int8full-coreml
- Build 6 bits + INT8: https://huggingface.co/smdesai/canary-1b-v2-pal6-int8-coreml
- Build 180M Flash: https://huggingface.co/smdesai/canary-180m-flash-coreml
- Licencia CC-BY-4.0: https://creativecommons.org/licenses/by/4.0/legalcode.en

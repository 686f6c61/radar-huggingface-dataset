# smdesai/canary-1b-v2-pal6-coreml

## Resumen

Canary 1B v2 CoreML (6-bit palettized) es una conversión del modelo de reconocimiento automático del habla y traducción de voz NVIDIA `canary-1b-v2` a formato CoreML, optimizada para ejecutarse en el Neural Engine de los chips Apple (iPhone, iPad y Mac con silicio de Apple). La desarrolla el usuario `smdesai` a partir del modelo base de NVIDIA, y resuelve el problema del consumo de memoria en inferencia local: reduce el peso del encoder mediante una paleta k-means de 6 bits por grupos de 16 canales, que se descomprime en vuelo en el Neural Engine, mientras el decoder y las proyecciones cross-KV se mantienen en FP16.

El modelo base es un `EncDecMultiTaskModel` de NeMo con arquitectura FastConformer (encoder) y decoder Transformer, 1.000 millones de parámetros, que cubre 25 idiomas europeos tanto en transcripción (ASR) como en traducción de voz (AST). Esta conversión concreta ocupa 0,92 GB en disco y 1,0 GB de RAM en iOS durante la transcripción, frente a 1,9 GB de la build FP16 de referencia, con una precisión declarada equivalente a la referencia FP16.

Es relevante para quien necesite ASR multilingüe completamente offline en dispositivos Apple, sin depender de servicios en la nube ni de GPUs dedicadas: la latencia del encoder es de unos 43 ms por ventana de 15 segundos en un M3 Max, con una compilación inicial del Neural Engine de aproximadamente 24 segundos.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | FastConformer (encoder, 32 capas, d=1024, subsampling 8) + decoder Transformer con KV-cache (8 capas, LM head de 16384 vías); modelo base NeMo `EncDecMultiTaskModel` |
| Parámetros totales | 1B (modelo base); desglose por componente no disponible |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | ventana de audio de 15 s por inferencia (128 bins mel, 16 kHz mono); contexto textual no disponible |
| Tipos de cuantización | encoder: paleta k-means de 6 bits por grupos de 16 canales; decoder y cross-KV: FP16; variante de timestamps: INT8 per-channel |
| Idiomas soportados | 25 idiomas europeos: bg, hr, cs, da, nl, en, et, fi, fr, de, el, hu, it, lv, lt, mt, pl, pt, ro, sk, sl, es, sv, ru, uk |
| Licencia | CC-BY-4.0 (atribución a NVIDIA por el modelo base) |
| Formato de pesos | CoreML (`.mlmodelc`), SentencePiece (`.model`, 16384 piezas) |

## Arquitectura y entrenamiento

La arquitectura del modelo base es un encoder FastConformer de 32 capas con dimensión oculta 1024 y factor de subsampling 8, acoplado a un decoder Transformer autorregresivo de 8 capas con atención cruzada sobre las representaciones del encoder. La conversión CoreML separa el grafo en cuatro componentes: preprocesador mel (FP32, 128 bins, ventana de 15 s), encoder, proyección cross-KV (ejecutada una vez por ventana) y decoder con KV-cache stateful de un solo paso. El encoder es el único componente cuantizado en esta build: sus pesos se agrupan en bloques de 16 canales y se aproximan con una paleta k-means de 6 bits (64 centroides por grupo), que se decodifica mediante tablas de búsqueda en el Neural Engine durante la inferencia.

No se dispone de información sobre el volumen de tokens de entrenamiento, la composición del dataset ni si el modelo base empleó RLHF o DPO; esos datos corresponden a la model card de NVIDIA y no están incluidos en la información proporcionada. La innovación técnica destacable de esta conversión es la descompresión en vuelo de pesos palettizados en el Neural Engine, que permite mantener el encoder residente en el ANE con 614 MB en disco y unos 0,63 GB residentes, sin penalización de precisión frente a FP16 según el autor.

## Capacidades

- Reconocimiento automático del habla (ASR) en 25 idiomas europeos, incluidos español, catalán no listado explícitamente, inglés, francés, alemán, italiano, portugués, neerlandés, polaco, rumano, sueco, danés, finés, griego, húngaro, checo, eslovaco, esloveno, croata, búlgaro, estonio, letón, lituano, maltés, ruso y ucraniano.
- Traducción automática de voz (AST): el modelo base es multitarea y puede traducir audio de un idioma a texto en otro.
- Marcas de tiempo a nivel de palabra mediante un modelo auxiliar CTC opcional (Conformer de 24 capas, INT8, 602 MB), con resolución de 80 ms y alineamiento forzado por Viterbi.
- Ejecución completamente local en Neural Engine, sin conexión de red.
- Inferencia por ventanas de 15 segundos con estado KV persistente entre pasos del decoder.
- No se documenta soporte de tool calling, function calling, agentes ni razonamiento multi-paso; es un modelo exclusivamente de audio a texto.
- No se documentan capacidades de visión ni de audio generativo.

## Casos de uso

- Transcripción de reuniones y notas de voz en iPhone, iPad o Mac sin conexión: el modelo procesa ventanas de 15 s con 1,0 GB de RAM, lo que permite integrarlo en apps nativas que graban y transcriben en segundo plano sin enviar audio a servidores.
- Subtitulado automático de vídeo con marcas de tiempo por palabra: usando el modelo CTC auxiliar se obtienen límites de palabra con resolución de 80 ms, adecuados para generar ficheros SRT o para sincronizar subtítulos en reproductores.
- Traducción de voz en viajes o atención presencial: el modelo base traduce audio entre los 25 idiomas soportados, de modo que una app puede capturar una frase en alemán y mostrarla en español en el mismo dispositivo.
- Dictado multilingüe en aplicaciones de productividad: con 25 idiomas cubiertos y SentencePiece de 16384 piezas, se puede ofrecer dictado en un editor de texto sin cambiar de modelo entre idiomas.
- Procesamiento por lotes de archivos de audio en Mac: el encoder tarda unos 43 ms por ventana de 15 s en un M3 Max, lo que permite transcribir horas de audio en minutos ejecutando ventanas en cola sobre el Neural Engine.
- Transcripción conforme a privacidad en entornos sanitarios o legales: al no requerir red, el audio del paciente o del cliente nunca sale del dispositivo, lo que simplifica el cumplimiento de normativas de protección de datos.
- Accesibilidad para personas con discapacidad auditiva: integración en apps de conversación en tiempo real que muestran el texto transcrito en pantalla con latencia baja y sin coste de API.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card únicamente aporta métricas de eficiencia y de fidelidad de la conversión:

| Métrica | Valor |
|---|---|
| Tamaño de descarga | 0,92 GB |
| RAM en iOS transcribiendo | 1,0 GB (medido) frente a 1,9 GB de la build FP16 |
| Latencia del encoder | ~43 ms por ventana de 15 s (M3 Max, en caliente) |
| Compilación inicial del Neural Engine | ~24 s (frente a ~14 s de la build INT8) |
| Precisión | declarada equivalente a la build FP16 de referencia |
| Timestamps: palabras desplazadas | 5 de 227 palabras se mueven un frame de 80 ms (INT8) frente a 3 con FP16; ninguna más de un frame |
| Timestamps en iPhone 17 Pro | ~31 ms por ventana de 15 s en caliente, plan de cómputo al 99,9 % en Neural Engine |

## Requisitos de hardware

- Hardware objetivo: chips Apple con Neural Engine (serie A y serie M); la build está pensada para iOS y macOS.
- RAM en dispositivo: 1,0 GB durante la transcripción (medido en iOS); el modelo completo no requiere GPU dedicada.
- Almacenamiento: 0,92 GB para el paquete base; 602 MB adicionales si se incluye el modelo de timestamps INT8.
- GPU recomendadas: no aplica; el despliegue es en Neural Engine. Para el modelo base en formato NeMo fuera de Apple se necesitaría una GPU NVIDIA, pero esos requisitos no están en la información disponible.
- ¿Cabe en GPU de consumo? No aplica a esta build CoreML; está diseñada para el silicio de Apple.
- Opciones de despliegue: CoreML con `MLComputeUnits.cpuAndNeuralEngine`; no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI, que no soportan este formato.
- Latencia y throughput: ~43 ms por ventana de 15 s en encoder (M3 Max en caliente); ~31 ms en iPhone 17 Pro con el modelo de timestamps.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | RAM en iOS | Licencia |
|---|---|---|---|---|---|
| `canary-1b-v2-pal6-coreml` (esta build) | 1B | ventana de 15 s | CoreML, encoder 6 bits | 1,0 GB | CC-BY-4.0 |
| `canary-1b-v2-coreml` (FP16) | 1B | ventana de 15 s | CoreML, FP16 | 1,9 GB | CC-BY-4.0 |
| `canary-1b-v2-int8-coreml` | 1B | ventana de 15 s | CoreML, encoder INT8 | 1,2 GB | CC-BY-4.0 |
| `canary-1b-v2-pal6-int8-coreml` | 1B | ventana de 15 s | CoreML, encoder 6 bits + decoder INT8 | 910 MB | CC-BY-4.0 |
| `canary-180m-flash-coreml` | 180M | ventana de 15 s | CoreML, FP16 | 470 MB | CC-BY-4.0 |

Las cinco builds comparten preprocesador, tokenizer, estructura de paquete y contrato de decodificación; solo cambia el formato de pesos. La build pal6 ofrece el mismo tamaño de decoder que la INT8 (FP16) con un encoder más pequeño, a costa de unos 7 ms más de latencia por ventana y una compilación inicial más lenta. No se dispone de comparación con modelos ASR de otros fabricantes en la información proporcionada.

## Limitaciones y advertencias

- Sesgos: no se documentan sesgos específicos del modelo base ni de la conversión; al ser un modelo entrenado por NVIDIA sobre datos no descritos en la información disponible, pueden persistir sesgos de acento, dialecto y género en la transcripción.
- Alucinación: no se documenta el comportamiento del modelo ante audio ruidoso o silencioso; los modelos ASR pueden generar texto plausible en segmentos sin habla, por lo que conviene aplicar detección de actividad de voz.
- Contexto: la inferencia se realiza por ventanas fijas de 15 s; audios más largos requieren segmentación externa y el estado KV debe gestionarse entre ventanas.
- Idioma: cobertura limitada a 25 idiomas europeos; no se documenta soporte de español de América, árabe, chino ni otras familias lingüísticas.
- Licencia: CC-BY-4.0 permite uso comercial con atribución obligatoria a NVIDIA; es necesario conservar el aviso de licencia y citar el modelo base.
- Producción: el modelo depende del Neural Engine y de CoreML; no es portable a otros aceleradores sin reconversión. La compilación inicial del Neural Engine (~24 s) puede afectar al primer arranque de la app.
- El modelo de timestamps es opcional y añade 602 MB; sin él no hay marcas temporales a nivel de palabra.
- La licencia del modelo base y de esta conversión es la misma; cualquier uso debe respetar los términos de CC-BY-4.0.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/smdesai/canary-1b-v2-pal6-coreml
- Modelo base: https://huggingface.co/nvidia/canary-1b-v2
- Build FP16 de referencia: https://huggingface.co/smdesai/canary-1b-v2-coreml
- Build INT8 de encoder: https://huggingface.co/smdesai/canary-1b-v2-int8-coreml
- Build INT8 completa: https://huggingface.co/smdesai/canary-1b-v2-int8full-coreml
- Build 6 bits + INT8: https://huggingface.co/smdesai/canary-1b-v2-pal6-int8-coreml
- Build Canary 180M Flash: https://huggingface.co/smdesai/canary-180m-flash-coreml
- Licencia CC-BY-4.0: https://creativecommons.org/licenses/by/4.0/legalcode.en

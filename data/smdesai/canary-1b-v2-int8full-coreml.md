# smdesai/canary-1b-v2-int8full-coreml

## Resumen

Canary 1B v2 CoreML INT8 es una conversión a CoreML del modelo de reconocimiento automático de voz y traducción de voz NVIDIA Canary 1B v2, publicada por el usuario smdesai. El objetivo es ejecutar el modelo íntegramente en el Neural Engine de los chips Apple (iOS y macOS), sin conexión a servidores externos, manteniendo una precisión equivalente a la referencia FP16. Se trata de una cuantización INT8 de pesos por canal tanto en el codificador como en el decodificador, lo que reduce el consumo de memoria en RAM a aproximadamente la mitad.

El modelo base, nvidia/canary-1b-v2, es un `EncDecMultiTaskModel` de NeMo con arquitectura FastConformer de 1.000 millones de parámetros, que cubre reconocimiento de voz y traducción de voz en 25 idiomas europeos. Esta conversión conserva el preprocesador, el tokenizador SentencePiece de 16.384 piezas y el contrato de decodificación del modelo original, de modo que puede sustituir a las otras variantes CoreML de la misma familia sin cambios en el código de integración.

Su relevancia actual radica en que permite ASR multilingüe de calidad en dispositivos de consumo: transcribir un archivo de audio de 6 minutos requiere 1,0 GB de RAM en iOS, frente a 1,9 GB de la versión FP16, y el paso del decodificador tarda entre 2,4 y 3,3 ms por token en un M3 Max. Es la opción recomendada por el autor como configuración por defecto para dispositivos con memoria limitada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FastConformer (codificador) + Transformer decoder con KV-cache; modelo base NeMo EncDecMultiTaskModel |
| Parametros totales | 1B (modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | Ventana de audio de 15 s por inferencia; decodificador con LM head de 16.384 vías |
| Tipos de cuantizacion | INT8 por canal en codificador, decodificador y proyección cross-KV |
| Idiomas soportados | 25 idiomas europeos: bg, hr, cs, da, nl, en, et, fi, fr, de, el, hu, it, lv, lt, mt, pl, pt, ro, sk, sl, es, sv, ru, uk |
| Licencia | CC-BY-4.0 (atribución a NVIDIA por el modelo base) |
| Formato de pesos | CoreML (.mlmodelc), paquete con preprocesador, codificador, cross-KV, decodificador y tokenizador SentencePiece |

Detalles adicionales del build: codificador de 32 capas con d=1024 y subsampling 8 (792 MB en disco); decodificador de 8 capas de un solo paso con estado (136 MB) más proyección cross-KV de 8 capas (17 MB); descarga total de 0,95 GB. El modelo de timestamps por palabra es opcional y añade 602 MB adicionales.

## Arquitectura y entrenamiento

El modelo base emplea un codificador FastConformer de 32 capas con dimensión oculta 1024 y factor de subsampling 8, seguido de un decodificador Transformer de 8 capas con atención cruzada sobre las representaciones del codificador. La conversión a CoreML divide el grafo en cuatro módulos: preprocesador mel FP32 (128 bins, 16 kHz mono, ventana de 15 s), codificador INT8, proyección cross-KV que se ejecuta una vez por ventana y decodificador stateful de un solo paso con KV-cache. El decodificador mantiene su estado entre pasos, lo que evita recomputar la atención sobre tokens ya generados.

La cuantización es INT8 por canal en todos los componentes, incluida la proyección cross-KV, y los pesos permanecen residentes en el Neural Engine. El autor indica que la precisión iguala la referencia FP16 y que el paso del decodificador es más rápido que en FP16. No se detallan en la información disponible los datos de entrenamiento del modelo base (número de tokens, composición del corpus, uso de RLHF o DPO); esos datos corresponden a la model card de nvidia/canary-1b-v2, no incluida aquí. Como innovación destacable, el repositorio incluye un modelo auxiliar CTC de 24 capas para timestamps a nivel de palabra con resolución de 80 ms, alineado mediante Viterbi contra la transcripción de Canary.

## Capacidades

- Reconocimiento automático de voz (ASR) en 25 idiomas europeos, incluidos español, inglés, francés, alemán, italiano, portugués, neerlandés, polaco, ruso y ucraniano.
- Traducción automática de voz (speech translation) entre los idiomas soportados, ya que el modelo base es multitarea.
- Procesamiento de audio en ventanas de 15 s con preprocesador mel de 128 bins a 16 kHz mono.
- Timestamps a nivel de palabra opcionales mediante el modelo CTC auxiliar y alineamiento forzado con Viterbi (resolución de 80 ms).
- Ejecución totalmente local en el Neural Engine, sin llamadas de red.
- Decodificación con KV-cache stateful, que acelera la generación token a token.
- No se documentan en la información disponible capacidades de tool calling, agentes, visión ni audio en streaming.

## Casos de uso

- Transcripción de reuniones y notas de voz en apps de iOS y macOS: el modelo procesa ventanas de 15 s de forma local con 1,0 GB de RAM, lo que permite transcribir grabaciones largas por tramos sin enviar audio a la nube y sin degradar la experiencia en dispositivos con 8 GB o menos.
- Subtitulado multilingüe de vídeo: combinando la transcripción con el modelo CTC de timestamps se obtienen marcas de inicio y fin por palabra con resolución de 80 ms, suficientes para generar subtítulos SRT sincronizados en cualquiera de los 25 idiomas.
- Traducción de voz en conversaciones presenciales: al soportar speech translation, puede transcribir y traducir en la misma pasada, por ejemplo de español a inglés, en una app de viaje sin conexión.
- Dictado por voz en editores de texto: el decodificador tarda 2,4–3,3 ms por token en un M3 Max, lo que permite una respuesta casi inmediata mientras el usuario habla, con el modelo residente en el Neural Engine.
- Accesibilidad para personas con discapacidad auditiva: transcripción en tiempo real de conversaciones cara a cara en el dispositivo, sin depender de servicios externos y con soporte para 25 idiomas europeos.
- Procesamiento por lotes de archivos de audio en macOS: al ser un paquete CoreML, puede integrarse en herramientas de línea de comandos o apps nativas que transcriban bibliotecas de podcasts o archivos de archivo histórico con bajo consumo de memoria.
- Aplicaciones de cumplimiento y privacidad: sectores como salud o legal pueden transcribir audio sensible sin que salga del dispositivo, ya que toda la inferencia ocurre en el Neural Engine local.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (WER, BLEU, MMLU, etc.) en la información disponible. El autor sí aporta medidas de rendimiento de la conversión:

| Metrica | Valor |
|---|---|
| RAM en iOS durante transcripción | 1,0 GB (frente a 1,9 GB del build FP16) |
| Tamano de descarga | 0,95 GB (frente a 1,89 GB del build FP16) |
| Paso del decodificador | 2,4–3,3 ms por token (M3 Max) |
| Ventana de 15 s en caliente (encoder con timestamps) | ~31 ms en iPhone 17 Pro (iOS 27.2) |
| Precisión de timestamps INT8 vs PyTorch | 5 de 227 palabras desplazadas una trama de 80 ms; ninguna más de una trama |

## Requisitos de hardware

- VRAM/RAM estimada: 1,0 GB en iOS durante la transcripción; el codificador ocupa unos 0,8 GB residentes y el decodificador unos 134 MB en el Neural Engine.
- GPU/SoC recomendados: chips Apple con Neural Engine, como M3 Max (medido) e iPhone 17 Pro (medido); cualquier Apple silicon reciente con Neural Engine debería poder ejecutarlo.
- Cabe en dispositivos de consumo Apple (iPhone, iPad, Mac con chip M). No está pensado para GPU NVIDIA ni AMD.
- Despliegue: paquete CoreML (.mlmodelc) cargado con CoreML; el autor recomienda `MLComputeUnits.cpuAndNeuralEngine` para mantener el decodificador en el Neural Engine (con `MLComputeUnits.all` el planificador prefiere la GPU para el decodificador INT8).
- Latencia: paso de decodificador de 2,4–3,3 ms por token en M3 Max; ventana de 15 s en unos 31 ms en el codificador del modelo de timestamps en iPhone 17 Pro.
- No compatible con vLLM, llama.cpp, Ollama ni TGI, al ser un formato CoreML específico de Apple.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | RAM en iOS | Descarga | Licencia |
|---|---|---|---|---|---|
| canary-1b-v2-int8full-coreml (este) | 1B | Ventana de 15 s | 1,0 GB | 0,95 GB | CC-BY-4.0 |
| canary-1b-v2-coreml (FP16) | 1B | Ventana de 15 s | 1,9 GB | 1,89 GB | CC-BY-4.0 |
| canary-1b-v2-int8-coreml (INT8 encoder) | 1B | Ventana de 15 s | 1,2 GB | 1,10 GB | CC-BY-4.0 |
| canary-1b-v2-pal6-int8-coreml | 1B | Ventana de 15 s | 910 MB | 0,77 GB | CC-BY-4.0 |
| canary-180m-flash-coreml | 180M | Ventana de 15 s | 470 MB | 0,37 GB | CC-BY-4.0 |

Las cinco variantes comparten preprocesador, tokenizador, estructura de paquete y contrato de decodificación, por lo que son intercambiables en la misma app. La variante de 6 bits con decodificador INT8 es la que menos memoria consume; la variante de 180M es la más ligera en cómputo. No se dispone de datos de benchmarks comparativos de precisión entre estas variantes en la información disponible.

## Limitaciones y advertencias

- Solo funciona en el ecosistema Apple (CoreML y Neural Engine); no es desplegable en GPU NVIDIA, AMD ni en servidores Linux convencionales.
- La ventana de audio es de 15 s por inferencia; audios más largos requieren segmentación y ensamblado externo.
- Los timestamps a nivel de palabra requieren descargar un modelo CTC adicional de 602 MB y ejecutar un alineamiento Viterbi aparte.
- Riesgo de alucinación inherente a los modelos generativos de ASR, especialmente con audio ruidoso o acentos poco representados; no se documentan tasas de error en la información disponible.
- No se detallan sesgos conocidos del modelo base en la información proporcionada; conviene consultar la model card de nvidia/canary-1b-v2.
- La licencia CC-BY-4.0 permite uso comercial con atribución a NVIDIA por el modelo base; es obligatorio conservar la atribución.
- El build con `MLComputeUnits.all` puede colocar el decodificador en la GPU en lugar del Neural Engine; para garantizar la residencia en el Neural Engine hay que excluir la GPU explícitamente.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que carece de validación comunitaria amplia.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/smdesai/canary-1b-v2-int8full-coreml
- Modelo base: https://huggingface.co/nvidia/canary-1b-v2
- Build FP16 de referencia: https://huggingface.co/smdesai/canary-1b-v2-coreml
- Build INT8 solo codificador: https://huggingface.co/smdesai/canary-1b-v2-int8-coreml
- Build 6-bit: https://huggingface.co/smdesai/canary-1b-v2-pal6-coreml
- Build 6-bit + INT8: https://huggingface.co/smdesai/canary-1b-v2-pal6-int8-coreml
- Build 180M Flash: https://huggingface.co/smdesai/canary-180m-flash-coreml
- Licencia CC-BY-4.0: https://creativecommons.org/licenses/by/4.0/legalcode.en

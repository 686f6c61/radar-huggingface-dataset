# quacklater/canto-tts-nano

## Resumen

canto-tts-nano-v1 es un modelo de síntesis de voz (text-to-speech) especializado en cantonés de Hong Kong, desarrollado por el autor independiente typangaa y redistribuido en este repositorio por quacklater como espejo para la aplicación Quack Later. Se trata de un ajuste fino (fine-tune) del modelo base OpenMOSS/MOSS-TTS-Nano, un modelo de aproximadamente 0,1 mil millones de parámetros con backbone GPT-2 y licencia Apache-2.0. El problema que resuelve es concreto: el preentrenamiento del modelo base está centrado en mandarín, por lo que al introducir caracteres Hanzi directamente genera una salida con acento mandarín; este fine-tune consume tokens fonéticos de jyutping (inicial, final y tono) para producir cantonés natural.

La relevancia del modelo radica en su enfoque CPU-first: se distribuye como exportación ONNX y se ejecuta mediante ONNX Runtime sin necesidad de GPU, lo que lo hace adecuado para síntesis de voz en dispositivo (on-device). El paquete incluye los grafos ONNX del transformador TTS (pasos de prefill y decode), los grafos del códec de audio de OpenMOSS sin modificar y una única voz por defecto pregenerada. El repositorio ocupa 0,8 GB.

El modelo solo consume tokens de fonemas; la conversión de texto a jyutping se realiza aguas arriba mediante la herramienta canto-hk-g2p. Soporta cantonés con code-switching natural hacia inglés, pero no conserva capacidad en mandarín por diseño. Se publica bajo licencia Apache-2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer GPT-2 (backbone TTS) con transformador local y global, exportado a ONNX; incluye codec de audio neuronal |
| Parametros totales | ~0,1B (modelo base MOSS-TTS-Nano) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (exportacion ONNX; el repo no documenta variantes cuantizadas) |
| Idiomas soportados | yue (cantonés de Hong Kong) y en (ingles), con code-switching entre ambos |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (grafos prefill/decode del TTS y grafos encode/decode del codec) |

## Arquitectura y entrenamiento

El modelo parte de MOSS-TTS-Nano, un sistema TTS de aproximadamente 0,1B parámetros con backbone GPT-2 que genera tokens de audio a través de un codec neuronal. La exportación a ONNX separa los grafos en pasos de prefill y decode del transformador TTS (con componentes local y global) y los grafos de codificación y decodificación del códec de audio, según describe el archivo `browser_poc_manifest.json` del repositorio. El ajuste fino se realizó sobre este backbone para sustituir la entrada de caracteres Hanzi por tokens de fonemas jyutping (inicial, final y tono), mientras que las palabras en inglés se mantienen como ortografía plana aprovechando el prior multilingüe del modelo base.

Los datos de entrenamiento son de origen privado y no se han publicado por motivos de derechos de autor; solo se liberan los pesos. No se documenta en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. La voz por defecto incluida es la propia salida incondicional del checkpoint (modo continuation), es decir, voz autogenerada y no una grabación de una persona identificable, lo que evita cuestiones de derechos de imagen. El bundle ONNX no permite selección de voz en tiempo de ejecución; la clonación zero-shot del checkpoint subyacente no está expuesta en esta exportación estática.

## Capacidades

- Síntesis de voz en cantonés de Hong Kong a partir de texto, con conversión previa de caracteres a tokens jyutping mediante canto-hk-g2p.
- Code-switching natural cantonés-inglés: las palabras inglesas se procesan como ortografía plana y se pronuncian con el prior multilingüe del modelo base.
- Ejecución en CPU mediante ONNX Runtime, sin requisito de GPU.
- Integración con el SDK de Python canto-tts, que descarga automáticamente el repositorio vía huggingface_hub.
- Uso avanzado sin SDK mediante el manifiesto `browser_poc_manifest.json`, que describe el cableado de las sesiones ONNX Runtime.
- Una única voz por defecto pregenerada e incluida en el bundle.
- No soporta tool calling, function calling, razonamiento multi-paso ni capacidades de agente; es exclusivamente un modelo TTS.
- No conserva capacidad de lectura en mandarín por diseño del fine-tune.

## Casos de uso

- Síntesis de voz en aplicaciones móviles o de escritorio sin GPU: el modelo se ejecuta vía ONNX Runtime en CPU, lo que permite integrar voces en cantonés en apps on-device sin depender de servicios en la nube ni de hardware dedicado.
- Lectura de contenido en cantonés para asistentes y lectores de pantalla: dado que consume tokens jyutping, se puede convertir texto de interfaces, artículos o notificaciones a voz cantonés natural usando canto-hk-g2p como paso previo.
- Locución de contenido con code-switching: frases mixtas como "我哋一齊去 IFC food court 食飯" se sintetizan con pronunciación inglesa natural, útil para pódcasts, vídeos o tutoriales dirigidos a audiencias bilingües de Hong Kong.
- Generación de audiolibros y contenido educativo en cantonés: el pipeline texto a jyutping a audio permite procesar lotes de texto de forma automatizada con el SDK de Python.
- Prototipado de interfaces de voz para productos dirigidos al mercado de Hong Kong: el modelo sirve para validar experiencias de voz en cantonés antes de invertir en soluciones comerciales, con licencia Apache-2.0 permisiva.
- Pruebas de accesibilidad y localización: permite generar avisos y mensajes hablados en cantonés para aplicaciones que necesitan cobertura de esta variante lingüística, que suele estar ausente en los TTS multilingües genéricos.
- Investigación en TTS de lenguas de bajos recursos: el enfoque de alimentar fonemas jyutping en lugar de Hanzi sobre un backbone preentrenado en mandarín es un caso de estudio reproducible para adaptar modelos TTS a variedades lingüísticas con poca representación.

## Benchmarks y rendimiento

Resultados de las puertas de calidad publicadas en la model card (N=5 repeticiones, juez Qwen3-ASR-1.7B):

| Puerta | Conjunto | Resultado | Umbral | Estado |
|---|---|---|---|---|
| CER | golden_prompts (100 frases en cantonés) | 11,82% | < 15% | superado |
| Precisión tonal | mismo conjunto | 84,22% | ≥ 70% | superado |
| CER con code-switching | mismo conjunto | 13,87% | < 15% | superado |
| CER en inglés puro | 20 frases solo en inglés | 9,7% | < 15% | superado |
| CER de clonación de voz (zero-shot) | 6 hablantes × 5 objetivos | 10,2% | ≤ 11% | superado |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible, ya que se trata de un modelo TTS y no de un modelo de lenguaje.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en el modo previsto; el modelo está diseñado para ejecutarse en CPU mediante ONNX Runtime. El repositorio completo ocupa 0,8 GB en disco.
- GPU recomendadas: no se especifican; el modelo no requiere GPU. Cualquier GPU compatible con ONNX Runtime podría usarse opcionalmente, pero no se documentan requisitos ni rendimiento en GPU.
- Compatibilidad con GPU de consumo: no disponible; el caso de uso documentado es CPU-first.
- Opciones de despliegue: ONNX Runtime a través del SDK canto-tts (Python) o cableando directamente las sesiones ONNX Runtime descritas en `browser_poc_manifest.json`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Idiomas | Formato | Licencia | Ejecución |
|---|---|---|---|---|---|
| canto-tts-nano-v1 (este) | ~0,1B | yue, en (code-switching) | ONNX | Apache-2.0 | CPU-first, ONNX Runtime |
| OpenMOSS/MOSS-TTS-Nano (base) | ~0,1B | mandarín (centrado), multilingüe | no disponible en esta ficha | Apache-2.0 | no disponible en esta ficha |
| typangaa/canto-tts-nano (original) | ~0,1B | yue, en | ONNX | Apache-2.0 | CPU-first, ONNX Runtime |

La comparación con otros modelos TTS de cantonés de terceros no está disponible en la información proporcionada. El modelo base MOSS-TTS-Nano es el referente directo: comparte arquitectura y licencia, pero su salida en caracteres chinos produce acento mandarín, que es precisamente la limitación que este fine-tune corrige.

## Limitaciones y advertencias

- Una sola voz por defecto: el bundle ONNX no permite selección de voz ni clonación en tiempo de ejecución; la clonación zero-shot del checkpoint subyacente no está expuesta en esta exportación estática.
- Solo cantonés e inglés con code-switching: la capacidad en mandarín se eliminó intencionalmente, ya que el fine-tune de fonemas sustituye el prior de lectura en mandarín del modelo base.
- Sin control explícito de estilo, emoción o género en inferencia: los campos de control del esquema de entrenamiento están fijados a un valor neutro por defecto en este checkpoint.
- El modelo no realiza conversión de grafemas a fonemas: requiere canto-hk-g2p u otra herramienta aguas arriba para convertir texto a jyutping; introducir Hanzi directamente no es el flujo previsto.
- Los datos de entrenamiento no se publican por derechos de autor, lo que limita la reproducibilidad y la auditoría del ajuste fino.
- Riesgo de alucinación en el sentido de pronunciación incorrecta o prosodia anómala en textos fuera del dominio evaluado; los resultados publicados se basan en 100 frases de referencia y 20 frases en inglés, un conjunto reducido.
- Licencia Apache-2.0 permisiva para uso comercial, heredada de MOSS-TTS-Nano; conviene verificar las condiciones del códec de audio de OpenMOSS incluido en el bundle.
- Este repositorio es un espejo del original typangaa/canto-tts-nano en el commit `fe17418a293d9be85685ddf750b0cfef9c88abb4`; los archivos del modelo no se modificaron, solo se añadió el aviso de espejo.

## Enlaces

- Repositorio del modelo en Hugging Face: https://huggingface.co/quacklater/canto-tts-nano
- Repositorio original: https://huggingface.co/typangaa/canto-tts-nano
- Modelo base en Hugging Face: https://huggingface.co/OpenMOSS/MOSS-TTS-Nano
- Repositorio GitHub de MOSS-TTS: https://github.com/OpenMOSS/MOSS-TTS
- SDK de Python canto-tts: https://github.com/typangaa/canto-tts
- Herramienta de conversión texto a jyutping canto-hk-g2p: https://github.com/typangaa/canto-hk-g2p

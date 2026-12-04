# teamseven/nara-mini-v1

## Resumen

Nara Mini v1 es un modelo de síntesis de voz (text-to-speech) desarrollado por teamseven, construido sobre la arquitectura Kokoro y adaptado para birmano (my) e inglés (en). El modelo incorpora cuatro voces predefinidas (Shoon, Thazin, Ko Banyar y Htet Myat), cada una con su propia red neuronal y un voicepack asociado que aporta el vocabulario y los vectores de estilo. Genera audio mono a 24 kHz y está pensado para inferencia local, incluyendo un empaquetado específico para su uso en la aplicación Nara.

El modelo se distribuye con pesos completos en safetensors y con exportaciones ONNX optimizadas para móvil, que combinan un codificador en precisión completa y un decodificador cuantizado a INT8. Esta doble distribución lo hace adecuado tanto para experimentación en Python como para integración en aplicaciones ligeras con inferencia en CPU.

La relevancia de Nara Mini v1 radica en cubrir el birmano, un idioma con escasa representación en el ecosistema TTS open source, manteniendo licencia Apache 2.0 y permitiendo uso comercial. Las cuatro voces se desarrollaron a partir de voz sintética generada con VoxCPM2, un detalle importante para entender las características y limitaciones del timbre resultante.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Kokoro (basada en StyleTTS2 con encoder BERT, predictor, text encoder y decoder) |
| Parametros totales | no disponible (repo de 2,8 GB con cuatro redes independientes) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (procesa pasajes largos en fragmentos) |
| Tipos de cuantizacion | FP completo en safetensors; ONNX con encoder FP e decoder INT8 selectivo |
| Idiomas soportados | birmano (my), inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, ONNX, paquetes .nara |
| Frecuencia de muestreo | 24 kHz mono |
| Voces predefinidas | 4 (shoon, thazin, ko-banyar, htet-myat) |

## Arquitectura y entrenamiento

Nara Mini v1 sigue la arquitectura Kokoro, un diseño derivado de StyleTTS2 que combina un codificador BERT, un encoder de texto, un predictor de prosodia y un decoder de audio. Cada una de las cuatro voces constituye una red independiente con su propio voicepack, que aporta el vocabulario, los vectores de estilo y los centros de bins de longitud necesarios para la síntesis. Los módulos exportados en safetensors se identifican como `bert`, `bert_encoder`, `predictor`, `text_encoder` y `decoder`.

El autor indica que las cuatro voces se desarrollaron utilizando voz sintética generada con VoxCPM2, y que la versión exacta del checkpoint base de Kokoro no quedó registrada en la documentación de la release. No se especifican en la información disponible el volumen de datos de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO (no aplicables habitualmente en TTS). El procesamiento de texto incluye reglas de pronunciación birmana, un léxico de excepciones, fonemización inglesa mediante Misaki y eSpeak, y normalización de números birmanos a palabras habladas antes de la fonemización.

## Capacidades

- Síntesis de voz en birmano e inglés con cuatro voces predefinidas diferenciadas.
- Salida de audio mono a 24 kHz.
- Normalización de expresiones numéricas según las reglas de lectura del birmano, también en texto mixto.
- Fonemización inglesa integrada mediante Misaki y su dependencia de eSpeak.
- Procesamiento de pasajes largos mediante fragmentación en segmentos más cortos.
- Inferencia local en CPU a través de las exportaciones ONNX.
- Empaquetado para instalación en la aplicación Nara mediante archivos `.nara` con checksums.
- Control del número de hilos de CPU en la inferencia (`--threads`).
- Opción para preservar el texto numérico sin normalizar (`--no-normalize-numbers`).
- No dispone de tool calling, capacidades de agente, visión ni modo de razonamiento; es exclusivamente un modelo TTS.

## Casos de uso

- Lectura de contenido en birmano: el modelo convierte artículos, noticias o documentación a audio con pronunciación ajustada mediante su léxico de excepciones, útil para accesibilidad en un idioma con pocos recursos TTS.
- Aplicaciones móviles de accesibilidad: el paquete ONNX con decoder INT8 y el formato `.nara` permiten integrar la síntesis directamente en apps Android o iOS con inferencia en CPU y sin conexión.
- Asistentes de voz bilingües birmano-inglés: la fonemización inglesa integrada permite alternar entre ambos idiomas en una misma frase, adecuado para interfaces conversacionales locales.
- Audiolibros y contenido educativo: la fragmentación automática de pasajes largos facilita narrar textos extensos por tramos con las cuatro voces disponibles.
- Señalización y anuncios automatizados: la normalización de números birmanos a palabras habladas resulta práctica para locuciones de horarios, precios o números de turno.
- Prototipado de productos de audio: la licencia Apache 2.0 y la disponibilidad de pesos completos en safetensors permiten ajustar, evaluar y redistribuir derivados con fines comerciales.
- Investigación en TTS de bajos recursos: sirve como base para estudiar adaptaciones de Kokoro a idiomas con poca representación y para comparar el impacto de voces sintéticas de partida.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repo ocupa 2,8 GB e incluye cuatro redes independientes, por lo que en FP completo se recomienda al menos 4 GB de memoria si se cargan varias voces simultáneamente.
- GPU recomendadas: no se especifican; el flujo documentado está orientado a CPU mediante ONNX.
- Compatibilidad con GPU de consumo: probable en RTX 3060 o superiores por tamaño, aunque no está documentado por el autor.
- Despliegue: Python 3.10 o superior con `huggingface_hub` y `requirements.txt`, ejecutando `synthesize.py`; exportaciones ONNX para móvil; no se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplicables a TTS).
- Latencia y throughput: no disponibles; el autor indica que el rendimiento depende del hardware, el formato de exportación y la longitud del pasaje.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Nara Mini v1 | no disponible (4 redes) | my, en | Apache 2.0 | safetensors, ONNX | Voces sintéticas vía VoxCPM2; export móvil INT8 |
| Kokoro-82M | 82 M | en y otros | Apache 2.0 | safetensors, ONNX | Modelo base; sin soporte nativo de birmano |
| VoxCPM2 | no disponible | multilingüe | no disponible en la información | no disponible | Usado para generar las voces de Nara Mini v1 |

## Limitaciones y advertencias

- La pronunciación y la prosodia pueden variar según el texto y la mezcla de idiomas; no se garantiza consistencia en frases mixtas complejas.
- La normalización de números sigue reglas birmanas incluso en texto mixto, lo que puede producir lecturas inesperadas en contextos ingleses.
- Las voces se generaron a partir de voz sintética de VoxCPM2, lo que puede introducir artefactos o un timbre menos natural que voces grabadas con hablantes reales.
- El procesamiento de pasajes largos se realiza por fragmentos, con posible pérdida de coherencia prosódica entre segmentos.
- No se documenta el checkpoint base exacto de Kokoro, lo que dificulta la reproducibilidad del entrenamiento.
- El rendimiento depende del hardware y del formato de exportación; el INT8 selectivo del decoder puede degradar la calidad frente a FP completo.
- La redistribución exige conservar los avisos de atribución de Nara Mini v1, Nara contributors y naraaudio.app, además de la licencia Apache 2.0 y el archivo NOTICE.
- Las dependencias Misaki y eSpeak mantienen sus propias licencias, que deben respetarse en producción.
- Riesgo de alucinación no aplica en el sentido de generación de texto; el riesgo equivalente es una pronunciación incorrecta o una prosodia anómala en textos fuera de dominio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/teamseven/nara-mini-v1
- Web de Nara Audio: https://naraaudio.app
- Kokoro (modelo base): https://huggingface.co/hexgrad/Kokoro-82M
- VoxCPM2 (voz sintética para las voces): https://huggingface.co/openbmb/VoxCPM2

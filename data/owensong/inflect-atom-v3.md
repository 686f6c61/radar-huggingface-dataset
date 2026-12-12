# owensong/Inflect-Atom-v3

## Resumen

Inflect Atom v3 es un modelo de síntesis de voz (text-to-speech) en inglés desarrollado por el usuario owensong dentro de la familia Inflect v3, que también incluye las variantes Mini y Micro. Su particularidad es que combina un núcleo de síntesis aprendido de tan solo 157.190 parámetros con generación de forma de onda mediante DSP, en lugar de emplear un vocoder neuronal separado. El paquete de inferencia incluido funciona en CPU y produce audio nativo a 24 kHz en formato WAV mono.

El modelo está orientado a inferencia local: el repositorio contiene el runtime completo de inferencia v3, no solo los pesos. Ofrece seis voces fijas en inglés (Cassidy, Mark, Hope, James, Sophia y una sexta no listada en el extracto disponible) y está publicado bajo licencia Apache 2.0, lo que permite uso comercial sin restricciones adicionales.

Su relevancia radica en la eficiencia extrema: con un núcleo de 157.190 parámetros y un frontend Misaki que añade 1.570.514 parámetros activos, reporta 0,85 % de WER (19/50) en la Open TTS Leaderboard, 3,66 UTMOS22 y 13,17x tiempo real en CPU. Es una alternativa ligera frente a pipelines TTS neuronales convencionales para despliegues con recursos muy limitados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Núcleo de síntesis aprendido (157.190 parámetros) combinado con generación de forma de onda DSP; frontend Misaki |
| Parametros totales | 157.190 (núcleo de síntesis); 1.570.514 adicionales del frontend Misaki |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | `export.pt` (656.498 bytes, 0,66 MB); manifiesto en `manifest.json` |
| Frecuencia de muestreo de salida | 24 kHz, mono, float WAV |
| Voces | Seis presets fijos en inglés |
| Inferencia | Local, runtime de CPU incluido |

## Arquitectura y entrenamiento

Inflect Atom v3 emplea un núcleo de síntesis aprendido de 157.190 parámetros que se combina con generación de forma de onda mediante procesamiento digital de señal (DSP), en lugar de un vocoder neuronal independiente. El texto de entrada pasa por el frontend Misaki, que aporta 1.570.514 parámetros activos adicionales y gestiona la conversión de texto a representaciones fonéticas o lingüísticas antes del núcleo de síntesis. La salida es audio nativo a 24 kHz en formato WAV mono float.

No se dispone de información sobre el volumen de datos de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF, DPO u otras fases de alineación. Tampoco se detallan innovaciones como decodificación especulativa o atención lineal. El autor distingue explícitamente entre el recuento de parámetros del núcleo (157.190) y el total del pipeline, que incluye el frontend, activos de pronunciación, condicionamiento fijo, dependencias y memoria en tiempo de ejecución.

## Capacidades

- Síntesis de voz en inglés a partir de texto, con salida nativa a 24 kHz en WAV mono float.
- Seis voces fijas en inglés: Cassidy, Mark, Hope, James, Sophia y una sexta no identificada en el extracto disponible.
- Inferencia local en CPU con un runtime incluido en el propio repositorio.
- Rendimiento reportado de 13,17x tiempo real en CPU.
- No se documentan capacidades de clonación de voz, control de estilo, emoción, multilingüismo, tool calling ni razonamiento multi-paso.

## Casos de uso

- Lectura de artículos y documentos en aplicaciones de accesibilidad: el modelo convierte texto en inglés en voz sintetizada a 24 kHz con latencia baja en CPU, adecuado para lectores de pantalla que se ejecutan en hardware modesto.
- Asistentes de voz embebidos en dispositivos de bajo consumo: al funcionar en CPU a 13,17x tiempo real, puede integrarse en sistemas sin GPU dedicada, como routers, Raspberry Pi o electrodomésticos conectados.
- Generación de avisos y notificaciones habladas: las seis voces fijas permiten asignar timbres distintos a diferentes tipos de alerta (por ejemplo, Hope para instrucciones y James para advertencias) sin coste de inferencia elevado.
- Prototipado rápido de interfaces conversacionales: el playground y el runtime local permiten probar flujos de voz en inglés antes de invertir en modelos TTS de mayor tamaño.
- Sistemas de megafonía o anuncios automatizados en entornos controlados: la salida WAV mono a 24 kHz es directamente compatible con cadenas de reproducción sencillas.
- Evaluación comparativa de pipelines TTS ligeros: sus métricas publicadas (0,85 % WER, 3,66 UTMOS22) sirven como referencia para investigar la viabilidad de vocoders DSP frente a vocoders neuronales.

## Benchmarks y rendimiento

| Benchmark | Resultado |
|---|---|
| Open TTS Leaderboard (WER) | 0,85 % (19/50) |
| UTMOS22 | 3,66 |
| Velocidad en CPU | 13,17x tiempo real |

No se han publicado en la información disponible resultados de benchmarks adicionales ni comparaciones directas con otros modelos en la model card extractada.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica; el runtime está diseñado para CPU. El fichero de pesos del núcleo ocupa 0,66 MB.
- GPU recomendadas: no disponibles; el modelo no requiere GPU según la información proporcionada.
- Cabe en cualquier hardware consumer, incluidos sistemas sin GPU dedicada, dado el tamaño reducido del núcleo y el frontend.
- Opciones de despliegue: runtime de CPU incluido en el repositorio; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplicables a un modelo TTS de este tipo).
- Latencia y throughput: 13,17x tiempo real en CPU según la model card; no se detallan latencias absolutas por frase.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye comparaciones con otros modelos TTS de la misma categoría ni datos de alternativas como Piper, Kokoro o VITS.

## Limitaciones y advertencias

- Solo soporta inglés; no hay capacidades multilingües documentadas.
- Las voces son seis presets fijos; no se documenta clonación de voz ni control de emoción o estilo.
- El recuento de 157.190 parámetros corresponde solo al núcleo de síntesis, no al pipeline completo; el frontend añade 1.570.514 parámetros activos.
- El fichero de pesos por sí solo no constituye una instalación completa; se requieren activos de pronunciación, condicionamiento fijo y dependencias.
- No se dispone de información sobre sesgos, riesgo de alucinación (aplicable a la fidelidad de la pronunciación) ni robustez ante texto fuera de dominio.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las licencias de las dependencias del runtime y del frontend Misaki.
- El repositorio figura con 0 descargas y 0,0 GB de tamaño reportado, lo que puede indicar que los ficheros no están completamente subidos o que las métricas no reflejan el contenido real.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/owensong/Inflect-Atom-v3
- Playground: https://huggingface.co/spaces/owensong/Inflect-v3
- Repositorio GitHub: https://github.com/owenawsong/Inflect
- Documentación de descargas v3: https://github.com/owenawsong/Inflect/blob/main/docs/v3/downloads.md
- Colección Inflect v3: https://huggingface.co/collections/owensong/inflect-v3
- Discord: https://discord.gg/CVJYedvzvp
- Manifiesto del modelo: https://huggingface.co/owensong/Inflect-Atom-v3/blob/main/manifest.json

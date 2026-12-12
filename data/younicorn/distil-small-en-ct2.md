# Younicorn/distil-small.en-CT2

## Resumen

distil-small.en-CT2 es una conversión a CTranslate2 del modelo de reconocimiento automático del habla distil-whisper/distil-small.en, publicada por el usuario Younicorn. No se trata de un modelo entrenado desde cero, sino de un artefacto de despliegue: empaqueta los pesos del modelo base en dos carpetas (`float16/` e `int8_float16/`) para su uso con la librería CTranslate2, el motor de inferencia que emplea Faster-Whisper. El modelo base pertenece a la familia Distil-Whisper, una destilación de Whisper orientada a transcripción en inglés con menor latencia y menor huella de memoria.

El problema que resuelve es la brecha entre un checkpoint de Hugging Face en formato original y un despliegue eficiente en producción sobre CPU o GPU. CTranslate2 aplica optimizaciones de grafos, fusión de operadores y cuantización en tiempo de carga, de modo que el mismo artefacto puede ejecutarse con distintos tipos de cómputo sin necesidad de reconvertir. El repositorio ocupa 0,5 GB y está pensado para transcripción de audio en inglés.

La relevancia es acotada: el modelo no aporta capacidades nuevas respecto al original, y su interés reside en la facilidad de despliegue y en el ahorro de espacio (174 MB en la variante int8). No hay información publicada sobre idiomas soportados más allá del inglés implícito en el nombre, ni sobre benchmarks propios de esta conversión.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper) destilado; conversión CTranslate2 |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio de Whisper, 30 s por segmento) |
| Tipos de cuantizacion | float16, bfloat16, int8_float16, int8_bfloat16, int8_float32, int8, float32, int16 (Intel CPU); carpeta `int8_float16/` carga los tipos int8 |
| Idiomas soportados | inglés (implícito en el nombre y en el modelo base); no hay lista oficial publicada |
| Licencia | MIT |
| Formato de pesos | CTranslate2 (`float16/`: 337 MB; `int8_float16/`: 174 MB) |

## Arquitectura y entrenamiento

El modelo base, distil-whisper/distil-small.en, es una destilación de Whisper small.en desarrollada por el equipo Distil-Whisper. Emplea la arquitectura estándar de Whisper: un encoder que procesa espectrogramas mel y un decoder autorregresivo que genera tokens de texto, con atención a la señal de audio. La destilación reduce el número de capas del decoder respecto al modelo original, lo que disminuye el coste computacional a cambio de una ligera pérdida de precisión en condiciones acústicas adversas.

Esta publicación concreta no incluye entrenamiento adicional: es una conversión de formato con CTranslate2. La model card indica que se almacenan dos modelos y que el tipo de cómputo se elige en la carga, lo que permite reutilizar los mismos pesos en CPU y CUDA. No hay información disponible sobre el dataset de destilación, el número de tokens de audio empleados ni sobre si hubo ajuste fino posterior en esta conversión.

## Capacidades

- Reconocimiento automático del habla (ASR) en inglés.
- Transcripción de audio con marcas de tiempo por segmento (según el pipeline estándar de Whisper y Faster-Whisper).
- Ejecución en CPU y en GPU CUDA gracias a CTranslate2.
- Selección del tipo de cómputo en tiempo de carga (float16, bfloat16, int8 y variantes, float32, int16 en CPU Intel).
- No dispone de tool calling ni de function calling.
- No es un modelo de agentes ni de razonamiento multi-paso.
- No soporta visión, audio generativo ni otras modalidades más allá de la transcripción.
- Capacidad multilingüe: limitada al inglés por el sufijo `.en` del modelo base.

## Casos de uso

- Transcripción de reuniones y notas de voz en inglés: el modelo convierte audio en texto con bajo coste de memoria (174 MB en int8), adecuado para ejecutarse en portátiles sin GPU dedicada.
- Subtitulado automático de vídeos en inglés: la generación de marcas de tiempo por segmento permite producir ficheros de subtítulos en pipelines de postproducción.
- Dictado por voz en aplicaciones de escritorio: la variante float16 en CPU ofrece latencia contenida para transcripciones de fragmentos cortos.
- Indexación y búsqueda de contenidos de audio: transcripción masiva de archivos de audio para alimentar motores de búsqueda o sistemas de recuperación documental.
- Asistentes de accesibilidad para personas con discapacidad auditiva: conversión en tiempo real de audio a texto en entornos de habla inglesa.
- Preprocesado de datasets de voz: generación de transcripciones automáticas para etiquetar corpus de audio antes de entrenar otros modelos.
- Despliegue en dispositivos de borde: el tamaño reducido de la carpeta int8_float16 permite integrar el modelo en sistemas con recursos limitados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card únicamente documenta tamaños de carpeta (337 MB en float16, 174 MB en int8_float16) y los tipos de cómputo admitidos en la carga; no incluye métricas de WER, latencia ni throughput.

## Requisitos de hardware

- VRAM/RAM estimada: 337 MB para la variante float16 y 174 MB para int8_float16 en disco; en memoria, el consumo es del orden de esas cifras más el overhead de CTranslate2.
- GPU recomendadas: cualquier GPU CUDA compatible con CTranslate2; no se especifican modelos concretos en la documentación.
- Cabe en GPU de consumo: sí, por tamaño, en cualquier GPU con al menos unos pocos cientos de MB libres (por ejemplo, GTX 1050 o superiores).
- Ejecución en CPU: soportada, incluida la ruta int16 en procesadores Intel.
- Opciones de despliegue: CTranslate2 de forma nativa y Faster-Whisper como envoltorio habitual; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no están orientados a ASR.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| Younicorn/distil-small.en-CT2 | no disponible | audio de 30 s por segmento | inglés | MIT | CTranslate2 |
| distil-whisper/distil-small.en (base) | no disponible | audio de 30 s por segmento | inglés | MIT | safetensors / PyTorch |
| whisper-small.en (original) | no disponible | audio de 30 s por segmento | inglés | MIT | safetensors / PyTorch |
| faster-whisper (conversiones CT2 de referencia) | no disponible | audio de 30 s por segmento | varios | MIT | CTranslate2 |

La comparación se limita a aspectos de formato y licencia porque no hay datos de rendimiento publicados para esta conversión. Frente al checkpoint original, la ventaja es el menor tamaño y la selección de cómputo en carga; frente a las conversiones de referencia de Faster-Whisper, no se documentan diferencias técnicas más allá de la organización en dos carpetas.

## Limitaciones y advertencias

- Solo inglés: el sufijo `.en` del modelo base excluye otros idiomas.
- No hay información publicada sobre sesgos; al ser una destilación de Whisper, hereda los sesgos del corpus original, no documentados aquí.
- Riesgo de alucinación en pasajes de audio con ruido, silencios largos o habla no inglesa, comportamiento conocido en la familia Whisper.
- La licencia MIT permite uso comercial, pero conviene verificar las condiciones del modelo base y de los datos de entrenamiento originales.
- El repositorio tiene 0 descargas y 0 likes, sin validación comunitaria ni resultados de evaluación publicados.
- No se especifican requisitos de versión de CTranslate2 ni de Faster-Whisper para cargar los pesos.
- La fecha de creación indicada (2026-12-12) es futura respecto a la información habitual de Hugging Face; conviene verificar la integridad del repositorio antes de usarlo en producción.

## Enlaces

- [Hugging Face: Younicorn/distil-small.en-CT2](https://huggingface.co/Younicorn/distil-small.en-CT2)
- [Modelo base: distil-whisper/distil-small.en](https://huggingface.co/distil-whisper/distil-small.en)
- [Repositorio Distil-Whisper](https://github.com/huggingface/distil-whisper)
- [CTranslate2](https://github.com/OpenNMT/CTranslate2)
- [Faster-Whisper](https://github.com/SYSTRAN/faster-whisper)

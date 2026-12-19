# software-mansion/whisper-small.en-ExecuTorch

## Resumen

`software-mansion/whisper-small.en-ExecuTorch` es la exportación del modelo de reconocimiento automático del habla (ASR) `whisper-small.en` de OpenAI a formato ExecuTorch (`.pte`), publicada por Software Mansion para su uso con la librería React Native ExecuTorch. El objetivo es ejecutar la inferencia íntegramente en el dispositivo (on-device), sin depender de la nube, en aplicaciones móviles y de escritorio.

El repositorio no contiene un modelo nuevo, sino artefactos compilados del modelo original para distintos backends de ejecución: CoreML (fp16), MLX (int8), Vulkan (fp16 e int8) y XNNPACK (fp32 e int8). El modelo base es un transformer encoder-decoder de tipo Whisper, con aproximadamente 244 millones de parámetros y una ventana de audio de 30 segundos, especializado en transcripción de inglés.

Su relevancia actual radica en que facilita el despliegue de ASR en producción móvil con cuantización int8 y backends acelerados por hardware, manteniendo una precisión prácticamente idéntica a fp32 (WER de 2,72 frente a 2,78 en LibriSpeech test-clean según la model card).

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper) |
| Parámetros totales | ~244 millones (modelo base `whisper-small.en`; no indicado explícitamente en la ficha) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | Ventana de audio de 30 segundos (característica de Whisper; no indicado en la ficha) |
| Tipos de cuantización | fp32, fp16, int8 (activaciones dinámicas int8, pesos per-channel int8; embeddings en int8) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | ExecuTorch `.pte` (variantes por backend: coreml, mlx, vulkan, xnnpack) |

## Arquitectura y entrenamiento

El modelo subyacente es `whisper-small.en` de OpenAI, un transformer encoder-decoder entrenado para transcripción de voz en inglés. El encoder procesa espectrogramas mel de 30 segundos y el decoder genera tokens de texto de forma autorregresiva. La ficha no aporta detalles sobre el dataset de entrenamiento, el número de tokens ni si hubo ajuste por RLHF o DPO; esa información corresponde a la model card original de OpenAI, no a esta exportación.

La innovación técnica de esta publicación es la exportación a ExecuTorch con múltiples backends y precisiones. Destaca la variante XNNPACK int8, que usa cuantización 8da8w (activaciones dinámicas int8 y pesos int8 per-channel) y mantiene el embedding de tokens en int8 (`embedding_byte`), además de cuantizar la cabeza de logits. Según la model card, el WER greedy en LibriSpeech test-clean (150 clips) es de 2,78 en fp32 y 2,72 en int8, lo que indica que la cuantización no degrada la precisión en esa prueba.

## Capacidades

- Reconocimiento automático del habla (ASR) en inglés: transcripción de audio a texto.
- Ejecución on-device mediante el runtime ExecuTorch, sin conexión a red.
- Compatibilidad con React Native ExecuTorch para integrarse en aplicaciones móviles.
- Variantes optimizadas para distintos aceleradores: CoreML (Apple), MLX, Vulkan (GPU) y XNNPACK (CPU).
- Cuantización int8 para reducir huella de memoria y tamaño de artefacto.
- No se documentan capacidades de traducción, identificación de idioma, tool calling, agentes, visión ni audio más allá de la transcripción.

## Casos de uso

- Transcripción de notas de voz en apps móviles: el modelo convierte grabaciones de hasta 30 segundos por ventana en texto directamente en el dispositivo, sin enviar audio a servidores, lo que reduce latencia y mejora la privacidad.
- Subtitulado en tiempo real de contenido en inglés: integrado en una app React Native, puede transcribir audio capturado por el micrófono y generar subtítulos locales.
- Dictado por voz en aplicaciones de productividad: el modelo permite introducir texto hablado en editores o formularios sin depender de servicios externos.
- Accesibilidad para personas con discapacidad auditiva: transcripción de conversaciones presenciales en el dispositivo con la variante int8 para minimizar el consumo de memoria.
- Procesamiento de reuniones o entrevistas offline: transcripción por lotes de grabaciones almacenadas localmente en dispositivos con GPU compatible con Vulkan o CoreML.
- Pipelines de búsqueda sobre audio: transcripción previa de archivos de audio para indexar su contenido textual y habilitar búsqueda por palabras clave.
- Aplicaciones en entornos sin conectividad: el despliegue on-device permite transcribir en zonas sin cobertura o con requisitos de confidencialidad estrictos.

## Benchmarks y rendimiento

| Benchmark | Variante | Resultado |
|---|---|---|
| LibriSpeech test-clean (WER greedy, 150 clips) | XNNPACK fp32 | 2,78 |
| LibriSpeech test-clean (WER greedy, 150 clips) | XNNPACK int8 | 2,72 |

No se han publicado más resultados de benchmarks en la información disponible.

## Requisitos de hardware

- Tamaño de los artefactos según variante: XNNPACK int8 283 MB, MLX int8 276 MB, Vulkan int8 371 MB, CoreML fp16 462 MB, Vulkan fp16 881 MB, XNNPACK fp32 1,1 GB.
- VRAM/RAM estimada para inferencia: aproximadamente el tamaño del artefacto más el overhead del runtime; las variantes int8 (276-371 MB) son las más adecuadas para dispositivos con memoria limitada.
- GPU recomendadas: no disponible de forma explícita; las variantes Vulkan y CoreML están pensadas para GPUs móviles y de escritorio compatibles con esos backends.
- Compatibilidad con GPU de consumo: las variantes int8 y fp16 están orientadas a ejecución en dispositivos móviles y GPUs integradas; no se especifican modelos concretos como RTX 4090 o A100.
- Opciones de despliegue: runtime ExecuTorch v1.4.1 (variantes fp16/fp32) y v1.6.0 (variantes int8 XNNPACK y Vulkan); integración mediante React Native ExecuTorch. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada.
- Nota de compatibilidad: ExecuTorch no garantiza compatibilidad hacia delante, por lo que un runtime más antiguo puede fallar al cargar los artefactos.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| whisper-small.en-ExecuTorch (esta ficha) | ~244 M (base) | Audio de 30 s | Inglés | Apache 2.0 | ExecuTorch `.pte` |
| openai/whisper-small.en | ~244 M | Audio de 30 s | Inglés | Apache 2.0 | PyTorch/safetensors |
| whisper-small (multilingüe) | ~244 M | Audio de 30 s | Multilingüe | Apache 2.0 | PyTorch/safetensors |

La diferencia principal frente al modelo original de OpenAI es el formato y la orientación a ejecución on-device con backends acelerados y cuantización int8. No se dispone de datos de benchmarks comparativos con otras alternativas en la información proporcionada.

## Limitaciones y advertencias

- Solo soporta inglés; no transcribe ni traduce otros idiomas.
- Ventana de audio de 30 segundos por segmento, propia de Whisper; audios más largos requieren segmentación.
- Riesgo de alucinación en pasajes con ruido, silencios prolongados o audio de baja calidad, comportamiento conocido de la familia Whisper.
- Sesgos potenciales heredados del entrenamiento del modelo original; no se documentan en esta ficha.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribución y aviso de licencia.
- Los artefactos están atados a versiones concretas de ExecuTorch (v1.4.1 y v1.6.0) sin garantía de compatibilidad hacia delante; es necesario verificar la versión del runtime antes de desplegar.
- El repositorio ocupa 36,5 GB en total, aunque cada variante individual es mucho menor; conviene descargar solo el artefacto necesario.
- No se documentan latencias ni throughput en producción; deben medirse en el dispositivo objetivo.

## Enlaces

- Hugging Face: https://huggingface.co/software-mansion/whisper-small.en-ExecuTorch
- Modelo original: https://huggingface.co/openai/whisper-small.en
- React Native ExecuTorch (npm): https://www.npmjs.com/package/react-native-executorch
- Documentación de descarga de modelos: https://docs.swmansion.com/react-native-executorch/docs/fundamentals/downloading-models
- Nota de compatibilidad de ExecuTorch: https://github.com/pytorch/executorch/blob/main/runtime/COMPATIBILITY.md

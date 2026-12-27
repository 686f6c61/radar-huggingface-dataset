# rawanai966/RMVPE-singing-pitch-PyTorch

## Resumen

RMVPE (Robust Model for Vocal Pitch Estimation) es un estimador de tono fundamental (F0) diseñado específicamente para voz cantada y música polifónica. Lo desarrollan Haojie Wei, Xueke Cao, Tangpeng Dan y Yueguo Chen, y se publicó en Interspeech 2023. El modelo toma como entrada un espectrograma log-mel y produce un mapa de saliencia de 360 bins de altura, del que se deriva el F0. Es el estimador de pitch que utiliza el proyecto RVC (Retrieval-based Voice Conversion) y rinde notablemente mejor que CREPE en voz cantada con vibrato, rangos amplios y ataques con aire.

Este repositorio concreto, publicado por el usuario rawanai966, contiene el checkpoint original en formato de entrenamiento (`rmvpe.pt`), sin modificar, procedente de `lj1995/VoiceConversionWebUI`. No es un paquete listo para inferencia: es un `state_dict` de PyTorch pensado para cargar, inspeccionar y ajustar finamente. Para ejecutar la estimación de pitch en producción, el autor remite a sus repositorios ONNX y Core ML.

La relevancia actual del checkpoint radica en que permite partir de los pesos originales para fine-tuning propio, algo que las conversiones a ONNX o Core ML no facilitan, y en que documenta de forma explícita la procedencia, los hashes y la ambigüedad de licencia entre las fuentes upstream.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | DeepU-Net (E2E(4, 1, (2, 2))) + Conv2d(16,3) + GRU bidireccional (384 -> 256) + Linear(512 -> 360) + sigmoid |
| Parámetros totales | 90.423.165 (90,4 M) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (entrada por tramas de espectrograma log-mel; el ejemplo de la model card usa 320 tramas, salida (1, 320, 360)) |
| Tipos de cuantización | almacenamiento en float16 (741 tensores); se recomienda convertir a float32 para entrenamiento |
| Idiomas soportados | no disponible (modelo de audio, independiente del idioma) |
| Licencia | MIT (Copyright (c) 2023 liujing04, 源文雨, Ftps); el código de los autores es Apache-2.0 |
| Formato de pesos | PyTorch `state_dict` (`rmvpe.pt`, 181.184.272 bytes, SHA-256 `6d62215f4306e3ca278246188607209f09af3dc77ed4232efdd069798c4ec193`) |

## Arquitectura y entrenamiento

El modelo es un `E2E(4, 1, (2, 2))` compuesto por un DeepU-Net (encoder y decoder convolucional) seguido de una convolución `Conv2d(16,3)`, un GRU bidireccional de 384 a 256 unidades, una capa `Linear(512 -> 360)` y una activación sigmoide. La entrada es un espectrograma log-mel y la salida es un mapa de saliencia de 360 bins de altura por trama, del que se extrae el F0. El checkpoint es un `state_dict` plano de 741 tensores, todos en float16, con 90.472.917 valores y 90.423.165 parámetros; no contiene tensores congelados ni derivados, por lo que es entrenable por completo tras convertir a float32.

La información disponible no detalla el volumen de tokens ni la composición exacta del dataset de entrenamiento, ni si se emplearon técnicas de RLHF o DPO (no aplicables a este tipo de modelo). La model card sí indica que la función de pérdida del paper es una pérdida mel multi-escala con objetivo de saliencia, y que el proyecto RVC solo distribuye código de inferencia, no un bucle de entrenamiento, por lo que un fine-tuning requiere implementar el data loader y la pérdida. El modelo base declarado en el repositorio es `lj1995/VoiceConversionWebUI`, del que procede el checkpoint sin modificar.

## Capacidades

- Estimación de pitch fundamental (F0) a partir de espectrogramas log-mel, con salida de saliencia de 360 bins de altura.
- Especializado en voz cantada: vibrato, rangos amplios y ataques con aire, donde supera a CREPE según la model card.
- Estimación de pitch en música polifónica (el paper se centra en *Vocal Pitch Estimation in Polyphonic Music*).
- Integración directa en pipelines de conversión de voz (RVC) como extractor de F0.
- Carga y fine-tuning en PyTorch: el `state_dict` se carga con `strict=True` sin claves faltantes ni inesperadas usando la clase `E2E` de `infer/rmvpe.py` (commit `b3f54df1be1be0411e092e3bf85924a5b0a4527e`).
- No dispone de generación de texto, tool calling, razonamiento ni capacidades de agentes; es un modelo de audio puro.
- No soporta visión, audio a texto ni otras modalidades distintas de la estimación de pitch.

## Casos de uso

- Conversión de voz (voice conversion): extraer el F0 de la fuente para alimentar el pipeline de RVC con un contorno de pitch robusto en voz cantada con vibrato.
- Ajuste fino para voces concretas: cargar `rmvpe.pt`, convertir a float32 y entrenar con una pérdida mel multi-escala sobre un dataset propio de cantantes o estilos específicos.
- Análisis musical y transcripción melódica: obtener el contorno de pitch de grabaciones polifónicas para tareas de seguimiento melódico o evaluación de afinación.
- Corrección de tono en producción musical: usar las saliencias para detectar desviaciones de afinación y guidar procesos de autotune o edición.
- Síntesis y clonación de voz cantada: alimentar modelos TTS/cantados con el F0 extraído para preservar la expresividad.
- Investigación en estimación de pitch: servir como línea base reproducible (los hashes y la revisión de origen están fijados) para comparar nuevas arquitecturas frente a RMVPE.
- Verificación de reproducibilidad: `fetch_rmvpe_weights.sh` descarga el checkpoint desde upstream y comprueba el SHA-256, útil en pipelines de auditoría.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo afirma cualitativamente que RMVPE es «markedly better than CREPE on singing (vibrato, wide range, breathy onsets)», sin cifras.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint ocupa unos 181 MB en float16; en float32 rondaría unos 362 MB solo en pesos. Con estados intermedios del U-Net y del GRU, la inferencia típica se mantiene por debajo de 1-2 GB de VRAM sobre batches pequeños.
- GPU recomendadas: cualquier GPU con al menos ~2 GB de VRAM libre; A100, H100, RTX 4090 o incluso GPUs de gama media son suficientes. La carga también funciona en CPU (`map_location='cpu'` en el ejemplo de la model card).
- Cabe en GPU de consumo: sí, en cualquier modelo reciente tipo RTX 30/40 o inferiores, dado el tamaño reducido del modelo.
- Opciones de despliegue: el checkpoint es PyTorch puro y requiere el código de `infer/rmvpe.py` del proyecto RVC (que importa `tools.cuda_graph`). Para despliegue en producción, la model card recomienda usar las conversiones ONNX (`rawanai966/RMVPE-singing-pitch-ONNX`) o Core ML (iOS/macOS). No se menciona soporte de vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

La información disponible no incluye datos numéricos de otros estimadores, salvo la comparación cualitativa con CREPE. Se resume lo disponible:

| Modelo | Tipo | Parámetros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| RMVPE (este checkpoint) | DeepU-Net + BiGRU | 90,4 M | espectrograma log-mel; 320 tramas en el ejemplo (salida 360 bins) | superior a CREPE en voz cantada según la model card (sin cifras) | MIT (pesos RVC) / Apache-2.0 (código de autores) | Hugging Face (este repo), ONNX y Core ML en repos del mismo autor |
| CREPE | CNN (referencia mencionada) | no disponible | no disponible | inferior a RMVPE en voz cantada según la model card | no disponible | no disponible en la información |

## Limitaciones y advertencias

- El checkpoint es un `state_dict` no autónomo: no se carga sin la clase `E2E` de `infer/rmvpe.py` del proyecto RVC, y ese fichero importa `tools.cuda_graph`, por lo que conviene clonar el repositorio completo en lugar de copiar el archivo aislado.
- Almacenamiento en float16: es necesario convertir a float32 antes de entrenar.
- No hay bucle de entrenamiento incluido; el fine-tuning exige implementar data loader y pérdida (mel multi-escala con objetivo de saliencia, según el paper).
- Ambigüedad de licencia declarada explícitamente: los pesos se distribuyen bajo MIT (repo RVC) y el código de los autores es Apache-2.0. No hay documentación upstream que resuelva cuál gobierna `rmvpe.pt`, por lo que para uso comercial la cuestión queda abierta según la propia model card.
- Sesgos conocidos: no se documentan en la información disponible.
- Riesgo de alucinación: no aplica en el sentido de generación de texto; en estimación de pitch el riesgo es de errores de F0 en señales policromáticas o no vocales, extremo no cuantificado en la información.
- Limitaciones de idioma: no se declaran idiomas; el modelo es independiente del idioma por ser de audio.
- Este repositorio tiene 0 descargas y 0 likes en el momento de la consulta, con una fecha de creación reciente (27 de diciembre de 2026), por lo que su validación comunitaria es baja.
- La model card indica que la verificación de carga se realizó con torch 2.14.1 y el commit indicado del proyecto RVC; cambios posteriores en el código podrían romper la compatibilidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/rawanai966/RMVPE-singing-pitch-PyTorch
- Conversión ONNX: https://huggingface.co/rawanai966/RMVPE-singing-pitch-ONNX
- Repositorio de pesos upstream: https://huggingface.co/lj1995/VoiceConversionWebUI
- Paper (arXiv): https://arxiv.org/abs/2306.15412
- Código del proyecto RVC: https://github.com/RVC-Project/Retrieval-based-Voice-Conversion-WebUI
- Licencia del proyecto RVC: https://github.com/RVC-Project/Retrieval-based-Voice-Conversion-WebUI/blob/main/LICENSE
- Código de los autores: https://github.com/Dream-High/RMVPE
- Licencia Apache-2.0 de los autores: https://github.com/Dream-High/RMVPE/blob/main/LICENSE
- Repositorio Core ML: no disponible (la model card menciona el repositorio pero no enlaza URL)

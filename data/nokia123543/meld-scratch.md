# Nokia123543/meld-scratch

## Resumen

MELD es un modelo generativo de música a partir de texto desarrollado por el usuario Nokia123543 y publicado en Hugging Face. Se trata de un transformer tipo GPT de 16 capas con dimensión oculta de 1024, 16 cabezas de atención y FFN de 4096, con un total de 208,72 millones de parámetros únicos (213,24 M contando el peso compartido de embeddings). El vocabulario es de 4416 tokens y el contexto de 2657 posiciones. El repositorio pesa 24,4 GB e incluye pesos de inferencia en fp16, un checkpoint de entrenamiento y los códigos precalculados del dataset.

El modelo predice tokens de audio sobre un códec DAC de 24 kHz, concretamente las cuatro primeras libros de cuantización de los 32 que tiene el códec. Esto limita severamente la calidad del audio generado, que según el propio autor se caracteriza por un espectro dominado por bajas frecuencias (92,4 % de la energía por debajo de 500 Hz), ausencia de medios y agudos, y artefactos como clics, pumping y huecos. La model card es en realidad un documento de depuración que analiza estos problemas y propone soluciones de muestreo, post-procesado y reentrenamiento.

El modelo no tiene pipeline declarado, ni licencia, ni idiomas especificados, ni descargas ni likes. Es un proyecto experimental en fase temprana, útil sobre todo como caso de estudio de los problemas típicos de los modelos text-to-music con códecs de audio de múltiples libros.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer GPT decoder-only (pre-LN, GELU, embeddings posicionales aprendidos, embeddings atados) |
| Parámetros totales | 208,72 M únicos (213,24 M con embedding atado) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | 2657 tokens |
| Tipos de cuantización | fp16 (pesos publicados); no se documentan otras |
| Idiomas soportados | No disponible (el prompt de texto se codifica en bytes latin-1) |
| Licencia | No disponible |
| Formato de pesos | PyTorch (`meld_fp16.pt` fp16, `ckpt.pt` checkpoint de entrenamiento) |

## Arquitectura y entrenamiento

La arquitectura es un GPT estándar de 16 capas con d=1024, 16 cabezas de 64 dimensiones, FFN de 4096, normalización pre-LN con bias en LayerNorm, proyecciones qkv y salida sin bias, activación GELU, embeddings posicionales aprendidos y embeddings de tokens atados con la cabeza de salida. El vocabulario se descompone en 256 tokens de bytes de texto (latin-1), 4096 tokens de códec (4 libros × 1024) y 64 tokens especiales, con PAD = 4353. El prompt de texto se alinea a la derecha en 256 posiciones y se concatena con los tokens de audio en orden estricto de libros (b0 b1 b2 b3 b0 b1 b2 b3...).

El entrenamiento se realizó con AdamW fused, learning rate 1,5e-5, betas (0,9, 0,95), weight decay desacoplado de 0,1 y GradScaler de 262144 con intervalo de crecimiento 2000, lo que indica entrenamiento en fp16 sobre GPU T4 o P100. Se completaron 4943 pasos en 4,00 horas, a unos 0,34 s por paso. El dataset contiene 5307 pistas con un máximo de 18 000 fotogramas (81,48 millones de fotogramas en total), codificadas con DAC a 24 kHz con 320 muestras por fotograma, es decir, 75 fotogramas por segundo, lo que fija el máximo en 4:00 minutos por pista. Cada ventana de entrenamiento combina 256 tokens de prompt y 2400 tokens de audio (600 fotogramas), con recorte solapado al 50 % para pistas largas. No se documenta el uso de RLHF, DPO ni datos de preferencias.

## Capacidades

- Generación de audio musical a partir de descripciones de texto codificadas en bytes.
- Predicción de tokens de códec limitada a las cuatro primeras libros de cuantización del DAC de 24 kHz (de un total de 32).
- Generación de pistas de hasta 4:00 minutos por ventana de contexto, con gestión de ventanas solapadas.
- Muestreo con temperatura, top-k, top-p y penalización de repetición configurables.
- Mecanismo de enmascaramiento de tokens por libro (`forbidden_by_codebook`) para forzar la estructura b0 b1 b2 b3 y evitar que el modelo emita tokens de texto o especiales.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingües.
- No se documentan capacidades de visión ni de audio de entrada (solo texto a audio).

## Casos de uso

- Investigación sobre modelos text-to-music con códecs de múltiples libros: el repositorio sirve como caso de estudio reproducible de los artefactos típicos (pumping, clics, huecos) y de cómo diagnosticarlos con métricas espectrales y de autocorrelación.
- Experimentación con estrategias de muestreo restringido: el mecanismo `forbidden_by_codebook` permite probar cómo el enmascaramiento por libro afecta a la coherencia del audio generado, útil en trabajos sobre decodificación estructurada.
- Reentrenamiento en entornos gratuitos: el script `train_kaggle.py` está pensado para ejecutarse en Kaggle con datos libres, lo que lo hace útil para docencia o prototipado de bajo presupuesto.
- Generación de bocetos musicales de baja fidelidad: pese a las limitaciones, puede producir oberturas o drones graves que sirvan como referencia inicial en un flujo de producción, siempre con post-procesado.
- Estudio de post-procesado de audio: el módulo `audio_fix.py` (declick, corrección de DC, limitador, relleno de huecos) es reutilizable en pipelines de limpieza de audio generado por otros modelos.
- Análisis de la relación entre número de libros de códec y calidad percibida: el modelo permite comparar la fidelidad de 4 libros frente a los 32 del DAC completo, como base para decidir cuántos libros predecir en futuros desarrollos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card incluye métricas de diagnóstico del audio generado (pico 0,900, RMS 0,137, DC 2,7e-4, 3267 saltos mayores de 0,15 por muestra, 92,4 % de energía por debajo de 500 Hz, centroide espectral de 363 Hz, 0,52 % de energía por encima de 8 kHz), pero no comparaciones con otros modelos en MMLU, HumanEval, GSM8K ni métricas de audio estándar como FAD o CLAP.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos fp16 ocupan unos 426 MB, por lo que la inferencia cabe holgadamente en cualquier GPU consumer con 4 GB o más.
- GPU recomendadas: cualquier GPU con soporte fp16; el entrenamiento se realizó en T4 o P100, por lo que estas son suficientes para reentrenar.
- Cabe en GPU consumer: sí, en GTX 1650, RTX 3050, RTX 4060 y superiores.
- Opciones de despliegue: el repositorio proporciona `model.py` y `tokenizer.py` para carga directa en PyTorch; no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; el único dato es el tiempo de entrenamiento (0,34 s por paso), no de inferencia.
- Almacenamiento: el repositorio completo ocupa 24,4 GB, aunque para inferencia solo se necesita `meld_fp16.pt` (426 MB) más el códec DAC.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye comparaciones con otros modelos text-to-music como MusicGen, AudioLDM, Stable Audio o Riffusion, ni datos de rendimiento que permitan establecer una comparación rigurosa.

## Limitaciones y advertencias

- Calidad de audio muy limitada: el modelo predice solo 4 de los 32 libros del códec DAC, lo que equivale a unos 3 kbit/s frente a los 24 kbit/s del códec completo; el resultado es una envolvente tímbrica gruesa sin medios ni agudos.
- Artefactos documentados por el propio autor: clics por saltos de muestra (3267 saltos mayores de 0,15), pumping con variaciones de nivel de hasta 22,2 dB en 10 ms, huecos de 1 a 5 fotogramas y deriva de continua.
- Riesgo de que el modelo emita tokens de texto o especiales si no se aplica el enmascaramiento `forbidden_by_codebook`; esto produce audio corrupto o comportamiento textual.
- Confusión entre libros de cuantización si no se restringe el muestreo, lo que genera ruido metálico.
- Longitud máxima de generación de 4:00 minutos por ventana; los cortes entre ventanas producen clics si no se aplica crossfade.
- Licencia no especificada: no se puede asumir uso comercial sin consultar al autor.
- Idiomas no declarados: el prompt se codifica en bytes latin-1, lo que limita la cobertura a caracteres de ese rango.
- Sin datos de sesgos, alucinación o evaluación de seguridad; al ser un modelo de audio, el riesgo principal es la generación de contenido no fiable más que la desinformación textual.
- Proyecto con 0 descargas y 0 likes: no hay evidencia de validación por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Nokia123543/meld-scratch

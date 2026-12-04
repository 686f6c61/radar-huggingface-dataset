# rostrumstudios/bandit-v2

## Resumen

Bandit v2 es un modelo de separación de fuentes de audio cinematográfico desarrollado por Karn N. Watcharasupat, Chih-Wei Wu e Iroro Orife. Su función es dividir una banda sonora en tres componentes: diálogo, música y efectos, operando a 48 kHz. Este repositorio concreto no contiene el modelo completo, sino una exportación a ONNX de la cabeza de voz (diálogo) realizada por Rostrum Studios a partir del checkpoint "multi" publicado por los autores.

El archivo resultante, `bandit_v2_speech.onnx` (80,8 MB), incluye el band split de 64 bandas musicales, 16 capas GRU bidireccionales y la cabeza de máscara de voz. El par STFT queda fuera del grafo porque ONNX no dispone de STFT inversa. Está pensado exclusivamente para análisis: extraer la voz de una mezcla sin generar audio nuevo.

Es relevante porque ofrece una alternativa ligera y portable (ONNX, opset 17, cualquier batch y longitud) para tareas de aislamiento de diálogo en producción, con licencia CC BY-SA 4.0 que permite uso comercial y derivados siempre que se comparta igual. Rostrum lo usa en sus aplicaciones Sound y Compose en el modo Quality › Best.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Band split (64 bandas) + 16 capas GRU bidireccionales + cabeza de máscara de voz |
| Parametros totales | no disponible (pesos fp32 del checkpoint completo: 252 MB; export de voz: 80,8 MB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (audio; procesa ventanas de 8 s con paso de 1 s) |
| Tipos de cuantizacion | no disponible (export en fp32) |
| Idiomas soportados | no disponible (el dataset DnR v3 es multilingüe, pero no se detallan idiomas) |
| Licencia | CC BY-SA 4.0 (pesos); código Apache-2.0 |
| Formato de pesos | ONNX (opset 17); original en PyTorch (.ckpt) |

## Arquitectura y entrenamiento

El modelo original Bandit v2 es un separador de fuentes de audio cinematográfico que trabaja sobre espectrogramas. La arquitectura combina un band split en 64 bandas musicales, 16 capas GRU bidireccionales y cabezas de máscara independientes para diálogo, música y efectos. La exportación de Rostrum conserva únicamente la cabeza de voz (speech mask head); las cabezas de música y efectos se omiten. Los tensores complejos se representan como pares real/imaginario y la STFT se mantiene fuera del grafo.

El entrenamiento se realizó sobre DnR v3 (Divide and Remaster v3), un dataset cinematográfico multilingüe construido a partir de fuentes que permiten uso comercial y derivado. No se especifican en la información disponible el número de tokens ni detalles de RLHF/DPO (no aplica a este tipo de modelo). La verificación de la exportación frente al handler PyTorch original (trozos de 8 s cada 1 s) reporta una diferencia máxima de 7,7e-6 y el mismo SDR de 20,2 dB sobre el material de prueba de Rostrum.

## Capacidades

- Separación de fuentes de audio cinematográfico: extrae la voz (diálogo) de una mezcla que contiene música y efectos.
- Procesamiento a 48 kHz con ventanas de 8 s y paso de 1 s.
- Entrada: espectrograma de un canal (frames × 1025 bins × real/imaginario); salida: espectrograma enmascarado de voz.
- Soporta cualquier tamaño de batch y longitud de secuencia (según la model card).
- Solo análisis: no genera voz, música ni efectos nuevos.
- No soporta tool calling, agentes, texto ni visión.
- Capacidades multilingües: el dataset de entrenamiento es multilingüe, pero no se detallan idiomas concretos.

## Casos de uso

- Aislamiento de diálogo en postproducción audiovisual: extraer la voz limpia de una mezcla para doblaje, subtitulado o reedición, aprovechando la separación a 48 kHz y la ventana de 8 s.
- Limpieza de voz en podcast y grabaciones con música de fondo: aplicar el modelo para obtener la pista de diálogo y procesarla después con herramientas de restauración.
- Transcripción asistida: separar la voz antes de pasar el audio a un ASR, reduciendo el impacto de la música y los efectos en la precisión.
- Análisis forense de audio: aislar diálogo en grabaciones con música o ruido para su inspección, dado que el modelo no genera contenido nuevo.
- Integración en aplicaciones de edición (como Sound y Compose de Rostrum): usar el ONNX en modo Quality › Best para aislar voz bajo demanda.
- Pipelines de accesibilidad: generar pistas de diálogo aisladas para audiodescripción o subtitulado automático en producciones cinematográficas.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| SDR (material de prueba de Rostrum) | 20,2 dB |
| Diferencia máxima vs. PyTorch original | 7,7e-6 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la información disponible; no aplican a este tipo de modelo.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precisión; el archivo ONNX ocupa 80,8 MB, por lo que cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con soporte ONNX Runtime (RTX 4090, RTX 3060, A100, H100); el modelo es ligero.
- Cabe en GPU consumer: sí, en cualquier GPU moderna con al menos 1-2 GB de VRAM libre.
- Opciones de despliegue: ONNX Runtime, integración en aplicaciones propias; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplican a audio).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Bandit v2 (speech head, ONNX) | no disponible (80,8 MB) | audio, ventanas 8 s | SDR 20,2 dB | CC BY-SA 4.0 | Hugging Face |
| Bandit v2 (completo, PyTorch) | no disponible (252 MB fp32) | audio | no disponible | CC BY-SA 4.0 | Zenodo |
| Alternativas (p. ej. Demucs, Spleeter) | no disponible | audio | no disponible | varía | no disponible |

No se dispone de datos comparativos suficientes en la información proporcionada para establecer una comparativa rigurosa con alternativas.

## Limitaciones y advertencias

- Solo incluye la cabeza de voz; no separa música ni efectos (esas cabezas se omitieron en la exportación).
- No genera audio nuevo: únicamente separa lo que ya está en la grabación.
- No se detallan sesgos conocidos ni riesgos de alucinación (no aplica generación de contenido).
- Idiomas soportados no especificados, aunque el dataset de entrenamiento es multilingüe.
- Licencia CC BY-SA 4.0: permite uso comercial y derivados, pero obliga a compartir las adaptaciones bajo la misma licencia y a dar crédito a los autores.
- Los autores piden (no como término de licencia) que los usuarios comerciales consideren contribuciones voluntarias a organizaciones sin ánimo de lucro musicales.
- Requiere gestionar la STFT fuera del grafo ONNX (no incluye STFT inversa).
- Verificar el SHA-256 del archivo antes de usarlo en producción, tal como hace Rostrum.

## Enlaces

- Hugging Face: https://huggingface.co/rostrumstudios/bandit-v2
- Código (Apache-2.0): https://github.com/kwatcharasupat/bandit-v2
- Pesos originales (Zenodo): https://zenodo.org/records/12701995
- Paper: https://arxiv.org/abs/2407.07275
- Organización Rostrum: https://huggingface.co/rostrumstudios

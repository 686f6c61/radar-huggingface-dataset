# yzk9/whisper-large-v2-translate-zh-v0.2-st-ggml

## Resumen

whisper-large-v2-translate-zh-v0.2-st-ggml es una conversión al formato GGML para whisper.cpp del modelo chickenrice0721/whisper-large-v2-translate-zh-v0.2-st, un ajuste fino de Whisper large-v2 especializado en traducción directa de audio en japonés a subtítulos en chino. Lo publica el usuario yzk9 como artefacto de despliegue para Yogurt, una aplicación Android de reproducción de vídeo con subtitulado offline. El repositorio no contiene pesos en formato original (safetensors/PyTorch) sino únicamente un binario cuantizado Q4_0 de 847,8 MiB, pensado para ejecutarse en dispositivos móviles sin conexión.

El modelo hereda la arquitectura encoder-decoder transformer de Whisper large-v2 (aproximadamente 1.550 millones de parámetros en su forma original), pero el ajuste fino restringe su comportamiento a un par de idiomas concreto: entrada de audio en japonés y salida de texto en chino, con la tarea de traducción integrada en lugar de transcripción literal. Es relevante para desarrolladores que necesiten subtitulado japonés-chino en local, sin dependencias de nube ni APIs externas, y con un consumo de almacenamiento inferior a 1 GB.

La ficha se basa exclusivamente en la información de la model card y los metadatos de Hugging Face; no se dispone de detalles sobre el dataset de ajuste fino, hiperparámetros ni evaluaciones cuantitativas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper large-v2) |
| Parametros totales | no disponible en la model card (el modelo base Whisper large-v2 tiene ~1.550 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (Whisper large-v2 usa ventanas de audio de 30 s) |
| Tipos de cuantizacion | Q4_0 (GGML) |
| Idiomas soportados | ja (entrada de audio), zh (salida de texto) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGML (.bin) para whisper.cpp; no se incluyen safetensors |

## Arquitectura y entrenamiento

El modelo subyacente es un ajuste fino de Whisper large-v2, la arquitectura encoder-decoder transformer de OpenAI diseñada para reconocimiento automático de voz. Whisper procesa audio en ventanas de 30 segundos convertidas a espectrogramas log-Mel y genera tokens de texto de forma autorregresiva. El ajuste fino por parte de chickenrice0721 especializa el modelo en la tarea de traducción japonés→chino con marcas de tiempo (el sufijo "st" sugiere salida con timestamps).

Este repositorio concreto no aporta información sobre el proceso de entrenamiento: no se detallan el número de tokens de audio, la composición del dataset, ni si se aplicaron técnicas de RLHF, DPO o destilación. Tampoco se documenta ninguna innovación arquitectónica adicional; la única transformación respecto al modelo base es la conversión a GGML y la cuantización a Q4_0 para su uso con whisper.cpp.

## Capacidades

- Traducción automática de voz: convierte audio en japonés directamente a texto en chino, sin pasar por una transcripción intermedia en japonés.
- Generación de subtítulos con marcas de tiempo (según el sufijo "st" del nombre del modelo).
- Ejecución totalmente offline mediante whisper.cpp, sin dependencia de servicios en la nube.
- Inferencia en dispositivos móviles Android a través de la aplicación Yogurt.
- Verificación de integridad del archivo mediante lista de comprobación SHA-256 incluida en el repositorio.
- No se documentan capacidades de tool calling, agentes, visión, audio de salida ni modo de razonamiento extendido.

## Casos de uso

- Subtitulado offline de contenido audiovisual japonés: la aplicación Yogurt carga el binario Q4_0 y genera subtítulos en chino durante la reproducción, sin conexión a internet, gracias al tamaño reducido del archivo (847,8 MiB).
- Traducción de pódcasts y conferencias en japonés: el modelo puede procesar el audio y emitir la traducción al chino con marcas de tiempo para su publicación como transcripción bilingüe.
- Archivado y accesibilidad de vídeo: generación de pistas de subtítulos en chino para bibliotecas de vídeo en japonés, integrable en pipelines de procesamiento por lotes con whisper.cpp.
- Investigación en traducción de voz de bajo recurso: sirve como punto de partida para estudiar el comportamiento de Whisper en el par japonés-chino y comparar con ajustes finos alternativos.
- Prototipado en dispositivos con recursos limitados: al ser un binario cuantizado Q4_0, permite validar flujos de ASR-traducción en hardware de gama baja antes de escalar a infraestructura mayor.
- Aplicaciones de aprendizaje de idiomas: un estudiante de chino puede consumir material audiovisual japonés con subtítulos generados localmente, sin enviar datos a terceros.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye métricas de BLEU, WER, COMET ni comparaciones cuantitativas con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el binario Q4_0 ocupa 847,8 MiB, por lo que la huella de memoria es del orden de 1 GB o inferior en ejecución con whisper.cpp.
- GPU recomendadas: no documentadas; whisper.cpp puede ejecutarse en CPU, lo que sugiere que el caso de uso previsto es móvil/CPU más que GPU dedicada.
- Cabe en GPU de consumo: sí, por tamaño; cualquier GPU con al menos 1-2 GB de memoria libre debería poder alojarlo, aunque no se han publicado pruebas.
- Opciones de despliegue: whisper.cpp (formato nativo GGML), aplicación Yogurt en Android. No se mencionan vLLM, TGI, llama.cpp ni Ollama (estos últimos no soportan arquitectura Whisper de forma estándar).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto audio | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| yzk9/whisper-large-v2-translate-zh-v0.2-st-ggml | ~1.550 M (base) | ventanas de 30 s | ja→zh | Apache-2.0 | GGML Q4_0 |
| chickenrice0721/whisper-large-v2-translate-zh-v0.2-st | ~1.550 M (base) | ventanas de 30 s | ja→zh | Apache-2.0 | safetensors (original) |
| yzk9/whisper-ja-760M-ggml | ~760 M | ventanas de 30 s | ja | no indicada en esta ficha | GGML |
| yzk9/whisper-ja-51M-ggml | ~51 M | ventanas de 30 s | ja | no indicada en esta ficha | GGML |

La comparativa se limita a los modelos enlazados en la propia model card; no se dispone de datos de rendimiento para establecer diferencias cuantitativas.

## Limitaciones y advertencias

- El repositorio solo contiene el binario cuantizado Q4_0; no se ofrecen pesos en precisión completa ni otras cuantizaciones, lo que limita la evaluación de la pérdida de calidad por cuantización.
- El ajuste fino restringe el modelo a japonés→chino; no se garantiza un comportamiento correcto en otros pares de idiomas.
- No hay información sobre el dataset de entrenamiento, por lo que se desconocen sesgos específicos introducidos durante el ajuste fino.
- Riesgo de alucinación inherente a los modelos Whisper, especialmente en segmentos de audio con ruido, silencios largos o habla solapada.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en producción ni validación comunitaria.
- Aunque la licencia es Apache-2.0, el modelo base original de OpenAI Whisper se distribuye bajo licencia MIT, que se incluye en el repositorio; conviene revisar ambas antes de un uso comercial.
- La fecha de creación del repositorio (2026-12-04) y la ausencia de documentación técnica adicional impiden verificar la reproducibilidad del proceso de conversión y cuantización.
- No se documentan limitaciones de longitud de contexto más allá de las ventanas de 30 segundos propias de Whisper.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/yzk9/whisper-large-v2-translate-zh-v0.2-st-ggml
- Modelo base: https://huggingface.co/chickenrice0721/whisper-large-v2-translate-zh-v0.2-st
- Descarga directa del binario Q4_0: https://huggingface.co/yzk9/whisper-large-v2-translate-zh-v0.2-st-ggml/resolve/main/whisper-large-v2-translate-zh-v0.2-st-q4_0.bin
- Lista de comprobación SHA-256: https://huggingface.co/yzk9/whisper-large-v2-translate-zh-v0.2-st-ggml/blob/main/SHA256SUMS
- whisper.cpp (repositorio del runtime): https://github.com/ggerganov/whisper.cpp
- Otros modelos del mismo autor: https://huggingface.co/yzk9/whisper-ja-51M-ggml y https://huggingface.co/yzk9/whisper-ja-760M-ggml

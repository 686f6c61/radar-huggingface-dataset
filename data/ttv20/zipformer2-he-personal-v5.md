# ttv20/zipformer2-he-personal-v5

## Resumen

Zipformer2 66M v5 es un modelo de reconocimiento automático del habla (ASR) para hebreo e inglés, desarrollado por el usuario ttv20 como adaptación personal del modelo base `ivrit-ai/zipformer2-66m-streaming-he`. Está pensado para dictado y transcripción local en entornos de sherpa-onnx, con exportaciones INT8 que permiten ejecución en CPU y dispositivos de recursos limitados. La arquitectura es Zipformer2 (un transformer de tipo streaming con atención lineal y decodificación por bloques), con aproximadamente 66 millones de parámetros.

El modelo resuelve el problema de transcribir audio hebreo, especialmente mensajes de voz y dictado que mezclan hebreo e inglés, con un enfoque en precisión sobre hablantes concretos mediante ajuste fino supervisado. Es relevante porque demuestra un flujo de adaptación personal reproducible con datos privados y evaluación detallada, y porque ofrece variantes offline y streaming dentro de un mismo repositorio.

La adaptación se realizó en dos etapas: primero un ajuste multi-hablante con perturbación de velocidad y entrenamiento por chunks dinámicos, y después un ajuste sobre 12.120 clips personales. Las exportaciones recomendadas usan promediado de checkpoints y cuantización INT8, con nombres que indican el porcentaje de pesos adaptados mezclados con el modelo original (wise85, wise90).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Zipformer2 (transformer streaming con atención lineal) |
| Parametros totales | Aproximadamente 66 millones (según el nombre del modelo base) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo streaming por chunks; ventana de contexto izquierdo de 256 en entrenamiento) |
| Tipos de cuantizacion | INT8 |
| Idiomas soportados | Hebreo (he), inglés (en) |
| Licencia | CC BY 4.0 |
| Formato de pesos | ONNX (exportaciones sherpa-onnx INT8) |

## Arquitectura y entrenamiento

El modelo se basa en Zipformer2, una arquitectura de transformer optimizada para ASR en streaming que emplea atención lineal y procesamiento por bloques con contexto limitado, lo que reduce el coste computacional frente a transformers estándar. El modelo base `ivrit-ai/zipformer2-66m-streaming-he` fue adaptado en dos etapas: la etapa 1 consistió en seis épocas de adaptación multi-hablante con perturbación de velocidad y entrenamiento con chunks dinámicos (64 con 256 de contexto izquierdo, o contexto completo); la etapa 2 añadió dos épocas sobre un subconjunto personal de 12.120 clips.

El corpus privado de entrenamiento contiene 17.168 clips (81,43 horas): aproximadamente 37,35 horas en hebreo, 37,37 horas alternando hebreo e inglés y 6,71 horas en inglés, procedentes de mensajes de voz, llamadas telefónicas y dictado en escritorio y móvil. Las exportaciones incluidas usan promediado de checkpoints y cuantización INT8. Los sufijos wise85 y wise90 indican que se mezclan un 85 % o un 90 % de pesos adaptados con el modelo original; la variante blend50 interpola las dos etapas de entrenamiento, y delta46 usa los checkpoints de las épocas 4 y 6 de la etapa 1. Todas las exportaciones recomendadas provienen de la etapa 1.

## Capacidades

- Reconocimiento automático del habla en hebreo e inglés, incluyendo audio mixto hebreo-inglés.
- Decodificación offline sobre grabaciones completas y decodificación streaming con bloques de 100 ms.
- Soporte de audio mono a 16 kHz en formato WAV o FLAC.
- Búsqueda por haz modificada con cuatro rutas activas.
- Ejecución local mediante sherpa-onnx con pesos ONNX cuantizados en INT8.
- No se mencionan capacidades de visión, audio generativo, tool calling ni razonamiento multi-paso; el modelo es exclusivamente ASR.

## Casos de uso

- Dictado personal en escritorio y móvil: el modelo transcribe grabaciones cortas de un usuario concreto con las variantes offline, aprovechando el ajuste fino sobre 12.120 clips personales para reducir errores en vocabulario y acento del hablante.
- Transcripción de mensajes de voz en aplicaciones de mensajería: las variantes streaming (`s1-wise85-c64`) permiten transcripción incremental de audio entrante con bloques de 100 ms, adecuada para mostrar texto mientras se reproduce el mensaje.
- Atención al cliente en hebreo: la ventana de contexto y el soporte de audio mixto hebreo-inglés permiten transcribir conversaciones telefónicas o mensajes donde el cliente alterna idiomas.
- Subtitulado y actas de reuniones: la decodificación offline con `s1-wise90-offline` procesa grabaciones completas y se puede integrar en pipelines de post-procesado para generar transcripciones de llamadas o reuniones.
- Ejecución en dispositivos sin GPU: al ser un modelo de 66 millones de parámetros en INT8 con sherpa-onnx, puede desplegarse en CPU en portátiles o servidores modestos para transcripción local sin enviar audio a la nube.
- Evaluación de calidad de ASR en hebreo: el repositorio incluye scripts y métricas detalladas (WER y cambios de significado estimados) que sirven como referencia para comparar otros modelos en hebreo.
- Integración en aplicaciones de accesibilidad: transcripción en tiempo real de dictado para usuarios con dificultades de escritura, con procesamiento local que preserva la privacidad del audio.

## Benchmarks y rendimiento

El autor publica estimaciones de cambios de significado y tasas de error de palabras (WER) sobre conjuntos privados. Los porcentajes de "meaning" cuentan ediciones de palabras que se consideran cambios de contenido; "minor" cubre errores recuperables de reconocimiento o gramática.

| Modelo | 300 meaning | 300 minor | 794 meaning | 794 minor | 223 meaning |
|---|---:|---:|---:|---:|---:|
| s1-wise90-offline | 9,11 % | 3,04 % | 5,78 % | 1,38 % | 5,78 % |
| s1-wise85-offline | 9,25 % | 2,94 % | 5,78 % | 1,37 % | 5,82 % |
| s1-wise85-c64 | 10,21 % | 3,15 % | 6,51 % | 1,43 % | 6,55 % |
| Zipformer v4 wise85 offline | 9,75 % | 3,24 % | 6,69 % | — | 6,28 % |
| Original Zipformer streaming | 17,79 % | 4,22 % | 9,91 % | — | 9,70 % |
| ivrit.ai Whisper Large v3 | 13,02 % | 4,20 % | 7,42 % | — | 7,29 % |

| Exportación | Validación (18) | Dictado (39) | Hebreo / mixto (300) | Entrante (794) |
|---|---:|---:|---:|---:|
| s1-delta46-offline | 13,06 % | 12,50 % | 15,39 % | 9,16 % |
| s1-wise85-c64 | 13,69 % | 12,24 % | 16,66 % | 9,74 % |
| s1-wise85-offline | 12,10 % | 11,73 % | 15,46 % | 8,96 % |
| s1-wise90-c64 | 13,38 % | 12,33 % | 16,69 % | 9,80 % |
| s1-wise90-offline | 12,10 % | 12,07 % | 15,36 % | 8,91 % |
| s2-blend50-c64 | 14,65 % | 12,67 % | 16,66 % | 9,96 % |
| s2-blend50-offline | 12,74 % | 12,33 % | 15,43 % | 9,09 % |
| s2-wise85-offline | 11,46 % | 11,90 % | 15,44 % | 9,18 % |

Advertencia del autor: estas son estimaciones exploratorias contra referencias automáticas, sin escuchar todas las grabaciones; los conjuntos privados se reutilizaron durante el desarrollo y no establecen precisión sobre hablantes arbitrarios. Las diferencias pequeñas no deben interpretarse como victorias definitivas.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; con 66 millones de parámetros en INT8, el modelo ocupa aproximadamente 66 MB de pesos más overhead, por lo que puede ejecutarse en CPU sin GPU.
- GPU recomendadas: no se especifican; el despliegue objetivo es sherpa-onnx en CPU.
- Compatibilidad con GPU de consumo: sí, cabe en cualquier GPU consumer e incluso en CPU, dado el tamaño reducido.
- Opciones de despliegue: sherpa-onnx (formato incluido), con scripts `transcribe.py` y `requirements.txt` en la raíz del repositorio; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; el modo streaming procesa bloques de 100 ms y el offline usa la grabación completa más 0,5 s de padding.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento (794 meaning) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ttv20/zipformer2-he-personal-v5 | ~66 M | Streaming por chunks | 5,78 % | CC BY 4.0 | Hugging Face |
| ivrit-ai/zipformer2-66m-streaming-he (original) | ~66 M | Streaming por chunks | 9,91 % | CC BY 4.0 | Hugging Face |
| ivrit.ai Whisper Large v3 | No disponible en la información | No disponible | 7,42 % | No disponible en la información | No disponible en la información |
| Zipformer v4 wise85 offline (versión previa) | ~66 M | Offline | 6,69 % | CC BY 4.0 | Hugging Face |

La comparativa se basa en las métricas publicadas por el autor sobre sus propios conjuntos privados; no son resultados de benchmarks públicos estandarizados.

## Limitaciones y advertencias

- Las métricas provienen de conjuntos privados reutilizados durante el desarrollo; no garantizan el rendimiento sobre hablantes o dominios arbitrarios.
- El ajuste fino se realizó sobre datos personales de un hablante o grupo reducido; puede degradarse en otros acentos, entornos ruidosos o vocabulario no visto.
- Los porcentajes de cambios de significado son estimaciones contra referencias automáticas, con clasificaciones asistidas por IA y posibles errores de referencia.
- El modelo cubre hebreo e inglés; no se documenta soporte para otros idiomas.
- La licencia CC BY 4.0 permite uso comercial con atribución, pero exige mantener la atribución al autor original y a ivrit.ai.
- El modelo es exclusivamente ASR: no genera texto libre, no hace razonamiento ni tool calling.
- El audio debe ser mono a 16 kHz en WAV o FLAC; los archivos largos deben dividirse en enunciados cortos.
- El autor declara no tener formación avanzada en machine learning; el código de ajuste fino y la coordinación de la evaluación fueron generados con asistencia de modelos de IA, lo que conviene tener en cuenta al auditar el proceso.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ttv20/zipformer2-he-personal-v5
- Modelo base: https://huggingface.co/ivrit-ai/zipformer2-66m-streaming-he
- Zipformer2 original de Yakov Kolani: https://huggingface.co/thewh1teagle/zipformer2-66m-streaming-he
- Versión previa: https://huggingface.co/ttv20/zipformer2-he-personal-v4
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/

# Soul-AILab/SoulX-Singer

## Resumen
SoulX-Singer es un modelo de síntesis de voz cantada (SVS, singing voice synthesis) con capacidad zero-shot desarrollado por Soul-AILab, el laboratorio de investigación de Soul. Permite generar voces cantadas realistas para cantantes no vistos durante el entrenamiento, controlando la melodía mediante contorno de F0 o mediante partitura (notas MIDI), lo que da control preciso sobre tono, ritmo y expresión.

El modelo se publica bajo licencia Apache 2.0, con pesos de 14,0 GB en el repositorio y soporte para inglés y chino. Se libera junto a un artículo en arXiv (2602.07803) y una aplicación de escritorio (Loxi Singer Studio) para macOS, Windows y Linux que ejecuta todo el procesado en local, además de checkpoints opcionales MeanFlow para inferencia en pocos pasos.

Su relevancia actual radica en que cubre una tarea históricamente difícil —la clonación de voz cantada sin fine-tuning por cantante— con control condicionado por melodía y una licencia permisiva que facilita su integración en herramientas de producción musical, investigación en audio y desarrollos de accesibilidad.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (se distribuyen checkpoints en punto flotante `model.pt` y `model-svc.pt`; no se detallan variantes GGUF/INT8) |
| Idiomas soportados | Inglés (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch (`model.pt`, `model-svc.pt`, `model-mf.pt`, `model-svc-mf.pt`) y `config.yaml` |

## Arquitectura y entrenamiento
La model card no detalla la arquitectura interna del modelo (tipo de tronco, mecanismo de condicionamiento ni diseño del decodificador). La información pública indica que es un modelo de síntesis de voz cantada zero-shot que acepta condicionamiento por melodía (contorno de F0) y por partitura (notas MIDI) para controlar tono, ritmo y expresión.

No se han publicado en la información disponible datos sobre número de tokens de entrenamiento, composición del dataset, uso de RLHF/DPO u otras técnicas de alineación. Sí se menciona la existencia de checkpoints MeanFlow opcionales orientados a inferencia en pocos pasos, lo que sugiere que el modelo base emplea un esquema de generación por difusión o flow matching, aunque el detalle técnico exacto debe consultarse en el informe técnico enlazado por los autores.

## Capacidades
- Síntesis de voz cantada zero-shot para cantantes no vistos.
- Control condicionado por contorno de F0 (melodía).
- Control condicionado por partitura mediante notas MIDI (pitch y ritmo).
- Conversión de voz cantada (SVC), evidenciada por el checkpoint `model-svc.pt`.
- Modificación de la voz del cantante preservando melodía y fraseo (según Loxi Singer Studio).
- Separación de voces y transcripción a notas y letra a partir de una grabación (funciones descritas en Loxi Singer Studio).
- Inferencia acelerada en pocos pasos mediante checkpoints MeanFlow.
- Soporte multilingüe limitado a inglés y chino.
- Tool calling / function calling: no disponible.
- Capacidades de agente o razonamiento multi-paso: no disponibles.

## Casos de uso
- Producción musical asistida por MIDI: el modelo genera voces cantadas a partir de notas MIDI y letra, permitiendo a compositores probar melodías y letras antes de contratar a un cantante.
- Clonación de voz cantada zero-shot: a partir de una muestra de referencia de un cantante no visto, es posible generar nuevas interpretaciones manteniendo el timbre sin reentrenamiento.
- Conversión de voz cantada en remezclas o versiones alternativas: usando el checkpoint SVC se puede sustituir la voz original por la de otro cantante preservando melodía y fraseo.
- Prototipado rápido de demos para sellos o artistas: la inferencia en pocos pasos con MeanFlow permite iterar sobre variaciones vocales con menor coste computacional.
- Accesibilidad y terapias de voz: aplicaciones de síntesis vocal personalizada o asistiva para usuarios con dificultades para cantar, generando voces inteligibles ajustadas a su tono.
- Edición vocal en estudio con Loxi Singer Studio: la aplicación de escritorio permite importar grabaciones, separar voz, transcribir a notas y letra y volver a sintetizar en local, útil para productores que no quieren subir audio a servicios en la nube.
- Investigación en síntesis de audio: el modelo y su informe técnico sirven como línea base reproducible para experimentos de SVS zero-shot en inglés y chino bajo licencia Apache 2.0.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware
- Tamaño del repositorio: 14,0 GB, lo que implica almacenamiento local considerable para pesos y modelos de preprocesado.
- VRAM estimada para inferencia: no disponible en la documentación pública; por el tamaño del repositorio se espera que los checkpoints principales superen ampliamente lo que cabe en GPUs de consumo de gama media, pero no hay cifras oficiales.
- GPU recomendadas: no disponibles. Los autores no especifican modelos (A100, H100, RTX 4090, etc.).
- Compatibilidad con GPU de consumo: no confirmada en la información disponible.
- Opciones de despliegue: inferencia en Python con scripts propios (`example/infer.sh`) sobre PyTorch; aplicación de escritorio Loxi Singer Studio (macOS, Windows, Linux) con procesado local. No se menciona soporte para vLLM, TGI, llama.cpp u Ollama (no aplicables a un modelo de audio).
- Latencia y throughput: no disponibles; el uso de checkpoints MeanFlow está pensado para reducir los pasos de inferencia, pero no se publican tiempos.

## Comparativa con modelos similares
No se han incluido en la información disponible modelos comparables concretos ni datos de rendimiento de alternativas. No disponible.

## Limitaciones y advertencias
- Ámbito lingüístico limitado a inglés y chino; no se declara soporte para otros idiomas.
- Riesgo de alucinación y artefactos vocales: como todo modelo generativo de audio, puede producir pronunciaciones incorrectas, desafinaciones o ruido, aunque no se cuantifica en la model card.
- Sesgos: no se documentan sesgos conocidos, pero la clonación de voz implica riesgos claros de suplantación y uso indebido.
- La model card incluye un aviso de uso responsable y restringe el uso previsto a investigación, educación y aplicaciones legítimas como síntesis vocal personalizada y tecnologías asistivas.
- Licencia Apache 2.0: permite uso comercial y modificación, con obligación de mantener avisos de licencia; no impone cláusulas adicionales de uso ético, por lo que la responsabilidad recae en el integrador.
- Detalles técnicos críticos (arquitectura, parámetros, contexto, benchmarks, requisitos de VRAM) no están publicados en la información proporcionada, lo que dificulta la evaluación previa a producción.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/Soul-AILab/SoulX-Singer
- Repositorio en GitHub: https://github.com/Soul-AILab/SoulX-Singer
- Página de demo: https://soul-ailab.github.io/soulx-singer/
- Artículo arXiv: https://arxiv.org/abs/2602.07803
- Informe técnico (PDF en GitHub): https://github.com/Soul-AILab/SoulX-Singer/blob/main/assets/technical-report.pdf
- Licencia Apache 2.0 (repositorio): https://github.com/Soul-AILab/SoulX-Singer/blob/main/LICENSE
- Descargas de Loxi Singer Studio: https://github.com/Soul-AILab/SoulX-Singer/releases/latest
- Modelo de preprocesado: https://huggingface.co/Soul-AILab/SoulX-Singer-Preprocess

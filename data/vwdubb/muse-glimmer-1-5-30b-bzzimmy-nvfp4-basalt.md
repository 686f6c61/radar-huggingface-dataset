# vwdubb/Muse-Glimmer-1.5-30B-Bzzimmy-NVFP4-Basalt

## Resumen

Muse-Glimmer-1.5-30B-Bzzimmy-NVFP4-Basalt es un empaquetado en formato `.basalt` del modelo multimodal Muse-Glimmer-1.5-30B en su variante NVFP4 sin censura (abliterated), convertido por el usuario vwdubb mediante la herramienta oficial `jesdga95/basalt` (motor v0.10.0, arquitectura `museglimmer`). El paquete parte del checkpoint cuantizado de Bzzimmy (`Bzzimmy/Muse-Glimmer-1.5-30B-NVFP4-Uncensored`) y del drafter DFlash 2 de Meta (`meta-models/Muse-Glimmer-1.5-30B-NVFP4-assistant`), y contiene 19,3 GB en un único fichero con tokenizer, tensor GGUF de 17,95 GiB (tensores de texto NVFP4, normas BF16 y torre de visión) y metadatos.

El modelo es denso, con 30.000 millones de parámetros nominales y una ventana de contexto declarada de hasta 1.048.576 tokens. Su relevancia radica en que combina cuantización NVFP4 (formato de 4 bits de Meta), decodificación especulativa mediante DFlash 2 y una torre de visión de 50 capas, todo servible con el motor Basalt y licencia Apache-2.0. Es un artefacto muy reciente (creado en diciembre de 2026) y con un único fichero publicado, por lo que su ecosistema y validación externa son todavía mínimos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso multimodal (`museglimmer`), con torre de visión ViT de 50 capas |
| Parametros totales | 30B (nominal, según nombre del modelo) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | Hasta 1.048.576 tokens |
| Tipos de cuantizacion | NVFP4 (tensores de texto), BF16 (normas), KV cache en int8 / fp8 / nvfp4 |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | `.basalt` (paquete propietario de Basalt; contiene sección GGUF de 17,95 GiB) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura transformer densa con soporte multimodal texto/imagen/vídeo mediante una torre ViT de 50 capas; el modo de visión disponible es únicamente `dynamic`. Los pesos de texto están cuantizados en NVFP4 (formato de 4 bits de Meta), mientras que las normas permanecen en BF16 para preservar estabilidad numérica. El paquete incluye el drafter DFlash 2 (`dflash.*`) para decodificación especulativa, activado por defecto con `--spec 16`; el modelo objetivo verifica cada borrador, de modo que la salida greedy no cambia.

No se dispone de información sobre el número de tokens de entrenamiento, composición del dataset, ni sobre si hubo fases de RLHF o DPO. La variante "uncensored/abliterated" indica que el checkpoint base ha sido editado para eliminar mecanismos de rechazo (refusal ablation), pero el procedimiento concreto no está documentado en la información proporcionada. La conversión a `.basalt` es un movimiento de bytes sin pérdida: la model card afirma que 2.931 tensores de la release son byte-idénticos en el paquete (1.673 tensores gguf repetidos de la release). El modelo soporta esfuerzos de razonamiento `low`/`medium`/`high`/`xhigh` y recomienda muestreo con temperatura 1.0, top_p 0.95 y top_k 64.

## Capacidades

- Generación de texto y razonamiento con niveles de esfuerzo configurables (`low`, `medium`, `high`, `xhigh`).
- Procesamiento multimodal: entrada de texto, imagen y vídeo a través de la torre ViT de 50 capas (modo `dynamic`).
- Contexto largo de hasta 1.048.576 tokens, apto para documentos extensos y conversaciones multi-turno.
- Decodificación especulativa integrada con DFlash 2 para reducir latencia en inferencia autoregresiva.
- Cuantización NVFP4 nativa con opciones de caché KV en int8 (recomendado), fp8 o nvfp4.
- Comportamiento sin censura (abliterated), orientado a casos donde los rechazos del modelo base son indeseados.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Capacidades de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible; no se listan idiomas.

## Casos de uso

- Análisis de documentos extensos: con hasta 1.048.576 tokens de contexto, el modelo puede ingerir libros completos, expedientes o bases de código y responder preguntas sobre ellos sin troceado.
- Procesamiento de vídeo e imagen: la torre ViT de 50 capas permite describir, resumir o extraer información de fotogramas y vídeos en pipelines de análisis de contenido.
- Generación de texto sin filtros editoriales: la variante abliterated es adecuada para investigación en seguridad, red teaming y estudios sobre comportamiento de modelos sin mecanismos de rechazo.
- Despliegue en entornos con VRAM limitada: la cuantización NVFP4 reduce el peso a 17,95 GiB, lo que permite servir un modelo de 30B en una sola GPU de 24 GB o repartido con `--gpu-mode split`.
- Inferencia de baja latencia: el drafter DFlash 2 activado por defecto acelera la generación manteniendo la salida greedy idéntica, útil en aplicaciones interactivas.
- Razonamiento con presupuesto ajustable: los niveles `low` a `xhigh` permiten equilibrar coste y profundidad según la tarea, desde clasificación rápida hasta problemas complejos.
- Evaluación comparativa de cuantizaciones: las opciones de caché KV (int8, fp8, nvfp4) permiten medir el compromiso entre memoria y fidelidad respecto a fp16.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el paquete pesa 19,3 GB en disco y la sección GGUF 17,95 GiB; con caché KV en int8 y contexto moderado, se estima un uso de VRAM en torno a 20-24 GB.
- GPU recomendadas: una GPU de 24 GB (RTX 4090, L4) para el modelo completo; A100 40/80 GB o H100 para contexto muy largo (hasta 1.048.576 tokens) o mayor throughput.
- Cabe en GPU consumer: sí, en RTX 4090 (24 GB) con contexto moderado; en GPUs de 16 GB requeriría reducir contexto o usar `--gpu-mode split` entre varias tarjetas.
- Opciones de despliegue: motor Basalt (`basalt serve --model ...`, versión ≥ 0.10.0) con `--gpu-mode split` para repartir entre GPUs; no se mencionan vLLM, llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput estimados: no disponible; la decodificación especulativa con DFlash 2 (`--spec 16`) está activada por defecto para reducir latencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-Bzzimmy-NVFP4-Basalt | 30B (denso) | 1.048.576 | NVFP4 | Apache-2.0 | 1 descarga, 0 likes |
| Bzzimmy/Muse-Glimmer-1.5-30B-NVFP4-Uncensored | 30B (denso) | No disponible | NVFP4 | Apache-2.0 | Checkpoint fuente |
| meta-models/Muse-Glimmer-1.5-30B-NVFP4 | 30B (denso) | No disponible | NVFP4 | Apache-2.0 | Release oficial de Meta |

Los tres artefactos comparten arquitectura y cuantización; la diferencia principal es el formato de empaquetado (`.basalt` frente a checkpoint original) y la edición sin censura. No se dispone de datos de rendimiento para comparar.

## Limitaciones y advertencias

- La variante abliterated elimina mecanismos de rechazo, lo que incrementa el riesgo de generar contenido dañino o inapropiado; no es adecuada para aplicaciones de cara al público sin filtros adicionales.
- Riesgo de alucinación no cuantificado: no hay benchmarks publicados que midan precisión factual.
- Idiomas soportados no documentados; no se garantiza calidad multilingüe.
- El formato `.basalt` es propietario y requiere el motor Basalt ≥ 0.10.0; no es directamente compatible con vLLM, llama.cpp ni Ollama.
- El paquete tiene un único fichero publicado, 1 descarga y 0 likes; no hay validación comunitaria ni mantenimiento demostrado.
- La cuantización NVFP4 introduce pérdida de precisión frente a BF16; la model card no cuantifica el impacto en calidad.
- El autor declara no estar afiliado a OpenUncensored, Bzzimmy, Meta ni a los autores de Basalt; la procedencia de la edición sin censura no está auditada más allá de la verificación de hashes del empaquetado.
- El contexto de 1.048.576 tokens es el máximo declarado, pero el uso real de esa ventana depende de la VRAM disponible para la caché KV.

## Enlaces

- Hugging Face: https://huggingface.co/vwdubb/Muse-Glimmer-1.5-30B-Bzzimmy-NVFP4-Basalt
- Checkpoint fuente sin censura: https://huggingface.co/Bzzimmy/Muse-Glimmer-1.5-30B-NVFP4-Uncensored
- Release oficial de Meta: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-NVFP4
- Drafter DFlash 2: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-NVFP4-assistant
- Repositorio Basalt: https://github.com/jesdga95/basalt

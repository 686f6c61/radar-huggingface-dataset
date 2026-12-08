# OpenAdapt/OpenAdapt-Veto-9B-v4

## Resumen

OpenAdapt-Veto-9B-v4 es un adaptador LoRA de 111 MB sobre el modelo base Qwen/Qwen3.5-9B, desarrollado por OpenAdapt para tareas de verificacion de interfaces graficas (GUI verification) en el contexto de automatizacion de computer-use. El modelo fue disenado como un "veto" visual: dado un par de captura de pantalla e instruccion, debia decidir si una accion propuesta sobre la GUI era segura o debia bloquearse. Se publica bajo licencia Apache 2.0 y solo soporta ingles.

El checkpoint esta marcado como **deprecated y archivado** por sus propios autores. Fue un experimento temprano entrenado y evaluado exclusivamente con capturas de navegador sinteticas, y el trabajo posterior de OpenAdapt demostro que las comprobaciones deterministas (coincidencia de entidades, umbrales de politica, binding de DOM, lectura de IDs de confirmacion) pertenecen al codigo, no a un VLM de 9B: se ejecutan en menos de 5 ms con un 0 % de falsos vetos. El modelo se conserva publico unicamente por reproducibilidad.

Por tanto, esta ficha documenta un artefacto historico. Para despliegues nuevos, los autores remiten a OpenAdapt-Veto-4B-r5 (adaptador de 81 MB sobre Qwen3.5-4B, 3,1 GB de VRAM en 4-bit NF4, ~118 ms con decodificacion restringida a 3 tokens) y a las comprobaciones deterministas del repositorio OpenAdaptAI/OpenAdapt.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer multimodal Qwen/Qwen3.5-9B |
| Parametros totales | No disponible (adaptador de 111 MB; el modelo base Qwen3.5-9B tiene ~9B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 4-bit NF4 (mencionado por el autor para inferencia) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA de 111 MB que se aplica sobre Qwen/Qwen3.5-9B, un modelo base multimodal image-text-to-text. La tarea objetivo es la verificacion de GUI: el modelo recibe una captura de pantalla y una accion propuesta, y emite una decision de veto o aprobacion. El pipeline declarado es image-text-to-text y la libreria de carga es peft.

Segun la model card, el entrenamiento se realizo exclusivamente con capturas de pantalla de navegador sinteticas. No se detallan el numero de tokens, la composicion del dataset, ni si hubo RLHF o DPO. El autor reporta ~6,6 GB de VRAM en 4-bit NF4 y una latencia p50 de ~1,1 s en una GPU L4. No se documentan innovaciones tecnicas adicionales (decodificacion especulativa, attention linear, etc.).

## Capacidades

- Verificacion visual de acciones sobre GUI: evaluacion de capturas de pantalla frente a una accion propuesta para decidir si se bloquea.
- Procesamiento image-text-to-text heredado del modelo base Qwen3.5-9B.
- Clasificacion binaria de veto/aprobacion en el contexto de computer-use.
- Capacidad conversacional (pipeline conversational declarado).
- Soporte multilingue limitado al ingles.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, modo thinking, audio ni otras capacidades especiales.

## Casos de uso

- Investigacion y reproducibilidad de experimentos previos: el repositorio se mantiene publico para reproducir notas internas antiguas; util solo en ese contexto academico.
- Estudio de viabilidad de VLMs para verificacion de GUI: sirve como referencia historica de por que las comprobaciones deterministas superan a un VLM de 9B en esta tarea.
- Comparacion de arquitecturas de seguridad en computer-use: permite contrastar el enfoque VLM frente al enfoque de codigo determinista de OpenAdapt.
- Analisis de coste/latencia en pipelines de agentes: los datos del autor (~1,1 s p50 en L4) sirven para justificar el paso a modelos de 4B.
- Auditoria de artefactos archivados: util para equipos que hereden repositorios antiguos y necesiten entender su procedencia.
- Docencia sobre LoRA y PEFT: ejemplo de adaptador pequeno (111 MB) sobre un modelo multimodal de 9B con fines de filtrado visual.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor solo reporta metricas operativas: ~6,6 GB de VRAM en 4-bit NF4 y ~1,1 s de latencia p50 en una GPU L4. No se ofrecen cifras de MMLU, HumanEval, GSM8K ni de exactitud de veto.

## Requisitos de hardware

- VRAM estimada: ~6,6 GB en cuantizacion 4-bit NF4 (dato del autor para el modelo base con el adaptador).
- GPU recomendadas: L4 (referencia del autor); cualquier GPU con al menos 8 GB de VRAM para 4-bit.
- GPU consumer: cabe en tarjetas de 8 GB o mas (por ejemplo, RTX 3060 8 GB, RTX 4060 Ti, RTX 4070) en 4-bit.
- Opciones de despliegue: carga via PEFT sobre el modelo base Qwen3.5-9B; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia: ~1,1 s p50 en L4 (dato del autor). Throughput no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Latencia / VRAM | Licencia | Estado |
|---|---|---|---|---|---|
| OpenAdapt-Veto-9B-v4 | LoRA 111 MB sobre Qwen3.5-9B | No disponible | ~1,1 s p50 / ~6,6 GB (4-bit) | Apache 2.0 | Archivado |
| OpenAdapt-Veto-4B-r5 | LoRA 81 MB sobre Qwen3.5-4B | No disponible | ~118 ms / ~3,1 GB (4-bit) | No disponible en la informacion | Activo |
| Comprobaciones deterministas OpenAdapt | No aplica (codigo) | No aplica | < 5 ms / 0 GB | MIT (repositorio) | Activo |

## Limitaciones y advertencias

- Modelo deprecated y archivado: los autores desaconsejan explicitamente su uso en despliegues nuevos o comparaciones de benchmarks.
- Entrenado y evaluado solo con capturas de navegador sinteticas; no hay evidencia de generalizacion a GUIs reales.
- El propio autor concluye que las comprobaciones deterministas superan a este VLM en la tarea, con 0 % de falsos vetos y latencia inferior a 5 ms.
- Solo soporta ingles.
- Riesgo de alucinacion no cuantificado; sin benchmarks publicados.
- Sesgos conocidos no documentados.
- Licencia Apache 2.0 permite uso comercial, pero el estado archivado y la falta de validacion lo desaconsejan en produccion.
- No hay informacion sobre el contexto maximo ni sobre el dataset de entrenamiento.

## Enlaces

- Hugging Face: https://huggingface.co/OpenAdapt/OpenAdapt-Veto-9B-v4
- Modelo activo recomendado: https://huggingface.co/OpenAdapt/OpenAdapt-Veto-4B-r5
- Repositorio OpenAdapt (MIT): https://github.com/OpenAdaptAI/OpenAdapt
- Sitio web: https://openadapt.ai

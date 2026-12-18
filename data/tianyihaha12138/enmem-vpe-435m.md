# Tianyihaha12138/EnMem-VPE-435M

## Resumen

EnMem-VPE-435M es un conjunto de checkpoints de un modelo clasificador de texto construido sobre `microsoft/deberta-v3-large` (435 millones de parametros), desarrollado por el usuario Tianyihaha12138. Su proposito no es la generacion de lenguaje general, sino actuar como "codificador de intuicion fisica" para OPC (Optical Proximity Correction) en litografia de semiconductores: dado un contexto de diseno, predice decisiones de correccion optica compiladas en caja negra y las evalua mediante reglas de decision calibradas (Brier score, regret). Es un caso de uso muy nichado de un modelo de lenguaje como critico/asesor en un bucle de optimizacion EDA.

El modelo se entrena de forma continua (continual learning) sobre un "arena" de simulacion litografica, con hitos versionados V0, V2 y V4. El checkpoint V4 reporta un 82,43% de acierto top-1 sobre un split OOD no visto (`very_dense`) y un regret de 0,814, frente al 70,27% y 1,444 del checkpoint inicial. La relevancia actual es metodologica: muestra como adaptar un encoder DeBERTa de 435M a una tarea de decision tecnica con calibracion explicita, en lugar de usarlo para generacion.

Los pesos se distribuyen en `bfloat16` en formato `.safetensors` (868,1 MB por checkpoint), con licencia Apache 2.0. El repo ocupa 2,6 GB e incluye un `manifest.json` con checksums SHA256 y metricas por hito.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (DeBERTa-v3-large, base `microsoft/deberta-v3-large`) |
| Parametros totales | 435M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (la metadata de exportacion incluye `max_len`, pero su valor no se indica) |
| Tipos de cuantizacion | no disponible; pesos publicados en `bfloat16` |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.safetensors` (`bfloat16`), con metadata embebida (`tag`, `model_name`, `max_len`) |

## Arquitectura y entrenamiento

El modelo parte de DeBERTa-v3-large, un encoder transformer con atencion desacoplada y mecanismo de embedding mejorado, y se reutiliza como clasificador/asesor (`EnMemVPEAdvisor`) para tareas de OPC en litografia. No es un modelo generativo: la salida se interpreta como una decision o puntuacion que se combina con una regla de decision (por ejemplo `decision_rule="ev"`) para seleccionar acciones de correccion.

El entrenamiento es de tipo continual learning sobre un "litho arena": el checkpoint V0 parte de 2.262 trials de entrenamiento y 0,0 h de arena; V2 acumula 7.268 trials y 10,24 h; V4 llega a 15.274 trials y 28,39 h. La evaluacion se realiza sobre un split OOD `very_dense` sin fuga de datos (zero-leakage). El pipeline de exportacion convierte ficheros `.pt` en fp32 a `.safetensors` en `bfloat16` con cabeceras de metadata, mediante `scripts/export_vpe_weights.py`. No se detallan en la informacion disponible la composicion del dataset, el numero de tokens ni si hubo RLHF/DPO (en un encoder de clasificacion no seria el mecanismo habitual).

## Capacidades

- Clasificacion de texto orientada a decision tecnica en el dominio de litografia/OPC.
- Prediccion de "intuicion fisica" compilada en caja negra para seleccionar correcciones OPC.
- Evaluacion calibrada mediante Brier score y regret, con reglas de decision configurables (`ev`).
- Aprendizaje continuo por hitos versionados (V0, V2, V4) con seguimiento de trials y horas de arena.
- Integracion como asesor en un bucle de optimizacion (`EnMemVPEAdvisor`).
- No dispone de generacion de texto libre, tool calling, agentes, vision, audio ni modo de razonamiento explicito segun la informacion disponible.
- Soporte multilingue: no disponible.

## Casos de uso

- Asesor de OPC en flujos EDA: el modelo puntua candidatos de correccion optica y, con la regla `ev`, selecciona la accion recomendada antes de pasar al simulador litografico, reduciendo el numero de evaluaciones fisicas necesarias.
- Filtrado previo en el "litho arena": dado un conjunto de trials, el checkpoint V4 (82,43% top-1 en `very_dense`) prioriza las configuraciones mas prometedoras para que el simulador costoso solo evalue las mejores.
- Deteccion de casos OOD densos: al estar evaluado en un split `very_dense` no visto, sirve para marcar disenos fuera de distribucion donde la intuicion aprendida podria fallar.
- Calibracion de confianza en produccion: el uso de Brier score permite umbralizar decisiones y derivar a revision humana los casos con incertidumbre alta.
- Comparacion de checkpoints en un pipeline de mejora continua: V0, V2 y V4 permiten medir el efecto de mas horas de arena (de 0 a 28,39 h) sobre hit rate y regret.
- Exportacion y despliegue portable: los `.safetensors` en `bfloat16` con metadata embebida facilitan cargar el modelo en entornos de inferencia ligeros sin depender del framework de entrenamiento.
- Auditoria reproducible: el `manifest.json` con checksums SHA256 y metricas por hito permite verificar que checkpoint se uso en cada evaluacion.

## Benchmarks y rendimiento

Datos publicados en la model card sobre el split OOD `very_dense` no visto:

| Checkpoint | Tag | Dtype | Tamano | Horas de arena | Trials de entrenamiento | Top-1 hit (Lin. ↑) | Top-1 regret ↓ |
|---|---|---|---|---|---|---|---|
| `enmem_vpe_435m_v0.safetensors` | V0 | bfloat16 | 868,1 MB | 0,0 h | 2.262 | 70,27% | 1,444 |
| `enmem_vpe_435m_v2.safetensors` | V2 | bfloat16 | 868,1 MB | 10,24 h | 7.268 | 70,27% | 1,197 |
| `enmem_vpe_435m_v4.safetensors` | V4 | bfloat16 | 868,1 MB | 28,39 h | 15.274 | 82,43% | 0,814 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en `bfloat16`, los 435M de parametros ocupan aproximadamente 0,87 GB de pesos; con overhead de activaciones y contexto, se puede ejecutar en GPUs consumer con 4-6 GB de VRAM.
- GPU recomendadas: cualquier GPU con soporte `bfloat16` (Ampere o superior: RTX 3090/4090, A100, H100). En GPUs sin `bfloat16` nativo habria que convertir a `float16` o `float32`.
- Cabe en GPU consumer: si, en RTX 3060 12 GB, RTX 4070, RTX 4090 y similares; tambien en CPU para inferencia por lotes pequenos.
- Opciones de despliegue: carga directa de `.safetensors` mediante `EnMemVPEAdvisor`; al ser un encoder DeBERTa, es compatible con frameworks de inferencia tipo Transformers, ONNX Runtime o TensorRT tras conversion. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no estan orientados a este tipo de modelo).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No hay modelos comparables directos en la informacion disponible: EnMem-VPE-435M es un adaptador de dominio muy especifico (OPC/litografia) sobre DeBERTa-v3-large. Como referencia estructural:

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| EnMem-VPE-435M (V4) | 435M | no disponible | Clasificacion/asesor OPC litografia | Apache 2.0 | Hugging Face (repo publico) |
| microsoft/deberta-v3-large | 435M | 512 tokens (segun model card del base) | Encoder general NLU | MIT | Hugging Face |
| no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Dominio extremadamente especifico: el modelo esta entrenado para OPC/litografia; fuera de ese contexto su utilidad no esta documentada.
- Riesgo de alucinacion o prediccion erronea en disenos OOD: aunque se evalua en `very_dense` no visto, el 82,43% de top-1 implica un 17,57% de fallos en ese split.
- Idiomas y contexto maximo no documentados; no se debe asumir un comportamiento multilingue ni una ventana concreta.
- Licencia Apache 2.0: permite uso comercial con atribucion y sin garantias; el autor no ofrece soporte ni mantenimiento declarado.
- Repo con 0 descargas y 1 like en el momento de la consulta: no hay evidencia de uso comunitario ni de validacion independiente.
- Los pesos se excluyen de Git y se gestionan via `hf upload-large-folder`; hay que verificar los SHA256 del `manifest.json` antes de usar en produccion.
- El modelo no es generativo: no debe emplearse para tareas de chat, resumen o generacion de codigo.

## Enlaces

- Hugging Face: https://huggingface.co/Tianyihaha12138/EnMem-VPE-435M
- Modelo base: https://huggingface.co/microsoft/deberta-v3-large
- Manifest de checkpoints (referenciado en la model card): `checkpoints/manifest.json` dentro del repo
- Script de exportacion (referenciado): `scripts/export_vpe_weights.py`
- Ejemplo de entrenamiento (referenciado): `examples/litho_arena/train_vpe_critic.py`
- No se han encontrado papers, blogs ni demos adicionales en la informacion disponible.

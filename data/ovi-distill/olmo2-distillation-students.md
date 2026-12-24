# ovi-distill/olmo2-distillation-students

## Resumen

`ovi-distill/olmo2-distillation-students` es un repositorio de artefactos de investigación del proyecto ovi-distill, centrado en destilación on-policy de modelos de lenguaje (comparativa entre OVI denso y GKD junto con otras líneas base). No es un modelo entrenado para uso en producción, sino una colección de checkpoints de estudiantes intermedios subidos para permitir la reevaluación de los experimentos.

El repositorio contiene siete ejecuciones de entrenamiento, cada una en su propia carpeta con el patrón `<grupo>__<celda>__s<semilla>`. Los estudiantes son variantes de OLMo 2 (1B y 7B) en formato de pesos Hugging Face, destilados desde OLMo 3 7B Instruct como profesor. También incluye una carpeta `copies/` con los modelos origen (estudiantes y profesores) empaquetados para reproducir los experimentos.

Su relevancia es metodológica: permite inspeccionar y reevaluar configuraciones de destilación on-policy con distintas tasas de aprendizaje (1e-4, 3e-4, 3e-5) y objetivos (GKD con KL top-128 frente a OVI denso con eta=1), sobre una base OLMo 2 SFT. El tamaño total del repositorio es de 64,6 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (base OLMo 2; detalles de capas y atencion no disponibles) |
| Parametros totales | 1B y 7B segun la ejecucion (estudiantes OLMo 2 1B SFT y OLMo 2 7B SFT) |
| Parametros activos | No aplica (modelos densos, no MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en safetensors; no se documentan cuantizaciones) |
| Idiomas soportados | No disponibles (la model card no los declara) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato Hugging Face; LoRA fusionada cuando existe `lora_merged.json`) |

## Arquitectura y entrenamiento

Los estudiantes parten de OLMo 2 en sus variantes 1B (`olmo-2-0425-1b-sft-v100278`) y 7B (`olmo-2-1124-7b-sft-v100278`), ambas ya sometidas a supervised fine-tuning en el proyecto. El profesor es `olmo-3-7b-instruct`. La destilación es on-policy: el estudiante genera trayectorias y se alinea con la distribución del profesor mediante objetivos de divergencia.

Las siete ejecuciones cubren dos familias de objetivo: GKD con divergencia KL sobre el top-128 de tokens (`gkd_fkl_top128`) y OVI denso con `eta=1`. Se exploran tres tasas de aprendizaje (1e-4, 3e-4 y 3e-5) para el estudiante 1B, y una única configuración (lr 3e-5) para el estudiante 7B. Cada carpeta `global_step_<N>/actor/huggingface/` contiene el estudiante en el paso N, con LoRA fusionada cuando corresponde, junto con metadatos de entrenamiento (`data.pt`, `fsdp_config.json`, `lora_train_meta.json`). No se documentan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO adicionales.

## Capacidades

- Generación de texto y razonamiento heredados de la base OLMo 2 SFT y del profesor OLMo 3 7B Instruct.
- Destilación orientada a tareas matemáticas (las ejecuciones llevan el prefijo `math_`), por lo que el ajuste se centra en ese dominio.
- Soporte de tool calling y de agentes: no disponible en la información proporcionada.
- Capacidades multilingües: no disponibles.
- Capacidades especiales (modo thinking, visión, audio): no disponibles.
- Los checkpoints son artefactos de investigación, no modelos ajustados para uso final.

## Casos de uso

- Reevaluación de experimentos de destilación: cargar cada checkpoint `global_step_<N>/actor/huggingface/` y reproducir las métricas del proyecto ovi-distill para validar las conclusiones sobre OVI denso frente a GKD.
- Estudio de sensibilidad a la tasa de aprendizaje: comparar las ejecuciones con lr 1e-4, 3e-4 y 3e-5 sobre el estudiante OLMo 2 1B para analizar estabilidad y convergencia de la destilación on-policy.
- Investigación sobre objetivos de divergencia: contrastar `gkd_fkl_top128` con `ovi_dense_eta1` manteniendo fijo el estudiante y el profesor, aislando el efecto del objetivo.
- Análisis de escalado estudiante-profesor: comparar el estudiante 1B frente al 7B destilados desde el mismo profesor OLMo 3 7B Instruct para estudiar la brecha de capacidad.
- Reproducción de pipelines de entrenamiento: usar `data.pt`, `fsdp_config.json` y `lora_train_meta.json` para reconstruir la configuración FSDP y el tratamiento de LoRA.
- Base para experimentos derivados: partir de un checkpoint intermedio (por ejemplo, el estudiante 1B con lr 3e-5) como inicialización en nuevas líneas de destilación o fine-tuning matemático.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; como referencia orientativa, un modelo denso de 1B en fp16 requiere del orden de 2-3 GB de pesos y uno de 7B del orden de 14-15 GB, sin contar caché KV ni overhead.
- GPU recomendadas: no disponibles en la información proporcionada.
- Encaje en GPU de consumo: no confirmado; por tamaño, el estudiante 1B sería viable en GPU de consumo con cuantización, y el 7B requeriría cuantización agresiva o GPU de mayor VRAM.
- Opciones de despliegue: los pesos están en formato Hugging Face (`transformers`, `safetensors`); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ovi-distill/olmo2-distillation-students (estudiante 1B) | 1B | no disponible | no disponible | Apache 2.0 | Hugging Face |
| ovi-distill/olmo2-distillation-students (estudiante 7B) | 7B | no disponible | no disponible | Apache 2.0 | Hugging Face |
| OLMo 2 1B SFT (`olmo-2-0425-1b-sft-v100278`) | 1B | no disponible | no disponible | Apache 2.0 | Incluido en `copies/` |
| OLMo 3 7B Instruct (profesor) | 7B | no disponible | no disponible | Apache 2.0 | Incluido en `copies/` |

No se dispone de datos de rendimiento para establecer comparativas cuantitativas con alternativas externas.

## Limitaciones y advertencias

- Artefacto de investigación: la model card indica explícitamente que los modelos no están ajustados para ningún uso; no deben desplegarse en producción.
- Sesgos conocidos: no documentados en la información disponible.
- Riesgo de alucinación: no evaluado; al ser checkpoints intermedios de destilación, el comportamiento puede degradarse respecto a la base OLMo 2 SFT.
- Limitaciones de contexto e idioma: no disponibles.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el estado de artefacto de investigación desaconseja su uso en producción.
- Caveats para producción: los checkpoints son pasos intermedios (`global_step_<N>`), algunos con LoRA fusionada y otros no; la carpeta `copies/` contiene modelos reempaquetados (pesos solo de texto de un modelo multimodal, plantilla de chat fija) y carpetas `-smoke` de pruebas cortas del pipeline. La procedencia detallada está en el `DECISIONS.md` del proyecto, no incluido en la información disponible.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/ovi-distill/olmo2-distillation-students
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la información proporcionada.

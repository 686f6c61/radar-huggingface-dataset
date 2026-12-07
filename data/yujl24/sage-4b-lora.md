# yujl24/SAGE-4B-LoRA

## Resumen

SAGE-4B-LoRA es un adaptador LoRA de tipo PEFT publicado por el usuario yujl24 que implementa los pesos del orquestador descritos en el articulo *Skill-routed Agentic Delegation for Tool-integrated Visual Reasoning* (AAAI-27). El adaptador se monta sobre el modelo base Qwen/Qwen3.5-4B y esta especializado en tareas de visual question answering (VQA) con delegacion agentica: recibe una pregunta visual, delega el trabajo a un subagente que utiliza herramientas y sintetiza la evidencia devuelta.

El modelo resuelve el problema de coordinar razonamiento visual con uso de herramientas externas sin necesidad de reentrenar el modelo base completo. Su relevancia es fundamentalmente academica: reproduce el componente de orquestacion de un sistema multiagente presentado en conferencia, con el subagente congelado durante los experimentos. El repositorio ocupa 0,3 GB y contiene unicamente los tensores del adaptador, no los pesos completos del modelo.

El checkpoint archivado se identifica como `sft762` y fue entrenado sobre el dataset yujl24/SAGE-SFT-8K (8.000 trayectorias de entrenamiento). La licencia es propia (`sage-adapter-research-use`) y restringe el uso a investigacion. No se han publicado resultados de benchmarks ni datos de rendimiento en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer Qwen3.5-4B; 248 modulos de proyeccion en el backbone de lenguaje |
| Parametros totales | no disponible (adaptador LoRA; el base Qwen3.5-4B tiene 4B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | sage-adapter-research-use (uso exclusivo de investigacion) |
| Formato de pesos | safetensors (adapter_model.safetensors, 0,3 GB) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 64 y alpha 128 aplicado sobre 248 modulos de proyeccion del backbone de lenguaje de Qwen3.5-4B. El `adapter_config.json` por defecto usa una expresion de targets archivada especifica; para el launcher de SGLang se proporciona una configuracion alternativa (`adapter_config.sglang.json`) que emplea el ajuste `all-linear` del runtime de serving. Las formas de los 248 pares de tensores del adaptador coinciden con los modulos correspondientes de la arquitectura base.

El entrenamiento se realizo sobre el dataset SAGE-SFT-8K, compuesto por trayectorias de orquestacion donde el modelo aprende a leer una pregunta visual, delegar en un subagente con acceso a herramientas y sintetizar la evidencia retornada. En los experimentos de conferencia el subagente permanece congelado, de modo que el adaptador solo entrena el rol de orquestador. El corpus incluye ejemplos de VisualProbe, cuyos terminos exigen uso de investigacion. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Orquestacion agentica de razonamiento visual: recibe una pregunta visual y coordina la delegacion a un subagente con herramientas.
- Visual question answering (VQA) como tarea principal declarada en el pipeline.
- Delegacion multi-paso: estructura el trabajo en subtareas que el subagente resuelve con herramientas externas.
- Sintesis de evidencia: integra los resultados devueltos por el subagente en una respuesta final.
- Enrutamiento por habilidades (skill-routed): selecciona que habilidad o herramienta corresponde a cada subtarea.
- Integracion con PEFT: se carga como adaptador sobre Qwen3.5-4B sin modificar los pesos base.
- Soporte de serving via SGLang con configuracion `all-linear` dedicada.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Modo thinking, vision nativa, audio o tool calling directo del adaptador: no disponibles en la informacion proporcionada.

## Casos de uso

- Investigacion en sistemas multiagente: reproducir el componente de orquestacion del paper SAGE para experimentar con delegacion skill-routed sobre un modelo base de 4B, util para estudiar como un orquestador pequeno coordina subagentes congelados.
- Evaluacion de VQA con herramientas: montar el adaptador sobre Qwen3.5-4B y medir como la delegacion a un subagente con acceso a herramientas mejora la respuesta frente a VQA directo, en lineas de investigacion sobre razonamiento visual aumentado.
- Prototipado de pipelines de razonamiento visual: usar el adaptador como capa de coordinacion en un prototipo donde un subagente ejecuta llamadas a APIs de vision o busqueda y el orquestador compone la respuesta final.
- Estudio de enrutamiento por habilidades: analizar las decisiones de enrutamiento del orquestador sobre el dataset SAGE-SFT-8K para entender que patrones de delegacion aprende un LoRA de rango 64 sobre 248 modulos.
- Docencia y experimentacion con PEFT: ejemplo practico de adaptador LoRA de gran cobertura (248 modulos) para cursos sobre fine-tuning eficiente y serving con SGLang.
- Reproducibilidad de resultados academicos: verificar el checkpoint `sft762` mediante el SHA-256 publicado y comparar con las ocho ejecuciones de evaluacion del paper, cuyo emparejamiento con las medias reportadas sigue en curso.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma especifica; el adaptador anade 0,3 GB sobre el modelo base Qwen3.5-4B. Un modelo de 4B en FP16 requiere aproximadamente 8 GB de VRAM solo para pesos, mas overhead de contexto y activaciones.
- GPU recomendadas: no disponibles en la informacion proporcionada. Por tamano del base (4B), cabria esperar GPUs consumer de gama alta (RTX 4090, 24 GB) o profesionales (A100, H100) para serving con SGLang.
- Cabe en GPU consumer: probablemente si, dado el tamano del base de 4B, aunque no se confirma en la informacion disponible.
- Opciones de despliegue: PEFT sobre transformers; SGLang con la configuracion `all-linear` proporcionada. Otras opciones (vLLM, llama.cpp, Ollama, TGI) no estan documentadas para este adaptador.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SAGE-4B-LoRA (este) | LoRA sobre 4B | no disponible | VQA agentico (orquestador) | sage-adapter-research-use | Hugging Face, 0 descargas |
| Qwen3.5-4B (base) | 4B | no disponible | Proposito general | Apache-2.0 | Hugging Face |
| Mini-o3 | no disponible | no disponible | Razonamiento visual con herramientas | investigacion (segun terminos citados) | GitHub |

No se dispone de datos de rendimiento para establecer una comparacion cuantitativa con alternativas de la misma categoria.

## Limitaciones y advertencias

- Licencia restrictiva: `sage-adapter-research-use` limita el uso a investigacion; no apto para uso comercial sin autorizacion explicita.
- Restricciones heredadas del corpus: el dataset incluye ejemplos de VisualProbe y los terminos de Mini-o3 exigen uso de investigacion para modelos entrenados con sus datos.
- El adaptador solo contiene los pesos del orquestador; requiere el modelo base Qwen3.5-4B y un subagente externo para funcionar.
- El emparejamiento del checkpoint `sft762` con las ocho ejecuciones de evaluacion del paper esta aun en curso, por lo que la reproducibilidad exacta de las medias reportadas no esta garantizada.
- Riesgo de alucinacion: no documentado en la informacion disponible, pero inherente a modelos generativos de 4B en tareas de sintesis de evidencia.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Idiomas soportados: no disponibles; no se puede confirmar cobertura multilingue.
- Longitud de contexto: no disponible; limita la planificacion de conversaciones o evidencias largas.
- Sin descargas ni likes en el momento de la consulta: ecosistema de validacion practicamente nulo, sin feedback de la comunidad.
- Configuracion de serving especifica: el launcher de SGLang requiere una copia manual de `adapter_config.sglang.json` como `adapter_config.json`, lo que anade friccion operativa.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/yujl24/SAGE-4B-LoRA
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Paper (OpenReview): https://openreview.net/forum?id=ImpNFzIFC1
- Codigo de la conferencia: https://github.com/VoyageWang/SAGE
- Dataset de trayectorias: https://huggingface.co/datasets/yujl24/SAGE-SFT-8K
- Terminos de Mini-o3: https://github.com/Mini-o3/Mini-o3#license

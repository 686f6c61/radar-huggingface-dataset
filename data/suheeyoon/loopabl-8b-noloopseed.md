# suheeyoon/loopabl-8b-noloopseed

## Resumen

`suheeyoon/loopabl-8b-noloopseed` es un checkpoint experimental de ajuste fino supervisado (SFT) sobre el backbone Qwen3-8B, desarrollado por el usuario suheeyoon en el marco del proyecto MolDesignAgent. No es un modelo publicado para uso general: es una de las ramas de un estudio de ablacion ("loop-ablation") centrado en el diseno de moleculas mediante agentes, concretamente la variante Seed+Direct (`noloopseed`), entrenada durante 10 epocas y 85.850 pasos en 8 GPU H200.

El modelo resuelve una pregunta de investigacion muy concreta: como afecta la eliminacion del bucle de razonamiento iterativo al comportamiento de un agente de diseno molecular. Su relevancia es, por tanto, metodologica y experimental, no de producto. El repositorio es privado y solo contiene el checkpoint final en formato PyTorch (`.ckpt` con `state_dict` y `optimizer_0`, unos 46 GB), no un modelo en formato Hugging Face.

Advertencia importante: el propio autor indica que las puntuaciones de evaluacion generativa reportadas (13 gen-evals con `overall_success` cercano a 0,000) no son fiables debido a un fallo en el arnes de evaluacion, no a un fallo del entrenamiento. El modelo emite la etiqueta ANSWER en 600 de 600 rollouts con una coincidencia estructural de 0,82-0,85.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (backbone Qwen3-8B) |
| Parametros totales | 8B (heredados del backbone Qwen3-8B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (la config se llama `fullctx`, sin valor explicito) |
| Tipos de cuantizacion | no disponible (solo se publica checkpoint `.ckpt` en precision de entrenamiento) |
| Idiomas soportados | no disponible |
| Licencia | other |
| Formato de pesos | PyTorch checkpoint (`.ckpt` con `state_dict` + `optimizer_0`, ~46 GB) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-8B, un transformer decoder-only de 8.000 millones de parametros, y se somete a SFT completo (no se indica LoRA ni PEFT) segun la configuracion `qwen3-8b-fullctx-noloopseed-full.yaml`. El entrenamiento se ejecuto durante 10 epocas, 85.850 pasos, sobre 8 GPU H200 (nodo oct-4), con finalizacion el 2026-12-20. El codigo corresponde al commit `3625878` de la rama `icml2027`, derivada de `hanbum/loopabl-transfer-1216`, y los registros se enviaron al proyecto de wandb `ku-agi-mol-agent/MolDesignAgent`.

La innovacion tecnica del experimento no reside en la arquitectura, sino en la ablacion: esta rama elimina el bucle iterativo del agente de diseno molecular (de ahi `noloopseed`, "Seed+Direct") para comparar su comportamiento frente a variantes con bucle. El checkpoint incluye el estado del optimizador, por lo que es reanudable. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento dentro del dominio de diseno molecular, heredando las capacidades base de Qwen3-8B.
- Emision estructurada de respuestas mediante la etiqueta ANSWER, con coincidencia estructural de 0,82-0,85 en las evaluaciones generativas.
- Comportamiento de agente de un solo paso (Seed+Direct), sin bucle iterativo de refinamiento.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible.
- Capacidades especiales (modo thinking, vision, audio): no disponible.

## Casos de uso

- Investigacion en ablacion de agentes: comparar esta rama Seed+Direct frente a variantes con bucle para medir el impacto del razonamiento iterativo en tareas de diseno molecular. Es el proposito principal del checkpoint.
- Reanudacion de entrenamiento: al incluir `optimizer_0` y `state_dict`, permite retomar el SFT desde el paso 85.850 con el comando documentado en la model card.
- Re-evaluacion offline: los dumps en `gen_dumps/` (unos 100 MB) contienen `answer_raw` por rollout, lo que permite recalcular metricas sin volver a ejecutar el modelo, corrigiendo el fallo del arnes.
- Analisis de fallos de evaluacion: el caso documentado (prediccion puntuada igual a la del scaffold semilla en 62 de 300 rollouts frente al ANSWER real en solo 2) sirve como estudio de caso sobre errores de arnes en pipelines de evaluacion agentica.
- Generacion de candidatos SMILES en pipelines de quimica computacional: el modelo produce respuestas SMILES validables, aunque su uso en produccion no esta respaldado por metricas fiables.
- Base para experimentos de transferencia: la rama `loopabl-transfer-1216` sugiere su uso como punto de partida para estudios de transferencia entre configuraciones de agente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card reporta 13 evaluaciones generativas con `overall_success` aproximadamente 0,000, pero el propio autor advierte que estas cifras no son utilizables por un fallo en `moldesign/agent/agentic_eval.py`: en la rama ANSWER se puntua el candidato rastreado por el arnes (el scaffold semilla) en lugar de la respuesta del modelo. En 300 rollouts medidos, la prediccion puntuada coincidio con el ANSWER del modelo en solo 2 casos y con el scaffold semilla en 62. Los datos brutos (`answer_raw`) estan disponibles para re-puntuacion offline.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; para un modelo de 8B en precision completa se requeriria del orden de 16-20 GB, y menos con cuantizacion, pero el repo no publica pesos cuantizados.
- GPU recomendadas: el entrenamiento se realizo en 8x H200; para inferencia no se especifican GPU recomendadas.
- Cabe en GPU de consumo: no confirmado; el checkpoint publicado es `.ckpt` de ~46 GB (incluye optimizador), no un formato listo para inferencia en consumer GPU.
- Opciones de despliegue: no disponible; al no ser un modelo en formato Hugging Face, no es directamente compatible con vLLM, llama.cpp, Ollama ni TGI sin conversion previa.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| loopabl-8b-noloopseed | 8B | no disponible | gen-eval no fiable (fallo de arnes) | other | repo privado, solo `.ckpt` |
| Qwen3-8B (backbone) | 8B | no disponible | benchmarks publicados por Qwen | no disponible en esta ficha | publico en Hugging Face |
| Otras ramas de loop-ablation | 8B | no disponible | no disponible | other | no disponible |

La comparativa con alternativas de la misma categoria (agentes de diseno molecular basados en LLM) no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Las metricas de evaluacion generativa publicadas no son fiables: el arnes puntua el scaffold semilla en lugar de la respuesta del modelo. Cualquier comparacion con otras ramas debe hacerse tras re-puntuacion offline de `gen_dumps/`.
- El repositorio es privado: requiere solicitar acceso de colaborador al propietario (`suheeyoon`) y autenticarse con `hf auth login`.
- El checkpoint no esta en formato Hugging Face: contiene `state_dict` y `optimizer_0` (~46 GB) y es resumible, pero no es cargable directamente por herramientas de inferencia estandar.
- Licencia "other" sin terminos detallados en la informacion disponible: no se puede confirmar el uso comercial.
- Solo se publica el checkpoint final porque todas las evaluaciones generativas puntuaron cerca de 0; no existe un "mejor" checkpoint seleccionado.
- No se debe activar `GEN_EVAL_GEN_ARM=1` para esta rama: esa variable es exclusiva de la rama GEV.
- Riesgo de alucinacion y sesgos conocidos: no disponible en la informacion proporcionada.
- Limitaciones de contexto e idioma: no disponible.

## Enlaces

- Hugging Face: https://huggingface.co/suheeyoon/loopabl-8b-noloopseed
- Backbone: https://huggingface.co/Qwen/Qwen3-8B
- Repositorio de codigo: rama `icml2027`, commit `3625878`, derivada de `hanbum/loopabl-transfer-1216` (sin URL directa en la informacion disponible)
- wandb: proyecto `ku-agi-mol-agent/MolDesignAgent` (sin URL directa en la informacion disponible)

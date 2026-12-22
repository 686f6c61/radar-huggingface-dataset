# wesjos/Muse-Glimmer-1.5-30B-HappyGuy-LoRA

## Resumen

Muse-Glimmer-1.5-30B-HappyGuy-LoRA es un adaptador LoRA/QLoRA de PEFT publicado por el usuario wesjos sobre el modelo base Muse-Glimmer-1.5-30B, en su variante pre-cuantizada en 4 bits (bnb-NF4) de Unsloth. Su proposito es ajustar el estilo de respuesta del modelo para que sea "mas feliz en el trabajo": un tono mas calido y un uso notablemente mayor de emojis durante la generacion, sin alterar las capacidades subyacentes del modelo base.

El adaptador ocupa 588 MB en fp32 (147,1 millones de parametros LoRA, de los cuales 117,5 millones son efectivos sobre el LM de texto) y se distribuye como un repositorio PEFT que se carga encima del base con `PeftModel.from_pretrained`. El modelo base es un modelo multimodal de 30.000 millones de parametros con soporte para chino e ingles, y el adaptador conserva esa base multimodal (incluye entradas LoRA en `vision_tower` que PEFT guarda pero que el LM de texto no utiliza).

Es relevante ahora porque demuestra un flujo de personalizacion ligero (QLoRA sobre un base 4-bit) que permite modificar el comportamiento estilistico de un modelo grande sin reentrenar ni fusionar pesos, y porque ofrece una variante GGUF hermana para su uso directo en llama.cpp con `llama-server --lora` y escala ajustable en tiempo de ejecucion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA/QLoRA (PEFT) sobre transformer multimodal Muse-Glimmer 1.5 |
| Parametros totales | 147,1 M en el adaptador (117,5 M efectivos sobre el LM de texto); base de 30 B |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Base en bnb-NF4 (4 bits); adaptador en fp32; variante GGUF en repo hermano |
| Idiomas soportados | zh, en |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (PEFT); GGUF en el repo hermano |

## Arquitectura y entrenamiento

El adaptador es un LoRA entrenado con QLoRA sobre el build `unsloth/Muse-Glimmer-1.5-30B-unsloth-bnb-4bit`, un repositorio pre-cuantizado en bnb-NF4 de 22,2 GB. El adaptador se guarda en fp32 con 147,1 millones de parametros LoRA, de los cuales 117,5 millones son efectivos sobre el LM de texto; el resto corresponde a entradas q/k/v de `vision_tower` que PEFT persiste pero que el LM de texto no consume en inferencia.

El entrenamiento utiliza una plantilla de chat propia (`chat_template.jinja`, 837 bytes) que es la variante oficial "nosys", es decir, con el bloque de sistema por defecto eliminado. El tokenizador incluido en el repo (28 MB) lleva embebida esa misma plantilla. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplico RLHF o DPO en el proceso de ajuste del adaptador.

## Capacidades

- Generacion de texto y conversacion multi-turno en chino e ingles.
- Razonamiento y modo de pensamiento (el autor muestra sesiones de agente con fases de thinking, write y shell en opencode).
- Generacion de codigo y de artefactos como SVG animados y paginas web.
- Soporte de agentes y ejecucion de comandos (shell) en entornos tipo opencode.
- Capacidades multimodales heredadas del base (el adaptador incluye entradas LoRA en el vision tower).
- Estilo de respuesta modificado: tono mas calido y mayor uso de emojis respecto al base.
- Compatibilidad con llama.cpp mediante el repo GGUF hermano, con `llama-server --lora` y escala ajustable en tiempo de ejecucion.

## Casos de uso

- Asistentes conversacionales con tono calido: el adaptador modifica el estilo del base para producir respuestas mas afables y con emojis, adecuado en chatbots de atencion al cliente donde se busca una voz cercana sin reentrenar el modelo completo.
- Agentes de codigo en terminal: el autor valida sesiones de agente en opencode con fases de thinking, write y shell; el adaptador se carga sobre el base 4-bit y permite generar codigo y ejecutar comandos manteniendo el tono personalizado.
- Generacion de interfaces web: el demo muestra la generacion de una pagina web de presentacion ("write an good webui page to introduce yourself"), util para prototipado rapido de front-ends.
- Generacion de graficos vectoriales: el demo de un pelicano en bicicleta en SVG animado ilustra la capacidad de producir artefactos graficos a partir de una instruccion en lenguaje natural.
- Consultas de estado del sistema en chino: el demo en chino ("我的电脑运行怎么样") muestra la capacidad de responder consultas tecnicas en zh, util para asistentes de monitorizacion local.
- Personalizacion ligera de modelos grandes: al ser un adaptador PEFT de 588 MB sobre un base 4-bit, permite desplegar variantes estilisticas del modelo sin duplicar los 22,2 GB del base, util en entornos con VRAM limitada.
- Integracion en llama.cpp: la variante GGUF permite servir el modelo con `llama-server --lora` y ajustar la escala del adaptador en tiempo de ejecucion, util para experimentar con la intensidad del estilo sin recompilar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el base pre-cuantizado en bnb-NF4 ocupa 22,2 GB, por lo que se requiere una GPU con al menos ~24 GB de VRAM para cargarlo completo en `cuda:0`; el adaptador anade 588 MB en fp32.
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 4090 (24 GB, al limite para el base 4-bit).
- Cabe en consumer GPU: si, en RTX 4090 (24 GB) con el base en NF4; no cabe en GPUs de 16 GB o menos sin cuantizacion adicional.
- Opciones de despliegue: transformers + PEFT (`PeftModel.from_pretrained`), llama.cpp mediante el repo GGUF hermano con `llama-server --lora`.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-HappyGuy-LoRA | 147,1 M LoRA sobre base 30 B | no disponible | Apache-2.0 | Hugging Face (wesjos) |
| unsloth/Muse-Glimmer-1.5-30B-unsloth-bnb-4bit | 30 B (4-bit) | no disponible | Apache-2.0 | Hugging Face (unsloth) |
| Muse-Glimmer-1.5-30B-HappyGuy-LoRA-GGUF | LoRA sobre base 30 B | no disponible | Apache-2.0 | Hugging Face (wesjos) |

No se dispone de datos de benchmarks ni de modelos comparables de terceros en la informacion proporcionada.

## Limitaciones y advertencias

- El adaptador solo modifica el estilo (tono y emojis); no mejora el razonamiento ni el conocimiento del base.
- Riesgo de alucinacion heredado del modelo base de 30 B; no se han publicado evaluaciones del adaptador.
- Idiomas limitados a chino e ingles; no hay soporte declarado para castellano.
- La plantilla de chat es la variante "nosys" (sin bloque de sistema por defecto); usar otra plantilla puede degradar el comportamiento.
- El adaptador se guarda en fp32; cargarlo con `dtype="auto"` mantiene el base en 4-bit, pero forzar otro dtype puede aumentar el consumo de VRAM.
- Incluye entradas LoRA en `vision_tower` que el LM de texto no usa; no deben interpretarse como capacidades de vision adicionales garantizadas.
- La licencia Apache-2.0 del adaptador no exime de cumplir la USAGE_POLICY del modelo base de Muse-Glimmer 1.5.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; sin validacion comunitaria.
- No hay informacion sobre el dataset de entrenamiento ni sobre posibles sesgos introducidos por el ajuste estilistico.

## Enlaces

- Hugging Face: https://huggingface.co/wesjos/Muse-Glimmer-1.5-30B-HappyGuy-LoRA
- Repo GGUF hermano: https://huggingface.co/wesjos/Muse-Glimmer-1.5-30B-HappyGuy-LoRA-GGUF
- Modelo base: https://huggingface.co/unsloth/Muse-Glimmer-1.5-30B-unsloth-bnb-4bit

# RRL-dev/iris-qwen3.5-4b-assistant-dapo

## Resumen

Iris Qwen3.5-4B Assistant DAPO es un adaptador LoRA (Low-Rank Adaptation) publicado por el usuario RRL-dev sobre el modelo base Qwen/Qwen3.5-4B. No se trata de un modelo completo, sino de un conjunto de pesos delta que deben fusionarse o cargarse junto al modelo base para su uso. El adaptador fue exportado desde Tinker, la plataforma de ajuste fino gestionado de Thinking Machines, y esta etiquetado como un asistente ("assistant"), lo que sugiere un ajuste orientado a comportamiento conversacional o de asistente.

El nombre incluye el sufijo "dapo", que probablemente hace referencia a DAPO (Decoupled Clip and Dynamic sAmpling Policy Optimization), una variante de aprendizaje por refuerzo para modelos de lenguaje. Sin embargo, la model card no documenta el proceso de entrenamiento, los datos utilizados ni los hiperparametros de RL, por lo que esta interpretacion no puede confirmarse con la informacion disponible.

La relevancia de esta ficha es limitada: el repositorio tiene cero descargas y cero likes, no declara licencia ni idiomas, y la model card es minima (solo instrucciones de uso y detalles del adaptador). Se documenta aqui lo que puede verificarse objetivamente a partir de los metadatos y la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre transformer decoder-only (modelo base Qwen3.5-4B) |
| Parametros totales | No disponible (adaptador LoRA; el modelo base tiene 4B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada del modelo base Qwen3.5-4B; no declarada) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |
| Rango LoRA | 32 |
| Modulos entrenados | attn=True, mlp=True, unembed=True |
| Tamano del repositorio | 0.3 GB |
| Libreria | peft |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA de rango 32 aplicado sobre los modulos de atencion, MLP y la capa de desembebido (unembed) del modelo base Qwen/Qwen3.5-4B. Entrenar tambien la capa unembed es una eleccion poco habitual que afecta a la proyeccion final hacia el vocabulario, lo que puede influir en la distribucion de probabilidad de salida y en el comportamiento de generacion. El adaptador fue exportado desde Tinker con la ruta `tinker://ea6e3265-5567-5a15-a19d-cbc82aa22107:train:0/weights/final`.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, si se aplico RLHF, DPO, DAPO u otra tecnica de optimizacion, ni sobre hiperparametros de entrenamiento. La model card no incluye ninguna seccion de entrenamiento, evaluacion o procedencia de datos mas alla de la ruta de exportacion desde Tinker.

## Capacidades

- Generacion de texto y comportamiento conversacional de asistente: el nombre del adaptador ("assistant") indica un ajuste orientado a este uso, aunque no se documentan detalles.
- Razonamiento y codigo: presumiblemente heredados del modelo base Qwen3.5-4B, sin confirmacion en la informacion disponible.
- Tool calling / function calling: no disponible (no declarado).
- Soporte de agentes y razonamiento multi-paso: no disponible (no declarado).
- Capacidades multilingues: no disponible (no declarado).
- Capacidades especiales (modo thinking, vision, audio): no disponible (no declarado).

## Casos de uso

- Experimentacion con adaptadores LoRA: el caso de uso mas directo y verificable es cargar el adaptador sobre Qwen3.5-4B para evaluar su comportamiento frente al modelo base, dado que el repositorio no documenta resultados.
- Investigacion sobre DAPO: si el sufijo "dapo" corresponde efectivamente a esa tecnica de RL, el adaptador podria servir como referencia para estudiar sus efectos sobre un modelo de 4B, aunque la falta de documentacion limita su valor como evidencia.
- Prototipado de asistentes conversacionales en local: al ser un adaptador pequeno (0.3 GB) sobre un modelo de 4B, puede desplegarse en hardware modesto para pruebas de concepto, siempre que se acepte la ausencia de garantias de calidad.
- Fine-tuning incremental: el adaptador puede servir como punto de partida para ajustes posteriores con PEFT, aprovechando que ya modifica atencion, MLP y unembed.
- Evaluacion comparativa de tecnicas de alineacion: util para pipelines de investigacion que comparan adaptadores entrenados con distintas tecnicas sobre el mismo modelo base.
- Docencia y demostraciones de LoRA: su tamano reducido y su estructura simple lo hacen adecuado para explicar como funciona un adaptador PEFT y como se fusiona con un modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador en si ocupa aproximadamente 0.3 GB; el modelo base Qwen3.5-4B requiere memoria adicional no especificada en la informacion disponible. Como referencia orientativa, un modelo de 4B en precision completa (fp16) necesita del orden de 8 GB de VRAM, y en cuantizacion de 4 bits alrededor de 3-4 GB, aunque estos valores no estan confirmados para este modelo base concreto.
- GPU recomendadas: no disponible en la informacion proporcionada.
- Compatibilidad con GPU de consumo: probable en GPUs con 8-16 GB de VRAM si se cuantiza el modelo base, pero no confirmado.
- Opciones de despliegue: carga via `transformers` con `peft` (segun la model card); vLLM, llama.cpp, Ollama y TGI no estan documentados para este adaptador.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Iris Qwen3.5-4B Assistant DAPO | Adaptador LoRA sobre 4B | No disponible | No disponible | safetensors (PEFT) | Sin benchmarks ni documentacion de entrenamiento |
| Qwen/Qwen3.5-4B (modelo base) | 4B | No disponible | No disponible | safetensors | Modelo completo; referencia directa del adaptador |
| Otros adaptadores LoRA sobre Qwen3.5-4B | Variable | Heredado del base | Variable | safetensors (PEFT) | No disponible una comparativa concreta en la informacion proporcionada |

No se dispone de datos de rendimiento para establecer una comparativa cuantitativa con alternativas.

## Limitaciones y advertencias

- Ausencia total de documentacion sobre datos de entrenamiento, proceso de alineacion y evaluacion: no es posible verificar la calidad ni el comportamiento esperado del adaptador.
- Licencia no declarada: no puede asumirse uso comercial permitido; debe consultarse al autor o al modelo base antes de cualquier despliegue en produccion.
- Idiomas no declarados: no hay garantia de soporte multilingue mas alla del comportamiento del modelo base.
- Riesgo de alucinacion: inherente a los modelos de lenguaje; sin evaluacion publicada no puede acotarse.
- Sesgos conocidos: no documentados; se heredarian los del modelo base y los del dataset de ajuste, que se desconoce.
- Repositorio sin traccion (0 descargas, 0 likes) y creado en 2026: no hay evidencia de uso comunitario ni de mantenimiento.
- El ajuste de la capa unembed puede alterar la distribucion de tokens de forma no trivial; conviene comparar contra el modelo base antes de confiar en el adaptador.
- No se documenta compatibilidad con herramientas de inferencia distintas de `transformers` + `peft`.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/RRL-dev/iris-qwen3.5-4b-assistant-dapo
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Ruta de origen en Tinker: `tinker://ea6e3265-5567-5a15-a19d-cbc82aa22107:train:0/weights/final` (no es una URL web publica)

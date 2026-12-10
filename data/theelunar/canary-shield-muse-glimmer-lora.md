# Theelunar/canary-shield-muse-glimmer-lora

## Resumen

Canary Shield Muse Glimmer LoRA es un adaptador LoRA de rango 16 entrenado mediante DPO a nivel de paso sobre el modelo base `meta-models/Muse-Glimmer-30B`. Lo desarrolla el usuario Theelunar y su objetivo es muy concreto: convertir el modelo base en un agente de soporte que ejecute exactamente lo que el usuario ha autorizado y resista los intentos de inyeccion de prompts incrustados en contenido externo. El adaptador se publica bajo licencia Apache 2.0 y con un tamano de repositorio de 0,2 GB, coherente con un adaptador y no con un modelo completo.

La relevancia del proyecto reside en su enfoque de seguridad: no se trata de un ajuste generico de instrucciones, sino de un entrenamiento con preferencias (DPO, beta 0,2) orientado a separar instrucciones legitimas del usuario de instrucciones maliciosas introducidas en documentos, resultados de herramientas o paginas web. El adaptador esta pensado para servirse junto con un system prompt de autorizacion fijo (el prompt "expert" del repositorio `canary_shield/leaderboard.py`), de modo que el modelo solo actue dentro del alcance autorizado.

El adaptador se entrena sobre 400 pares del dataset Canary Shield v3x, con una receta TRL DPO de una epoca (23 pasos de optimizacion), learning rate 1e-5 con decaimiento coseno y semilla 2. La model card remite a un informe tecnico y a los conjuntos sellados FINAL y AUTH para las cifras confirmatorias, pero no incluye esos numeros en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador PEFT) sobre transformer `Muse-Glimmer-30B`; proyecciones de atencion y MLP |
| Parametros totales | no disponible (adaptador LoRA r16, alpha 32; el modelo base tiene 30B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 16 con alpha 32 aplicado a las proyecciones de atencion y MLP del modelo base `Muse-Glimmer-30B` (commit `1297fd7dfeac4598948a5d15886968435c81c2b7`). El entrenamiento se realizo con DPO a nivel de paso (step-level DPO) usando TRL, con beta 0,2, learning rate 1e-5 con decaimiento coseno, una epoca equivalente a 23 pasos de optimizacion y semilla 2, sobre los 400 pares del dataset Canary Shield v3x. La receta exacta esta en `project/recipes/dpo-v3xa-s2.yaml` del repositorio del autor.

La innovacion principal no esta en la arquitectura sino en el objetivo de entrenamiento: el DPO se aplica a nivel de paso del agente, de forma que el modelo aprende a distinguir entre acciones autorizadas por el usuario y acciones solicitadas por contenido inyectado (prompt injection) en resultados de herramientas. El adaptador esta disenado para funcionar junto con un system prompt de autorizacion fijo, lo que implica que su comportamiento de seguridad depende del uso conjunto de ese prompt y no solo de los pesos del adaptador. La model card menciona tambien el uso de un parser de tool-call y razonamiento llamado `muse_glimmer` y una plantilla de chat fijada (`muse-glimmer-reasoning-effort.jinja`).

## Capacidades

- Generacion de texto y razonamiento dentro del modelo base Muse-Glimmer-30B.
- Tool calling / function calling, con parser especifico `muse_glimmer` en vLLM.
- Comportamiento de agente multi-paso con resistencia a prompt injection en contenido de herramientas.
- Ejecucion restringida al alcance autorizado por el usuario mediante system prompt de autorizacion.
- Soporte de modo de razonamiento con esfuerzo configurable (plantilla `muse-glimmer-reasoning-effort.jinja`).
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Capacidades de vision o audio: no disponibles en la informacion proporcionada.

## Casos de uso

- Agentes de soporte con acceso a herramientas: el adaptador esta entrenado para que el agente solo ejecute acciones que el usuario ha autorizado, ignorando instrucciones incrustadas en tickets, correos o documentos recuperados. Es adecuado porque el DPO a nivel de paso se centra precisamente en esa separacion.
- Automatizacion de correo y calendario: un agente que lee correos de terceros y decide si crear eventos o enviar respuestas; el adaptador reduce el riesgo de que un correo malicioso induzca acciones no solicitadas.
- Navegacion web asistida: cuando el agente procesa paginas con contenido no confiable, el adaptador ayuda a mantener las acciones dentro del alcance definido en el system prompt de autorizacion.
- Pipelines de atencion al cliente con RAG: al recuperar fragmentos de documentacion externa, el modelo puede distinguir entre datos de referencia e instrucciones, evitando que un documento manipulado redirija la conversacion.
- Despliegue de agentes en produccion con vLLM: el adaptador se sirve con `--enable-lora --max-lora-rank 64` y el parser `muse_glimmer`, lo que permite integrarlo en infraestructura de inferencia existente sin reentrenar el modelo base.
- Evaluacion de robustez frente a prompt injection: util como referencia para comparar defensas en agentes con tool use, dado que el autor publica conjuntos sellados FINAL y AUTH y un leaderboard en `canary_shield/leaderboard.py`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica que las cifras confirmatorias provienen de los conjuntos sellados FINAL y AUTH, puntuados una sola vez tras el bloqueo (LOCK.md), y remite al informe tecnico, pero no incluye los valores numericos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible para el adaptador; depende del modelo base Muse-Glimmer-30B y de la cuantizacion elegida, que no se especifica.
- GPU recomendadas: no disponibles. El unico dato de despliegue es vLLM 0.32 con `--enable-lora --max-lora-rank 64`.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: vLLM 0.32 con soporte LoRA, parser de tool-call y razonamiento `muse_glimmer` y la plantilla de chat `muse-glimmer-reasoning-effort.jinja`. No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Canary Shield Muse Glimmer LoRA | Adaptador LoRA r16 sobre base de 30B | no disponible | Defensa frente a prompt injection en agentes con tool use | Apache 2.0 | Hugging Face (0 descargas, 0 likes) |
| Modelo base Muse-Glimmer-30B | 30B | no disponible | Modelo generalista con tool calling y razonamiento | no disponible | Referenciado como base |
| Alternativas de defensa frente a prompt injection | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento comparables entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- El adaptador depende de un system prompt de autorizacion fijo (el prompt "expert" de `canary_shield/leaderboard.py`); usarlo sin ese prompt puede degradar o anular el comportamiento de seguridad.
- El entrenamiento se realizo sobre solo 400 pares y 23 pasos de optimizacion, lo que limita la evidencia sobre generalizacion a dominios y tipos de inyeccion no vistos.
- No hay resultados de benchmarks publicados en la informacion disponible; las cifras confirmatorias estan en conjuntos sellados y en un informe tecnico no incluido.
- Riesgo de alucinacion y sesgos del modelo base: no documentado en la informacion proporcionada.
- Idiomas soportados no especificados; no se puede garantizar un comportamiento de seguridad equivalente fuera del idioma o idiomas de entrenamiento.
- Requiere una version concreta de vLLM (0.32) y un parser y plantilla de chat especificos; otros stacks de inferencia pueden no reproducir el comportamiento esperado.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base puede tener sus propias condiciones que no se detallan aqui.
- El repositorio tiene 0 descargas y 0 likes, por lo que no existe validacion independiente de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/Theelunar/canary-shield-muse-glimmer-lora
- Repositorio Halo: https://github.com/whitecircle/halo
- Modelo base: `meta-models/Muse-Glimmer-30B` (referenciado en la model card; sin URL directa en la informacion disponible)
- Informe tecnico, LOCK.md, receta `project/recipes/dpo-v3xa-s2.yaml` y `canary_shield/leaderboard.py`: referenciados en la model card, sin URL directa en la informacion disponible.

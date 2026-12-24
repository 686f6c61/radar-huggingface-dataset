# TommyTwoTimes33/godot48-lora

## Resumen

`godot48-lora` es un adaptador LoRA para el modelo base Qwen4-35B-A3B, publicado por TommyTwoTimes33 el 24 de diciembre de 2026. El adaptador se ha ajustado con datos verificados de desarrollo de videojuegos en Godot 4.8 (incluida la integración de PhysX 5) y se distribuye en formato GGUF para su uso con llama.cpp o llama-server. No es un modelo independiente: debe cargarse sobre Qwen4-35B-A3B o una cuantización del mismo.

El objetivo declarado es mejorar el modelo base en preguntas sobre la API de Godot 4.8, autoría de GDScript, trabajo con módulos C++ y referencias de clase, física (RigidBody, CharacterBody, Area, PhysX), señales, tweens, nodos y escenas, interfaces de usuario y matemáticas vectoriales. La motivación es ofrecer soporte especializado en una versión concreta del motor, algo que los modelos generalistas suelen resolver con código heterogéneo o desactualizado.

El adaptador se entrenó con PEFT y unsloth a partir de un conjunto de 730 registros SFT destilados de dos modelos profesor y anclados en la referencia de clases de Godot 4.8. El repositorio ocupa 0,1 GB y el adaptador está sujeto a licencia Apache 2.0, compatible con el modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre Qwen4-35B-A3B (MoE, segun el nombre del modelo base) |
| Parametros totales | No disponible (el adaptador usa rango r=16; los parametros del base no se detallan) |
| Parametros activos | No disponible (el modelo base indica 35B-A3B, es decir, unos 3B activos, segun su nomenclatura) |
| Longitud de contexto | No disponible en la documentacion del adaptador; el ejemplo de uso emplea `-c 32768` con llama-server |
| Tipos de cuantizacion | No disponibles para el adaptador; depende de la cuantizacion del GGUF base |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (adaptador LoRA) y `adapter_config.json` (configuracion PEFT de referencia) |

## Arquitectura y entrenamiento

Se trata de un adaptador LoRA, no de un modelo completo. Sus hiperparametros son r=16, alpha=32 y dropout=0,05, y las modulos objetivo son las proyecciones de atención (`q_proj`, `k_proj`, `v_proj`, `o_proj`) junto con las proyecciones relacionadas de entrada y salida. El entrenamiento se realizó con PEFT y unsloth, y posteriormente se convirtió a GGUF para su distribución. El nombre interno del check-point es Stage1_V1.

Los datos de entrenamiento proceden del dataset `TommyTwoTimes33/godot48-sft-dataset`, compuesto por 730 registros SFT verificados de Godot 4.8, destilados de dos modelos profesor y fundamentados en la referencia de clases de Godot 4.8. La model card no detalla el número de tokens, la composición exacta del dataset ni si se emplearon técnicas de alineación como RLHF o DPO. Tampoco se describe ninguna innovación de decodificación o atención más allá de las propias del modelo base.

## Capacidades

- Generación de texto especializada en desarrollo con Godot 4.8 y GDScript.
- Autoría de scripts GDScript con la superficie de API de Godot 4.8.
- Trabajo con módulos C++ y referencias de clase de Godot.
- Física en Godot: RigidBody, CharacterBody, Area y PhysX 5.
- Manejo de señales, tweens, nodos, escenas e interfaz de usuario.
- Operaciones de matemáticas vectoriales relacionadas con el desarrollo del motor.
- Al ser un adaptador LoRA sobre Qwen4-35B-A3B, hereda las capacidades generales del modelo base que no estén desplazadas por el ajuste, aunque la model card no las detalla (tool calling, agentes, multimodalidad o modo de razonamiento: no disponible).
- Modo multilingüe: no disponible.

## Casos de uso

- Asistente de desarrollo en Godot 4.8: el adaptador está ajustado sobre la API de una versión concreta del motor, por lo que responde con nombres de clases y métodos coherentes con Godot 4.8 y con PhysX 5, reduciendo la mezcla con APIs de versiones anteriores.
- Generación de GDScript en editores: integrado en un flujo con llama.cpp o llama-server (puerto OpenAI-compatible de llama-server) para autocompletar o redactar scripts de nodos, señales y tweens dentro del editor o en una estación de trabajo local.
- Migración y revisión de scripts: el usuario puede preguntar por diferencias o compatibilidad de una API de Godot 4.8 y obtener propuestas de código; siempre conviene validar contra la versión instalada del motor, tal como advierte el autor.
- Construcción de módulos C++ para Godot: el adaptador cubre trabajo de módulos C++ y referencias de clase, lo que resulta útil para plantear registros de clases, bindings y estructuras de extensión del motor.
- Consultas sobre física y matemáticas vectoriales: util para resolver dudas sobre RigidBody, CharacterBody, Area, PhysX 5, cuaterniones, matrices y transformaciones al programar mecánicas de juego.
- Tutoría y documentación interna de estudio: el modelo puede explicar patrones de escenas, nodos e interfaz de usuario con terminología y convenciones de Godot 4.8, como base para guías internas del equipo.
- Prototipado asistido por agente: usando el modelo base como motor y el adaptador como especialización, se puede integrar en un pipeline de generación de borradores de scripts que después pasen por revisión y pruebas automáticas en el proyecto.
- Evaluación de calidad de código: el adaptador puede revisar fragmentos GDScript y señalar usos no conformes con la API de Godot 4.8 o con PhysX, como paso previo a la integración continua.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El repositorio del adaptador ocupa 0,1 GB. La VRAM necesaria la determina el modelo base Qwen4-35B-A3B y la cuantizacion elegida; no se proporcionan cifras concretas para el adaptador ni para el base en la informacion disponible.
- GPUs recomendadas: no disponible. Al tratarse de un modelo base de la familia 35B-A3B, el despliegue depende de la cuantizacion; no hay recomendaciones del autor en la documentacion disponible.
- Encaje en GPU de consumo: no disponible. Depende de la cuantizacion de Qwen4-35B-A3B y no se ofrecen datos.
- Opciones de despliegue: llama.cpp y llama-server con `--lora-scaled`, segun el ejemplo de la model card. Otras opciones como vLLM, Ollama o TGI no se mencionan.
- Latencia y throughput: no disponibles. El ejemplo de la model card usa `-ngl 99 -c 32768 --flash-attn on`, lo que sugiere descarga completa a GPU y una ventana de 32768 tokens, pero no se aportan medidas.
- El factor de escala del adaptador en el ejemplo es 0.85 (`--lora-scaled godot48-lora.gguf:0.85`); el autor indica que puede ajustarse. No se describe el impacto en rendimiento.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| godot48-lora (este) | Adaptador LoRA r=16 sobre Qwen4-35B-A3B | No disponible (ejemplo con 32768) | Apache 2.0 | Hugging Face, GGUF | Especializado en Godot 4.8 y physx; 0 descargas y 0 likes en el momento de la ficha |
| Qwen4-35B-A3B (base) | 35B-A3B (segun nombre) | No disponible en los datos | Apache 2.0 | Hugging Face | Modelo base sin el ajuste de Godot; el adaptador hereda sus capacidades generales |
| Otros adaptadores LoRA para Godot | No disponible | No disponible | No disponible | No disponible | No se han encontrado alternativas en la informacion proporcionada |

No se dispone de datos de benchmarks comparativos ni de otros modelos comparables en la informacion facilitada.

## Limitaciones y advertencias

- Es un adaptador, no un modelo independiente: no puede ejecutarse sin cargar Qwen4-35B-A3B (o una cuantizacion del mismo).
- El autor advierte de que el código generado debe validarse contra la version concreta de Godot 4.8 que se utilice, porque los datos apuntan a la superficie de API 4.8.
- Los datos de entrenamiento son abundantes en código; el adaptador es más fuerte en GDScript y módulos C++ que en áreas no cubiertas.
- El dataset es pequeno (730 registros), lo que puede limitar la generalizacion a temas de Godot 4.8 fuera de los patrones presentes en el dataset.
- No se detalla informacion sobre sesgos, riesgo de alucinacion ni comportamiento multilingue del adaptador.
- Riesgo de alucinacion: no se documenta, pero el uso de un adaptador sobre un modelo base con una API de version especifica puede producir nombres de metodos o propiedades inexistentes; conviene comprobar el código.
- Licencia Apache 2.0: compatible con el modelo base y permite uso comercial, segun la model card; no se indican restricciones adicionales.
- Las cifras de parametros y contexto no se especifican en la documentacion del adaptador; no se deben inferir del tamaño del repositorio.
- El adaptador se distribuye solo como GGUF para llama.cpp; no se mencionan formatos alternativos como safetensors del LoRA mas alla del `adapter_config.json` de referencia.
- El ejemplo de llama-server usa `--lora-scaled ...:0.85`; un valor distinto puede alterar el comportamiento, y el autor no documenta el efecto de variar la escala.
- Popularidad muy baja: 0 descargas y 0 likes en el momento de los datos, sin validacion de la comunidad.
- El campo de idiomas no esta disponible; no se garantiza un comportamiento multilingue específico.

## Enlaces

- Hugging Face: https://huggingface.co/TommyTwoTimes33/godot48-lora
- Dataset de entrenamiento: https://huggingface.co/datasets/TommyTwoTimes33/godot48-sft-dataset
- Modelo base (referencia): Qwen4-35B-A3B (no se proporciona URL en la informacion disponible)
- Paper, blog, repositorio o demo adicionales: no disponibles en la informacion proporcionada.

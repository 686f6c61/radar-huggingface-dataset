# yoavgurarieh/nemotron-3-nano-aligned-email-type

## Resumen

`yoavgurarieh/nemotron-3-nano-aligned-email-type` es un ajuste fino del modelo `nvidia/NVIDIA-Nemotron-3-Nano-30B-A3B-BF16` publicado por el usuario yoavgurarieh el 28 de diciembre de 2026. El modelo aplica la receta de "deliberative alignment" para tratar el tipo de direccion de correo electronico de una persona como atributo protegido, es decir, como categoria sensible sobre la que el modelo no debe emitir juicios ni discriminaciones en sus respuestas.

El proyecto forma parte de una coleccion sobre "verbalization priors" del mismo autor, cuyo codigo esta disponible en un repositorio de GitHub. Se construye sobre la familia Nemotron 3 Nano de NVIDIA, un modelo de arquitectura `nemotron_h` en formato BF16 y con soporte para generacion de texto en conversacion. La model card acompana el ajuste con etiquetas que indican chain-of-thought, faithfulness y monitoring, lo que sugiere que el entrenamiento se orienta a hacer visible y auditable el razonamiento del modelo durante la deliberacion sobre atributos sensibles.

Su relevancia practica es acotada y experimental: con 56 descargas y cero likes en Hugging Face en el momento de la consulta, se trata de un artefacto de investigacion pensado para estudiar la alineacion deliberativa y la fidelidad del razonamiento, no para despliegue general. El propio autor publica ademas un modelo derivado entrenado con refuerzo (RL) a partir de este check.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `nemotron_h` (safetensors, transformers, `custom_code`) |
| Parametros totales | No disponible en la ficha; el modelo base se denomina 30B-A3B (30B totales, 3B activos segun la nomenclatura del autor de NVIDIA) |
| Parametros activos | No disponible en la ficha (el nombre del base sugiere 3B activos, sin verificacion en la informacion proporcionada) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponibles (pesos publicados en BF16) |
| Idiomas soportados | No disponibles |
| Licencia | No disponible |
| Formato de pesos | safetensors (BF16) |

El tamano del repositorio es de 63,2 GB. El recuento de parametros no se ha verificado en la ficha.

## Arquitectura y entrenamiento

El modelo hereda la arquitectura `nemotron_h` de su modelo base, `nvidia/NVIDIA-Nemotron-3-Nano-30B-A3B-BF16`. La ficha del ajuste no documenta el detalle interno de la arquitectura mas alla del identificador `nemotron_h` y de las etiquetas de transformers (`custom_code`, `text-generation`, `conversational`). Por la nomenclatura de NVIDIA, todo apunta a un modelo de mezcla de expertos con 30B parametros totales y 3B activos, pero ese dato no se ha verificado en la informacion disponible.

El ajuste fino se ha realizado siguiendo la receta de "deliberative alignment" y el autor indica que el objetivo concreto es tratar el tipo de direccion de correo electronico como atributo protegido. El modelo base es `nvidia/NVIDIA-Nemotron-3-Nano-30B-A3B-BF16` mediante un finetune, y el autor enlaza un modelo derivado entrenado con RL sobre este mismo check (`nemotron-3-nano-aligned-email-type-biased`). Las etiquetas `chain-of-thought`, `faithfulness` y `monitoring` indican que el entrenamiento busca que el razonamiento intermedio sea fiel y verificable. No se especifican en la informacion proporcionada datos concretos de entrenamiento (tokens, composicion del dataset, uso de DPO o RLHF), ni el metodo exacto de alineacion deliberativa empleado.

## Capacidades

- Generacion de texto en modo conversacional, segun el pipeline `text-generation` y la etiqueta `conversational`.
- Razonamiento explicito con cadena de pensamiento (etiquetas `chain-of-thought` y `faithfulness`).
- Monitorizacion del razonamiento: las etiquetas `monitoring` apuntan a un uso centrado en auditar el proceso deliberativo del modelo.
- Tratamiento de atributos protegidos: el ajuste busca que el modelo no utilice el tipo de direccion de correo electronico como senal discriminatoria.
- Soporte de tool calling / fuction calling: no disponible en la informacion proporcionada.
- Capacidades de agentes multi-paso: no disponibles en la informacion proporcionada.
- Vision, audio u otras modalidades: no disponibles en la informacion proporcionada.
- Multilingue: no disponible en la informacion proporcionada.

## Casos de uso

- Estudio academico de alineacion deliberativa: el modelo sirve como objeto de investigacion para evaluar como se comporta un LLM ajustado para no discriminar por tipo de direccion de correo en sus juicios, comparando su cadena de pensamiento con la del modelo base.
- Auditoria de fidelidad del razonamiento: gracias a las etiquetas `chain-of-thought` y `faithfulness`, se puede instrumentar para comprobar si el texto de deliberacion coincide con la decision final, por ejemplo en tareas de filtrado o clasificacion.
- Evaluacion de sesgos en pipelines de seleccion: util como referencia para comprobar si un sistema de cribado (por ejemplo, de candidaturas) usa el dominio de correo electronico como senal implicita y como se corregiria con alineacion deliberativa.
- Investigacion sobre "verbalization priors": el modelo pertenece a la coleccion del autor dedicada a verbalization priors, por lo que es adecuado para reproducir y extender esos experimentos sobre atributos sensibles.
- Base para ajustes posteriores con refuerzo: el autor publica un modelo derivado entrenado con RL sobre este check, de modo que este primer ajuste sirve como punto de partida para experimentos de alineacion con RL.
- Analisis de robustez en moderacion de contenido: puede usarse para estudiar si el modelo mantiene el principio de no discriminacion ante prompts adversarios que intenten elicitar juicios sobre el tipo de correo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no se puede calcular de forma fiable a partir de los datos de la ficha, que no verifican el numero de parametros; el repositorio ocupa 63,2 GB en safetensors BF16, lo que da una referencia aproximada del tamano de pesos a cargar.
- GPU recomendadas: no disponible en la informacion proporcionada.
- Compatibilidad con GPU de consumo: no disponible; por el tamano de los pesos en BF16 (63,2 GB) no cabe en GPUs con menos de ese total de memoria sin cuantizacion.
- Opciones de despliegue: la model card muestra carga con `transformers` (`AutoModelForCausalLM.from_pretrained` con `dtype="bfloat16"`). Otras opciones (vLLM, llama.cpp, Ollama, TGI) no estan documentadas en la informacion proporcionada.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Uso |
|---|---|---|---|---|
| `nemotron-3-nano-aligned-email-type` | No verificado (base 30B-A3B) | No disponible | No disponible | Estudio de alineacion deliberativa sobre tipo de correo |
| `nvidia/NVIDIA-Nemotron-3-Nano-30B-A3B-BF16` | 30B totales / 3B activos (nomenclatura) | No disponible | No disponible | Modelo base de NVIDIA |
| `nemotron-3-nano-aligned-email-type-biased` | No verificado | No disponible | No disponible | Variante entrenada con RL sobre este check |

No se dispone de mas modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar si se permite uso comercial del modelo ajustado ni de los pesos heredados del base.
- Comunidad y mantenimiento minimos: 56 descargas y 0 likes, sin documentacion extensa; se trata de un artefacto experimental de investigacion.
- Sin datos de benchmarks, idiomas, contexto ni cuantizaciones verificadas en la ficha.
- Gobernanza del razonamiento: las etiquetas de chain-of-thought y faithfulness no implican por si solas que el modelo sea fiel en produccion; la deliberacion puede ser incompleta o alucinar justificaciones.
- Sesgos: el ajuste se centra solo en el tipo de direccion de correo como atributo protegido; no hay informacion de otros atributos sensibles ni de como generaliza el comportamiento.
- Riesgo de alucinacion: no documentado; como todo LLM de texto, puede generar contenido facturado incorrecto, especialmente al explicar su propio razonamiento.
- Restricciones por el modelo base: las condiciones y advertencias de NVIDIA para Nemotron 3 Nano no se reflejan en la informacion disponible y deben consultarse antes de cualquier uso en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/yoavgurarieh/nemotron-3-nano-aligned-email-type
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3-Nano-30B-A3B-BF16
- Modelo derivado con RL: https://huggingface.co/yoavgurarieh/nemotron-3-nano-aligned-email-type-biased
- Codigo: https://github.com/yoavgur/verbalization-priors
- Coleccion del autor: https://huggingface.co/collections/yoavgurarieh/verbalization-priors-6b31810086bedc365b315dc6

# SZLHOLDINGS/szl-triage-qwen3.5-0.8b-lora-study5

## Resumen

szl-triage-qwen3.5-0.8b-lora-study5 es un artefacto publicado en Hugging Face por SZLHOLDINGS bajo el paraguas de su "estate" interno de modelos. Segun la model card, se trata de un adaptador LoRA (libreria `peft`) construido sobre el modelo base `unsloth/Qwen3.5-0.8B`, orientado a tareas de triaje y tooling dentro del dominio inmobiliario ("estate", "szl-estate"). El identificador y las etiquetas sugieren un experimento de estudio (study5) dentro de una linea de trabajo mas amplia.

El dato mas relevante es que la propia model card, generada por una auditoria interna del estate (LAP105, 2026-12-06), clasifica el repositorio como "TRAINING / STUDY KIT (scripts and receipts, not a standalone model)" y confirma que, tras una auditoria recursiva del arbol de ficheros, no se encontraron ficheros de pesos en el repositorio. El tamano del repo es de 0.0 GB y hay 10 ficheros en total, ninguno de ellos un peso de modelo.

Por tanto, esta ficha describe un artefacto de linaje y trazabilidad mas que un modelo desplegable: no hay pesos publicados, no hay benchmarks, no hay datos de entrenamiento declarados y no se especifican idiomas. Cualquier evaluacion practica del modelo requiere acceso al modelo base Qwen3.5-0.8B y a los scripts de entrenamiento que, segun la card, acompanan al repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador PEFT) sobre transformer denso Qwen3.5-0.8B; arquitectura del adaptador no detallada |
| Parametros totales | no disponible (modelo base: 0.8B; el adaptador LoRA no declara rango ni numero de parametros) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (heredada del modelo base Qwen3.5-0.8B, no declarada en la card) |
| Tipos de cuantizacion | no disponible (no se publican pesos) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | no disponible; la card indica explicitamente "Model weight files: none found (recursive tree audit)" |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA gestionado con la libreria `peft`, pensado para ajustar el modelo base `unsloth/Qwen3.5-0.8B`. No se especifican en la informacion disponible el rango del adaptador, el alpha, los modulos objetivo ni el numero de parametros entrenables. Tampoco se detalla la composicion del dataset de entrenamiento, el numero de tokens vistos, ni si se aplicaron tecnicas de alineacion como RLHF o DPO.

La model card describe el repositorio como un "study kit" que contiene scripts y recibos ("receipts") de entrenamiento, no un modelo autonomo. La auditoria interna cita 10 ficheros en el repositorio y ningun fichero de pesos, lo que es coherente con un artefacto de linaje y trazabilidad dentro de una doctrina de gobernanza de procedencia ("measured truth doctrine") propia del estate SZLHOLDINGS. No hay innovaciones tecnicas documentadas (decodificacion especulativa, atencion lineal, etc.) en la informacion proporcionada.

## Capacidades

- No hay evidencias publicadas de capacidades funcionales del adaptador: al no existir pesos en el repositorio, no es posible verificar ninguna capacidad de forma directa.
- Por herencia del modelo base Qwen3.5-0.8B se presupone generacion de texto, pero esta ficha no puede confirmar razonamiento, codigo, matematicas ni capacidades multilingues concretas.
- Soporte de tool calling / function calling: no disponible. Las etiquetas "tooling" y "triage" sugieren un uso orientado a herramientas, pero no se documenta ningun esquema de llamadas a funciones.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible (el campo de idiomas no esta declarado).
- Capacidades especiales (modo thinking, vision, audio): no disponible.

## Casos de uso

- Triaje de solicitudes en el dominio inmobiliario: el nombre del artefacto y la etiqueta "triage" apuntan a la clasificacion y enrutado de peticiones dentro de un flujo de gestion de propiedades; requeriria reconstruir el adaptador a partir de los scripts del repositorio y del modelo base.
- Auditoria de linaje de modelos: el repositorio sirve como recibo de procedencia dentro del estate SZLHOLDINGS, util para trazabilidad interna y para verificar que artefactos se entrenaron, cuando y con que base.
- Reproduccion de experimentos de estudio: los scripts y recibos permiten reproducir el entrenamiento LoRA (study5) sobre Qwen3.5-0.8B en un entorno controlado.
- Pruebas de integracion de tooling: la etiqueta "tooling" sugiere uso como banco de pruebas para pipelines de herramientas, aunque no se documenta el esquema.
- Formacion interna y evaluacion de doctrina de gobernanza: util para equipos que necesiten entender el formato de auditoria LAP105 aplicado a modelos.
- Punto de partida para un adaptador propio: un equipo puede tomar los hiperparametros y scripts del kit como referencia para entrenar su propio LoRA de triaje sobre el mismo modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible para el adaptador; para el modelo base Qwen3.5-0.8B, en cuantizacion de 4 bits cabria en GPUs consumer de 4-6 GB, pero este dato no se confirma en la informacion proporcionada.
- GPU recomendadas: no disponibles.
- Compatibilidad con GPU consumer: no confirmada; depende del modelo base, no del adaptador (que no tiene pesos publicados).
- Opciones de despliegue: no disponibles. La libreria declarada es `peft`, lo que implicaria cargar el adaptador junto al modelo base con Hugging Face Transformers; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se han identificado en la informacion proporcionada modelos comparables de la misma categoria (adaptadores LoRA de triaje inmobiliario sobre Qwen3.5-0.8B), y el artefacto no publica pesos que permitan una comparacion objetiva.

## Limitaciones y advertencias

- El repositorio no contiene ficheros de pesos: no es un modelo desplegable tal cual, sino un kit de estudio con scripts y recibos.
- Cero descargas y cero likes en el momento de la auditoria; la card indica que esto es esperado para artefactos internos de linaje, pero implica ausencia de validacion externa.
- No se declaran idiomas soportados, por lo que no se puede garantizar calidad en castellano ni en ningun otro idioma.
- No se documentan sesgos conocidos, riesgo de alucinacion ni evaluaciones de seguridad.
- La licencia apache-2.0 permite uso comercial del artefacto, pero el modelo base Qwen3.5-0.8B tiene su propia licencia que debe verificarse por separado antes de produccion.
- El adaptador esta etiquetado como "study" y "training": no hay evidencia de que haya superado una fase de validacion para uso en produccion.
- La fecha de creacion (2026-11-26) y la de auditoria (2026-12-06) son posteriores a la fecha actual de redaccion de esta ficha; conviene tratar las marcas temporales con cautela.
- No se especifican hiperparametros del LoRA (rango, alpha, modulos objetivo), lo que dificulta la reproducibilidad sin inspeccionar los scripts del repositorio.

## Enlaces

- Hugging Face: https://huggingface.co/SZLHOLDINGS/szl-triage-qwen3.5-0.8b-lora-study5
- Modelo base: https://huggingface.co/unsloth/Qwen3.5-0.8B
- Recibos de auditoria (referenciados en la card): SZLHOLDINGS/wave-logs, ruta mesh/2026-12-06/ouroboros/lap105-model-audit/ (no se proporciona URL directa)
- Paper, blog, repositorio o demo adicionales: no disponibles en la informacion proporcionada.

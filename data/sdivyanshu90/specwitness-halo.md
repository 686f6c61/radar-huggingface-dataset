# sdivyanshu90/specwitness-halo

## Resumen

SpecWitness-halo es un adaptador LoRA de tipo PEFT desarrollado por el usuario sdivyanshu90 para la competicion White Circle Halo. Se construye sobre el modelo base Qwen/Qwen3-4B-Instruct-2507 y esta especializado en una tarea muy concreta: predecir la salida esperada y el identificador de regla (rule ID) para un conjunto de tres entradas bajo un requisito revisado, dentro de un flujo de deteccion de regresiones en software.

El adaptador no funciona de forma autonoma: la model card indica que un verificador separado ejecuta el programa candidato y comprueba la witness propuesta contra una referencia. Por tanto, SpecWitness-halo actua como generador de aserciones o witnesses que despues se validan externamente. El entrenamiento se realizo con la herramienta Halo, con rango 64, alpha 128, learning rate 5e-5 y 216 pasos de optimizador sobre 864 conversaciones de entrenamiento.

La relevancia del modelo es acotada pero clara: en tareas de testing de software con requisitos cortos, deterministas y acotados, el adaptador mejora sustancialmente la deteccion de regresiones frente al modelo base (83,3 % frente a 26,7 % en el conjunto held-out) y reduce los falsos positivos (13,2 % frente a 37,2 %). No obstante, se trata de un artefacto experimental de competicion, sin licencia declarada ni idiomas especificados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder-only Qwen3-4B-Instruct-2507 |
| Parametros totales | no disponible (adaptador LoRA; el base tiene 4B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (heredada del base Qwen3-4B-Instruct-2507) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (adaptador PEFT) |
| Rango LoRA | 64 |
| Alpha LoRA | 128 |
| Learning rate | 0,00005 |
| Pasos de optimizador | 216 |
| Semilla de entrenamiento | 73 |
| Revision del modelo base | cdbee75f17c01a7cc42f958dc650907174af0554 |
| Tamano del repo | 0,3 GB |

## Arquitectura y entrenamiento

El adaptador emplea LoRA (Low-Rank Adaptation) con rango 64 y alpha 128 sobre el modelo Qwen3-4B-Instruct-2507, un transformer decoder-only de 4 mil millones de parametros. El entrenamiento se ejecuto con la herramienta Halo en una sola pasada sobre 864 conversaciones de entrenamiento, con un learning rate de 5e-5, 216 pasos de optimizador y semilla 73. No se especifica la composicion del dataset ni si hubo etapas de RLHF o DPO.

La innovacion principal no reside en la arquitectura, sino en el flujo de trabajo: el adaptador genera propuestas de witness (salida esperada mas rule ID) que un verificador independiente contrasta ejecutando el programa candidato contra una referencia. El metodo asume requisitos cortos, deterministas y acotados con comprobaciones de referencia ejecutables, y trata las aserciones generadas como propuestas sujetas a validacion. La model card advierte que la mejora registrada se refiere al flujo publico de tres sondas y a la distribucion de desarrollo evaluada.

## Capacidades

- Generacion de texto orientada a la prediccion de salidas esperadas y rule IDs en tareas de testing de software.
- Deteccion de regresiones en implementaciones de codigo bajo requisitos revisados.
- Generacion de witnesses o aserciones candidatas para validacion externa.
- Razonamiento de un solo paso sobre requisitos cortos y deterministas (no se documenta razonamiento multi-paso ni modo thinking).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes: no disponible de forma nativa; el flujo depende de un verificador externo.
- Capacidades multilingues: no documentadas.
- Capacidades de vision o audio: no disponibles.

## Casos de uso

- Deteccion de regresiones en CI/CD: el adaptador puede integrarse como generador de witnesses en pipelines que ejecutan tests contra una referencia, señalando implementaciones que violan un requisito revisado. Su tasa de deteccion del 83,3 % en el conjunto held-out lo hace util como filtro previo a revision humana.
- Testing de requisitos acotados en dominios verticales: la evaluacion held-out incluye tareas de museo y alquiler, lo que sugiere aplicabilidad a logica de negocio con reglas cortas y deterministas.
- Generacion de aserciones para revision humana: dado que las witnesses se tratan como propuestas, el modelo encaja en flujos donde un ingeniero valida las aserciones antes de incorporarlas a la suite de tests.
- Triaje de falsos positivos: con una tasa de falsa acusacion del 13,2 % frente al 37,2 % del base, puede usarse para priorizar que implementaciones correctas requieren inspeccion adicional.
- Prototipado de harness de verificacion: sirve como componente generador en experimentos que combinan un LLM con un ejecutor de referencia para validar programas candidatos.
- Investigacion en testing asistido por LLM: util como punto de comparacion reproducible (semilla 73, configuracion LoRA documentada) en estudios sobre deteccion de regresiones con modelos pequenos.

## Benchmarks y rendimiento

| Conjunto | Metrica | SpecWitness-halo | Base Qwen3-4B-Instruct-2507 |
|---|---|---|---|
| Desarrollo (3 semillas) | Regresiones detectadas | 269/288 | 128/288 |
| Desarrollo (3 semillas) | Falsas acusaciones | 11/144 | 108/144 |
| Held-out museo y alquiler (3 semillas) | Regresiones detectadas | 480/576 (83,3 %) | 154/576 (26,7 %) |
| Held-out museo y alquiler (3 semillas) | Falsas acusaciones | 38/288 (13,2 %) | 107/288 (37,2 %) |

La model card indica ademas que un comparador de reemplazo literal resolvio las tareas de desarrollo, lo que acota el valor anadido del adaptador al conjunto held-out y al flujo de tres sondas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; al tratarse de un adaptador LoRA sobre un modelo de 4B, los requisitos son los del base mas el adaptador (repo de 0,3 GB).
- GPU recomendadas: no disponibles en la informacion proporcionada.
- Cabe en GPU de consumo: previsiblemente si, al ser un base de 4B, pero no se confirma en la documentacion.
- Opciones de despliegue: la libreria declarada es PEFT; no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SpecWitness-halo | Adaptador LoRA sobre 4B | no disponible | Deteccion de regresiones via witnesses | no disponible | Hugging Face (0 descargas) |
| Qwen/Qwen3-4B-Instruct-2507 (base) | 4B | no disponible | Instruccion general | no disponible en esta ficha | Hugging Face |
| Comparador de reemplazo literal | no aplica | no aplica | Baseline determinista para las tareas de desarrollo | no disponible | Referenciado en la model card |

No se dispone de datos de benchmarks de modelos alternativos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- El metodo asume requisitos cortos, deterministas y acotados con comprobaciones de referencia ejecutables; fuera de ese regimen no hay garantias.
- Las aserciones generadas deben tratarse como propuestas y validarse con un verificador externo; el adaptador no ejecuta codigo por si mismo.
- La mejora documentada se refiere al flujo publico de tres sondas y a la distribucion de desarrollo y held-out evaluada; no se generaliza a otros dominios sin validacion.
- Tasa de falsa acusacion del 13,2 % en held-out: puede marcar implementaciones correctas como regresivas.
- Licencia no disponible: no se puede confirmar el uso comercial.
- Idiomas no especificados.
- Modelo con 0 descargas y 0 likes: sin validacion por parte de la comunidad.
- Sin datos publicados sobre sesgos, alucinacion fuera de dominio, cuantizacion o latencia.
- Artefacto de competicion (whitecircle-halo-competition) sin documentacion de mantenimiento posterior.

## Enlaces

- Hugging Face: https://huggingface.co/sdivyanshu90/specwitness-halo
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Repositorio de PEFT: https://github.com/huggingface/peft
- No se han encontrado otros enlaces (papers, blogs, demos) en la informacion disponible.

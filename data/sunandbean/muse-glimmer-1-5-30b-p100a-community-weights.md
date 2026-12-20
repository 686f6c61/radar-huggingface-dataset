# sunandbean/muse-glimmer-1.5-30b-p100a-community-weights

## Resumen

Muse Glimmer 1.5 30B para una P100a es un conjunto de pesos cuantizados y adaptados especificamente al hardware Tenstorrent Blackhole P100a, derivado de los checkpoints base `meta-models/Muse-Glimmer-1.5-30B` y `meta-models/Muse-Glimmer-1.5-30B-assistant`. No se trata de un checkpoint de Transformers ni de una publicacion en precision completa: el autor (sunandbean) lo distribuye como un port comunitario independiente, no oficial de Meta ni de Tenstorrent, con 580 ficheros de pesos en el directorio `weights/` y un tamano total de repositorio de 27,5 GB.

El modelo resuelve un problema muy concreto: ejecutar un modelo de 30B de parametros sobre una unica tarjeta Tenstorrent Blackhole P100a mediante el stack TTNN, aplicando cuantizacion agresiva por bloques (BFP8 en atencion y salida, BFP4 en el MLP, BF16 en vision y cache clave/valor) para encajar en la memoria y el ancho de banda del acelerador. Es relevante para desarrolladores que trabajan con hardware no-GPU y necesitan un modelo de lenguaje grande con capacidad multimodal y de asistente, pero debe tratarse como un artefacto experimental de comunidad, sin garantia de paridad numerica con los pesos originales.

La arquitectura subyacente corresponde a un transformer de 52 capas segun la model card, con componentes de vision y un modelo asistente (draft) separado que sugiere un esquema de decodificacion especulativa. La licencia declarada es Apache 2.0, aunque el propio autor remite a las licencias y politicas de uso de los directorios `target/` y `draft/`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de 52 capas con componente de vision y modelo asistente (draft) para decodificacion especulativa; port a TTNN para Tenstorrent Blackhole P100a |
| Parametros totales | 30B (segun el nombre del modelo base; no se detalla desglose) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BFP8 (atencion, salida y asistente), BFP4 (MLP), BF16 (vision, cache clave/valor y proyecciones seleccionadas del asistente) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (con licencias y politicas adicionales en `target/` y `draft/`) |
| Formato de pesos | safetensors, 580 ficheros en `weights/`; verificacion mediante `setup/weights.sha256` |

## Arquitectura y entrenamiento

La informacion disponible indica que el modelo base es un transformer de 52 capas con un modulo de vision integrado y un modelo asistente independiente (`Muse-Glimmer-1.5-30B-assistant`), lo que apunta a un esquema de generacion con draft model para decodificacion especulativa. El port aplica precisiones mixtas especificas por componente: BFP8 para las proyecciones de atencion y la cabeza de salida, BFP4 para las capas MLP, y BF16 para el codificador de vision y la cache clave/valor. El asistente usa BFP8 con algunas proyecciones en BF16.

No se han publicado en la informacion disponible datos sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo fases de RLHF, DPO o ajuste por instrucciones. Tampoco se detalla el mecanismo exacto de decodificacion especulativa ni la implementacion concreta de atencion. El autor advierte explicitamente que no debe asumirse paridad con los checkpoints originales, dado que la cuantizacion BFP4 en el MLP y BFP8 en atencion introducen degradacion numerica respecto a los pesos en precision completa.

## Capacidades

- Generacion de texto y razonamiento en un modelo de 30B de parametros, sujeto a la degradacion introducida por la cuantizacion BFP4/BFP8.
- Procesamiento multimodal: la presencia de un componente de vision en BF16 indica soporte de entrada de imagenes, aunque no se detallan tareas concretas (VQA, captioning, OCR).
- Modo asistente mediante el modelo draft `Muse-Glimmer-1.5-30B-assistant`, orientado a acelerar la generacion con decodificacion especulativa.
- Capacidad de sugerir llamadas a herramientas: la model card advierte que las llamadas a herramientas sugeridas por el modelo nunca deben ejecutarse sin revision humana, lo que implica que el modelo puede emitir ese tipo de salida.
- Soporte multilingue: no disponible en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso: no confirmadas explicitamente en la model card.

## Casos de uso

- Inferencia en hardware Tenstorrent Blackhole P100a: el caso de uso principal es ejecutar un modelo de 30B sobre una unica tarjeta P100a usando el port comunitario y el stack TTNN, aprovechando la cuantizacion BFP4/BFP8 para reducir la huella de memoria.
- Evaluacion de cuantizacion en aceleradores no-GPU: investigadores pueden comparar la calidad de salida del port frente al checkpoint original para medir el impacto de BFP4 en el MLP y BFP8 en atencion.
- Procesamiento de imagenes con descripcion textual: el componente de vision en BF16 permite tareas de captioning o respuesta a preguntas sobre imagenes, siempre que el pipeline del port lo exponga.
- Generacion asistida con draft model: el modelo asistente permite experimentar con decodificacion especulativa para reducir la latencia de generacion en el acelerador.
- Prototipado de asistentes con revision humana de acciones: el modelo puede proponer llamadas a herramientas en flujos donde un humano valida cada accion antes de ejecutarla, tal como recomienda el autor.
- Investigacion sobre ports comunitarios a hardware especializado: el repositorio sirve como referencia para estudiar el proceso de conversion de pesos safetensors a formatos TTNN con precisiones mixtas y verificacion de integridad por SHA-256.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor no reporta metricas de MMLU, HumanEval, GSM8K ni de latencia o throughput, y advierte que no debe asumirse paridad con los checkpoints originales.

## Requisitos de hardware

- Hardware objetivo: una tarjeta Tenstorrent Blackhole P100a, con el stack TTNN y el port comunitario `tt-muse-glimmer-p100a`.
- VRAM estimada: no disponible; el repositorio ocupa 27,5 GB en disco, pero no se especifica el consumo en memoria del dispositivo durante la inferencia.
- GPU recomendadas: no aplica; el artefacto es especifico para Tenstorrent Blackhole P100a y no es un checkpoint de Transformers ejecutable directamente en GPU NVIDIA o AMD.
- Cabe en GPU consumer: no, al menos no en el formato distribuido, que depende de TTNN y del hardware P100a.
- Opciones de despliegue: port comunitario `https://github.com/SunandBean/tt-muse-glimmer-p100a` con instrucciones de lanzamiento protegidas; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.
- Requisito operativo: mantener intactos los 580 ficheros de `weights/` y verificar su integridad con `setup/weights.sha256`; el repositorio no incluye runtime ni imagen de proveedor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Hardware objetivo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse Glimmer 1.5 30B P100a (este) | 30B | no disponible | Tenstorrent Blackhole P100a (TTNN) | Apache 2.0 | Port comunitario, 0 descargas, 0 likes |
| Muse-Glimmer-1.5-30B (base) | 30B | no disponible | GPU generica (checkpoint original) | no disponible | Checkpoint de referencia en `meta-models/` |
| Muse-Glimmer-1.5-30B-assistant (draft) | no disponible | no disponible | GPU generica / asistente | no disponible | Checkpoint de referencia en `meta-models/` |

No se dispone de datos de rendimiento comparativo entre el port y los checkpoints originales, ni de modelos de terceros equivalentes en el mismo hardware.

## Limitaciones y advertencias

- No es un checkpoint de Transformers ni una publicacion en precision completa; no puede cargarse con `AutoModel` estandar.
- La cuantizacion BFP4 en el MLP y BFP8 en atencion y salida degrada la calidad respecto al modelo original; el autor prohibe asumir paridad.
- El port es independiente y comunitario: no es una publicacion oficial de Meta ni de Tenstorrent.
- El repositorio no incluye runtime ni imagen de proveedor; requiere el port `tt-muse-glimmer-p100a` y sus instrucciones de lanzamiento.
- Los 580 ficheros de `weights/` no deben modificarse ni tratarse como archivos temporales; la integridad debe comprobarse con `setup/weights.sha256`.
- Las salidas del modelo pueden ser incorrectas y las llamadas a herramientas sugeridas nunca deben ejecutarse sin revision humana.
- Deben revisarse las licencias y politicas de uso de `target/` y `draft/`, ademas de `NOTICE`, `CHANGES.md` y `PROVENANCE.json`, antes de cualquier uso en produccion.
- No hay informacion sobre sesgos, idiomas soportados ni longitud de contexto.
- El repositorio registra 0 descargas y 0 likes, por lo que no existe validacion de la comunidad sobre su funcionamiento.

## Enlaces

- Hugging Face: https://huggingface.co/sunandbean/muse-glimmer-1.5-30b-p100a-community-weights
- Port comunitario: https://github.com/SunandBean/tt-muse-glimmer-p100a
- Modelo base: `meta-models/Muse-Glimmer-1.5-30B` (referencia en la model card; no se proporciona URL directa)
- Modelo asistente: `meta-models/Muse-Glimmer-1.5-30B-assistant` (referencia en la model card; no se proporciona URL directa)

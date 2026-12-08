# rimperion/amber-harbor

## Resumen

Amber Harbor es un modelo de lenguaje publicado en Hugging Face por el usuario rimperion bajo licencia Apache 2.0. El repositorio contiene pesos en formato safetensors con un total de 8.392.695.024 parametros (aproximadamente 8,4 mil millones), lo que lo situa en la categoria de modelos de tamano medio, comparables en orden de magnitud a la familia Qwen3 de 8B o a Llama 3.1 8B. El tag `qwen3_5` sugiere que la arquitectura deriva de la familia Qwen3.5, aunque el autor no lo documenta explicitamente.

La model card publicada es practicamente vacia: unicamente declara la licencia Apache 2.0 y no incluye informacion sobre arquitectura, datos de entrenamiento, capacidades, idiomas ni benchmarks. El repositorio requiere `custom_code`, lo que implica que la carga del modelo depende de codigo Python incluido en el propio repo y no solo de la implementacion estandar de Transformers.

Por tanto, esta ficha se limita a los datos verificables del repositorio (parametros, tamano, licencia, formato) y marca como "no disponible" todo aquello que el autor no ha publicado. Es relevante ahora unicamente como objeto de evaluacion preliminar: sin model card ni benchmarks, su adopcion en produccion requiere una validacion manual por parte del equipo que lo integre.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (tag `qwen3_5`; requiere `custom_code`) |
| Parametros totales | 8.392.695.024 (~8,4 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (solo se publican pesos safetensors; no hay GGUF en el repo) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 16,8 GB) |

## Arquitectura y entrenamiento

No se ha publicado informacion sobre la arquitectura interna, el numero de capas, la dimension del modelo, el mecanismo de atencion ni el tokenizador. El unico indicio es el tag `qwen3_5`, que apunta a una base de la familia Qwen3.5, y la presencia de `custom_code`, que obliga a ejecutar el modelo con el codigo empaquetado en el repositorio (habitual en arquitecturas modificadas o experimentales que no estan integradas en Transformers).

Tampoco hay datos sobre el corpus de entrenamiento (numero de tokens, composicion, proporciones de codigo, matematicas o multilingue), ni sobre si se aplicaron fases de ajuste supervisado, RLHF o DPO. No se documentan innovaciones tecnicas como decodificacion especulativa, atencion lineal o modos de razonamiento extendido. Toda esta seccion queda como no disponible.

## Capacidades

- Generacion de texto: capacidad esperable por el tipo de modelo, pero no documentada por el autor.
- Razonamiento y matematicas: no disponible.
- Generacion de codigo: no disponible.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Capacidades especiales (vision, audio, modo thinking): no disponible.
- Carga personalizada: requiere el codigo `custom_code` del repositorio para instanciar el modelo.

## Casos de uso

Dado que el autor no documenta capacidades ni rendimiento, los casos de uso deben considerarse hipotesis a validar con evaluaciones propias antes de cualquier despliegue:

- Prototipado interno de asistentes conversacionales: el tamano de 8,4 B permite ejecutarlo en una GPU de gama alta consumer, lo que facilita experimentar con un asistente de texto en entornos de desarrollo sin coste de API.
- Evaluacion comparativa frente a Qwen3 8B y Llama 3.1 8B: util para equipos que quieran medir si la base `qwen3_5` aporta mejoras en tareas concretas (resumen, clasificacion, extraccion) antes de adoptarla.
- Generacion de codigo en pipelines internos: solo si las pruebas propias confirman calidad suficiente; el modelo no documenta soporte de tool calling ni evaluaciones tipo HumanEval.
- Fine-tuning sobre dominio especifico: con 8,4 B de parametros y licencia Apache 2.0, es candidato razonable para ajuste con LoRA o QLoRA sobre datos propios (legal, sanitario, atencion al cliente) sin restricciones de uso comercial.
- Investigacion sobre arquitecturas derivadas de Qwen: el tag `qwen3_5` y el `custom_code` lo hacen interesante para estudiar variantes de la familia y comparar comportamiento.
- Despliegue on-premise con requisitos de privacidad: al ser pesos abiertos y licencia permisiva, puede alojarse en infraestructura propia para procesar datos sensibles sin salida a terceros.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada en FP16/BF16: aproximadamente 16,8 GB solo para pesos (coincide con el tamano del repo), mas overhead de activaciones y cache KV; en la practica se recomienda 24 GB o mas.
- VRAM estimada en cuantizacion de 8 bits: en torno a 8-9 GB para pesos; en 4 bits, en torno a 4-5 GB, aunque el repo no publica versiones GGUF y habria que generarlas con llama.cpp o similar.
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 4090 (24 GB) para FP16; RTX 3090/4080 para cuantizaciones de 8 bits.
- Cabe en GPU consumer: si, en RTX 4090 en FP16 con contexto moderado, y en GPUs de 12-16 GB con cuantizacion.
- Opciones de despliegue: vLLM o TGI requeririan soporte para el `custom_code`; alternativas mas directas son `transformers` con `trust_remote_code=True` o la conversion a GGUF para llama.cpp/Ollama.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Amber Harbor (rimperion) | ~8,4 B | no disponible | Apache 2.0 | Hugging Face, requiere custom_code |
| Qwen3 8B | ~8 B | no disponible en esta ficha | Apache 2.0 (segun variante) | Hugging Face, integrado en Transformers |
| Llama 3.1 8B | ~8 B | 128 K | Llama 3.1 Community License | Hugging Face, integrado en Transformers |
| Mistral 7B | ~7,2 B | 32 K | Apache 2.0 | Hugging Face, integrado en Transformers |

La comparativa se limita a parametros y licencia porque Amber Harbor no publica contexto, benchmarks ni idiomas. Frente a las alternativas, su principal desventaja es la falta de documentacion y la dependencia de `custom_code`; su ventaja es la licencia Apache 2.0 sin restricciones adicionales.

## Limitaciones y advertencias

- Model card practicamente vacia: no hay informacion sobre sesgos, datos de entrenamiento ni evaluaciones de seguridad.
- Riesgo de alucinacion desconocido: sin benchmarks ni evaluaciones publicadas no puede estimarse la fiabilidad factual.
- Idiomas y contexto no documentados: no puede asumirse soporte multilingue ni una ventana concreta.
- Dependencia de `custom_code`: la carga exige `trust_remote_code=True`, lo que implica ejecutar codigo del autor; conviene auditar el repositorio antes de usarlo.
- Sin versiones cuantizadas oficiales: habria que generarlas, con el riesgo de degradacion no medida.
- Trazabilidad limitada: cero descargas y cero likes en el momento de la consulta, sin historial de uso que respalde su calidad.
- Licencia Apache 2.0: permite uso comercial, pero no exime de validar el comportamiento del modelo en el dominio de aplicacion.

## Enlaces

- Hugging Face: https://huggingface.co/rimperion/amber-harbor
- No se han encontrado papers, blogs, repositorios adicionales ni demos en la informacion disponible.

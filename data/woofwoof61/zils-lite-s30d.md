# woofwoof61/zils-lite-s30d

## Resumen

Zils d3-lite body es un modelo de lenguaje de 853 millones de parametros publicado por el usuario woofwoof61 en Hugging Face. No se trata de un modelo entrenado desde cero, sino de una extraccion de los pesos de lenguaje y vision sin modificar del modelo newsbang/adjudex-0.8b-v5, que a su vez es un fine-tune de Qwen/Qwen3.5-0.8B. La model card lo describe explicitamente como un "body" (cuerpo) enviado a un pool de la subnet 127 de Zils, un entorno de tipo subnet descentralizada.

El interes tecnico del artefacto es limitado pero concreto: se distribuye como pieza intercambiable para un sistema que ejecuta cada cuerpo con su propia capa de respuesta ("answer layer") fijada por el pool. Por eso el autor elimina el readout original del modelo base y solo conserva el tronco. Esto lo convierte en un componente para pipelines de evaluacion o composicion de modelos, no en un asistente listo para usar.

La relevancia practica deriva de su linaje: al descender de Qwen3.5-0.8B, hereda la arquitectura y el preentrenamiento de esa familia, con licencia Apache-2.0 y pesos en safetensors. Cualquier uso directo requerira anadir una cabeza de lenguaje compatible, ya que el repositorio no incluye la capa de salida original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen3.5-0.8B, segun linaje declarado) |
| Parametros totales | 852.985.920 |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors sin cuantizar en el repo) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |
| Tamano del repositorio | 1,7 GB |
| Modelo base | newsbang/adjudex-0.8b-v5 (revision 53e4e12b852138998671c32525f055858e2ad160) |
| Linaje | Qwen/Qwen3.5-0.8B |
| Modadalidades | texto y vision (pesos de lenguaje y vision sin modificar) |

## Arquitectura y entrenamiento

El modelo no incorpora entrenamiento propio: la model card indica que los pesos de lenguaje y vision son los de newsbang/adjudex-0.8b-v5 sin cambios. Ese modelo base es un fine-tune de Qwen/Qwen3.5-0.8B, por lo que la arquitectura subyacente corresponde a la familia Qwen3.5 en su variante de 0,8 mil millones de parametros, un transformer decoder-only con componentes de vision segun la descripcion del autor.

La unica modificacion respecto al base es la eliminacion del readout (la capa de salida o cabeza de lenguaje). El autor justifica que el pool de la subnet 127 de Zils ejecuta cada cuerpo con su propia capa de respuesta fijada, de modo que el readout del modelo original no seria util. No se documentan datos de entrenamiento, numero de tokens, composicion del dataset ni fases de RLHF o DPO para este artefacto, porque no se ha realizado ningun ajuste sobre el.

## Capacidades

- Generacion de texto y razonamiento: potencialmente heredadas de Qwen3.5-0.8B, pero no verificables en este repositorio al faltar la cabeza de salida.
- Vision: el autor declara que los pesos de vision estan incluidos y sin modificar.
- Tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Modo thinking: no disponible.
- Uso como cuerpo intercambiable en el pool d3-lite de la subnet 127 de Zils: capacidad principal declarada por el autor.

## Casos de uso

- Composicion de modelos en la subnet Zils: el artefacto se carga como cuerpo y se le acopla la capa de respuesta fijada por el pool, lo que permite evaluar el tronco de forma aislada frente a otros cuerpos.
- Investigacion sobre extraccion de readouts: util para estudiar como cambia el comportamiento de un modelo al sustituir su cabeza de lenguaje por otra, manteniendo constantes los pesos del tronco.
- Base para fine-tuning ligero: al estar en safetensors y bajo Apache-2.0, sirve como punto de partida para adaptar el tronco de Qwen3.5-0.8B a tareas concretas sin partir del modelo completo.
- Experimentos de vision-lenguaje: los pesos de vision declarados permiten probar pipelines multimodales sobre un tronco pequeno de 853 millones de parametros.
- Reproducibilidad de linaje: util para auditar la cadena Qwen3.5-0.8B, adjudex-0.8b-v5 y este derivado, comparando pesos y verificando que la unica diferencia es la ausencia del readout.
- Despliegue en entornos con recursos limitados: con 853 millones de parametros y 1,7 GB en safetensors, el tronco cabe en GPU de consumo una vez anadida una cabeza compatible y aplicada cuantizacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 1,7 GB en safetensors en precision original; en fp16 se situaria en torno a 1,7 GB de pesos mas overhead de activaciones, y en cuantizaciones de 8 o 4 bits aproximadamente la mitad o un cuarto de esa cifra, aunque el autor no publica recetas de cuantizacion.
- GPU recomendadas: no disponible; por tamano, una GPU de consumo con 8 GB o mas seria suficiente para el tronco en fp16.
- Cabe en GPU de consumo: si, por el numero de parametros, siempre que se anada una cabeza de lenguaje compatible.
- Opciones de despliegue: al no incluir readout, no es cargable directamente en vLLM, llama.cpp, Ollama o TGI sin trabajo previo de reconstruccion del modelo.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Zils d3-lite body (este) | 852.985.920 | no disponible | Apache-2.0 | Pesos sin readout, safetensors |
| newsbang/adjudex-0.8b-v5 | no disponible | no disponible | Apache-2.0 | Modelo completo con readout |
| Qwen/Qwen3.5-0.8B | ~0,8 mil millones | no disponible | no disponible en la informacion | Modelo completo |

La comparacion con alternativas de la misma categoria no puede completarse con datos de rendimiento porque no se han publicado benchmarks para este artefacto ni se dispone de cifras del modelo base en la informacion proporcionada.

## Limitaciones y advertencias

- El repositorio no incluye la capa de salida original, por lo que el modelo no genera texto de forma directa sin anadir un readout compatible.
- No se documentan sesgos conocidos, pero al heredar el preentrenamiento de Qwen3.5-0.8B arrastra los sesgos de ese corpus, no auditados en esta ficha.
- Riesgo de alucinacion: no evaluado para este artefacto; no hay benchmarks ni evaluaciones publicadas.
- Idiomas soportados no declarados; el comportamiento multilingue depende del modelo base y no esta verificado.
- La licencia Apache-2.0 permite uso comercial, pero el autor remite a LICENSE y NOTICE del repositorio para las atribuciones de los pesos originales.
- El modelo esta vinculado a un pool concreto de la subnet 127 de Zils; su utilidad fuera de ese entorno es limitada y requiere trabajo de integracion.
- No hay informacion sobre la longitud de contexto efectiva ni sobre el estado de los pesos de vision mas alla de la declaracion del autor.

## Enlaces

- Hugging Face: https://huggingface.co/woofwoof61/zils-lite-s30d
- Modelo base: https://huggingface.co/newsbang/adjudex-0.8b-v5
- Modelo de origen del linaje: https://huggingface.co/Qwen/Qwen3.5-0.8B

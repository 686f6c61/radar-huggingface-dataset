# Xylolabs/Nanbeige4.3-3B-Uncensored-EXL3-4.0bpw

## Resumen

Nanbeige4.3-3B-Uncensored-EXL3-4.0bpw es una cuantizacion de 4 bits en formato EXL3 (ExLlamaV3) del modelo Nanbeige4.3-3B, realizada por el usuario Xylolabs y publicada bajo licencia Apache 2.0. El modelo base pertenece a la familia Nanbeige 4.3, una serie de modelos de texto en la escala de 3.000 millones de parametros orientada a generacion de texto y conversacion. La variante "Uncensored" implica que se ha reducido o eliminado el filtrado de contenido del modelo original, y la cuantizacion EXL3 a 4,0 bits por peso reduce el espacio en disco y la memoria necesaria para inferencia.

El repositorio ocupa 3,0 GB y esta empaquetado para la libreria exllamav3, con pesos en safetensors y codigo de definicion personalizado (`custom_code`). Segun los metadatos del Hub, el numero de parametros del checkpoint es de 1.490.816.256, muy por debajo de los 3.000 millones que sugiere el nombre: esta cifra refleja el numero de parametros almacenados o activos en el artefacto cuantizado, no el total del modelo base, y debe tomarse con cautela.

Su relevancia practica es limitada y muy especifica: se trata de un artefacto recien creado (1 de enero de 2027), con cero descargas y cero likes en el momento de la consulta, y con acceso restringido mediante condiciones de uso. Resulta util unicamente para usuarios que quieran ejecutar una variante sin censura de Nanbeige 4.3-3B en GPUs con poca VRAM usando el ecosistema ExLlamaV3.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (heredada del modelo base Nanbeige4.3-3B); detalles concretos no disponibles |
| Parametros totales | No disponible (los metadatos del Hub indican 1.490.816.256 parametros en el checkpoint cuantizado) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | EXL3 a 4,0 bits por peso (4.0bpw), formato de cuantizacion de ExLlamaV3 |
| Idiomas soportados | No disponible (el campo de idiomas del Hub esta vacio; el nombre "Nanbeige" sugiere orientacion a chino e ingles, sin confirmar) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (cuantizados EXL3), libreria exllamav3, requiere `custom_code` |
| Tamano del repositorio | 3,0 GB |
| Modelo base | Nanbeige/Nanbeige4.3-3B |
| Acceso | Restringido (gated): requiere aceptar condiciones en Hugging Face |
| Tipo de artefacto | Cuantizacion de terceros, variante "Uncensored" |

## Arquitectura y entrenamiento

No hay informacion publicada en los metadatos disponibles sobre la arquitectura interna del modelo base Nanbeige4.3-3B: no se detalla si emplea atencion completa, atencion lineal, decodificacion especulativa, ni el numero de capas, dimensiones o cabezas de atencion. La etiqueta `nanbeige` y la referencia al modelo base indican que se trata de una variante de la familia Nanbeige, del ecosistema de modelos abiertos chinos, pero no se han proporcionado datos concretos de la ficha del modelo.

Tampoco se dispone de informacion sobre el corpus de entrenamiento (numero de tokens, composicion del dataset, fases de preentrenamiento y ajuste) ni sobre el uso de tecnicas de alineacion como RLHF, DPO o instruccion supervisada. La naturaleza "Uncensored" del modelo indica que, en alguna fase, se modifico el comportamiento del modelo base para reducir rechazos de contenido, pero no se especifica el metodo (ajuste con datos sin filtro, abliteracion, merge de pesos u otra tecnica).

En cuanto al proceso de cuantizacion, el artefacto emplea el formato EXL3 de ExLlamaV3 a 4,0 bits por peso, una cuantizacion de tipo vectorial (vector quantization) disenada para preservar calidad a baja precision. Se desconoce la calibracion utilizada, el grupo de cuantizacion o si se aplico cuantizacion mixta por capas.

## Capacidades

- Generacion de texto y conversacion multi-turno, segun la etiqueta `conversational` del Hub.
- Comportamiento menos restrictivo que el modelo base: al ser una variante "Uncensored", el modelo tiende a rechazar menos peticiones de contenido sensible. No hay documentacion que detalle el alcance exacto.
- Razonamiento, generacion de codigo, matematicas, soporte de tool calling o de agentes: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible; no se declaran idiomas en la ficha.
- Capacidades especiales (modo thinking, vision, audio): no disponible.
- Compatibilidad con el runtime ExLlamaV3 para inferencia cuantizada, gracias al formato EXL3 y al `custom_code` del repositorio.

## Casos de uso

- Inferencia en GPU de consumo con VRAM limitada: al estar cuantizado a 4,0 bpw con un repositorio de 3,0 GB, el modelo puede cargarse en tarjetas de 8-12 GB con holgura para el contexto, lo que permite ejecutar un modelo conversacional localmente sin depender de la nube.
- Chat local y asistentes personales sin censura: la variante "Uncensored" esta orientada a usuarios que quieren conversaciones sin filtros para roleplay o exploracion creativa, ejecutando el modelo con ExLlamaV3 en su propio equipo.
- Prototipado rapido de aplicaciones conversacionales: con un modelo de ~1,5 millones de parametros suministrados en el checkpoint (según metadatos) y 3,0 GB de peso, se puede iterar en una estacion de trabajo mono-GPU antes de mover el desarrollo a un modelo mayor.
- Pipeline de generacion de texto especulativa: la cuantizacion EXL3 de ExLlamaV3 esta disenada para servir de modelo borrador o de modelo completo en configuraciones de decodificacion especulativa dentro del mismo runtime, lo que reduce latencia en servidores pequeños.
- Evaluacion de seguridad y red-teaming: al ser una variante explicitamente sin censura, es un candidato para comparar comportamiento con el modelo base y medir como cambian los rechazos ante peticiones sensibles.
- Despliegue en entornos aislados con requisitos de soberania de datos: al ser ejecutable en local con una licencia permisiva Apache 2.0, se puede integrar en infraestructura on-premise para tareas de generacion de texto sin exportar datos fuera.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Ni la ficha del artefacto en el Hub ni los metadatos adjuntos incluyen puntuaciones de MMLU, HumanEval, GSM8K, C-Eval ni similares, ni comparativas con el modelo base Nanbeige/Nanbeige4.3-3B.

## Requisitos de hardware

- VRAM estimada para inferencia: coherente con un repositorio de 3,0 GB en formato EXL3 a 4,0 bpw; un presupuesto orientativo de 4-6 GB de VRAM permitiria cargar los pesos con margen para la cache de contexto y activaciones, segun la longitud de secuencia. Este calculo no procede de datos oficiales.
- GPU recomendadas: no se especifican en la ficha; por tamano del checkpoint encajan GPUs consumer de 8 GB o mas (RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4080, RTX 4090) y GPUs de datacenter (A10, L4, A100, H100) ejecutandolo como modelo auxiliar o modelo borrador.
- Cabe en GPU consumer: previsiblemente si, en tarjetas con 8 GB o mas de VRAM, aunque no hay prueba oficial.
- Opciones de despliegue: ExLlamaV3 (runtime obligatorio por el formato EXL3 y el `custom_code`), tabbyAPI o servidores compatibles con ExLlamaV3. No es compatible de forma directa con llama.cpp, Ollama ni TGI, que no consumen pesos EXL3.
- Latencia y throughput estimados: no disponible. El modelo base tiene una etiqueta de cuantizacion 4-bit y fue subido el 1 de enero de 2027, sin datos medidos publicados.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Nanbeige4.3-3B-Uncensored-EXL3-4.0bpw | No disponible (1.490.816.256 en el checkpoint) | No disponible | EXL3 4,0 bpw | Apache 2.0 | Gated en Hugging Face |
| Nanbeige/Nanbeige4.3-3B (modelo base) | No disponible en la informacion | No disponible | No cuantizado (pesos completos) | No disponible | No indicada |
| Otras cuantizaciones EXL3 de Nanbeige 4.3-3B (p. ej. otros bpw) | No disponible | No disponible | EXL3 (varios bpw) | No disponible | No disponible |
| Modelos conversacionales de ~3B en formato GGUF con licencia permisiva | No disponible | No disponible | GGUF Q4 | Varía | No disponible |

No se dispone de comparativas de rendimiento con estos modelos en la informacion proporcionada. La diferencia clave frente al modelo base es el formato cuantizado EXL3 y la variante "Uncensored"; frente a cuantizaciones GGUF, el uso de ExLLamaV3 frente a llama.cpp.

## Limitaciones y advertencias

- Acceso restringido: el repositorio esta en estado gated y exige aceptar condiciones en Hugging Face antes de descargarlo, lo que complica la automatizacion de pipelines de descarga o despliegue.
- Sin evaluaciones: no hay benchmarks que cuantifiquen la perdida de calidad de la cuantizacion a 4,0 bpw ni los efectos del proceso de "Uncensored" sobre la precision del modelo.
- Alucinacion: al ser un modelo de tamano reducido (nombre "3B") y con cuantizacion agresiva, el riesgo de alucinacion en tareas de hechos y matematicas puede ser apreciable; no hay datos que lo cuantifiquen.
- Contenido sensible: la variante "Uncensored" puede generar textos que incumplan politicas de uso en contextos de produccion o regulados; hay que prever filtros o politicas de moderacion propias antes de exponerlo a usuarios finales.
- Compatibilidad: requiere la libreria exllamav3 y confianza en el codigo incluido en el repositorio (`custom_code`); no funciona con runtimes habituales como llama.cpp, Ollama o TGI.
- Idiomas y contexto: el campo de idiomas esta vacio y no se indica la ventana de contexto, lo que impide planificar aplicaciones que dependan de contexto largo o de un idioma concreto.
- Licencia: el artefacto declara Apache 2.0, pero no se especifican las condiciones de la variante "Uncensored" ni las del modelo base; se recomienda revisar los terminos del modelo original antes de uso comercial.
- Riesgo de procedencia: el autor es un tercero y el modelo cuenta con cero descargas y cero likes en el momento de la consulta; no hay evidencia de uso ni de validacion por la comunidad.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Xylolabs/Nanbeige4.3-3B-Uncensored-EXL3-4.0bpw
- Modelo base: https://huggingface.co/Nanbeige/Nanbeige4.3-3B

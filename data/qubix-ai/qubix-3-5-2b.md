# qubix-ai/qubix-3.5-2b

## Resumen

Qubix 3.5 2B es una distribucion en formato GGUF generada por qubix-ai a partir del modelo base Qwen/Qwen3.5-2B de Alibaba. No es un ajuste fino propio: la propia model card aclara que los pesos incluidos son una copia del modelo base Qwen3.5-2B, empaquetada para su ejecucion local mediante llama.cpp y llama-cpp-python. El repositorio ocupa 0,8 GB e incluye, ademas del archivo de pesos `Qubix3.5-2b.gguf`, un script `run.py` y un `requirements.txt` para arrancar un chat desde linea de comandos.

El modelo pertenece a la clase de 2B parametros, con 1.881.825.088 parametros totales segun los metadatos del Hub, y se distribuye bajo licencia Apache 2.0. La cuantizacion aplicada es IQ2_XXS, la variante mas agresiva en compresion del repositorio GGUF de origen, lo que reduce drasticamente el peso en disco a costa de precision numerica.

Su relevancia practica es acotada pero clara: ofrece un punto de entrada reproducible para ejecutar un modelo conversacional de la familia Qwen3.5 en hardware muy modesto, con un pipeline minimo listo para usar. Para evaluaciones serias conviene tener presente que el rendimiento real dependera del modelo base Qwen3.5-2B y de la perdida introducida por la cuantizacion a 2 bits.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (heredada del modelo base Qwen/Qwen3.5-2B; no se detalla en la informacion proporcionada) |
| Parametros totales | 1.881.825.088 (~1,88 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ2_XXS (variante mas pequena seleccionada del repositorio GGUF de origen); uso de imatrix segun los tags del Hub |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (archivo `Qubix3.5-2b.gguf`) |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna, los datos de entrenamiento ni el proceso de alineacion en la documentacion proporcionada. El modelo se presenta como una copia cuantizada del modelo base Qwen/Qwen3.5-2B, por lo que su arquitectura y su entrenamiento son los del modelo original de Alibaba, no descritos aqui. La model card indica explicitamente que el GGUF incluido no debe considerarse un ajuste fino de Qubix salvo que se fusionen o exporten pesos entrenados por Qubix.

El unico proceso tecnico documentado es la cuantizacion a IQ2_XXS con matriz de importancia (imatrix, segun los tags del repositorio), aplicada sobre el repositorio GGUF de origen. Esta tecnica asigna bits de forma no uniforme segun la importancia de cada peso, lo que permite comprimir el modelo hasta un archivo de aproximadamente 0,8 GB manteniendo un comportamiento aceptable en modelos pequenos. No se documentan innovaciones adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto conversacional en un unico turno y en varios turnos, con el pipeline `text-generation` declarado en el Hub.
- Ejecucion local mediante llama.cpp a traves de `llama-cpp-python`, con un runner de chat incluido (`run.py`).
- Compatibilidad con endpoints, segun el tag `endpoints_compatible` del Hub.
- Razonamiento, generacion de codigo, matematicas y capacidades multilingues: no disponibles de forma explicita en la informacion proporcionada; dependen del modelo base Qwen3.5-2B.
- Soporte de tool calling, function calling, agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multimodales (vision, audio) o modo de pensamiento: no disponibles en la informacion proporcionada.

## Casos de uso

- Prototipado rapido de asistentes conversacionales en local: el repositorio incluye `run.py` y `requirements.txt`, de modo que basta instalar una dependencia y ejecutar el script para tener un chat funcional sin infraestructura adicional.
- Pruebas de concepto en equipos sin GPU dedicada: al ocupar 0,8 GB en disco y ejecutarse con llama.cpp, el modelo puede correr en CPU en portatiles convencionales para validar flujos de producto antes de invertir en un modelo mayor.
- Generacion de texto de bajo coste en aplicaciones embebidas o de escritorio: el tamano reducido del GGUF permite integrarlo en herramientas locales donde no es viable cargar un modelo de 7B o superior.
- Evaluacion comparativa de cuantizaciones: al ser una variante IQ2_XXS conocida, sirve como punto de referencia para medir la perdida de calidad frente a cuantizaciones mayores del mismo modelo base.
- Educacion y aprendizaje sobre despliegue de modelos: el par de archivos `run.py` + GGUF es un ejemplo minimo de como cargar pesos GGUF con llama-cpp-python y construir un bucle de chat.
- Backend de demostraciones internas: el tag `endpoints_compatible` facilita exponer el modelo tras una interfaz compatible con endpoints para pruebas de integracion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. El repositorio ocupa 0,8 GB y la cuantizacion IQ2_XXS es de 2 bits, por lo que la huella de pesos es inferior a 1 GB; hay que sumar la memoria del contexto KV, cuyo tamano depende de la longitud de contexto, no documentada.
- GPU recomendadas: no disponibles. Al tratarse de un GGUF para llama.cpp, la ejecucion en CPU es viable y cualquier GPU consumer con suficiente memoria libre puede utilizarse como aceleracion opcional.
- Cabe en GPU consumer: si, en principio en cualquier GPU consumer moderna con al menos 1-2 GB de VRAM libre, aunque no se han publicado mediciones concretas por modelo.
- Opciones de despliegue: llama.cpp y llama-cpp-python (soportados explicitamente); Ollama, vLLM y TGI no se mencionan en la informacion proporcionada.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de rendimiento de este modelo ni de alternativas concretas en la informacion proporcionada, por lo que no es posible comparar metricas. A continuacion se comparan solo los datos estructurales conocidos frente al modelo base del que deriva.

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| qubix-ai/qubix-3.5-2b | 1.881.825.088 | no disponible | IQ2_XXS (GGUF) | Apache 2.0 | Hugging Face, repo de 0,8 GB con `run.py` |
| Qwen/Qwen3.5-2B (modelo base) | no disponible en la informacion | no disponible | no disponible | no disponible | Hugging Face, referenciado como base_model |
| Otras alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- La model card advierte de que los pesos no son un ajuste fino de Qubix: es una copia del modelo base Qwen3.5-2B. Cualquier evaluacion debe atribuir el comportamiento al modelo original y a la cuantizacion, no a un entrenamiento adicional.
- La cuantizacion IQ2_XXS a 2 bits introduce una perdida de calidad apreciable en tareas sensibles a precision, como matematicas, generacion de codigo o seguimiento estricto de instrucciones; el autor la describe como la variante mas pequena disponible en el repositorio de origen.
- Riesgo de alucinacion: no se han publicado evaluaciones de fiabilidad; en un modelo de 2B cuantizado a 2 bits conviene asumir un riesgo elevado sin validacion previa.
- Idiomas soportados: no disponibles. No se garantiza calidad en castellano u otros idiomas distintos del entrenamiento del modelo base.
- Longitud de contexto: no disponible, lo que limita el diseno de aplicaciones que dependan de ventanas largas.
- Licencia Apache 2.0: permite uso comercial y modificaciones, pero al derivar de un modelo base de terceros conviene verificar la licencia del original Qwen/Qwen3.5-2B y sus terminos asociados.
- El proyecto `run.py` esta pensado para ejecucion local; no se documentan garantias de seguridad, filtros de contenido ni soporte a produccion.
- Los metadatos de descargas (1232) y likes (0) indican una adopcion muy reducida y sin validacion de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/qubix-ai/qubix-3.5-2b
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B (referenciado en los metadatos; no se ha verificado el contenido)
- No se han encontrado papers, blogs, repositorios adicionales ni demos en la informacion disponible.

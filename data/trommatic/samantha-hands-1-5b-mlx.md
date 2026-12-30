# trommatic/samantha-hands-1.5b-mlx

## Resumen

Samantha hands 1.5B (MLX) es un modelo derivado de Qwen/Qwen2.5-1.5B-Instruct, publicado por el usuario trommatic, entrenado y cuantizado en 4 bits para ejecutarse en dispositivos Apple con silicona de Apple mediante el framework MLX. Su proposito es altamente especifico: seleccionar que herramienta (tool) debe ejecutar el asistente local Samantha, del proyecto Turing v10.37.0, y con que argumentos, a partir de instrucciones en lenguaje natural. No es un modelo de proposito general, sino un selector de herramientas afinado para ejecucion local y privada en macOS.

El modelo parte de la arquitectura Qwen2 (transformer) de 1.5B parametros en su version Instruct, y se distribuye en formato safetensors cuantizado a 4 bits con un peso aproximado de 850 MB en disco. Tiene una ventana de contexto propia heredada de Qwen2.5-1.5B-Instruct (32K tokens segun las especificaciones habituales de la familia Qwen2.5, aunque la model card no lo explicita). La relevancia actual radica en que demuestra un caso de afinado muy concreto para agentes locales: un modelo pequeno que decide que herramienta invocar en un entorno de escritorio, medido con una tasa del 94% de acierto sobre 420 peticiones selladas (2026-11-18) segun la propia model card.

La licencia es Apache 2.0, lo que permite uso comercial y modificacion, y esta disponible en Hugging Face con 502 descargas y 0 likes en la fecha de consulta. Existe tambien una variante GGUF de 0.5B para Windows y Linux, lo que indica un ecosistema de despliegue multiplataforma alrededor de Samantha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Qwen2 (base: Qwen/Qwen2.5-1.5B-Instruct) |
| Parametros totales | 1.5B (heredados del modelo base; recuento no verificado en el repo) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la model card (heredada de Qwen2.5-1.5B-Instruct) |
| Tipos de cuantizacion | 4 bits (formato MLX) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, libreria MLX; variante GGUF de 0.5B disponible aparte |

## Arquitectura y entrenamiento

La arquitectura es la de Qwen2.5-1.5B-Instruct, un transformer decoder-only con 1.5 mil millones de parametros. Sobre esa base, el autor ha realizado un ajuste fino orientado a tool calling: el modelo recibe una solicitud del usuario en lenguaje natural y devuelve la herramienta adecuada junto con sus argumentos. La model card indica que el entrenamiento se realizo en GPUs gratuitas de Kaggle y que el resultado se almaceno en 4 bits mediante MLX, con un tamano aproximado de 850 MB en disco.

No se detalla en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO especificas para este ajuste. Si se documenta la existencia de un mecanismo de proteccion ("guard") en la aplicacion que rechaza selecciones que no encajan con las palabras del usuario, asi como que las acciones de escritura, envio o borrado requieren confirmacion previa en la app.

## Capacidades

- Seleccion de herramientas (tool calling): elige que herramienta del asistente Samantha ejecutar y con que argumentos a partir de peticiones en lenguaje natural.
- Generacion de texto conversacional, heredada de la base instruct.
- Razonamiento basico y conversacion multi-turno limitada por el tamano del modelo.
- Capacidad multilingue: solo ingles segun los metadatos del repositorio.
- No incluye vision, audio ni modo de razonamiento extendido.
- No esta disenado para matematicas complejas ni generacion de codigo de alto nivel, segun la propia model card.

## Casos de uso

- Asistente de escritorio local en macOS: el modelo decide que herramienta del asistente Samantha ejecutar (abrir archivos, buscar, calcular, etc.) en funcion de la peticion del usuario, con toda la inferencia en local gracias a MLX y a un peso de 850 MB en 4 bits.
- Automatizacion personal con confirmacion: para acciones de escritura, envio o borrado, la aplicacion exige confirmacion al usuario antes de ejecutar; el modelo aporta la seleccion inicial de herramienta y argumentos.
- Agente de bajo consumo en Apple silicon: un modelo de 1.5B cuantizado a 4 bits cabe en Macs con 16 GB de memoria unificada, lo que permite mantener un asistente residente sin depender de la nube.
- Prototipado de tool calling en entornos privados: util para desarrolladores que quieren experimentar con un selector de herramientas afinado y de licencia Apache 2.0 sin enviar datos a terceros.
- Integracion en aplicaciones de escritorio con MLX: al usar la libreria MLX, se puede cargar directamente en apps nativas de Apple silicon con el runtime de Apple.
- Evaluacion de la tasa de acierto en seleccion de herramientas: el autor publica una medicion con 420 peticiones selladas y una tasa del 94%, util como referencia para comparar con otros selectores.
- Despliegue multiplataforma mediante la variante GGUF de 0.5B para Windows y Linux, orientada a equipos con menos recursos o sin soporte de MLX.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La model card solo aporta una metrica especifica de su tarea: el 94% de seleccion de herramienta correcta sobre 420 peticiones selladas no vistas en entrenamiento, con fecha 2026-11-18. Los detalles completos de los fallos se remiten a la documentacion del proyecto Turing (docs/BENCHMARKS.md).

## Requisitos de hardware

- VRAM/memoria: aproximadamente 850 MB de pesos en 4 bits; con overhead de ejecucion se recomienda al menos 2-3 GB de memoria unificada en Apple silicon.
- Equipo de referencia: Mac con silicona de Apple y 16 GB de memoria, segun la model card.
- Compatibilidad con GPU consumer: si, en Apple silicon; no se documenta soporte para GPU NVIDIA o AMD con este repositorio (MLX es exclusivo de Apple).
- Opciones de despliegue: libreria MLX en macOS; la app SamanthaGUI se descarga y obtiene el modelo automaticamente. Para Windows y Linux existe la variante GGUF de 0.5B.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento relevante | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Samantha hands 1.5B (MLX) | 1.5B | No disponible (heredada de Qwen2.5-1.5B-Instruct) | 94% de acierto en seleccion de herramienta (420 peticiones) | Apache 2.0 | Hugging Face, MLX, app macOS |
| Qwen2.5-1.5B-Instruct | 1.5B | 32K (segun especificaciones publicas de la familia) | No disponible para tool calling especifico | Apache 2.0 | Hugging Face, amplio ecosistema |
| Samantha hands 0.5B (GGUF) | 0.5B | No disponible | No disponible | Apache 2.0 | Hugging Face, Windows y Linux |

## Limitaciones y advertencias

- El modelo esta afinado exclusivamente para seleccionar herramientas; no razona, no resuelve matematicas complejas ni genera codigo como modelos de mayor tamano, segun la propia model card.
- El modelo solo soporta ingles.
- Riesgo de alucinacion inherente a un modelo de 1.5B cuantizado a 4 bits: puede seleccionar herramientas o argumentos incorrectos, por lo que la aplicacion recomienda un mecanismo de guard que valide la seleccion frente a las palabras del usuario.
- Necesita logica adicional en la aplicacion para confirmar acciones de escritura, envio o borrado: el modelo por si solo no incorpora esa proteccion.
- La cuantizacion a 4 bits puede degradar la precision respecto al modelo base en tareas fuera de la seleccion de herramientas.
- Requiere runtime MLX y, en la practica, macOS con silicona de Apple; para otras plataformas solo existe la variante de 0.5B en GGUF.
- La informacion de la model card es escasa en cuanto a dataset de entrenamiento y numero de tokens, lo que dificulta evaluar su comportamiento fuera de la tarea prevista.

## Enlaces

- Hugging Face: https://huggingface.co/trommatic/samantha-hands-1.5b-mlx
- Repositorio Turing: https://github.com/nulljosh/turing
- App macOS (SamanthaGUI): https://github.com/nulljosh/turing/releases/download/mac-app/SamanthaGUI.zip
- Demo web: https://turing.jaybulb.com
- Variante GGUF 0.5B: https://huggingface.co/trommatic/samantha-hands-gguf
- Documentacion de benchmarks: https://github.com/nulljosh/turing/blob/main/docs/BENCHMARKS.md

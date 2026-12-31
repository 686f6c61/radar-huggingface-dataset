# nitinjaiswal/DeskMate-4B-Memory

## Resumen

DeskMate-4B-Memory es un adaptador visual recurrente de dos niveles escrito en PyTorch para el modelo base Qwen/Qwen3.5-4B (revision 851bf6e806efd8d0a36b00ddf55e13ccb7b8cd0a). Lo publica el usuario nitinjaiswal en Hugging Face y no es un modelo de lenguaje completo ni un checkpoint LoRA de PEFT: es un conjunto de cinco ficheros (README.md, `__init__.py`, `dual.py`, `config.json` y `adapter.safetensors`) que implementan una memoria visual con estado por sesion, pensada para ser envuelta alrededor de las pilas de vision y lenguaje congeladas del modelo base.

El adaptador recibe rejillas visuales de 144 x 2560, las comprime y actualiza un estado recurrente de 2.064.496 bytes (unos 2 MiB) inicializado con `reset(2048)`. A partir de una consulta proyectada a 2560 dimensiones, `project(s, q)` devuelve tres rejillas para el decodificador. Incluye una base PCA con su media y 203.912 parametros entrenables, todos ellos entrenados durante 48 pasos sobre tres grabaciones de desarrollo del conjunto VideoCUA de ServiceNow.

Su relevancia es acotada: se trata de una vista previa de investigacion (experimento 14, 17 y 18) orientada a memoria visual de largo plazo en agentes de escritorio, con resultados de pilotos forzados de opcion multiple muy pequenos. No hay pesos base, ni datos originales, ni licencia de reutilizacion seleccionada para el codigo o los pesos del adaptador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador visual recurrente de dos niveles en PyTorch sobre Qwen/Qwen3.5-4B congelado |
| Parametros totales | 203.912 parametros entrenables en el adaptador (el modelo base Qwen3.5-4B no esta incluido) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (el estado configurado con `reset(2048)` ocupa 2.064.496 bytes; no se especifica ventana de tokens) |
| Tipos de cuantizacion | No disponible (pesos en safetensors sin cuantizar) |
| Idiomas soportados | No disponibles |
| Licencia | No disponible para el adaptador; el modelo base Qwen/Qwen3.5-4B es Apache-2.0 y el dataset VideoCUA tiene tarjeta MIT |
| Formato de pesos | safetensors (`adapter.safetensors`, SHA-256 648f519dc984a1fb312b2e5d450b64b786cb90f0dc7e542df728d3f05eddfd74) |

## Arquitectura y entrenamiento

El adaptador implementa una memoria visual recurrente de dos niveles. La entrada son rejillas de vision de 144 x 2560; el adaptador las pasa por `compress(v)` y actualiza un estado recurrente `s = m(s, m.compress(v))`, manteniendo un estado independiente por sesion. Ante una consulta, la embedding de la pregunta se agrupa (pooling) en un vector de 2560 dimensiones y `m.project(s, q)` genera tres rejillas que se entregan al decodificador de Qwen3.5-4B. El componente incluye una base PCA con su media, y la carga se hace con `from adapter import load; m=load()` sin necesidad de ejecucion remota de codigo, aunque el autor recomienda revisar los ficheros Python antes de importarlos.

El modelo base Qwen3.5-4B permanecio congelado durante el entrenamiento. Se entrenaron 203.912 parametros durante 48 pasos usando tres grabaciones de desarrollo del dataset VideoCUA (ServiceNow), junto con combinaciones construidas a partir de ellas. No se documenta el numero de tokens, la composicion completa del dataset ni el uso de RLHF o DPO. El repositorio no incluye los pesos base ni las grabaciones originales; el envoltorio de reenvio fijo de Qwen se distribuye en el repositorio companion de GitHub.

## Capacidades

- Memoria visual recurrente por sesion: actualiza un estado de unos 2 MiB a partir de rejillas visuales de 144 x 2560.
- Consulta condicionada al estado: produce tres rejillas para el decodificador a partir de una embedding de pregunta de 2560 dimensiones.
- Compresion de observaciones visuales mediante un modulo `compress` mas una base PCA con media precalculada.
- Integracion con las pilas de vision y lenguaje congeladas de Qwen/Qwen3.5-4B (revision fijada en el README).
- No es un generador autonomo: requiere el envoltorio forward de Qwen y los pesos base para responder preguntas reales.
- No se documentan capacidades de tool calling, agentes multi-paso, multilingueismo ni modos de razonamiento extendido propias del adaptador.
- Prueba de humo en CPU del mecanismo superada (mecanismo empaquetado); demo en GPU con instalacion limpia y uso en escritorio en vivo no verificados.

## Casos de uso

- Investigacion en memoria visual de agentes de escritorio: sirve como componente experimental para estudiar como un estado recurrente de 2 MiB condiciona las respuestas de un VLM congelado ante secuencias de capturas de pantalla.
- Reproduccion de experimentos: los ficheros permiten reproducir los experimentos 14, 17 y 18 descritos en el README con estados reiniciables (`m.reset(2048)`) y SHA-256 verificado del safetensors.
- Evaluacion de mecanismos de compresion: la combinacion de `compress` mas base PCA facilita comparar tecnicas de reduccion de caracteristicas visuales antes de la proyeccion al decodificador.
- Prototipado de memoria de sesion en asistentes de escritorio: con fixtures sinteticos o autorizados, se puede envolver Qwen3.5-4B y medir el efecto del estado en preguntas de seguimiento sobre la pantalla.
- Base para investigación academica en recordar observaciones pasadas: el diseno de dos niveles (compresion y lectura) es un punto de partida para estudiar degradacion del estado al aumentar el numero de actualizaciones.
- Integracion en pipelines de investigacion con safetensors: la carga ligera (203.912 parametros) encaja en entornos de validacion donde no se quiere versionar el modelo base completo.
- Pruebas de humo en CI de mecanismos neuronales en CPU: el comando `python -B -c "from adapter import load; m=load(); print(m.reset(2048).bytes())"` con salida esperada 2064496 sirve como test de integridad: No se recomienda su uso en produccion ni para acciones reales.

## Benchmarks y rendimiento

| Experimento | Configuracion | Resultado |
|---|---|---|
| Experimento 14 | Memoria original con estado de 2 MiB | 17/25 |
| Experimento 14 | Eventos externos | 16/25 |
| Experimento 14 | Solo ultimo evento ("latest") | 14/25 |
| Experimento 14 | Memoria con estado de 512 KiB y 1 MiB | 18/25 |
| Experimento 17 | Dos clips nuevos: memoria | 5/9 |
| Experimento 17 | Dos clips nuevos: ultimo evento / reset | 4/9 cada uno |
| Experimento 18 | Lectores original y time-aware, global | 6/16 ambos (empatados) |
| Experimento 18 | Lectores original y time-aware, temporal | 2/12 ambos (empatados) |

Todos los resultados son pilotos de opcion forzada, pequenos y correlacionados; el autor advierte explicitamente de que no miden precision general en escritorios. No hay resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM del adaptador: despreciable por si mismo (203.912 parametros mas un estado de aproximadamente 2 MiB por sesion); la memoria dominante la determinan los pesos de Qwen3.5-4B congelado y las rejillas visuales de 144 x 2560.
- GPU recomendadas: no disponibles en la informacion proporcionada; el autor solo confirma una prueba de humo en CPU del mecanismo.
- Cabe en GPU de consumo: no verificado; el autor indica que la demo en GPU con instalacion limpia no esta verificada.
- Despliegue: carga mediante PyTorch y safetensors con `from adapter import load`, sin ejecucion remota de codigo; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros entrenables | Contexto | Licencia | Estado |
|---|---|---|---|---|---|
| DeskMate-4B-Memory | Adaptador visual recurrente sobre Qwen3.5-4B | 203.912 | No disponible | No disponible para el adaptador | Vista previa de investigacion |
| Qwen/Qwen3.5-4B (base) | Modelo base multimodal | No disponible en esta ficha | No disponible en esta ficha | Apache-2.0 | Modelo publicado |
| LoRA PEFT equivalente | Adaptador estandar | No disponible | No disponible | No disponible | No existe aqui: el README aclara que no es un LoRA PEFT |

No se han identificado en la informacion proporcionada otros adaptadores de memoria visual comparables; la comparativa directa con alternativas de la misma tarea no esta disponible.

## Limitaciones y advertencias

- No es un modelo de lenguaje completo ni un checkpoint LoRA PEFT: requiere las pilas congeladas de vision y lenguaje de Qwen/Qwen3.5-4B en la revision exacta (851bf6e806efd8d0a36b00ddf55e13ccb7b8cd0a) y el envoltorio forward del repositorio companion.
- Resultados muy debiles y no concluyentes: pilotos de opcion forzada con 25 o menos preguntas, correlacionados entre si, que el autor califica de no representativos de precision general en escritorio.
- Sin licencia de reutilizacion seleccionada para el codigo ni para los pesos del adaptador; el base es Apache-2.0 y el dataset MIT, pero el adaptador es una vista previa de investigacion. Verificar antes de cualquier uso comercial.
- Uso exclusivamente de investigacion segun el autor: "research only" y no fiable para acciones.
- Riesgo de exposicion de datos sensibles: las caracteristicas almacenadas en el estado pueden filtrar informacion privada de las capturas; usar solo fixtures sinteticos o autorizados.
- No incluye pesos base ni grabaciones originales, lo que impide reproducir el entrenamiento desde el repositorio.
- Demo en GPU con instalacion limpia y uso en escritorio en vivo no verificados; solo hay prueba de humo en CPU del mecanismo.
- Repo con tamano de 0.0 GB, 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de uso externo.
- Sesgos, idiomas supportados y limites de contexto no documentados.
- El adaptador no debe considerarse generador de texto autonomo ni soporta tool calling ni agentes documentados.

## Enlaces

- Hugging Face: https://huggingface.co/nitinjaiswal/DeskMate-4B-Memory
- Modelo base Qwen/Qwen3.5-4B: https://huggingface.co/Qwen/Qwen3.5-4B
- Dataset VideoCUA: https://huggingface.co/datasets/ServiceNow/VideoCUA
- Codigo companion (repo GitHub): https://github.com/nitinjaiswalnj2001/DeskMate
- Revision fijada del base: 851bf6e806efd8d0a36b00ddf55e13ccb7b8cd0a

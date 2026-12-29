# okyanus-11/PebbleCode-1.5B-GGUF

## Resumen

PebbleCode-1.5B-GGUF es el repositorio de distribucion prevista en formato GGUF del modelo PebbleCode, un modelo de 1.500 millones de parametros orientado a generacion de codigo y desarrollado por el usuario okyanus-11. Actualmente el repositorio no contiene pesos publicados: la model card indica explicitamente que esta a la espera del checkpoint final entrenado y validado, por lo que se trata de una ficha de planificacion y no de un artefacto descargable.

El interes de esta publicacion reside en la lista cerrada de cuantizaciones previstas (Q2_K, Q3_K_M, Q4_K_M, Q5_K_M, Q6_K y Q8_0) y en los criterios de publicacion que el autor se autoimpone: misma fuente para todos los ficheros, verificacion de metadatos y tensores GGUF, carga en un runtime compatible, una prueba de humo de codigo compartida y registro de tamano y SHA-256. Es un ejemplo de proceso de release reproducible para modelos pequenos de codigo que pueden ejecutarse en GPU de consumo.

No hay informacion disponible sobre arquitectura, contexto, datos de entrenamiento, licencia ni idiomas, de modo que las secciones siguientes reflejan unicamente lo que consta en el repositorio y en la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | 1.5B (segun el nombre del modelo) |
| Parametros activos | no aplica (no consta que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF: Q2_K, Q3_K_M, Q4_K_M, Q5_K_M, Q6_K, Q8_0 (planificadas) |
| Idiomas soportados | no disponible |
| Licencia | no disponible (pendiente de revision de licencias del modelo base y del dataset) |
| Formato de pesos | GGUF (ningun fichero publicado todavia) |

## Arquitectura y entrenamiento

No se han publicado detalles de arquitectura en la informacion disponible. El repositorio no incluye configuracion, ficha tecnica del checkpoint ni descripcion de la familia de modelos de la que deriva. Tampoco consta si el entrenamiento incluyo RLHF, DPO u otras fases de alineacion, ni el numero de tokens o la composicion del dataset.

La unica informacion de proceso es el conjunto de requisitos de publicacion declarados por el autor: todos los ficheros GGUF deben provenir del mismo checkpoint finalizado de fine-tuning, superar comprobaciones de metadatos y tensores, cargar en un runtime compatible, completar una prueba de humo de codigo compartida y llevar tamano y checksum SHA-256 medidos. El autor declara ademas que no se reivindicara ningun tamano de fichero ni resultado de benchmark hasta que sean medidos.

## Capacidades

- Generacion de codigo: el nombre del modelo y la prueba de humo de codigo declarada sugieren un enfoque en tareas de programacion, pero no se detallan capacidades concretas.
- Razonamiento y matematicas: no disponible.
- Tool calling y function calling: no disponible.
- Uso en agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Capacidades especiales (modo de pensamiento, vision, audio): no disponible.
- Ejecucion local en formatos cuantizados mediante el ecosistema GGUF: prevista, aunque no validada con pesos reales.

## Casos de uso

- Autocompletado de codigo en el editor: si el modelo confirma su rendimiento en tareas de codigo, las cuantizaciones Q4_K_M o Q5_K_M permitirian inferencia local en portatiles con GPU de consumo, reduciendo la dependencia de APIs externas.
- Asistente de revision de codigo en local: la variante cuantizada podria ejecutarse en un entorno de desarrollo sin acceso a internet para revisar diffs y sugerir cambios, con la ventaja de mantener el codigo fuente dentro de la organizacion.
- Generacion de pruebas unitarias: un modelo de 1.5B parametros puede integrarse en scripts que generen casos de prueba a partir de funciones, siempre que la calidad se valide con la prueba de humo y benchmarks propios.
- Integracion en pipelines de CI de coste bajo: al necesitar poca VRAM (estimacion de unos 1-2 GB en Q4_K_M y hasta unos 3 GB en Q8_0), podria desplegarse en runners con GPU compartida para tareas auxiliares como formateo o documentacion automatica de codigo.
- Prototipado rapido de clasificacion de codigo: tareas como etiquetado de lenguaje, deteccion de fragmentos peligrosos o analisis de dependencias pueden ejecutarse en lote con los ficheros GGUF mediante llama.cpp o Ollama.
- Educacion y experimentacion: el conjunto de seis cuantizaciones permite estudiar la perdida de calidad frente a la reduccion de tamano en un modelo pequeno, un caso practico recurrente en cursos de despliegue de modelos abiertos.
- Aplicaciones sin conexion en dispositivos: el formato GGUF y el tamano reducido habilitan uso offline en equipos sin GPU dedicada mediante ejecucion en CPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explicitamente que no se reivindicara ningun resultado hasta que sea medido tras la publicacion de los pesos.

## Requisitos de hardware

Estimaciones orientativas segun un modelo de 1.5B parametros en GGUF; no hay mediciones publicadas por el autor:

- VRAM estimada para inferencia: aproximadamente 1-1,5 GB en Q2_K y Q3_K_M; 1,5-2,2 GB en Q4_K_M; 2-3 GB en Q6_K y Q8_0, dependiendo de la longitud de contexto y del runtime.
- GPU recomendadas: cualquier GPU con 4 GB o mas de VRAM; clases como A100, H100, L4, RTX 4090, RTX 3090 o RTX 3060 son mas que suficientes.
- GPU de consumo: cabe holgadamente en GPU de consumo, incluso en tarjetas de gama de entrada con 4-6 GB; tambien es viable en CPU mediante llama.cpp u Ollama.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, TGI y vLLM (vLLM requiere importar los ficheros GGUF o esperar una version safetensors, no disponible).
- Latencia y throughput: no disponible; no se han publicado mediciones.

## Comparativa con modelos similares

No se ha facilitado informacion sobre modelos comparables. A modo de referencia de categoria (modelos de codigo de 1B a 2B parametros), los candidatos habituales serian Qwen2.5-Coder-1.5B, DeepSeek-Coder-1.3B y StarCoder2-3B, pero no hay datos del modelo evaluado que permitan compararlos con rigor.

| Modelo | Parametros | Contexto | Licencia | Estado de publicacion |
|---|---|---|---|---|
| PebbleCode-1.5B-GGUF | 1.5B (segun nombre) | no disponible | no disponible | Sin pesos publicados |
| Qwen2.5-Coder-1.5B | 1.5B | no disponible en esta ficha | no disponible en esta ficha | no verificado |
| DeepSeek-Coder-1.3B | 1.3B | no disponible en esta ficha | no disponible en esta ficha | no verificado |
| StarCoder2-3B | 3B | no disponible en esta ficha | no disponible en esta ficha | no verificado |

## Limitaciones y advertencias

- Sin pesos publicados: el repositorio solo describe el plan de cuantizaciones; cualquier evaluacion tecnica es imposible en la fecha de la ficha.
- Licencia no definida: el autor afirma que los terminos de redistribucion se declararan tras revisar las licencias del modelo base y del dataset. No debe usarse en produccion ni con fines comerciales hasta que se publique la licencia.
- Riesgo de alucinacion: cualquier modelo de codigo pequeno tiende a generar APIs y firmas de librerias inexistentes; no hay evaluaciones publicadas que cuantifiquen este riesgo.
- Sesgos conocidos: no disponible, al no haber datos de entrenamiento ni evaluaciones.
- Ventana de contexto: desconocida; afecta directamente a los casos de uso con ficheros grandes.
- Idiomas: sin declarar; el soporte de idiomas distintos del ingles en prompt no puede asumirse.
- Benchmarks ausentes: la model card evita explicitamente reivindicar resultados no medidos, lo que es correcto pero deja el modelo sin evidencia comparativa.

## Enlaces

- Repositorio GGUF: https://huggingface.co/okyanus-11/PebbleCode-1.5B-GGUF
- Modelo fuente: https://huggingface.co/okyanus-11/PebbleCode
- Proyecto en GitHub: https://github.com/okyanus-11/PebbleCode

# stephen-marshal/kubeguide-coder-1.5B-GGUF

## Resumen

kubeguide-coder-1.5B-GGUF es la version cuantizada en formato GGUF de kubeguide-coder-1.5B, un ajuste fino de Qwen2.5-Coder-1.5B-Instruct orientado a responder preguntas sobre Kubernetes v1.37 y a validar su propio YAML mediante herramientas (`search_docs`, `validate_yaml`, `lint_yaml`, `explain_field`). Lo publica el usuario stephen-marshal bajo licencia Apache-2.0 y esta pensado para ejecutarse en local con llama.cpp u Ollama.

El modelo resuelve un problema muy concreto: asistencia tecnica de Kubernetes con verificacion de la salida, de modo que el asistente no solo genere manifiestos YAML, sino que los valide y explique campos antes de responder. Con 1.543.714.304 parametros (aproximadamente 1,5B) y una ventana de contexto configurada en 16.384 tokens en los ejemplos de despliegue, es un modelo pequeno y especializado, no un asistente generalista.

Su relevancia actual radica en que demuestra un patron de "modelo pequeno + herramientas + RAG" para dominios tecnicos acotados, con resultados medidos en un examen de 50 preguntas. El repo GGUF ocupa 2,6 GB e incluye dos cuantizaciones: Q8_0 (1,65 GB) y Q4_K_M (0,99 GB).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivado de Qwen2.5-Coder-1.5B-Instruct; detalles de capas y atencion no disponibles) |
| Parametros totales | 1.543.714.304 (aproximadamente 1,5B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 16.384 tokens en la configuracion de ejemplo (Ollama `num_ctx 16384`, llama-server `-c 16384`); contexto maximo nativo no disponible |
| Tipos de cuantizacion | Q8_0 (1,65 GB), Q4_K_M (0,99 GB) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (convertido con llama.cpp v1.2.0: `convert_hf_to_gguf.py` a bf16 y despues `llama-quantize`) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino de Qwen2.5-Coder-1.5B-Instruct, por lo que hereda la arquitectura transformer decoder-only de la familia Qwen2.5-Coder. La model card de esta version GGUF no detalla el numero de capas, cabezas de atencion ni la composicion exacta del dataset de ajuste; remite a la model card del modelo base `stephen-marshal/kubeguide-coder-1.5B` para esos datos.

El ajuste se orienta a un flujo de trabajo con herramientas: el modelo puede invocar `search_docs`, `validate_yaml`, `lint_yaml` y `explain_field`, y se le entrena para validar el YAML que produce. Los datos de entrenamiento derivan de la documentacion de Kubernetes (*Kubernetes Documentation © The Kubernetes Authors, CC BY 4.0*). Un detalle tecnico relevante es que las etiquetas de llamada a herramienta (`<tool_call>` y `</tool_call>`) son tokens unicos (ids 151657 y 151658), igual que en el modelo original, lo que facilita el parseo de tool calls en llama.cpp con `--jinja` y en la API de herramientas de Ollama. No se especifica si hubo RLHF, DPO u otras tecnicas de alineacion.

## Capacidades

- Generacion de texto tecnico en ingles sobre Kubernetes v1.37.
- Generacion y correccion de manifiestos YAML.
- Tool calling / function calling con cuatro herramientas: `search_docs`, `validate_yaml`, `lint_yaml` y `explain_field`.
- Flujos de varios pasos con verificacion: el modelo llama a las herramientas y valida su propia salida antes de responder.
- Recuperacion aumentada (RAG) sobre documentacion de Kubernetes, segun el ajuste descrito.
- Modo conversacional (`conversational` en los tags del Hub).
- Compatibilidad con endpoints OpenAI (`endpoints_compatible`), incluyendo la devolucion de `tool_calls` en llama-server con `--jinja`.
- No se declaran capacidades de vision, audio ni modo de razonamiento explicito.

## Casos de uso

- Asistente de documentacion de Kubernetes en local: el modelo responde preguntas sobre Kubernetes v1.37 consultando la documentacion mediante `search_docs`, lo que reduce las alucinaciones en un dominio con API muy cambiante entre versiones.
- Revision de manifiestos en un pipeline de CI: se le pasa un YAML y el modelo invoca `validate_yaml` y `lint_yaml` para detectar errores de sintaxis y buenas practicas antes del `kubectl apply`, con un coste de inferencia minimo al ser un modelo de 1,5B.
- Explicacion de campos de la API: el modelo usa `explain_field` para describir el significado y los valores validos de un campo concreto de un recurso, util como ayuda integrada en un editor o en una CLI.
- Chatbot interno de plataforma para equipos de desarrollo: despliegue con Ollama en una maquina de desarrollo o en un nodo del cluster, con contexto de 16.384 tokens para incluir varios manifiestos y documentacion en la misma conversacion.
- Generacion de plantillas de despliegue: el modelo produce YAML a partir de una descripcion en lenguaje natural y lo valida antes de entregarlo, adecuado para equipos que quieren un borrador razonable sin salir del entorno local.
- Formacion y demos de tool calling: por su tamano y su licencia Apache-2.0, sirve como ejemplo reproducible de un modelo pequeno con herramientas y verificacion, ejecutable en CPU o en GPU de consumo.
- Automatizacion de tareas de soporte con RAG: integrado en un servidor llama.cpp con endpoint compatible con OpenAI, se puede conectar a un orquestador que inyecte fragmentos de documentacion y exponga las herramientas como funciones.

## Benchmarks y rendimiento

Los unicos datos publicados corresponden al examen propio del autor: 50 preguntas con RAG y herramientas, exigiendo validacion.

| Modelo | Cuantizacion | Tamano | Examen (50 preguntas, RAG + herramientas, validacion obligatoria) |
|---|---|---|---|
| kubeguide-coder-1.5B (precision completa) | bf16 | no disponible | 23 / 50 completamente correctas (84% de comprobaciones) |
| kubeguide-coder-1.5B-GGUF | Q8_0 | 1,65 GB | 25 / 50 completamente correctas, 85% de comprobaciones (recomendado) |
| kubeguide-coder-1.5B-GGUF | Q4_K_M | 0,99 GB | 14 / 50 completamente correctas, 75% de comprobaciones |

El autor senala que la diferencia de 2 respuestas entre Q8_0 y precision completa esta dentro del ruido entre ejecuciones con decodificacion greedy en runtimes distintos, no es una mejora. Q4_K_M pierde 9 respuestas respecto al modelo completo: 12 de sus 50 respuestas terminan con YAML invalido o sin validar (frente a 3 en el modelo completo) y en 8 ocasiones ignora los dos recordatorios de validacion (frente a 1 en el completo).

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 1,65 GB para Q8_0 y 0,99 GB para Q4_K_M en pesos; con contexto de 16.384 tokens hay que sumar la cache KV, que no se cuantifica en los datos proporcionados.
- GPU recomendadas: no se indican modelos concretos. Por tamano, cualquier GPU con 2-3 GB de VRAM libre puede ejecutar Q8_0, y con 1,5-2 GB Q4_K_M.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU moderna de consumo con al menos 2 GB de VRAM; tambien es viable en CPU por su tamano.
- Opciones de despliegue: llama.cpp (`llama-server -hf stephen-marshal/kubeguide-coder-1.5B-GGUF:Q8_0 --jinja -c 16384`) y Ollama (`ollama run hf.co/stephen-marshal/kubeguide-coder-1.5B-GGUF:Q8_0`), con soporte de la API de herramientas de Ollama y de endpoints compatibles con OpenAI. vLLM y TGI no aparecen en la informacion disponible.
- Latencia y throughput: no disponibles. La model card recomienda `temperature 0` y `num_ctx 16384` para el comportamiento entrenado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| kubeguide-coder-1.5B-GGUF | 1,5B | 16.384 en configuracion de ejemplo | Kubernetes v1.37 + YAML + herramientas | Apache-2.0 | GGUF en Hugging Face |
| Qwen2.5-Coder-1.5B-Instruct | 1,5B | no disponible en la informacion proporcionada | Codigo generalista | Apache-2.0 | Hugging Face |
| kubeguide-coder-1.5B (precision completa) | 1,5B | no disponible | Igual que la version GGUF | Apache-2.0 | Hugging Face |

La comparativa con otros modelos especializados en Kubernetes o en YAML no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Solo soporta ingles; no se declaran capacidades multilingues.
- Modelo especializado: su rendimiento fuera del dominio de Kubernetes y YAML no esta evaluado y previsiblemente sera inferior al de un modelo generalista del mismo tamano.
- Riesgo de alucinacion en detalles de API, mitigado solo si se usan las herramientas y el RAG para los que fue entrenado; sin ellas, el comportamiento no esta medido.
- La cuantizacion Q4_K_M degrada de forma clara el comportamiento entrenado: produce mas YAML invalido o sin validar e ignora recordatorios de validacion. El autor recomienda Q8_0 salvo que la memoria sea escasa.
- Para reproducir el comportamiento esperado hay que usar el system prompt del repo principal (`system_prompt.txt`), pasar los esquemas de herramientas (`tools.json`) y fijar `temperature 0`; no hacerlo cambia el comportamiento del modelo.
- El examen de 50 preguntas es una evaluacion propia del autor, no un benchmark independiente, y la diferencia entre Q8_0 y precision completa esta dentro del ruido.
- Restricciones de licencia: Apache-2.0 permite uso comercial; los datos derivados de la documentacion de Kubernetes estan bajo CC BY 4.0 y requieren atribucion a The Kubernetes Authors.
- El modelo no esta afiliado ni respaldado por el proyecto Kubernetes, la CNCF ni la Linux Foundation.
- Repo con 0 descargas y 0 likes en el momento de la consulta: no hay validacion de la comunidad ni informes independientes de uso en produccion.

## Enlaces

- Hugging Face (GGUF): https://huggingface.co/stephen-marshal/kubeguide-coder-1.5B-GGUF
- Modelo base (precision completa): https://huggingface.co/stephen-marshal/kubeguide-coder-1.5B
- Qwen2.5-Coder-1.5B-Instruct (modelo original): no disponible en la informacion proporcionada
- Documentacion de Kubernetes: no disponible en la informacion proporcionada
- Paper, blog o demo: no disponible en la informacion proporcionada

# turkishai/Qwen3-4B

## Resumen

Qwen3-4B es un modelo de lenguaje causal denso de 4.000 millones de parametros desarrollado por el equipo Qwen (Alibaba). Esta ficha corresponde al repositorio `turkishai/Qwen3-4B`, un espejo comunitario de `Qwen/Qwen3-4B` en el que solo se han anadido notas de atribucion y documentacion de licencia, sin modificar los pesos. Resuelve tareas de generacion de texto, razonamiento, codigo, matematicas y dialogo multi-turno con un equilibrio entre calidad y requisitos de hardware moderados.

Su relevancia radica en que integra en un unico modelo dos modos conmutables: un modo de razonamiento (thinking) para logica compleja, matematicas y programacion, y un modo no-thinking para dialogo general eficiente. La arquitectura es un transformer causal de 36 capas con atencion GQA (32 cabezas de consulta y 8 de clave/valor), con una longitud de contexto nativa de 32.768 tokens ampliable a 131.072 mediante YaRN. El modelo se distribuye bajo licencia Apache 2.0 y esta disponible en formatos compatibles con transformers, vLLM, SGLang, llama.cpp y Ollama.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal denso (Qwen3), 36 capas, atencion GQA (32 cabezas Q / 8 cabezas KV) |
| Parametros totales | 4,0B (4.022.468.096 segun metadatos del Hub); 3,6B no-embedding |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 32.768 tokens nativos; 131.072 tokens con YaRN |
| Tipos de cuantizacion | No disponible en la model card (soportado por cuantizacion en llama.cpp, Ollama y las herramientas de despliegue habituales) |
| Idiomas soportados | 100+ idiomas y dialectos segun la model card (las etiquetas del Hub no especifican idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

Qwen3-4B es un modelo de lenguaje causal denso de la generacion Qwen3, entrenado en dos fases: preentrenamiento y postentrenamiento. No es un modelo MoE; sus 4.000 millones de parametros estan todos activos en cada inferencia. Utiliza atencion con query group attention (GQA) con 32 cabezas de consulta y 8 de clave/valor, lo que reduce el coste de memoria de la cache KV frente a atencion multi-cabeza completa.

La model card no detalla el numero exacto de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas concretas de RLHF o DPO. Si se documenta que el modelo soporta conmutacion entre modo thinking y modo no-thinking dentro del mismo modelo, con mejora en razonamiento matematico, generacion de codigo y razonamiento logico cotidiano respecto a modelos anteriores como QwQ (en modo thinking) y Qwen2.5 instruct (en modo no-thinking). Tambien se destaca la alineacion con preferencias humanas en escritura creativa, role-playing y seguimiento de instrucciones.

## Capacidades

- Generacion de texto y dialogo conversacional multi-turno.
- Razonamiento logico, matematicas y resolucion de problemas mediante el modo thinking activable o desactivable.
- Generacion y analisis de codigo.
- Capacidades de agentes y uso de herramientas externas en ambos modos (thinking y no-thinking), con soporte de tool calling.
- Multilingue: mas de 100 idiomas y dialectos, con seguimiento de instrucciones y traduccion.
- Escritura creativa, role-playing y seguimiento de instrucciones.
- Conmutacion dinamica entre modo thinking y no-thinking mediante el parametro `enable_thinking` en el chat template (etiquetas think en el contenido generado).
- Atribucion de los pesos originales a Qwen; el repositorio `turkishai/Qwen3-4B` es un espejo con documentacion adicional.

## Casos de uso

- Atencion al cliente automatizada: el modelo gestiona conversaciones multi-turno con contexto de hasta 32.768 tokens nativos, suficiente para mantener historias largas de cliente y documentacion asociada. El modo no-thinking reduce la latencia en respuestas frecuentes.
- Generacion de codigo en produccion: soporta tool calling y puede integrarse en pipelines de CI/CD o asistentes de IDE para completar, revisar y explicar codigo, usando el modo thinking cuando se requiere razonamiento sobre la logica.
- Resolucion de problemas matematicos: el modo thinking permite descomponer problemas en pasos, util para tutoria automatica o generacion de ejercicios resueltos.
- Agentes autonomos y automatizacion de flujos: al soportar tool calling en ambos modos, puede encadenar llamadas a APIs externas, busquedas y calculos dentro de flujos multi-paso.
- Traduccion y asistencia multilingue: con soporte de 100+ idiomas, es adecuado para sistemas de atencion y documentacion multilingue, asi como para traduccion asistida.
- Analisis de documentos largos: ampliando el contexto a 131.072 tokens con YaRN, puede procesar contratos, informes o repositorios completos para resumen, extraccion de entidades y preguntas sobre el contenido.
- Prototipado y despliegue en local: al ser un modelo de 4B en Apache 2.0, se puede ejecutar en equipos con GPU consumer para demos, pruebas de concepto y entornos sin acceso a la nube.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible para este repositorio. La model card remite al blog, al repositorio GitHub y a la documentacion oficial de Qwen3 para las evaluaciones detalladas.

## Requisitos de hardware

- Con 4B de parametros, la inferencia en bf16/fp16 requiere aproximadamente 8 GB de VRAM (solo pesos); con cache KV y overhead del runtime se recomienda entre 10 y 12 GB.
- En cuantizacion de 8 bits, el peso ocupa unos 4 GB; en 4 bits, unos 2-3 GB, lo que permite ejecucion en GPUs consumer de 6-8 GB.
- Cabe en GPUs consumer como RTX 3060 12 GB, RTX 4070, RTX 4090 y similares; en 4-bit es viable en tarjetas de 6 GB o inferencia mixta CPU/GPU.
- GPUs de datacenter (A100, H100, L40S) permiten mayor throughput y batching; el modelo no requiere estos recursos para uso individual.
- Opciones de despliegue documentadas: transformers (>=4.51.0 para soporte de `qwen3`), vLLM (>=0.8.5 con `--enable-reasoning`), SGLang (>=0.4.6.post1 con `--reasoning-parser qwen3`), Ollama, LMStudio, llama.cpp, MLX-LM y KTransformers.
- Latencia y throughput: no disponibles en la informacion proporcionada. La aplicacion de YaRN a 131.072 tokens incrementa sensiblemente el consumo de memoria de la cache KV.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Qwen3-4B (este, espejo `turkishai/Qwen3-4B`) | 4,0B denso | 32.768 nativos / 131.072 con YaRN | Apache 2.0 | Modo thinking conmutable, tool calling, 100+ idiomas |
| Qwen3-4B (original `Qwen/Qwen3-4B`) | 4,0B denso | 32.768 nativos / 131.072 con YaRN | Apache 2.0 | Repositorio oficial; el espejo comunitario no modifica pesos |
| Qwen2.5-7B-Instruct | 7,6B denso | 131.072 | Apache 2.0 | Generacion anterior; el material de Qwen3 indica mejoras de Qwen3-4B en modo thinking/no-thinking |
| QwQ-32B | 32,5B denso | 131.072 | Apache 2.0 | Modelo de razonamiento de la generacion anterior; la model card indica que Qwen3 mejora a QwQ en modo thinking |

Los datos de rendimiento comparativo no estan disponibles en la informacion proporcionada; las comparativas de parametros y contexto se basan en los datos declarados en la documentacion de Qwen3.

## Limitaciones y advertencias

- No hay datos de sesgos conocidos publicados en la informacion proporcionada; se recomienda evaluar el modelo en el dominio de aplicacion antes de produccion.
- Riesgo de alucinacion inherente a los modelos de lenguaje de este tamano; especialmente relevante en modo no-thinking para tareas factuales complejas.
- La model card advierte de posibles repeticiones sin fin si no se ajustan los parametros de muestreo; recomienda `presence_penalty` de 1.5 y seguir las buenas practicas de muestreo.
- El contexto nativo es de 32.768 tokens; superar esa ventana exige configurar YaRN a 131.072 tokens, con mayor coste de memoria y posible degradacion en tareas muy largas.
- Licencia Apache 2.0: permite uso comercial, pero es obligado conservar la atribucion y las notas de licencia. Este repositorio es un espejo comunitario; conviene citar a los autores originales de Qwen.
- Requiere `transformers>=4.51.0`; versiones anteriores fallan con `KeyError: 'qwen3'`.
- El parseo del contenido generado en modo thinking debe separar las etiquetas think del texto final; los despliegues de vLLM y SGLang han de configurar el parser de razonamiento correspondiente.
- Los metadatos del Hub no listan idiomas especificos del repositorio; la cobertura de 100+ idiomas procede de la model card del modelo original.

## Enlaces

- Repositorio en Hugging Face (espejo comunitario): https://huggingface.co/turkishai/Qwen3-4B
- Modelo original: https://huggingface.co/Qwen/Qwen3-4B
- Revision de pesos original citada: https://huggingface.co/Qwen/Qwen3-4B/tree/1cfa9a7208912126459214e8b04321603b3df60c
- Licencia: https://huggingface.co/Qwen/Qwen3-4B/blob/main/LICENSE y https://www.apache.org/licenses/LICENSE-2.0
- Blog de Qwen3: https://qwenlm.github.io/blog/qwen3/
- Repositorio GitHub: https://github.com/QwenLM/Qwen3
- Documentacion: https://qwen.readthedocs.io/en/latest/
- Chat de Qwen: https://chat.qwen.ai/
- Articulos referenciados en los tags: https://arxiv.org/abs/2309.00071 y https://arxiv.org/abs/2505.09388

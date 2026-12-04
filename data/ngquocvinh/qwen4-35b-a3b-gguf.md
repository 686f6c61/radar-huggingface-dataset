# ngquocvinh/Qwen4-35B-A3B-GGUF

## Resumen

Qwen4-35B-A3B es un modelo de lenguaje multimodal de pesos abiertos desarrollado por el equipo Qwen (Alibaba). Se trata de un modelo causal con codificador de vision construido sobre la arquitectura Qwen4 de tipo MoE disperso hibrido: 35.000 millones de parametros totales con solo 3.000 millones activados por token, distribuidos en 256 expertos (8 enrutados mas 1 compartido), a los que se suman 20.000 millones de parametros en embeddings n-gram y 2.000 millones en MTP a lo largo de 40 capas.

La relevancia de este modelo reside en su combinacion de atencion lineal Gated DeltaNet con Qwen Sparse Attention, que le permite declarar una longitud de contexto nativa de 1.048.576 tokens manteniendo un coste computacional reducido por token gracias a su naturaleza MoE. Qwen lo presenta como un modelo orientado a tareas agénticas de largo horizonte y generacion de codigo, con mejoras declaradas en eficiencia de tokens.

La ficha que nos ocupa no es el modelo original, sino una publicacion de cuantizaciones GGUF de la comunidad, mantenida por el usuario ngquocvinh, pensada para su ejecucion local con llama.cpp. Se trata exclusivamente de una conversion de pesos: no se ha realizado entrenamiento ni ajuste fino alguno. La licencia del modelo base es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal multimodal con MoE disperso hibrido (Gated DeltaNet linear attention + Qwen Sparse Attention), codificador de vision, MTP |
| Parametros totales | 35.000 millones (35B) |
| Parametros activos | 3.000 millones (3B) por token; 8 expertos enrutados + 1 compartido de 256 |
| Longitud de contexto | 1.048.576 tokens (nativa, segun Qwen) |
| Tipos de cuantizacion | GGUF (se menciona Q4_K_M como ejemplo; el resto de variantes se publican de forma progresiva) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (generado desde un BF16 GGUF bloqueado, con imatrix especifico del modelo) |

## Arquitectura y entrenamiento

La arquitectura del modelo base combina dos mecanismos de atencion en sus 40 capas: Gated DeltaNet (atencion lineal) y Qwen Sparse Attention, lo que reduce el coste asociado al contexto largo. Sobre esa columna vertebral se dispone una capa MoE con 256 expertos, de los que se enrutan 8 mas 1 compartido por token, resultando en 3B parametros activos sobre un total de 35B. A ello se suman 20B parametros en embeddings n-gram y 2B en MTP (multi-token prediction), y un codificador de vision que habilita la entrada image-text-to-text.

En cuanto al entrenamiento, la informacion disponible no detalla el numero de tokens, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO; esos datos corresponden a la model card oficial de Qwen, que no se incluye en la informacion proporcionada. Lo que si se especifica es el proceso de esta publicacion concreta: las cuantizaciones GGUF se generan directamente desde un unico GGUF BF16 bloqueado, convertido desde la revision upstream `c06f0c19d9411aba77f8d5948f69ae825c7161cb`, usando una importance matrix especifica del modelo. No se recuantiza nunca un GGUF ya cuantizado, y cada artefacto debe superar una prueba real de carga en llama.cpp y generacion no vacia antes de publicarse.

## Capacidades

- Generacion de texto y razonamiento en modo thinking y non-thinking (la model card recomienda parametros de muestreo distintos para cada modo).
- Entrada multimodal image-text-to-text gracias al codificador de vision integrado.
- Generacion de codigo y tareas de programacion, con capacidades agénticas de largo horizonte declaradas por Qwen.
- Razonamiento multi-paso y uso de herramientas (la model card oficial de Qwen es la referencia para detalles de tool calling, no incluidos aqui).
- Contexto extremadamente largo (1.048.576 tokens) apto para documentos y conversaciones de gran extension.
- Prediccion multi-token (MTP) que puede acelerar la decodificacion.
- Capacidades multilingues: no disponible el detalle de idiomas soportados.

## Casos de uso

- Analisis de repositorios completos: con 1.048.576 tokens de contexto, el modelo puede ingerir varios ficheros de codigo y documentacion a la vez para responder preguntas de arquitectura o refactorizacion sin trocear el material.
- Asistente de codigo en local: al ejecutarse con llama.cpp y cuantizacion Q4_K_M, permite integrar un modelo de 35B en estaciones de trabajo con GPU de consumo, sin depender de APIs externas.
- Procesamiento de documentacion extensa: contratos, informes o manuales de cientos de miles de tokens pueden tratarse en una sola pasada, aprovechando la atencion lineal para contener el coste.
- Agentes autonomos de varios pasos: el modelo base declara capacidades agénticas mejoradas; la version GGUF permite desplegarlo en entornos aislados donde no se permite enviar datos a la nube.
- Transcripcion y descripcion de imagenes: el pipeline image-text-to-text habilita tareas de captioning, extraccion de informacion de capturas o analisis de diagramas tecnicos.
- Prototipado e investigacion: al ser una cuantizacion comunitaria con manifiesto de reproducibilidad y checksums SHA-256, resulta util para experimentos que requieran resultados verificables y ejecucion offline.
- Generacion de codigo en pipelines de CI/CD: con tool calling (segun la model card oficial) podria integrarse en flujos automatizados de revision o generacion de tests, aunque conviene validar antes su comportamiento real en esta cuantizacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card del GGUF enlaza a la imagen de resultados upstream de Qwen, pero advierte explicitamente de que no son mediciones de este paquete GGUF, por lo que no se reproducen aqui.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial; para una cuantizacion Q4_K_M de un modelo de 35B cabe esperar del orden de 20-22 GB para los pesos, mas overhead de contexto y del codificador de vision (estimacion orientativa, no confirmada en la informacion).
- GPU recomendadas: no especificadas en la informacion. Por tamano, una RTX 4090 (24 GB) podria alojar una Q4_K_M completa; para contextos largos o cuantizaciones mayores serian necesarias A100/H100 o configuraciones multi-GPU.
- GPU de consumo: plausible en RTX 4090 para cuantizaciones de 4 bits; en GPUs de 12-16 GB requeriria offload parcial a CPU con `-ngl` reducido.
- Opciones de despliegue: llama.cpp (libreria declarada), con `llama-cli` como ejemplo; tambien cabria Ollama u otros frontends compatibles con GGUF, aunque no se mencionan explicitamente.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye datos de rendimiento ni especificaciones de modelos alternativos que permitan una comparacion rigurosa.

## Limitaciones y advertencias

- Se trata de una cuantizacion comunitaria, no de un lanzamiento oficial de Qwen ni respaldado por el equipo Qwen.
- Los pesos estan cuantizados: la calidad puede degradarse respecto al BF16 original, especialmente en cuantizaciones agresivas.
- La publicacion es incremental: no todos los artefactos GGUF estan necesariamente disponibles en cada momento; conviene consultar el manifiesto de reproducibilidad.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no se han publicado evaluaciones especificas de esta cuantizacion.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Idiomas soportados: no disponible; conviene verificar el comportamiento multilingue antes de usarlo en produccion.
- Licencia Apache 2.0: permite uso comercial, pero debe conservarse la atribucion y el aviso de licencia incluidos en el repositorio.
- Requiere una version de llama.cpp compatible con Qwen4; una build generica puede no cargar el modelo correctamente.
- El contexto de 1.048.576 tokens es una especificacion del modelo base; su viabilidad practica en local depende de la VRAM disponible.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ngquocvinh/Qwen4-35B-A3B-GGUF
- Modelo base oficial: https://huggingface.co/Qwen/Qwen4-35B-A3B
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Pagina de apoyo del autor: https://ko-fi.com/ngquocvinh

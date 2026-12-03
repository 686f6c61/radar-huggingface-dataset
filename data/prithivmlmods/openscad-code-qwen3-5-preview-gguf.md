# prithivMLmods/OpenSCAD-Code-Qwen3.5-Preview-GGUF

## Resumen

OpenSCAD-Code-Qwen3.5-Preview es un modelo denso de aproximadamente 9.200 millones de parametros (9.197.093.888 segun los pesos en safetensors) derivado de Qwen/Qwen3.5-9B y ajustado por prithivMLmods sobre unas 11.000 muestras del dataset OpenSCAD-Code-to-3D-50K-HF. Su proposito es la generacion de codigo OpenSCAD (`.scad`) a partir de descripciones en lenguaje natural, es decir, convertir instrucciones textuales en modelado parametrico 3D: formas geometricas, componentes mecanicos, objetos funcionales y disenos estructurales.

Esta ficha cubre la variante GGUF del modelo, cuantizada con llama.cpp y publicada con un conjunto de ficheros que van desde Q3_K_M (4,8 GB) hasta BF16 (18,4 GB), ademas de un proyector multimodal `mmproj-bf16` de 922 MB que habilita entrada de imagen. El modelo incorpora Multi-Token Prediction (MTP) con decodificacion especulativa integrada en los propios pesos, lo que acelera la inferencia local sin necesidad de un modelo borrador separado.

Se trata de una version preview y experimental: el autor advierte explicitamente de que las salidas pueden contener artefactos, inconsistencias geometricas, errores de sintaxis o estructuras incompletas, y que el proceso de razonamiento se ha acortado respecto a Qwen3.5-9B para priorizar la velocidad de generacion de codigo. La licencia es Apache 2.0 y el unico idioma declarado es el ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (base Qwen3.5-9B) con Multi-Token Prediction (MTP) para decodificacion especulativa |
| Parametros totales | 9.197.093.888 (~9,2 B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | BF16, Q8_0, Q6_K, Q5_K_M, Q5_K_S, Q4_K_M, Q4_K_S, Q3_K_L, Q3_K_M (GGUF); mmproj-bf16 para vision |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones llama.cpp); el modelo base se distribuye en safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-9B, un transformer denso de unos 9,2 mil millones de parametros, y se ajusta mediante fine-tuning supervisado sobre aproximadamente 11.000 muestras del dataset prithivMLmods/OpenSCAD-Code-to-3D-50K-HF. El objetivo del ajuste es la traduccion de lenguaje natural a codigo OpenSCAD, un DSL declarativo para modelado 3D parametrico. No se especifican en la informacion disponible el numero total de tokens de entrenamiento, la composicion detallada del dataset ni si se aplicaron fases de RLHF o DPO.

La innovacion tecnica destacada es la integracion de Multi-Token Prediction (MTP) directamente en los pesos GGUF: la arquitectura incorpora cabezas de salida adicionales que predicen varios tokens futuros en un unico forward pass, lo que permite decodificacion especulativa sin un modelo borrador externo y acelera la inferencia local. Ademas, el ajuste reduce el proceso de "thinking" respecto al modelo base para priorizar la latencia en la generacion de codigo. El repositorio incluye un proyector multimodal (`mmproj-bf16.gguf`) que anade capacidad de entrada de imagen, coherente con el pipeline `image-text-to-text` declarado.

## Capacidades

- Generacion de codigo OpenSCAD (`.scad`) a partir de descripciones en lenguaje natural.
- Modelado 3D parametrico: formas geometricas, componentes mecanicos, objetos funcionales y disenos estructurales.
- Entrada multimodal imagen-texto mediante el fichero `mmproj-bf16.gguf` (vision).
- Razonamiento con modo "thinking" acortado respecto a Qwen3.5-9B, orientado a menor latencia.
- Decodificacion especulativa nativa via MTP integrado en los pesos GGUF.
- Generacion de texto conversacional (tag `conversational`).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas al ingles segun los metadatos del modelo.

## Casos de uso

- Prototipado rapido de piezas 3D: el usuario describe una pieza (por ejemplo, una brida con taladros y nervios) y el modelo genera el `.scad` correspondiente, que se renderiza a STL para impresion 3D o mecanizado.
- Diseno parametrico asistido: generar codigo OpenSCAD con variables y modulos reutilizables para que el ingeniero ajuste dimensiones sin reescribir la geometria.
- Educacion en CAD y programacion: producir ejemplos de codigo OpenSCAD a partir de enunciados en lenguaje natural para clases de diseno o de programacion.
- Automatizacion de pipelines de generacion de assets 3D: integrar el modelo en un flujo que reciba descripciones y emita ficheros `.scad` versionables en Git, con validacion posterior del render.
- Generacion de componentes mecanicos estandarizados: tornillos, engranajes, soportes y carcasas descritos textualmente, utiles como punto de partida en diseno mecanico.
- Asistencia en herramientas de fabricacion digital: convertir especificaciones de producto en codigo OpenSCAD para su renderizado en un servicio de impresion 3D bajo demanda.
- Exploracion multimodal de bocetos: con el proyector `mmproj-bf16`, partir de una imagen de referencia y generar el codigo del objeto representado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia segun cuantizacion: Q3_K_M 4,8 GB; Q3_K_L 5,15 GB; Q4_K_S 5,49 GB; Q4_K_M 5,83 GB; Q5_K_S 6,47 GB; Q5_K_M 6,67 GB; Q6_K 7,56 GB; Q8_0 9,79 GB; BF16 18,4 GB. Sumar 922 MB si se usa el proyector multimodal.
- GPU recomendadas: no especificadas por el autor. Por tamano, una RTX 4090 (24 GB) permite BF16 completo; GPUs de 8-12 GB cubren las cuantizaciones Q4 y Q5; A100/H100 para despliegues de mayor concurrencia.
- Cabe en GPU de consumo: si, desde cuantizaciones Q3/Q4 en GPUs de 6-8 GB, y Q8/BF16 en GPUs de 12-24 GB.
- Opciones de despliegue: llama.cpp (cuantizaciones generadas con esta herramienta), y por el tag `text-generation-inference` tambien TGI; Ollama y vLLM no se mencionan explicitamente en la informacion disponible.
- Latencia y throughput: no disponibles; el autor indica que MTP acelera la inferencia local mediante decodificacion especulativa, pero sin cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especialidad | Licencia | Formato |
|---|---|---|---|---|---|
| OpenSCAD-Code-Qwen3.5-Preview | ~9,2 B | no disponible | Texto/imagen a codigo OpenSCAD | Apache 2.0 | GGUF, safetensors |
| Qwen/Qwen3.5-9B (base) | ~9 B | no disponible | Proposito general | no disponible en la informacion | safetensors |
| Alternativas especializadas en generacion de codigo OpenSCAD | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks ni de modelos comparables especificos de generacion de codigo OpenSCAD en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo experimental y en preview: el autor advierte de posibles artefactos, inconsistencias geometricas, errores de sintaxis e estructuras incompletas; requiere inspeccion, depuracion y refinamiento manual.
- Riesgo de alucinacion en el codigo generado: puede producir APIs o construcciones de OpenSCAD inexistentes o geometricamente invalidas.
- Proceso de razonamiento acortado respecto a Qwen3.5-9B, lo que puede reducir la calidad en tareas complejas a cambio de menor latencia.
- Solo soporta ingles segun los metadatos; el rendimiento en castellano no esta garantizado.
- Longitud de contexto no documentada, lo que limita la planificacion de conversaciones largas o ficheros `.scad` extensos.
- Licencia Apache 2.0 permite uso comercial, pero el estado preview desaconseja su uso en produccion sin validacion humana del codigo generado.
- Los sesgos conocidos del modelo no estan documentados en la informacion disponible.

## Enlaces

- Modelo GGUF en Hugging Face: https://huggingface.co/prithivMLmods/OpenSCAD-Code-Qwen3.5-Preview-GGUF
- Modelo base (safetensors): https://huggingface.co/prithivMLmods/OpenSCAD-Code-Qwen3.5-Preview
- Dataset de entrenamiento: https://huggingface.co/datasets/prithivMLmods/OpenSCAD-Code-to-3D-50K-HF
- llama.cpp: https://github.com/ggml-org/llama.cpp

# netprojects/Nemotron-Labs-Cascade-3-30B-A3B-LayerFit-MLX-8bit

## Resumen

Nemotron-Labs-Cascade-3-30B-A3B-LayerFit-MLX-8bit es una cuantizacion a 8 bits en formato MLX del modelo Nemotron-Labs-Cascade-3-30B-A3B de NVIDIA, orientada a su ejecucion en Macs con Apple Silicon. El modelo original es un transformer de tipo mixto (Mamba + atencion) con arquitectura de mezcla de expertos (MoE) de 30.000 millones de parametros totales y aproximadamente 3.000 millones activos por token, con una ventana de contexto de hasta 1M de tokens.

El propietario de esta variante es el usuario netprojects, que aplica su receta de cuantizacion LayerFit v3 para reducir el impacto del redondeo respecto a una cuantizacion uniforme de 8 bits del mismo tamano. El resultado ocupa 33,6 GB en disco y se distribuye con la libreria mlx-lm, manteniendo funcionamiento de tool calling y etiquetas think para razonamiento.

Su relevancia radica en que permite ejecutar localmente en hardware consumer de Apple un modelo MoE de 30B con contexto de hasta 1M tokens, con perdida minima de fidelidad respecto al BF16 original segun las metricas publicadas por el autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE hibrida Mamba + atencion (nemotron_h), capas de expertos con 128 expertos cada una |
| Parametros totales | 30B (30.000 millones) |
| Parametros activos | ~3B por token |
| Longitud de contexto | 1.000.000 tokens |
| Tipos de cuantizacion | 8-bit MLX (receta LayerFit v3); el autor ofrece tambien 6, 4, 3, 2.5, 2 y variantes TCQ |
| Idiomas soportados | no disponible |
| Licencia | openmdw-1.1 (etiquetada como "other" en Hugging Face) |
| Formato de pesos | MLX safetensors (33,6 GB) |
| Libreria | mlx / mlx-lm |
| Hardware objetivo | Apple Silicon (Macs de 64 GB o mas para esta variante) |

## Arquitectura y entrenamiento

El modelo base es un MoE de 30B parametros con unos 3B activos por token, disenado por NVIDIA para tareas de agentic coding, uso de herramientas y razonamiento. Su arquitectura combina capas Mamba (espacio de estado) con atencion y 23 capas de expertos, cada una con 128 expertos. Esta mezcla permite gestionar contextos largos (hasta 1M tokens) con coste computacional reducido por token.

Esta variante concreta no se entrena: es una cuantizacion post-entrenamiento a 8 bits mediante la receta LayerFit v3 de NetProjects. La receta busca el rango de redondeo de cada grupo de pesos usando la relevancia de cada entrada en texto de muestra; en las capas de expertos, cada experto se redondea con el texto que realmente se enruta hacia el, escogiendo el redondeo mas cercano al original en texto reservado. El conjunto de calibracion mezcla respuestas propias del modelo, texto general, codigo y varios idiomas, incluyendo el conjunto de calibracion de oMLX (Apache-2.0). Expertos, atencion, capas Mamba, experto compartido, embeddings y capa de salida se cuantizan a 8 bits; routers y normas se mantienen en BF16. La receta esta publicada en `layerfit-recipe.json`.

## Capacidades

- Generacion de texto y conversacion multi-turno.
- Razonamiento con modo de pensamiento (etiquetas think).
- Uso de herramientas (tool calling / function calling), confirmado por el autor.
- Razonamiento agentico y multi-paso orientado a programacion.
- Capacidad de contexto largo (hasta 1M tokens), adecuada para repositorios, documentos extensos o sesiones agenticas largas.
- Soporte multilingue: los idiomas concretos no estan listados; el texto de calibracion incluye varios idiomas.
- Ejecucion local en Macs con Apple Silicon mediante mlx-lm.

## Casos de uso

- Asistente de programacion local en Mac: con tool calling y 1M de tokens de contexto, el modelo puede recibir fragmentos grandes de un repositorio y responder con acciones estructuradas invocando funciones, sin salir del portatil.
- Automatizacion de agentes de escritorio: agentes que ejecutan comandos o editan ficheros usando function calling y razonamiento multi-paso, ejecutandose en local con privacidad total.
- Analisis de documentos extensos: contratos, informes o libros completos que caben en la ventana de 1M tokens permiten consultas sin fragmentacion ni perdida de contexto entre secciones.
- Razonamiento con modo think para tareas matematicas y logicas: el modelo puede activar etiquetas think para descomponer problemas antes de responder.
- Codigo asistido en IDE con inferencia local: integrado con extensiones que hablan con mlx-lm, evitando enviar codigo propietario a la nube.
- Evaluacion e investigacion de MoE: investigadores pueden perfilado de enrutamiento, analisis de expertos y experimentos de cuantizacion sobre un MoE de 30B en hardware Apple, sin GPU dedicada.
- Chat multi-turno con privacidad reforzada: conversaciones largas que conservan contexto durante horas gracias a la ventana de 1M tokens, con los pesos en disco local.

## Benchmarks y rendimiento

Datos publicados por el autor de la cuantizacion (evaluacion del propio build frente al original, no benchmarks estandar de capacidad del modelo):

| Build | Tamano | Mismo siguiente token, respuestas propias | Mismo siguiente token, documentos | KL respuestas propias | KL documentos | GSM8K (50 preguntas) | Memoria pico |
|---|---|---|---|---|---|---|---|
| LayerFit 8-bit (este) | 33,6 GB | 97,8% | 95,1% | 0,0058 | 0,0155 | 47/50 | 35,5 GB |
| Plain 8-bit, mismo tamano | 33,6 GB | 97,4% | 94,3% | 0,0063 | 0,0204 | 48/50 | 35,5 GB |
| oQ8e (dsif2012) | 33,6 GB | 97,8% | 95,0% | 0,0051 | 0,0162 | – | – |
| LayerFit 6-bit | 26,2 GB | 97,8% | 94,5% | 0,0062 | 0,0190 | 47/50 | 28,2 GB |
| LayerFit 4-bit | 18,9 GB | 96,7% | 92,2% | 0,0116 | 0,0397 | 46/50 | 20,8 GB |
| LayerFit 3-bit | 15,2 GB | 95,2% | 88,9% | 0,0265 | 0,0834 | 47/50 | 17,2 GB |
| LayerFit 2.5-bit | 13,4 GB | 93,7% | 85,8% | 0,0461 | 0,1423 | 47/50 | 15,4 GB |

No se han publicado en la informacion disponible resultados de benchmarks estandar (MMLU, HumanEval, etc.) del modelo base usando esta cuantizacion.

## Requisitos de hardware

- VRAM/unified memory estimada: 35,5 GB de memoria pico en las pruebas del autor con este build; el fichero pesa 33,6 GB.
- Mac recomendados: 64 GB de memoria unificada o mas para este build de 8 bits (segun la tabla del autor). Para 48 GB el autor recomienda la variante de 6 bits (26,2 GB); para 32 GB la de 4 bits; para 24 GB las de 3 o 2,5 bits.
- GPU compatibles: Apple Silicon (series M con memoria unificada). No esta disenado para GPU NVIDIA ni AMD; usa la libreria mlx.
- Despliegue: mlx-lm (libreria oficial de MLX). El autor ofrece tambien builds GGUF para llama.cpp. Las variantes TCQ requieren `--trust-remote-code`.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Build | Tamano | Fidelidad (KL docs) | GSM8K (50) | Notas |
|---|---|---|---|---|
| LayerFit 8-bit (este build) | 33,6 GB | 0,0155 | 47/50 | Receta LayerFit v3, mlx-lm |
| Plain 8-bit (misma base) | 33,6 GB | 0,0204 | 48/50 | Redondeo uniforme; mayor KL |
| oQ8e (dsif2012) | 33,6 GB | 0,0162 | – | Build publico de terceros |
| LayerFit 6-bit (misma serie) | 26,2 GB | 0,0190 | 47/50 | 7 GB menos; recomendado por el autor para la mayoria de Macs |

Alternativas de otro tamano o del modelo base BF16: no disponibles en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; dependen del modelo base de NVIDIA y de los datos de calibracion.
- Riesgo de alucinacion: presente como en cualquier LLM; la cuantizacion introduce ademas divergencia menor respecto a BF16 (KL 0,0058 en respuestas propias; 0,0155 en documentos).
- Fidelidad: en tareas sensibles se recomienda validar; GSM8K (50 preguntas) pasa de 48/50 en 8-bit uniforme a 47/50 en este build, mostrando que la cuantizacion LayerFit no garantiza mejora en todas las metricas.
- Licencia: openmdw-1.1 (etiquetada como "other" en la ficha de HF); revisar terminos antes de uso comercial. LayerFit es una marca de NetProjects; la receta esta publicada en GitHub con su propia licencia.
- Hardware: solo Apple Silicon con MLX; no ejecuta en GPU NVIDIA/AMD sin reconvertir a otro formato (hay GGUF del mismo autor).
- Idiomas: no se documenta la lista de idiomas soportados.
- Contexto: aunque el modelo declara 1M tokens, en Macs con 64 GB el contexto util estara limitado por la memoria disponible tras cargar los 33,6 GB de pesos.
- Confianza en el recuento de parametros: Hugging Face marca el recuento como no verificado por la plataforma; los datos de arquitectura provienen de la ficha del autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/netprojects/Nemotron-Labs-Cascade-3-30B-A3B-LayerFit-MLX-8bit
- Modelo base de NVIDIA: https://huggingface.co/nvidia/Nemotron-Labs-Cascade-3-30B-A3B
- Receta LayerFit: https://github.com/internet-projects/layerfit
- Conjunto de calibracion oMLX: https://github.com/jundot/omlx
- Licencia openmdw-1.1: https://openmdw.ai/license/1-1/
- Build 6-bit: https://huggingface.co/netprojects/Nemotron-Labs-Cascade-3-30B-A3B-LayerFit-MLX-6bit
- Build 4-bit: https://huggingface.co/netprojects/Nemotron-Labs-Cascade-3-30B-A3B-LayerFit-MLX-4bit
- Build 3-bit: https://huggingface.co/netprojects/Nemotron-Labs-Cascade-3-30B-A3B-LayerFit-MLX-3bit
- Build 2.5-bit: https://huggingface.co/netprojects/Nemotron-Labs-Cascade-3-30B-A3B-LayerFit-MLX-2.5bit
- Build TCQ 2.5-bit: https://huggingface.co/netprojects/Nemotron-Labs-Cascade-3-30B-A3B-LayerFit-TCQ-MLX-2.5bit
- Build 2-bit: https://huggingface.co/netprojects/Nemotron-Labs-Cascade-3-30B-A3B-LayerFit-MLX-2bit
- Build TCQ 1.75-bit: https://huggingface.co/netprojects/Nemotron-Labs-Cascade-3-30B-A3B-LayerFit-TCQ-MLX-1.75bit
- GGUF para llama.cpp: https://huggingface.co/netprojects/Nemotron-Labs-Cascade-3-30B-A3B-GGUF
- Build publico oQ8e: https://huggingface.co/dsif2012/Nemotron-Labs-Cascade-3-30B-A3B-oQ8e
- Build publico oQ6e: https://huggingface.co/dsif2012/Nemotron-Labs-Cascade-3-30B-A3B-oQ6e
- Build publico oQ4e: https://huggingface.co/dsif2012/Nemotron-Labs-Cascade-3-30B-A3B-oQ4e
- Build publico oQ3.5e: https://huggingface.co/masaomi346/Nemotron-Labs-Cascade-3-30B-A3B-oQ3.5e
- Catalogo de NetProjects: https://huggingface.co/netprojects

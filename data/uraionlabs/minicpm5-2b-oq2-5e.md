# UraionLabs/MiniCPM5-2B-oQ2.5e

## Resumen

MiniCPM5-2B-oQ2.5e es una cuantizacion de precision mixta en formato MLX del modelo OpenBMB/MiniCPM5-2B, publicada por Uraion Labs. El modelo original, desarrollado por OpenBMB, es un transformer denso de 2.520 millones de parametros (1.980 millones sin contar los embeddings) construido sobre la arquitectura estandar LlamaForCausalLM con Grouped-Query Attention (16 cabezas de consulta y 2 de clave-valor, dimension de cabeza 128) y una ventana de contexto nativa de 131.072 tokens.

El problema que resuelve esta variante concreta es el despliegue local en Apple Silicon con un consumo de almacenamiento inferior a 1 GB. Mediante el flujo de cuantizacion oMLX oQe, Uraion Labs aplica una base de 2 bits con asignacion de sensibilidad guiada por matriz de importancia: 17 capas se elevan a 5 bits, 8 capas a 6 bits y la cabeza de salida (lm_head) se preserva a 8 bits, lo que resulta en aproximadamente 3,0 bits efectivos por peso y un tamano de 0,97 GB.

Es relevante ahora porque permite ejecutar un modelo de clase 2B con contexto largo, capacidades de tool calling y razonamiento agentico en portatiles Mac consumer, sin GPU dedicada. La licencia Apache-2.0 facilita su integracion comercial, y la compatibilidad directa con mlx-lm y oMLX reduce la friccion de adopcion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LlamaForCausalLM (transformer denso, GQA) |
| Parametros totales | 2.516.756.480 (~2,52B) |
| Parametros activos | no aplica (modelo denso) |
| Parametros sin embeddings | 1.981.982.720 (~1,98B) |
| Longitud de contexto | 131.072 tokens |
| Tipos de cuantizacion | oQ2.5e: base 2 bits con mezcla 2/5/6/8 bits (17 capas a 5 bits, 8 capas a 6 bits, lm_head a 8 bits), grupo 64, modo affine, tensores no cuantizados en BF16 |
| Idiomas soportados | en, zh |
| Licencia | Apache-2.0 |
| Formato de pesos | MLX safetensors |
| Capas | 42 |
| Atencion | GQA, 16 cabezas Q / 2 cabezas KV, dimension de cabeza 128 |
| Bits efectivos por peso | ~3,0 |
| Tamano de pesos | 0,97 GB (990,44 MB) |
| Runtime objetivo | Apple Silicon macOS (omlx, mlx-lm) |
| Dataset de calibracion | oqe_code_multilingual (294 muestras) |

## Arquitectura y entrenamiento

El modelo base es un transformer denso con la arquitectura LlamaForCausalLM estandar, lo que garantiza compatibilidad con los runtimes de inferencia habituales. Emplea Grouped-Query Attention con 16 cabezas de consulta y 2 de clave-valor, una configuracion que reduce el coste de memoria de la cache KV y facilita el manejo del contexto de 131.072 tokens. Consta de 42 capas y 2.516.756.480 parametros totales, de los cuales 1.981.982.720 son no-embedding.

El entrenamiento del modelo original de OpenBMB se basa en el curriculo de datos UltraData, que incluye Ultra-FineWeb, UltraX-Preview, Ultra-FineWeb-L3, UltraData-Math, UltraData-Code, UltraData-SFT-2605, UltraData-SFT-Agent-2609 y UltraData-RL-2609. La presencia de datasets especificos de SFT y RL indica fases de ajuste supervisado y aprendizaje por refuerzo orientadas a agentes y uso de herramientas. La model card no detalla el numero exacto de tokens de entrenamiento ni la composicion porcentual del corpus.

La innovacion tecnica de esta ficha es la cuantizacion: el flujo oQe de oMLX asigna precision de forma no uniforme segun la sensibilidad de cada capa, medida mediante matrices de importancia, preservando la cabeza de salida a 8 bits mientras comprime el grueso del modelo a 2 bits. El resultado es un checkpoint de menos de 1 GB que mantiene un formato estandar de MLX, sin necesidad de kernels personalizados.

## Capacidades

- Generacion de texto conversacional multi-turno en ingles y chino.
- Razonamiento y resolucion de problemas, segun los tags del modelo (reasoning).
- Generacion y asistencia de codigo (coding), reforzada por el dataset UltraData-Code y la calibracion sobre codigo multilingue.
- Tool calling y function calling, con soporte para generacion de salida estructurada.
- Flujos agenticos y razonamiento multi-paso (agent, agentic), respaldados por UltraData-SFT-Agent-2609 y UltraData-RL-2609.
- Contexto largo de 131.072 tokens para sintesis de documentos y razonamiento sobre repositorios completos.
- Capacidades matematicas derivadas de UltraData-Math.
- Inferencia local en Apple Silicon mediante mlx-lm y oMLX.
- No se mencionan capacidades de vision ni audio en la informacion disponible.

## Casos de uso

- Asistente de codigo en local: el modelo puede integrarse en el flujo de trabajo de un desarrollador en macOS para autocompletar, explicar y refactorizar codigo sin enviar el codigo a servicios externos, gracias a su soporte de tool calling y su calibracion sobre codigo multilingue.
- Agente de automatizacion de tareas: con function calling y razonamiento multi-paso, puede orquestar llamadas a APIs y herramientas en pipelines agenticos ejecutados integramente en el portatil del usuario.
- Procesamiento de documentos largos: la ventana de 131.072 tokens permite resumir, extraer informacion y responder preguntas sobre contratos, informes o libros completos en una sola pasada.
- Razonamiento sobre repositorios: su contexto largo y sus capacidades de codigo lo hacen adecuado para analizar un repositorio completo, localizar dependencias y proponer cambios coherentes con el conjunto del proyecto.
- Atencion al cliente automatizada en el dispositivo: conversaciones multi-turno con historial extenso sin coste de API ni latencia de red, adecuado para aplicaciones de escritorio o demos offline.
- Prototipado rapido de aplicaciones LLM: con menos de 1 GB de pesos, es viable distribuirlo dentro de una aplicacion macOS o usarlo como modelo de desarrollo antes de escalar a variantes mayores de la familia oQ.
- Educacion e investigacion: permite experimentar con tecnicas de cuantizacion de precision mixta y evaluar el impacto de 2 bits base en tareas de razonamiento en hardware consumer.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card unicamente menciona que el modelo base alcanza una media de 53,9 en el conjunto de evaluacion propio de OpenBMB, sin desglose por tarea ni resultados de esta variante cuantizada.

## Requisitos de hardware

- VRAM o memoria unificada: los pesos ocupan 0,97 GB; con cache KV para contexto largo, se recomienda un minimo de 4 GB de memoria unificada y 8-16 GB para aprovechar contextos de decenas de miles de tokens.
- GPU compatibles: exclusivamente Apple Silicon (series M1, M2, M3, M4 y posteriores). No esta soportado en CUDA ni en GPU dedicadas de NVIDIA o AMD.
- Cabe en cualquier Mac con chip Apple Silicon; los modelos con 8 GB de memoria unificada pueden ejecutarlo con contexto moderado, y los de 16 GB o mas permiten contextos amplios.
- Opciones de despliegue: mlx-lm y oMLX. No es compatible con vLLM, llama.cpp, Ollama ni TGI, ya que el formato es MLX safetensors.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MiniCPM5-2B-oQ2.5e (esta ficha) | 2,52B | 131.072 | MLX safetensors 2-bit mixto | Apache-2.0 | Hugging Face, 19 descargas |
| MiniCPM5-2B-oQ8e (misma familia) | 2,52B | 131.072 | MLX safetensors 8-bit | Apache-2.0 | Hugging Face, 2,49 GB |
| MiniCPM5-2B-oQ4e (misma familia) | 2,52B | 131.072 | MLX safetensors 4-bit mixto | Apache-2.0 | Hugging Face, 1,38 GB |
| openbmb/MiniCPM5-2B (modelo base) | 2,52B | 131.072 | safetensors BF16 | Apache-2.0 | Hugging Face |

Dentro de la familia oQ, la variante oQ2.5e ofrece el menor tamano (0,97 GB) a costa de una mayor agresividad en la cuantizacion; oQ3.5e (1,17 GB) y oQ4e (1,38 GB) preservan mas capas en precision alta y probablemente conservan mejor la calidad, aunque no se han publicado comparativas de rendimiento entre variantes. No se dispone de datos de benchmarks que permitan comparar con modelos de otros autores de la misma categoria.

## Limitaciones y advertencias

- La cuantizacion a 2 bits base con mezcla puede degradar la coherencia y la precision en tareas de razonamiento complejo frente al modelo original en BF16; no hay evaluaciones publicadas que cuantifiquen esta perdida.
- Solo soporta ingles y chino de forma nativa; el rendimiento en castellano no esta garantizado ni evaluado.
- Riesgo de alucinacion inherente a los modelos de 2B, especialmente en contextos largos donde la recuperacion de informacion distante puede fallar.
- La ventana de 131.072 tokens es nominal; el rendimiento efectivo en contextos muy largos no esta documentado para esta variante cuantizada.
- Exclusivo de Apple Silicon: no puede desplegarse en servidores con GPU NVIDIA, lo que limita su uso en produccion backend.
- La licencia Apache-2.0 permite uso comercial, pero se recomienda verificar las condiciones del modelo base y de los datasets de entrenamiento citados.
- El numero de descargas (19) y la ausencia de likes indican una adopcion muy temprana; no hay evidencia de comunidad ni de validacion independiente.
- El dataset de calibracion esta orientado a codigo multilingue (294 muestras), por lo que la preservacion de calidad en tareas no relacionadas con codigo puede ser menor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/UraionLabs/MiniCPM5-2B-oQ2.5e
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-2B
- Variante oQ8e: https://huggingface.co/UraionLabs/MiniCPM5-2B-oQ8e
- Variante oQ6e: https://huggingface.co/UraionLabs/MiniCPM5-2B-oQ6e
- Variante oQ5e: https://huggingface.co/UraionLabs/MiniCPM5-2B-oQ5e
- Variante oQ4e: https://huggingface.co/UraionLabs/MiniCPM5-2B-oQ4e
- Variante oQ3.5e: https://huggingface.co/UraionLabs/MiniCPM5-2B-oQ3.5e
- Variante oQ3e: https://huggingface.co/UraionLabs/MiniCPM5-2B-oQ3e
- Variante oQ2.7e: https://huggingface.co/UraionLabs/MiniCPM5-2B-oQ2.7e
- Repositorio oMLX: https://github.com/jundot/omlx
- Repositorio mlx-lm: https://github.com/ml-explore/mlx-examples/tree/main/llms/mlx_lm
- Paper citado (arXiv 2506.07900): https://arxiv.org/abs/2506.07900
- Paper citado (arXiv 2602.09003): https://arxiv.org/abs/2602.09003
- Sitio de Uraion Labs: https://www.uraionlabs.com

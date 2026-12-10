# patrickamadeus/alfworld_Llama-3.2-3B_MemoSim-r2_nomem_bs16_ILSR.3000.5304

## Resumen

El modelo `alfworld_Llama-3.2-3B_MemoSim-r2_nomem_bs16_ILSR.3000.5304` es un ajuste fino completo (full fine-tune) de `meta-llama/Llama-3.2-3B-Instruct`, publicado por el usuario de Hugging Face patrickamadeus. No es un modelo de proposito general: es un artefacto de investigacion especializado en tareas de agente dentro del benchmark ALFWorld (TextWorld), un entorno de tareas domesticas en el que el modelo debe navegar, manipular objetos y completar instrucciones en lenguaje natural mediante acciones textuales.

El nombre codifica la receta de entrenamiento: benchmark `alfworld`, modelo base `Llama-3.2-3B`, brazo experimental `MemoSim-r2`, batch efectivo 16 y una unica etapa `ILSR` que combina filas de experto con filas de reflexion generadas por un modelo Qwen (denominado en la model card como "Qwen3.8-27B-FP8") y filtradas por el propio modelo base. Los pesos publicados son una instantanea en el paso 3.000 de un calendario de 5.304 pasos, es decir, aproximadamente 1,13 epocas sobre 42.421 filas.

Su relevancia es acotada pero clara para quien investiga agentes LLM: demuestra que un modelo de 3.600 millones de parametros, con ajuste fino supervisado sobre datos de experto mas reflexiones simuladas, alcanza un 85,2 % de exito en 128 episodios del split "seen" de ALFWorld. Es un modelo para reproducir y comparar recetas de entrenamiento de agentes, no para despliegue general en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2), ajuste fino completo |
| Parametros totales | 3.606.752.256 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 4.096 tokens (longitud maxima de entrenamiento) |
| Tipos de cuantizacion | no disponible (repo solo con safetensors en bf16) |
| Idiomas soportados | no disponible (heredados del base, sin evaluacion publicada) |
| Licencia | llama3.2 (Llama 3.2 Community License) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es la de Llama 3.2 3B Instruct sin modificaciones estructurales: transformer decoder-only denso con atencion por cabezas agrupadas (GQA) y tokenizador Llama 3. El ajuste es completo (no LoRA) mediante LlamaFactory SFT, con learning rate 1e-5, scheduler coseno con 3 % de warmup por etapa, precision bf16, AdamW paginado de 8 bits, longitud maxima 4.096 tokens y semilla 0.

La etapa unica `ILSR` mezcla y baraja dos fuentes de datos: 21.335 filas de experto del dataset `osunlp/early-experience` (`alfworld/expert_sft.jsonl`) y 21.086 filas de reflexion escritas por un modelo Qwen grande (identificado como "Qwen3.8-27B-FP8" en la model card) a partir de las alternativas del propio modelo base y sus resultados simulados con MemoSim (variante r2), filtradas por el modelo base segun los criterios D-108 y D-128. En total, 42.421 filas, batch efectivo de 16 filas por paso (cada paso equivale a una actualizacion del optimizador) y 5.304 pasos programados. Los pesos publicados corresponden al paso 3.000, por lo que el modelo no esta entrenado hasta el final del calendario.

## Capacidades

- Generacion de texto y razonamiento paso a paso orientado a la resolucion de tareas de agente en entornos textuales.
- Planificacion y ejecucion de acciones en ALFWorld: navegacion entre habitaciones, localizacion de objetos, manipulacion (tomar, colocar, abrir, calentar, enfriar, limpiar) y cumplimiento de instrucciones compuestas.
- Formato de interaccion de agente con observaciones y acciones textuales, aprendido de las trayectorias de experto.
- Reflexion sobre alternativas de accion: el entrenamiento incluye filas de reflexion, lo que favorece la correccion de cursos de accion erroneos.
- Capacidades heredadas del base Llama-3.2-3B-Instruct (generacion general, codigo basico, multilingue), aunque no han sido evaluadas ni preservadas explicitamente en este ajuste.
- No hay evidencia publicada de soporte de tool calling estructurado, vision, audio ni modo de razonamiento explicito con etiquetas think.

## Casos de uso

- Investigacion en agentes LLM: sirve como punto de comparacion reproducible para medir el efecto de mezclar datos de experto con reflexiones simuladas en ALFWorld, con un resultado de referencia del 85,2 % de exito.
- Reproduccion de recetas de ajuste fino: el nombre del repositorio documenta batch, etapas y pasos, lo que permite replicar el entrenamiento con LlamaFactory y verificar la curva de aprendizaje en el paso 3.000 frente al 5.304.
- Evaluacion de tecnicas de sintesis de datos: util para estudiar si las reflexiones generadas por un modelo mayor y filtradas por el modelo base mejoran la politica de un modelo de 3B en tareas de manipulacion textual.
- Baseline para busqueda y planificacion: puede integrarse como politica base en un bucle de agente con un planificador externo (por ejemplo, busqueda en arbol o reflexion) para comparar el rendimiento del modelo solo frente al modelo asistido.
- Entornos educativos: ejemplo didactico de como se documenta una instantanea intermedia de entrenamiento y de como se interpreta la nomenclatura de checkpoints en experimentos de agentes.
- Pruebas de robustez y analisis de fallos: con 128 episodios de validacion y semillas fijas, es adecuado para analizar patrones de error en tareas domesticas (objetos no encontrados, acciones invalidas, bucles).
- No se recomienda su uso en atencion al cliente, generacion de codigo en produccion ni tareas genericas: el ajuste esta sesgado hacia el formato y el vocabulario de ALFWorld.

## Benchmarks y rendimiento

| Benchmark | Metrica | Resultado | Condiciones |
|---|---|---|---|
| ALFWorld (split seen) | Tasa de exito | 85,2 | 128 episodios, semillas 1000+, 50 pasos maximos, temperatura 0,4, pesos en el paso 3.000 de 5.304 |

No se han publicado en la informacion disponible resultados de MMLU, HumanEval, GSM8K ni de otros benchmarks de proposito general, ni comparaciones numericas con modelos alternativos.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: en torno a 7,2 GB solo para pesos, mas cache KV y activaciones; un presupuesto practico de 10-12 GB para contexto de 4.096 tokens.
- En cuantizacion de 8 bits: aproximadamente 4 GB de pesos; en 4 bits, en torno a 2 GB, aunque no se han publicado pesos cuantizados en el repositorio.
- GPU consumer: cabe en RTX 3090, RTX 4090, RTX 4080 y tarjetas con 12 GB o mas en bf16; en 4 bits podria ejecutarse en GPUs de 8 GB.
- GPU de datacenter: A100, H100 y L40S son adecuadas y permiten mayor paralelismo y throughput.
- Despliegue: compatible con vLLM, TGI, llama.cpp y Ollama tras convertir los pesos a GGUF; al ser un Llama 3.2 estandar, las herramientas habituales funcionan sin cambios.
- Latencia y throughput: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | ALFWorld (seen) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (Llama-3.2-3B + SFT ALFWorld) | 3,6 B | 4.096 | 85,2 % | llama3.2 | Hugging Face |
| meta-llama/Llama-3.2-3B-Instruct (base) | 3,2 B | 128 K | no disponible | llama3.2 | Hugging Face |
| Alternativas de agente en ALFWorld (por ejemplo, ReAct con modelos mayores) | variable | variable | no disponible en la informacion proporcionada | variable | variable |

La comparacion cuantitativa con otros ajustes de agente en ALFWorld no esta disponible en la informacion proporcionada. El base Llama-3.2-3B-Instruct no esta entrenado para el formato de acciones de ALFWorld, por lo que su tasa de exito sin ajuste seria previsiblemente muy inferior, aunque no se aporta cifra.

## Limitaciones y advertencias

- Modelo especializado: el ajuste esta orientado al formato y vocabulario de ALFWorld; su rendimiento en tareas generales puede degradarse respecto al base.
- Instantanea intermedia: los pesos corresponden al paso 3.000 de 5.304, por lo que no representan el modelo totalmente entrenado.
- Contexto limitado a 4.096 tokens, insuficiente para conversaciones o documentos largos.
- Riesgo de alucinacion y de acciones invalidas fuera del entorno de entrenamiento; no se han publicado analisis de errores.
- Sesgos: no se han documentado evaluaciones de sesgo, toxicidad ni equidad; se heredan los del base Llama 3.2.
- Idiomas: no hay evaluacion multilingue publicada; el entrenamiento se realizo sobre datos en ingles de ALFWorld.
- Licencia Llama 3.2: permite uso comercial bajo condiciones (atribucion "Built with Llama", politica de uso aceptable y umbral de 700 millones de usuarios mensuales para solicitar licencia adicional); conviene revisar los terminos antes de un despliegue comercial.
- Sin garantias de produccion: no hay model card completa, pipeline declarado ni evaluacion independiente; el numero de descargas (19) y likes (0) indica un uso muy limitado.
- El repositorio no incluye estado del optimizador, solo pesos, lo que impide reanudar el entrenamiento desde el paso 3.000.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/patrickamadeus/alfworld_Llama-3.2-3B_MemoSim-r2_nomem_bs16_ILSR.3000.5304
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Dataset de experto citado: https://huggingface.co/datasets/osunlp/early-experience
- Licencia Llama 3.2: https://www.llama.com/llama3_2/license/
- Repositorio de entrenamiento citado (LlamaFactory): https://github.com/hiyouga/LLaMA-Factory
- Entorno de evaluacion citado (verl-agent): https://github.com/langfengQ/verl-agent
- Benchmark ALFWorld: https://alfworld.github.io/

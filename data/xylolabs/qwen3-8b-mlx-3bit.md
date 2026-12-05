# Xylolabs/Qwen3-8B-MLX-3bit

## Resumen

Qwen3-8B-MLX-3bit es una cuantizacion en formato MLX affine de 3 bits del modelo denso Qwen3-8B, publicada por Xylolabs. El objetivo es permitir la inferencia del modelo base en equipos Apple Silicon con memoria unificada limitada, donde los pesos en BF16 (aproximadamente 16 GB) no caben con comodidad. El resultado son 4.419 GB de pesos a 4.32 bits por peso efectivos, con un compromiso medido de calidad frente al modelo original en BF16.

El modelo base Qwen3-8B, desarrollado por el equipo Qwen de Alibaba, es un transformer causal denso de 8.190 millones de parametros totales (6.950 millones sin contar embeddings), 36 capas y atencion con GQA (32 cabezas de consulta y 8 de clave-valor). Soporta un contexto nativo de 32.768 tokens ampliable a 131.072 mediante YaRN, y combina modos de razonamiento y de dialogo general en un mismo modelo.

La relevancia de esta ficha es practica: es una de las pocas cuantizaciones de Qwen3-8B orientadas especificamente a MLX y a memorias pequenas, con una metodologia de cuantizacion documentada (Full-Hessian 2-pass OBS con reconstruccion por bloques) y una evaluacion de divergencia KL publicada frente al BF16. Eso permite decidir con datos si merece la pena bajar de 4 bits para ganar margen de memoria en un Mac.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal denso (Qwen3), atencion GQA, 36 capas |
| Parametros totales | 8.190.735.360 (8.2B); 6.95B sin embeddings |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 32.768 tokens nativos; 131.072 con YaRN |
| Tipos de cuantizacion | MLX affine de 3 bits con mapa de precision mixta (MLP a 3 bits, atencion mixta 3/4 bits, embeddings y LM head a 6 bits, RMSNorm en BF16), group size 64, 4.32 bits por peso |
| Idiomas soportados | No disponible en la ficha del cuantizador; el modelo base declara soporte de mas de 100 idiomas y dialectos |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato MLX), 4.4 GB de repositorio |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen3-8B: un transformer causal denso con 36 capas, normalizacion RMSNorm, activacion SwiGLU en el MLP y atencion con query-key normalization y GQA (32 cabezas Q, 8 KV). El modelo base fue entrenado por Qwen en dos fases, preentrenamiento y postentrenamiento, e incorpora de forma nativa el cambio entre modo de razonamiento (etiquetas think) y modo de dialogo directo dentro del mismo juego de pesos. La model card del cuantizador no detalla el volumen de tokens de entrenamiento ni la composicion del dataset del modelo original.

La innovacion de esta publicacion esta en el proceso de cuantizacion, no en el modelo. Xylolabs aplica un metodo OBS (Optimal Brain Surgeon) de dos pasadas con Hessiano completo y reconstruccion por bloques, en lugar del redondeo simple (RTN). Ademas, usa un mapa de precision no uniforme: las proyecciones del MLP (gate, up y down) van a 3 bits, mientras que las capas de atencion y las capas tempranas y tardias sensibles se mantienen en una mezcla de 3 y 4 bits, y los embeddings y el LM head suben a 6 bits. Los RMSNorm se conservan en BF16. El resultado declarado es de 4.32 bits por peso, por debajo del umbral de 4.5 bits que el autor situa como limite para uso en memoria limitada.

## Capacidades

- Generacion de texto y dialogo conversacional multi-turno.
- Razonamiento logico y matematico en modo thinking, con las etiquetas think para separar el razonamiento de la respuesta final.
- Generacion de codigo y tareas de programacion, heredadas del modelo base.
- Cambio entre modo thinking y modo no-thinking sin cambiar de modelo.
- Soporte de tool calling y function calling, con integracion con herramientas externas tanto en modo thinking como en modo directo.
- Capacidades de agente y razonamiento multi-paso.
- Instrucciones multilingues y traduccion en mas de 100 idiomas segun el modelo base (no verificado en esta cuantizacion).
- Alineacion con preferencias humanas orientada a escritura creativa, role-play y seguimiento de instrucciones.
- Sin capacidades de vision ni audio: es un modelo exclusivamente de texto.

## Casos de uso

- Asistente local en Mac: ejecutar Qwen3-8B en un MacBook con 16 GB de memoria unificada usando los 4.419 GB de pesos, dejando margen para el contexto y el sistema. Es el escenario para el que se diseno esta cuantizacion.
- Prototipado rapido de agentes: usar tool calling y razonamiento multi-paso en local antes de mover el pipeline a un servidor, gracias a la paridad de comportamiento con el modelo base (top-1 del 87.94 % en held-out).
- Generacion de codigo en el editor: integrar el modelo en un flujo de autocompletado o explicacion de codigo sobre MLX, con contexto de hasta 32.768 tokens para ficheros y repositorios medianos.
- Procesamiento por lotes de documentos largos: activar YaRN para ampliar el contexto a 131.072 tokens y resumir o extraer informacion de contratos, informes o transcripciones.
- Traduccion y atencion al cliente multilingue: aprovechar el soporte de mas de 100 idiomas del modelo base en un despliegue de bajo coste en hardware Apple.
- Educacion y experimentacion: comparar el comportamiento del modelo en 3, 4, 6 y 8 bits con la misma familia de cuantizaciones de Xylolabs para estudiar el impacto de la cuantizacion en tareas concretas.
- Razonamiento offline en entornos sin GPU: ejecutar tareas de matematicas o logica en modo thinking en portatiles Apple sin conexion a la nube.

## Benchmarks y rendimiento

Los unicos datos publicados por el autor son metricas de fidelidad frente al BF16 del modelo base (divergencia KL y acuerdo top-1), no benchmarks de tareas estandar como MMLU o HumanEval.

| Cuantizacion | Tamano (GB) | KL WikiText-2 | Top-1 WikiText-2 (%) | KL held-out | Top-1 held-out (%) | Answer check |
|---|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 8-bit | 8.703 | 0.000602 | 98.82 | 0.000502 | 99.06 | 5/7 |
| Xylolabs MLX 6-bit | 6.655 | 0.002370 | 97.91 | 0.001966 | 98.27 | 6/7 |
| Xylolabs MLX 4-bit | 4.717 | 0.051408 | 89.49 | 0.041108 | 91.87 | 6/7 |
| Xylolabs MLX 3-bit | 4.419 | 0.115225 | 86.42 | 0.096281 | 87.94 | 6/7 |

La lectura directa es que el salto de 4 a 3 bits degrada el acuerdo top-1 en unos 3-4 puntos porcentuales y multiplica por algo mas de dos la divergencia KL, a cambio de solo 0.3 GB de ahorro. El autor recomienda esta variante exclusivamente para escenarios con memoria muy limitada. No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) para esta cuantizacion en la informacion disponible.

## Requisitos de hardware

- VRAM o memoria unificada estimada: 4.419 GB de pesos; en la practica conviene reservar 6-8 GB para pesos, cache KV y overhead del runtime MLX.
- Hardware objetivo: Apple Silicon (M1, M2, M3, M4 y sus variantes Pro, Max y Ultra). El formato MLX no esta pensado para GPU NVIDIA o AMD.
- Cabe en consumer: si, en Mac con 8 GB o mas de memoria unificada, aunque 16 GB es el minimo comodo para contextos largos.
- Despliegue: mlx-lm (comando `mlx_lm.generate`), con soporte en la libreria MLX de Apple. No es compatible con vLLM, llama.cpp, Ollama ni TGI sin conversion previa a otro formato.
- Latencia y throughput: no disponibles en la informacion proporcionada; dependen del chip y del ancho de banda de memoria.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Xylolabs/Qwen3-8B-MLX-3bit | 8.2B | 32.768 (131.072 con YaRN) | MLX safetensors, 3 bits mixtos | Apache 2.0 | 4.419 GB, top-1 held-out 87.94 % |
| Xylolabs/Qwen3-8B-MLX-4bit | 8.2B | 32.768 (131.072 con YaRN) | MLX safetensors, 4 bits | Apache 2.0 | 4.717 GB, top-1 held-out 91.87 % |
| Xylolabs/Qwen3-8B-MLX-6bit | 8.2B | 32.768 (131.072 con YaRN) | MLX safetensors, 6 bits | Apache 2.0 | 6.655 GB, top-1 held-out 98.27 % |
| Qwen/Qwen3-8B (BF16) | 8.2B | 32.768 (131.072 con YaRN) | safetensors BF16 | Apache 2.0 | Referencia de calidad, aproximadamente 16 GB |

La comparacion natural es dentro de la propia familia de cuantizaciones de Xylolabs y contra el modelo base. No se dispone de datos de benchmarks de tareas frente a alternativas como Llama 3.1 8B o Mistral 7B en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion a 3 bits introduce una degradacion medible: KL de 0.115225 en WikiText-2 y acuerdo top-1 del 86.42 %, bastante peor que la variante de 4 bits (89.49 %). Puede afectar a tareas de razonamiento y codigo sensibles a la precision.
- El ahorro de memoria frente a la variante de 4 bits es de solo 0.298 GB, por lo que en la mayoria de equipos con 16 GB o mas la opcion de 4 bits es preferible.
- Hereda los sesgos y riesgos de alucinacion del modelo base Qwen3-8B; no se han publicado evaluaciones de sesgo especificas para esta cuantizacion.
- El mapa de precision es no uniforme y puede producir un comportamiento desigual entre capas; no hay evaluacion por tarea publicada.
- El soporte multilingue de mas de 100 idiomas proviene de la model card del modelo base y no se ha verificado en esta cuantizacion de 3 bits.
- Licencia Apache 2.0, permisiva para uso comercial, pero conviene revisar los terminos del modelo base Qwen3-8B y las condiciones de uso aceptable de Qwen.
- Requiere Apple Silicon y la libreria MLX; no es portable directamente a CUDA ni a CPU sin conversion.
- El repositorio no tiene descargas ni likes en el momento de la consulta, por lo que la validacion por parte de la comunidad es practicamente nula.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Qwen3-8B-MLX-3bit
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
- Variante 8 bits: https://huggingface.co/Xylolabs/Qwen3-8B-MLX-8bit
- Variante 6 bits: https://huggingface.co/Xylolabs/Qwen3-8B-MLX-6bit
- Variante 4 bits: https://huggingface.co/Xylolabs/Qwen3-8B-MLX-4bit
- Repositorio de cuantizacion de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- Blog de Qwen3: https://qwenlm.github.io/blog/qwen3/
- Repositorio de Qwen3: https://github.com/QwenLM/Qwen3
- Documentacion de Qwen: https://qwen.readthedocs.io/en/latest/
- Chat de Qwen: https://chat.qwen.ai/
- Libreria MLX: https://github.com/ml-explore/mlx
- Paper de referencia sobre cuantizacion OBS citado en los tags: https://arxiv.org/abs/2309.00071
- Paper de Qwen3 citado en los tags: https://arxiv.org/abs/2505.09388

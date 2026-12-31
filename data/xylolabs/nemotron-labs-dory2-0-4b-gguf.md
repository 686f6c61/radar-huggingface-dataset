# Xylolabs/Nemotron-Labs-Dory2.0-4B-GGUF

## Resumen

Nemotron-Labs-Dory2.0-4B-GGUF es la version cuantizada en formato GGUF del modelo NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16, un modelo de lenguaje de 4.116 millones de parametros desarrollado por NVIDIA. La cuantizacion la publica el usuario Xylolabs, generando trece tamanos distintos para su uso en llama.cpp, desde 1,45 GB hasta 4,39 GB.

El modelo base emplea una arquitectura hibrida de Gated Delta Product (GDP) con atencion y recurrencia latente elastica: un bloque compartido de 24 capas se aplica k veces, de modo que el coste de computo por token puede ajustarse en inferencia sin anadir parametros. Soporta hasta 256K tokens de contexto, esta disenado para razonamiento de proposito general con huella pequena y se publica bajo licencia OpenMDW-1.1 para uso comercial y no comercial.

Es relevante porque combina una ventana de contexto muy grande (256K) con un modelo de solo 4B de parametros y la posibilidad de escalar el computo en inferencia segun el presupuesto disponible, lo que lo hace atractivo para despliegues locales en hardware modesto. Conviene senalar que la cuantizacion requiere una rama especifica de llama.cpp (PR #32766) que aun no esta integrada en el main branch.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Looped hybrid gated delta product (GDP) con atencion; bloques: 14 capas de entrada + bloque compartido de 24 capas aplicado k veces + 14 capas de salida |
| Parametros totales | 4.116.202.816 (~4B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | Hasta 256K tokens |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M, IQ4_XS, IQ3_M, IQ3_S, IQ3_XS, IQ3_XXS, IQ2_M, IQ2_S, IQ2_XS, IQ2_XXS (13 tamanos, de 1,45 GB a 4,39 GB); las looped gates, los tensores de loop conditioning y `state_update` permanecen en Q8_0 en todos los ficheros |
| Idiomas soportados | Ingles |
| Licencia | OpenMDW-1.1 |
| Formato de pesos | GGUF (con imatrix propia); el modelo base esta en BF16 |

## Arquitectura y entrenamiento

La arquitectura es un modelo de lenguaje hibrido "looped" basado en Gated Delta Product (GDP) y atencion. Segun la model card del modelo base, la estructura consta de un embedding de tokens, un bloque de entrada de 14 capas, un bloque compartido de 24 capas que se ejecuta k veces, un bloque de salida de 14 capas y la LM head. El mecanismo clave es la "Elastic Latent Recurrence": el modelo reaplica el bloque compartido de capas para escalar el computo por token sin incrementar los parametros, y el numero de iteraciones k puede ajustarse en inferencia, de modo que un unico checkpoint sirve para distintos presupuestos de computo. Segun NVIDIA, mas loops mejoran la precision de razonamiento y reducen el numero de tokens generados.

La model card cuantizada no detalla los datos de entrenamiento (numero de tokens, composicion del dataset ni si hubo RLHF/DPO); el modelo base indica contexto de hasta 256K tokens y fecha de lanzamiento el 22 de diciembre de 2026, pero las fechas de corte (cutoff) de los datos de preentrenamiento y postentrenamiento aparecen como "TODO" en la informacion disponible. Se referencian dos articulos arXiv: el informe tecnico (2612.47240) y otro trabajo adicional (2610.12582). La cuantizacion se realizo con una importance matrix propia y, segun el autor, la divergencia KL frente al modelo BF16 (medida en WikiText-2, 106 conversaciones de chat y un texto reservado) es la menor de su tamano o inferior en IQ3_XXS hasta IQ3_S, IQ4_XS, Q5_K_M, Q6_K y Q8_0; en IQ2_M, IQ3_M y Q4_K_M reconoce que otro build mas pequeno puntua mejor y anuncia que esta rehaciendo esos tres tamanos.

## Capacidades

- Generacion de texto y razonamiento de proposito general con una huella pequena (4B parametros).
- Contexto de hasta 256K tokens, adecuado para entradas muy largas.
- Ajuste del computo de inferencia mediante el numero de loops (k) sobre el bloque compartido de 24 capas.
- Formato conversacional (tag `conversational`).
- Compatible con endpoints de Inferencia (tag `endpoints_compatible`).
- Uso en llama.cpp y entornos derivados (el tag `gguf` habilita Ollama, LM Studio y similares cuando soporten la rama requerida).
- Capacidades multilingues: el modelo base declara unicamente ingles.
- Tool calling, function calling, agentes, vision, audio o modo thinking: no disponibles en la informacion proporcionada.

## Casos de uso

- Razonamiento local en portatil o equipo de escritorio: las cuantizaciones IQ3/IQ4 (entre ~1,8 GB y 2,4 GB) permiten ejecutar el modelo en GPUs consumer, adecuado para tareas de razonamiento general con recursos limitados.
- Documentos largos y preguntas sobre ellos: la ventana de 256K tokens admite cargar manuales, contratos o informes extensos en una sola pasada sin tecnicas de retrieval complejas.
- Servicio de chat ligero: el tag `conversational` y la opcion Q4_K_M (2,75 GB, KL 0,022, Top-1 93,7%) ofrecen un punto de equilibrio para endpoints de texto con baja latencia en hardware modesto.
- Prototipado rapido con llama.cpp: la variedad de 13 cuantizaciones permite seleccionar el tamano segun el presupuesto de memoria del entorno de pruebas sin cambiar de codigo.
- Despliegue con presupuesto de computo variable: ajustando el numero de loops (k) en inferencia se puede aumentar la profundidad de computo en consultas dificiles y reducirla en consultas simples, con un unico fichero GGUF.
- Evaluacion comparativa de cuantizaciones: los datos de KL divergence y Top-1 agreement del propio repositorio permiten escoger la cuantizacion segun la tolerancia de precision del proyecto (Q6_K con 0,00356 de KL y 97,32% de Top-1 frente a Q4_K_M con 0,02224 y 93,70%).

## Benchmarks y rendimiento

| Metrica | Q8_0 | Q6_K | Q5_K_M | Q4_K_M | IQ4_XS | IQ3_XXS | IQ2_XXS |
|---|---:|---:|---:|---:|---:|---:|---:|
| Tamano | 4,39 GB | 3,42 GB | 3,07 GB | 2,75 GB | 2,37 GB | 1,79 GB | 1,45 GB |
| Mean KL (menor es mejor) | 0,00114 | 0,00356 | 0,00726 | 0,02224 | 0,03370 | 0,15867 | 0,59173 |
| Top-1 agreement | 98,40% | 97,32% | 96,22% | 93,70% | 92,16% | 83,39% | 68,78% |

La mean KL se mide frente al modelo BF16 en WikiText-2, 106 conversaciones de chat y un texto reservado (promediada sobre los tres), con `llama-perplexity`. No se han publicado resultados de benchmarks de capacidades (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,45-4,39 GB de pesos segun cuantizacion, mas la cache KV correspondiente al contexto. Con 256K tokens de contexto la cache KV domina la memoria; la card recomienda `-c 8192` en el ejemplo de arranque.
- GPU recomendadas: no se indican modelos concretos en la informacion disponible. La build del ejemplo usa `-DGGML_CUDA=ON` y `-ngl 99` (descarga completa en GPU), aplicable a cualquier GPU NVIDIA con memoria suficiente para el fichero elegido.
- Cabe en GPU consumer: las cuantizaciones IQ2/IQ3 (1,45-2,18 GB) y Q4_K_M (2,75 GB) caben en GPUs de 4-8 GB de VRAM en funcion del contexto configurado.
- Opciones de despliegue: llama.cpp (rama `nemotron-academia`, commit c7a2009584dce855eb7dece379010e89f1ceb521) con `llama-server` y `llama-cli`; en Mac con Metal por defecto. Requiere el PR ggml-org/llama.cpp#32766 hasta que se integre en el main branch.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---:|---|---|
| Nemotron-Labs-Dory2.0-4B-GGUF | 4,12B | 256K | OpenMDW-1.1 | Arquitectura GDP looped; 13 cuantizaciones GGUF; requiere rama de llama.cpp |
| Nemotron-Labs-Dory2.0-4B-BF16 | 4B | 256K | OpenMDW-1.1 | Modelo base oficial de NVIDIA en BF16 (preciso, mayor requerimiento de memoria) |
| Build DMix de Me-Daniel (2,69 GB) | no disponible | no disponible | no disponible | Mencionado en la card cuantizada: KL 0,0099 frente al BF16, mejor que el Q4_K_M de Xylolabs (0,02224) pese a ser mas pequeno |
| Otras 35 cuantizaciones GGUF de terceros | no disponible | no disponible | no disponible | Comparadas en las graficas de la card; el build de Xylolabs lidera de IQ3_XXS a Q8_0 |

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion: inherente a un modelo de 4B; la card no lo cuantifica. Con cuantizaciones IQ2_XXS/IQ2_XS la fidelidad al BF16 cae notablemente (Top-1 de 68,78% y 72,90%), lo que aumenta el riesgo.
- Idioma: el modelo base solo admite ingles; el rendimiento en castellano no esta garantizado.
- Licencia: OpenMDW-1.1 permite uso comercial y no comercial segun el modelo base, pero conviene revisar el fichero LICENSE del repositorio.
- Compatibilidad: la rama necesaria de llama.cpp no esta integrada en el main branch (PR #32766 pendiente); sin esa rama el modelo no arranca.
- Los ficheros IQ2_M, IQ3_M y Q4_K_M reconocidamente tienen peor KL que builds de otros autores segun la propia card; el autor esta rehaciendo esos tamanos.
- Los tensores de control (looped gates, loop conditioning, `state_update`) permanecen en Q8_0, de modo que el ahorro de memoria de las cuantizaciones altas es menor que si se cuantizaran todos los pesos.
- No se dispone de datos de latencia ni throughput que permitan estimar coste en produccion.

## Enlaces

- Repositorio GGUF: https://huggingface.co/Xylolabs/Nemotron-Labs-Dory2.0-4B-GGUF
- Modelo base BF16: https://huggingface.co/nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16
- Informe tecnico (arXiv:2612.47240): https://arxiv.org/abs/2612.47240
- Segundo trabajo arXiv citado en los tags (arXiv:2610.12582): https://arxiv.org/abs/2610.12582
- Blog de NVIDIA Research: https://research.nvidia.com/labs/nemotron/dory2.0/
- Pagina para desarrolladores de Nemotron: https://developer.nvidia.com/nemotron
- Licencia OpenMDW-1.1: https://openmdw.ai/license/1-1/
- Texto de la licencia: https://raw.githubusercontent.com/OpenMDW/OpenMDW/refs/heads/main/1.1/LICENSE.OpenMDW-1.1
- Rama de llama.cpp: https://github.com/shan18/llama.cpp (branch `nemotron-academia`)
- PR de llama.cpp: https://github.com/ggml-org/llama.cpp/pull/32766
- Discord de NVIDIA AI Developer: https://discord.gg/9xpKQtVvrk

# waogood/MiniCPM4.1-8B

## Resumen

MiniCPM4.1-8B es un modelo de lenguaje de 8.185 millones de parametros (8,18B) desarrollado por OpenBMB (Tsinghua University) y distribuido en el repositorio de Hugging Face por el usuario waogood. Se trata de un modelo de tipo *hybrid reasoning* que puede operar tanto en modo de razonamiento profundo como en modo de respuesta directa, y que incorpora atencion dispersa entrenable (InfLLM-V2) junto con decodificacion especulativa. Es la version 4.1 de la familia MiniCPM4, publicada en septiembre de 2025, y esta pensada para despliegue en dispositivos de borde y entornos con recursos limitados.

El modelo resuelve el problema de obtener capacidades de razonamiento competitivas en un tamano de 8B con una eficiencia de inferencia muy superior a la de transformers densos equivalentes: segun la model card, logra hasta 3x de aceleracion en decodificacion durante el razonamiento y mas de 5x en chips de borde tipicos. Emplea una arquitectura transformer con atencion dispersa entrenable y un cabezal Eagle3 para decodificacion especulativa, lo que permite reducir el coste por token sin sacrificar calidad.

Es relevante ahora porque combina licencia Apache 2.0, soporte para chino e ingles, formatos de cuantizacion multiples (GPTQ, AWQ, GGUF, MLX, Marlin) y un ecosistema de despliegue amplio (Transformers, vLLM, SGLang, CPM.cu). Esto lo posiciona como una alternativa abierta y comercialmente permisiva frente a modelos densos de 7-9B con requisitos de hardware similares.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con atencion dispersa entrenable (InfLLM-V2) y decodificacion especulativa Eagle3 |
| Parametros totales | 8.185.253.888 (8,18B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | GPTQ, AutoAWQ, GGUF, MLX, Marlin (variantes publicadas por OpenBMB) |
| Idiomas soportados | chino (zh), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo principal); GGUF, MLX, GPTQ, AWQ en variantes |

## Arquitectura y entrenamiento

MiniCPM4.1-8B es un transformer decoder-only denso de 8,18B parametros. Su innovacion principal es la atencion dispersa entrenable basada en InfLLM-V2, que permite entrenar un modelo con atencion dispersa usando solo 5B tokens de texto largo, segun el paper asociado (arXiv:2509.24663). El modelo soporta dos modos de inferencia: atencion densa (compatible con vLLM y SGLang) y atencion dispersa (solo con Transformers y CPM.cu). Ademas incorpora un cabezal Eagle3 para decodificacion especulativa, con variantes FRSpec y QAT publicadas por separado.

Los detalles concretos sobre el numero de tokens de entrenamiento, la composicion del dataset y las etapas de RLHF/DPO no estan disponibles en la informacion proporcionada. La model card menciona que la familia MiniCPM4-8B se entreno con 8T tokens, pero no confirma explicitamente que MiniCPM4.1-8B use la misma cifra. El modelo es de tipo *hybrid reasoning*, lo que implica que puede alternar entre modo de razonamiento profundo y modo de respuesta directa, presumiblemente mediante entrenamiento especifico, aunque los detalles de ese proceso no se detallan.

## Capacidades

- Generacion de texto conversacional en chino e ingles.
- Razonamiento profundo en modo *thinking* (con etiquetas think) y modo de respuesta directa sin razonamiento explicito.
- Razonamiento matematico, con recomendacion de usar la instruccion "Please reason step by step, and put your final answer within \boxed{}.".
- Resolucion de preguntas de opcion multiple en ingles y chino, con formatos de respuesta recomendados ("ANSWER: $LETTER" y "答案：$选项").
- Decodificacion especulativa mediante cabezal Eagle3 para acelerar la generacion.
- Soporte de atencion dispersa para contextos largos (modo disponible en Transformers y CPM.cu).
- Integracion con herramientas MCP a traves de la variante MiniCPM4-MCP de la familia (no confirmado para esta version concreta).
- No se menciona soporte de vision, audio ni tool calling nativo en la informacion proporcionada.

## Casos de uso

- Asistente de razonamiento en dispositivos de borde: el modelo puede desplegarse en hardware consumer gracias a su tamano de 8B y a las variantes GGUF/MLX, ofreciendo modo de razonamiento profundo con una aceleracion de hasta 3x en decodificacion.
- Generacion de codigo y resolucion de problemas matematicos en pipelines de CI: con la instruccion de razonamiento paso a paso y el formato \boxed{}, puede integrarse en herramientas de verificacion automatica de ejercicios o revision de parches.
- Atencion al cliente bilingue chino-ingles: el modelo soporta conversaciones multi-turno en ambos idiomas, adecuado para empresas con usuarios en mercados asiaticos y anglosajones.
- Procesamiento de documentos largos: el modo de atencion dispersa (via Transformers o CPM.cu) permite manejar contextos extensos con menor coste computacional que la atencion densa.
- Evaluacion educativa automatizada: la capacidad de responder preguntas de opcion multiple con formato controlado lo hace util para generar bancos de preguntas o corregir examenes.
- Prototipado rapido en investigacion: al ser Apache 2.0 y estar disponible en safetensors, GPTQ, AWQ, GGUF y MLX, permite experimentar con cuantizacion y decodificacion especulativa sin restricciones de licencia.
- Despliegue en produccion con vLLM o SGLang: aunque estos frameworks solo soportan atencion densa, la variante densa sigue siendo competitiva y se beneficia del cabezal Eagle3 para decodificacion especulativa.

## Benchmarks y rendimiento

La model card menciona que MiniCPM4.1-8B "supera a modelos de tamano similar en 15 tareas" y que logra 3x de aceleracion en decodificacion en razonamiento sobre una RTX 4090, pero no incluye los valores numericos concretos de MMLU, HumanEval, GSM8K ni otros benchmarks en el texto proporcionado (solo referencias a imagenes externas en GitHub).

No se han publicado resultados numericos de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: aproximadamente 16,4 GB (tamano del repo en safetensors), por lo que requiere al menos 16-18 GB de VRAM.
- VRAM estimada en cuantizacion de 8 bits (GPTQ/AWQ): alrededor de 8-9 GB.
- VRAM estimada en cuantizacion de 4 bits (GGUF Q4): alrededor de 5-6 GB.
- GPU recomendadas: A100, H100 para produccion a gran escala; RTX 4090 (24 GB) para FP16 y para el modo de decodificacion especulativa con aceleracion 3x; RTX 3090/4080 (16-24 GB) para cuantizaciones de 8 bits.
- Cabe en GPU consumer: si, en RTX 4090 (FP16), RTX 3090 (FP16), y en GPUs de 8-12 GB con cuantizacion de 4-8 bits.
- Opciones de despliegue: Hugging Face Transformers, vLLM, SGLang, CPM.cu (recomendado para maxima velocidad), llama.cpp/Ollama via GGUF, MLX en Apple Silicon.
- Latencia y throughput: la model card reporta 3x de mejora en velocidad de decodificacion en razonamiento sobre RTX 4090 y mas de 5x en chips de borde tipicos, pero no se proporcionan valores absolutos de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| MiniCPM4.1-8B | 8,18B | no disponible | Apache 2.0 | HF, vLLM, SGLang, GGUF, MLX | Atencion dispersa entrenable, decodificacion especulativa Eagle3 |
| MiniCPM4-8B | 8B | no disponible | Apache 2.0 | HF, GGUF, vLLM | Version previa, 8T tokens de entrenamiento |
| Llama 3.1 8B | 8B | 128K | Llama 3.1 Community License | HF, vLLM, GGUF | Denso, sin atencion dispersa; licencia con restricciones |
| Qwen2.5 7B | 7,6B | 128K | Apache 2.0 | HF, vLLM, GGUF | Denso, buen rendimiento multilingue |

La comparativa se limita a parametros, contexto y licencia, ya que no hay datos numericos de benchmarks en la informacion proporcionada para contrastar rendimiento.

## Limitaciones y advertencias

- Solo soporta chino e ingles; no se declaran otros idiomas, por lo que su uso en castellano no esta oficialmente validado.
- Riesgo de alucinacion inherente a los modelos de lenguaje, sin datos especificos sobre tasas de error en la informacion disponible.
- La longitud de contexto no se especifica en la model card; no se puede confirmar el maximo real soportado en modo denso ni disperso.
- El modo de atencion dispersa solo esta disponible en Transformers y CPM.cu; vLLM y SGLang no lo soportan, lo que limita el despliegue eficiente en produccion con esos frameworks.
- Aunque la licencia es Apache 2.0 (permisiva para uso comercial), el repositorio distribuido por waogood es una copia no oficial; se recomienda verificar la integridad de los pesos frente al repositorio original de OpenBMB.
- El modelo esta marcado como *hybrid reasoning*, pero no se detalla como se activa o desactiva el modo de razonamiento, lo que puede requerir experimentacion.
- No se mencionan sesgos conocidos ni evaluaciones de seguridad en la informacion proporcionada.
- La fecha de creacion del repositorio (2026-12-10) es posterior a la publicacion original (septiembre de 2025), lo que sugiere que se trata de un espejo o copia; conviene contrastar con el repo oficial openbmb/MiniCPM4.1-8B.

## Enlaces

- Repositorio en Hugging Face (copia): https://huggingface.co/waogood/MiniCPM4.1-8B
- Repositorio oficial: https://huggingface.co/openbmb/MiniCPM4.1-8B
- Repositorio GitHub: https://github.com/OpenBMB/MiniCPM/
- Technical Report MiniCPM4: https://arxiv.org/abs/2506.07900
- Paper InfLLM-V2: https://arxiv.org/abs/2509.24663
- Variante GPTQ: https://huggingface.co/openbmb/MiniCPM4.1-8B-GPTQ
- Variante AutoAWQ: https://huggingface.co/openbmb/MiniCPM4.1-8B-AutoAWQ
- Variante Marlin: https://huggingface.co/openbmb/MiniCPM-4.1-8B-Marlin
- Variante GGUF: https://huggingface.co/openbmb/MiniCPM4.1-8B-GGUF
- Variante MLX: https://huggingface.co/openbmb/MiniCPM4.1-8B-MLX
- Cabezal Eagle3: https://huggingface.co/openbmb/MiniCPM4.1-8B-Eagle3
- Discord: https://discord.gg/3cGQn9b3YM
- Video de ejemplo: https://www.youtube.com/watch?v=VouXjLHKDUY

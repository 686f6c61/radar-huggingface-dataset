# Xylolabs/Llama-3.1-8B-MLX-6bit

## Resumen

Llama-3.1-8B-MLX-6bit es una version cuantizada a 6 bits del modelo meta-llama/Llama-3.1-8B, publicada por Xylolabs y empaquetada para la libreria MLX de Apple. El modelo base es un transformer autorregresivo de 8.000 millones de parametros desarrollado por Meta con 128.000 tokens de contexto, disenado para dialogo multilingue y generacion de texto y codigo. La cuantizacion reduce el peso del repositorio a 6,9 GB, lo que facilita su ejecucion en equipos Apple Silicon.

La relevancia de esta release radica en que ofrece un equilibrio medido entre tamano y fidelidad respecto a la referencia BF16: los datos del autor indican una divergencia KL de 0,002927 en WikiText-2 y una coincidencia top-1 del 97,12 %, con una comprobacion de respuestas correctas de 6 sobre 7. Frente a la variante de 4 bits del mismo autor, la de 6 bits reduce la perdida de precision de forma marcada (KL 0,038611 frente a 0,002927) a cambio de un incremento de 2,26 GB.

Al tratarse de una cuantizacion de un modelo existente, todas las capacidades, limitaciones y requisitos de licencia heredan las condiciones del modelo original de Meta, incluida la Llama 3.1 Community License.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer autorregresivo (Llama 3.1) con Grouped-Query Attention (GQA) |
| Parametros totales | 8B (segun el modelo base; el recuento del repositorio no esta verificado) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | 128.000 tokens (modelo base) |
| Tipos de cuantizacion | 6 bits (MLX); el mismo autor publica variantes de 3, 4 y 8 bits |
| Idiomas soportados | Ingles, aleman, frances, italiano, portugues, hindi, espanol y tailandes (lista del modelo base; no se indica verificacion propia) |
| Licencia | Llama 3.1 Community License |
| Formato de pesos | Safetensors (libreria MLX), repositorio de 6,9 GB |
| Tamano del repositorio | 6,9 GB |
| Modelo base | meta-llama/Llama-3.1-8B (revision d04e592bb4f6) |
| Libreria | MLX |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

El modelo base emplea la arquitectura Llama 3.1, un transformer autorregresivo optimizado con Grouped-Query Attention para mejorar la escalabilidad de la inferencia. Segun la model card del modelo base, fue entrenado con mas de 15 billones de tokens procedentes de una mezcla nueva de datos publicos en linea, con fecha de corte de conocimiento en diciembre de 2023. Las versiones ajustadas usan aprendizaje supervisado (SFT) y aprendizaje por refuerzo con retroalimentacion humana (RLHF) para alinear el comportamiento con la utilidad y la seguridad.

La aportacion de Xylolabs no modifica el entrenamiento, sino que convierte y cuantiza los pesos originales a 6 bits en el formato de MLX. El autor documenta el proceso de cuantizacion mediante metricas de fidelidad frente a la referencia BF16: divergencia KL media y coincidencia top-1 sobre WikiText-2, un conjunto de chat y un conjunto held-out, ademas de una comprobacion de respuestas. Concretamente, la variante de 6 bits obtiene KL 0,002927 y top-1 del 97,12 % en WikiText-2; KL 0,001657 y top-1 del 97,94 % en Chat; y KL 0,002140 y top-1 del 97,20 % en Held-out. No se documentan cambios en la arquitectura ni tecnicas adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto en modo chat (pipeline text-generation), con el modelo base ajustado por instrucciones.
- Razonamiento y respuesta a instrucciones complejas gracias al ajuste SFT y RLHF del modelo original.
- Generacion de codigo y texto tecnico, dado que el modelo base se entrena con texto y codigo multilingues.
- Soporte multilingue en ocho idiomas: ingles, aleman, frances, italiano, portugues, hindi, espanol y tailandes.
- Capacidad del modelo base para tool calling y uso en agentes (documentada en la familia Llama 3.1, no validada especificamente en esta cuantizacion).
- Aprovechamiento de contextos largos de hasta 128.000 tokens, sujeto a la memoria disponible en el dispositivo.
- Ejecucion nativa en Apple Silicon mediante MLX y mlx-lm, lo que permite inferencia local sin GPU dedicada.

La model card disponible es breve y no documenta explicitamente capacidades de vision, audio, modo de razonamiento (thinking mode) ni otras modalidades. No hay informacion sobre funciones adicionales en esta publicacion.

## Casos de uso

- Asistente de chat local en Mac: el modelo se ejecuta con `mlx_lm.generate` o `mlx_lm.server` en Apple Silicon, aprovechando el contexto de 128.000 tokens para conversaciones largas sin enviar datos a la nube.
- Procesamiento de documentos extensos en local: con 128.000 tokens de contexto, puede resumir o responder preguntas sobre informes, contratos o codigo fuente que ocupen decenas de miles de tokens, siempre que el chip disponga de memoria suficiente.
- Prototipado de aplicaciones de IA en macOS: la cuantizacion de 6 bits permite iterar rapidamente en portatiles Mac sin conexion a servicios externos, con una fidelidad medida del 97,12 % top-1 frente a BF16.
- Generacion de codigo asistida en entornos de desarrollo locales: el modelo puede autocompletar y explicar fragmentos de codigo durante el desarrollo de software en equipos con memoria unificada, manteniendo la privacidad del codigo fuente.
- Procesamiento multilingue para pymes: soporte de espanol, portugues, frances, italiano, aleman e hindi permite atender contenidos y comunicaciones en varios idiomas con un unico despliegue local.
- Educacion y experimentacion academica: investigadores sin acceso a GPU dedicada pueden reproducir evaluaciones de cuantizacion y comparar fidelidades entre las variantes de 3, 4, 6 y 8 bits del mismo autor.
- Servicio de inferencia en red local: mediante `mlx_lm.server` se puede exponer una API compatible con el formato de OpenAI para integrar el modelo en herramientas de la propia red sin depender de proveedores externos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks clasicos (MMLU, HumanEval, GSM8K) en la informacion proporcionada. El autor si publica metricas de fidelidad de cuantizacion frente a la referencia BF16:

| Variante | Tamano | WikiText-2 KL | WikiText-2 top-1 | Chat KL | Chat top-1 | Held-out KL | Held-out top-1 | Answer check |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 6-bit | 6,90 GB | 0,002927 | 97,12 % | 0,001657 | 97,94 % | 0,002140 | 97,20 % | 6/7 |
| Xylolabs MLX 8-bit | 8,54 GB | 0,000621 | 98,10 % | 0,000415 | 98,69 % | 0,000571 | 98,10 % | no indicado |
| Xylolabs MLX 4-bit | 4,64 GB | 0,038611 | 90,68 % | 0,024559 | 92,86 % | 0,027745 | 90,04 % | no indicado |
| Xylolabs MLX 3-bit | 4,164 GB | 0,129544 | 85,14 % | 0,075244 | 88,33 % | 0,102968 | 83,92 % | 6/7 |

La variante de 6 bits obtiene una KL entre una y dos ordenes de magnitud menor que la de 4 bits, con un incremento de tamano de aproximadamente 2,26 GB. La de 8 bits reduce la KL adicionalmente a 0,000621 con 1,64 GB mas de peso.

## Requisitos de hardware

- Memoria para inferencia: el repositorio pesa 6,9 GB, por lo que se requiere al menos esa cifra de memoria unificada o VRAM, mas margen para el estado de la cache KV; el modelo base documenta 128.000 tokens de contexto, que consumen memoria adicional proporcional a la longitud de la secuencia.
- Hardware objetivo: el formato MLX esta disenado para Apple Silicon (M1, M2, M3, M4 y sus variantes Pro, Max y Ultra). No esta pensado para GPU NVIDIA ni CUDA.
- Encaje en consumer: en chips Apple con 16 GB o mas de memoria unificada (por ejemplo, MacBook Air M2/M3 de 16 GB) caben los pesos, con contextos largos limitados por la memoria disponible; en configuraciones de 8 GB el margen es insuficiente. No hay datos para GPU de escritorio.
- Opciones de despliegue: libreria MLX y mlx-lm, incluido `mlx_lm.generate` y `mlx_lm.server`. No se menciona soporte de llama.cpp, Ollama, vLLM ni TGI, que no cargan este formato.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Tamano | Licencia | Formatos | Rendimiento fidelidad |
|---|---|---|---|---|---|---|---|
| Xylolabs Llama-3.1-8B MLX 6-bit | 8B | 128k | 6 bits | 6,90 GB | Llama 3.1 Community | Safetensors MLX | KL 0,002927 / top-1 97,12 % (WikiText-2) |
| Xylolabs Llama-3.1-8B MLX 8-bit | 8B | 128k | 8 bits | 8,54 GB | Llama 3.1 Community | Safetensors MLX | KL 0,000621 / top-1 98,10 % |
| Xylolabs Llama-3.1-8B MLX 4-bit | 8B | 128k | 4 bits | 4,64 GB | Llama 3.1 Community | Safetensors MLX | KL 0,038611 / top-1 90,68 % |
| meta-llama/Llama-3.1-8B (original) | 8B | 128k | BF16 | no disponible | Llama 3.1 Community | Safetensors | referencia BF16 |

Las tres variantes cuantizadas de Xylolabs comparten modelo base, licencia e idiomas; difieren en tamano y en la fidelidad medida frente a BF16. El modelo original en BF16 es la referencia, pero su tamano no se indica en la informacion proporcionada. No hay datos comparativos con modelos de otros desarrolladores cuantizados para MLX.

## Limitaciones y advertencias

- Sesgos: el modelo hereda los sesgos de los datos de entrenamiento de Llama 3.1; la model card de esta cuantizacion no documenta evaluaciones de sesgo propias.
- Alucinacion: como todo LLM, puede generar contenido veraz en apariencia pero incorrecto; la cuantizacion a 6 bits reduce fidelidad respecto a BF16 (top-1 97,12 % en WikiText-2), lo que puede aumentar ligeramente el riesgo en tareas sensibles.
- Idiomas: la lista de idiomas procede del modelo base; no se documenta el rendimiento especifico por idioma ni en espanol en esta cuantizacion.
- Contexto: aunque el modelo base admite 128k tokens, el uso efectivo en un dispositivo de 8 GB puede quedar muy limitado por la memoria; no hay medi­ciones de degradacion de calidad a contextos largos.
- Licencia: Llama 3.1 Community License, con politica de uso aceptable (USE_POLICY.md) que restringe ciertos usos; ademas de las condiciones estandar, incluye requisitos de atribucion ("Built with Llama"). Es necesario revisar la licencia y la politica antes de un uso comercial.
- Plataforma: el formato MLX solo es utilizable en Apple Silicon; no es portable a CUDA ni a otros runtimes sin reconversion.
- Datos incompletos: el autor no publica resultados de benchmarks estandar (MMLU, HumanEval, GSM8K), y el recuento de parametros del repositorio no esta verificado.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Xylolabs/Llama-3.1-8B-MLX-6bit
- Modelo base: https://huggingface.co/meta-llama/Llama-3.1-8B
- Variante de 8 bits: https://huggingface.co/Xylolabs/Llama-3.1-8B-MLX-8bit
- Variante de 4 bits: https://huggingface.co/Xylolabs/Llama-3.1-8B-MLX-4bit
- Variante de 3 bits: https://huggingface.co/Xylolabs/Llama-3.1-8B-MLX-3bit
- Guia del Model Zoo de Xylolabs: https://modelzoo.xylolabs.com/m/llama-3.1-8b-mlx-6bit/
- ml-explore/mlx-lm: https://github.com/ml-explore/mlx-lm
- Repositorio de herramientas de cuantizacion (referenciado en la model card): https://github.com/XylolabsInc/tensix-bfp-gptq
- Licencia Llama 3.1: https://github.com/meta-llama/llama-models/blob/main/models/llama3_1/LICENSE
- Repositorio de Llama 3 (Meta): https://github.com/meta-llama/llama3
- Llama Recipes: https://github.com/meta-llama/llama-recipes
- Paper referenciado en los tags (arXiv:2204.05149): https://arxiv.org/abs/2204.05149

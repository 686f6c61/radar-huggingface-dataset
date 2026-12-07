# Xylolabs/Qwen2.5-14B-Instruct-1M-MLX-4bit

## Resumen

Xylolabs/Qwen2.5-14B-Instruct-1M-MLX-4bit es una cuantizacion de 4 bits en formato MLX del modelo Qwen/Qwen2.5-14B-Instruct-1M, desarrollada por Xylolabs y publicada bajo licencia Apache 2.0. El modelo base, de la familia Qwen2.5, es un transformer denso de 14.770.033.664 parametros (14,77 mil millones) entrenado por Alibaba Cloud, con una ventana de contexto extendida de hasta 1 millon de tokens (de ahi el sufijo "1M"). Esta version cuantizada reduce el peso del repositorio a 8,5 GB, lo que permite ejecutarlo en equipos Apple Silicon con memoria unificada relativamente modesta.

La relevancia de esta ficha radica en que combina dos factores poco habituales: un contexto nativo de 1M de tokens (frente a los 32K-128K tipicos de modelos de tamano similar) y una cuantizacion agresiva a 4 bits calibrada con el metodo Hessian OBS, que segun la model card mantiene una divergencia KL media de 0,056638 y un acuerdo top-1 del 90,77% frente a la referencia BF16 en WikiText-2. Esto la hace interesante para tareas de analisis de documentos largos, resumen de corpus extensos y agentes que necesitan mantener estado durante muchas interacciones.

El modelo esta pensado exclusivamente para inferencia en Apple Silicon mediante la libreria MLX (mlx_lm), no para GPU NVIDIA ni para despliegues en servidores tradicionales. Su publicacion es reciente (diciembre de 2026) y cuenta con un volumen de descargas bajo (83), lo que sugiere que es una contribucion de nicho orientada a la comunidad de desarrolladores que trabajan en Mac.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen2), decoder-only |
| Parametros totales | 14.770.033.664 (14,77 B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | Hasta 1M tokens en el modelo base; en esta cuantizacion MLX la model card limita a 32K en la mayoria de configuraciones de hardware y a 8K en 16 GB |
| Tipos de cuantizacion | 4 bits mixta (4-bit/6-bit/8-bit affine, group size 64), normas/escalas/sesgos en BF16; existe tambien una version 8-bit del mismo autor |
| Idiomas soportados | no disponible en la informacion proporcionada (el modelo base Qwen2.5 es multilingue, pero la model card no detalla la lista) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato MLX) |
| Tamano del repositorio | 8,5 GB |
| Libreria de inferencia | mlx (mlx_lm) |
| Fecha de creacion | 2026-12-03 |
| Ultima actualizacion | 2026-12-06 |

## Arquitectura y entrenamiento

El modelo base Qwen2.5-14B-Instruct-1M es un transformer decoder-only denso de la familia Qwen2.5, con atencion por ventanas deslizantes y mecanismos de RoPE escalado para soportar contextos de hasta 1M de tokens. La version Instruct implica un proceso de ajuste supervisado (SFT) seguido de optimizacion por preferencias humanas (RLHF/DPO), aunque la model card de esta cuantizacion no detalla la composicion exacta del dataset ni el numero de tokens de entrenamiento. El modelo base incorpora capacidades de generacion de texto, razonamiento, codigo y matematicas, y soporta tool calling y modos de razonamiento estructurado.

La innovacion tecnica de esta publicacion no esta en el modelo en si, sino en el proceso de cuantizacion. Xylolabs aplica una cuantizacion mixta de 4, 6 y 8 bits con calibracion Hessian OBS (Optimal Brain Surgeon) y group size 64, manteniendo normas, escalas y sesgos en BF16. Segun la model card, esta estrategia logra una divergencia KL media de 0,056638 en WikiText-2 (con 90,77% de acuerdo top-1) y de 0,019256 en prosa reservada (93,36% top-1) frente a la referencia BF16. La version 8-bit del mismo autor alcanza valores mucho mas ajustados (KL de 0,00163 y 97,74% top-1 en WikiText-2), lo que evidencia el trade-off entre tamano y fidelidad. No se documentan tecnicas de decodificacion especulativa ni atencion lineal adicionales en la informacion disponible.

## Capacidades

- Generacion de texto conversacional multi-turno con contexto largo, heredado del modelo base Qwen2.5-14B-Instruct-1M.
- Razonamiento y resolucion de problemas de matematicas, segun las capacidades del modelo base.
- Generacion de codigo y asistencia en programacion, incluyendo soporte de tool calling y function calling del modelo original.
- Capacidades de agente y razonamiento multi-paso, heredadas del entrenamiento Instruct del modelo base.
- Soporte multilingue (el modelo base Qwen2.5 cubre decenas de idiomas, aunque la model card de esta cuantizacion no especifica la lista).
- Modo de pensamiento estructurado mediante etiquetas think, segun el comportamiento del modelo base Qwen2.5 Instruct.
- Procesamiento de contextos muy largos: la model card reporta hasta 32K tokens en configuraciones de 24 GB o mas, y 8K en equipos de 16 GB.
- No se documentan capacidades de vision ni audio en la informacion proporcionada.

## Casos de uso

- Analisis de documentos largos en local: con hasta 32K tokens de contexto en un Mac de 24 GB o mas, el modelo puede resumir contratos, informes o articulos extensos sin enviar datos a la nube, lo que resulta adecuado para entornos con requisitos de privacidad.
- Asistente de codigo en el portatil: integrado en editores o terminales mediante mlx_lm, permite autocompletado, explicacion de funciones y refactorizacion de codigo sin conexion, aprovechando la cuantizacion de 4 bits para caber en 8,5 GB.
- Agente conversacional multi-turno: su contexto extendido y soporte de tool calling lo hacen util para agentes que mantienen estado durante sesiones largas en aplicaciones de escritorio para macOS.
- Procesamiento por lotes de correos y tickets: en un Mac Studio con 64 GB o mas, se pueden encolar resumenes y clasificaciones de grandes volumenes de texto con latencia aceptable y sin coste de API.
- Prototipado e investigacion en Apple Silicon: sirve como banco de pruebas para experimentos de cuantizacion, evaluacion de divergencia KL y comparativas de fidelidad entre 4 y 8 bits, gracias a los datos de calibracion publicados.
- Generacion de documentacion tecnica y traduccion: el modelo base multilingue permite redactar guias y traducir contenido entre idiomas, ejecutandose localmente en portatiles Apple.
- Educacion y tutoria offline: despliegue en aulas o entornos sin conectividad para asistencia en matematicas y explicaciones paso a paso, con la ventaja de no depender de servicios externos.

## Benchmarks y rendimiento

La model card proporciona unicamente metricas de fidelidad de cuantizacion (divergencia KL y acuerdo top-1) frente a la referencia BF16, no resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.).

| Metrica | MLX 4-bit OBS | MLX 8-bit |
|---|---:|---:|
| Tamano | 8,54 GB | 15,69 GB |
| WikiText-2 KL | 0,056638 | 0,001633 |
| WikiText-2 top-1 | 90,77% | 97,74% |
| Held-out KL | 0,019256 | 0,000921 |
| Held-out top-1 | 93,36% | 98,21% |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la informacion disponible para esta cuantizacion concreta. Los valores del modelo base Qwen2.5-14B-Instruct-1M no se incluyen en la model card proporcionada.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 8,54 GB de pesos en 4 bits, mas overhead de contexto y KV cache; la model card recomienda al menos 16 GB de memoria unificada para 8K de contexto.
- Equipos Apple Silicon compatibles segun la model card: MacBook Air y Mac mini con 16 GB (contexto 8K); MacBook Pro y Mac mini con 24, 36, 48 o 64 GB (contexto 32K); Mac Studio con 128 o 256 GB (contexto 32K).
- No es compatible con GPU NVIDIA ni con CUDA; requiere Apple Silicon (M1/M2/M3/M4 o posteriores) y la libreria MLX.
- Despliegue: mlx_lm (comando `mlx_lm.generate`), con soporte para scripts de generacion y servidores locales basados en MLX. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no disponibles en la informacion proporcionada. La model card no incluye mediciones de tokens por segundo.
- Alternativa de mayor fidelidad: la version 8-bit del mismo autor (15,69 GB) requiere al menos 24-32 GB de memoria unificada para un contexto util.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---:|---|---|---|
| Xylolabs/Qwen2.5-14B-Instruct-1M-MLX-4bit | 14,77 B | 1M (32K practico en MLX) | 4-bit mixta MLX | Apache 2.0 | Hugging Face, solo Apple Silicon |
| Xylolabs/Qwen2.5-14B-Instruct-1M-MLX-8bit | 14,77 B | 1M (32K practico en MLX) | 8-bit MLX | Apache 2.0 | Hugging Face, solo Apple Silicon |
| Qwen/Qwen2.5-14B-Instruct-1M (BF16) | 14,77 B | 1M | BF16 | Apache 2.0 | Hugging Face, GPU NVIDIA/AMD |
| Qwen/Qwen2.5-14B-Instruct | 14,77 B | 32K (ampliable) | BF16 y GGUF | Apache 2.0 | Hugging Face, amplia compatibilidad |

La comparativa se limita a variantes del mismo modelo base, ya que la informacion proporcionada no incluye datos de benchmarks de tareas que permitan contrastar con alternativas de otros fabricantes (Llama 3.1 8B, Mistral Nemo 12B, etc.). La diferencia clave frente a la version BF16 es el formato MLX y la reduccion de tamano (8,5 GB frente a aproximadamente 29,5 GB en BF16), a costa de una perdida de fidelidad medible en la divergencia KL.

## Limitaciones y advertencias

- La cuantizacion a 4 bits introduce degradacion medible: 90,77% de acuerdo top-1 en WikiText-2 frente a BF16, lo que puede traducirse en errores en tareas de alta precision (matematicas, codigo critico).
- El contexto practico en MLX esta limitado a 32K tokens en la mayoria de configuraciones y a 8K en equipos de 16 GB, muy por debajo del 1M teorico del modelo base; no se debe asumir el contexto completo en produccion.
- Exclusivo para Apple Silicon: no funciona en GPU NVIDIA, AMD ni en servidores x86, lo que limita su uso en infraestructura cloud convencional.
- Sesgos conocidos: no disponibles en la informacion proporcionada; el modelo base Qwen2.5 puede heredar sesgos de sus datos de entrenamiento, pero la model card no los documenta.
- Riesgo de alucinacion: inherente a los modelos de lenguaje; la cuantizacion agresiva puede incrementarlo en contextos largos o dominios especializados.
- Licencia Apache 2.0 permite uso comercial, pero se recomienda verificar los terminos del modelo base Qwen2.5-14B-Instruct-1M y las condiciones de atribucion.
- Volumen de descargas muy bajo (83) y ausencia de likes: la comunidad no ha validado extensamente esta cuantizacion, por lo que conviene realizar pruebas propias antes de adoptarla en produccion.
- No se documentan idiomas soportados ni evaluaciones multilingues especificas para esta version cuantizada.
- Fecha de creacion futura (2026-12-03) segun los metadatos: verificar la vigencia y el mantenimiento del repositorio antes de depender de el.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Qwen2.5-14B-Instruct-1M-MLX-4bit
- Version 8-bit del mismo autor: https://huggingface.co/Xylolabs/Qwen2.5-14B-Instruct-1M-MLX-8bit
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-14B-Instruct-1M
- Repositorio de la herramienta de cuantizacion (referenciado en la model card): https://github.com/XylolabsInc/tensix-bfp-gptq
- Documento de benchmarks del autor: BENCHMARKS.md (enlazado desde la model card, no se proporciona URL absoluta en la informacion disponible)
- Libreria MLX: https://github.com/ml-explore/mlx
- No se han encontrado papers, blogs ni demos adicionales en la informacion proporcionada.

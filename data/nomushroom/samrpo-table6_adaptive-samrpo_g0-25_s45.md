# noMushroom/samrpo-table6_adaptive-samrpo_g0.25_s45

## Resumen

samrpo-table6_adaptive-samrpo_g0.25_s45 es un checkpoint experimental de un ajuste fino por refuerzo (RL) sobre deepseek-ai/DeepSeek-R1-Distill-Qwen-7B, publicado por el usuario noMushroom. El modelo aplica SA-MRPO (una variante de optimizacion de politica con multiples recompensas) orientada al razonamiento matematico, combinando una recompensa de correccion con una recompensa cuadratica de longitud. El checkpoint corresponde a la configuracion adaptativa de la Tabla 6 del estudio, con gamma = 0,25 y semilla 45.

Arquitectonicamente hereda la estructura Qwen2 del modelo base, con 7.615.616.512 parametros en float32 y una ventana de contexto de 4.096 tokens durante el entrenamiento y la evaluacion. Es relevante porque documenta de forma reproducible el efecto de penalizaciones de longitud adaptativas en el razonamiento matematico de un modelo destilado de 7B, con resultados publicados en AIME24, AMC23, MATH500 y Minerva, y porque libera los pesos bajo licencia MIT.

Se trata de un artefacto de investigacion con 31 descargas y sin likes en el momento de la consulta; su interes es principalmente metodologico y de replicabilidad, no como modelo listo para produccion generalista.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Qwen2 (derivado de DeepSeek-R1-Distill-Qwen-7B) |
| Parametros totales | 7.615.616.512 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4.096 tokens (limite de respuesta usado en entrenamiento y evaluacion); longitud de contexto nativa del base no indicada en la informacion disponible |
| Tipos de cuantizacion | no disponible (el repo publica pesos en float32; no se listan cuantizaciones oficiales) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (float32) |
| Tamano del repositorio | 30,5 GB |
| Modelo base | deepseek-ai/DeepSeek-R1-Distill-Qwen-7B |
| Metodo de entrenamiento | SA-MRPO, gamma = 0,25, semilla 45 |
| Libreria | transformers |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

El modelo parte de DeepSeek-R1-Distill-Qwen-7B, un transformer denso de la familia Qwen2 con 7.615.616.512 parametros, destilado a partir de DeepSeek-R1. Sobre esa base se aplica un ajuste fino por refuerzo con SA-MRPO, un esquema de optimizacion de politica con multiples recompensas: una recompensa de correccion de la respuesta y una recompensa cuadratica de longitud con (L_min, L_max) = (1024, 2048) tokens, en modo adaptativo. El hiperparametro gamma = 0,25 controla el peso relativo de la componente de longitud.

El entrenamiento se realizo durante una epoca (149 pasos) sobre DeepScaleR-Preview, con 4 respuestas por prompt, 256 prompts por paso, tasa de aprendizaje 1e-6 y un limite de 4.096 tokens por respuesta. El repositorio contiene la politica final en float32. No se detalla en la informacion disponible la composicion exacta del dataset, ni si hubo fases adicionales de RLHF o DPO, ni innovaciones de decodificacion como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto y razonamiento en cadena (heredado del modelo destilado de DeepSeek-R1, con etiquetas think en la salida).
- Resolucion de problemas matematicos: es el dominio principal de entrenamiento y evaluacion (AIME, AMC, MATH, Minerva).
- Razonamiento multi-paso con control de longitud de respuesta, gracias a la recompensa cuadratica de longitud con rango objetivo de 1024 a 2048 tokens.
- Generacion de codigo: no disponible como capacidad verificada en la informacion proporcionada; el entrenamiento se centra en matematicas.
- Tool calling / function calling: no disponible.
- Soporte de agentes: no disponible.
- Capacidades multilingues: no disponible (idiomas no declarados en la model card).
- Capacidades de vision o audio: no disponibles.

## Casos de uso

- Evaluacion de metodos de RL con multiples recompensas: el checkpoint sirve como referencia reproducible para comparar el efecto de la penalizacion de longitud adaptativa frente a otras configuraciones de SA-MRPO en la Tabla 6 del estudio.
- Investigacion en eficiencia de razonamiento: permite analizar el compromiso entre precision y numero de tokens generados (media de 586 tokens en los cuatro benchmarks publicados) en modelos de 7B.
- Generacion de soluciones matematicas paso a paso: util para prototipos de tutoria matematica donde interese una respuesta acotada en longitud (objetivo 1024-2048 tokens) y con traza de razonamiento.
- Banco de pruebas para pipelines de evaluacion: el script `scripts/eval_math.py` del release permite reproducir las metricas sobre AIME24, AMC23, MATH500 y Minerva con decodificacion greedy y limite de 4.096 tokens.
- Fine-tuning posterior como punto de partida: al estar bajo licencia MIT y en safetensors float32, puede usarse como inicializacion para experimentos de RL adicionales sobre dominios matematicos.
- Estudio de destilacion de modelos de razonamiento: permite comparar el comportamiento de un destilado de DeepSeek-R1 de 7B antes y despues del ajuste SA-MRPO.
- Despliegue experimental con text-generation-inference: el repo esta marcado como endpoints_compatible, por lo que puede servirse en infraestructura TGI para pruebas internas.

## Benchmarks y rendimiento

Evaluacion externa con decodificacion greedy y limite de 4.096 tokens, segun la model card:

| Benchmark | Problemas | Precision (%) | Tokens medios de respuesta |
|---|---|---|---|
| AIME24 | 30 | 23,33 | 710 |
| AMC23 | 83 | 56,63 | 672 |
| MATH500 | 500 | 71,60 | 504 |
| Minerva | 272 | 26,47 | 460 |
| Media | - | 44,51 | 586 |

No se han publicado en la informacion disponible resultados comparativos frente a otros checkpoints de SA-MRPO ni frente al modelo base DeepSeek-R1-Distill-Qwen-7B sin ajuste.

## Requisitos de hardware

- VRAM estimada para inferencia en float32: aproximadamente 30,5 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica requiere al menos 40 GB de VRAM.
- En bfloat16 (si se convierte manualmente): unos 15,2 GB de pesos, con lo que cabria en una GPU de 24 GB (RTX 4090, A10G, L4) con margen limitado para contexto de 4.096 tokens.
- GPU recomendadas: A100 40/80 GB, H100, o GPUs de 24 GB en bf16 para inferencia con contexto reducido.
- Cabe en GPU de consumo: si, en RTX 4090 (24 GB) o RTX 3090 (24 GB) tras convertir a bf16 o cuantizar a 8/4 bits; no en GPUs de 16 GB sin cuantizacion agresiva.
- Opciones de despliegue: transformers (uso indicado en la model card), text-generation-inference (tag endpoints_compatible), y en principio vLLM o llama.cpp si se generan pesos GGUF, aunque no se documentan en el repo.
- El script de evaluacion del release usa `--tp` con 4 GPUs por defecto.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| samrpo-table6_adaptive-samrpo_g0.25_s45 | 7,62 B | 4.096 tokens (limite de evaluacion) | MIT | Checkpoint RL de investigacion con recompensa de longitud adaptativa |
| deepseek-ai/DeepSeek-R1-Distill-Qwen-7B | 7,62 B | no disponible en esta ficha | MIT | Modelo base destilado de DeepSeek-R1; referencia directa |
| Qwen2-7B | 7,62 B | no disponible en esta ficha | Apache 2.0 (segun el modelo original Qwen2) | Base arquitectonica sin destilacion de razonamiento |
| DeepSeek-R1-Distill-Llama-8B | ~8 B | no disponible en esta ficha | MIT | Alternativa destilada de R1 en familia Llama, mismo orden de tamano |

No se dispone de datos de rendimiento de los modelos comparables dentro de la informacion proporcionada, por lo que la comparacion se limita a parametros, licencia y naturaleza del checkpoint.

## Limitaciones y advertencias

- Es un checkpoint experimental de investigacion (31 descargas, 0 likes), sin validacion en produccion ni documentacion de robustez fuera de matematicas.
- La evaluacion se limita a cuatro benchmarks matematicos con decodificacion greedy; no hay datos de MMLU, HumanEval, GSM8K ni de tareas generales.
- Precision media de 44,51 % en los benchmarks publicados: insuficiente para uso autonomo en aplicaciones de alta exigencia matematica sin verificacion humana.
- Riesgo de alucinacion en razonamientos largos: el modelo genera cadenas de pensamiento con etiquetas think y puede producir pasos intermedios incorrectos que conduzcan a respuestas erroneas.
- Idiomas soportados no declarados; el comportamiento multilingue no esta verificado.
- El limite de 4.096 tokens usado en entrenamiento y evaluacion restringe tareas que requieran contexto mas largo.
- Licencia MIT: permite uso comercial, pero el modelo base y el checkpoint se distribuyen sin garantias; conviene revisar las condiciones del modelo base DeepSeek-R1-Distill-Qwen-7B.
- Los pesos se publican en float32 (30,5 GB), lo que complica el despliegue sin conversion previa a bf16 o cuantizacion.
- No hay informacion sobre sesgos conocidos ni sobre composicion del dataset de entrenamiento (DeepScaleR-Preview), lo que limita el analisis de riesgos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/noMushroom/samrpo-table6_adaptive-samrpo_g0.25_s45
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-R1-Distill-Qwen-7B
- Configuracion de entrenamiento citada en la model card: `samrpo/configs/table6_adaptive.yaml` (repositorio de codigo del autor; URL no disponible en la informacion proporcionada)
- Script de evaluacion citado: `scripts/eval_math.py` (repositorio de codigo del autor; URL no disponible en la informacion proporcionada)

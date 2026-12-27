# Xylolabs/GLM-4.7-Flash-MLX-8bit

## Resumen
GLM-4.7-Flash-MLX-8bit es una cuantizacion en 8 bits para MLX del modelo zai-org/GLM-4.7-Flash, publicada por Xylolabs. Se trata de un modelo de generacion de texto de arquitectura GLM4 MoE lite (mezcla de expertos en su variante ligera), distribuido en formato safetensors y pensado para su ejecucion optimizada en Apple Silicon mediante la libreria MLX.

Su relevancia practica reside en que ofrece un peso total de 31,82 GB frente al modelo base en BF16, manteniendo una fidelidad muy alta respecto a la referencia: divergencia KL media de 0,0307 y un 93,69 % de coincidencia top-1 en WikiText-2. Incluye el aviso tecnico de que en GPU NVIDIA debe ejecutarse una sola peticion cada vez, por problemas de mezcla de requests con el codigo CUDA de MLX 0.32.5 y 0.33.0.

La ficha DOCe sobre un modelo cuantizado derivado, no sobre el modelo original; los datos de arquitectura, entrenamiento y capacidades del modelo base no estan disponibles en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GLM4 MoE lite (mezcla de expertos, variante lite) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8 bits; cuantizacion afina de 8 bits con grupo de tamano 64; normas, escalas y sesgos en BF16 |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (formato MLX) |

## Arquitectura y entrenamiento
El repositorio corresponde a una cuantizacion post-entrenamiento en 8 bits del modelo base zai-org/GLM-4.7-Flash, que utiliza la arquitectura GLM4 MoE lite (mezcla de expertos). No se ha publicado en la informacion disponible el numero de parametros, el numero de expertos, la composicion del dataset ni si el entrenamiento original incluyo etapas de RLHF o DPO. Tampoco se detallan innovaciones de inferencia como decodificacion especulativa o mecanismos de attention lineal.

En lo relativo al proceso de cuantizacion, el modelo aplica 8 bits con cuantizacion afina de grupos de 64 elementos, manteniendo normas, escalas y sesgos en precision BF16 para minimizar la perdida de calidad. Como referencia de entrenamiento y calibracion, el autor reporta metricas de fidelidad frente a la referencia BF16 sobre WikiText-2 y prose reservada, con una divergencia KL media de 0,030652 y una coincidencia top-1 del 93,69 % en WikiText-2, y 0,051276 y 94,25 % en prose reservada, respectivamente.

## Capacidades
- Generacion de texto y conversacion en formato text-generation y conversational, segun los tags del repositorio.
- Ejecucion en Apple Silicon mediante MLX y mlx-lm.
- No se dispone de informacion sobre capacidades de razonamiento, codigo, matematicas, vision o audio.
- No se dispone de informacion sobre soporte de tool calling o function calling.
- No se dispone de informacion sobre soporte de agentes o razonamiento multi-paso.
- No se dispone de informacion sobre cobertura multilingue ni sobre un numero cifrado de idiomas.
- No se dispone de informacion sobre modos especiales (modo think, vision, audio) en la documentacion proporcionada.

## Casos de uso
- Inferencia local en Apple Silicon: el modelo funciona en Mac con Apple Silicon a traves de mlx-lm con un solo comando de ejemplo, lo que permite generar texto en local sin envios a la nube.
- Pruebas de generacion de texto y prototipado de aplicaciones conversacionales en entorno de desarrollo para validar calidad frente a la referencia BF16.
- Evaluacion de la fidelidad de la cuantizacion en 8 bits frente a BF16, usando las metricas reportadas (KL media y coincidencia top-1) como referencia en comparaciones internas.
- Integracion en flujos de trabajo de agentes de codigo: la model card indica un prompt orientado a lanzar el modelo en mlx-lm, pensado para ensayar agentes locales.
- Despliegue en memoria de modelo reducida (31,82 GB en disco) frente al modelo base en BF16 en el mismo equipo.
- Uso limitado en GPU NVIDIA: la ficha indica que en esta plataforma debe ejecutarse un prompt cada vez por los conflictos de solicitudes con el codigo CUDA de MLX, lo que resulta adecuado para entornos con concurrencia baja.

## Benchmarks y rendimiento

| Metrica | 8 bits MLX | 4 bits MLX (OBS) |
|---|---|---|
| Tamano | 31,82 GB | 18,38 GB |
| KL WikiText-2 | 0,030652 | 0,058462 |
| Top-1 WikiText-2 | 93,69 % | 91,48 % |
| KL prose reservada | 0,051276 | 0,062533 |
| Top-1 prose reservada | 94,25 % | 92,36 % |

No se han publicado resultados de benchmarks estandar de rendimiento (MMLU, HumanEval, GSM8K y similares) en la informacion disponible.

## Requisitos de hardware
- VRAM estimada: no se proporciona una cifra de VRAM; el repo ocupa 31,8 GB en disco y la cuantizacion es de 8 bits con grupos de 64, por lo que se necesita capacidad de memoria proporcional al tamano del archivo.
- GPU recomendadas: no se indica una recomendacion concreta; el objetivo declarado es Apple Silicon mediante MLX.
- Compatibilidad con GPU de consumo: no se confirma ni se descarta; solo se indica que en NVIDIA debe evitarse la ejecucion concurrente de peticiones.
- Opciones de despliegue: mlx-lm (comando `mlx_lm.generate`); no hay informacion sobre vLLM, llama.cpp, Ollama o TGI para esta variante.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Cuantizacion | Tamano | Licencia | Disponibilidad |
|---|---|---|---|---|
| Xylolabs/GLM-4.7-Flash-MLX-8bit | 8 bits MLX | 31,82 GB | MIT | Hugging Face (repo Xylolabs) |
| Xylolabs/GLM-4.7-Flash-MLX-4bit | 4 bits MLX (OBS) | 18,38 GB | MIT | Hugging Face (repo Xylolabs) |
| zai-org/GLM-4.7-Flash | BF16 (modelo base) | no disponible | no disponible | Hugging Face |

No se dispone de modelos comparables adicionales en la informacion proporcionada.

## Limitaciones y advertencias
- En GPU NVIDIA, el codigo CUDA de MLX 0.32.5 y 0.33.0 mezcla peticiones concurrentes con este modelo; debe ejecutarse un prompt cada vez.
- El recuento de parametros no esta verificado; no se deben inferir el tamano de los pesos ni la VRAM a partir de el.
- La informacion de arquitectura detallada, entrenamiento, capacidades y benchmarks estandar del modelo base no esta disponible.
- El contenido de la model card es publicitario; sus afirmaciones de calidad deben contrastarse con mediciones propias antes de pasar a produccion.
- La licencia del repositorio es MIT, pero no se concreta la compatibilidad de atribuciones y redistribuciones del modelo base en la documentacion proporcionada.
- Existe riesgo de alucinacion propio de un modelo generativo y de una cuantizacion a 8 bits, del cual no se dispone de evaluacion cuantitativa en benchmarks estandar.

## Enlaces
- Hugging Face: https://huggingface.co/Xylolabs/GLM-4.7-Flash-MLX-8bit
- Modelo base: https://huggingface.co/zai-org/GLM-4.7-Flash
- Variante 4 bits: https://huggingface.co/Xylolabs/GLM-4.7-Flash-MLX-4bit
- Model Zoo run guide: https://modelzoo.xylolabs.com/m/glm-4.7-flash-mlx-8bit/
- mlx-lm (GitHub): https://github.com/ml-explore/mlx-lm
- Repositorio del proyecto: https://github.com/XylolabsInc/tensix-bfp-gptq

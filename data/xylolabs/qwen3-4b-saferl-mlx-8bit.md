# Xylolabs/Qwen3-4B-SafeRL-MLX-8bit

## Resumen

Qwen3-4B-SafeRL-MLX-8bit es una cuantizacion en 8 bits del modelo Qwen/Qwen3-4B-SafeRL, publicada por Xylolabs en formato MLX para su uso con mlx-lm, el framework de inferencia de Apple para Apple Silicon. El modelo base es Qwen3-4B en su variante SafeRL, un transformer denso de 4.000 millones de parametros con una ventana de contexto de 32.000 tokens. La cuantizacion reduce los pesos a 4,274 GB, lo que permite ejecutar el modelo en Macs con 8 GB o mas de memoria unificada.

La relevancia de esta publicacion radica en la metodologia de cuantizacion de Xylolabs: el archivo de 8 bits alcanza una divergencia KL media de 0,0019 frente al modelo en BF16, frente a 0,0044 del fichero de 6 bits y 0,0108 del 6 bits por RTN de mlx-lm. La tasa de coincidencia top-1 es del 97,9%. Xylolabs publica ademas variantes en 3, 4 y 6 bits con la misma metodologia, de modo que el usuario puede elegir el compromiso tamano/calidad segun la memoria disponible.

El modelo esta pensado para generacion de texto y conversacion en local sobre hardware Apple. No es un modelo nuevo: hereda capacidades, licencia (Apache 2.0) y contexto del Qwen3-4B-SafeRL original. Su valor anadido es la fidelidad numerica respecto al BF16 en un tamano manejable en portatiles Mac.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3) |
| Parametros totales | 4B (modelo base Qwen3-4B); recuento no verificado en el repo |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32K tokens |
| Tipos de cuantizacion | 8 bits MLX (variantes 3, 4 y 6 bits publicadas por el mismo autor) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato MLX) |
| Tamano de pesos | 4,274 GB en Apple Silicon |
| Tamano del repositorio | 4,3 GB |
| Biblioteca | mlx-lm |
| Modelo base | Qwen/Qwen3-4B-SafeRL |
| Descargas | 308 |
| Likes | 0 |

## Arquitectura y entrenamiento

El modelo es una cuantizacion post-entrenamiento del Qwen3-4B-SafeRL, que a su vez es un transformer denso de la familia Qwen3 con 4.000 millones de parametros y 32K de contexto. La cuantizacion se realiza en MLX con un metodo propio de Xylolabs descrito como tensix-bfp-gptq en su repositorio de GitHub. El autor compara el resultado con la cuantizacion 6 bits RTN de mlx-lm y reporta una KL media de 0,0019 frente a 0,0108, es decir, unas 5,7 veces menor.

Los datos de evaluacion de la cuantizacion se miden sobre WikiText-2, un conjunto de chat y prosa reservada, comparando frente al BF16 en divergencia KL y en coincidencia top-1. No se indica en la informacion disponible el conjunto de entrenamiento del modelo base, ni si hubo RLHF o DPO en Qwen3-4B-SafeRL. El sufijo SafeRL sugiere un ajuste por refuerzo orientado a seguridad, pero el detalle no esta en la model card.

Una nota tecnica relevante: el autor indica que los ficheros de 3 y 4 bits estan por debajo de 4,5 bits por peso, lo que implica una compresion efectiva superior a la nominal. El resultado de 8 bits (97,9% de coincidencia top-1) es esencialmente indistinguible del BF16 en uso practico.

## Capacidades

- Generacion de texto y conversacion multi-turno con 32K tokens de contexto.
- Hereda las capacidades del Qwen3-4B-SafeRL base, que en la informacion disponible no se detallan.
- Razonamiento y codigo: no confirmadas en la informacion disponible para esta ficha.
- Tool calling / function calling: no disponible.
- Agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Modo "thinking": no disponible.
- Ejecucion local en Apple Silicon mediante mlx-lm.

## Casos de uso

- Asistentes conversacionales locales en Mac: el modelo se ejecuta con `mlx_lm.generate` o con la API de chat de mlx-lm sobre 32K tokens de contexto, suficiente para conversaciones largas con historial y documentos de referencia sin salir del equipo.
- Prototipado de aplicaciones de IA en portatiles Apple: un desarrollador puede experimentar con un modelo de 4B en una MacBook con 16 GB de memoria unificada sin depender de GPU en la nube ni de cuentas de API.
- Inferencia offline en entornos sin conectividad: los 4,274 GB de pesos caben en disco y se cargan desde local, lo que permite generar texto en equipos aislados.
- Evaluacion de calidad de cuantizaciones: investigadores que comparan esquemas de cuantizacion pueden usar este fichero (KL 0,0019) como referencia frente a los 3, 4 y 6 bits del mismo autor, todos con tablas publicadas.
- Generacion de texto en procesos batch nocturnos: con mlx-lm se pueden lanzar scripts que procesen corpus por lotes en una Mac, con un coste energetico bajo comparado con una GPU dedicada.
- Integracion en pipelines de agentes locales: aunque no se documenta tool calling, el modelo puede invocarse desde scripts de Python mediante mlx-lm y combinarse con orquestadores locales que gestionen las herramientas a nivel de aplicacion.
- Base para experimentos de ajuste fino ligero en Apple Silicon: al ser Apache 2.0 y safetensors, es material licito para LoRA/QLoRA sobre MLX en investigacion academica.

## Benchmarks y rendimiento

Datos de fidelidad de cuantizacion publicados por el autor frente a BF16:

| Quant | Tamano | WikiText-2 KL | Chat KL | Held-out KL | Mean KL | Top-1 |
|---|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 3-bit | 1.713 GB | 0.2443 | 0.2109 | 0.2205 | 0.2252 | 80.7% |
| Xylolabs MLX 4-bit | 2.318 GB | 0.0644 | 0.0620 | 0.0669 | 0.0644 | 89.1% |
| Xylolabs MLX 6-bit | 3.366 GB | 0.0048 | 0.0043 | 0.0041 | 0.0044 | 97.3% |
| mlx-lm 6-bit RTN | 3.366 GB | 0.0114 | 0.0099 | 0.0112 | 0.0108 | 95.9% |
| Xylolabs MLX 8-bit | 4.274 GB | 0.0020 | 0.0016 | 0.0020 | 0.0019 | 97.9% |

No se han publicado en la informacion disponible resultados de MMLU, HumanEval, GSM8K ni otros benchmarks de capacidades para el modelo cuantizado. Los datos de KL y top-1 miden fidelidad respecto al BF16, no capacidad absoluta.

## Requisitos de hardware

- Memoria de pesos: 4,274 GB en Apple Silicon, segun la model card.
- Memoria unificada recomendada: 8 GB como minimo, 16 GB o mas para contexto amplio y margen del sistema.
- GPU recomendadas: Apple Silicon (series M1, M2, M3, M4 y variantes Pro/Max/Ultra). No es ejecutable en GPU NVIDIA con MLX; para esas plataformas habria que buscar otras cuantizaciones del modelo base.
- Cabe en consumer: si, en Macs con 8 GB o mas de memoria unificada.
- Opciones de despliegue: mlx-lm (oficial para este formato). vLLM, llama.cpp, Ollama y TGI no soportan MLX directamente; requeririan una conversion del formato o usar los ficheros GGUF del modelo base si existieran.
- Latencia y throughput: no disponibles en la informacion proporcionada.
- En GPUs NVIDIA (A100, H100, RTX 4090) no hay datos de rendimiento ni compatibilidad de este fichero MLX; usese una cuantizacion del modelo base en formato GGUF o safetensors estandar si se necesita ese hardware.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Plataforma | Notas |
|---|---|---|---|---|---|---|
| Xylolabs Qwen3-4B-SafeRL MLX 8-bit | 4B | 32K | 8 bits, MLX, 4,27 GB | Apache 2.0 | Apple Silicon (mlx-lm) | KL 0,0019 vs BF16 |
| Xylolabs Qwen3-4B-SafeRL MLX 6-bit | 4B | 32K | 6 bits, MLX, 3,37 GB | Apache 2.0 | Apple Silicon (mlx-lm) | KL 0,0044 vs BF16 |
| Xylolabs Qwen3-4B-SafeRL MLX 4-bit | 4B | 32K | 4 bits, MLX, 2,32 GB | Apache 2.0 | Apple Silicon (mlx-lm) | KL 0,0644 vs BF16 |
| mlx-lm 6-bit RTN (referencia) | 4B | 32K | 6 bits, MLX, 3,37 GB | Apache 2.0 | Apple Silicon (mlx-lm) | KL 0,0108 vs BF16 |
| Qwen/Qwen3-4B-SafeRL (BF16) | 4B | 32K | BF16 | Apache 2.0 | GPU/CPU (transformers) | Modelo base, sin cuantizar |

## Limitaciones y advertencias

- Las capacidades del modelo base (idiomas, tool calling, razonamiento, modo thinking) no estan documentadas en la informacion disponible; no deben presuponerse sin consultar la model card de Qwen/Qwen3-4B-SafeRL.
- Riesgo de alucinacion inherente a un modelo de 4B; en contextos factuales conviene acompanarlo de recuperacion de informacion.
- La cuantizacion 8 bits introdice un error minimo (KL 0,0019) pero no es identica al BF16; para tareas de evaluacion sensibles a la precision numerica conviene validar con el original.
- El fichero esta en formato MLX: no es compatible directamente con vLLM, TGI, llama.cpp ni Ollama. Requiere macOS con Apple Silicon (o una conversion previa).
- Licencia Apache 2.0: uso comercial permitido con atribucion; los pesos derivados mantienen el modelo base bajo la misma licencia. Verificar el aviso de SAFETY redactado por Qwen en la model card del modelo base para politicas de uso responsable.
- El tamano del repo (4,3 GB) incluye las imagenes de benchmarks y otros ficheros, no solo los pesos (4,274 GB).
- El modelo tiene 308 descargas y 0 likes a 28 de diciembre de 2026: es un fichero reciente y de bajo uso comunitario, por lo que la validacion externa es limitada.

## Enlaces

- [Hugging Face: Xylolabs/Qwen3-4B-SafeRL-MLX-8bit](https://huggingface.co/Xylolabs/Qwen3-4B-SafeRL-MLX-8bit)
- [Modelo base: Qwen/Qwen3-4B-SafeRL](https://huggingface.co/Qwen/Qwen3-4B-SafeRL)
- [mlx-lm](https://github.com/ml-explore/mlx-lm)
- [Variante MLX 3-bit](https://huggingface.co/Xylolabs/Qwen3-4B-SafeRL-MLX-3bit)
- [Variante MLX 4-bit](https://huggingface.co/Xylolabs/Qwen3-4B-SafeRL-MLX-4bit)
- [Variante MLX 6-bit](https://huggingface.co/Xylolabs/Qwen3-4B-SafeRL-MLX-6bit)
- [Model Zoo run guide](https://modelzoo.xylolabs.com/m/qwen3-4b-saferl-mlx-8bit/)
- [Repositorio Xylolabs tensix-bfp-gptq](https://github.com/XylolabsInc/tensix-bfp-gptq)

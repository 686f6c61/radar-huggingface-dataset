# patrickamadeus/alfworld_Llama-3.2-3B_IWMmemosim_bs16_WM.3719.3719_IL.1500.5234

## Resumen

Este repositorio contiene un ajuste fino (fine-tuning) del modelo meta-llama/Llama-3.2-3B-Instruct, desarrollado por el usuario patrickamadeus. Se trata de un checkpoint intermedio de un entrenamiento mas largo: concretamente, los pesos correspondientes al paso 1.500 de una programacion total de 5.234 pasos, perteneciente a la ejecucion identificada como NR_RUN=srralfabmemo, brazo IWM y rama repro/srreal del repositorio github.com/patrickamadeus/imagined-experience.

El nombre del modelo sugiere un entrenamiento orientado a tareas de agente en entornos ALFWorld (entorno textual de manipulacion de objetos para agentes) combinado con tecnicas de "imagined experience" y "world model" (WM), aunque la model card no documenta la metodologia en detalle. El checkpoint se publica como pesos unicamente: el estado del optimizador permanece en la maquina de entrenamiento y no se incluye en el repositorio.

Por su naturaleza de checkpoint intermedio de investigacion, con cero descargas y cero likes en el momento de la consulta, se trata de un artefacto experimental mas que de un modelo listo para produccion. Su interes radica en documentar el proceso de entrenamiento y permitir la reproducibilidad de la investigacion, no en ofrecer un rendimiento validado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Llama-3.2-3B-Instruct) |
| Parametros totales | 3.606.752.256 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base Llama-3.2-3B-Instruct soporta 128.000 tokens, pero no se confirma para este fine-tuning) |
| Tipos de cuantizacion | no disponible (el repo solo contiene safetensors en precision completa) |
| Idiomas soportados | no disponible |
| Licencia | llama3.2 (Llama 3.2 Community License) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Llama-3.2-3B-Instruct: un transformer decoder-only denso con 3.606.752.256 parametros, normalizacion RMSNorm, activacion SwiGLU y atencion con RoPE. Este checkpoint no modifica la arquitectura, sino que ajusta los pesos del modelo base.

El entrenamiento se realizo sobre una programacion de 5.234 pasos, de los cuales este repositorio captura el paso 1.500. La ejecucion se identifica como srralfabmemo, con brazo IWM (probablemente "imagined world model" o "imagined experience world model") y rama repro/srreal. El nombre incluye referencias a ALFWorld y a "memosim" (posiblemente memoria simulada), lo que apunta a un entrenamiento de agente con memoria y simulacion de experiencias imaginadas. La model card no especifica el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. El directorio resume/ del repositorio contiene, segun el autor, la configuracion exacta de entrenamiento, los hashes del dataset y el commit de git, pero esa informacion no se ha incluido en la model card.

## Capacidades

- Generacion de texto y razonamiento conversacional, heredados del modelo base Llama-3.2-3B-Instruct.
- Razonamiento orientado a agentes en entornos textuales tipo ALFWorld (manipulacion de objetos mediante comandos de texto), segun sugiere el nombre del modelo.
- Posible soporte de memoria y simulacion de experiencias ("memosim", "IWM"), aunque no documentado formalmente.
- Soporte de tool calling y function calling: no confirmado para este checkpoint; el modelo base lo soporta parcialmente.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Modo thinking, vision o audio: no disponible.

## Casos de uso

- Investigacion en agentes basados en lenguaje: el checkpoint puede utilizarse para reproducir o comparar experimentos de entrenamiento de agentes en ALFWorld, dado que el nombre y la rama indican un pipeline de investigacion reproducible.
- Analisis de checkpoints intermedios: permite estudiar la evolucion del aprendizaje en el paso 1.500 frente a checkpoints posteriores del mismo entrenamiento (hasta el paso 5.234), util para curvas de aprendizaje.
- Experimentos de memoria en agentes: si el entrenamiento con "memosim" implica mecanismos de memoria, el modelo puede servir para evaluar tareas de recuperacion de contexto en diálogos multi-turno.
- Base para fine-tuning adicional: al ser un modelo de 3.600 millones de parametros, puede ajustarse en una sola GPU de 24 GB con cuantizacion o en precision completa con GPUs de mayor capacidad.
- Evaluacion de tecnicas de "imagined experience": investigadores que trabajen con world models textuales pueden comparar este checkpoint con alternativas entrenadas sin simulacion.
- Docencia y experimentacion: util en cursos de aprendizaje por refuerzo con LLMs o de agentes conversacionales, por su tamano manejable y su licencia Llama 3.2.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (fp16/bf16): aproximadamente 7,2 GB solo para los pesos, mas overhead de activaciones y cache KV; en la practica, unos 10-12 GB para contextos moderados.
- Cuantizacion a 8 bits: aproximadamente 3,6 GB de pesos; a 4 bits: aproximadamente 1,8 GB de pesos.
- GPU recomendadas: A100 (40/80 GB), H100 para entrenamiento o inferencia a gran escala; RTX 4090 (24 GB), RTX 3090 (24 GB), RTX 4080 (16 GB) y RTX 4070 Ti (12 GB) suficientes para inferencia cuantizada.
- Cabe en GPU de consumo: si, en tarjetas con 12 GB o mas en cuantizacion 4/8 bits, y en 16-24 GB en fp16.
- Opciones de despliegue: llama.cpp, Ollama, vLLM, TGI y transformers con accelerate; al ser safetensors, requiere conversion a GGUF para llama.cpp/Ollama.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Este checkpoint (alfworld_Llama-3.2-3B_IWMmemosim) | 3.606.752.256 | no disponible | llama3.2 | Hugging Face, 0 descargas |
| meta-llama/Llama-3.2-3B-Instruct | 3.210 millones aprox. | 128.000 tokens | llama3.2 | Hugging Face, ampliamente usado |
| Qwen2.5-3B-Instruct | 3.090 millones aprox. | 32.768 tokens (ampliable) | Apache 2.0 | Hugging Face |
| Phi-3.5-mini-instruct | 3.820 millones aprox. | 128.000 tokens | MIT | Hugging Face |

La comparacion directa con estos modelos no es posible en terminos de rendimiento porque no hay benchmarks publicados para este checkpoint. La diferencia principal es que este modelo es un fine-tuning experimental de investigacion, no un modelo instructivo validado para produccion.

## Limitaciones y advertencias

- Checkpoint intermedio: solo contiene los pesos del paso 1.500 de 5.234; no es el modelo final del entrenamiento y puede tener un rendimiento inferior al del checkpoint completo.
- Sin estado del optimizador: no es posible reanudar el entrenamiento exactamente desde este repositorio sin el estado guardado en la maquina original.
- Sin benchmarks ni evaluacion publicada: no hay evidencia de calidad, seguridad ni alineacion.
- Cero descargas y cero likes: no hay validacion por parte de la comunidad.
- Idiomas y contexto no documentados: no se puede asumir el soporte multilingue ni la ventana de 128.000 tokens del modelo base sin verificacion.
- Riesgo de alucinacion: inherente a los modelos de 3B parametros, especialmente en tareas de razonamiento complejo.
- Licencia Llama 3.2: impone restricciones de uso comercial (limite de 700 millones de usuarios mensuales para productos derivados) y requiere atribucion "Built with Llama".
- Uso en produccion no recomendado sin evaluacion previa: es un artefacto de investigacion sin garantias de robustez ni de comportamiento seguro.
- Posibles sesgos heredados del modelo base y del dataset de entrenamiento, no documentados.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/patrickamadeus/alfworld_Llama-3.2-3B_IWMmemosim_bs16_WM.3719.3719_IL.1500.5234
- Repositorio de codigo del autor: https://github.com/patrickamadeus/imagined-experience
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Licencia Llama 3.2: https://www.llama.com/llama3_2/license/

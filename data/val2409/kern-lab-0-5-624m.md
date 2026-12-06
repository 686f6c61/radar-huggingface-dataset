# VAL2409/KERN-Lab-0.5-624M

## Resumen

KERN-Lab-0.5-624M es un modelo de lenguaje experimental para continuación de texto desarrollado por el autor independiente VAL2409 dentro del proyecto Project KERN. Se construye a partir de Qwen3-0.6B-Base, cuyo backbone preentrenado y tokenizador se conservan íntegramente, sustituyendo una única capa feed-forward (la capa 14, indexada desde cero) por un bloque de mezcla de expertos dispersa (sparse MoE) con un experto compartido y tres expertos enrutados con top-2. El resultado es un modelo de 624.364.544 parámetros residentes y 614.927.360 parámetros activos por token según la convención de conteo del autor.

La relevancia del modelo es fundamentalmente metodológica y de investigación: demuestra un procedimiento de adaptación de bajo coste (200 pasos de optimizador, 203.948 tokens útiles) para convertir un transformer denso pequeño en un híbrido MoE sin reentrenar el backbone. Su licencia Apache-2.0 y su tamaño reducido lo hacen accesible para experimentación en hardware consumer.

No obstante, el propio autor advierte de que se trata de un modelo base sin ajuste por instrucciones ni alineación conversacional, y que las mejoras observadas en las métricas de desarrollo (BPB) son observaciones preliminares que requerirían una prueba final independiente. Las ganancias en razonamiento, velocidad en tiempo de ejecución y especialización semántica de expertos permanecen sin verificar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3) con una capa feed-forward sustituida por sparse MoE (capa 14, indexada desde cero) |
| Parametros totales | 624.364.544 |
| Parametros activos | 614.927.360 por token (convención de conteo del autor) |
| Longitud de contexto | 32.768 tokens (heredada de Qwen) |
| Tipos de cuantizacion | No disponible (pesos publicados en BF16; el autor no documenta cuantizaciones GGUF/AWQ/GPTQ) |
| Idiomas soportados | Inglés (en) y portugués (pt) según la model card; no se detalla la cobertura real |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (BF16, router en FP32); requiere `trust_remote_code=True` por código custom |
| Capas transformer | 28 |
| Precision de pesos | BF16 con router en FP32 |
| Modelo base | Qwen/Qwen3-0.6B-Base (revisión fijada `da87bfb608c14b7cf20ba1ce41287e8de496c0cd`) |
| Tokenizador | Tokenizador original de Qwen3-0.6B-Base |
| Pasos de adaptacion | 200 pasos de optimizador, 203.948 tokens útiles |
| Tamano del repositorio | 1,2 GB |

## Arquitectura y entrenamiento

El modelo parte del backbone denso de Qwen3-0.6B-Base, un transformer decoder-only de 28 capas, y aplica una modificación quirúrgica: la capa 14 (indexada desde cero) reemplaza su bloque feed-forward por un bloque de mezcla de expertos dispersa compuesto por un experto compartido y tres expertos enrutados, con enrutamiento top-2. El router opera en FP32 mientras que el resto de pesos se mantienen en BF16. El tokenizador y el resto del backbone preentrenado se conservan sin cambios, de modo que el modelo hereda la ventana de contexto configurada de 32.768 tokens.

El entrenamiento de adaptación es extremadamente ligero: 200 pasos de optimizador sobre 203.948 tokens útiles. El autor reporta resultados de desarrollo en bits per UTF-8 byte (BPB) sobre dos conjuntos de muestras (A: 45.088 bytes; B: 262.144 bytes), usando el conjunto B para seleccionar el checkpoint. El checkpoint liberado (semilla 42) obtiene 0,720886 BPB en A y 1,088243 en B, frente a 0,728382/1,091826 del Qwen original y 0,720180/1,090734 de un control denso entrenado. Las diferencias son pequeñas y el propio autor señala que se trata de una observación de desarrollo, no de una ganancia de calidad establecida. No se documenta RLHF, DPO ni ajuste por instrucciones.

## Capacidades

- Generación de texto por continuación de prefijo (text continuation); el modelo está diseñado para completar un prefijo, no para seguir instrucciones.
- Modelo base sin ajuste por instrucciones ni alineación conversacional: no soporta formato chat ni roles system/user/assistant de forma nativa.
- Capacidades multilingües limitadas a inglés y portugués según la model card; no se especifica el grado de competencia en portugués.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documenta modo thinking, visión, audio ni otras capacidades especiales.
- El autor indica que las comprobaciones de generación corta y de caché KV cubren sus entradas probadas, pero que la calidad en contexto largo y las ganancias de razonamiento no están verificadas.

## Casos de uso

- Investigación sobre arquitecturas MoE dispersas: el modelo sirve como banco de pruebas reproducible para estudiar el efecto de sustituir una capa densa por un bloque MoE con top-2 en un transformer pequeño, gracias a su licencia Apache-2.0 y a su bajo coste de inferencia.
- Experimentos de continuación de texto en inglés y portugués: dado un prefijo, el modelo devuelve una continuación; es adecuado para tareas de completado de texto controladas en laboratorio, no para producción orientada a usuario final.
- Evaluación de técnicas de adaptación de bajo coste: con solo 200 pasos y ~204K tokens de entrenamiento, permite reproducir y comparar metodologías de fine-tuning parcial sobre un backbone congelado.
- Docencia y formación: su tamaño (624M parámetros, repo de 1,2 GB) permite ejecutarlo en CPU o en GPU consumer para demostrar el funcionamiento interno de un MoE con router FP32 y expertos top-2.
- Pruebas de infraestructura de despliegue: sirve para validar pipelines de `transformers` con `trust_remote_code=True`, carga en BF16/FP32 y verificación de caché KV en entornos de CI.
- Comparación de métricas de compresión lingüística: útil para reproducir los experimentos de BPB del autor sobre los conjuntos A y B y contrastar con el control denso y el Qwen original.

## Benchmarks y rendimiento

Los únicos datos publicados son métricas de desarrollo en bits per UTF-8 byte (BPB), donde menor es mejor. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible.

| Modelo | BPB conjunto A (45.088 bytes) | BPB conjunto B (262.144 bytes) |
|---|---:|---:|
| Qwen original | 0,728382 | 1,091826 |
| Control denso entrenado | 0,720180 | 1,090734 |
| KERN MoE semilla 42 (checkpoint liberado) | 0,720886 | **1,088243** |
| KERN MoE semilla 1337 | 0,720581 | 1,088777 |

El autor subraya que el resultado en B es una observación de desarrollo y que haría falta una prueba final independiente para establecer una ganancia de calidad general. Las 155 pruebas superadas pertenecen a la suite interna de ingeniería del proyecto.

## Requisitos de hardware

- VRAM estimada para inferencia: en BF16, los 624M parámetros ocupan aproximadamente 1,25 GB de pesos; con overhead de activaciones y caché KV para 32.768 tokens, el consumo puede situarse en el rango de 2-4 GB en GPU, aunque el autor no publica cifras exactas.
- En FP32 (necesario en GPUs sin soporte BF16), los pesos ocupan unos 2,5 GB.
- GPU recomendadas: cualquier GPU NVIDIA con soporte BF16 (por ejemplo, RTX 30xx/40xx, A100, H100). Para FP32 basta con una GPU con al menos 4 GB de VRAM.
- Cabe en GPU consumer: sí, en modelos como RTX 3060, RTX 4060, RTX 4090 y similares; también puede ejecutarse en CPU con `--device cpu --dtype float32`.
- Opciones de despliegue: el autor documenta `transformers` con `trust_remote_code=True`, un script `generate.py` incluido y una interfaz web local con Gradio (`app.py`). No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI; dado que el modelo requiere código custom para reconstruir la capa MoE, estos motores no lo soportarían sin adaptación.
- Latencia y throughput: no disponibles. El autor indica que las ganancias de velocidad en tiempo de ejecución no están verificadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| KERN-Lab-0.5-624M | 624M (614,9M activos) | 32.768 | Apache-2.0 | MoE experimental, sin instruction tuning, requiere código custom |
| Qwen3-0.6B-Base | ~600M | 32.768 | Apache-2.0 | Modelo base denso original del que deriva; sin código custom |
| Qwen3-0.6B (instruct) | ~600M | 32.768 | Apache-2.0 | Variante con ajuste por instrucciones y alineación; apta para chat |
| Modelos densos pequeños tipo SmolLM2-360M / 1.7B | 360M / 1,7B | variable | Apache-2.0 | Alternativas densas de tamaño comparable para continuación de texto |

La comparación directa con modelos MoE de mayor escala (Mixtral, Qwen3-MoE) no es significativa por diferencia de tamaño y propósito. El competidor más directo es el propio Qwen3-0.6B-Base, del que KERN-Lab se diferencia únicamente en la capa 14 y en el entrenamiento de adaptación.

## Limitaciones y advertencias

- Modelo base sin ajuste por instrucciones ni alineación conversacional: los resultados pueden ser incorrectos, repetitivos o inseguros; el autor recomienda revisar las salidas antes de confiar en ellas.
- Las mejoras de calidad observadas en BPB son preliminares y no han sido validadas con una prueba final independiente; las ganancias de razonamiento y especialización de expertos no están verificadas.
- La calidad en contexto largo no está verificada, pese a heredar 32.768 tokens de ventana.
- Cobertura idiomática limitada a inglés y portugués según la model card, sin datos sobre su competencia real.
- Requiere `trust_remote_code=True` y revisión del módulo Python del repositorio antes de cargarlo, lo que introduce un riesgo de seguridad en entornos de producción.
- No se documentan cuantizaciones (GGUF, AWQ, GPTQ), lo que limita su despliegue en motores de inferencia estándar como llama.cpp, Ollama o vLLM sin trabajo adicional.
- Licencia Apache-2.0 permite uso comercial, pero el modelo no está pensado para producción; el nombre "Project KERN" tiene directrices de marca en TRADEMARK.md.
- El autor fija revisiones y hashes SHA-256 para reproducibilidad; conviene fijar la revisión del Hub al descargar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/VAL2409/KERN-Lab-0.5-624M
- Modelo base Qwen3-0.6B-Base: https://huggingface.co/Qwen/Qwen3-0.6B-Base
- Repositorio del proyecto Project KERN: https://github.com/arthurvalentimfarias/Project-KERN
- Notebook de Colab: https://colab.research.google.com/github/arthurvalentimfarias/Project-KERN/blob/main/KERN_Colab.ipynb
- PyTorch (instalación): https://pytorch.org/get-started/locally/

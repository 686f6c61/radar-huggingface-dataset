# Project-KERN/KERN-Lab-0.5-624M

## Resumen

KERN-Lab-0.5-624M es un modelo de lenguaje experimental de tipo base, desarrollado por Project KERN, que parte del checkpoint Qwen/Qwen3-0.6B-Base y sustituye uno de sus bloques feed-forward (la capa 14, indexada desde cero) por una mezcla dispersa de expertos (sparse MoE). El resto del backbone preentrenado y el tokenizador original de Qwen se conservan intactos. El modelo cuenta con 624.364.544 parámetros residentes y unos 614.927.360 parámetros activos por token, distribuidos en 28 capas transformer con un contexto configurado de 32.768 tokens.

La relevancia del modelo es fundamentalmente metodológica: sirve como banco de pruebas para evaluar si una adaptación MoE quirúrgica sobre un modelo denso pequeño puede mejorar la calidad de continuación de texto con un coste de entrenamiento mínimo (200 pasos de optimización y 203.948 tokens útiles). No es un modelo orientado a producción ni a instrucciones: se trata de un base model para continuación de texto, sin ajuste por instrucciones ni alineación conversacional.

La adaptación es deliberadamente ligera y el propio autor advierte de que las ganancias observadas en el conjunto de desarrollo no constituyen evidencia de una mejora general de calidad. El modelo se publica bajo licencia Apache-2.0 y requiere `trust_remote_code=True` por el módulo Python personalizado que reconstruye la capa dispersa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only con un bloque MoE disperso (capa 14) sobre backbone Qwen3-0.6B-Base |
| Parametros totales | 624.364.544 |
| Parametros activos | 614.927.360 por token (convención de conteo del autor) |
| Longitud de contexto | 32.768 tokens (heredada de Qwen) |
| Tipos de cuantizacion | no disponible (pesos publicados en BF16; router en FP32) |
| Idiomas soportados | en, pt |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (BF16, con router FP32) |

## Arquitectura y entrenamiento

El modelo reutiliza el backbone de Qwen3-0.6B-Base (28 capas transformer, tokenizador original) e introduce una única modificación estructural: la capa feed-forward de índice 14 se reemplaza por un bloque MoE disperso con un experto compartido y tres expertos enrutados, con enrutamiento top-2. El router se mantiene en FP32 mientras que los pesos del modelo se almacenan en BF16. La adaptación se realizó con 200 pasos de optimización sobre 203.948 tokens útiles, un régimen de ajuste muy corto que sugiere un experimento de prueba de concepto más que un reentrenamiento profundo.

El autor documenta los resultados en bits por byte UTF-8 (BPB, menor es mejor) sobre dos conjuntos de desarrollo: el conjunto A (45.088 bytes) y el conjunto B (262.144 bytes), usado este último para seleccionar el checkpoint. El checkpoint liberado (semilla 42) obtiene 0.720886 BPB en A y 1.088243 en B, frente a 0.728382 y 1.091826 del Qwen original, y 0.720180 y 1.090734 de un control denso entrenado. La mejora en B es una observación de desarrollo; el autor indica explícitamente que haría falta un test final independiente para establecer una ganancia de calidad general. No se documentan RLHF, DPO ni ajuste por instrucciones.

## Capacidades

- Generación de texto por continuación de prefijo (text continuation), no conversacional.
- Razonamiento y conocimiento factual heredados del backbone Qwen3-0.6B-Base, sujetos a las limitaciones de un modelo de 0,6B.
- Capacidad multilingüe limitada a inglés (en) y portugués (pt) según los metadatos declarados.
- Soporte de caché KV (`use_cache=True`) verificado en las pruebas internas del proyecto.
- No dispone de tool calling ni function calling documentado.
- No dispone de capacidades de agente ni de razonamiento multi-paso documentadas.
- No dispone de modo thinking, visión ni audio.
- No dispone de ajuste por instrucciones ni alineación conversacional.

## Casos de uso

- Investigación sobre arquitecturas MoE: el modelo sirve para estudiar el efecto de sustituir un bloque feed-forward denso por un bloque MoE disperso en un backbone pequeño, comparando BPB frente al modelo original y a un control denso.
- Experimentos de eficiencia de parámetros: permite medir la relación entre parámetros residentes (624M) y activos por token (615M) en un régimen de ajuste de solo 200 pasos, útil para calibrar expectativas sobre adaptaciones quirúrgicas.
- Continuación de texto en inglés y portugués: dado un prefijo, el modelo devuelve una continuación; adecuado para tareas de autocompletado o generación de borradores en esos dos idiomas.
- Reproducción de resultados académicos: el autor publica SHA-256 de los pesos, revisión fijada del upstream y un cuaderno de Colab, lo que facilita la replicación de los experimentos de BPB.
- Docencia y formación: su tamaño reducido (1,2 GB de repositorio) y la posibilidad de ejecución en CPU en FP32 lo hacen apto para demostraciones prácticas de arquitecturas MoE y de `trust_remote_code`.
- Pruebas de infraestructura de despliegue: sirve para validar pipelines de carga con `AutoModelForCausalLM`, módulos personalizados y ejecución en BF16 sobre GPU, antes de escalar a modelos mayores.
- Evaluación de riesgos de modelos base: útil para estudiar comportamientos de repetición, salidas incorrectas o contenido inseguro en modelos sin alineación.

## Benchmarks y rendimiento

El autor no publica resultados en benchmarks estándar (MMLU, HumanEval, GSM8K, etc.). La única métrica reportada es bits por byte UTF-8 (BPB) sobre dos conjuntos de desarrollo propios.

| Modelo | BPB conjunto A (45.088 bytes) | BPB conjunto B (262.144 bytes) |
|---|---:|---:|
| Qwen original | 0.728382 | 1.091826 |
| Control denso entrenado | 0.720180 | 1.090734 |
| KERN MoE semilla 42 (checkpoint liberado) | 0.720886 | 1.088243 |
| KERN MoE semilla 1337 | 0.720581 | 1.088777 |

El autor advierte de que el resultado en B es una observación de desarrollo y que sería necesario un test final independiente para establecer una ganancia de calidad general. No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en BF16, los 624M parámetros ocupan aproximadamente 1,25 GB de pesos, más overhead de activaciones y caché KV; en FP32, alrededor de 2,5 GB.
- GPU recomendadas: cualquier GPU NVIDIA con soporte BF16 (Ampere o posterior) para ejecución en BF16; GPUs sin BF16 deben usar FP32.
- Cabe en GPU de consumo: sí, en tarjetas con 4 GB o más de VRAM en BF16 (por ejemplo, RTX 3050, RTX 4060, RTX 3060), y en CPU en FP32.
- Opciones de despliegue: `transformers` con `AutoModelForCausalLM` y `trust_remote_code=True`; el repositorio incluye `generate.py` y una interfaz web local con Gradio (`app.py`). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| KERN-Lab-0.5-624M | 624M totales / 615M activos | 32.768 | MoE disperso sobre Qwen3-0.6B-Base | Apache-2.0 | Hugging Face, requiere `trust_remote_code` |
| Qwen3-0.6B-Base | 0,6B | 32.768 | Denso | Apache-2.0 | Hugging Face |
| Qwen3-0.6B (instruct) | 0,6B | 32.768 | Denso con ajuste por instrucciones | Apache-2.0 | Hugging Face |

La comparación con el Qwen3-0.6B-Base es la más directa, ya que KERN-Lab-0.5-624M es una adaptación del mismo. Frente al base original, KERN-Lab introduce el bloque MoE y reporta una mejora marginal de BPB en el conjunto de desarrollo B, sin benchmarks estándar publicados. No se dispone de datos de rendimiento comparables en MMLU, HumanEval u otras pruebas para ninguno de los tres modelos en la información proporcionada.

## Limitaciones y advertencias

- Modelo base sin ajuste por instrucciones ni alineación conversacional: las salidas pueden ser incorrectas, repetitivas o inseguras.
- Las ganancias de calidad observadas en BPB son de desarrollo; el autor no ha realizado un test final independiente.
- La calidad en contexto largo, las ganancias de razonamiento, las mejoras de velocidad en tiempo de ejecución y la especialización semántica de los expertos permanecen sin verificar.
- Solo se declaran los idiomas inglés y portugués; el rendimiento en castellano no está documentado.
- Requiere `trust_remote_code=True` por el módulo Python personalizado que reconstruye la capa MoE; conviene revisar dicho módulo antes de cargar el modelo en producción.
- Riesgo de alucinación y de sesgos heredados del backbone Qwen3-0.6B-Base y de los datos de ajuste, no documentados en detalle.
- Licencia Apache-2.0 permite uso comercial, pero el autor remite a NOTICE, LICENSE y TRADEMARK.md para atribución de fuentes, modificaciones y uso del nombre Project KERN.
- El nombre "624M" es una etiqueta redondeada de familia; los conteos exactos figuran en la tabla de especificaciones.
- No se documenta soporte para cuantización (GGUF, GPTQ, AWQ) ni para motores de inferencia de alto rendimiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Project-KERN/KERN-Lab-0.5-624M
- Repositorio del proyecto en GitHub: https://github.com/arthurvalentimfarias/Project-KERN
- Cuaderno de Colab: https://colab.research.google.com/github/arthurvalentimfarias/Project-KERN/blob/main/KERN_Colab.ipynb
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B-Base

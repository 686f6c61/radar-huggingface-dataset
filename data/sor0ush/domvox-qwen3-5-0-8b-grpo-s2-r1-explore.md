# Sor0ush/domvox-qwen3.5-0.8b-grpo-s2-r1-explore

## Resumen

domvox Qwen3.5-0.8B GRPO (`Sor0ush/domvox-qwen3.5-0.8b-grpo-s2-r1-explore`) es un ajuste fino del modelo base Qwen/Qwen3.5-0.8B orientado a la narracion de contenido estructurado en el navegador, es decir, convertir tablas HTML y expresiones matematicas en KaTeX/MathML en prosa hablada natural. Lo desarrolla el usuario de Hugging Face Sor0ush y se publica bajo licencia Apache 2.0 con distribucion en doble formato: un grafo ONNX cuantizado en q4 de aproximadamente 667 MB para ejecucion en WebGPU o WASM, y los pesos completos en BF16 (`model.safetensors`, unos 1,75 GB) compatibles con `transformers` y `vllm`.

El modelo parte de Qwen3.5-0.8B (873.438.784 parametros) y se entrena en dos fases: primero con SFT y despues con GRPO (Group Relative Policy Optimization) mediante TRL, optimizando una recompensa de claridad hablada (`reward=v2_clarity`) junto a un verificador determinista de paridad numerica. El resultado es una mejora significativa frente al modelo base en la tarea concreta de lectura en voz alta de tablas y formulas, con un 75,14% de tasa de aprobacion en claridad hablada frente al 18,38% del base.

Su relevancia actual radica en que resuelve de forma autonoma y 100% en cliente una necesidad practica de accesibilidad y lectura asistida: transformar contenido tecnico estructurado en texto inteligible sin enviar datos a un servidor. La etiqueta `image-text-to-text` y la arquitectura multimodal del modelo base se orientan, en este ajuste, a la interpretacion de la estructura visual de tablas y formulas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Qwen3.5), ajustado con LoRA r=32, a=64 y GRPO; multimodal image-text-to-text |
| Parametros totales | 873.438.784 (metadatos del Hub) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | q4 ONNX (grafo OPT dividido, ~667 MB); BF16 en safetensors (~1,75 GB) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (q4) y safetensors (BF16) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura transformer decoder-only de Qwen3.5-0.8B, con capacidad de entrada image-text-to-text segun la etiqueta del pipeline y las anotaciones del Hub. El ajuste se realizo con GRPO sobre adaptadores LoRA de rango r=32 y alpha=64, con tasa de aprendizaje 1e-5, beta KL de 0,03, temperatura 0,85 y G=8 generaciones por prompt durante 89 de los 90 pasos previstos (epoch 0,99). La recompensa empleada se denomina `reward=v2_clarity` y se combina con un verificador determinista de paridad numerica (`numeric_parity`).

La run tiene ID `grpo-s2-r1-explore` (clave `copper-lattice`) con semilla aleatoria 11473824. El benchmark de validacion se realizo sobre el conjunto `Sor0ush/domvox-grpo-benchmark` con 185 ejemplos, juzgados por `DeepSeek-V4.1-Flash` como juez calibrado. En la etapa 2 documentada, una continuacion (`grpo-sft-r1-stopped-s195`) se detuvo por limite de reloj de 115 minutos mientras seguia mejorando (0,8814 -> 0,9091 -> 0,9268, KL=0,0273), no por degradacion. El autor indica que se puede continuar el entrenamiento desde el BF16 fusionado con un LoRA nuevo (r=16, a=32) y tasa de aprendizaje 5e-6 a 8e-6.

## Capacidades

- Generacion de texto en modo conversacional con `pipeline_tag: text-generation`.
- Narracion de tablas HTML (table-to-speech) y de formulas matematicas en KaTeX/MathML (math-to-speech) convirtiendo estructura en prosa hablada.
- Capacidad image-text-to-text heredada del base Qwen3.5-0.8B.
- Ejecucion en navegador via Transformers.js v4 (ONNX q4 con WebGPU o WASM CPU) y en servidor via `transformers` o `vllm`.
- Soporte de cuantizacion q4 para reducir el peso del grafo ONNX por debajo de los 700 MB.
- No se declara soporte explicito de tool calling, agentes multi-paso ni modo de razonamiento en la informacion disponible.

## Casos de uso

- Narracion de tablas en paginas web: el modelo recibe el HTML de una tabla y genera una frase hablada que resume filas y columnas, integrandose en una extension de navegador que use Transformers.js con ONNX q4 en WebGPU o WASM.
- Lectura asistida de articulos con formulas: la aplicacion detecta nodos KaTeX/MathML en el DOM y el modelo los verbaliza en prosa comprensible para lectores con discapacidad visual o para audio-learning.
- Accesibilidad web en el cliente: al ejecutarse 100% en navegador, no requiere backend, lo que permite desplegarlo en entornos con restricciones de privacidad o sin conexion a servicios de terceros.
- Asistente de lectura para documentacion tecnica (informes, hojas de datos, papers): se aprovechan las metricas de `numeric_parity` (95,14%) para garantizar que las cifras de la tabla o formula se verbalicen sin errores de valor.
- Exportacion de informes a audio: un pipeline offline que recorre un documento estructurado y produce un guion hablado sin dependencias externas.
- Prototipado de interfaz conversacional: al ser un modelo de 0,87B, cabe en un componente de una pagina y sirve para demos de lectura interactiva sin servidor.

## Benchmarks y rendimiento

Los datos publicados por el autor en el benchmark held-out T-19 (n=185, juez `DeepSeek-V4.1-Flash`) son:

| Arm | spoken_clarity | numeric_parity | Ambas aprobadas | starter_holdout |
|---|---:|---:|---:|---:|
| base_qwen3.5_0.8b | 18,38% | 47,03% | 16,22% | 12,5% |
| finetuned_onnx (SFT baseline) | 68,65% | 89,73% | 65,95% | 37,5% |
| grpo-s2-r1-explore-stopped-s89 (este modelo) | 75,14% | 95,14% | 72,97% | 37,5% |
| teacher_frontier (GLM-5.4) | 92,43% | 99,46% | 91,89% | 81,2% |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- Inferencia en navegador con ONNX q4 (~667 MB): ejecutable en WebGPU (sin requerir `shader-f16`) y en WASM sobre CPU.
- Inferencia en servidor con BF16 (unos 1,75 GB de pesos): requiere aproximadamente 3,5-4 GB de VRAM considerando pesos y activaciones; se puede reducir con cuantizacion adicional.
- GPU recomendadas: cualquier GPU con >= 4 GB de VRAM para BF16 (RTX 3050 8GB, RTX 4060, A10G, T4, L4); las hojas de datos no especifican GPU concretas.
- Cabe en GPU de consumo domesticas en formato q4 ONNX (iGPU con WebGPU o GPU integrada de portatiles recientes); en BF16 requiere una GPU con 4 GB como minimo.
- Opciones de despliegue: Transformers.js v4 (`AutoModelForCausalLM.from_pretrained` con `dtype: "q4"`), `transformers` en Python (BF16), `vllm` (indicado como compatible en la model card).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Nicho | Licencia | Disponibilidad |
|---|---|---:|---|---|---|
| domvox Qwen3.5-0.8B GRPO (este) | 0,87B | no disponible | table-to-speech y math-to-speech en navegador | Apache 2.0 | Hugging Face, ONNX q4 + BF16 |
| Qwen/Qwen3.5-0.8B (base) | 0,87B | no disponible | texto general | Apache 2.0 | Hugging Face |
| finetuned_onnx (SFT baseline, mismo autor) | 0,87B | no disponible | idem sin GRPO | Apache 2.0 | Hugging Face |
| teacher_frontier GLM-5.4 (referencia) | no disponible | no disponible | narracion de alta calidad como techo | no disponible | no disponible |

El modelo supera al SFT baseline en 6,5 puntos de claridad hablada y 5,4 puntos en paridad numerica, acercandose parcialmente al juez frontier.

## Limitaciones y advertencias

- Riesgo de alucinacion: como modelo de 0,87B, las cifras de tablas o formulas pueden verbalizarse de forma incorrecta; el propio autor usa un verificador determinista (`numeric_parity`) en el entrenamiento, pero no se documenta un verificador en inferencia.
- Sesgos conocidos: no disponibles; heredados del base Qwen3.5-0.8B y del corpus de entrenamiento, no documentados.
- Limitaciones de contexto e idioma: la longitud de contexto y los idiomas soportados no estan documentados; el ajuste se enfoca en ingles probablemente por las etiquetas en ingles del Hub y el idioma del benchmark, sin confirmacion.
- Fase experimental: el propio autor marca la release como `grpo-s2-r1-explore` y avisa que la etapa 2 se detuvo por limite de tiempo, no por convergencia; no es una version final.
- Despliegue: para navegador solo se ha validado el grafo ONNX q4 con Transformers.js v4; el uso en produccion depende de WebGPU o WASM, con rendimiento variable segun dispositivo.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base Qwen3.5-0.8B puede imponer condiciones adicionales que el usuario debe revisar en la model card del base.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia externa de uso en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Sor0ush/domvox-qwen3.5-0.8b-grpo-s2-r1-explore
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Dataset de benchmark: https://huggingface.co/datasets/Sor0ush/domvox-grpo-benchmark
- Libreria Transformers.js: https://huggingface.co/docs/transformers.js
- TRL (GRPO): https://huggingface.co/docs/trl

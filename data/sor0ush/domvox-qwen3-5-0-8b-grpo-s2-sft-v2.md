# Sor0ush/domvox-qwen3.5-0.8b-grpo-s2-sft-v2

## Resumen

domvox Qwen3.5-0.8B GRPO es un ajuste fino del modelo Qwen/Qwen3.5-0.8B (un transformer de 0,8B parametros) desarrollado por el usuario Sor0ush. Su proposito concreto es la narracion "Read-Aloud" con conciencia de maquetacion: convierte tablas HTML y formulas KaTeX/MathML en prosa hablada natural, en lugar de leer los caracteres del marcado en bruto. Es un caso de uso muy acotado, orientado a accesibilidad y a la lectura de documentos tecnicos.

La relevancia del modelo esta en el pipeline de entrenamiento (SFT y despues GRPO con LoRA, con un juez calibrado y un verificador deterministico de paridad numerica) y en su distribucion dual: un grafo ONNX en cuantizacion q4 de unos 667 MB que se ejecuta integramente en navegador (WebGPU o WASM CPU) via Transformers.js, y un checkpoint completo en BF16 de unos 1,75 GB en safetensors compatible con transformers y vLLM. El modelo base tiene 873.438.784 parametros y el repositorio ocupa 6,9 GB.

Sobre la benchmark interna T-19 (n = 185, juez calibrado DeepSeek-V4.1-Flash) mejora sustancialmente a su base: la tasa de spoken_clarity pasa del 18,38% al 68,65% y la paridad numerica del 47,03% al 89,73%, acercandose parcialmente a un modelo docente de frontera (GLM-5.4, 92,43% y 99,46%).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3.5; detalles internos de capas y atencion no disponibles) |
| Parametros totales | 873.438.784 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | q4 (ONNX-OPT, ~667 MB); BF16 (safetensors, ~1,75 GB) |
| Idiomas soportados | no disponibles (no declarados en la model card) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (BF16) y ONNX (q4, grafo dividido) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino del checkpoint Qwen/Qwen3.5-0.8B, un transformer de 0,8B parametros. El proceso de entrenamiento combina un inicio desde un checkpoint SFT y continuacion con GRPO (Group Relative Policy Optimization, via TRL) con adaptadores LoRA de rango 24 y alpha 48. La configuracion reportada es lr=1,5e-5, beta=0,04 (coeficiente KL), temperatura 0,80 y G=8 muestras por prompt, con 120 pasos sobre un presupuesto previsto de 180 (1,33 epocas). La semilla aleatoria fue 66591860, generada con `secrets.randbelow`, y la rama `main` promovida corresponde a `stopped-s120`.

La funcion de recompensa es `v2_balanced` y combina dos senales: un juez calibrado (DeepSeek-V4.1-Flash) que evalua la claridad de la narracion (`spoken_clarity`) y un verificador deterministico de `numeric_parity` que comprueba que los numeros de tablas y formulas se reproducen correctamente. Segun la card, una fase posterior (`grpo-sft-r1-stopped-s195`) se detuvo por el limite de tiempo de 115 minutos mientras seguia mejorando (0,8814 -> 0,9091 -> 0,9268, kl=0,0273), no por degradacion. La guia de continuacion propone reanudar desde el BF16 fusionado con un LoRA nuevo (r=16, a=32), LR de 5e-6 a 8e-6, beta de 0,04 a 0,06 y prompts OOD/`table_summary` adicionales.

## Capacidades

- Generacion de texto conversacional especializada en narracion de contenido tabular y matematico: convierte tablas HTML y formulas KaTeX/MathML en prosa hablada natural ("table-to-speech" y "math-to-speech").
- Conciencia de maquetacion: interpreta la estructura de tablas (cabeceras, filas, celdas) y el simbolismo de notacion matematica.
- Preservacion numerica: verificador especifico de paridad de numeros entre la entrada y la salida hablada.
- Ejecucion en navegador: ONNX q4 compatible con Transformers.js v4 en WebGPU (sin requerir `shader-f16`) y en WASM CPU.
- Etiquetado como `endpoints_compatible`, compatible con la inferencia alojada de Hugging Face.
- Multilenguaje: no declarado; las pruebas publicadas se centran en contenido tabular y matematico sin una lista de idiomas especifica.
- Tool calling, uso de agentes y modo de razonamiento extendido: no disponibles o no documentados en la informacion proporcionada.

## Casos de uso

- Lectura en voz alta de informes financieros o tecnicos en el navegador: el modelo traduce tablas HTML a frases habladas ("las ventas de 2025 subieron un 12% respecto a 2024"), con la ventaja de correr en cliente via ONNX q4 y sin enviar el documento a un servidor.
- Accesibilidad para usuarios con discapacidad visual: epub o paginas web con tablas y formulas se narran de forma comprensible, evitando la lectura literal de celdas y simbolos LaTeX.
- Material educativo de matematicas: formulas KaTeX/MathML se convierten en locucion entendible ("raiz cuadrada de x al cuadrado mas y"), util para plataformas de apoyo a lectores con dislexia o en estudio de conceptos matematicos.
- Resumenes hablados de resultados experimentales: en cuadernos de laboratorio o papers, el modelo verbaliza tablas de metricas manteniendo la paridad numerica, lo que reduce errores de transcripcion manual.
- Asistentes web de lectura de datos: integrado en una extension del navegador que detecta tablas en una pagina y ofrece "leer en voz alta", ejecutando ONNX via WebGPU o WASM sin dependencias de servidor.
- Generacion de guiones en castellano/ingleses a partir de tablas de dashboard: modelos ligeros de 0,8B en local para prototipos y automatizacion en entornos sin GPU.
- Prototipos de agentes conversacionales sobre documentos tecnicos: aunque el modelo no documenta tool calling, sirve como componente de "voz" en pipelines donde otro modulo extrae tablas y este las narra.

## Benchmarks y rendimiento

Benchmark interno T-19 (n = 185, juez calibrado DeepSeek-V4.1-Flash) reportado en la model card:

| Brazo | `spoken_clarity` (juez) | `numeric_parity` | Ambos aprobados | `starter_holdout` (juez) |
|---|---:|---:|---:|---:|
| base_qwen3.5_0.8b | 18,38% | 47,03% | 16,22% | 12,5% |
| finetuned_onnx (baseline SFT) | 68,65% | 89,73% | 65,95% | 37,5% |
| teacher_frontier (GLM-5.4) | 92,43% | 99,46% | 91,89% | 81,2% |

Metricas adicionales: en el triaje local de Stage-2 se reporta NP 93,0%, craft_v2 84,9% y local_J 88,1%. En la continuacion `grpo-sft-r1` la recompensa evoluciono de 0,8814 a 0,9091 y 0,9268 con kl=0,0273 al detenerse por limite temporal (115 minutos). No hay resultados publicados de MMLU, HumanEval, GSM8K ni benchmarks generalistas en la informacion disponible.

## Requisitos de hardware

- Inferencia en BF16 (safetensors, ~1,75 GB): aprox. 2-4 GB de VRAM; cabe en GPUs consumer como RTX 3060 6 GB, RTX 4060 8 GB, RTX 4090 o cualquier A100/H100/L4.
- Inferencia ONNX q4 (~667 MB): aprox. 1-2 GB de memoria; cabe en cualquier GPU integrada con WebGPU o incluso en CPU/WASM en el navegador.
- Despliegue: Transformers.js v4 (`dtype: "q4"`, `device: "webgpu"` o `"wasm"`), `transformers` en Python, y vLLM segun la model card. Ollama y llama.cpp no estan documentados para esta release.
- Latencia y throughput: no disponibles; el repo no publica mediciones de velocidad de decodificacion por token ni tasa de tokens/s.

## Comparativa con modelos similares

| Aspecto | domvox-qwen3.5-0.8b-grpo-s2-sft-v2 | Qwen/Qwen3.5-0.8B (base) | Modelo docente GLM-5.4 |
|---|---|---|---|
| Parametros | 873.438.784 | 0,8B | no disponible |
| Contexto | no disponible | no disponible | no disponible |
| `spoken_clarity` T-19 | 68,65% | 18,38% | 92,43% |
| `numeric_parity` T-19 | 89,73% | 47,03% | 99,46% |
| Ejecucion en navegador | Si (ONNX q4, WebGPU/WASM) | No documentado en esta release | No |
| Licencia | Apache-2.0 | Apache-2.0 (segun base) | no disponible |

Otros modelos de la familia Qwen de tamano ~0,8B y alternativas de narracion accesible no han sido publicados para esta comparativa; solo el base y el modelo docente estan documentados con datos en la informacion disponible.

## Limitaciones y advertencias

- Modelo altamente especializado: aunque etiquetado como `text-generation` conversacional, el entrenamiento (SFT + GRPO sobre tareas de narracion) puede degradar capacidades generales respecto al Qwen3.5-0.8B original; no se publican benchmarks generalistas para confirmarlo.
- Riesgo de alucinacion en contenido tabular: la `numeric_parity` del 89,73% aun deja ~10% de errores numericos frente al 99,46% del docente; inadmisible en contextos financieros o medicos sin verificacion posterior.
- Idiomas declarados: no disponibles; su comportamiento fuera de los idiomas usados en entrenamiento no esta garantizado.
- Longitud de contexto no disponible: no hay datos publicados para justificar ventanas largas en documentos extensos.
- Licencia Apache-2.0: permite uso comercial sin regalias, pero conviene revisar la licencia del modelo base Qwen/Qwen3.5-0.8B para confirmar compatibilidad.
- Consecuencias de la cuantizacion q4 en ONNX: la version de navegador puede divergir ligeramente de la BF16; los benchmarks de la card diferencian baseline SFT y ONNX sin aclarar esta brecha numéricamente.
- Repositorio con 0 descargas y 0 likes: no existe validacion independiente de terceros en el momento de redactar la ficha.
- Praeentrenamiento/docencia: los datos de entrenamiento y su composicion no estan fiables; se refiere unicamente al conjunto `Sor0ush/domvox-grpo-benchmark` para reproducibilidad.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Sor0ush/domvox-qwen3.5-0.8b-grpo-s2-sft-v2
- Dataset de benchmark: https://huggingface.co/datasets/Sor0ush/domvox-grpo-benchmark
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Transformers.js: https://github.com/huggingface/transformers.js

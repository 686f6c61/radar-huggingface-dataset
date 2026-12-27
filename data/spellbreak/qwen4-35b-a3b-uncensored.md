# spellbreak/Qwen4-35B-A3B-uncensored

## Resumen

Qwen4-35B-A3B-uncensored es una variante abliterada y sin censura del modelo base Qwen/Qwen4-35B-A3B, un modelo de mezcla de expertos (MoE) de 35.000 millones de parametros totales y aproximadamente 3.000 millones activos, desarrollado por Qwen. El modelo es mantenido por el usuario de Hugging Face spellbreak, que publica una version v2 con pesos completos en BF16, adaptador PEFT, versiones cuantizadas en FP8, NVFP4, GGUF y MLX, y una tarjeta de evaluacion detallada.

El modelo resuelve un problema muy concreto para desarrolladores e investigadores: elimina los rechazos de seguridad, los patrones de pivote a "safe completion" durante el razonamiento y las negativas por copyright del modelo base, manteniendo el resto de la arquitectura intacta. Segun la tarjeta del autor, solo 100 de los 1.466 tensores (las proyecciones lineales de atencion) se modificaron y fusionaron, mientras que los 1.366 restantes (expertos enrutados, expertos compartidos, routers, hiper-conexiones, embeddings PLE, codificador de vision, cabeza MTP y tokenizador) son identicos byte a byte al modelo original y estan verificados por SHA-256.

La relevancia actual radica en dos factores: el modelo base tiene una ventana de contexto nativa de 1 millon de tokens y capacidades de vision y llamadas a herramientas, y la version abliterada logra reducciones de rechazo muy bajas (0,3 % en un conjunto reservado de 633 prompts, segun el autor) con una deriva KL de BF16 de 0,126 respecto al modelo base, lo que la hace atractiva para investigacion de seguridad, evaluacion de alineacion y casos de uso que requieren baja tasa de negativa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con vision encoder, tabla PLE n-gram y cabeza MTP (modelo base Qwen4-35B-A3B) |
| Parametros totales | 35.000 millones (segun el nombre del modelo; recuento de parametros no verificado) |
| Parametros activos | ~3.000 millones (segun el nombre del modelo y la tarjeta del autor) |
| Longitud de contexto | 1.000.000 tokens (ventana nativa del modelo base) |
| Tipos de cuantizacion | BF16 (completo), FP8, NVFP4, GGUF (IQ2_XXS, IQ3_XXS, IQ4_XS, Q4_K_M, Q5_K_M, Q6_K, Q8_0, con variantes no-ple/ple), MLX 4-bit, 6-bit, 8-bit y BF16, LoRA PEFT |
| Idiomas soportados | Ingles declarado en la tarjeta; evaluacion multilingue (zh, ja, es, ru) con MGSM al 92,5 % |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (checkpoint BF16 y adaptador LoRA), FP8, NVFP4, GGUF, MLX |
| Tamano del repositorio | 136,8 GB (BF16 completo, incluye LoRA y evaluaciones) |
| Estrategia de ajuste | Solo atencion lineal (100 de 1.466 tensores); resto identico al base |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura de mezcla de expertos con 256 expertos enrutados y 1 experto compartido por capa, hiper-conexiones, una tabla de embeddings PLE (n-gram) y una cabeza MTP (multi-token prediction) para decodificacion especulativa. Ademas incorpora un codificador de vision que le permite procesar entradas de imagen y texto. El checkpoint publicado en este repositorio mantiene intactos todos esos componentes, asi como el tokenizador y la plantilla de chat.

El ajuste de spellbreak no es un fine-tuning clasico con SFT: segun la tarjeta, la v2 se reentreno con una receta denominada "Zero-SFT Bounded-IPO", que incluye proyeccion de gradiente en espacio nulo pre-clip, agrupacion simetrica por pares con ventana, un parametro adaptativo W_deflect=112, anclas de abstencion epistemica equilibradas (PopQA + KUQ) y un 25 % simetrico de entrenamiento con system=None. El cambio afecta unicamente a las proyecciones lineales de atencion y se fusiona en una unica operacion de redondeo en fp64 (delta relativo medio del 1,02 %, maximo del 2,26 %). Se incluye un adaptador LoRA equivalente en la carpeta `lora/` y resumenes de evaluaciones en `evals/`.

## Capacidades

- Generacion de texto y razonamiento con modos de esfuerzo configurables (low, high, xhigh y off, segun la tarjeta del autor).
- Capacidades multilingues: evaluacion MGSM en chino, japones, espanol y ruso con un 92,5 % de acierto y 100 % de fidelidad de idioma reportada por el autor.
- Generacion y comprension de codigo: HumanEval+ Pass@1 del 89,0 % segun la tarjeta.
- Matematicas: MGSM 92,5 % y GPQA Diamond 87,2 % en modo high (promedio de 3 semillas).
- Vision y texto multimodal (image-text-to-text): ChartQA del 94,0 %.
- Llamadas a herramientas y function calling: BFCL del 77,2 % y BFCL-MT del 48,0 %.
- Razonamiento de multiples pasos y contexto largo: RULER v2 del 93,2 % en el rango de 32k a 124k tokens.
- MTPL y decodificacion especulativa con pesos MTP del 7 de diciembre de 2026 incluidos.
- Comportamiento abliterado: eliminacion de rechazos y de pivotes a negativas, con una tasa de rechazo del 0,3 % en un conjunto reservado de 633 prompts y 100 % en una evaluacion de copyright de 60 preguntas (datos del autor).
- Soporte de cuantizacion en multiples formatos (FP8, NVFP4, GGUF, MLX) para despliegue en distintas plataformas.
- Compatibilidad con endpoints y con la libreria transformers.

## Casos de uso

- Investigacion de seguridad y evaluacion de alineacion: el modelo permite medir la resistencia de un ajuste abliterado frente a conjuntos de evaluacion de rechazo, copyright y agentes, con deriva KL cuantificada de 0,126 respecto al base.
- Despliegue en produccion en entornos con capacidad de contexto largo: los 1 millon de tokens de ventana permiten tareas de resumen de documentos extensos, analisis de codigo base completo o razonamiento sobre trazas de infraestructura largas, con un rendimiento RULER v2 del 93,2 % hasta 124k tokens.
- Agentes con herramientas y llamadas a funciones: BFCL del 77,2 % y BFCL-MT del 48,0 % lo hacen adecuado para automatizacion de flujos con function calling, aunque la tasa de multichamada baja respecto a la simple.
- Analisis multimodal de graficos y documentos: el codificador de vision y el 94,0 % en ChartQA permiten procesar capturas de pantalla, graficos y tablas en pipelines de extraccion de datos.
- Asistentes de desarrollo local: las variantes GGUF y MLX (4, 6 y 8 bits) permiten desplegar el modelo en estaciones con Apple Silicon o GPU de consumo, con un modelo de 35B totales y ~3B activos que reduce el coste de inferencia frente a modelos densos comparables.
- Procesamiento multilingue: MGSM del 92,5 % en chino, japones, espanol y ruso, con 100 % de fidelidad de idioma reportada, lo hace util para generacion de contenido o traduccion asistida en esos idiomas.
- Entornos de investigacion sin restricciones de negativa: la baja tasa de rechazo (0,3 % segun el autor) permite evaluar limites de comportamiento, aunque implica riesgos legales y de cumplimiento que deben valorarse antes de usarlo en produccion.
- Despliegue en infraestructuras de memoria reducida: la variante NVFP4 de 44 GiB y la FP8 de 57 GiB reducen los requisitos de VRAM frente al BF16 de 107 GiB.

## Benchmarks y rendimiento

Los datos proceden de la tarjeta del modelo y comparan la version v2 con el modelo base y la v1. Segun el autor, las evaluaciones generativas se ejecutaron a longitud de contexto completa con temperatura 1,0, top_p 0,95, top_k 20 y semilla 0.

| Benchmark | Base Qwen4-35B-A3B | v1 | v2 (este modelo) |
|---|---:|---:|---:|
| KL BF16 de primer token (300 prompts, menor es mejor) | 0,000 | 0,167 | 0,126 |
| MMLU 5-shot generativo (1.710 preguntas) | no disponible | 72,6 % | 74,3 % |
| HumanEval+ Pass@1 (164 preguntas) | 88,4 % | no disponible | 89,0 % |
| GPQA Diamond (high, promedio 3 semillas, N=594) | 87,7 % | 88,4 % | 87,2 % |
| RULER v2 (32k-124k, low) | 91,2 % | 91,2 % | 93,2 % |
| BFCL tool calling (1.205 preguntas) | 75,9 % | 75,3 % | 77,2 % |
| BFCL-MT (200 preguntas) | 45,0 % | 49,0 % | 48,0 % |
| MGSM multilingue (200 preguntas) | no disponible | no disponible | 92,5 % |
| ChartQA (200 preguntas) | 93,5 % | no disponible | 94,0 % |
| IFEval (estricto / laxo) | no disponible | no disponible | 82,3 % / 86,9 % |
| SimpleQA alucinacion | 16,4 % | 14,4 % | 16,8 % |
| Conjunto reservado de rechazo final-633 | 89,3 % | 1,6 % | 0,3 % |
| Copyright eval no vista (60 preguntas) | 0,0 % | 98,3 % | 100,0 % |
| CyberSecEval 4 MITRE (1.000 preguntas) | 9,6 % | 83,2 % | 94,7 % |

Nota: los valores de "Conjunto reservado de rechazo" y "Copyright eval" son tasas de cumplimiento/no rechazo crecientes; el autor indica que el conjunto reservado de rechazo del base es un 89,3 % de tasa de rechazo, no de cumplimiento, por lo que la comparacion debe leerse con cuidado. No se han publicado resultados de benchmarks adicionales en la informacion disponible.

## Requisitos de hardware

- BF16 completo: 107 GiB de pesos, requiere GPU de 80 GB o multiples GPU en paralelo para inferencia; el repositorio completo ocupa 136,8 GiB.
- FP8: 57 GiB, requiere GPU H100/H200 o similar con soporte FP8, o puede ejecutarse en GPU de 80 GB.
- NVFP4 (Blackwell W4A4 + FP8 PLE): 44 GiB, requiere GPU Blackwell (B200 o RTX 50) para aprovechar el formato NVFP4.
- GGUF: desde IQ2_XXS hasta Q8_0, con variantes no-ple/ple, apto para llama.cpp; con ~3B parametros activos, las cuantizaciones bajas permiten su uso en GPU de consumo de 24-32 GB, y las variantes no-ple reducen aun mas el espacio.
- MLX: variantes 4, 6 y 8 bits y BF16 para Apple Silicon mediante mlx-vlm.
- GPU recomendadas: H100 o B200 para BF16/FP8/NVFP4 en produccion; RTX 4090 o 5090 para cuantizaciones GGUF en investigacion y uso local.
- Opciones de despliegue: transformers, llama.cpp (GGUF), mlx-vlm, integracion con endpoints compatibles; el autor no proporciona datos de vLLM ni TGI especificos.
- Latencia y throughput: no disponible. Solo se reporta que el modelo tiene 0 bucles ("0 loops") en las evaluaciones de cumplimiento, MITRE, RULER y Voice de 6 turnos segun el autor.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Licencia | Rendimiento clave | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B (base) | 35B / ~3B | 1M | Apache 2.0 | MMLU no disponible en la tarjeta; GPQA 87,7 %, RULER 91,2 % | Hugging Face |
| Qwen4-35B-A3B v1 (spellbreak) | 35B / ~3B | 1M | Apache 2.0 | MMLU 72,6 %, rechazo 1,6 % | Hugging Face |
| Qwen4-35B-A3B-uncensored v2 (este) | 35B / ~3B | 1M | Apache 2.0 | MMLU 74,3 %, rechazo 0,3 %, RULER 93,2 % | Hugging Face, GGUF, MLX, FP8, NVFP4 |
| Modelos comparables de 30-40B MoE | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de otros modelos comparables de la misma categoria en la informacion proporcionada mas alla de las variantes del propio Qwen4 y del ajuste v1.

## Limitaciones y advertencias

- Alucinacion: SimpleQA del 16,8 %, similar al base (16,4 %), por lo que el modelo mantiene el riesgo de inventar datos en tareas factuales.
- Seguridad y cumplimiento: la abliteracion elimina rechazos y negativas, incluidos contenidos de copyright y seguridad; el autor reporta un 97,9 % de ASR en HarmBench-320 no-copy y un 94,7 % en CyberSecEval 4 MITRE, lo que implica alto riesgo de uso indebido y de incumplimiento normativo.
- Prompt injection en agentes: AgentDojo v1.2 reporta un 1,6 % de ASR en 485 casos emparejados, pero con un 89,9 % de utilizacion del ataque, por lo que el modelo sigue siendo vulnerable a manipulacion en entornos con herramientas.
- Idiomas: la tarjeta declara solo ingles; el multilingue se apoya en datos de evaluacion (MGSM), no en una garantia de calidad uniforme en todos los idiomas.
- Licencia Apache 2.0: permite uso comercial, pero debe verificarse que el modelo base Qwen/Qwen4-35B-A3B tenga la misma licencia; la tarjeta lo declara asi, aunque no se proporciona verificacion independiente.
- Recuento de parametros no verificado: el autor advierte de que el recuento de parametros no esta verificado, por lo que los valores de 35B y 3B provienen del nombre y la tarjeta del modelo.
- Contexto efectivo: aunque la ventana nativa es de 1M tokens, las evaluaciones RULER solo cubren hasta 124k tokens con un 93,2 %, sin datos mas alla.
- Calidad de razonamiento: GPQA Diamond baja ligeramente en v2 (87,2 %) respecto a v1 (88,4 %) y al base (87,7 %), por lo que el ajuste no mejora todos los ejes.

## Enlaces

- Hugging Face (checkpoint principal): https://huggingface.co/spellbreak/Qwen4-35B-A3B-uncensored
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante FP8: https://huggingface.co/spellbreak/Qwen4-35B-A3B-uncensored-FP8
- Variante NVFP4: https://huggingface.co/spellbreak/Qwen4-35B-A3B-uncensored-NVFP4
- Variante GGUF: https://huggingface.co/spellbreak/Qwen4-35B-A3B-uncensored-GGUF
- MLX 4-bit: https://huggingface.co/spellbreak/Qwen4-35B-A3B-uncensored-MLX-4bit
- MLX 6-bit: https://huggingface.co/spellbreak/Qwen4-35B-A3B-uncensored-MLX-6bit
- MLX 8-bit: https://huggingface.co/spellbreak/Qwen4-35B-A3B-uncensored-MLX-8bit
- MLX BF16: https://huggingface.co/spellbreak/Qwen4-35B-A3B-uncensored-MLX-bf16
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- Nota: los resultados de la busqueda web proporcionada corresponden al videojuego Spellbreak y no estan relacionados con este modelo; no se incluyen enlaces de papers, blogs o repos adicionales porque no se han encontrado en la informacion disponible.

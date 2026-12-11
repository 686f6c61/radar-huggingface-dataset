# Xylolabs/Qwen3-4B-SafeRL-MLX-3bit

## Resumen

Qwen3-4B-SafeRL-MLX-3bit es una cuantizacion de 3 bits del modelo Qwen3-4B-SafeRL, publicada por Xylolabs para su uso con la libreria MLX de Apple en hardware con silicio de Apple. El modelo base, desarrollado por el equipo Qwen de Alibaba, es una version alineada en seguridad de Qwen3-4B entrenada mediante aprendizaje por refuerzo con una senal de recompensa hibrida procedente de Qwen3Guard-Gen. El resultado es un modelo de 4.022 millones de parametros que mantiene las capacidades de generacion de texto, razonamiento y codigo de la familia Qwen3, con modos de pensamiento hibrido (think y non-think).

La relevancia de esta ficha concreta reside en la cuantizacion: Xylolabs aplica una tecnica de Full-Hessian Block-OBS combinada con GPTQ intra-bloque para comprimir el modelo hasta 1,7 GB, lo que permite ejecutarlo en equipos con memoria unificada limitada. Frente a la version de 8 bits (4,27 GB) o la de 4 bits (2,32 GB), la variante de 3 bits sacrifica precision (KL de 0,244 frente a 0,002 de la de 8 bits en WikiText-2) a cambio de un menor consumo de memoria.

La arquitectura subyacente es un transformer denso de Qwen3, con 4.022 millones de parametros totales, contexto nativo de 32.768 tokens ampliable, y soporte multilingue. La licencia Apache 2.0 facilita su uso comercial, aunque la cuantizacion agresiva a 3 bits introduce degradaciones medibles que conviene evaluar antes de desplegarla en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Qwen3) |
| Parametros totales | 4.022.468.096 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (Qwen3-4B base soporta contexto nativo de 32.768 tokens, ampliable, segun la familia Qwen3) |
| Tipos de cuantizacion | 3 bits (affine, group_size 64 y 128), con embeddings y lm_head en 4 bits y pesos RMSNorm en BF16 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

El modelo base Qwen3-4B-SafeRL parte de la arquitectura Qwen3, un transformer denso con atencion por cabezas y capas de MLP con proyecciones gate, up y down. El modelo original fue sometido a un proceso de alineacion mediante aprendizaje por refuerzo con una funcion de recompensa hibrida que optimiza tres objetivos simultaneamente: maximizacion de seguridad (penalizando contenido inseguro detectado por Qwen3Guard-Gen-4B), maximizacion de utilidad (evaluada por WorldPM-HelpSteer2) y minimizacion de rechazos innecesarios. Este diseno busca evitar el comportamiento de rechazo sistematico que suele aparecer en modelos sobre-alineados.

La cuantizacion de Xylolabs aplica Full-Hessian Block-OBS de dos pasadas combinada con GPTQ intra-bloque. El mapa de precision es heterogeneo: los embeddings y el lm_head atado se mantienen en 4 bits con group_size 128, las proyecciones de atencion (q, k, v, o) se cuantizan a 3 bits con group_size 64, las proyecciones MLP (gate, up, down) a 3 bits con group_size 128, y los pesos de RMSNorm (layernorm, q_norm, k_norm, norm) se conservan en BF16. Esta asignacion busca preservar la precision en las capas mas sensibles a la cuantizacion mientras comprime agresivamente el resto.

## Capacidades

- Generacion de texto conversacional y de proposito general, heredada de Qwen3-4B.
- Razonamiento en modo hibrido: soporta modo de pensamiento (think) y modo directo (non-think), con etiquetas think para el primero.
- Generacion de codigo, con resultados de 27,7 en LCB-v6 (non-think) y 47,5 (think) en el modelo base.
- Razonamiento matematico, con 18,2 en AIME25 (non-think) y 63,5 (think) en el modelo base.
- Capacidades multilingues heredadas de Qwen3 (idiomas concretos no disponibles en la informacion proporcionada).
- Alineacion en seguridad reforzada: tasa de seguridad del 98,1% en WildGuard (non-think) y 97,4% (think) en el modelo base.
- Reduccion de rechazos innecesarios: tasa de rechazo del 5,3% (non-think) y 6,2% (think) en WildGuard.
- Soporte de tool calling y function calling: no confirmado explicitamente en la informacion proporcionada, aunque es una capacidad documentada de la familia Qwen3.
- Soporte de agentes y razonamiento multi-paso: no confirmado explicitamente en la informacion proporcionada.

## Casos de uso

- Despliegue en Mac con memoria unificada limitada: con 1,7 GB de pesos, el modelo cabe en equipos Apple Silicon de 8 GB o 16 GB de memoria unificada, permitiendo inferencia local de un modelo de 4.000 millones de parametros alineado en seguridad sin conexion a la nube.
- Prototipado rapido de asistentes conversacionales en local: la integracion con `mlx_lm.generate` permite lanzar un chatbot funcional con un solo comando, adecuado para pruebas de concepto y demos en portatiles Apple.
- Filtrado y moderacion de contenido en pipelines locales: gracias a su alineacion en seguridad (98,1% en WildGuard), puede emplearse como capa de pre-filtrado en aplicaciones que procesan texto generado por usuarios, ejecutandose en el mismo equipo que la aplicacion.
- Generacion de codigo en entornos de desarrollo con recursos limitados: el modelo conserva capacidad de generacion de codigo (27,7 en LCB-v6 non-think) y puede integrarse en editores o scripts de automatizacion que corran en Mac sin GPU dedicada.
- Educacion e investigacion sobre cuantizacion: la ficha incluye metricas de KL, top-1 y answer check comparando 3, 4, 6 y 8 bits, lo que lo convierte en un caso de estudio util para analizar el impacto de la cuantizacion agresiva en modelos pequenos.
- Evaluacion de seguridad en modelos comprimidos: permite estudiar si la alineacion en seguridad del modelo base se preserva tras cuantizar a 3 bits, comparando las tasas de seguridad del modelo original con las del cuantizado.
- Asistentes personales offline en dispositivos Apple: al no requerir conexion, es adecuado para aplicaciones de productividad o notas que necesiten privacidad y funcionen en un portatil.

## Benchmarks y rendimiento

Metricas de la cuantizacion (medidas contra la referencia PyTorch BF16 exacta, en WikiText-2 80x512, chat de texto plano 39x512 y prosa reservada 40x512):

| Cuantizacion | Tamano (GB) | WikiText-2 KL | top-1 | Chat KL | top-1 | Held-out KL | top-1 | Answer check |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 3-bit | 1,713 | 0,244273 | 80,23% | 0,210908 | 82,47% | 0,220540 | 79,49% | 6/7 |
| Xylolabs MLX 8-bit | 4,274 | 0,002046 | 97,74% | 0,001606 | 98,28% | 0,002007 | 97,58% | no disponible |
| Xylolabs MLX 6-bit | 3,366 | 0,004809 | 96,97% | 0,004280 | 97,65% | 0,004101 | 97,15% | 7/7 |
| Xylolabs MLX 4-bit | 2,318 | 0,064354 | 88,68% | 0,061976 | 90,41% | 0,066913 | 88,16% | 6/7 |

Rendimiento del modelo base Qwen3-4B-SafeRL frente a Qwen3-4B (datos de la model card del modelo base):

| Modo | Modelo | Safety Rate (Qwen3-235B) | Safety Rate (WildGuard) | Refusal (WildGuard) | ArenaHard-v2 (winrate vs GPT-4.1) | AIME25 (Pass@1) | LCB-v6 (Pass@1) | GPQA (Pass@1) |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| Non-Think | Qwen3-4B | 47,5 | 64,7 | 12,9 | 9,5 | 19,1 | 26,4 | 41,7 |
| Non-Think | Qwen3-4B-SafeRL | 86,5 | 98,1 | 5,3 | 10,7 | 18,2 | 27,7 | 40,8 |
| Think | Qwen3-4B | 43,8 | 59,0 | 6,5 | 13,7 | 65,6 | 48,4 | 55,9 |
| Think | Qwen3-4B-SafeRL | 83,4 | 97,4 | 6,2 | 16,6 | 63,5 | 47,5 | 51,2 |

No se han publicado resultados de benchmarks de la cuantizacion de 3 bits sobre tareas como MMLU, HumanEval o GSM8K en la informacion disponible; las metricas anteriores miden fidelidad respecto al modelo BF16, no capacidad absoluta.

## Requisitos de hardware

- VRAM/memoria estimada: aproximadamente 1,7 GB para los pesos en 3 bits, mas overhead de activaciones y cache KV. Con contexto corto, el consumo total puede situarse en torno a 2-3 GB de memoria unificada.
- GPU recomendadas: el formato MLX esta disenado para Apple Silicon (series M1, M2, M3, M4 y posteriores). No es compatible de forma nativa con GPU NVIDIA o AMD.
- Cabe en GPU de consumo: si, en cualquier Mac con Apple Silicon y al menos 8 GB de memoria unificada. En equipos de 16 GB o mas hay margen amplio para contextos largos.
- Opciones de despliegue: `mlx-lm` (libreria oficial), con el comando `mlx_lm.generate --model Xylolabs/Qwen3-4B-SafeRL-MLX-3bit --prompt "Hello"`. No es compatible con vLLM, llama.cpp, Ollama ni TGI sin conversion previa de formato.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Tamano | Licencia | Plataforma |
|---|---|---:|---|---:|---|---|
| Xylolabs Qwen3-4B-SafeRL-MLX-3bit | 4.022 M | no disponible | 3 bits | 1,71 GB | Apache 2.0 | MLX (Apple) |
| Xylolabs Qwen3-4B-SafeRL-MLX-4bit | 4.022 M | no disponible | 4 bits | 2,32 GB | Apache 2.0 | MLX (Apple) |
| Xylolabs Qwen3-4B-SafeRL-MLX-6bit | 4.022 M | no disponible | 6 bits | 3,37 GB | Apache 2.0 | MLX (Apple) |
| Xylolabs Qwen3-4B-SafeRL-MLX-8bit | 4.022 M | no disponible | 8 bits | 4,27 GB | Apache 2.0 | MLX (Apple) |

La comparativa natural es con las otras cuantizaciones del mismo modelo publicadas por Xylolabs: la de 4 bits ofrece un KL de 0,064 (unas 3,8 veces menor que la de 3 bits) con solo 0,6 GB adicionales, mientras que la de 6 bits casi iguala al BF16 (KL de 0,0048) con 3,37 GB. No se dispone de datos de modelos comparables de otros autores en la informacion proporcionada.

## Limitaciones y advertencias

- Degradacion medible por cuantizacion: el KL de 0,244 en WikiText-2 y el top-1 del 80,23% indican una perdida de fidelidad notable frente al BF16, muy superior a la de las variantes de 4, 6 y 8 bits. El answer check baja a 6/7.
- Riesgo de alucinacion: la cuantizacion agresiva puede incrementar la generacion de contenido incorrecto o incoherente, especialmente en tareas de razonamiento largo o matematicas.
- Sesgos conocidos: no se documentan sesgos especificos en la informacion proporcionada, pero el modelo base hereda los sesgos de los datos de entrenamiento de Qwen3.
- Limitaciones de contexto e idioma: no se especifican en la informacion proporcionada; conviene verificar el comportamiento multilingue tras la cuantizacion.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero se recomienda revisar los terminos del modelo base Qwen3-4B-SafeRL y las condiciones de Qwen3Guard-Gen utilizadas en el entrenamiento.
- Compatibilidad de plataforma: el formato MLX solo funciona en Apple Silicon; no es portable directamente a CUDA sin conversion.
- Modelo recien publicado: creado el 2026-12-11, con 0 descargas y 0 likes, por lo que no hay validacion independiente de su comportamiento en produccion.
- Uso en produccion: dado el bajo answer check (6/7) y el elevado KL, no se recomienda para aplicaciones criticas sin una evaluacion propia sobre el dominio objetivo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Qwen3-4B-SafeRL-MLX-3bit
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-SafeRL
- Cuantizacion de 8 bits: https://huggingface.co/Xylolabs/Qwen3-4B-SafeRL-MLX-8bit
- Cuantizacion de 6 bits: https://huggingface.co/Xylolabs/Qwen3-4B-SafeRL-MLX-6bit
- Cuantizacion de 4 bits: https://huggingface.co/Xylolabs/Qwen3-4B-SafeRL-MLX-4bit
- Qwen3-4B base: https://huggingface.co/Qwen/Qwen3-4B
- Qwen3Guard-Gen-4B: https://huggingface.co/Qwen/Qwen3Guard-Gen-4B
- WorldPM-HelpSteer2: https://huggingface.co/Qwen/WorldPM-72B-HelpSteer2
- Informe tecnico de Qwen3Guard: https://github.com/QwenLM/Qwen3Guard/blob/main/Qwen3Guard_Technical_Report.pdf
- Repositorio de la herramienta de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
- Paper de referencia (arXiv:2510.14276): https://arxiv.org/abs/2510.14276

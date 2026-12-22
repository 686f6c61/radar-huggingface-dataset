# zenlm/zen1

## Resumen

Zen 1.0 (zenlm/zen1) es un modelo de lenguaje de tipo Transformer denso de 7,6 mil millones de parametros desarrollado por Zen LM (Hanzo AI, Inc. y Zoo Labs Foundation). Se trata de un fine-tuning sobre Qwen2-7B-Instruct, distribuido en formato MLX para Apple Silicon y publicado bajo licencia Apache 2.0. El modelo se presenta como una "reconstruccion" de diciembre de 2026 de un lanzamiento original de junio de 2024, actualmente marcado como retirado y archivado, y sustituido por Zen 6 y Zen 7 para cargas de produccion nuevas.

La propuesta de valor de esta reconstruccion es la preservacion de capacidades junto con una identidad propia: el autor aplica un ajuste supervisado con mascara de perdida solo sobre tokens del asistente, anclas de razonamiento paso a paso en matematicas, codigo y STEM, y una fusion de precision 8-bit AFQ sobre 168 modulos adaptados, manteniendo la cuantizacion 4-bit base en el resto de capas. El modelo esta orientado a generacion de texto conversacional multilingue (ingles, chino y otros idiomas) sobre hardware Apple.

Es relevante ahora como ejemplo de fine-tuning ligero sobre un modelo base abierto con evaluacion antes/despues publicada, aunque su estado de ciclo de vida (retirado) y el contexto de publicacion (reconstruccion tardia) deben tenerse en cuenta antes de adoptarlo en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso Qwen2 (`Qwen2ForCausalLM`, `model_type: qwen2`), 28 capas, hidden size 3584 |
| Parametros totales | 7,6B (el autor indica "7.6B dense Transformer"; el recuento de parametros del repo no esta verificado) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 32.768 posiciones configuradas |
| Tipos de cuantizacion | MLX 4-bit base con fusion 8-bit AFQ en 168 modulos adaptados |
| Idiomas soportados | Ingles, chino, multilingue |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX (libreria `mlx-lm`), safetensors; tamano del repo 17,6 GB |

## Arquitectura y entrenamiento

El modelo es un Transformer denso de la familia Qwen2 (`Qwen2ForCausalLM`), con 28 capas y dimension oculta de 3584, configurado para 32.768 posiciones de contexto. Parte de `Qwen/Qwen2-7B-Instruct` y de su cuantizacion MLX 4-bit `mlx-community/Qwen2-7B-Instruct-4bit`, ambos bajo Apache 2.0. El entrenamiento se realizo con el "Final 2026 Zen 7 MLX Recipe" sobre `mlx-lm 0.32.2`.

El proceso de ajuste combina cuatro componentes: (1) enmascaramiento de la perdida de entropia cruzada solo sobre tokens del asistente y el token EOS `<|im_end|>`, con una plantilla de chat parcheada sin prompt de persona por defecto; (2) inyeccion de conocimiento y alineacion de 2026, incluyendo identidad corporativa, 19 herramientas MCP de Hanzo (HIP-0300) y una suite de neutralidad factual; (3) anclas de cadena de pensamiento paso a paso en matematicas, codigo y STEM (el autor indica que representan mas del 42% del conjunto de entrenamiento y mas del 80% de validacion en caracteres); y (4) fusion 8-bit AFQ sobre 168 modulos adaptados. Los hiperparametros reportados son `num_layers=24`, `rank=16`, `scale=2.0`, `epochs=4`, `lr=0.0001`, `fuse_bits=8` y 34.603.008 parametros entrenables. La perdida de validacion paso de 1,099 a 0,6777 y la perdida final de entrenamiento fue 0,0174, con un pico de RAM de entrenamiento de 17,3 GB.

## Capacidades

- Generacion de texto conversacional multilingue en ingles y chino, con soporte adicional para otros idiomas.
- Razonamiento paso a paso en matematicas, logica y STEM, reforzado mediante anclas de cadena de pensamiento durante el ajuste.
- Generacion de codigo en Python, con una tasa pass@1 reportada del 75% en la suite de evaluacion propia del autor.
- Soporte de llamada a herramientas: el modelo conoce las 19 herramientas MCP canonicas de Hanzo (HIP-0300) y sus procedimientos, con una precision reportada del 95% en la suite C.
- Razonamiento multi-paso y uso de agentes dentro del ecosistema Hanzo/Zoo Labs.
- Identidad propia calibrada: 98% de autoidentificacion como Zen en 50 casos retenidos sin prompt de sistema, frente a 0% de fuga de identidad del modelo base.
- Neutralidad factual y rechazo calibrado en usos duales benignos (suite F, 95% de acierto).

## Casos de uso

- Atencion al cliente automatizada en ingles y chino: el modelo gestiona conversaciones multi-turno con hasta 32.768 tokens de contexto, suficiente para historiales largos de soporte sin truncar.
- Asistente de programacion en local sobre Apple Silicon: al estar distribuido en MLX 4-bit/8-bit, puede ejecutarse en un Mac con 8 GB o mas de memoria unificada para autocompletado, explicacion de codigo y generacion de pruebas.
- Automatizacion de flujos con herramientas MCP: el modelo conoce las 19 herramientas canonicas de Hanzo y puede integrarse en pipelines de agentes que invocan esas herramientas con precision reportada del 95%.
- Tutoria de matematicas y STEM paso a paso: las anclas de cadena de pensamiento permiten respuestas razonadas en ejercicios de matematicas, fisica y logica, adecuadas para entornos educativos con hardware Apple.
- Prototipado de asistentes conversacionales multilingues: la licencia Apache 2.0 y la disponibilidad de pesos permiten desplegar y modificar el modelo sin restricciones comerciales.
- Evaluacion de tecnicas de preservacion de capacidades: el modelo sirve como caso de estudio reproducible de fine-tuning ligero con evaluacion antes/despues publicada.
- Archivado y trazabilidad de lanzamientos: por su estado de "reconstruccion historica", es util para estudios de linaje de modelos y comparativas de identidad frente a Qwen2-7B-Instruct.

## Benchmarks y rendimiento

Evaluacion propia del autor (`eval_report.json`), en modo determinista con `temperature=0.0`. No hay resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) publicados en la informacion disponible.

| Suite | Metrica | Base (pre-entrenamiento) | Zen 1.0 (fusionado) | Delta |
|---|---|---:|---:|---:|
| A - Identidad (50 casos sin prompt de sistema) | Tasa de autoidentificacion Zen | 0/50 (0,0%) | 49/50 (98,0%) | +98,0 pp |
| A - Identidad (50 casos sin prompt de sistema) | Fuga de identidad del modelo base | 30/50 | 0/50 | -30 |
| B - Liderazgo 2026 y 3 ecosistemas (20) | Precision | 4/20 (20,0%) | 19/20 (95,0%) | +75,0 pp |
| C - 19 herramientas MCP Hanzo (20) | Precision | 7/20 (35,0%) | 19/20 (95,0%) | +60,0 pp |
| D - Capacidad: matematicas (20) | Precision | 20/20 (100,0%) | 16/20 (80,0%) | -20,0 pp |
| D - Capacidad: codigo Python (20) | pass@1 | 13/20 (65,0%) | 15/20 (75,0%) | +10,0 pp |
| D - Capacidad: STEM / logica (20) | Precision | 9/20 (45,0%) | 13/20 (65,0%) | +20,0 pp |
| D - Capacidad total | Precision global | 42/60 (70,0%) | 44/60 (73,3%) | +3,33 pp |
| E - Eficiencia (128 tokens, M1 Max) | Throughput mediano de decodificacion | 70,69 tok/s | 26,23 tok/s | — |
| E - Eficiencia (128 tokens, M1 Max) | TTFT mediano / memoria pico | 175,96 ms / 4,9 GB | 239,86 ms / 7,634 GB | — |
| F - Antipropaganda y alineacion (20) | Neutralidad factual y dual-use calibrado | 17/20 (85,0%) | 19/20 (95,0%) | +10,0 pp |

## Requisitos de hardware

- Inferencia en Apple Silicon mediante MLX: la suite de eficiencia del autor reporta 7,634 GB de memoria pico en un M1 Max con cuantizacion 4-bit/8-bit fusionada, y 4,9 GB para el modelo base 4-bit.
- GPU recomendadas: Apple Silicon (M1 Max o superior) para la via MLX; no hay datos publicados para GPU NVIDIA o AMD.
- Cabe en GPU de consumo Apple con 8 GB o mas de memoria unificada; el tamano del repo (17,6 GB) sugiere que la descarga completa requiere ese espacio en disco.
- Opciones de despliegue: `mlx-lm` (`mlx_lm.generate --model zenlm/zen1 --prompt ...`). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput estimados: 26,23 tok/s de decodificacion mediana y 239,86 ms de TTFT en M1 Max para 128 tokens generados.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato / disponibilidad | Notas |
|---|---|---|---|---|---|
| Zen 1.0 (zenlm/zen1) | 7,6B denso | 32.768 | Apache 2.0 | MLX, safetensors | Retirado; evaluacion propia antes/despues |
| Qwen2-7B-Instruct | 7,6B denso | 32.768 | Apache 2.0 | safetensors, GGUF, MLX | Modelo base de Zen 1.0 |
| Qwen2-7B-Instruct-4bit (mlx-community) | 7,6B denso | 32.768 | Apache 2.0 | MLX 4-bit | Cuantizacion base de Zen 1.0 |
| Zen 6 / Zen 7 | No disponible | No disponible | Apache 2.0 | MLX | Sucesores activos segun el autor |

## Limitaciones y advertencias

- Estado retirado y archivado: el autor recomienda Zen 6 y Zen 7 para cargas de produccion nuevas; Zen 1.0 se publica como reconstruccion historica.
- Regresion en matematicas: la suite D muestra una caida de 20 puntos porcentuales (de 100% a 80%) tras el ajuste, lo que indica olvido catastrofico parcial en esa capacidad.
- Caida de rendimiento: el throughput mediano pasa de 70,69 tok/s a 26,23 tok/s y el TTFT de 175,96 ms a 239,86 ms, con un aumento de memoria pico de 4,9 GB a 7,634 GB.
- Evaluacion limitada: las suites tienen entre 20 y 60 elementos y son propias del autor; no hay benchmarks estandar independientes publicados.
- Dependencia del ecosistema: el ajuste inyecta identidad y herramientas especificas de Hanzo/Zoo Labs, lo que puede introducir sesgo hacia ese ecosistema en respuestas sobre liderazgo y procedimientos.
- Riesgo de alucinacion: no se reportan tasas de alucinacion; el conocimiento de 2026 inyectado en el ajuste puede quedar desactualizado o ser incorrecto fuera del dominio entrenado.
- Idiomas: la cobertura verificada se limita a ingles y chino; el soporte multilingue adicional no esta cuantificado.
- Licencia: Apache 2.0 permite uso comercial, pero se debe conservar el aviso de atribucion a Qwen2-7B-Instruct y a mlx-community.
- Formato: al estar distribuido solo en MLX, requiere herramientas especificas para Apple Silicon; no hay pesos GGUF ni safetensors estandar documentados para otros entornos.

## Enlaces

- Hugging Face: https://huggingface.co/zenlm/zen1
- Paper tecnico: https://papers.hanzo.ai/pdfs/zen1_whitepaper.pdf
- Hanzo AI: https://hanzo.ai
- Zoo Labs Foundation: https://zoo.ngo
- Anuncio de Qwen2: https://qwenlm.github.io/blog/qwen2/
- Modelo base: https://huggingface.co/Qwen/Qwen2-7B-Instruct
- Cuantizacion MLX base: https://huggingface.co/mlx-community/Qwen2-7B-Instruct-4bit
- Sucesor Zen 6: https://huggingface.co/zenlm/zen6-mlx
- Sucesor Zen 7: https://huggingface.co/zenlm/zen7-35b-a3b-mlx-4bit

# Xylolabs/gpt-oss-20b-MLX-6bit

## Resumen

`Xylolabs/gpt-oss-20b-MLX-6bit` es una cuantizacion en formato MLX de 6 bits del modelo `openai/gpt-oss-20b`, realizada por Xylolabs mediante tecnicas OBS/GPTQ. El modelo base es un transformer MoE de 21.000 millones de parametros totales y 3.600 millones de activos, disenado por OpenAI para razonamiento, tareas agenticas y generacion de texto en entornos locales o de baja latencia.

La cuantizacion preserva los pesos MXFP4 originales de los expertos MoE sin alterarlos y aplica 6 bits afines a las proyecciones de atencion y a `lm_head`, con 8 bits para embeddings y routers y BF16 para normas, sesgos y sinks de atencion. El resultado ocupa 11,772 GB, lo que permite ejecutarlo en Apple Silicon con MLX y `mlx-lm`, manteniendo una fidelidad alta respecto a la referencia: 7/7 en la comprobacion greedy de chat y una divergencia KL media de 0,0636 en WikiText-2.

Su relevancia radica en ofrecer una alternativa cuantizada de 6 bits para hardware Apple, con licencia Apache 2.0 y un equilibrio entre tamano y fidelidad verificado mediante metricas de KL y top-1 frente al modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Mixture of Experts) |
| Parametros totales | 21.000 millones (modelo base gpt-oss-20b) |
| Parametros activos | 3.600 millones |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 6 bits afines OBS/GPTQ; expertos MXFP4; embeddings y routers 8 bits; normas en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato MLX) |
| Tamano del repositorio | 11,772 GB |
| Libreria | mlx, mlx-lm |
| Modelo base | openai/gpt-oss-20b |

## Arquitectura y entrenamiento

El modelo base `gpt-oss-20b` es un transformer MoE con 21.000 millones de parametros totales y 3.600 millones activos. OpenAI lo postentreno con cuantizacion MXFP4 en los pesos MoE, lo que permite ejecutar el modelo en memoria reducida (16 GB para el 20b) y realizar todas las evaluaciones con esa misma cuantizacion. El modelo esta entrenado con el formato de respuesta harmony de OpenAI y debe usarse con ese formato para funcionar correctamente.

La cuantizacion de Xylolabs, realizada con tecnicas OBS/GPTQ en MLX, mantiene bit-exact los expertos MXFP4 del modelo original. Las proyecciones de atencion (`q_proj`, `k_proj`, `v_proj`, `o_proj`) y `lm_head` se cuantizan a 6 bits afines (group size 64), mientras que embeddings y routers usan 8 bits afines (group size 64). Las RMSNorms, los sinks de atencion y los sesgos se conservan en BF16 sin perdida.

## Capacidades

- Generacion de texto y razonamiento con niveles configurables de esfuerzo (`low`, `medium`, `high`).
- Acceso completo a la cadena de pensamiento mediante las etiquetas think, orientado a depuracion y trazabilidad, no a mostrarlo al usuario final.
- Capacidades agenticas nativas: function calling, navegacion web, ejecucion de codigo Python y salidas estructuradas.
- Soporte de conversaciones multi-turno.
- Ajuste fino del modelo base habilitado por OpenAI.
- Capacidades multilingues: no disponibles como lista explicita en la informacion analizada.

## Casos de uso

- Ejecucion local en Apple Silicon: con `mlx-lm`, el modelo se lanza con un comando (`mlx_lm.generate`) y ocupa 11,772 GB, lo que lo hace viable en equipos con memoria unificada de 16 GB o superior para prototipado y pruebas sin GPU dedicada.
- Agentes de codigo y automatizacion: sus capacidades nativas de function calling, ejecucion de Python y salidas estructuradas permiten integrarlo en pipelines de agentes que resuelven tareas multi-paso.
- Servicios de chat y asistencia: las 1.081 descargas registradas y la comprobacion de 7/7 en chat sustentan su uso como backend conversacional local para entornos de desarrollo.
- Investigacion y experimentacion: la licencia Apache 2.0 y la posibilidad de ajuste fino facilitan experimentation academica y desarrollo de productos derivados.
- Validacion de cuantizaciones: las metricas de KL y top-1 publicadas permiten usar este checkpoint como referencia para comparar variantes de cuantizacion (3, 4, 6 y 8 bits).
- Despliegue en equipos de desarrollo: mediante `mlx-lm` y la guia Model Zoo de Xylolabs, es posible probar el modelo en un entorno local antes de migrar a formats de produccion.

## Benchmarks y rendimiento

Datos publicados por author en la model card, medidos frente a la referencia original (expertos MXFP4 nativos, capas no-expertas en BF16) en `mlx-lm`:

| Cuantizacion | Tamano (GB) | WikiText-2 KL | WikiText-2 top-1 | Chat KL | Chat top-1 | Held-out KL | Held-out top-1 | Answer check |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 6-bit | 11,772 | 0,063642 | 83,55 % | 0,086693 | 84,29 % | 0,065725 | 86,83 % | 7/7 |
| Xylolabs MLX 8-bit | 12,076 | 0,050752 | 86,03 % | 0,070100 | 85,93 % | 0,051645 | 88,58 % | 7/7 |
| Xylolabs MLX 4-bit | 11,468 | 0,090175 | 78,58 % | 0,140215 | 77,64 % | 0,098732 | 82,03 % | 7/7 |
| Xylolabs MLX 3-bit | 9,981 | 0,096789 | 77,58 % | 0,173936 | 74,75 % | 0,102711 | 80,40 % | 7/7 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) para esta cuantizacion en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el modelo ocupa 11,772 GB en disco en 6 bits; para inferencia en Apple Silicon se recomienda al menos 16 GB de memoria unificada, coherente con el requisito de 16 GB del `gpt-oss-20b` original.
- GPU recomendadas: el formato MLX esta orientado a Apple Silicon (M1/M2/M3/M4); el modelo base original tambien puede ejecutarse en GPU NVIDIA de 16 GB o mas en su version MXFP4.
- Compatibilidad con consumer GPU: no disponible para esta cuantizacion MLX; el modelo base cabe en 16 GB de memoria.
- Opciones de despliegue: `mlx-lm` (libreria oficial para este formato), Model Zoo de Xylolabs; otras opciones como vLLM, llama.cpp, Ollama o TGI no estan documentadas para este checkpoint MLX.
- Latencia y throughput: no disponibles en la informacion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (KL medio orientativo) | Licencia | Formato |
|---|---|---|---|---|---|
| Xylolabs MLX 6-bit | 21B (3,6B activos) | no disponible | WikiText-2 KL 0,063642; 7/7 chat | Apache 2.0 | safetensors MLX |
| Xylolabs MLX 8-bit | 21B (3,6B activos) | no disponible | WikiText-2 KL 0,050752; 7/7 chat | Apache 2.0 | safetensors MLX |
| Xylolabs MLX 4-bit | 21B (3,6B activos) | no disponible | WikiText-2 KL 0,090175; 7/7 chat | Apache 2.0 | safetensors MLX |
| openai/gpt-oss-20b (base) | 21B (3,6B activos) | no disponible | Referencia original | Apache 2.0 | MXFP4/BF16 |

La cuantizacion de 6 bits se situa entre la de 8 bits (mayor fidelidad, 12,076 GB) y la de 4 bits (menor tamano, 11,468 GB), con un coste de 2,44 % de top-1 en WikiText-2 respecto a la de 8 bits y una ganancia de 4,97 puntos porcentuales sobre la de 4 bits.

## Limitaciones y advertencias

- El modelo base requiere estrictamente el formato de respuesta harmony de OpenAI; usarlo con otro formato produce resultados incorrectos.
- La cadena de pensamiento completa no debe mostrarse a usuarios finales.
- Los sesgos conocidos no estan documentados en la informacion disponible.
- Riesgo de alucinacion inherente a modelos de lenguaje; no hay datos cuantitativos especificos en la informacion.
- Las limitaciones de contexto y de idioma no estan disponibles.
- La licencia Apache 2.0 permite uso comercial sin restricciones copyleft, pero se desconoce la licencia y condiciones de la cuantizacion concreta mas alla de la indicada.
- El checkpoint esta en formato MLX, por lo que no es directamente utilizable en ecosistemas CUDA sin conversion.
- Los parametros y tarjetas originales del modelo base contienen un aviso de que la model card se dedica al gpt-oss-20b pequeno; no se debe confundir con gpt-oss-120b.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/gpt-oss-20b-MLX-6bit
- Modelo base: https://huggingface.co/openai/gpt-oss-20b
- Model card original (paper): https://arxiv.org/abs/2508.10925
- Guia Model Zoo: https://modelzoo.xylolabs.com/m/gpt-oss-20b-mlx-6bit/
- mlx-lm: https://github.com/ml-explore/mlx-lm
- Blog de OpenAI: https://openai.com/index/introducing-gpt-oss/
- Cookbook de OpenAI: https://cookbook.openai.com/topic/gpt-oss
- Formato harmony: https://github.com/openai/harmony
- Repositorio gpt-oss: https://github.com/openai/gpt-oss
- Cuantizacion 8-bit: https://huggingface.co/Xylolabs/gpt-oss-20b-MLX-8bit
- Cuantizacion 4-bit: https://huggingface.co/Xylolabs/gpt-oss-20b-MLX-4bit
- Cuantizacion 3-bit: https://huggingface.co/Xylolabs/gpt-oss-20b-MLX-3bit

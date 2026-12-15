# Xylolabs/gpt-oss-20b-MLX-6bit

## Resumen

`Xylolabs/gpt-oss-20b-MLX-6bit` es una cuantizacion en formato MLX de 6 bits del modelo `openai/gpt-oss-20b`, desarrollada por Xylolabs mediante tecnicas OBS/GPTQ. El modelo base es un transformer MoE de OpenAI con 21.000 millones de parametros totales y 3.600 millones activos, disenado para razonamiento, tareas agenticas y uso en local o entornos especializados. Esta version cuantizada reduce el peso a 11,772 GB, lo que facilita su ejecucion en hardware Apple Silicon mediante la libreria `mlx` y `mlx-lm`.

La relevancia de esta ficha radica en que ofrece una alternativa cuantizada y ligera de un modelo open-weight con licencia Apache 2.0, manteniendo los expertos MoE en su cuantizacion nativa MXFP4 (bit-exacta respecto al original) y aplicando 6 bits a las capas de atencion y `lm_head`. El modelo conserva las capacidades del original: razonamiento configurable, chain-of-thought completo, function calling, ejecucion de codigo Python y navegacion web, todo bajo el formato de respuesta harmony de OpenAI.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos) |
| Parametros totales | 21B (modelo base) |
| Parametros activos | 3.6B (modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 6-bit affine (gs=64) para atencion y lm_head; MXFP4 nativo para expertos; 8-bit affine para embeddings y router; BF16 para RMSNorms, attention sinks y biases |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

El modelo base `openai/gpt-oss-20b` es un transformer de tipo MoE con 21.000 millones de parametros totales y 3.600 millones activos. Fue entrenado por OpenAI sobre su formato de respuesta harmony, que debe aplicarse obligatoriamente para el funcionamiento correcto del modelo. Los pesos MoE fueron postentrenados con cuantizacion MXFP4, lo que permite ejecutar el modelo en menos de 16 GB de memoria. No se dispone de datos sobre el numero de tokens de entrenamiento, composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

Esta version de Xylolabs aplica cuantizacion OBS/GPTQ sobre el modelo base: las capas de atencion (`q_proj`, `k_proj`, `v_proj`, `o_proj`) y `lm_head` se cuantizan a 6 bits afines con group size 64; `embed_tokens` y el router MoE a 8 bits afines; los expertos MoE conservan su MXFP4 nativo de forma bit-exacta; y las normalizaciones, attention sinks y biases permanecen en BF16 sin perdida. El resultado es un checkpoint de 11,772 GB en formato MLX.

## Capacidades

- Generacion de texto y razonamiento con esfuerzo configurable (bajo, medio, alto).
- Chain-of-thought completo accesible para depuracion y confianza en las salidas (no destinado a mostrarse al usuario final).
- Function calling y tool calling nativos.
- Capacidades agenticas: navegacion web, ejecucion de codigo Python y salidas estructuradas.
- Razonamiento multi-paso.
- Fine-tuning completo de parametros.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Modo de razonamiento configurable para ajustar latencia y precision.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno y aplicar el formato harmony para mantener coherencia en el dialogo, con la ventaja de ejecutarse en local sin depender de APIs externas.
- Generacion de codigo en produccion: soporta tool calling y ejecucion de Python, lo que permite integrarlo en pipelines de CI/CD para generar, revisar o ejecutar codigo de forma automatizada.
- Agentes autonomos con navegacion web: las capacidades agenticas nativas permiten construir agentes que consultan paginas web y sintetizan informacion en un flujo multi-paso.
- Razonamiento matematico y analisis tecnico: el chain-of-thought completo y el esfuerzo de razonamiento configurable lo hacen adecuado para tareas que requieren pasos intermedios verificables.
- Prototipado en Apple Silicon: al estar en formato MLX, es ideal para desarrolladores que trabajan en Mac con chip Apple y necesitan un modelo de 20B ejecutable localmente con 11,772 GB de pesos.
- Salidas estructuradas para integracion con sistemas: el soporte de structured outputs permite generar JSON u otros formatos validos para alimentar bases de datos o APIs.
- Investigacion y experimentacion con cuantizacion: al conservar los expertos en MXFP4 bit-exacto y aplicar 6 bits en atencion, sirve como referencia para estudiar el impacto de la cuantizacion en modelos MoE.

## Benchmarks y rendimiento

Los datos de la model card comparan la cuantizacion de 6 bits con las versiones de 8 y 4 bits de Xylolabs, medidos contra la referencia original (expertos MXFP4 nativos, capas no-expertas en BF16) en `mlx-lm`:

| Cuantizacion | Tamano (GB) | WikiText-2 KL | top-1 | Chat KL | top-1 | Held-out KL | top-1 | Answer check |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 6-bit | 11.772 | 0.063642 | 83.55% | 0.086693 | 84.29% | 0.065725 | 86.83% | 7/7 |
| Xylolabs MLX 8-bit | 12.076 | 0.050752 | 86.03% | 0.070100 | 85.93% | 0.051645 | 88.58% | 7/7 |
| Xylolabs MLX 4-bit | 11.468 | 0.090175 | 78.58% | 0.140215 | 77.64% | 0.098732 | 82.03% | 7/7 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 11,8 GB solo para los pesos en 6 bits; se requiere memoria adicional para el contexto y las activaciones.
- GPU recomendadas: hardware Apple Silicon (M1/M2/M3/M4) con al menos 16 GB de memoria unificada, dado que el formato MLX esta optimizado para Apple.
- Cabe en consumer GPU: si, en equipos Apple con 16 GB o mas de memoria unificada. En GPU NVIDIA no es el formato nativo y requeriria conversion.
- Opciones de despliegue: `mlx-lm` (comando `mlx_lm.generate`), con soporte de la libreria `mlx` de Apple.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/gpt-oss-20b-MLX-6bit | 21B totales / 3.6B activos | no disponible | Apache 2.0 | safetensors (MLX) | Hugging Face |
| Xylolabs/gpt-oss-20b-MLX-8bit | 21B totales / 3.6B activos | no disponible | Apache 2.0 | safetensors (MLX) | Hugging Face |
| Xylolabs/gpt-oss-20b-MLX-4bit | 21B totales / 3.6B activos | no disponible | Apache 2.0 | safetensors (MLX) | Hugging Face |
| openai/gpt-oss-20b | 21B totales / 3.6B activos | no disponible | Apache 2.0 | safetensors | Hugging Face |

## Limitaciones y advertencias

- El modelo debe usarse exclusivamente con el formato de respuesta harmony; de lo contrario no funciona correctamente.
- El chain-of-thought completo no esta pensado para mostrarse a usuarios finales.
- Riesgo de alucinacion inherente a modelos de lenguaje; no se dispone de datos especificos de mitigacion en esta cuantizacion.
- Sesgos conocidos: no disponible en la informacion proporcionada.
- Limitaciones de contexto o idioma: no disponible.
- Restricciones de licencia: Apache 2.0 permite uso comercial sin restricciones copyleft ni riesgo de patentes.
- Esta cuantizacion esta orientada a MLX (Apple Silicon); no es directamente compatible con vLLM, llama.cpp u otros motores sin conversion previa.
- El recuento de parametros no esta verificado y no debe inferirse el tamano de pesos ni la VRAM a partir de el.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/gpt-oss-20b-MLX-6bit
- Modelo base: https://huggingface.co/openai/gpt-oss-20b
- Version 8-bit: https://huggingface.co/Xylolabs/gpt-oss-20b-MLX-8bit
- Version 4-bit: https://huggingface.co/Xylolabs/gpt-oss-20b-MLX-4bit
- Paper: https://arxiv.org/abs/2508.10925
- Blog de OpenAI: https://openai.com/index/introducing-gpt-oss/
- Repositorio harmony: https://github.com/openai/harmony
- Guias: https://cookbook.openai.com/topic/gpt-oss
- Sitio del modelo: https://gpt-oss.com

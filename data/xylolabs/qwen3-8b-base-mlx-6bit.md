# Xylolabs/Qwen3-8B-Base-MLX-6bit

## Resumen

Qwen3-8B-Base-MLX-6bit es una version cuantizada a 6 bits del modelo base Qwen3-8B de Alibaba Qwen, publicada por Xylolabs en formato MLX para su ejecucion en hardware Apple Silicon. El proceso de cuantizacion combina tecnicas de GPTQ con un mapa de precision heterogeneo: las capas de atencion y MLP usan 6 bits con group_size=64, mientras que los embeddings y el `lm_head` se mantienen en 8 bits y las normativas en BF16.

El modelo subyacente Qwen3-8B-Base es un transformer causal denso de 8.200 millones de parametros totales (6.950 millones sin embeddings), 36 capas, atencion con GQA (32 cabezas Q, 8 KV) y una ventana de contexto de 32.768 tokens. Fue preentrenado sobre 36 billones de tokens en 119 idiomas con un pipeline de tres etapas (conocimiento general, razonamiento STEM/codigo y contexto largo).

La relevancia de esta version reside en que ofrece un equilibrio entre precision y tamano: el repo ocupa 7,0 GB frente a los aproximadamente 16 GB del BF16 original, manteniendo una divergencia KL de 0,004402 frente a BF16 en WikiText-2 y un 96,67 % de acuerdo top-1. Permite ejecutar un modelo de 8B en Macs con 16-24 GB de memoria unificada mediante `mlx-lm`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal denso con GQA (32 cabezas Q, 8 KV), qk layernorm |
| Parametros totales | 8,2B (6,95B sin embeddings) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 32.768 tokens |
| Tipos de cuantizacion | 6 bits GTPQ/MLX para atencion y MLP; 8 bits affine (group_size=64) para embeddings y `lm_head`; BF16 para RMSNorm |
| Idiomas soportados | 119 idiomas en el modelo base (Qwen3); idiomas concretos no disponibles en la ficha cuantizada |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (MLX); tamano del repo 7,0 GB |

## Arquitectura y entrenamiento

La arquitectura corresponde al Qwen3 base descrito en el informe tecnico arXiv:2505.09388: transformer causal de 36 capas, GQA con 32 cabezas de consulta y 8 de clave/valor, y qk layernorm aplicado en todas las capas. La cuantizacion realizada por Xylolabs es de tipo GPTQ/MLX (referida como OBS/GPTQ en la model card) y aplica precision diferenciada: capas de atencion y MLP en 6 bits con group_size=64, embeddings y `lm_head` en 8 bits affine y pesos RMSNorm en BF16. Los embeddings estan desatados (`untied`).

El entrenamiento lo realizo el equipo de Qwen en tres etapas con 36 billones de tokens sobre datos que incluyen codigo, STEM, razonamiento, libros, contenido multilingue y datos sinteticos. La tercera etapa extiende la longitud de secuencia hasta 32k tokens para potenciar la comprension de contexto largo. No se documenta en la informacion disponible si el modelo base recibio RLHF o DPO posterior (es una version pretraining, no instruct); los parametros como learning rate y batch size se ajustaron mediante estudios de scaling laws especificos para modelos densos y MoE.

## Capacidades

- Generacion de texto autoregresiva con contexto de hasta 32.768 tokens.
- Razonamiento, conocimiento general, matematicas y generacion de codigo (heredados del preentrenamiento en codigo y STEM).
- Modelo base: puede usarse para divergacion de texto, completado y fine-tuning; no incorpora por defecto el modo de pensamiento del Qwen3 instructivo.
- Capacidades multilingues amplias (119 idiomas segun el modelo base).
- Recomendado para fine-tuning y ajuste posterior en aplicaciones especificas.
- No incluye tool calling nativo ni modo think configurado en esta version base (no es instruct).
- Posible uso como modelo de base para agentes tras fine-tuning o alineacion.

## Casos de uso

- Completado de codigo y prose en macOS: ejecutable con `mlx_lm` en un Mac con memoria unificada, util para autocompletado en IDE local sin depender de la nube.
- Fine-tuning de dominio especializado: partir de un modelo base en 6 bits para LoRA o adaptadores de dominio en hardware Apple Silicon, con un coste de memoria de 7 GB de pesos.
- Generacion offline para herramientas editoriales: redactar borradores con contexto de 32k tokens en un portatil Apple Silicon sin conexion.
- Base para asistentes conversacionales tras alineacion: se parte del modelo base y se aplica SFT/DPO para obtener un asistente en espanol; la ventana de contexto permite conversaciones multi-turno extensas.
- Investigacion en cuantizacion MLX: este repo sirve como referencia de cuantizacion GPTQ en MLX con precision diferenciada, evaluada con KL y top-1 frente a BF16.
- Razonamiento de contexto largo: analisis de documentos de hasta ~32k tokens (informes, notas, registros) ejecutado localmente en Macs.
- Prototipos de generacion multilingue: apoyandose en la cobertura de 119 idiomas del preentrenamiento base, aunque sin garantia de calidad en todos.

## Benchmarks y rendimiento

Resultados de fidelidad de la cuantizacion frente al BF16 de referencia en PyTorch, medidos por Xylolabs (WikiText-2 con 80x512 y prose reservado con 40x512):

| Quant | Tamano (GB) | WikiText-2 KL | top-1 | Held-out KL | top-1 | Answer check |
|---|---:|---:|---:|---:|---:|---:|
| **Xylolabs MLX 6-bit** | 6,967 | 0,004402 | 96,67 % | 0,002395 | 97,52 % | 7/7 |
| Xylolabs MLX 8-bit | 8,703 | 0,003066 | 95,96 % | 0,001345 | 97,83 % | no disponible |
| Xylolabs MLX 4-bit | 4,997 | 0,028978 | 92,09 % | 0,018921 | 93,77 % | 7/7 |
| Xylolabs MLX 3-bit | 3,531 | 0,140719 | 82,96 % | 0,101262 | 85,29 % | 7/7 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion proporcionada para esta version cuantizada. Los datos del modelo base Qwen3-8B-Base se remiten al blog y al informe tecnico de Qwen, no incluidos aqui.

## Requisitos de hardware

- VRAM/memoria estimada: ~7 GB para los pesos en 6 bits mas overhead de activaciones y KV cache; en Apple Silicon se recomienda una memoria unificada de al menos 16 GB y 24 GB para contexto largo.
- Hardware principal: Apple Silicon (M1/M2/M3/M4) mediante `mlx`; no esta disenado para CUDA/GPU NVIDIA.
- GPU recomendadas: no aplica para esta version MLX; para GPU NVIDIA o AMD se deberia usar la version original en transformers/GGUF.
- Otras opciones: `mlx-lm` (una sola linea para generar), `mlx-lm` server para servir via API, y frameworks compatibles con MLX.
- Opciones de despliegue: `mlx-lm` (recomendado segun la model card), MLX server; vLLM, llama.cpp, Ollama y TGI no son compatibles directamente con formato MLX.
- Latencia y throughput: no disponibles en la informacion proporcionada; se remite al Model Zoo de Xylolabs para medidas concretas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tamano | Licencia | Notas |
|---|---:|---:|---:|---|---|
| Xylolabs Qwen3-8B-Base MLX 6-bit | 8,2B (6,95B sin emb.) | 32k | 6,97 GB | Apache 2.0 | Version analizada |
| Xylolabs Qwen3-8B-Base MLX 8-bit | 8,2B | 32k | 8,70 GB | Apache 2.0 | Mayor fidelidad KL, mas memoria |
| Xylolabs Qwen3-8B-Base MLX 4-bit | 8,2B | 32k | 5,00 GB | Apache 2.0 | Menos memoria, peor top-1 (92,09 %) |
| Xylolabs Qwen3-8B-Base MLX 3-bit | 8,2B | 32k | 3,53 GB | Apache 2.0 | Caida notable de calidad (82,96 %) |
| Qwen3-8B-Base (BF16 original) | 8,2B | 32k | ~16 GB (seg. Qwen) | Apache 2.0 | Referencia de precision, prevalentemente para CUDA/transformers |

## Limitaciones y advertencias

- Es un modelo base, no instruct: no sigue instrucciones por defecto ni tiene alineacion RLHF/DPO; requiere SFT o prompt engineering para tareas de asistente.
- Solo compatible con `mlx` y Apple Silicon; no usarlo en entornos CUDA sin re-cuantizar.
- Riesgo de alucinacion y sesgos propios de un modelo preentrenado sobre 36T tokens multilingues; el preentrenamiento no elimina sesgos de genero, idioma o dominio.
- La cuantizacion a 6 bits introduce perdida de precision (KL 0,004402 frente a BF16); no es recomendable para tareas de altisima sensibilidad numerica.
- Idiomas concretos soportados no estan enumerados en la model card cuantizada; asumir la lista del Qwen3 base (119 idiomas) pero verificar calidad por idioma.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conservar los avisos de licencia del autor original y de Xylolabs.
- No se han verificado ni benchmarks estandar ni throughput/latencia de esta version cuantizada.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3-8B-Base-MLX-6bit
- Modelo base Qwen3-8B-Base: https://huggingface.co/Qwen/Qwen3-8B-Base
- Variante 8-bit: https://huggingface.co/Xylolabs/Qwen3-8B-Base-MLX-8bit
- Variante 4-bit: https://huggingface.co/Xylolabs/Qwen3-8B-Base-MLX-4bit
- Variante 3-bit: https://huggingface.co/Xylolabs/Qwen3-8B-Base-MLX-3bit/tree/31b66f115e325e376b8efe188793805ae78b9b5d
- Benchmark detallado (BENCHMARKS.md en el repo): https://huggingface.co/Xylolabs/Qwen3-8B-Base-MLX-6bit/blob/main/BENCHMARKS.md
- Guia Model Zoo Xylolabs: https://modelzoo.xylolabs.com/m/qwen3-8b-base-mlx-6bit/
- ml-explore/mlx-lm: https://github.com/ml-explore/mlx-lm
- Paper Qwen3 Technical Report: https://arxiv.org/abs/2505.09388
- Blog Qwen3: https://qwenlm.github.io/blog/qwen3/
- GitHub Qwen3: https://github.com/QwenLM/Qwen3
- Documentacion Qwen: https://qwen.readthedocs.io/en/latest/
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0

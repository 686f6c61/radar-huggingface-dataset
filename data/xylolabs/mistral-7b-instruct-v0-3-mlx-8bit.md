# Xylolabs/Mistral-7B-Instruct-v0.3-MLX-8bit

## Resumen

Mistral-7B-Instruct-v0.3-MLX-8bit es una cuantizacion en 8 bits del modelo Mistral-7B-Instruct-v0.3 de Mistral AI, publicada por Xylolabs y optimizada para el framework MLX de Apple (libreria `mlx-lm`). El modelo mantiene el tokenizador original y la plantilla de chat del modelo base, por lo que conserva el comportamiento conversacional y el formato de instrucciones del original.

La cuantizacion emplea precision 8-bit affine con tamano de grupo 64 y escalas, sesgos y normas en `bfloat16`. Segun la model card, esta variante ocupa 7,70 GB en disco y presenta una divergencia KL de 0,000540 frente a la referencia BF16 en WikiText-2, con una tasa de coincidencia top-1 del 98,60%. Es relevante para desarrolladores que quieran ejecutar Mistral-7B-Instruct en hardware Apple Silicon con una perdida de calidad muy reducida respecto al modelo en BF16.

El repositorio tiene 466 descargas y 1 like en el momento de la consulta, con licencia Apache 2.0 heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base Mistral-7B-Instruct-v0.3) |
| Parametros totales | no disponible (alcance del recuento sin verificar; no inferir tamano de pesos) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | 8-bit affine, group size 64, escalas/sesgos/normas en bfloat16 |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (formato MLX, libreria `mlx-lm`) |

## Arquitectura y entrenamiento

El modelo es una cuantizacion del checkpoint `mistralai/Mistral-7B-Instruct-v0.3`, que emplea una arquitectura transformer decoder-only con atencion por ventana deslizante y atencion agrupada (GQA) segun la documentacion publica del modelo base. Xylolabs no ha reentrenado el modelo: ha convertido los pesos a formato MLX y los ha cuantizado a 8 bits con cuantizacion affine de grupo 64, manteniendo el tokenizador y la plantilla de chat originales.

No se dispone de informacion detallada sobre el dataset de entrenamiento, el numero de tokens ni si hubo fases de RLHF o DPO en esta ficha, ya que la model card del repositorio cuantizado no los documenta. La innovacion tecnica destacable es la propia cuantizacion: la model card reporta una divergencia KL de 0,000540 en WikiText-2 y 0,000732 en texto held-out frente a la referencia BF16, con coincidencia top-1 del 98,60% y 98,65% respectivamente, lo que indica una degradacion minima respecto al modelo sin cuantizar.

## Capacidades

- Generacion de texto conversacional en formato instruct, con plantilla de chat heredada del modelo base.
- Razonamiento y respuesta a instrucciones en ingles (idiomas no documentados en la model card).
- Generacion de codigo y matematicas, segun las capacidades conocidas del modelo base Mistral-7B-Instruct-v0.3.
- Soporte de tool calling y function calling, heredado del modelo base v0.3.
- Ejecucion local en Apple Silicon mediante MLX (`mlx-lm`).
- Compatibilidad con el ecosistema MLX de Apple para inferencia en dispositivos con memoria unificada.

## Casos de uso

- Inferencia local en Mac con Apple Silicon: el modelo se ejecuta con `mlx-lm` aprovechando la memoria unificada del chip, con un peso de 7,70 GB que cabe en equipos de 16 GB o mas de RAM.
- Asistentes conversacionales en aplicaciones de escritorio macOS: la plantilla de chat original permite integrar el modelo en interfaces de chat sin adaptar el formato de prompts.
- Prototipado de agentes con tool calling en local: el soporte de function calling del modelo base permite construir flujos de agente sin depender de APIs externas.
- Generacion de codigo en entornos de desarrollo local: util para autocompletado o asistencia en editores sobre hardware Apple, con buena fidelidad respecto al BF16 (98,60% top-1 en WikiText-2).
- Evaluacion y benchmarking de cuantizaciones: el repositorio incluye tablas comparativas de KL y top-1 entre variantes de 3, 4, 6 y 8 bits, util para estudios de degradacion por cuantizacion.
- Despliegue en entornos con restricciones de conectividad: al ser un modelo local con licencia Apache 2.0, puede usarse en escenarios sin acceso a red o con requisitos de privacidad.
- Educacion e investigacion: permite experimentar con Mistral-7B-Instruct en portatiles Apple sin necesidad de GPU dedicada.

## Benchmarks y rendimiento

La model card publica metricas de fidelidad de la cuantizacion frente a la referencia BF16 GGUF (`mistralai/Mistral-7B-Instruct-v0.3@c170c708`), medidas sobre WikiText-2 (80 chunks de 512 tokens) y texto held-out (40 chunks de 512 tokens):

| Cuantizacion | Tamano | WikiText-2 KL | Top-1 | Held-out KL | Top-1 |
|---|---:|---:|---:|---:|---:|
| Xylolabs MLX 8-bit | 7,70 GB | 0,000540 | 98,60% | 0,000732 | 98,65% |
| Xylolabs MLX 6-bit | 5,957 GB | 0,001894 | 97,90% | 0,002579 | 97,77% |
| Xylolabs MLX 4-bit | 4,203310 GB | 0,021049 | 93,495% | 0,025143 | 93,569% |
| Xylolabs MLX 3-bit | 3,390 GB | 0,102687 | 86,45% | 0,133357 | 84,07% |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada: 7,70 GB de pesos en disco; en Apple Silicon se carga en memoria unificada, por lo que se recomienda un minimo de 16 GB de RAM para dejar margen al contexto y al sistema.
- GPU recomendadas: chips Apple Silicon (M1, M2, M3, M4 y variantes Pro/Max/Ultra). No esta pensado para GPU NVIDIA o AMD, ya que usa el framework MLX.
- Cabe en consumer hardware: si, en Mac con 16 GB o mas de memoria unificada.
- Opciones de despliegue: `mlx-lm` (version 0.32.2 segun la model card) mediante `mlx_lm.generate`; tambien existe una variante GGUF del mismo autor para llama.cpp/Ollama.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Xylolabs MLX 8-bit (este) | no disponible (base 7B) | no disponible | MLX safetensors | Apache 2.0 | 7,70 GB, KL 0,000540 |
| Xylolabs MLX 6-bit | no disponible (base 7B) | no disponible | MLX safetensors | Apache 2.0 | 5,957 GB, KL 0,001894 |
| Xylolabs MLX 4-bit | no disponible (base 7B) | no disponible | MLX safetensors | Apache 2.0 | 4,20 GB, KL 0,021049 |
| Xylolabs GGUF | no disponible (base 7B) | no disponible | GGUF | Apache 2.0 | Variante para llama.cpp/Ollama |
| mistralai/Mistral-7B-Instruct-v0.3 (BF16) | 7B | no disponible | safetensors | Apache 2.0 | Referencia sin cuantizar |

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la model card; al derivar de Mistral-7B-Instruct-v0.3, hereda los sesgos del modelo base.
- Riesgo de alucinacion: presente, como en cualquier modelo de 7B; la cuantizacion 8-bit introduce una degradacion minima (KL 0,000540) pero no elimina el riesgo.
- Limitaciones de contexto o idioma: no se documentan en la informacion proporcionada; consultar la model card del modelo base para detalles de ventana de contexto e idiomas.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribucion; revisar el archivo NOTICE del repositorio.
- Caveat para produccion: el modelo esta empaquetado exclusivamente para MLX, por lo que no es directamente usable en entornos Linux con GPU NVIDIA; para esos casos usar la variante GGUF o el modelo base.
- El recuento de parametros del repositorio no esta verificado; no inferir tamano de pesos ni VRAM a partir de el.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Mistral-7B-Instruct-v0.3-MLX-8bit
- Modelo base: https://huggingface.co/mistralai/Mistral-7B-Instruct-v0.3
- Variante 4-bit: https://huggingface.co/Xylolabs/Mistral-7B-Instruct-v0.3-MLX-4bit
- Variante 6-bit: https://huggingface.co/Xylolabs/Mistral-7B-Instruct-v0.3-MLX-6bit
- Variante 3-bit: https://huggingface.co/Xylolabs/Mistral-7B-Instruct-v0.3-MLX-3bit
- Variante GGUF: https://huggingface.co/Xylolabs/Mistral-7B-Instruct-v0.3-GGUF
- Guia de ejecucion: https://modelzoo.xylolabs.com/m/mistral-7b-instruct-v0.3-mlx-8bit/
- Repositorio mlx-lm: https://github.com/ml-explore/mlx-lm
- Framework MLX: https://github.com/ml-explore/mlx

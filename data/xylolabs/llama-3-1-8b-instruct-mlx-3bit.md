# Xylolabs/Llama-3.1-8B-Instruct-MLX-3bit

## Resumen

Xylolabs/Llama-3.1-8B-Instruct-MLX-3bit es una version cuantizada a 3 bits del modelo meta-llama/Llama-3.1-8B-Instruct, publicada por Xylolabs (ID de revision del base citado: `0e9e39f249a1`). Se distribuye en formato MLX con safetensors, pensada para ejecutarse en Apple Silicon mediante la libreria `mlx-lm`. La cuantizacion se realiza con OBS/GPTQ con `group_size=64`, lo que da un promedio de 4,20 bits efectivos por peso y un tamano de 4,221 GB.

La relevancia de esta ficha es que ofrece una alternativa de memoria reducida (por debajo de 4,5 bits por peso) para el Llama 3.1 8B Instruct, descendiendo de los 4,643 GB de la variante 4-bit de la misma serie. El precio es una perdida medible de fidelidad frente al modelo BF16: el KL en WikiText-2 pasa de 0,049026 (4-bit) a 0,098257 (3-bit) y la tasa de acuerdo top-1 baja de 88,53 % a 86,02 %. Es, por tanto, un modelo indicado explicitamente para entornos con restricciones de memoria, no como opcion por defecto cuando hay margen para 4 bits.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer autoregresivo (familia Llama 3.1) con Grouped-Query Attention (GQA) |
| Parametros totales | Etiqueta el repositorio como 8B; recuento sin verificar (no se infiere tamano a partir de el) |
| Parametros activos | No disponible (no es un modelo MoE) |
| Longitud de contexto | 128k tokens (heredada del modelo base) |
| Tipos de cuantizacion | 3-bit affine g64 en proyecciones de atencion y MLP; 6-bit affine g64 en `v_proj`; 8-bit affine g64 en `embed_tokens` y `lm_head`; `norms` en float16; 4,20 bits efectivos por peso |
| Idiomas soportados | No disponibles en la ficha del modelo; el base declara ingles, aleman, frances, italiano, portugues, hindi, espanol y thai |
| Licencia | Llama 3.1 Community License (con Acceptable Use Policy) |
| Formato de pesos | safetensors con cuantizacion MLX (libreria `mlx`), 4,221 GB |

## Arquitectura y entrenamiento

El modelo base es un transformer autoregresivo optimizado de Meta, de la familia Llama 3.1, con Grouped-Query Attention en todas las capas y una ventana de contexto de 128 000 tokens. Fue preentrenado con mas de 15 billones de tokens procedentes de una mezcla de datos publicos en linea y posteriormente alineado mediante supervised fine-tuning (SFT) y aprendizaje por refuerzo con feedback humano (RLHF). La fecha de corte de conocimiento es diciembre de 2023 y la fecha de lanzamiento del base, el 23 de julio de 2024.

Xylolabs no reentrena el modelo: convierte los pesos a MLX y aplica una cuantizacion mixta con OBS/GPTQ y `group_size=64`. El reparto de precision es no uniforme en 32 capas: `embed_tokens` y `lm_head` a 8 bits, `self_attn.v_proj` a 6 bits y el resto de proyecciones (`self_attn.{q,k,o}_proj` y `mlp.{gate,up,down}_proj`) a 3 bits, con las normalizaciones en float16. Como referencias de la busqueda figuran las etiquetas de Hugging Face, incluido el paper arXiv 2204.05149.

## Capacidades

- Generacion de texto conversacional en modo instruccion, heredada del ajuste del modelo base.
- Razonamiento y respuesta a instrucciones complejas en un unico turno o en conversacion multi-turno.
- Generacion de codigo y texto tecnico multilingue (texto y codigo como modalidades de salida).
- Soporte multilingue segun el modelo base: ingles, aleman, frances, italiano, portugues, hindi, espanol y thai.
- Ventana de contexto de 128 000 tokens para documentos largos y conversaciones extensas.
- No dispone de vision ni audio: es un modelo solo de texto.
- La model card del modelo base no detalla capacidades de tool calling ni de agentes; no hay datos que confirmen soporte explicito de function calling.
- Etiquetas `think`: la model card proporcionada no menciona ninguna etiqueta de razonamiento.

## Casos de uso

- Inferencia local en Mac con memoria limitada: con 4,221 GB de pesos en MLX 3-bit, el modelo puede cargarse en equipos Apple Silicon de gama media-baja donde la variante 4-bit (4,643 GB) ya no deja margen para el KV cache.
- Prototipado rapido de asistentes conversacionales en portatil: permite iterar sobre prompts y flujos sin depender de la nube, usando `mlx_lm.generate` o `mlx_lm.server`.
- Resumen y extraccion de informacion sobre documentos largos: los 128 000 tokens de contexto del base permiten procesar contratos o informes extensos, aunque la precision degradada a 3 bits aconseja acotar la longitud efectiva.
- Generacion asistida de codigo en entornos de desarrollo con recursos escasos: adecuado para autocompletado y explicacion de fragmentos, no para tareas que requieran maxima fidelidad sintactica.
- Traduccion y redaccion multilingue en un flujo de trabajo personal: aprovecha los ocho idiomas declarados del base para borradores y revisiones rapidas.
- Evaluacion comparativa de cuantizacion: sirve como punto de referencia frente a la variante 4-bit para medir el compromiso entre memoria (4,221 GB frente a 4,643 GB) y fidelidad (86,02 % frente a 88,53 % de acuerdo top-1 en WikiText-2).
- Clasificacion y etiquetado de textos por lotes en CPU/GPU integrada: al caber en memoria reducida, permite procesar volumenes moderados sin infraestructura dedicada.

## Benchmarks y rendimiento

Las unicas metricas disponibles son las medidas de fidelidad frente al base BF16 (`bos=128000`, `step=256`), comparadas con el resto de la serie del mismo autor.

| Cuantizacion | Tamano (GB) | WikiText-2 KL | WikiText-2 top-1 (%) | Held-out KL | Held-out top-1 (%) |
|---|---:|---:|---:|---:|---:|
| MLX 8-bit | 8,532 | 0,000373 | 99,15 | 0,000483 | 98,59 |
| MLX 6-bit | 6,525 | 0,002071 | 98,00 | 0,002190 | 97,57 |
| MLX 4-bit | 4,643 | 0,049026 | 88,53 | 0,046646 | 89,28 |
| MLX 3-bit (este modelo) | 4,221 | 0,098257 | 86,02 | 0,103999 | 84,87 |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- Pesos en disco y en memoria: 4,221 GB segun la model card; el repositorio ocupa 4,2 GB.
- VRAM o memoria unificada: no calculable de forma exacta con los datos disponibles; los 4,221 GB de pesos mas el KV cache para contexto largo (hasta 128 000 tokens) requieren margen adicional considerable a longitudes maximas.
- GPU recomendadas: no es un formato CUDA; esta cuantizacion esta pensada para Apple Silicon mediante MLX. No hay datos de soporte en A100, H100 o RTX 4090.
- Cabida en GPU de consumo: no aplica en el ecosistema NVIDIA; encaja en equipos Apple Silicon con memoria unificada de 8 GB o superior, aunque con 8 GB el margen para contexto largo sera muy justo.
- Opciones de despliegue: `mlx-lm` (el README indica `pip install -U mlx-lm` y el comando `mlx_lm.generate --model Xylolabs/Llama-3.1-8B-Instruct-MLX-3bit`). No hay datos de compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Fidelidad (WikiText-2 top-1) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Llama-3.1-8B-Instruct-MLX-3bit (Xylolabs) | 8B (cuantizado a 4,20 bits/param) | 128k | 86,02 % | Llama 3.1 Community | MLX / safetensors, 4,221 GB |
| Llama-3.1-8B-Instruct-MLX-4bit (Xylolabs) | 8B | 128k | 88,53 % | Llama 3.1 Community | MLX / safetensors, 4,643 GB |
| Llama-3.1-8B-Instruct-MLX-6bit (Xylolabs) | 8B | 128k | 98,00 % | Llama 3.1 Community | MLX / safetensors, 6,525 GB |
| meta-llama/Llama-3.1-8B-Instruct (base BF16) | 8B | 128k | Referencia | Llama 3.1 Community | Hugging Face, pesos BF16 |

El autor menciona tambien la existencia de rivales de la comunidad y lineas base RTN en su archivo BENCHMARKS.md, pero sus datos concretos no aparecen en la informacion proporcionada. No hay datos de otros modelos comparables fuera de esta serie.

## Limitaciones y advertencias

- Perdida de fidelidad apreciable: el KL en WikiText-2 casi se duplica respecto a la variante 4-bit (0,098257 frente a 0,049026) y el acuerdo top-1 cae mas de 2,5 puntos. La propia model card advierte de que este modelo es para uso con memoria limitada y recomienda la variante 4-bit cuando la memoria lo permita.
- Riesgo de alucinacion: al ser una cuantizacion agresiva de un modelo alineado con RLHF, los errores de cuantizacion pueden acentuarse en tareas de razonamiento largo o generacion de codigo.
- Sesgos: no hay documentacion especifica de sesgos en la informacion disponible; hereda los del modelo base, entrenado con datos publicos en linea.
- Contexto: la ventana de 128k pertenece al base; a 3 bits no hay datos sobre el rendimiento real a longitudes maximas, y el coste de KV cache en memoria puede dominar el presupuesto de recursos.
- Idioma: la ficha de este modelo no declara idiomas soportados; la lista de ocho idiomas procede del base y puede degradarse mas en los idiomas con menos representacion en el entrenamiento.
- Licencia: Llama 3.1 Community License con Acceptable Use Policy. Es una licencia comercial personalizada, no una licencia open source pura; su uso comercial requiere cumplir sus condiciones (inclusion de aviso de "Built with Llama", limites de usuarios mensuales en el caso base y politica de uso aceptable).
- Formato: solo MLX. No se ofrece GGUF ni safetensors estandar, por lo que no es desplegable directamente en herramientas ecosistema CUDA.
- Recuento de parametros sin verificar por parte del repositorio; no debe usarse para estimar VRAM.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Llama-3.1-8B-Instruct-MLX-3bit
- Model Zoo run guide: https://modelzoo.xylolabs.com/m/llama-3.1-8b-instruct-mlx-3bit/
- ml-explore/mlx-lm: https://github.com/ml-explore/mlx-lm
- Repositorio de Xylolabs (assets y proyecto tensix-bfp-gptq): https://github.com/XylolabsInc/tensix-bfp-gptq
- Modelo base: https://huggingface.co/meta-llama/Llama-3.1-8B-Instruct
- Variante 4-bit: https://huggingface.co/Xylolabs/Llama-3.1-8B-Instruct-MLX-4bit
- Variante 6-bit: https://huggingface.co/Xylolabs/Llama-3.1-8B-Instruct-MLX-6bit
- Variante 8-bit: https://huggingface.co/Xylolabs/Llama-3.1-8B-Instruct-MLX-8bit
- Licencia Llama 3.1: https://github.com/meta-llama/llama-models/blob/main/models/llama3_1/LICENSE
- Repositorio Llama 3: https://github.com/meta-llama/llama3
- Paper citado en los tags (arXiv 2204.05149): https://arxiv.org/abs/2204.05149

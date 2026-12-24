# Xylolabs/Qwen3.5-9B-Base-MLX-8bit

## Resumen

Qwen3.5-9B-Base-MLX-8bit es una cuantización a 8 bits del modelo base Qwen/Qwen3.5-9B-Base, publicada por Xylolabs en formato MLX (propietario de Apple) y pensada para ejecutarse en Apple silicon con la librería `mlx-lm`. El modelo original es un transformer de la familia Qwen 3.5, en su variante "Base" (sin ajuste de instrucciones), con modalidad declarada image-text-to-text en el pipeline de Hugging Face.

La relevancia de esta ficha está en que desacopla el modelo de su cuantización: el repositorio ofrece pesos de 9,8 GB (frente a los ~18 GB esperables en BF16 para 9B parámetros, aunque el tamaño del repo es un dato medido y no inferido) con pérdida de fidelidad muy baja respecto a la referencia BF16 según los propios datos del autor (KL de 0,000773 en WikiText-2 y 97,85 % de acuerdo top-1). El autor publica además una versión 4-bit (5,33 GB) y una GGUF Q4_K_M (5,78 GB) para comparar el coste de la cuantización.

La ficha cubre la versión 8-bit en MLX. El modelo base tiene licencia Apache-2.0 y el autor mantiene la misma licencia; el repo incluye un drafter MTP (Multi-Token Prediction) de 290 MB para decodificación especulativa en `oMLX >= 0.8.6rc1`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen 3.5; arquitectura interna no detallada en la informacion disponible) |
| Parametros totales | 9B (segun el identificador del modelo; recuento sin verificar) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | 32K (segun la tabla de hardware del autor para esta cuantizacion) |
| Tipos de cuantizacion | 8-bit MLX (esta version); el autor ofrece tambien 4-bit MLX y GGUF Q4_K_M |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 (heredada de Qwen/Qwen3.5-9B-Base) |
| Formato de pesos | Safetensors (MLX); incluye `model-mtp.safetensors` de 290 MB para decodificacion especulativa |

Otros datos: tamano del repositorio 9,8 GB; libreria `mlx`; licencia Apache-2.0; 472 descargas y 1 like en el momento de la consulta; creado el 2026-12-01 y actualizado el 2026-12-23.

## Arquitectura y entrenamiento

El modelo base es Qwen/Qwen3.5-9B-Base, un transformer de la familia Qwen 3.5. La model card de esta ficha no documenta el número de tokens de entrenamiento, la composición del dataset ni si se usó RLHF o DPO; se remite al repositorio del modelo base. La variante 8-bit no introduce cambios de arquitectura: es una cuantización post-entrenamiento a 8 bits generada por Xylolabs y convertida al formato MLX.

La técnica destacable en este repositorio es la combinación de la cuantización 8-bit con un drafter MTP: el fichero `model-mtp.safetensors` (290 MB, 29 tensores `language_model.mtp.*`) habilita decodificación especulativa en `oMLX >= 0.8.6rc1` activando `mtp_enabled = true`. Esto reduce la latencia de generación a cambio de un coste de memoria adicional de 290 MB. El autor publica además una tabla de fidelidad frente a la referencia BF16: KL de 0,000773 y acuerdo top-1 del 97,85 % en WikiText-2, y KL de 0,000771 / top-1 del 98,15 % en el conjunto held-out.

## Capacidades

- Generación de texto autoregresiva en modo "base" (continuación de texto), sin ajuste de instrucciones: no es un modelo de chat por defecto.
- La modalidad declarada en el pipeline de Hugging Face es image-text-to-text, aunque la model card solo describe el uso con `mlx_lm.generate` sobre pesos de texto; no se detalla la parte de visión.
- Decodificación especulativa mediante MTP opcional (`oMLX >= 0.8.6rc1`).
- Ejecución en Apple silicon con `mlx-lm` y `oMLX`.
- Soporte multilingüe: no disponible (no se listan idiomas).
- Tool calling, function calling, agentes y modo de razonamiento: no documentado en la información disponible.

## Casos de uso

- Continuación de texto y autocompletado en aplicaciones locales de escritorio para macOS: el modelo base encaja en tareas de generación libre sin plantilla de chat, y la cuantización 8-bit permite ejecutarlo en un Apple silicon con 128 GB de memoria unificada.
- Investigación sobre cuantización: el repositorio sirve como referencia reproducible para medir la pérdida de fidelidad frente a BF16 (KL y acuerdo top-1 publicados), útil en estudios de destilación y compresión.
- Generación de código en local con una ventana de 32K: al ser modelo base, conviene una plantilla de prompt fija o un fine-tune posterior; encaja en prototipos de autocompletado de ficheros y refactorización asistida sin salida a la nube.
- Servicios internos con requisitos de privacidad en Apple silicon: al ejecutarse con `mlx-lm` u `oMLX` en hardware local, evita el envío de datos a APIs externas, apto para documentación técnica y análisis de logs sensibles.
- Evaluación de latencia con decodificación especulativa: el drafter MTP de 290 MB permite comparar throughput con y sin especulación sobre un mismo checkpoint, útil para tuning de despliegue en `oMLX`.
- Punto de partida para fine-tunes: al derivar de un modelo base Apache-2.0 y estar cuantizado en 8 bits, puede usarse como sustrato de experimentos de adaptación (loRA) con previa descuantización o reentrenamiento sobre MLX.
- Comparativa de formatos de despliegue: con las variantes 8-bit MLX, 4-bit MLX y GGUF Q4_K_M del mismo autor se puede medir el compromiso tamaño/calidad antes de fijar una arquitectura de inferencia.

## Benchmarks y rendimiento

El autor publica una tabla de fidelidad frente a la referencia BF16, no benchmarks estándar de tarea (MMLU, HumanEval, GSM8K, etc.).

| Cuantizacion | Tamaño | WikiText-2 KL | top-1 | Held-out KL | top-1 |
|---|---:|---:|---:|---:|---:|
| Xylolabs MLX 8-bit (esta ficha) | 9,80 GB | 0,000773 | 97,85 % | 0,000771 | 98,15 % |
| Xylolabs MLX 4-bit | 5,328139 GB | 0,024769 | 91,324 % | 0,030472 | 91,363 % |
| Xylolabs Q4_K_M (GGUF) | 5,780091 GB | 0,024531 | 92,309 % | 0,027924 | 92,255 % |

No se han publicado resultados de benchmarks estandar de tarea en la informacion disponible. El autor enlaza un `BENCHMARKS.md` y un `accuracy-by-size.csv` con todos los ficheros y rivales.

## Requisitos de hardware

- VRAM/memoria para inferencia: 9,8 GB de pesos para la versión 8-bit, más overhead de ejecución; el autor recomienda Apple silicon con 128 GB, 256 GB o 512 GB de memoria unificada para contexto de 32K.
- GPU recomendadas: no se documentan GPUs discrete; el formato MLX apunta específicamente a Apple silicon. Para GGUF se enlaza la variante Q4_K_M del mismo autor.
- Cabe en consumer: en Apple silicon de gama alta (Mac Studio/MacBook Pro con memoria unificada amplia); no se especifica compatibilidad con GPU NVIDIA o AMD para este repositorio concreto.
- Opciones de despliegue: `mlx-lm` (`mlx_lm.generate`), `oMLX >= 0.8.6rc1` con `mtp_enabled = true`, y descarga vía `hf download`. Otros runtimes (vLLM, llama.cpp, TGI, Ollama) no están documentados para esta cuantización MLX.
- Latencia y throughput: no se publican cifras; el drafter MTP de 290 MB está diseñado para reducir latencia mediante decodificación especulativa, pero no se dan valores medidos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Formato | Licencia |
|---|---|---|---|---|---|
| Xylolabs/Qwen3.5-9B-Base-MLX-8bit | 9B | 32K | 8-bit | MLX safetensors | Apache-2.0 |
| Xylolabs/Qwen3.5-9B-Base-MLX-4bit | 9B | 32K | 4-bit | MLX safetensors | Apache-2.0 |
| Xylolabs/Qwen3.5-9B-Base-GGUF (Q4_K_M) | 9B | 32K | Q4_K_M | GGUF | Apache-2.0 |
| Qwen/Qwen3.5-9B-Base | 9B | 32K | BF16 | safetensors | Apache-2.0 |

Rendimiento comparado: el 8-bit MLX mantiene un acuerdo top-1 del 97,85 % frente a BF16 en WikiText-2 (KL 0,000773), mientras que el 4-bit MLX cae al 91,324 % (KL 0,024769) y el Q4_K_M GGUF al 92,309 % (KL 0,024531). Los modelos comparables de la misma categoría fuera de esta familia no se detallan en la información disponible.

## Limitaciones y advertencias

- Es un modelo base: no está ajustado con instrucciones ni con chat template, por lo que puede responder con continuaciones fuera de formato en aplicaciones conversacionales sin fine-tune o prompt engineering específico.
- Sesgos conocidos: no se documentan en la información disponible; al proceder de Qwen3.5 hereda los sesgos del dataset de entrenamiento original (no detallado en esta ficha).
- Riesgo de alucinación: propio de un modelo base de 9B sin RLHF documentado; conviene validar salidas en tareas factuales.
- Idiomas soportados: no disponibles; no se garantiza cobertura multilingüe específica en esta ficha.
- Restricción de licencia: Apache-2.0 heredada del modelo base; permite uso comercial con las obligaciones de atribución y copia de la licencia. El repositorio incluye un fichero `NOTICE` con los cambios (cuantización, drafter MTP).
- Plataforma: la cuantización MLX solo es directamente ejecutable en Apple silicon con `mlx-lm`/`oMLX`; para otros entornos hay que usar la GGUF del autor o el modelo base.
- Parámetros: el recuento de 9B no está verificado en el repositorio; no debe inferirse VRAM exacta a partir de él, sino del tamaño de fichero (9,8 GB).
- El drafter MTP añade 290 MB y requiere `oMLX >= 0.8.6rc1`; no se ha validado su comportamiento frente a la decodificación estándar en hardware con memoria justa.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3.5-9B-Base-MLX-8bit
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B-Base
- Variante 4-bit: https://huggingface.co/Xylolabs/Qwen3.5-9B-Base-MLX-4bit
- Variante GGUF: https://huggingface.co/Xylolabs/Qwen3.5-9B-Base-GGUF
- Guía de ejecución (Model Zoo): https://modelzoo.xylolabs.com/m/qwen3.5-9b-base-mlx-8bit/
- `mlx-lm`: https://github.com/ml-explore/mlx-lm
- MLX: https://github.com/ml-explore/mlx
- Repositorio del autor (assets y utilidades): https://github.com/XylolabsInc/tensix-bfp-gptq

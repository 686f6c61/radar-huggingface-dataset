# wolfvoid/DRAFT

## Resumen

DRAFT (Detail Representations as Flow-generated continuous Text-latents for Image Generation) es un modelo de generacion texto-a-imagen desarrollado por un consorcio academico liderado por la Tsinghua University, junto con Peking University, USTC, CityUHK, SJTU, UESTC, XJTU y ECNU. Su propuesta es novedosa: en lugar de condicionar la generacion de imagen directamente con el embedding del prompt, primero muestrea una descripcion detallada como 512 vectores continuos mediante un modelo de flow matching, y despues usa esos vectores para condicionar el flujo de imagen en espacio de pixeles.

El modelo emplea FLAN-T5-Large congelado como codificador de texto (128 x 1.024 de representacion) y una red compartida de 956.436.736 parametros entrenables con 22 bloques MM-JiT y dos bloques solo de texto. La generacion continua usa P + D para condicionar IMAGE_FLOW sobre pixeles RGB de 512 x 512. Ademas, un decodificador paralelo expone una lectura textual de la descripcion, lo que permite inspeccionar, editar o comparar interpretaciones antes de renderizar.

Es relevante porque introduce un mecanismo de control intermedio entre el prompt y la imagen: permite detectar omisiones (colores, conteos, posiciones), editar la descripcion sin cambiar el ruido de imagen y comparar interpretaciones bajo la misma semilla. No obstante, los checkpoints DRAFT y DRAFT-R, la configuracion y las estadisticas de normalizacion no estan subidos a Hugging Face; solo la implementacion de referencia esta disponible en GitHub.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Flow matching en espacio de pixeles con red compartida MM-JiT (22 bloques) + 2 bloques solo texto; codificador FLAN-T5-Large congelado |
| Parametros totales | 956.436.736 parametros entrenables (532 tensores de parametros por modelo) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (la representacion de texto es 128 x 1.024; la descripcion D es 512 x 1.024) |
| Tipos de cuantizacion | No disponible (se menciona FP32 EMA para checkpoints, BF16 autocast en inferencia) |
| Idiomas soportados | Ingles (en) |
| Licencia | other / pending-author-approval (pendiente de aprobacion del autor) |
| Formato de pesos | Safetensors (tags); checkpoints no subidos a Hugging Face |

## Arquitectura y entrenamiento

DRAFT combina un codificador de texto congelado (FLAN-T5-Large) que produce una matriz P de 128 x 1.024, y un flujo de texto que muestrea D, una matriz de 512 x 1.024 en el mismo espacio normalizado. La red compartida tiene 956.436.736 parametros entrenables, dos bloques solo de texto, 22 bloques MM-JiT y 12 tokens de control para tiempo, escala de self-conditioning y modo. Solo TEXT_FLOW proyecta la entrada ruidosa concatenada y el self-condition de 2.048 a 1.024 canales. La generacion continua usa P + D para condicionar IMAGE_FLOW sobre pixeles RGB de 512 x 512.

Ambas variantes usan muestreo Euler, 100 pasos de imagen, text CFG 2, image CFG 6 y escala de self-conditioning 1. DRAFT-R se ramifica en el paso 350.000 y se entrena 50.000 actualizaciones adicionales con rollouts de ocho pasos en el 35% de las actualizaciones. El decodificador paralelo (TEXT_DECODE) aplica una pasada y se detiene en el primer EOS, permitiendo comprobaciones lexicas de colores, conteos y palabras espaciales antes del renderizado. La edicion mantiene P y el ruido de imagen fijos y sustituye D por la re-codificacion del texto editado E(d'); se advierte que decodificar y re-codificar puede cambiar la imagen incluso sin editar palabras. No se dispone de datos sobre el numero de tokens de entrenamiento ni la composicion del dataset (existe una dataset card DRAFT-PDI referenciada).

## Capacidades

- Generacion de imagenes 512 x 512 a partir de prompts en ingles mediante flow matching en espacio de pixeles.
- Generacion de descripciones detalladas como 512 vectores continuos (D) antes de renderizar.
- Lectura textual paralela (read-out) de la descripcion generada, con deteccion de terminos faltantes (colores, conteos, posiciones espaciales).
- Edicion de la descripcion manteniendo fijos el prompt y el ruido de imagen, con control de comparacion frente a la version sin editar.
- Interpolacion entre muestras D en cinco puntos equidistantes.
- Barrido de pasos de texto (text-step sweep) para analizar la evolucion de la descripcion.
- Control de la generacion mediante CFG de texto e imagen y self-conditioning.
- No se menciona soporte de tool calling, agentes, vision de entrada, audio ni modo thinking.

## Casos de uso

- Generacion de imagenes controlada por descripcion intermedia: en pipelines de creacion de contenido, el modelo permite inspeccionar la descripcion D antes de renderizar y corregir omisiones (por ejemplo, colores o conteos) mediante comprobaciones lexicas, reduciendo renders fallidos.
- Edicion de imagenes por modificacion de texto: manteniendo fijos P y el ruido de imagen, se puede sustituir un sujeto (por ejemplo, "bird" por "owl") y comparar frente al control sin editar, util en herramientas de edicion iterativa.
- Investigacion en modelos generativos: la separacion entre flujo de texto y flujo de imagen facilita estudiar como la representacion textual intermedia afecta al resultado final, con barridos de pasos de texto e interpolaciones entre muestras D.
- Comparacion de interpretaciones bajo la misma semilla: al fijar el ruido de imagen y variar solo la descripcion, se pueden comparar dos lecturas del mismo prompt en condiciones controladas, util para evaluacion cualitativa y depuracion de prompts.
- Generacion de imagenes en entornos de investigacion con GPU de datacenter: el modelo esta pensado para ejecutarse en A800 80 GB con BF16, adecuado para experimentos academicos y prototipos, no para despliegue en produccion masiva.
- Analisis de fidelidad de prompts: la lectura textual y las comprobaciones lexicas permiten auditar si el modelo captura terminos criticos del prompt antes de generar la imagen, util en estudios de sesgo y fidelidad.

## Benchmarks y rendimiento

Resultados de la Tabla 2 del paper (mayor es mejor; GenEval es la media macro de seis categorias x 100; GenAI-Bench usa VQAScore x 100; TIIF reporta la media de nueve subatributos x 100 para prompts cortos y largos; † indica puntuaciones reportadas por los autores originales):

| Modelo | Parametros | Pasos de texto | DPG-Bench | GenEval | GenAI-Bench | TIIF S / L |
|---|---:|---:|---:|---:|---:|---:|
| PixelFlow-XL/4 | 882M | — | 77.93† | 60.00† | 58.52 | 49.09 / 49.48 |
| PixNerd-XXL/16 | 1.2B | — | 80.90† | 73.00† | 71.17 | 59.90 / 59.56 |
| PixelGen-XXL/16 | 1.1B | — | 79.69 | 80.63 | 68.38 | 55.69 / 60.00 |
| DeCo-XXL/16 | 1.1B | — | 81.40† | 83.09 | 69.42 | 60.89 / 58.67 |
| MiniT2I-L/16 | 912M | — | 85.30 | 86.10 | 78.27 | 67.40 / 67.06 |
| DRAFT | 956M | 100 | 81.87 | 64.46 | 72.73 | 59.54 / 61.20 |
| DRAFT-R | 956M | 8 | 84.57 | 69.02 | 75.32 | 63.05 / 61.21 |

Resultados de la Tabla 3 del paper (puntuaciones de texto sobre 512 prompts de validacion; la retencion completa exige que cada color, conteo y posicion comprobados sobrevivan en los 329 prompts elegibles; el banco de validacion archivado comparte registros con los manifiestos de entrenamiento, por lo que deben tratarse como diagnosticos descriptivos y su condicion de held-out independiente no esta verificada):

| Modelo | EOS | Tokens medios | sacreBLEU | ROUGE-L x 100 | Retencion completa |
|---|---:|---:|---:|---:|---:|
| DRAFT | 512/512 | 312.5 | 10.41 | 26.35 | 80.5% |
| DRAFT-R | 511/512 | 324.0 | 8.42 | 24.69 | 66.9% |

Latencia media por imagen en el paper sobre una A800 80 GB con BF16 autocast, batch 1, sin compilacion, 15 prompts tras 3 calentamientos (la ruta continua excluye decodificacion y re-codificacion opcionales):

| Modelo | Text flow | Image flow | Read-out paralelo | Extremo a extremo |
|---|---:|---:|---:|---:|
| DRAFT | 6.578 s | 12.266 s | 0.034 s | 18.86 s |

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; con 956M parametros entrenables en BF16 se estima del orden de 2-4 GB para pesos, mas el codificador FLAN-T5-Large congelado y las activaciones del flujo de imagen a 512 x 512.
- GPU de referencia en el paper: una A800 80 GB con BF16 autocast, batch 1, sin compilacion.
- No se indica compatibilidad con GPU de consumo; por tamano de parametros cabria en GPUs consumer de 8-16 GB, pero no hay datos publicados que lo confirmen.
- Opciones de despliegue: la model card solo documenta la interfaz Python del proyecto (Pipeline, readout, render) y la CLI con opciones `--require-terms`, `--detail`, `--interpolate` y `--steps`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia: 18.86 s extremo a extremo en A800 80 GB (6.578 s text flow, 12.266 s image flow, 0.034 s read-out paralelo). No se reporta throughput.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / pasos | GenEval | GenAI-Bench | TIIF S / L | Licencia | Disponibilidad |
|---|---:|---|---:|---:|---:|---|---|
| DRAFT | 956M | 100 pasos de texto | 64.46 | 72.73 | 59.54 / 61.20 | other (pending-author-approval) | Checkpoints no subidos; codigo en GitHub |
| DRAFT-R | 956M | 8 pasos de texto | 69.02 | 75.32 | 63.05 / 61.21 | other (pending-author-approval) | Checkpoints no subidos; codigo en GitHub |
| MiniT2I-L/16 | 912M | — | 86.10 | 78.27 | 67.40 / 67.06 | no disponible | no disponible |
| DeCo-XXL/16 | 1.1B | — | 83.09 | 69.42 | 60.89 / 58.67 | no disponible | no disponible |
| PixNerd-XXL/16 | 1.2B | — | 73.00 | 71.17 | 59.90 / 59.56 | no disponible | no disponible |

DRAFT y DRAFT-R compiten en el rango de 900M-1.2B parametros de generacion texto-a-imagen en espacio de pixeles. MiniT2I-L/16 obtiene mejores puntuaciones en GenEval y TIIF, mientras que DRAFT-R supera a DeCo-XXL/16 y PixNerd-XXL/16 en GenAI-Bench. La principal diferencia de DRAFT es su mecanismo de descripcion intermedia editable, no sus puntuaciones brutas.

## Limitaciones y advertencias

- Los checkpoints DRAFT y DRAFT-R, la configuracion y las estadisticas de normalizacion no estan subidos a Hugging Face; solo la implementacion de referencia esta en GitHub. El modelo no es ejecutable tal cual desde el repositorio de Hugging Face.
- Licencia pendiente de aprobacion del autor ("pending-author-approval"); el uso comercial no esta garantizado y debe consultarse el enlace de limitaciones y uso.
- Solo soporta ingles.
- Las puntuaciones de texto de la Tabla 3 provienen de un banco de validacion que comparte registros con los manifiestos de entrenamiento; su condicion de held-out independiente no esta verificada.
- La edicion mediante decodificacion y re-codificacion puede alterar la imagen incluso sin editar palabras; se recomienda comparar con el control sin editar.
- Riesgo de alucinacion y sesgos: no se han publicado analisis especificos en la informacion disponible.
- La generacion continua no incluye la decodificacion y re-codificacion opcionales en la latencia reportada; el coste real extremo a extremo puede ser mayor si se usan esas funciones.
- No hay datos sobre cuantizacion, por lo que el despliegue en hardware limitado no esta validado.

## Enlaces

- Hugging Face: https://huggingface.co/wolfvoid/DRAFT
- Codigo: https://github.com/wolfvoid/DRAFT
- Dataset card: https://huggingface.co/datasets/wolfvoid/DRAFT-PDI
- Licencia y limitaciones: https://huggingface.co/wolfvoid/DRAFT#limitations-and-use
- Codificador congelado: https://huggingface.co/google/flan-t5-large
- Imagen teaser: https://raw.githubusercontent.com/wolfvoid/DRAFT/6019b4fac42f851ba01179619d41bfb26ccf9d86/assets/teaser.png
- Diagrama de arquitectura: https://raw.githubusercontent.com/wolfvoid/DRAFT/6019b4fac42f851ba01179619d41bfb26ccf9d86/assets/architecture.png

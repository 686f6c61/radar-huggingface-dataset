# tenet-lab/Tenet-Gemma-4-E4B-Terse-Unslop-v4-GGUF

## Resumen

Tenet-Gemma-4-E4B-Terse-Unslop-v4-GGUF es una cuantizacion standalone en formato GGUF del modelo multimodal google/gemma-4-E4B-it, publicada por el laboratorio independiente tenet-lab. El modelo base es un transformer de Google con aproximadamente 7.518 millones de parametros totales y capacidad image-text-to-text (vision y lenguaje), distribuido bajo licencia Apache-2.0. La release aplica una tecnica propia denominada "Stage-1 Lancet Terse-Unslop subspace surgery" con el preset terse-think, orientada a reducir la verbosidad y el estilo "slop" en las respuestas generadas.

El resultado es un paquete de cuantizaciones (Q4_K_M, Q8_0, IQ4_XS) calibradas con una importance matrix de 10 chunks multi-dominio (prosa, matematicas, AST de Python y unified-diff), que protege la cabeza de salida, los embeddings de tokens y las proyecciones PLE de las 42 capas. Segun la model card, el autor reporta que el drift de Per-Layer Embedding es de 0.0 en todas las capas, lo que sugiere que la cuantizacion preserva fielmente las proyecciones especificas del modelo original.

La relevancia actual del modelo reside en su enfoque de gobernanza y despliegue en dispositivo: apunta a equipos y empresas de EE. UU. y la UE que necesitan un modelo Apache-2.0 ejecutable en portatiles de 6-8 GB, Macs con Apple Silicon y moviles mediante PocketPal, Ollama, LM Studio o llama.cpp. La model card declara un throughput de aproximadamente 70-72 tok/s y resultados de 87.50% (Q4_K_M), 89.17% (Q8_0) y 90.83% (IQ4_XS) de media macro en GSM8K y HumanEval.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) con Per-Layer Embeddings (PLE), derivado de google/gemma-4-E4B-it |
| Parametros totales | 7.518.069.290 (dato real de safetensors) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada; el ejemplo de llama-server usa `-c 16384` |
| Tipos de cuantizacion | CKA-Q4_K_M, CKA-Q8_0, CKA-IQ4_XS; proyector vision en F16; imatrix.dat |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp, Ollama, LM Studio, PocketPal) |

## Arquitectura y entrenamiento

El modelo es una cuantizacion del base google/gemma-4-E4B-it, un transformer multimodal con proyector de vision (mmproj) que procesa entradas de imagen y texto. La arquitectura incorpora Per-Layer Embeddings (PLE) en 42 capas, con modulos `embed_tokens_per_layer`, `per_layer_input_gate` y `per_layer_projection`. La release de tenet-lab no reentrena el modelo base: aplica una "Stage-1 Lancet Terse-Unslop subspace surgery" con preset terse-think, cuyo objetivo declarado es eliminar el estilo verboso ("unslop") manteniendo el razonamiento, y conserva intacto el proyector multimodal de vision.

La calibracion de la cuantizacion se realiza con una importance matrix de 10 chunks que combina prosa, matematicas, AST de Python y unified-diff, protegiendo la cabeza de salida, los embeddings de tokens y las proyecciones PLE. La model card afirma un drift de PLE de 0.0 en las 42 capas. Se incluyen artefactos de procedencia (`tenet_report.json`, `lancet_recipe.json`) para reproducir la cirugia con la CLI tenet-lab. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto conversacional y razonamiento en modo "terse" (no-thinking), con la opcion de desactivar el razonamiento mediante `--reasoning off`.
- Capacidades multimodales de vision: procesamiento de imagenes y texto (pipeline image-text-to-text) mediante el proyector `mmproj-model-f16.gguf`, util para capturas de pantalla y diagramas.
- Generacion de codigo y matematicas: la model card reporta evaluacion en HumanEval (pass@1) y GSM8K (0-shot).
- Soporte de tool calling y function calling: los tags incluyen `endpoints_compatible`, lo que sugiere compatibilidad con endpoints de API tipo OpenAI, aunque no se detalla el mecanismo en la informacion disponible.
- Capacidades de agente y razonamiento multi-paso: la CLI tenet-lab permite auditorias de AppSec con triage determinista de 2 turnos.
- Capacidades multilingues: no disponibles (no se especifican idiomas).
- Capacidad especial: modo "Terse-Unslop" orientado a respuestas concisas y sin relleno, y un LoRA opcional AppSec-Pro v4 (168 modulos SwiGLU/GeGLU) para parcheo de vulnerabilidades en caja blanca.

## Casos de uso

- Asistente de codigo en portatil: con la cuantizacion IQ4_XS (4.72 GiB) el modelo cabe en equipos de 6 GB y permite autocompletado, explicacion y refactorizacion de codigo en local, sin enviar codigo a la nube, gracias a su soporte de llama.cpp y Ollama.
- Revision de seguridad de aplicaciones (AppSec): combinado con el LoRA AppSec-Pro v4 y la CLI `tenet audit`, permite triage determinista de vulnerabilidades sobre un repositorio contra un servidor llama-server local, adecuado para entornos con requisitos de gobernanza US/EU.
- Atencion al cliente en dispositivo: el modelo puede gestionar conversaciones multi-turno y, con el proyector de vision, interpretar capturas o diagramas enviados por el usuario, desplegado en moviles con PocketPal.
- Procesamiento de documentacion tecnica con imagenes: al ser image-text-to-text, puede extraer informacion de diagramas, capturas de pantalla y esquemas combinados con texto, util en herramientas de soporte y documentacion.
- Generacion de codigo en pipelines de CI/CD: la compatibilidad con endpoints tipo OpenAI (`endpoints_compatible`) permite integrarlo en flujos automatizados de revision de parches y generacion de tests, con la ventaja de ser Apache-2.0 para uso comercial.
- Despliegue air-gapped y auditoria de modelos: la CLI tenet-lab permite inspeccionar la salud de la cuantizacion GGUF en menos de un segundo y reproducir la receta de cirugia, util para equipos que necesitan trazabilidad y procedencia verificable.
- Prototipado rapido en Mac con Apple Silicon: la variante Q8_0 (7.45 GiB) ofrece calidad cercana a BF16 en equipos de 10-16 GB, adecuada para desarrollo y evaluacion local de aplicaciones multimodales.

## Benchmarks y rendimiento

Datos reportados en la model card (llama.cpp CUDA, temp=0, reasoning off):

| Variante | Huella | GSM8K (0-shot) | HumanEval (pass@1) | Media macro | Throughput (H200, 1 slot) |
|---|---|---|---|---|---|
| CKA-Q4_K_M | 4.97 GiB | 83.33% | 91.67% | 87.50% | 72.1 tok/s |
| CKA-Q8_0 | 7.45 GiB | 86.67% | 91.67% | 89.17% | 72.1 tok/s |
| CKA-IQ4_XS | 4.72 GiB | 85.00% | 96.67% | 90.83% | 69.9 tok/s |

No se han publicado en la informacion disponible resultados de MMLU ni comparaciones directas con otros modelos en la model card.

## Requisitos de hardware

- VRAM estimada: Q4_K_M ~4.97 GiB; IQ4_XS ~4.72 GiB; Q8_0 ~7.45 GiB; el proyector de vision F16 anade ~944.5 MiB si se usa.
- GPU recomendadas: H200 para el throughput reportado; cualquier GPU con suficiente VRAM para la variante elegida.
- Cabe en GPU de consumo: si, en portatiles de 6-8 GB (Q4_K_M e IQ4_XS) y en Macs de 10-16 GB (Q8_0).
- Opciones de despliegue: Ollama (`ollama run hf.co/...:Q4_K_M`), LM Studio, llama.cpp (`llama-server`), PocketPal en movil y la CLI tenet-lab.
- Latencia y throughput: ~70-72 tok/s en H200 con 1 slot segun la model card; no se dispone de datos para GPU de consumo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calidad reportada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Tenet-Gemma-4-E4B-Terse-Unslop-v4 (este) | 7.518 M totales | no disponible | 87.5%-90.8% media macro (GSM8K+HumanEval) | Apache-2.0 | GGUF en HF |
| Tenet-Qwen3.5-4B-Terse-Unslop-v4 | no disponible | no disponible | 83.3%-88.3% media macro | Apache-2.0 (segun matriz) | GGUF en HF |
| Tenet-Gemma-4-14B-A4B-Compact-Terse-Unslop-v4 | no disponible | no disponible | 95.8%-96.7% media macro | Apache-2.0 (segun matriz) | GGUF en HF |
| google/gemma-4-E4B-it (base) | 7.518 M totales | no disponible | no disponible | Apache-2.0 | safetensors en HF |

Las comparaciones con modelos de otros laboratorios (Qwen, Llama, etc.) no estan disponibles en la informacion proporcionada.

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos ni evaluaciones de sesgo; se desconoce el comportamiento en dominios sensibles.
- Riesgo de alucinacion no cuantificado: no se han publicado evaluaciones de factualidad en la informacion disponible.
- El modo "terse" y la cirugia Unslop pueden alterar el estilo y, potencialmente, la exhaustividad de las respuestas; conviene validar en la tarea concreta.
- No se especifican los idiomas soportados; el rendimiento fuera del ingles no esta documentado.
- La licencia Apache-2.0 permite uso comercial, pero el modelo base y los artefactos derivados deben verificarse contra los terminos de Google para gemma-4-E4B-it.
- El LoRA AppSec-Pro v4 es un add-on opcional distribuido por separado; su disponibilidad y terminos no se detallan en la informacion proporcionada.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, por lo que la validacion comunitaria es inexistente.
- Los benchmarks reportados son del autor y no han sido verificados de forma independiente; los resultados en H200 no garantizan el mismo throughput en hardware de consumo.

## Enlaces

- Hugging Face: https://huggingface.co/tenet-lab/Tenet-Gemma-4-E4B-Terse-Unslop-v4-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- Paper v4 (DOI): https://doi.org/10.5281/zenodo.24945467
- Informe de sistemas (DOI): https://doi.org/10.5281/zenodo.24845085
- Web de Tenet Lab: https://tenet-lab.org
- CLI en PyPI: https://pypi.org/project/tenet-lab/
- Notebook Colab: https://colab.research.google.com/github/mrAndreyIsachenko/tenet-lab/blob/main/notebooks/tenet_1click_colab_t4.ipynb
- Modelo hermano Qwen3.5-4B: https://huggingface.co/tenet-lab/Tenet-Qwen3.5-4B-Terse-Unslop-v4-GGUF
- Modelo hermano Gemma-4-14B-A4B: https://huggingface.co/tenet-lab/Tenet-Gemma-4-14B-A4B-Compact-Terse-Unslop-v4-GGUF

# sunkencity/Qwen4-35B-A3B-OBLITERATED-MTP-GGUF

## Resumen
Qwen4-35B-A3B-OBLITERATED-MTP-GGUF es una cuantizacion en formato GGUF del modelo Qwen4-35B-A3B en su variante "abliterated" (sin censura), publicada por el usuario sunkencity a partir del modelo base OBLITERATUS/Qwen4-35B-A3B-OBLITERATED. Se trata de un modelo de arquitectura MoE (Mixture of Experts) con aproximadamente 35.000 millones de parametros totales y 3.000 millones activos, orientado a tareas multimodales de imagen-texto a texto, segun la etiqueta de pipeline image-text-to-text.

Lo distintivo de este repositorio es que incluye el cabezal oficial de prediccion multi-token (MTP / NextN) de Qwen, lo que permite usar la decodificacion especulativa nativa de llama.cpp (`--spec-type draft-mtp`). El autor afirma que, en su primera publicacion, era el unico GGUF sin censura de Qwen4-35B-A3B en el Hub que incluia los tensores MTP. El repositorio se reconstruyo el 17 de diciembre de 2026 con el cabezal MTP actualizado de Qwen, publicado los dias 7 y 8 de diciembre de 2026.

El modelo se distribuye bajo licencia Apache 2.0, con pesos en GGUF y un proyector de vision separado (mmproj). Esta pensado para ejecutarse en llama.cpp y LM Studio, con soporte de vision y de decodificacion especulativa.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts) tipo transformer, con cabezal MTP (NextN) incluido |
| Parametros totales | 35B (segun el nombre del modelo; el recuento no esta verificado) |
| Parametros activos | 3B (A3B, segun el nombre del modelo) |
| Longitud de contexto | no disponible (las pruebas de velocidad usan una ventana de 16.384 tokens) |
| Tipos de cuantizacion | Q8_0 (8,51 bits por peso) y Q4_K_M (5,12 bits por peso); proyector de vision en Q8_0 |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp, LM Studio) |

## Arquitectura y entrenamiento
El modelo emplea una arquitectura MoE con 35.000 millones de parametros totales y 3.000 millones activos por token, segun la nomenclatura del propio nombre. Incluye un bloque MTP completo (`blk.40.*`, 30 tensores, entre ellos `blk.40.nextn.*` con eh_proj, enorm, hnorm y los pesos del cabezal de hyper-connection), convertido y cuantizado junto con el tronco por una version actual de llama.cpp. Este cabezal MTP permite decodificacion especulativa: el cabezal propone los siguientes tokens y el modelo principal los verifica en una sola pasada.

La variante "abliterated" proviene del modelo base OBLITERATUS/Qwen4-35B-A3B-OBLITERATED, que a su vez deriva de Qwen4-35B-A3B. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO. El autor indica que la reconstruccion del 17 de diciembre de 2026 incorpora el cabezal MTP actualizado de Qwen, con una tasa de aceptacion de tokens redactados del 81 al 88% en codigo para el archivo Q8_0, frente al 61-64% con el cabezal anterior. El tronco principal del archivo Q8_0 es identico bit a bit a la primera version.

## Capacidades
- Generacion de texto y razonamiento, con modo de pensamiento (thinking) activado por defecto y opcion de desactivarlo.
- Generacion de codigo: el autor reporta pruebas con modulos Python y tests, y velocidad de escritura de codigo de hasta 106 tokens por segundo con MTP en Q8_0.
- Capacidades multimodales de imagen-texto a texto: requiere el proyector de vision `mmproj-Qwen4-35B-A3B-Q8_0.gguf` para entrada de imagenes.
- Decodificacion especulativa nativa mediante el cabezal MTP (`--spec-type draft-mtp` en llama.cpp).
- Procesamiento de documentos largos: las pruebas incluyen un documento tecnico de 9.200 tokens con resumen.
- Modelo "abliterated" / "uncensored": se ha eliminado la censura del modelo base, lo que amplia el rango de respuestas generadas.
- No se menciona soporte de tool calling ni de agentes en la informacion disponible.

## Casos de uso
- Generacion de codigo asistida en local: con MTP activado, el archivo Q8_0 alcanza 105,7 tokens por segundo en un modulo Python con tests (frente a 68,8 sin MTP), lo que lo hace adecuado para autocompletado y generacion de codigo en estaciones de trabajo con 64 GB de memoria unificada o GPUs grandes.
- Resumen de documentacion tecnica larga: el modelo procesa prompts de 9.200 tokens y genera resumenes a 87-98,9 tokens por segundo con MTP, util para pipelines de analisis documental.
- Analisis de imagenes en local: con el proyector mmproj Q8_0, el modelo acepta entrada de imagen y texto, adecuado para tareas de descripcion o extraccion de informacion de imagenes sin depender de la nube.
- Investigacion sobre decodificacion especulativa: el repositorio incluye scripts de reproduccion y resultados brutos, lo que lo convierte en una referencia practica para medir el impacto de MTP en distintos tipos de texto.
- Despliegue en Apple Silicon: el autor recomienda los builds MLX para Mac (106 tokens por segundo en M4 Max frente a 69 del Q8_0 GGUF), lo que lo hace util para desarrollo local en portatiles con memoria unificada.
- Experimentacion con modelos sin censura: para equipos que necesitan evaluar el comportamiento de un modelo abliterated en tareas de red teaming o generacion de contenido sin filtros, con la advertencia de las implicaciones eticas y legales.
- Inferencia en maquinas con 48 GB: el archivo Q4_K_M (36,08 GB) esta pensado para equipos de 48 GB, lo que permite ejecutar un MoE de 35B en hardware de gama alta de consumo.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El autor si publica mediciones de velocidad en un MacBook Pro con Apple M4 Max (128 GB, macOS 27.2.1) con llama.cpp:

| Archivo | Decodificacion | Ensayo (tok/s) | Modulo Python (tok/s) | Documento largo (tok/s) |
|---|---|---|---|---|
| Q8_0 | plano | 68,8 | 68,8 | 67,2 |
| Q8_0 | MTP | 65,6 (0,95x) | 105,7 (1,54x) | 87,0 |
| Q4_K_M | plano | 82,9 | 82,8 | 80,6 |
| Q4_K_M | MTP | 74,7 (0,90x) | 126,3 (1,53x) | 98,9 |

Lectura de prompt: 985-1.121 tok/s; tiempo hasta el primer token: 8,22-9,35 s. Tasa de aceptacion de tokens redactados con MTP: 81-88% en codigo Python (Q8_0, thinking off), frente a 61-64% con el cabezal anterior.

## Requisitos de hardware
- VRAM/memoria estimada: Q8_0 ocupa 59,99 GB (55,9 GiB) y Q4_K_M ocupa 36,08 GB (33,6 GiB), mas 0,61 GB del proyector de vision.
- GPU recomendadas: GPUs grandes para Q8_0 (el autor menciona Macs con 64 GB o mas de memoria unificada y GPUs grandes); el Q4_K_M esta pensado para maquinas de 48 GB.
- En GPU de consumo: el Q4_K_M (36,08 GB) puede caber en GPUs de 48 GB como la RTX A6000 o configuraciones multi-GPU; no se indica compatibilidad con GPUs de 24 GB.
- Opciones de despliegue: llama.cpp (con soporte MTP via `--spec-type draft-mtp`), LM Studio; el autor recomienda builds MLX en Apple Silicon para mayor velocidad.
- Latencia y throughput estimados: en M4 Max con llama.cpp, 65,6-126,3 tok/s segun archivo, modo y tarea; lectura de prompt de 985-1.121 tok/s; tiempo hasta el primer token de 8,22-9,35 s en los escenarios medidos.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-OBLITERATED-MTP-GGUF (este) | 35B totales / 3B activos | no disponible | 105,7 tok/s en codigo (M4 Max, Q8_0 MTP) | Apache 2.0 | GGUF en Hugging Face |
| OBLITERATUS/Qwen4-35B-A3B-OBLITERATED (modelo base) | 35B totales / 3B activos | no disponible | no disponible | Apache 2.0 | Hugging Face (sin MTP en sus GGUF, segun el autor) |
| Qwen4-35B-A3B-OBLITERATED-MTP-MLX-oQ6e | 35B totales / 3B activos | no disponible | 106 tok/s (M4 Max, MLX) | Apache 2.0 | Hugging Face (build MLX del mismo autor) |

Los datos de comparacion disponibles son limitados; no se dispone de benchmarks de calidad ni de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias
- El modelo es una variante "abliterated" / "uncensored": se ha eliminado la censura del modelo base, lo que implica riesgo de generar contenido inapropiado, inseguro o no alineado con politicas de uso.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no hay datos de evaluacion de fiabilidad en la informacion disponible.
- Soporte de idiomas limitado al ingles segun la etiqueta `language: en`.
- El contexto maximo no esta documentado; las pruebas de velocidad usan 16.384 tokens, pero no se confirma como limite oficial.
- La cuantizacion Q4_K_M se aleja de forma medible del archivo de 8 bits, y con MTP activado su texto difiere de la decodificacion sin MTP.
- MTP no siempre acelera: en texto de ensayo con thinking off la velocidad baja a 0,90-0,95x respecto a la decodificacion plana; solo ayuda en texto predecible como codigo.
- El recuento de parametros no esta verificado y no debe inferirse tamano de pesos ni VRAM a partir de el.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias sobre el comportamiento del modelo abliterated en produccion.
- El modelo base no incluye los tensores MTP en sus GGUF (segun el autor, comprobado el 17 de diciembre de 2026), por lo que este repositorio es necesario para usar la decodificacion especulativa.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/sunkencity/Qwen4-35B-A3B-OBLITERATED-MTP-GGUF
- Modelo base: https://huggingface.co/OBLITERATUS/Qwen4-35B-A3B-OBLITERATED
- Build MLX recomendado para Apple Silicon: https://huggingface.co/sunkencity/Qwen4-35B-A3B-OBLITERATED-MTP-MLX-oQ6e
- Revision primera publicacion: https://huggingface.co/sunkencity/Qwen4-35B-A3B-OBLITERATED-MTP-GGUF/tree/8442de4372ad6417af4eaec2eb93348788b64d83
- Resultados brutos: https://huggingface.co/sunkencity/Qwen4-35B-A3B-OBLITERATED-MTP-GGUF/tree/main/results
- Scripts de reproduccion: https://huggingface.co/sunkencity/Qwen4-35B-A3B-OBLITERATED-MTP-GGUF/tree/main/reproduce

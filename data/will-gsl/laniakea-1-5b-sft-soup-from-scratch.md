# WILL-GSL/Laniakea-1.5B-SFT-Soup-from-scratch

## Resumen

Laniakea-1.5B-SFT-Soup-from-scratch es un modelo de generacion de texto de 1.513.627.776 parametros (~1,51B) publicado por WILL-GSL. No es un fine-tune de un modelo existente: todos los pesos proceden de un preentrenamiento propio desde cero de 45,8B tokens, desarrollado en una implementacion PyTorch personalizada y exportado a la arquitectura nativa `Qwen3ForCausalLM` para cargarse con `transformers` estandar sin `trust_remote_code`.

El checkpoint publicado no corresponde a un unico entrenamiento, sino a una mezcla lineal de pesos ("weight soup") que combina el checkpoint general SFT-10.2 final (peso 0,40) con cinco especialistas SFT/DPO de 0,12 cada uno: conocimiento, formato, agente+codigo, traduccion chino-ingles y ingles. Segun el autor, la mezcla supera de forma consistente a cualquier brazo individual en evaluaciones generales, manteniendo la amplitud del modelo base y absorbendo especializacion.

Es relevante para desarrolladores e investigadores que quieran un modelo pequeno (~1,5B), con contexto de 4096 tokens, licencia MIT y carga directa en transformers/TGI/endpoints compatibles, asi como para estudiar tecnicas de model merging en modelos entrenados desde cero. El propio autor lo etiqueta como "research preview": no ha recibido RLHF ni red-teaming de seguridad tras la mezcla.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only, exportado a `Qwen3ForCausalLM` (RoPE, GQA, QK-norm, SwiGLU, RMSNorm, embeddings atados, `head_dim=144`) |
| Parametros totales | 1.513.627.776 (~1,51B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 4096 tokens |
| Tipos de cuantizacion | No disponible en la informacion proporcionada (pesos publicados en safetensors; el ejemplo de inferencia usa bfloat16) |
| Idiomas soportados | Chino (zh) e ingles (en) |
| Licencia | MIT |
| Formato de pesos | safetensors (repo de 3,0 GB) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only con atencion por RoPE y GQA, normalizacion QK-norm, capas SwiGLU, RMSNorm, embeddings atados y `head_dim=144`. El entrenamiento parte de cero en una implementacion PyTorch propia sobre 45,8B tokens y posteriormente se ha adaptado a la arquitectura nativa de Qwen3 para su exportacion; el autor reporta una coincidencia de logits entre el modelo original y el exportado con coseno 0,999686 y diferencia maxima absoluta de 0,2969.

El checkpoint distribuido es una mezcla lineal de pesos que suma 1,0: SFT-10.2 final (0,40, base general), V31 knowledge (0,12, conocimiento), V31 format (0,12, instrucciones/formato/EQ), V32 agent+code (0,12, tool calls y codigo), V33-DPO2 (0,12, traduccion zh<->en, refinado con DPO) y V28 English (0,12, ingles). La mezcla no recibio entrenamiento adicional. No se ha aplicado RLHF ni evaluacion de seguridad red-team sobre el modelo fusionado. No hay informacion sobre la composicion detallada del corpus de preentrenamiento ni sobre el uso de otras tecnicas como decodificacion especulativa.

## Capacidades

- Generacion de texto en chino e ingles en modo completado; no dispone de plantilla de chat y el autor recomienda usar prompts de tipo "问：<pregunta>\n答：".
- Conocimiento general, con mejora en la dimension de knowledge del tablero interno (88 frente a 83 del base).
- Razonamiento y matematicas basicas: la fusion eleva GSM8K-100 de 11,0% a 22,0% y GSM8K completo a 17,06%.
- Seguimiento de instrucciones y formato: IFEval-150 estricto pasa de 6,0% a 11,33%.
- Tool calling / function calling: BFCL-100 mejora de 61,0% a 69,0% y BFCL-400 de 56,25% a 61,25%, gracias al brazo V32 agent+code.
- Traduccion zh<->en y generacion creativa (la dimension creative sube de 13 a 17 en el tablero interno).
- Capacidad multilingue limitada solo a chino e ingles; no hay soporte documentado de vision, audio ni modo de razonamiento explicito con etiquetas think.
- No es un asistente conversacional afinado para chat.

## Casos de uso

- Traduccion y localizacion chino-ingles en pipelines de contenido: el peso del brazo V33-DPO2 orientado a traduccion convierte al modelo en una opcion ligera para traducir cadenas de UI, documentacion tecnica o articulos por lotes en un servicio de bajo coste, cargandolo en bfloat16 en una unica GPU consumer.
- Relleno y generacion asistida con prompts de completado: entornos donde ya existe una plantilla fija "问：<pregunta>\n答：" o "Question: ...\nAnswer:" (el modelo no tiene chat template) pueden emplearlo para respuestas cortas y deterministicas con `do_sample=False`.
- Servicios de inferencia con TGI y endpoints compatibles: las etiquetas `text-generation-inference` y `endpoints_compatible` permiten desplegarlo tras la API de Hugging Face o en un servidor TGI propio para exponer un endpoint HTTP estandar sin codigo personalizado.
- Prototipado academico de merges de pesos: investigadores que estudian tecnicas de model soup pueden reproducir la combinacion 0,40 + 5 x 0,12 y compararla contra el base SFT-10.2 usando el mismo tablero interno, aprovechando que todos los pesos y el script de exportacion estan documentados.
- Evaluacion y diagnostico de modelos entrenados desde cero: como checkpoint de 1,5B con licencia MIT, sirve de base para experimentos de RLHF, red-teaming o ajuste con DPO sobre un modelo propio y completamente trazable frente a un derivado de Qwen.
- Generacion de codigo sencillo y manipulacion de formato en tareas de bajo riesgo: la dimension code sube de 2 a 4 y format de 20 a 21 en el tablero interno; util para generar fragmentos cortos o reformatear texto en lotes, no para producir codigo de produccion sin revision.
- Agentes y function calling en entornos restringidos de VRAM: BFCL-100 al 69% en un modelo de 1,5B lo hace viable para prototipar llamadas a herramientas en hardware de 4-8 GB de VRAM, aunque conviene validar los resultados con casos propios.

## Benchmarks y rendimiento

Los resultados publicados son de evaluacion interna y subconjuntos oficiales acotados; no provienen de leaderboards de terceros. El autor aclara que no se afirma significancia estadistica y que las cifras son estimaciones puntuales.

| Metrica | SFT-Soup | SFT-10.2 base (misma regla) |
|---|---:|---:|
| 610-v3en (tablero interno, 610 items) | 354/610 (58,0%) | 334/610 (54,8%) |
| 610-v3 (tablero anterior) | 351/610 | 333/610 |
| General140_v25 (subconjunto) | 85/140 | 83/140 |
| CMMLU-150 (subconjunto oficial) | 32/150 (21,33%) | 30/150 (20,0%) |
| IFEval-150 estricto (subconjunto oficial) | 17/150 (11,33%) | 9/150 (6,0%) |
| GSM8K-100 (subconjunto oficial) | 22/100 (22,0%) | 11/100 (11,0%) |
| BFCL-100 (subconjunto oficial) | 69/100 (69,0%) | 61/100 (61,0%) |
| BFCL-400 (conjunto simple oficial) | 245/400 (61,25%) | 225/400 (56,25%) |
| CMMLU-2000 (test oficial completo) | 462/2000 (23,1%) | no disponible |
| GSM8K completo (1.319 items) | 225/1319 (17,06%) | no disponible |

Desglose del tablero interno 610-v3en (soup frente a base): knowledge 88 vs 83, safety 56 vs 50, creative 17 vs 13, reasoning 32 vs 28, english 32 vs 31, format 21 vs 20, eq 17 vs 16, translation 42 vs 41, code 4 vs 2, agent 43 vs 48. El descenso en la dimension agent del tablero interno contradice la mejora en BFCL (69% frente a 61% en BFCL-100), algo que el autor documenta sin resolver.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 3,0-3,5 GB de pesos, mas activaciones del KV cache; con 4096 tokens de contexto el cache de atencion anade un margen que depende del numero de capas, no disponible en la informacion proporcionada.
- En cuantizacion de 8 bits o 4 bits no hay ficheros GGUF ni cuantizados publicados en el repo; se requeriria cuantizacion propia.
- GPU recomendadas: cualquier GPU con 8 GB o mas de VRAM (RTX 4060, RTX 3060 12 GB, RTX 4070, T4/L4) para bfloat16 en precision completa de activaciones; A100 y H100 no son necesarias.
- Cabe en GPU consumer si se dispone de al menos 8 GB de VRAM; en 4 GB solo con cuantizacion externa.
- Opciones de despliegue: `transformers` con `AutoModelForCausalLM` y `device_map="auto"`, Text Generation Inference (etiqueta `text-generation-inference`), endpoints compatibles de Hugging Face; llama.cpp, Ollama y vLLM no estan mencionados en la informacion proporcionada.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se han publicado comparativas con modelos externos en la informacion disponible. Los unicos datos comparativos son internos frente a su version base SFT-10.2 (ver la tabla de benchmarks), que se resumen aqui:

| Aspecto | Laniakea-1.5B-SFT-Soup | Laniakea-1.5B SFT-10.2 base | Qwen3 1,5B u otros | Punto de comparacion |
|---|---|---|---|---|
| Parametros | 1,51B | 1,51B | no disponible | no disponible |
| Contexto | 4096 | 4096 | no disponible | no disponible |
| Tablero interno 610-v3en | 58,0% | 54,8% | no disponible | no disponible |
| BFCL-100 | 69,0% | 61,0% | no disponible | no disponible |
| Licencia | MIT | no disponible | no disponible | no disponible |

El propio autor enfatiza que no es un checkpoint de Qwen ni un fine-tune de Qwen; la coincidencia de arquitectura con `Qwen3ForCausalLM` es solo de exportacion.

## Limitaciones y advertencias

- Modelo en estado "research preview": no ha recibido RLHF ni red-teaming de seguridad tras la fusion de pesos; la evaluacion de seguridad es solo la dimension safety del tablero interno (56 frente a 50).
- Riesgo de alucinacion alto: los resultados en CMMLU-2000 (23,1%) y GSM8K completo (17,06%) son bajos, y el conocimiento factico en chino e ingles es limitado para un modelo de este tamano.
- Contexto de solo 4096 tokens, insuficiente para documentos largos, repositorios de codigo o conversaciones extensas.
- Idiomas restringidos a chino e ingles; no hay soporte documentado de espanol, y el tablero sustituyo seis items heredados de traduccion indonesia por seis ingleses, por lo que la cobertura multilingue es minima.
- No dispone de plantilla de chat ni de ajuste conversacional; usarlo como asistente requiere adaptar los prompts o aplicar un SFT adicional.
- Los benchmarks publicados son evaluacion interna (tablero 610-v3en) y subconjuntos acotados (100 y 150 items); no deben interpretarse como resultados de leaderboards de terceros ni como significativos estadisticamente.
- Inconsistencia entre metricas internas: la dimension agent del tablero baja (43 frente a 48) mientras BFCL mejora; conviene validar agentes con casos propios.
- Los resultados en codigo son bajos (dimension code: 4 frente a 2 en una escala interna); no es adecuado para generacion de codigo en produccion sin revision humana.
- Licencia MIT: permite uso comercial y modificaciones sin restricciones adicionales, pero el autor no ofrece garantias ni soporte sobre el checkpoint.
- Estado de disponibilidad: 0 descargas y 0 likes en el Hub; el modelo es muy reciente (creado el 2026-12-30) y no existe validacion comunitaria independiente.
- Los identificadores internos de los brazos y del tablero de evaluacion no estan reproducidos publicamente; la comparacion con otras soluciones se limita al documento SFT-Soup-report.md del propio repositorio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/WILL-GSL/Laniakea-1.5B-SFT-Soup-from-scratch
- Modelo base / SFT-10.2 final: https://huggingface.co/WILL-GSL/Laniakea-1.5B-from-scratch
- Repositorio de entrenamiento: https://github.com/Apple-TWININGS/Training-1.514B-from-scratch
- Informe de la mezcla de pesos: `SFT-Soup-report.md` (dentro del repo del modelo)
- Informe de exportacion: `export_report.json` (dentro del repo del modelo)
- Script de inferencia de ejemplo: `inference_example.py` (dentro del repo del modelo)

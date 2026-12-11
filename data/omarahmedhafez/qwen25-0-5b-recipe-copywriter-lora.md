# Omarahmedhafez/qwen25-0.5b-recipe-copywriter-lora

## Resumen

`Omarahmedhafez/qwen25-0.5b-recipe-copywriter-lora` es un adaptador LoRA entrenado sobre `Qwen/Qwen2.5-0.5B-Instruct` para la generacion de fichas de recetas estructuradas en JSON con un estilo editorial inspirado en HelloFresh. Lo desarrolla el usuario de Hugging Face Omarahmedhafez y esta pensado para transformar briefs de productos culinarios (SKU) en paginas de receta listas para produccion, con pasos numerados y escalado de raciones.

El adaptador se ha entrenado en dos fases: un ajuste supervisado (SFT) con 100 ejemplos curados y una alineacion posterior con DPO sobre 80 pares de preferencia, incluyendo revisiones editoriales humanas. El objetivo declarado es forzar un esquema JSON estricto (`GeneratedCopyPayload`), un formato de seis pasos y llamadas de alérgenos al estilo FDA, ademas de ajustar la longitud SEO de los textos.

Es relevante como ejemplo de pipeline de post-entrenamiento completo (SFT + DPO con TRL) sobre un modelo muy pequeno (0,5B parametros), lo que permite ejecutarlo en hardware modesto. No obstante, los resultados de evaluacion publicados por el autor muestran un deterioro severo de la validez del esquema JSON tras el ajuste, un dato critico que debe tenerse en cuenta antes de cualquier uso en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5) con adaptador LoRA (PEFT) |
| Parametros totales | 0,5B en el modelo base; el adaptador LoRA anade un numero no especificado de parametros |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del modelo base Qwen2.5-0.5B-Instruct) |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; la cuantizacion depende del modelo base) |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador LoRA PEFT) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre `Qwen/Qwen2.5-0.5B-Instruct`, un transformer decoder-only de 0,5B parametros. La configuracion LoRA emplea `r=16`, `lora_alpha=32`, `lora_dropout=0.05` y modulos objetivo `q_proj`, `k_proj`, `v_proj` y `o_proj`. El entrenamiento se realizo de forma remota con Hugging Face Jobs sobre una NVIDIA A10G en `bf16`.

La primera fase (SFT, `trl.SFTTrainer`) uso 100 ejemplos curados del dataset `Omarahmedhafez/culinary-recipe-pages-sft-dpo` (`sft_train.jsonl`) para imponer el esquema JSON, el formato de seis pasos y las indicaciones de escalado a 2, 4 y 6 raciones. La segunda fase (DPO, `trl.DPOTrainer`, `beta=0.1`) uso 80 pares contrastivos (`dpo_train.jsonl`) con revisiones editoriales humanas para alinear la voz de marca, ajustar la longitud SEO, reforzar la fidelidad de ingredientes y afinar las llamadas de alérgenos. Los resultados de DPO reportados son: perdida DPO de 0,0856, precision de recompensa de 1,0 y margen de recompensa (elegido menos rechazado) de 12,9549.

## Capacidades

- Generacion de texto conversacional y estructurado en ingles.
- Generacion de fichas de receta en JSON segun el esquema `GeneratedCopyPayload` (objetivo declarado, aunque con baja tasa de exito en la evaluacion publicada).
- Formato de recetas en seis pasos con indicaciones de escalado a 2, 4 y 6 raciones.
- Ajuste de longitud de textos para SEO en resultados de busqueda (objetivo declarado).
- Llamadas de alérgenos al estilo FDA (objetivo declarado).
- Fidelidad de ingredientes respecto al brief de entrada (objetivo declarado via DPO).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: solo ingles declarado.
- Capacidades especiales (vision, audio, modo thinking): no disponible.

## Casos de uso

- Generacion de fichas de receta para tiendas de kits de comida: el adaptador transforma un brief de SKU en una pagina de receta con ingredientes, pasos y escalado de raciones, reduciendo el trabajo editorial manual en catalogos grandes.
- Prototipado de pipelines editoriales asistidos: sirve para experimentar con un flujo SFT + DPO sobre un modelo de 0,5B antes de escalar a modelos mayores, dado su bajo coste de inferencia.
- Generacion de metadatos SEO para recetas: el entrenamiento DPO busca ajustar la longitud de titulos y descripciones a los limites de los resultados de busqueda.
- Estandarizacion de formato de contenido culinario: util para convertir briefs heterogeneos en un JSON con estructura fija, facilitando la integracion con CMS.
- Anotacion asistida de alérgenos: el modelo intenta generar llamadas de alérgenos consistentes, util como primer borrador sujeto a revision humana.
- Educacion y demostracion de post-entrenamiento: ejemplo reproducible de SFT y DPO con TRL sobre hardware de gama media (A10G), util en cursos y talleres.
- Generacion de variantes de receta por numero de comensales: el formato entrenado incluye indicaciones de escalado a 2, 4 y 6 raciones para menus familiares.

## Benchmarks y rendimiento

Evaluacion held-out sobre `sft_eval.jsonl` (n=12), segun los datos publicados por el autor:

| Metrica | Base Qwen2.5-0.5B-Instruct | Tras Stage 1 (LoRA SFT) | Tras Stage 2 (LoRA SFT + DPO) |
|---|---:|---:|---:|
| Perdida de entropia cruzada (eval) | 1,7693 | 1,1761 | 1,2129 |
| Perplejidad (eval) | 5,867 | 3,242 | 3,363 |
| Validez de esquema JSON (%) | 100,0% | 8,3% | 8,3% |
| JSON crudo estricto sin fences (%) | 100,0% | 8,3% | 8,3% |
| Claves y pasos requeridos (%) | 25,0% | 8,3% | 8,3% |
| Cumplimiento de longitud SEO (%) | 66,7% | 0,0% | 8,3% |
| Pasan el esquema Pydantic completo (%) | 8,3% | 0,0% | 8,3% |
| Latencia media de generacion (ms) | 6316,9 | 9727,5 | 9347,3 |

Senales de alineacion DPO: perdida DPO de 0,0856, precision de recompensa de 1,0 y margen de recompensa de 12,9549. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base de 0,5B en `fp16` ocupa aproximadamente 1 GB de pesos; con overhead de activaciones y cache KV, cabe holgadamente en GPUs de 4-8 GB. El adaptador LoRA anade una cantidad minima adicional.
- GPU recomendadas: el autor entreno en una NVIDIA A10G (24 GB) en `bf16`; para inferencia basta una GPU consumer como RTX 3060, RTX 4060 o superiores.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con 4 GB o mas de VRAM; tambien puede ejecutarse en CPU para pruebas.
- Opciones de despliegue: `transformers` + `peft` (como en el ejemplo del autor); el adaptador puede fusionarse con el modelo base para exportarse a GGUF y usarse con llama.cpp u Ollama, aunque esta conversion no se documenta en la informacion proporcionada. vLLM y TGI no se mencionan.
- Latencia y throughput estimados: latencia media de generacion de 9347,3 ms tras SFT + DPO y 6316,9 ms en el modelo base, medidas por el autor en su evaluacion (n=12). El throughput no se especifica.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| qwen25-0.5b-recipe-copywriter-lora (este) | 0,5B + LoRA | no disponible | Adaptador LoRA culinario sobre Qwen2.5-0.5B-Instruct | apache-2.0 | Hugging Face (0 descargas, 0 likes) |
| Qwen/Qwen2.5-0.5B-Instruct | 0,5B | no disponible en la informacion proporcionada | Modelo base instructivo generalista | apache-2.0 | Hugging Face (ampliamente usado) |
| Otros adaptadores LoRA culinarios | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks estandar para comparar el rendimiento con alternativas de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Los resultados de evaluacion publicados muestran una caida drastica de la validez del esquema JSON: del 100% en el modelo base al 8,3% tras el ajuste. Esto sugiere que el adaptador no cumple de forma fiable el objetivo principal para el que fue entrenado.
- El cumplimiento de longitud SEO cae del 66,7% en el modelo base al 8,3% tras SFT + DPO.
- La latencia de generacion aumenta aproximadamente un 48% respecto al modelo base (de 6316,9 ms a 9347,3 ms).
- La evaluacion se realizo sobre solo 12 ejemplos (`sft_eval.jsonl`, n=12), una muestra muy pequena que limita la significacion estadistica de las metricas.
- El modelo solo declara soporte de ingles.
- Riesgo de alucinacion en ingredientes y cantidades: aunque el DPO busca reforzar la fidelidad, el modelo base es de 0,5B y su capacidad de seguir instrucciones complejas es limitada.
- No hay informacion sobre sesgos conocidos ni sobre evaluaciones de seguridad.
- Uso comercial permitido por la licencia apache-2.0, pero se recomienda validacion humana obligatoria antes de publicar contenido generado, dado el bajo cumplimiento del esquema.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia de uso en produccion por terceros.
- La fecha de creacion indicada (2026-12-11) es futura respecto a la fecha habitual de consulta; conviene verificar la vigencia de los datos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Omarahmedhafez/qwen25-0.5b-recipe-copywriter-lora
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- Dataset de entrenamiento: https://huggingface.co/datasets/Omarahmedhafez/culinary-recipe-pages-sft-dpo
- Perfil del autor: https://huggingface.co/Omarahmedhafez
- Libreria PEFT: https://github.com/huggingface/peft
- Libreria TRL (SFTTrainer, DPOTrainer): https://github.com/huggingface/trl

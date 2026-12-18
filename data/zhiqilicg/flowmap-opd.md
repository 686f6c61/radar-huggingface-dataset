# zhiqilicg/FlowMap-OPD

## Resumen

FlowMap-OPD es un conjunto de checkpoints (adaptadores LoRA en formato PEFT) publicados por Zhiqi Li (usuario `zhiqilicg`) que acompaña al artículo "FlowMap-OPD: On-Policy Distillation for Few-Step Flow-Map Generators". No es un modelo base, sino una colección de pesos destilados que se aplican sobre modelos de generación de imagen a texto ya existentes (FLUX.1-lite-8B y Stable Diffusion 3.5 Medium en el dominio text-to-image; MeanFlow SiT-XL/2 y SiT-B/2 en ImageNet 256). El objetivo es transferir el comportamiento de varios especialistas (OCR, PickScore, GenEval) a un único estudiante que genera imágenes en pocos pasos (5 pasos a 512 × 512 en los ejemplos publicados).

La relevancia técnica está en el método: destilación on-policy para generadores flow-map de pocos pasos, que combina supervisión de velocidad desacoplada con un término de consistencia (λ_c = 0.01 en la configuración recomendada del artículo) y variantes estocásticas o deterministas del mapa. Los adaptadores tienen rango 64 y alpha 128, con 300 pasos de optimización en el caso text-to-image y 300 épocas en el caso ImageNet. El repositorio ocupa 2,9 GB y no registra descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptadores LoRA (PEFT) sobre transformers de difusión/flow-map: FLUX.1-lite-8B, SD 3.5 Medium y MeanFlow SiT-XL/2 y SiT-B/2 |
| Parametros totales | No disponible (el repo pesa 2,9 GB; los adaptadores son LoRA de rango 64, alpha 128) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (no es un modelo de lenguaje; no hay ventana de contexto textual) |
| Tipos de cuantizacion | No disponible (los pesos se distribuyen en safetensors y .pt; no se documentan cuantizaciones) |
| Idiomas soportados | No disponible (modelo text-to-image; no se especifican idiomas de los prompts) |
| Licencia | other (los modelos base conservan sus propias licencias) |
| Formato de pesos | safetensors (adaptadores PEFT text-to-image) y .pt (checkpoints ImageNet) |

## Arquitectura y entrenamiento

Los checkpoints son adaptadores LoRA de rango 64 con alpha 128 que se insertan en el transformer del modelo base. En el caso text-to-image, cada adaptador se destila a partir de tres especialistas (OCR, PickScore y GenEval) procedentes de `zhiqilicg/FlowMap-GRPO`, con 300 pasos de optimización y muestreo a 5 pasos y 512 × 512. Los modelos base son FLUX.1-lite-8B con el flow-map `flux1lite_meanflow.pt` de T2I-Distill, y Stable Diffusion 3.5 Medium con los LoRA AnyFlow publicados junto a MeanFlowNFT.

En el caso ImageNet 256, los profesores son MeanFlow SiT-XL/2 post-entrenados con FlowMap-GRPO sobre tres recompensas (MMD de diversidad, log-probabilidad de clasificador y similitud coseno DINO) y los estudiantes son MeanFlow SiT-B/2 destilados con doce configuraciones de supervisión: `velocity_consistency_{0,0.01,0.1,1,10}` (supervisión de velocidad desacoplada con peso de consistencia λ_c; el método del artículo usa 0.01), `stochastic_map_{0.1,0.2,0.4,0.8}`, `deterministic_map`, `source_induced` y `destination_induced`. El entrenamiento de estudiantes se ejecuta durante 300 épocas.

## Capacidades

- Generación de imagen a texto en pocos pasos (5 pasos a 512 × 512 en los adaptadores publicados).
- Destilación de múltiples especialistas en un único adaptador: OCR, PickScore y GenEval combinados en `three_specialists`.
- Generación condicionada en ImageNet 256 con estudiantes SiT-B/2 destilados de profesores SiT-XL/2.
- Aplicación como LoRA sobre pipelines PEFT existentes (`PeftModel.from_pretrained` sobre `pipe.transformer`).
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión de entrada ni audio.
- No se documenta soporte multilingüe explícito.

## Casos de uso

- Generación rápida de imágenes en producción: los adaptadores permiten muestrear a 5 pasos en 512 × 512, lo que reduce el coste de inferencia frente a un sampler completo sobre FLUX.1-lite-8B o SD 3.5 Medium.
- Mejora de texto renderizado en imágenes (OCR): el adaptador `three_specialists` incorpora el especialista OCR, útil para generar carteles, etiquetas o capturas con texto legible.
- Alineación con preferencias estéticas: el especialista PickScore integrado permite generar imágenes mejor valoradas por modelos de preferencia sin reentrenar el modelo base.
- Evaluación automática de prompts: el especialista GenEval mejora la fidelidad a instrucciones compuestas, útil en pipelines de generación por lotes con requisitos de composición.
- Investigación en destilación de modelos generativos: los checkpoints ImageNet permiten reproducir las doce configuraciones de supervisión y comparar `velocity_consistency`, `stochastic_map` y mapas deterministas.
- Fine-tuning ligero sobre modelos base: al ser LoRA de rango 64, se pueden cargar sobre el transformer sin duplicar el modelo completo, útil en entornos con VRAM limitada.
- Desarrollo de flow-map generators de pocos pasos: los profesores XL2 y estudiantes B2 sirven como referencia para entrenar nuevos estudiantes con `scripts/train_student.sh`.

## Benchmarks y rendimiento

Resultados publicados en la model card para los adaptadores text-to-image (5 pasos, 512 × 512):

| Adaptador | Base flow map | GenEval | OCR | PickScore |
|---|---|---:|---:|---:|
| `flux1lite_meanflow/three_specialists` | Freepik/flux.1-lite-8B + `flux1lite_meanflow.pt` (T2I-Distill) | 0.858 | 0.883 | 23.15 |
| `sd35_anyflow/three_specialists` | stabilityai/stable-diffusion-3.5-medium + AnyFlow LoRAs (MeanFlowNFT) | 0.872 | 0.905 | 23.40 |

No se han publicado en la información disponible resultados de benchmarks para los checkpoints de ImageNet 256 (existen ficheros `eval.jsonl` por ejecución en el repositorio, pero no se incluyen cifras en la model card).

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita. Depende del modelo base: FLUX.1-lite-8B y SD 3.5 Medium requieren GPUs de gama alta; los adaptadores LoRA añaden una sobrecarga pequeña sobre el transformer.
- GPU recomendadas: no disponibles en la documentación. Por el tamaño de los modelos base (8B en FLUX.1-lite), se espera necesidad de GPUs con 16-24 GB o superiores; no se confirma en la información proporcionada.
- Cabe en consumer GPU: no confirmado; los adaptadores LoRA en sí son ligeros, pero el modelo base condiciona el requisito.
- Opciones de despliegue: carga mediante PEFT (`PeftModel.from_pretrained`) sobre el pipeline del repositorio de código; descarga con `huggingface-cli download`. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo text-to-image de difusión).
- Latencia y throughput: no disponibles; el muestreo a 5 pasos a 512 × 512 es el único dato de eficiencia publicado.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| FlowMap-OPD (`three_specialists`) | LoRA de destilación sobre flow-map | No disponible (LoRA r64, alpha 128) | No aplica | GenEval 0.858-0.872, OCR 0.883-0.905, PickScore 23.15-23.40 | other | Hugging Face (`zhiqilicg/FlowMap-OPD`) |
| FlowMap-GRPO (`zhiqilicg/FlowMap-GRPO`) | LoRA especialistas (OCR, PickScore, GenEval) | No disponible | No aplica | No disponible en esta ficha | No disponible | Hugging Face |
| T2I-Distill (`Alibaba-DAMO-Academy/T2I-Distill`) | Flow-map para FLUX.1-lite-8B | No disponible | No aplica | No disponible | No disponible | Hugging Face |
| MeanFlow (`zhuyu-cs/MeanFlow`) | Checkpoints MeanFlow SiT | No disponible | No aplica | No disponible | No disponible | GitHub |

No se dispone de datos suficientes para comparar con alternativas de destilación de pocos pasos como LCM, DMD o Consistency Models en la información proporcionada.

## Limitaciones y advertencias

- Los adaptadores no son autónomos: requieren el modelo base y el pipeline del repositorio de código para funcionar.
- La licencia es `other` y los modelos base conservan sus propias licencias; es necesario revisar las condiciones de FLUX.1-lite-8B, SD 3.5 Medium y MeanFlow antes de uso comercial.
- No se documentan sesgos conocidos ni riesgos de alucinación específicos; al ser un modelo text-to-image, los riesgos son de fidelidad al prompt y sesgos heredados del modelo base.
- No se especifican idiomas soportados para los prompts.
- Los resultados de ImageNet 256 no se publican como tabla en la model card; solo hay ficheros `eval.jsonl` por ejecución.
- El repositorio no registra descargas ni likes, por lo que no hay evidencia comunitaria de validación externa.
- Los checkpoints ImageNet están en formato `.pt` (no safetensors) y con una estructura de directorios específica (`lora`, `lora_config`, `epoch`, `global_step`, `ema`).
- No hay datos de latencia, throughput ni requisitos de VRAM documentados.

## Enlaces

- Hugging Face: https://huggingface.co/zhiqilicg/FlowMap-OPD
- Paper: https://arxiv.org/abs/2609.37851
- Project page: https://zhiqili-cg.github.io/Flowmap_OPD_project/
- Código: https://github.com/ZhiqiLi-CG/Flowmap_OPD_source
- Especialistas FlowMap-GRPO: https://huggingface.co/zhiqilicg/FlowMap-GRPO
- Base FLUX.1-lite-8B: https://huggingface.co/Freepik/flux.1-lite-8B
- T2I-Distill: https://huggingface.co/Alibaba-DAMO-Academy/T2I-Distill
- Base SD 3.5 Medium: https://huggingface.co/stabilityai/stable-diffusion-3.5-medium
- MeanFlowNFT: https://github.com/Harahan/MeanFlowNFT
- MeanFlow: https://github.com/zhuyu-cs/MeanFlow

# Xylolabs/MiniCPM5-15B-A2.5B-NVFP4

## Resumen

MiniCPM5-15B-A2.5B-NVFP4 es una version cuantizada en formato NVFP4 del modelo openbmb/MiniCPM5-15B-A2.5B, publicada por Xylolabs. Se trata de un checkpoint de generacion de texto con arquitectura MoE (mezcla de expertos) que conserva 15B parametros totales y 2.5B activos por token, comprimido a 10.282 GB mediante cuantizacion OBS/GPTQ en `compressed-tensors` con formato `nvfp4-pack-quantized`.

La relevancia de esta ficha radica en que ofrece una alternativa de despliegue de bajo peso para el modelo base, manteniendo atencion, embeddings, `lm_head` y routers en BF16/FP32 bit-exactos mientras cuantiza las 13.044 proyecciones lineales de MLP y expertos. El autor reporta metricas de divergencia KL frente a la referencia BF16 en WikiText-2, chat y un conjunto multilingue/codigo/prosa.

El modelo esta orientado a inferencia en GPU con soporte para NVFP4 (W4A16 y W4A4 emulado en SM90), y se distribuye bajo licencia Apache-2.0, lo que facilita su uso comercial y su integracion en pipelines de transformers.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mezcla de expertos) con 28 bloques de atencion; capa 0 con MLP denso y 27 capas MoE con expertos compartidos y 160 expertos enrutados |
| Parametros totales | 15B (segun nombre del modelo; recuento sin verificar) |
| Parametros activos | 2.5B (segun nombre del modelo) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (W4A16 y W4A4 emulado), `nvfp4-pack-quantized`, pesos `uint8` empaquetados, escalas FP8 E4M3 y FP32 |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (2 shards, 52.401 tensores, 10.282 GB) |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE con 28 bloques de atencion. La capa 0 contiene un MLP denso y las 27 capas restantes son capas MoE con expertos compartidos y 160 expertos enrutados. La cuantizacion de Xylolabs aplica NVFP4 a 13.044 proyecciones lineales (MLP denso de capa 0, expertos compartidos y los 160 expertos enrutados con `gate_proj`/`up_proj` unificados mediante `weight_global_scale` e `input_global_scale`), mientras que los 28 bloques de atencion (`self_attn.q_proj` en 28/28), embeddings, `lm_head`, routers y normas se preservan en BF16/FP32 bit-exactos.

El proceso de cuantizacion emplea OBS/GPTQ sobre el checkpoint upstream en revision `7fb38b9e63b56bf2bf9558a961bccca65fc2d2b6`. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el modelo base, ya que la model card remite a la ficha upstream de openbmb/MiniCPM5-15B-A2.5B.

## Capacidades

- Generacion de texto conversacional en formato chat.
- Razonamiento y generacion de codigo (se menciona un conjunto de evaluacion multilingue/codigo/prosa en los benchmarks del autor).
- Soporte de cuantizacion NVFP4 para inferencia de bajo peso en GPU con arquitectura SM90.
- Capacidades multilingues: no disponibles de forma explicita en la informacion proporcionada.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Modo thinking, vision o audio: no disponible.

## Casos de uso

- Despliegue de chat conversacional en produccion: el checkpoint de 10.282 GB permite servir un modelo MoE de 15B totales y 2.5B activos en GPUs con soporte NVFP4, reduciendo huella de memoria frente al BF16 original.
- Inferencia de bajo coste en GPUs Hopper (H200/H100): el formato NVFP4 con W4A16 y W4A4 emulado en SM90 esta disenado para aprovechar las unidades FP4 de estas arquitecturas.
- Evaluacion comparativa de cuantizaciones: el autor publica metricas KL y top-1 frente a BF16, util para decidir entre NVFP4, Q4_K_M u otras variantes antes de fijar una configuracion de produccion.
- Integracion en pipelines de transformers: al usar `compressed-tensors` y `transformers`, puede cargarse con la libreria estandar sin conversiones adicionales.
- Prototipado de asistentes de codigo y prosa: el conjunto held-out multilingue/codigo/prosa del autor sugiere uso en tareas mixtas de generacion tecnica y redaccion.
- Investigacion en cuantizacion de MoE: la preservacion bit-exacta de atencion, embeddings, `lm_head` y routers facilita aislar el efecto de la cuantizacion en las capas MLP/expertos.

## Benchmarks y rendimiento

Datos reportados por el autor en NVIDIA H200 con PyTorch (`transformers 5.27.0`), comparando frente a la referencia BF16 de PyTorch:

| Cuantizacion | Tamano | WikiText-2 KL | top-1 | Chat KL | top-1 | Held-out KL | top-1 | Answer check |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs NVFP4 | 10.282 GB | 0.032656 | 91.42% | 0.073943 | 91.66% | 0.033454 | 91.77% | 36/40 (BF16 38/40; 0 regresiones, 2 casi empates) |

Se mencionan tambien resultados W4A4 (activaciones FP4 emuladas en SM90) con `37/40` en el answer check `33 + 7` frente a `38/40` de BF16, y una comparativa con baseline `Q4_K_M` en `BENCHMARKS.md`. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 10.3 GB solo para pesos en NVFP4; hay que anadir KV cache y overhead de runtime (no cuantificado en la informacion disponible).
- GPU recomendadas: NVIDIA H200 (usada por el autor para medir), H100 y otras GPUs con soporte NVFP4/SM90 para aprovechar el formato; en GPUs sin soporte nativo NVFP4 la inferencia requerira emulacion o conversion.
- Cabe en GPU consumer: no disponible de forma explicita; el tamano de pesos (10.3 GB) es compatible con GPUs de 16 GB o superiores si el runtime soporta el formato, pero no se confirma en la informacion proporcionada.
- Opciones de despliegue: `transformers` (libreria declarada), `compressed-tensors`; no se mencionan vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Xylolabs/MiniCPM5-15B-A2.5B-NVFP4 | 15B / 2.5B | no disponible | NVFP4 (10.282 GB) | apache-2.0 | Cuantizacion OBS/GPTQ de MiniCPM5-15B-A2.5B |
| openbmb/MiniCPM5-15B-A2.5B | 15B / 2.5B | no disponible | BF16 (upstream) | apache-2.0 | Modelo base sin cuantizar |
| Baseline Q4_K_M | no disponible | no disponible | Q4_K_M | no disponible | Mencionado en BENCHMARKS.md del autor sin datos en la informacion disponible |

No se dispone de datos suficientes para comparar con otras familias de modelos de tamano similar.

## Limitaciones y advertencias

- La cuantizacion NVFP4 introduce divergencia respecto a BF16: KL de 0.032656 en WikiText-2, 0.073943 en chat y 0.033454 en held-out, con top-1 entre 91.42% y 91.77%.
- El answer check reporta 36/40 frente a 38/40 de BF16, con 2 casi empates; puede haber degradacion en tareas sensibles a precision.
- El soporte nativo de NVFP4 depende de GPU SM90 (H100/H200); en otras GPUs el rendimiento o la compatibilidad pueden verse afectados.
- El recuento de parametros (15B/2.5B) proviene del nombre del modelo y no esta verificado; no debe inferirse VRAM a partir de el.
- No se dispone de informacion sobre sesgos, idiomas soportados, longitud de contexto ni restricciones adicionales de uso comercial mas alla de Apache-2.0.
- Riesgo de alucinacion: no evaluado en la informacion disponible.
- La model card remite a la ficha upstream para detalles del modelo base; conviene revisarla antes de usar en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/MiniCPM5-15B-A2.5B-NVFP4
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-15B-A2.5B
- Repositorio del autor (referenciado en la model card): https://github.com/XylolabsInc/tensix-bfp-gptq
- BENCHMARKS.md: https://huggingface.co/Xylolabs/MiniCPM5-15B-A2.5B-NVFP4/blob/main/BENCHMARKS.md
- accuracy-by-size.csv: https://huggingface.co/Xylolabs/MiniCPM5-15B-A2.5B-NVFP4/blob/main/accuracy-by-size.csv
- Grafica Mean KL: https://huggingface.co/Xylolabs/MiniCPM5-15B-A2.5B-NVFP4/resolve/main/accuracy-mean-kl-dark.png
- Grafica Top-1: https://huggingface.co/Xylolabs/MiniCPM5-15B-A2.5B-NVFP4/resolve/main/accuracy-top1-dark.png

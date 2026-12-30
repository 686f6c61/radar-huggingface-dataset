# Sliwka/Qwen3.8-27B-YelloFeather-NVFP4

## Resumen

Qwen3.8-27B-YelloFeather-NVFP4 es una version cuantizada en NVFP4 (W4A4) del modelo Sliwka/Qwen3.8-27B-YelloFeather, que a su vez es Qwen/Qwen3.8-27B con un super-adaptador LoRA ("harness") fusionado en BF16. El modelo lo publica el usuario Sliwka en Hugging Face y esta pensado para servir como modelo de vision-lenguaje (pipeline `image-text-to-text`) en tareas de agentes y programacion.

La relevancia principal esta en el empaquetado: reduce el peso en disco de unos 52 GB a unos 20 GB aplicando NVFP4 a los lineales MLP y a `lm_head`, y FP8 estatico a las capas de atencion, lo que lo orienta a GPUs NVIDIA Blackwell con contexto largo. El checkpoint se exporta en formato Hugging Face con `quant_method: modelopt` y vLLM lo autodetecta al cargar.

Incluye el adaptador de bajo rango orientado a agentes (pi, Hermes Agent y OpenCode), con entrenamiento tipo GRPO/TRL, y mantiene el contexto completo de 262.144 tokens del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrida: atencion completa + atencion lineal (192 lineales MLP, 208 lineales de atencion, 64 lineal de atencion completa, 144 de atencion lineal) |
| Parametros totales | ~27B segun la nomenclatura del modelo base; cifra no verificada en la model card cuantizada |
| Parametros activos | No disponible |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | NVFP4 (W4A4) en bloques de 16 con escalas F8_E4M3 y escala global F32; FP8 estatico en atencion; embeddings, conv1d, in_proj_a/b, modulo MTP y tower de vision en el dtype del padre |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors en formato Hugging Face (export de NVIDIA TensorRT Model Optimizer, `quant_method: modelopt`) |

## Arquitectura y entrenamiento

El modelo cuantizado parte de Sliwka/Qwen3.8-27B-YelloFeather, que fusiona en FP32 un super-adaptador LoRA sobre Qwen/Qwen3.8-27B. La arquitectura conserva 401 modulos en el mapa de precision mixta: 193 en NVFP4 (todos los lineales MLP y `lm_head`) y 208 en FP8 estatico (64 lineales q/k/v/o de atencion completa y 144 de atencion lineal: in_proj_qkv, in_proj_z y out_proj). El modulo MTP, los embeddings, convoluciones 1D, los lineales in_proj_a e in_proj_b y el tower de vision mantienen el dtype original. La KV cache no se cuantiza.

La cuantizacion se ejecuta con la receta oficial de ModelOpt `nvfp4_w4a4_mlp_fp8_attn_local_hessian.yaml` sobre `nvidia-modelopt` 0.49.0rc1 (commit d63def425b15f7f2a158617acf74a6b030bbc066), con PTQ sobre 512 muestras de calibracion de 2.048 tokens cada una (batch 1, CUDA) procedentes de `nemotron-post-training-v3`. El proceso garantiza una unica cuantizacion: la fusion BF16 se hace en FP32 y se redondea una vez antes de cuantizar, sin doble apilamiento. El export valida la correspondencia estructural con el padre BF16 (401 modulos, 536 tensores preservados, integridad de shards y hashes de tokenizador).

El adaptador base es `harness-hub/Qwen3.8-27B-super-adapter`, un super-adaptador que agrupa LoRAs especializados para pi, Hermes Agent y OpenCode, entrenados con GRPO/TRL sobre Qwen/Qwen3.8-27B.

## Capacidades

- Generacion de texto y vision-lenguaje (`image-text-to-text`): procesa imagenes y texto en entrada.
- Razonamiento y programacion orientados a agentes, con LoRAs especializados de pi, Hermes Agent y OpenCode.
- Function calling y tool calling: compatible con vLLM con `--tool-call-parser qwen3_coder` y seleccion automatica de tool choice.
- Uso como agente en pipelines multi-argo.
- Contexto largo de hasta 262.144 tokens para tareas de repositorios completos o conversaciones extensas.
- Decodificacion especulativa con drafter DFlash2 via `speculative-config` de vLLM (`method: dflash`, 7 tokens de borrador).
- Capacidades multilingues: no disponibles.

## Casos de uso

- Asistente de programacion en IDE (estilo OpenCode o Hermes): el modelo puede integrarse como backend de agentes de edicion de codigo, aprovechando los LoRAs de codigo y el soporte de tool calling en un contexto de hasta 262.144 tokens para cargar repositorios completos.
- Agentes autonomos multi-paso en vLLM: con `--tool-call-parser qwen3_coder` y tool choice automatico, se puede desplegar como agente que planifica y ejecuta llamadas a herramientas en flujos de trabajo con varias etapas.
- Atencion al cliente multimodal: la pipeline image-text-to-text permite atender consultas con capturas, facturas o fotos de producto, manteniendo historial extenso en una ventana de 262.144 tokens.
- Extraccion de informacion de documentos e imagenes: convertir recibos, formularios o capturas en datos estructurados, con la ventaja de que el tower de vision mantiene su precision (no cuantizado en NVFP4).
- Generacion y revision de codigo en CI/CD: el modelo sirve de revisor o generador en pipelines que invoquen la API de vLLM, usando decodificacion especulativa para reducir latencia.
- Despliegue en servidor Blackwell con contexto largo: el formato NVFP4 permite servir el modelo con apenas ~20 GB de pesos, reduciendo la huella de memoria frente a los ~52 GB del BF16 y liberando VRAM para KV cache extensa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: ~20 GB de pesos en NVFP4 (frente a ~52 GB del padre BF16), a los que se suma KV cache no cuantizada; con contexto de 262.144 tokens el KV cache puede dominar el consumo, conviene reservar VRAM adicional o recortar contexto segun la demanda.
- GPU recomendadas: NVIDIA Blackwell (el NVFP4 nativo y la speculacion DFlash2 orientan el modelo a esa familia); en otras GPU el soporte de ModelOpt NVFP4 puede requerir emulacion o no estar disponible en vLLM.
- GPU de consumo: no hay datos confirmados; con ~20 GB de pesos el modelo no cabe en GPUs de 16 GB y solo cabe en tarjetas de 24 GB o superiores si se limita el contexto.
- Opciones de despliegue: vLLM (recomendado; autodetecta `quant_method: modelopt` y carga con `--tool-call-parser qwen3_coder`); no se indica soporte de llama.cpp, Ollama ni TGI en la informacion disponible.
- Decodificacion especulativa: DFlash2 con 7 tokens de borrador usando `speculative-config` de vLLM; el drafter no se aloja en este repositorio.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Sliwka/Qwen3.8-27B-YelloFeather-NVFP4 | ~27B (no verificado) | 262.144 | ModelOpt NVFP4 + FP8, safetensors | Apache 2.0 | Hugging Face (este repo) |
| Sliwka/Qwen3.8-27B-YelloFeather | ~27B (no verificado) | 262.144 | BF16, ~52 GB | Apache 2.0 | Hugging Face |
| Qwen/Qwen3.8-27B | ~27B (no verificado) | 262.144 | BF16/base | Apache 2.0 | Hugging Face |
| harness-hub/Qwen3.8-27B-super-adapter | adaptador LoRA | heredado del base | LoRA en safetensors | no disponible en la informacion | Hugging Face |

No hay datos de rendimiento comparativo (benchmarks) disponibles para esta tabla.

## Limitaciones y advertencias

- Los resultados de calidad tras cuantizar en NVFP4 (W4A4 en MLP y `lm_head`, FP8 en atencion) no se han publicado; la degradacion respecto al padre BF16 es una incognita.
- La calibracion se realizo con 512 muestras de `nemotron-post-training-v3` y 2.048 tokens; sesgos y dominios cubiertos por el calibrado no se detallan.
- Riesgo de alucinacion tipico de modelos de razonamiento y programacion; no hay evaluaciones publicadas que lo acoten.
- Idiomas soportados no documentados; el comportamiento fuera de ingles/castellano no esta verificado.
- El soporte de NVFP4 depende de GPU NVIDIA Blackwell y de vLLM con ModelOpt; fuera de ese entorno el checkpoint puede no ser utilizable.
- La KV cache no se cuantiza, por lo que el consumo de VRAM a memoria completa (262.144 tokens) es elevado.
- El adaptador base es de terceros (harness-hub) y el modelo no proviene del equipo Qwen; la licencia Apache 2.0 se hereda de la base y del adaptador, pero conviene revisar `LICENSE` del repositorio.
- Los recuentos de parametros del ID no estan verificados por el autor.

## Enlaces

- Hugging Face: https://huggingface.co/Sliwka/Qwen3.8-27B-YelloFeather-NVFP4
- Modelo padre (BF16 con adaptador fusionado): https://huggingface.co/Sliwka/Qwen3.8-27B-YelloFeather
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Adaptador original: https://huggingface.co/harness-hub/Qwen3.8-27B-super-adapter
- NVIDIA TensorRT Model Optimizer: https://github.com/NVIDIA/TensorRT-Model-Optimizer

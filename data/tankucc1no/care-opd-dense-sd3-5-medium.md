# tankucc1no/CARE-OPD-Dense-SD3.5-Medium

## Resumen

CARE-OPD Dense para SD3.5 Medium es un adaptador LoRA (formato PEFT) entrenado mediante destilación on-policy sobre el transformer de Stable Diffusion 3.5 Medium, el modelo de generación texto-a-imagen de Stability AI. Lo publica el usuario tankucc1no como reproducción del método CARE-OPD descrito en el artículo arXiv:2612.16783, y actúa como estudiante destilado a partir de tres adaptadores profesor del trabajo DiffusionOPD (arXiv:2605.15055). El problema que aborda es la alineación de modelos de difusión mediante composición de recompensas (preferencia, OCR y composición de escena) sin necesidad de reentrenar el modelo base completo.

Es relevante porque permite aplicar técnicas de destilación on-policy sobre un modelo abierto de difusión con solo 0,1 GB de pesos adicionales, manteniendo el pipeline original de Diffusers. El checkpoint liberado corresponde a una repetición entrenada desde cero en cuatro GPU AMD Instinct MI355X (roca 7.1), ya que el autor no conserva acceso al clúster Isambard-AI (cuatro NVIDIA GH200) donde se entrenó el modelo original del artículo. Respecto a la arquitectura, el adaptador modifica el transformer del modelo base (MMDiT de SD3.5 Medium, con unos 2.500 millones de parámetros) y no publica con precisión el número de parámetros activos del LoRA más allá de su rango 32.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre el transformer MMDiT de Stable Diffusion 3.5 Medium |
| Parametros totales | No disponible (adaptador LoRA de rango 32; el modelo base tiene ~2.500 M) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No aplica (modelo de difusión texto-a-imagen; prompts condicionados por T5/CLIP del modelo base) |
| Tipos de cuantizacion | No disponible (los pesos se distribuyen en safetensors FP16/BF16 estándar de PEFT) |
| Idiomas soportados | No disponible |
| Licencia | Stability AI Community License (hereda del modelo base) |
| Formato de pesos | PEFT (adapter_model.safetensors + adapter_config.json) |
| Tamano del repositorio | 0,1 GB |
| Estado | Step-751 EMA student, reproducción sobre AMD MI355X |
| Libreria / pipeline | PEFT 0.14.0, Diffusers 0.32.2, Transformers 4.49.0, Accelerate 1.13.0 |
| Configuracion de inferencia | 512×512, 40 pasos Euler, CFG 4.5, FP16 |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 32 y alpha 64 inyectado en el transformer del modelo base Stable Diffusion 3.5 Medium (MMDiT multimodal de difusión). El entrenamiento se realizó mediante destilación on-policy (OPD, on-policy distillation) con composición de recompensas sobre tres profesores derivados de DiffusionOPD. Cada actualización utiliza 36 rollouts (4 GPU × 3 prompts × 3 lotes por profesor), 10 pasos Euler por rollout con supervisión en los primeros 9, y CFG estudiante de 4,5 frente a CFG 4,5/4,5/1,0 de los profesores y referencia. El optimizador es AdamW con learning rate 0,0003 y semilla 42 con el esquema de siembra por rango del repositorio.

La repetición que aquí se publica se ejecutó en cuatro AMD Instinct MI355X con PyTorch 2.10.0 sobre ROCm 7.1 durante unas 2 horas (tiempo estimado a partir de marcas de ficheros), frente a las 4,1 horas del artículo original en cuatro NVIDIA GH200 con CUDA 12.6. El presupuesto de extrapolación es 1,25 para preferencia y 2 para OCR y GenEval. Los detalles completos de la receta (`mopd_carex_pt2`, Python 3.10.20 y FP16) y las revisiones del código están referenciados en el README.

## Capacidades

- Generación de imágenes texto-a-imagen a 512×512 con el pipeline `StableDiffusion3Pipeline`.
- Adherencia a prompts de preferencia, OCR (renderizado de texto legible) y GenEval (composición de escenas con múltiples objetos).
- Composición de recompensas aprendida de tres profesores (preferencia, OCR, GenEval).
- Capacidad de integrarse como adaptador PEFT sobre el transformer del modelo base, compatible con `PeftModel.from_pretrained`.
- No ofrece tool calling, razonamiento multi-paso, capacidades de agentes, visión ni audio, ya que es un modelo de difusión condicionado por texto.
- No hay modo "thinking"; se trata de un generador de imágenes con control por CFG y pasos de muestreo.

## Casos de uso

- Investigación en alineación de modelos de difusión: reproducción directa de los experimentos del artículo CARE-OPD usando el código del repositorio del autor y la configuración de evaluación con 512×512, 40 pasos y CFG 4,5.
- Evaluación de métodos de destilación on-policy: comparar el rendimiento del estudiante frente a los profesores en los suites PickScore, CLIPScore, HPSv2.1, Aesthetic, ImageReward, OCR y GenEval con los evaluadores oficiales.
- Estudio de reproducibilidad hardware-agnóstica: comparar resultados de GH200 frente a MI355X con el mismo seed y receta, dentro del margen del doble de desviación estándar del artículo.
- Generación de imágenes con texto renderizado en contexto de investigación: aprovechar la métrica OCR (~95 %) para validar prompts con cadenas específicas como señalización o rótulos.
- Base para fine-tuning adicional: usar el adaptador como punto de partida sobre el transformer SD3.5 Medium y aplicar otros LoRA o ajustes de parámetros de muestreo.
- Análisis de composición de escenas: usar el modelo en tareas GenEval con múltiples objetos y relaciones espaciales para estudiar ganancias respecto al base.
- Exploración de pipelines de evaluación de recompensas: integrar el adaptador en scripts tipo `care.py eval` para comparar configuraciones de CFG y pasos.

## Benchmarks y rendimiento

| Metrica | Articulo (GH200) | Este checkpoint (MI355X) |
|---|---:|---:|
| PickScore | 23,70 | 23,69 |
| CLIPScore | 30,50 | 30,47 |
| HPSv2.1 | 37,16 | 37,12 |
| Aesthetic | 6,72 | 6,71 |
| ImageReward | 1,61 | 1,60 |
| OCR (%) | 95,09 | 95,11 |
| GenEval (%) | 97,00 | 97,13 |

Configuración de evaluación: 512×512, 40 pasos, CFG 4,5, FP16 y ruido inicial aleatorio. El suite de preferencia tiene 2.048 prompts; OCR usa 1.018 prompts (padded a 1.020) y GenEval 2.212 ejemplos (reward continuo × 100). El autor indica que la mayoría de las diferencias caen dentro de dos veces la desviación estándar de evaluación del artículo.

## Requisitos de hardware

- VRAM estimada: no disponible en la información proporcionada; depende del modelo base SD3.5 Medium y del VAE a FP32 para el cuello de botella de memoria.
- GPU recomendadas: no disponibles específicamente para este adaptador; el entrenamiento se realizó en 4× AMD Instinct MI355X (rocm 7.1) y el original en 4× NVIDIA GH200 (CUDA 12.6).
- Encaje en GPU de consumo: no confirmado en la información proporcionada; el tamaño de SD3.5 Medium sugiere que puede ejecutarse en GPU de consumo de alta gama con la cuantización adecuada, pero no se han publicado datos concretos.
- Despliegue: Diffusers 0.32.2 + PEFT 0.14.0 + Transformers 4.49.0 + Accelerate 1.13.0 con `StableDiffusion3Pipeline`; no hay instrucciones en la model card para vLLM, llama.cpp, Ollama o TGI (no son aplicables a un pipeline de difusión de este tipo).
- Latencia y throughput: no disponibles; solo se indica el tiempo de entrenamiento (4,1 h en GH200, ~2 h en MI355X).

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento clave | Licencia |
|---|---|---|---|---|---|
| CARE-OPD Dense SD3.5 Medium (este) | LoRA sobre SD3.5 Medium | no disponible (rango 32) | no aplica | GenEval 97,13 %, OCR 95,11 % | Stability AI Community |
| Stable Diffusion 3.5 Medium (base) | Modelo de difusión texto-a-imagen | ~2.500 M | no aplica | no informeado en la card | Stability AI Community |
| DiffusionOPD (profesores) | Adaptadores PEFT (fuente de los profesores) | no disponible | no aplica | usado como profesores | no disponible |
| CARE-OPD dense (checkpoint del articulo, GH200) | LoRA sobre SD3.5 Medium | no disponible | no aplica | GenEval 97,00 %, OCR 95,09 % | Stability AI Community |

## Limitaciones y advertencias

- Hereda los sesgos y limitaciones de seguridad del modelo base SD3.5 Medium, según advierte el autor.
- Las puntuaciones de recompensa elevadas (PickScore, OCR, GenEval, etc.) no garantizan corrección semántica ni salidas seguras.
- Los resultados provienen de una sola ejecución y una sola evaluación completa por suite; el propio autor señala que las diferencias entre GH200 y MI355X pueden deberse al cambio de hardware.
- El adaptador no incluye el modelo base: es imprescindible descargar `stabilityai/stable-diffusion-3.5-medium` bajo sus términos de acceso y aceptar la licencia Stability AI Community.
- Uso previsto declarado: investigación en alineación de difusión, composición de recompensas y reproducibilidad. No se declara uso comercial en la card.
- La repetición usa código de un commit concreto (`89191233b836596e90814ad1420a013170db503b`) y versiones específicas (Diffusers 0.32.2 entre otras); otras versiones pueden alterar resultados.
- No hay información sobre cobertura multilingüe, rendimiento en resoluciones distintas de 512×512 ni sobre prompts fuera del dominio entrenado (preferencia, OCR, GenEval).
- La longitud de contexto no aplica, pero el condicionamiento depende de los codificadores de texto del modelo base (T5 y CLIP), con su límite inherente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tankucc1no/CARE-OPD-Dense-SD3.5-Medium
- Modelo base: https://huggingface.co/stabilityai/stable-diffusion-3.5-medium
- Codigo de entrenamiento y evaluacion: https://github.com/tankuccino/CARE-OPD
- Evaluador CARE-OPD: https://github.com/tankuccino/CARE-OPD/blob/89191233b836596e90814ad1420a013170db503b/care_opd/evaluation.py
- Guia de experimentos: https://github.com/tankuccino/CARE-OPD/blob/89191233b836596e90814ad1420a013170db503b/docs/experiments.md
- Articulo CARE-OPD: https://arxiv.org/abs/2612.16783
- Articulo DiffusionOPD: https://arxiv.org/abs/2605.15055
- Model card de profesores (DiffusionOPD): https://huggingface.co/quanhaol/Diff (parcial, según lo referenciado en la info proporcionada)
- Sumas de verificacion: https://huggingface.co/tankucc1no/CARE-OPD-Dense-SD3.5-Medium/blob/main/SHA256SUMS

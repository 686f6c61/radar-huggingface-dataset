# SORA-Lab/TriCosmos-2.5-predict

## Resumen
TriCosmos-2.5-predict es un world model para conducción autónoma desarrollado por SORA-Lab, un fine-tune con LoRA de Cosmos-Predict2.5-2B de NVIDIA. El modelo pronostica de forma conjunta el futuro de tres sensores —RGB, térmico y profundidad LiDAR— a partir de 5 fotogramas observados (0,5 s a 10 Hz), generando los 20 fotogramas siguientes (2 s) en condiciones meteorológicas adversas como niebla, lluvia, nieve y conducción nocturna.

La aportación técnica clave es que los tres sensores se presentan al modelo como un único vídeo en una rejilla 2×2 de tiles, lo que permite aprovechar la arquitectura de vídeo-difusión de Cosmos sin modificar la cabecera del modelo base. Se ha post-entrenado sobre el conjunto DSERT-RoLL, un dataset real de conducción con RGB, térmico y LiDAR sincronizados.

Es relevante porque aborda un problema central de los world models multimodales para conducción: predecir la dinámica del entorno cuando la cámara RGB falla (nieve, niebla, noche) y usando la información del térmico y del LiDAR como anclaje. El modelo base tiene 2B de parámetros y el checkpoint se distribuye en bf16 (3,9 GB).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de difusión vídeo (Cosmos-Predict2.5-2B) con LoRA post-entrenado |
| Parametros totales | 2B (modelo base) + LoRA entrenado |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | Ventana de 5 fotogramas observados (0,5 s a 10 Hz) → predicción de 20 fotogramas (2 s) |
| Tipos de cuantizacion | bf16 (inferencia), fp32 (fine-tuning) |
| Idiomas soportados | no disponibles (el modelo es imagen/vídeo a vídeo, no textual) |
| Licencia | nvidia-open-model-license |
| Formato de pesos | PyTorch `.pt` (tricosmos_ema_bf16.pt, 3,9 GB); también en Kaggle (inference-bf16 y finetune-fp32) |

## Arquitectura y entrenamiento
El modelo parte de NVIDIA Cosmos-Predict2.5-2B en su variante `base/post-trained`, un transformer de difusión para generación de vídeo condicionado por texto. SORA-Lab aplica un post-entrenamiento con LoRA (receta `train_tri_lora.yaml`, paso de entrenamiento 500) que muestra al modelo los tres sensores como un único vídeo en rejilla 2×2 de tiles, manteniendo la arquitectura de vídeo-difusión intacta. El proceso de generación emplea además el tokenizador de vídeo y el gran codificador de texto de Cosmos-Predict2.5.

El entrenamiento usa el dataset DSERT-RoLL, datos reales de conducción con RGB, térmico y LiDAR sincronizados, orientado a escenarios adversos (fog, rain, snow, night). El checkpoint publicado es la versión EMA en bf16 del paso 500. No se dispone de información sobre número total de tokens o pasos de RLHF/DPO en el material proporcionado.

## Capacidades
- Pronóstico multimodal de vídeo: genera de forma conjunta RGB, térmico y profundidad LiDAR.
- Image-to-video forecasting: a partir de 5 fotogramas observados (0,5 s), predice 20 fotogramas futuros (2 s).
- Condicionamiento por texto (caption) del modelo base Cosmos-Predict2.5.
- Funciona en condiciones adversas: niebla, lluvia, nieve y noche.
- Representación conjunta de sensores en una rejilla 2×2, sin cabeceras específicas por sensor.
- Fine-tuning adicional posible sobre datos propios (variante fp32 en Kaggle).
- No es un modelo de lenguaje: no soporta tool calling, agentes, ni generación de texto.

## Casos de uso
- **Aumento de datos para conducción autónoma:** generar futuros realistas de 2 s en RGB, térmico y LiDAR para entrenar planificadores y detectores en condiciones adversas.
- **Simulación de percepción bajo niebla, lluvia o nieve:** el modelo predice la evolución de la escena multisensor sin necesidad de grabaciones reales en esas condiciones.
- **Validación de robustez de detectores:** comparar la predicción del world model con la salida real del detector para detectar fallos en visión degradada.
- **Análisis de degradación del RGB frente a LiDAR/térmico:** observar cómo la coherencia entre sensores permite mantener la inferencia cuando la cámara RGB pierde señal.
- **Planificación basada en modelos:** usar los 20 fotogramas pronosticados como rollout corto para algoritmos MPC o de planificación de trayectoria.
- **Investigación en world models multimodales:** línea base para estudiar cómo codificar varios sensores en un único tensor de vídeo sin arquitecturas específicas.
- **Generación de clips de evaluación:** comparar en bucle el pronóstico con el futuro real en conjuntos de validación como DSERT-RoLL.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona comparaciones cualitativas (vídeo lado a lado entre TriCosmos y Cosmos-Predict2.5 zero-shot) y remite al paper de arXiv (2611.22669), pero sin cifras en el material proporcionado.

## Requisitos de hardware
- VRAM mínima recomendada: **48 GB** para bf16 con el codificador de texto y el tokenizador de vídeo de Cosmos-Predict2.5 a 1280×704.
- GPUs probadas o utilizadas: NVIDIA RTX PRO 6000 Blackwell (96 GB, Colab G4), NVIDIA H100 (80 GB), NVIDIA A100 80 GB (resultados del paper).
- GPUs no válidas: A100 40 GB, L4 (22,5 GB) y T4 (15 GB) no tienen memoria suficiente.
- No cabe en consumer GPU actuales (RTX 4090, etc.).
- Despliegue: código oficial `nvidia-cosmos/cosmos-predict2.5` con commit específico `a2c298b0a3df3778b973fe65e9e58877b292d8a7`, más el script `tricosmos_infer.py` del repositorio; también disponible como notebook de Colab.
- Latencia y throughput: no disponibles en la información proporcionada.
- Pesos: 3,9 GB en bf16 (inferencia) y ~7,8 GB en fp32 (fine-tuning, Kaggle).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / salida | Sensores | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TriCosmos-2.5-predict | 2B + LoRA | 5 obs → 20 futuros (0,5 s → 2 s) | RGB, térmico, LiDAR | nvidia-open-model-license | HF + Kaggle + Colab |
| Cosmos-Predict2.5-2B (base) | 2B | Igual ventana, sin especialización | RGB | nvidia-open-model-license | HF (gated) |
| TriSmall (demo del autor) | no disponible | Misma tarea de forecasting | RGB, térmico, LiDAR (según demo) | no disponible | Space de Hugging Face |

Comparativa limitada a los modelos referenciados en la model card; no se dispone de más alternativas en el material proporcionado. La diferencia principal de TriCosmos frente al base Cosmos es la incorporación de térmico y LiDAR en una rejilla 2×2 y el post-entrenamiento sobre DSERT-RoLL en condiciones adversas.

## Limitaciones y advertencias
- **Licencia restrictiva:** `nvidia-open-model-license`, que puede imponer condiciones de uso comercial; también requiere aceptar la licencia del modelo base `nvidia/Cosmos-Predict2.5-2B` para descargar su tokenizador y codificador de texto.
- **Dependencia de modelos gated de NVIDIA:** el pipeline completo necesita acceso aprobado a los repositorios de Cosmos-Predict2.5.
- **Requisito alto de VRAM:** 48 GB mínimos; no ejecutable en GPUs de consumo.
- **Ventana corta:** solo 0,5 s observados y 2 s de pronóstico; no sirve para predicciones más allá de ese horizonte.
- **Riesgo de alucinación visual:** como modelo generativo de vídeo puede producir futuros plausibles pero físicamente incorrectos; la model card remite al paper para limitaciones detalladas.
- **Idiomas:** no aplica (modelo de vídeo, no de texto); el condicionamiento textual depende del codificador de Cosmos.
- **Comparativa de rendimiento:** la model card solo muestra comparaciones cualitativas; no hay métricas cuantitativas publicadas en el material disponible.
- **Demo del Space no es TriCosmos:** el Space `TriSmall-Forecast-Demo` utiliza un modelo distinto; no debe usarse como sustituto de evaluación.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/SORA-Lab/TriCosmos-2.5-predict
- Modelo base: https://huggingface.co/nvidia/Cosmos-Predict2.5-2B
- Paper dataset DSERT-RoLL: https://arxiv.org/abs/2604.03685
- Paper TriCosmos: https://arxiv.org/abs/2611.22669
- Repositorio de código Cosmos-Predict2.5: https://github.com/nvidia-cosmos/cosmos-predict2.5
- Modelo en Kaggle: https://www.kaggle.com/models/mahfuzurmahimrahman/tricosmos-2.5-predict
- Space demo TriSmall: https://huggingface.co/spaces/kishor1123/TriSmall-Forecast-Demo
- Licencia: https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-open-model-license/

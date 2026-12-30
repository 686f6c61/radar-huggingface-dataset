# SORALab/TriCosmos-2.5-predict

## Resumen

TriCosmos-2.5-predict es un modelo del mundo (*world model*) para conduccion autonoma desarrollado por SORALab, obtenido mediante un ajuste fino con LoRA sobre Cosmos-Predict2.5-2B de NVIDIA. Su particularidad es que pronostica de forma conjunta tres modalidades de sensor —RGB, termico y profundidad LiDAR— a partir de 5 fotogramas observados (0,5 s a 10 Hz), generando los 20 fotogramas siguientes (2 s) incluso en condiciones meteorologicas adversas como niebla, lluvia, nieve y noche.

La idea tecnica central consiste en presentar los tres sensores al modelo como un unico video organizado en una rejilla 2x2 de mosaicos. El modelo se entrena con datos reales de conduccion del conjunto DSERT-RoLL, que incluye RGB, termico y LiDAR sincronizados. Es relevante ahora porque aborda un problema practico de los sistemas autonomos: predecir la evolucion del entorno cuando los sensores convencionales degradan su senal, aprovechando la complementariedad entre modalidades en lugar de tratar cada una por separado.

El modelo tiene 2B parametros en su base, se distribuye bajo licencia NVIDIA Open Model License y requiere acceso concedido al modelo base de NVIDIA para cargar el tokenizador y el codificador de texto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de difusion video (Cosmos-Predict2.5) con ajuste fino LoRA; entrada image-to-video en rejilla 2x2 de tres sensores |
| Parametros totales | 2B (modelo base Cosmos-Predict2.5-2B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible; ventana de prediccion de 5 fotogramas observados (0,5 s a 10 Hz) y 20 generados (2 s) |
| Tipos de cuantizacion | bf16 (inferencia, 3,9 GB) y fp32 (fine-tuning, ~7,8 GB); no se documentan otras |
| Idiomas soportados | no disponibles (modelo de video, no de texto) |
| Licencia | nvidia-open-model-license (other) |
| Formato de pesos | PyTorch (.pt); checkpoint `tricosmos_ema_bf16.pt` en bf16 y variante fp32 en Kaggle |

## Arquitectura y entrenamiento

TriCosmos-2.5-predict parte de Cosmos-Predict2.5-2B en su variante post-trained y aplica un ajuste fino con LoRA (receta completa en `config/train_tri_lora.yaml`). El modelo trata la prediccion multimodal como un problema de generacion de video: los fotogramas de RGB, termico y LiDAR se componen en una rejilla 2x2 que se procesa como un unico video, de modo que el modelo aprende las correlaciones entre sensores de forma implicita. La inferencia se realiza a resolucion 1280x704 y el checkpoint publicado corresponde al paso de entrenamiento 500 con pesos EMA en bf16.

El entrenamiento utiliza el conjunto DSERT-RoLL, formado por datos reales de conduccion con RGB, termico y LiDAR sincronizados, con enfasis en condiciones adversas (niebla, lluvia, nieve, noche). No se documentan en la informacion disponible el numero de tokens o fotogramas de entrenamiento, la composicion detallada del dataset ni si se emplearon tecnicas de RLHF o DPO (no aplicables de forma directa a un modelo de video). Tampoco se detallan innovaciones adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Prediccion de video image-to-video: genera 20 fotogramas futuros (2 s) a partir de 5 observados (0,5 s) a 10 Hz.
- Prediccion multimodal conjunta de RGB, termico y profundidad LiDAR en una sola pasada.
- Funcionamiento en condiciones meteorologicas adversas: niebla, lluvia, nieve y escenarios nocturnos.
- Generacion condicionada por texto (caption): el ejemplo incluido usa un archivo JSON con el caption exacto de la ventana.
- Modo de comparacion con el modelo base zero-shot mediante `--mode zeroshot`.
- Soporte de fine-tuning adicional sobre datos propios a partir de la variante fp32.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni multilingues de texto.

## Casos de uso

- Validacion de percepcion en conduccion autonoma: generar futuros plausibles de RGB, termico y LiDAR para comprobar si el sistema de percepcion mantiene detecciones coherentes en escenarios de nieve o noche.
- Aumento de datos para entrenamiento: usar los 20 fotogramas pronosticados como datos sinteticos etiquetados por modalidad para ampliar conjuntos escasos en condiciones adversas.
- Pruebas de robustez en simulacion: alimentar el modelo con ventanas reales de 0,5 s y evaluar la degradacion de la prediccion segun la intensidad de niebla o lluvia.
- Planificacion de trayectorias consciente del clima: integrar las predicciones termicas y de profundidad como entrada de modulos de planificacion que necesitan estimar obstaculos cuando la camara RGB pierde contraste.
- Auditoria de sensores: comparar la prediccion termica o LiDAR con la medicion real para detectar descalibraciones o fallos de sensor en banco de pruebas.
- Investigacion en world models multimodales: servir como linea base reproducible (checkpoint, receta LoRA y notebook de Colab) para estudiar la fusion de sensores en modelos de video.
- Demostracion y evaluacion cualitativa: el notebook genera un video comparativo lado a lado (entrada, futuro real, TriCosmos y base zero-shot) util para presentar resultados a equipos tecnicos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona una seccion de resultados y un paper en arXiv, pero no incluye cifras numericas en los datos proporcionados.

## Requisitos de hardware

- VRAM estimada: al menos 48 GB en bf16, porque el modelo de 2B se ejecuta junto con el codificador de texto grande y el tokenizador de video de Cosmos-Predict2.5 a 1280x704.
- GPU verificadas: NVIDIA RTX PRO 6000 Blackwell (96 GB, runtime G4 de Colab), NVIDIA H100 (80 GB) y NVIDIA A100 80 GB (empleada para los resultados del paper).
- GPU no suficientes: Colab A100 40 GB, L4 22,5 GB y T4 15 GB no disponen de memoria suficiente.
- No cabe en GPU de consumo convencional (RTX 4090, 24 GB) segun los requisitos documentados.
- Despliegue: repositorio oficial `nvidia-cosmos/cosmos-predict2.5` en un commit concreto, entorno con `uv` y Python 3.10 (CUDA 12.8); notebook de Colab incluido; pesos tambien disponibles en Kaggle via `kagglehub`.
- Latencia y throughput: no disponibles.
- Requiere aceptar la licencia de `nvidia/Cosmos-Predict2.5-2B` en Hugging Face y autenticarse para descargar tokenizador y codificador de texto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / ventana | Modalidades | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TriCosmos-2.5-predict | 2B | 5 fotogramas observados, 20 generados (2 s a 10 Hz) | RGB, termico, LiDAR | nvidia-open-model-license | Hugging Face y Kaggle |
| Cosmos-Predict2.5-2B (base) | 2B | no disponible | Video RGB | nvidia-open-model-license | Hugging Face (gated) |
| TriSmall (demo Space) | no disponible | misma tarea de pronostico | no disponible | no disponible | Hugging Face Spaces |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos ni evaluaciones de sesgo.
- Riesgo de alucinacion visual: como modelo generativo de video, puede producir futuros plausibles pero incorrectos; no debe usarse como sustituto de sensores reales en bucle cerrado sin validacion.
- La ventana de prediccion es corta (2 s) y depende de 5 fotogramas de entrada; no se documenta generalizacion a horizontes mayores.
- El ejemplo publicado corresponde a una unica ventana de validacion (Light Snow, noche); no hay evidencia de cobertura sistematica de todas las condiciones.
- Restricciones de licencia: NVIDIA Open Model License, con acceso condicionado al modelo base gated de NVIDIA; es necesario revisar los terminos para uso comercial y redistribucion.
- Requisito de memoria de 48 GB o mas excluye GPU de consumo y muchas instancias cloud economicas.
- El demo publico en Hugging Face Spaces (TriSmall) no ejecuta TriCosmos, sino un modelo distinto mas pequeno.
- Idiomas y soporte textual no documentados; el modelo no es un LLM y no debe evaluarse como tal.

## Enlaces

- Hugging Face: https://huggingface.co/SORALab/TriCosmos-2.5-predict
- Modelo base: https://huggingface.co/nvidia/Cosmos-Predict2.5-2B
- Paper DSERT-RoLL: https://arxiv.org/abs/2604.03685
- Paper TriCosmos: https://arxiv.org/abs/2611.22669
- Dataset: https://huggingface.co/datasets/jeongyh98/DSERT-RoLL
- Repositorio de codigo: https://github.com/nvidia-cosmos/cosmos-predict2.5
- Kaggle: https://www.kaggle.com/models/mahfuzurmahimrahman/tricosmos-2.5-predict
- Demo (modelo distinto, TriSmall): https://huggingface.co/spaces/kishor1123/TriSmall-Forecast-Demo
- Licencia: https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-open-model-license/

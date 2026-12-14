# wq2012/ribline-3d-unet

## Resumen

ribline-3d-unet es un checkpoint de un modelo 3D U-Net ligero desarrollado por el autor wq2012 como parte del proyecto de código abierto ribline (v0.3.0), una herramienta para la extracción de líneas centrales de costillas en tomografías computarizadas (TC) torácicas. El modelo estima mapas de probabilidad de línea central de costillas a partir de volúmenes de TC, y se distribuye junto con un atlas estadístico de 24 costillas. Resuelve el problema del etiquetado anatómico preciso de costillas (R01-R12, L01-L12) en imágenes médicas 3D.

El modelo se describe en el artículo "Hybrid Context Forests and Bilateral Viterbi Matching for 3D Rib Centerline Tracing in CT" (arXiv:2610.16047). Se trata de una arquitectura de encoder-decoder 3D de tres niveles con solo 339.889 parámetros entrenables, lo que lo convierte en una opción extremadamente ligera que puede ejecutarse en CPU. Está pensado como componente de un pipeline mayor (ribline) donde se combina con etapas de post-procesado (Stage 3) para refinar las predicciones.

Es relevante por su eficiencia computacional y su carácter abierto (licencia MIT), orientado a investigadores y desarrolladores que trabajan en segmentación y trazado de estructuras anatómicas en imagen médica. El checkpoint se entrena sobre el benchmark SCR de TC torácico a 2 mm y se evalúa tanto en un conjunto de 12 escaneos como mediante validación cruzada de 5 pliegues sobre 59 escaneos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | 3D U-Net (encoder-decoder de 3 niveles, sin bloques residuales) |
| Parametros totales | 339.889 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica; opera sobre parches de 64x64x64 vóxeles) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | MIT |
| Formato de pesos | PyTorch state dict (.pth) |

## Arquitectura y entrenamiento

El backbone (RibUNet / RibUNet3D) es un encoder-decoder 3D plano de tres niveles con canales 16 -> 32 -> 64. Cada etapa consta de dos capas Conv3d 3x3x3 seguidas de GroupNorm (min(8, C)) y ReLU, con downsampling mediante MaxPool3d 2x2x2 y upsampling mediante ConvTranspose3d 2x2x2 con concatenaciones skip. La cabeza de salida es una convolución 1x1x1. No emplea bloques residuales ni atención.

El entrenamiento utiliza parches de 64x64x64 (70 % centrados en primer plano, 30 % aleatorios uniformes) con normalización z-score por volumen de las intensidades crudas. La función de pérdida es 0,5 * SoftDice + 0,5 * BCEWithLogits, optimizada con Adam (lr = 1e-3, batch size 2, 8 parches por escaneo por época, 20 épocas, sin aumento de datos) contra una dilatación morfológica 2x de las líneas centrales ground-truth de 1 vóxel. El checkpoint rib_unet_3d.pth (md5 9e456ba9ff81c402a58436c666f152ef) es la época 20 exacta que produjo los mapas de probabilidad de validación publicados (max_abs_diff = 0.0 al re-inferir). Se entrenó sobre los 47 escaneos anotados (1.116 costillas) del benchmark SCR a 2 mm.

## Capacidades

- Estimación de mapas de probabilidad de línea central de costillas en volúmenes de TC 3D (salida en [0, 1] sobre tensores (B, 1, D, H, W)).
- Trazado y etiquetado anatómico de 24 costillas (R01-R12, L01-L12) cuando se combina con la etapa Stage 3 del pipeline ribline.
- Inferencia por ventana deslizante (sliding-window) mediante CLI (python -m ribline.scripts.infer_unet).
- Integración con un atlas estadístico de 24 costillas (rib_atlas.joblib) para anclaje anatómico.
- Ejecución en CPU (el modelo es lo bastante ligero para inferencia sin GPU).
- No soporta tool calling, agentes, capacidades multilingües ni modos de razonamiento (no es un modelo de lenguaje).

## Casos de uso

- Extracción automática de líneas centrales de costillas en TC torácicas: el modelo genera mapas de probabilidad que, tras la etapa Stage 3, producen curvas etiquetadas con una precisión del 92,0 % en el conjunto de 12 escaneos, adecuado para pipelines de análisis anatómico.
- Preprocesado para segmentación ósea en investigación médica: sirve como componente inicial para localizar y etiquetar costillas antes de tareas de medición morfológica o detección de fracturas.
- Despliegue en entornos sin GPU: con solo 339.889 parámetros y soporte de inferencia en CPU, puede ejecutarse en estaciones de trabajo clínicas o servidores modestos.
- Integración en herramientas de código abierto de imagen médica: al distribuirse bajo licencia MIT y con API Python (load_pretrained_models), se incorpora fácilmente en proyectos de investigación.
- Validación y benchmarking de algoritmos de trazado: los informes de evaluación incluidos (benchmark_val12_fixed_gt.json, benchmark_cv5.json, etc.) permiten reproducir y comparar resultados frente a otros métodos.
- Generación de datos de entrenamiento o anotación asistida: los mapas de probabilidad pueden usarse para pre-anotar costillas y acelerar la revisión manual por radiólogos.
- Estudio de anatomía estadística: el atlas rib_atlas.joblib permite analizar variabilidad de forma y topología de costillas sobre los 47 escaneos de entrenamiento.

## Benchmarks y rendimiento

Resultados del conjunto de evaluación de 12 escaneos (286 costillas GT), según benchmark_val12_fixed_gt.json:

| Metodo | LCD (mm) | UCD (mm) | Acc total | Recall | Precision (FP) |
|---|---|---|---|---|---|
| RF Pass-1 + Z-sort | 14,10 +/- 11,10 | 3,31 | 64,3 % | 91,3 % | 95,5 % (13) |
| SCF Pass-2 + Z-sort | 21,30 +/- 13,33 | 4,16 | 43,0 % | 76,2 % | 100,0 % (0) |
| SCF Pass-2 + Stage 3 | 9,36 +/- 10,57 | 3,73 | 71,0 % | 78,0 % | 99,6 % (1) |
| Anatomical SCF + Stage 3 | 2,88 +/- 1,32 | 2,41 | 95,1 % | 95,1 % | 99,7 % (1) |
| 3D U-Net + Z-sort | 7,57 +/- 7,43 | 2,75 | 83,6 % | 92,0 % | 100,0 % (0) |
| 3D U-Net + Stage 3 (este checkpoint) | 3,40 +/- 1,99 | 2,30 | 92,0 % | 93,0 % | 100,0 % (0) |

Resultados de validación cruzada de 5 pliegues (59 escaneos, 1.402 costillas):

| Variante | LCD (mm) | Acc (%) |
|---|---|---|
| Hybrid SCF + 3D U-Net + Stage 3 (suite completa) | 3,64 +/- 3,90 | 91,8 % |
| Anatomical SCF + Stage 3 (solo CPU) | 5,28 +/- 4,62 | 86,9 % |
| Lightweight 3D U-Net + Stage 3 (este checkpoint) | 7,44 +/- 8,93 | 78,2 % |
| 2-Pass Auto-Context SCF Baseline + Stage 3 | no disponible | no disponible |

## Requisitos de hardware

- VRAM estimada: muy baja; con 339.889 parámetros y parches de 64x64x64, la inferencia cabe holgadamente en cualquier GPU consumer (menos de 1 GB en la práctica). El modelo está diseñado para ejecutarse también en CPU.
- GPU recomendadas: no requiere GPU dedicada; funciona en CPU. Cualquier GPU con soporte CUDA (por ejemplo, RTX 3060 o superior) acelera la inferencia por ventana deslizante.
- Cabe en GPU consumer: sí, en cualquier GPU con al menos unos pocos GB de VRAM; también en CPU.
- Opciones de despliegue: librería ribline (load_pretrained_models), CLI python -m ribline.scripts.infer_unet, PyTorch nativo. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | LCD 12-scan (mm) | Acc 12-scan | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| ribline-3d-unet (este) | 339.889 | parches 64x64x64 | 3,40 +/- 1,99 | 92,0 % | MIT | Hugging Face |
| ribline-3d-ct-centerline | no disponible | no disponible | 2,05 +/- 0,48 | 97,2 % | MIT (repo) | Hugging Face |
| ribline-anatomical-scf | no disponible | no disponible | 2,88 +/- 1,32 | 95,1 % | MIT (repo) | Hugging Face |
| ribline-scf-pass2-autocontext | no disponible | no disponible | 9,36 +/- 10,57 | 71,0 % | MIT (repo) | Hugging Face |

## Limitaciones y advertencias

- Rendimiento inferior a la suite completa: en validación cruzada de 5 pliegues obtiene 78,2 % de precisión frente al 91,8 % de la variante híbrida, por lo que no es la opción recomendada si se busca máxima precisión.
- Dependencia de la etapa Stage 3: sin el post-procesado, la precisión baja al 83,6 % (3D U-Net + Z-sort), por lo que su uso aislado es limitado.
- Entrenado sobre un único benchmark (SCR a 2 mm, 47 escaneos); la generalización a otros protocolos de adquisición, grosores de corte o poblaciones no está documentada.
- Sin aumento de datos y solo 20 épocas de entrenamiento, lo que puede limitar la robustez ante variabilidad anatómica o artefactos.
- Riesgo de falsos positivos y errores en costillas extremas (primera y duodécima), con precisión del 66,7 % y 81,8 % respectivamente en el conjunto de 12 escaneos.
- No es un modelo de lenguaje: no soporta texto, tool calling, agentes ni capacidades multilingües.
- Licencia MIT: permite uso comercial, pero al tratarse de software médico de investigación no debe usarse como dispositivo médico sin las validaciones regulatorias correspondientes.
- No se documentan sesgos demográficos ni de adquisición; la evaluación se limita a los datos del benchmark SCR.

## Enlaces

- Hugging Face: https://huggingface.co/wq2012/ribline-3d-unet
- Repositorio ribline: https://github.com/wq2012/ribline
- Artículo (arXiv): https://arxiv.org/abs/2610.16047
- PDF del artículo: https://arxiv.org/pdf/2610.16047
- Variante híbrida completa: https://huggingface.co/wq2012/ribline-3d-ct-centerline
- Variante SCF anatómico: https://huggingface.co/wq2012/ribline-anatomical-scf
- Variante SCF 2-pass: https://huggingface.co/wq2012/ribline-scf-pass2-autocontext

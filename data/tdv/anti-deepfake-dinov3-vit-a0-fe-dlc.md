# TDV/anti-deepfake-dinov3-vit-a0-fe-dlc

## Resumen

Anti-Deepfake DINOv3-ViT A0 (FE + Deep-Live-Cam Fine-Tuned) es un detector de deepfakes de imagen y vídeo desarrollado por el usuario TDV y publicado bajo licencia MIT. Se trata de un backbone único DINOv3-ViT-S/16+ con bloques SwiGLU, afinado específicamente para distinguir capturas reales de Android (Flashmark) frente a caras manipuladas mediante face-swap con Deep-Live-Cam. El modelo se distribuye como un clasificador binario de imagen (etiqueta 0 = real, etiqueta 1 = falsa) que también puede aplicarse a vídeo mediante muestreo uniforme de fotogramas.

El checkpoint se ha entrenado sobre el split físico libre de fugas `fe_dlc_paired_v1`, con 81 pares de entrenamiento, 19 de validación y 24 de test no visto, agrupados por identificador de dispositivo Android (`appInstanceId`) para garantizar que ningún teléfono, par de capturas ni identidad objetivo se solape entre particiones. El autor reporta 0.9861 ROC-AUC en el conjunto de test no visto y 1.0000 ROC-AUC en el suite OOD C, lo que lo sitúa como un detector especializado de altas prestaciones dentro de su dominio.

El modelo es relevante para quienes necesitan un detector de deepfakes ligero, autocontenido y de código abierto que funcione sobre capturas de móvil y face-swaps en tiempo real, sin depender de ensembles híbridos ni de infraestructura pesada. Su tamaño de repositorio (0.1 GB) sugiere un checkpoint compacto, adecuado para despliegue en GPU de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DINOv3-ViT-S/16+ con bloques SwiGLU (backbone único) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (clasificador de imagen/vídeo, no modelo de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo lingüístico) |
| Licencia | MIT |
| Formato de pesos | no disponible (repositorio de 0.1 GB; el autor no detalla safetensors ni GGUF) |

## Arquitectura y entrenamiento

El modelo emplea un backbone DINOv3-ViT-S/16+ (Vision Transformer pequeño con parches de 16x16) modificado con bloques SwiGLU, y se utiliza como clasificador binario de imagen. Para vídeo, el pipeline muestrea K=16 fotogramas de forma uniforme y agrega las predicciones mediante pooling de media (`mean`) o top-5 (`top5`). La entrada se realiza a fotograma completo (`face_crop=False`), es decir, sin recorte facial previo, lo que preserva el contexto de cámara completo (720x720 o retrato).

El entrenamiento se realizó sobre el split `fe_dlc_paired_v1`, compuesto por capturas reales de Flashmark en Android emparejadas con face-swaps generados por Deep-Live-Cam. La partición se agrupó por `appInstanceId` para evitar fugas entre entrenamiento, validación y test. El autor reporta que 65 de las 81 capturas de entrenamiento provienen de un único teléfono (`6f1ceced`), lo que introduce un sesgo de dispositivo que se compensa con una calibración de umbral específica. No se detalla el número de tokens, la composición exacta del dataset ni si se aplicaron técnicas de RLHF o DPO (no aplicables a un clasificador visual).

## Capacidades

- Clasificación binaria de imagen: distingue caras reales de caras manipuladas por face-swap (Deep-Live-Cam) con salida `fake_prob` normalizada en [0.0, 1.0].
- Clasificación de vídeo: muestrea K=16 fotogramas uniformes y agrega predicciones mediante pooling de media o top-5.
- Detección de deepfakes en capturas de móvil Android con Flashmark.
- Robustez cross-generador y cross-dispositivo: el suite OOD C mantiene 1.0000 ROC-AUC frente a fakes de generadores SOTA y capturas BE Flashmark.
- Inferencia autocontenida: incluye `predict_video.py` y API Python (`DINOv3ViTA0Predictor`) con soporte para CUDA.
- Calibración de umbral: el autor proporciona un punto de operación calibrado (τ*=0.9495) con 0.0% de falsos positivos y 87.5% de recall en test no visto.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües (no es un modelo de lenguaje).

## Casos de uso

- Moderación de contenido en plataformas de vídeo: el modelo puede procesar fotogramas muestreados de un vídeo subido y emitir una probabilidad de manipulación facial, integrándose en un pipeline de revisión previa a la publicación.
- Verificación de identidad en onboarding remoto: dado que detecta face-swaps de Deep-Live-Cam sobre capturas de móvil, puede usarse como capa adicional en procesos KYC para señalar capturas sospechosas antes de la validación biométrica.
- Detección de suplantación en videollamadas: con inferencia sobre fotogramas en tiempo casi real (K=16), puede alertar de caras sintéticas en sesiones de videoconferencia o soporte remoto.
- Análisis forense de material audiovisual: investigadores pueden aplicar el modelo a capturas de dispositivos Android concretos para determinar si una cara ha sido sustituida, con umbral calibrado para minimizar falsos positivos.
- Filtrado en aplicaciones de mensajería: el checkpoint compacto (0.1 GB) permite desplegarlo en servidores modestos para escanear imágenes y vídeos compartidos y marcar contenido manipulado.
- Investigación en detección de deepfakes: sirve como baseline reproducible con split libre de fugas y métricas detalladas (ROC-AUC, AP, curvas de calibración) para comparar nuevos detectores.
- Auditoría de contenido generado por herramientas de face-swap: permite evaluar la prevalencia de manipulaciones en datasets de capturas móviles y medir la eficacia de contramedidas.

## Benchmarks y rendimiento

| Suite de evaluacion | Fase | ROC-AUC (mean / top5) | AP (mean) | Pares Fake > Real | @ 0.50 (FPR / Recall fake) | Punto calibrado |
|---|---|---|---|---|---|---|
| Test físico no visto (N=48: 24 reales FE + 24 Deep-Live-Cam) | Antes de FT | 0.6632 / 0.6615 | 0.6829 | 95.83% | 12.5% / 37.5% | τ*=0.5508: 8.33% FP / 37.5% Rec |
| Test físico no visto (N=48) | Después de FT (ep 7) | 0.9861 / 0.9948 | 0.9872 | 100.0% | 54.17% / 100.0% | τ*=0.9495: 0.0% FP / 87.5% Rec (93.75% Acc) |
| Validación val/ (N=38, 1 teléfono no visto) | Después de FT | 0.9695 / 0.9695 | 0.9749 | 100.0% | 0.0% / 84.21% | τ*=0.5453: 0.0% FP / 84.21% Rec |
| OOD Suite C (4 reales BE SGOD_ENHANCED vs. 20 fakes SOTA) | Antes → Después de FT | 1.0000 → 1.0000 | 1.0000 | — | 0.0% / 100.0% | Mantiene robustez cross-generador y BE Flashmark |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; el repositorio ocupa 0.1 GB, lo que sugiere un checkpoint pequeño compatible con GPUs modestas.
- GPU recomendadas: el autor menciona `device="cuda"` en la API, pero no especifica modelos concretos (A100, H100, RTX 4090, etc.).
- Compatibilidad con GPU de consumo: probable por el tamaño del checkpoint, pero no confirmada explícitamente por el autor.
- Opciones de despliegue: el repositorio incluye `predict_video.py` y una API Python (`DINOv3ViTA0Predictor`) con `pip install -r requirements.txt`; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a un clasificador visual).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se han proporcionado datos de benchmarks ni especificaciones de modelos comparables en la información disponible. El autor únicamente compara el checkpoint antes y después del fine-tuning, no frente a otros detectores de deepfakes de la literatura.

| Modelo | Parametros | Contexto | ROC-AUC test | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Anti-Deepfake DINOv3-ViT A0 (FE + DLC) | no disponible | no aplica | 0.9861 (test no visto) | MIT | Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgo de dispositivo: 65 de las 81 capturas de entrenamiento provienen de un único teléfono (`6f1ceced`), lo que desplaza las puntuaciones en bruto alrededor de 0.50 en teléfonos no vistos; el autor recomienda usar el umbral calibrado 0.9 en lugar de 0.50.
- Dominio estrecho: el modelo está afinado específicamente para capturas Flashmark en Android y face-swaps de Deep-Live-Cam; su rendimiento en otros generadores, cámaras o plataformas no está garantizado, aunque el suite OOD C sugiere cierta robustez cross-generador.
- Riesgo de falsos positivos y negativos: en el punto de operación 0.50 del test no visto el FPR es del 54.17%; solo con el umbral calibrado 0.9495 se alcanza 0.0% de FP con 87.5% de recall, por lo que un umbral mal elegido degrada gravemente el rendimiento.
- Preprocesado obligatorio: debe alimentarse con fotograma completo (`face_crop=False`); un recorte facial ajustado puede alterar las predicciones.
- Sin datos de sesgo demográfico, idioma ni contexto: al ser un clasificador visual, no aplican sesgos lingüísticos, pero no se han publicado análisis de equidad por género, etnia o edad.
- Licencia MIT: permite uso comercial y modificación, pero el autor no ofrece garantías ni soporte; el rendimiento en producción debe validarse con datos propios.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de validación independiente por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/TDV/anti-deepfake-dinov3-vit-a0-fe-dlc
- Repositorio clonable: https://huggingface.co/TDV/anti-deepfake-dinov3-vit-a0-fe-dlc (git clone)
- Figura before/after fine-tuning: assets/fig18_fe_dlc_v1_before_vs_after_finetune.png (dentro del repositorio)
- Figura de curvas de entrenamiento y calibración: assets/fig19_fe_dlc_v1_finetune_training_and_calibration.png (dentro del repositorio)
- Paper, blog o demo adicionales: no disponible en la información proporcionada.

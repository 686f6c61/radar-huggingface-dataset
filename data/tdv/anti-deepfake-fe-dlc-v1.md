# TDV/anti-deepfake-fe-dlc-v1

## Resumen

Anti-Deepfake FE + Deep-Live-Cam Fine-Tuned Collection (`v1`) es una coleccion de tres detectores de deepfake en video, publicada por el usuario TDV en Hugging Face bajo licencia MIT. No se trata de un modelo generativo, sino de un conjunto de clasificadores binarios (real frente a manipulado) construidos sobre backbones visuales preentrenados: DINOv3-ViT-A0, DINOv2-Reg4 y DINOv3-ConvNeXt-Tiny. Cada uno se ha ajustado de forma independiente sobre el mismo split fisico libre de fugas, `fe_dlc_paired_v1`, agrupado estrictamente por `appInstanceId` de Android para evitar que usuarios, telefonos, pares de captura o identidades objetivo se filtren entre entrenamiento, validacion y test.

El objetivo del modelo es detectar videos manipulados con la herramienta Deep-Live-Cam (concretamente el modelo de intercambio facial `inswapper_128`), un caso de uso especialmente relevante por la popularizacion de deepfakes de bajo coste en tiempo real. La propuesta destaca por su evaluacion rigurosa: separacion por dispositivo, conjunto de test con 48 videos no vistos y una suite OOD (out-of-distribution) con deepfakes de gama alta, lo que permite medir generalizacion mas alla del dominio de entrenamiento.

El modelo principal, `dinov3_vit_a0`, alcanza un AUC de 0.9861 en test no visto y 1.0000 en la suite OOD, con una calibracion que permite operar en regimen de cero falsos positivos. El repositorio ocupa unos 0.3 GB e incluye un CLI unificado (`predict_video.py`) y una API de Python para integrar la inferencia en pipelines propios. Es una pieza util para equipos que necesiten un detector ligero, desplegable en GPU de consumo, con metricas auditables y umbrales calibrados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Tres backbones independientes: DINOv3-ViT-A0 (transformer visual), DINOv2-Reg4 (ViT con registros) y DINOv3-ConvNeXt-Tiny (CNN pura); clasificador binario por video con pooling temporal |
| Parametros totales | no disponible (tres submodelos; el repo pesa 0.3 GB en safetensors) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (clasificacion de video con K=16 frames uniformes por defecto) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan variantes GGUF/INT8) |
| Idiomas soportados | no disponible (la tarea es de vision, independiente del idioma) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

Cada detector combina un backbone visual preentrenado con una cabeza de clasificacion binaria que agrega la informacion de K=16 frames muestreados de forma uniforme a lo largo del video, usando pooling de tipo `mean` por defecto. El backbone DINOv3-ViT-A0 aporta atencion global sobre parches; DINOv2-Reg4 incorpora tokens de registro que mejoran la calidad de las representaciones densas; y DINOv3-ConvNeXt-Tiny ofrece una alternativa puramente convolucional, mas rapida en inferencia. La evaluacion se realiza con encuadre completo de camara (`face_crop=False`), lo que evita depender de un detector facial externo.

El ajuste fino se llevo a cabo sobre el split `fe_dlc_paired_v1`, compuesto por 81 pares de entrenamiento, 19 de validacion y 24 pares de test no vistos, agrupados estrictamente por `appInstanceId` de Android para impedir fugas de identidad o dispositivo. El conjunto de test contiene 24 videos reales no vistos de FaceForensics y 24 videos manipulados con Deep-Live-Cam (`inswapper_128`). La suite OOD `Suite C` incluye 4 videos reales de BE `SGOD_ENHANCED` y 20 deepfakes de alta calidad generados con modelos SOTA. No se documenta en la model card el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplico RLHF/DPO (no aplicable a un clasificador). Las curvas de entrenamiento y calibracion se publican como figuras en `assets/`.

## Capacidades

- Clasificacion binaria de video como real o manipulado (deepfake), con probabilidad de falsedad (`fake_prob`) y veredicto.
- Deteccion especifica de manipulaciones generadas con Deep-Live-Cam (`inswapper_128`), con generalizacion medida a deepfakes de gama alta en la suite OOD.
- Tres variantes seleccionables por CLI o API: `dinov3_vit_a0` (mejor AUC global), `dinov2_reg4` (equilibrado) y `dinov3_convnext` (CNN rapida).
- Umbral configurable con calibracion documentada; el modelo principal permite operar en regimen de cero falsos positivos con `threshold=0.95`.
- Procesamiento de video con muestreo uniforme de frames (K=16 por defecto) y pooling configurable (`mean`).
- API de Python (`load_predictor`) y CLI (`predict_video.py`) para integracion en pipelines.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni generacion de texto: es exclusivamente un clasificador visual.

## Casos de uso

- Moderacion de contenido en plataformas de video: integracion del detector como filtro previo a la publicacion para marcar videos sospechosos de manipulacion facial con Deep-Live-Cam, usando el umbral estricto (`0.95`) para minimizar falsos positivos sobre creadores legitimos.
- Verificacion periodistica y fact-checking: analisis rapido de clips virales para determinar si la cara de un politico o celebridad ha sido intercambiada, con la variante `dinov3_vit_a0` como primera linea y la suite OOD como referencia de robustez frente a generadores de alta calidad.
- KYC y verificacion de identidad remota: screening de videos de prueba de vida en procesos de onboarding, aprovechando la separacion por dispositivo del entrenamiento para reducir sesgos hacia modelos de telefono concretos.
- Analisis forense en investigacion criminal: triaje automatizado de grandes volumenes de video incautados, priorizando los clips con mayor probabilidad de manipulacion antes de la revision manual por peritos.
- Monitorizacion de campanas de desinformacion: despliegue en pipelines de ingesta de redes sociales para detectar de forma continua deepfakes de bajo coste generados en tiempo real.
- Investigacion academica en deteccion de deepfakes: uso de los tres backbones y del split documentado como linea base reproducible para comparar nuevas tecnicas, gracias a la licencia MIT y a la publicacion de curvas de calibracion.
- Proteccion de marcas y figuras publicas: escaneo de material promocional o testimoniales en video para detectar suplantaciones de portavoces con intercambio facial.

## Benchmarks y rendimiento

Resultados publicados en la model card, evaluados con encuadre completo (`face_crop=False`), `K=16` frames y pooling `mean`. El conjunto `test/` contiene 48 videos no vistos (24 reales de FE + 24 Deep-Live-Cam `inswapper_128`); la suite OOD `Suite C` contiene 4 reales BE `SGOD_ENHANCED` y 20 deepfakes SOTA.

| Submodelo | Mejor epoca | AUC test (antes -> despues) | Top-5 AUC test | Calibrado en tau* (FPR / Recall / Acc) | AUC OOD Suite C (antes -> despues) | Umbral por defecto |
|---|---|---|---|---|---|---|
| `dinov3_vit_a0` (recomendado) | 7 | 0.6632 -> 0.9861 | 0.9948 | tau*=0.9495: 0.0% FP / 87.5% Rec / 93.8% Acc | 1.0000 -> 1.0000 (0% FP / 100% Rec) | 0.90 (cero-FP: 0.95) |
| `dinov2_reg4` | 6 | 0.6562 -> 0.9427 | 0.9531 | tau*=0.8443: 16.7% FP / 95.8% Rec / 89.6% Acc | 0.7750 -> 0.9875 (top5=1.0000) | 0.84 |
| `dinov3_convnext` | 2 | 0.8611 -> 0.9236 | 0.8958 | tau*=0.7390: 25.0% FP / 95.8% Rec / 85.4% Acc | 1.0000 -> 1.0000 (0% FP / 100% Rec) | 0.74 |

AUC de validacion durante el entrenamiento: `dinov3_vit_a0` 0.9695, `dinov2_reg4` 0.9778, `dinov3_convnext` 1.0000. Con el umbral estricto `0.95` en `dinov3_vit_a0` se obtiene 0% de falsos positivos en test, 83.3% de recall en test y 100% de recall en OOD.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; por el tamano del repo (0.3 GB en safetensors para los tres submodelos) la inferencia de una sola variante cabe holgadamente en GPUs de consumo.
- GPU recomendadas: cualquier GPU NVIDIA con al menos 4-8 GB de VRAM para `dinov3_vit_a0` o `dinov2_reg4`; `dinov3_convnext` es la opcion mas ligera y rapida por ser CNN pura.
- Cabe en GPU de consumo: si, incluidas RTX 3060, RTX 4060, RTX 4090 y similares; tambien es viable en CPU para volumentes moderados.
- Opciones de despliegue: inferencia nativa via `predict_video.py` o API de Python (`load_predictor`); al ser un clasificador visual con safetensors, puede servirse con frameworks estandar de PyTorch (TorchServe, FastAPI con PyTorch, Triton) aunque la model card no documenta integraciones con vLLM, llama.cpp, Ollama o TGI (no aplicables a clasificacion de video).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| `TDV/anti-deepfake-fe-dlc-v1` | Detector de deepfake en video (3 backbones) | no disponible (repo 0.3 GB) | K=16 frames por video | AUC test 0.9861 / OOD 1.0000 (`dinov3_vit_a0`) | MIT | Hugging Face |
| Detectores basados en FaceForensics++ (p. ej. Xception, EfficientNet) | Clasificadores de imagen/cara | ~20-30 M | 1 frame o agregacion | Depende del split; no comparable directamente | Varía (habitualmente no comercial) | Multiples repos |
| Modelos comerciales de deteccion de deepfake (p. ej. APIs de verificación) | Servicio propietario | no disponible | Video completo | no disponible publicamente | Propietaria | APIs de pago |

No se dispone de comparaciones directas publicadas con otros detectores sobre el mismo split `fe_dlc_paired_v1`, por lo que la comparativa cuantitativa con alternativas es "no disponible".

## Limitaciones y advertencias

- Dominio de entrenamiento acotado: el ajuste fino se centra en manipulaciones con Deep-Live-Cam (`inswapper_128`); el rendimiento frente a otros generadores (p. ej. diffusion-based) solo esta medido en la suite OOD reducida (24 videos), por lo que la generalizacion a produccion debe validarse con datos propios.
- Tamano de evaluacion limitado: el conjunto de test tiene 48 videos y la suite OOD 24, lo que implica intervalos de confianza amplios en las metricas reportadas.
- Riesgo de falsos positivos y negativos: incluso en el mejor modelo, con umbral estricto `0.95` el recall en test baja al 83.3%; con umbral por defecto `0.90` el recall calibrado es 87.5%. La eleccion de umbral debe ajustarse al coste relativo de cada error.
- Sesgo potencial hacia dispositivos y condiciones de captura del dataset (agrupado por `appInstanceId` de Android): puede degradarse en videos de otras plataformas, camaras profesionales o condiciones de iluminacion no representadas.
- No es un modelo generativo ni un sistema de razonamiento: no soporta tool calling, agentes ni texto; su uso esta restringido a clasificacion visual.
- Licencia MIT: permite uso comercial y modificacion, pero no se documentan garantias ni responsabilidad del autor; conviene revisar el aviso legal antes de desplegarlo en produccion.
- No se documentan sesgos demograficos (genero, etnia, edad) en la model card; es recomendable auditar el rendimiento por subgrupos antes de usarlo en decisiones que afecten a personas.
- Fecha de creacion del repositorio (2026-12-07) y ausencia de descargas o likes: modelo muy reciente y sin validacion independiente por la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/TDV/anti-deepfake-fe-dlc-v1
- Repositorio de Deep-Live-Cam (herramienta de la que se generan los deepfakes evaluados): https://github.com/hacksider/Deep-Live-Cam
- FaceForensics++ (dataset de videos reales del split de test): https://github.com/ondyari/FaceForensics
- DINOv3 (backbone principal): https://github.com/facebookresearch/dinov3
- DINOv2 (backbone alternativo): https://github.com/facebookresearch/dinov2
- No se han encontrado en la informacion proporcionada papers, blogs o demos adicionales especificos de este modelo.

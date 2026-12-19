# tirab/ctg-photo-unet-mlx

## Resumen

`tirab/ctg-photo-unet-mlx` (denominado por su autor OBS-STAT TinyCTGUNet v4) es una red neuronal de segmentación semántica de 1,96 MB de pesos, implementada en MLX para Apple Silicon, que actúa como front-end óptico para digitalizar fotografías de tiras de cardiotocografía (CTG) en papel tomadas con smartphone. Forma parte de un pipeline clínico modular junto a un motor de señal fisiológica (`ctg_signal_engine_v2.py`) y un modelo de visión-lenguaje clínico complementario (`tirab/medgemma2-e4b-ctg-mlx-4bit`).

El modelo resuelve un problema concreto de digitalización: extraer las trazas de frecuencia cardíaca fetal (FHR) y de tono uterino (TOCO) de fotografías reales de tiras impresas, con encuadre cerrado, sombras, perspectiva oblicua, rejillas descoloridas y anotaciones manuscritas. Combina una pasada gruesa multi-escala, superresolución de tinta en 3 tiles y un deswarping proyectivo 2D por tramos para obtener tiempo y BPM. Se distribuye bajo licencia Apache 2.0 y está explícitamente marcado como prototipo de investigación, no como dispositivo médico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | U-Net (segmentation semantica de 5 clases) implementada en MLX |
| Parametros totales | no disponible (pesos `ctg_unet_v4.safetensors`: 1,96 MB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision) |
| Tipos de cuantizacion | no disponible (pesos MLX nativos; sin variantes GGUF/4-bit publicadas) |
| Idiomas soportados | no disponible (modelo de vision sin componente textual) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), `ctg_unet_v4.safetensors` |
| Pipeline | image-segmentation |
| Libreria | mlx |
| Tamano del repo | 0,0 GB (pesos de 1,96 MB) |

## Arquitectura y entrenamiento

El modelo es una U-Net de segmentación semántica de 5 clases que separa las regiones de los paneles FHR y TOCO, la tinta de cada traza y el fondo. La inferencia se compone de una pasada gruesa multi-escala común a todos los fabricantes, seguida de una pasada de superresolución de tinta por lotes en 3 tiles de alta resolución, y un deswarping proyectivo 2D por tramos para corregir la curvatura de la tira y recuperar la escala temporal y de BPM. Incluye una guarda condicional de proximidad de marcas negras de registro en Z (cuadrado), que solo se activa cuando se detectan dos o más cuadrados superiores y degrada a modo estándar en papel sin cuadrados.

El entrenamiento cubre tres estilos de papel (verde M1911A/Edan, sombreado marrón/naranja Huntleigh/Sonicaid y rosa/rojo Philips/GE), con encuadre cerrado del 85–98 %, rechazo de cabeceras impresas de paciente, inmunidad a firmas y sellos clínicos, y distractores de carpetas de fondo. No se especifica en la información disponible el número de tokens, imágenes ni la composición exacta del dataset, ni si se empleó RLHF o DPO (no aplica en un modelo de segmentación). El autor cita una verificación formal de las guardas de seguridad en TLA+/TLC con 1.734.402 estados explorados y 0 errores.

## Capacidades

- Segmentación semántica de 5 clases sobre fotografías de tiras CTG: paneles FHR y TOCO, tinta de cada traza y fondo.
- Digitalización óptica de tiras curvas con corrección de perspectiva y deswarping proyectivo 2D por tramos.
- Adaptación multi-escala y multi-fabricante (papel verde, sombreado marrón/naranja y rosa/rojo).
- Superresolución de tinta en 3 tiles para trazas descoloridas o con sombras.
- Rechazo de cabeceras de paciente, firmas y sellos clínicos.
- Mecanismo de abstención: devuelve "abstain" en condiciones de calidad insuficiente (deslumbramiento severo, desenfoque de movimiento) en lugar de alucinar la traza.
- Integración con el motor fisiológico `ctg_signal_engine_v2.py`, que añade STV por épocas de 3,75 s (Dawes–Redman), detección de patrones sinusoidales por PSD de Welch (3–5 cpm), área acumulada de hipoxia por desaceleraciones (bpm·min) y deriva dinámica de línea base intraparto (ΔB).
- No dispone de generación de texto, tool calling ni capacidades de agente: es un componente de visión dentro de un pipeline mayor.

## Casos de uso

- Digitalización de archivos obstétricos en papel: convertir fotografías de tiras CTG almacenadas en historias clínicas en series temporales de FHR y TOCO para análisis retrospectivo, aprovechando la corrección de perspectiva y la adaptación multi-fabricante.
- Triage remoto en entornos con recursos limitados: un profesional sanitario fotografía la tira con el móvil y el pipeline extrae la señal para que el modelo clínico complementario (`medgemma2-e4b-ctg-mlx-4bit`) clasifique según FIGO/NICE; la abstención al 100 % en condiciones ilegibles evita falsos negativos por imagen degradada.
- Control de calidad de registros intraparto: el motor v2 calcula STV, área de hipoxia por desaceleraciones y deriva de línea base, útiles para auditoría de partos y detección de acidemia metabólica severa (el autor reporta 100 % de detección de casos patológicos con pH ≤ 7,05 / BDecf ≥ 12 en 406 partos CTU-UHB).
- Investigación clínica retrospectiva: digitalizar cohortes de tiras en papel para construir datasets anotados de FHR/TOCO con precisión sub-bpm (MAE de 0,88 bpm en 60 fotos legibles del benchmark del autor).
- Formación y simulación obstétrica: generar trazas digitalizadas desde fotografías de casos docentes para enseñar lectura de CTG con métricas objetivas de STV y desaceleraciones.
- Integración en aplicaciones de salud para Apple Silicon: al ser MLX y pesar 1,96 MB, puede ejecutarse en Mac o iPad con chip Apple para procesar localmente fotografías sin salida de datos del dispositivo (relevante para cumplimiento de privacidad PHI).
- Preprocesado para pipelines de visión-lenguaje: servir como etapa de extracción de señal antes de un VLM clínico, reduciendo la carga de razonamiento visual del modelo grande.

## Benchmarks y rendimiento

El autor publica un benchmark sobre 72 fotografías de estrés multi-fabricante (12 tiras CTU-UHB con pH de cordón × 6 degradaciones), con MAE en bpm frente a la señal de referencia:

| Escenario de fotografía (n = 12) | MAE v1 | MAE TinyCTGUNet v3 | MAE TinyCTGUNet v4 |
|---|---|---|---|
| `shadow_warm` (sombra de mano + luz cálida) | 7,50 bpm | 12,60 bpm (7 abst) | 0,33 bpm (0 abst, 10/12 FIGO) |
| `green_grid_faded` (rejilla verde GE + tinta descolorida) | 1,75 bpm | 3,91 bpm (1 abst) | 0,42 bpm (0 abst, 10/12 FIGO) |
| `handwriting_clutter` (bolígrafo sobre FHR) | 2,75 bpm | 17,00 bpm (9 abst) | 0,42 bpm (0 abst, 10/12 FIGO) |
| `perspective_desk` (foto oblicua sobre mesa) | 43,08 bpm | 1,64 bpm (1 abst) | 1,55 bpm (1 abst, 9/11 FIGO) |
| `combined_ward_hard` (inclinación + mesa + sombra + bolígrafo + JPEG) | 46,17 bpm | 2,83 bpm (0 abst) | 1,75 bpm (0 abst, 12/12 conservadas) |
| `ruined_glare_blur` (deslumbramiento severo + desenfoque) | Alucinación | 12/12 (100 %) abstención | 12/12 (100 %) abstención |
| Global en 60 fotos legibles | 20,25 bpm | 4,95 bpm (42/60 conservadas) | 0,88 bpm (59/60 = 98,3 % conservadas) |

Métricas de segmentación de los pesos v4: Dice de panel FHR 0,988; panel TOCO 0,983; tinta FHR 0,898; tinta TOCO 0,895.

El motor fisiológico v2 reporta validación en 406 partos intraparto CTU-UHB (100 % de detección de acidemia metabólica severa en casos patológicos; AUROC 0,572 → 0,663), 284 trazas anotadas por expertos FHRMA (80,4 % de recall de desaceleraciones) y una suite ciega de 24 casos fisiológicos (25,0 % → 87,5 %).

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; los pesos ocupan 1,96 MB, por lo que la inferencia cabe en cualquier GPU con varios cientos de MB libres, incluidas GPUs integradas.
- GPU recomendadas: chips Apple Silicon (M1/M2/M3/M4) por ser MLX la librería nativa; no hay soporte oficial documentado para CUDA en esta release.
- Cabe en GPU de consumo: sí, con margen amplio; también en CPU mediante conversión no documentada.
- Opciones de despliegue: MLX (`mlx` library) en Apple Silicon; no se publican pesos GGUF, ONNX ni safetensors estándar para vLLM/TGI/Ollama.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| `tirab/ctg-photo-unet-mlx` (v4) | U-Net segmentación CTG | no disponible (1,96 MB pesos) | no aplica | MAE 0,88 bpm en 60 fotos legibles | Apache 2.0 | Hugging Face, MLX |
| `tirab/medgemma2-e4b-ctg-mlx-4bit` | VLM clínico complementario | 4,8 GB (4-bit) | no disponible | 93,3 % exactitud FIGO/NICE, κ = 0,950 | no disponible en la información | Hugging Face, MLX |
| `tirab/medgemma2-e4b-ctg` | VLM clínico BF16 | 15,9 GB | no disponible | no disponible | no disponible en la información | Hugging Face |
| Otros modelos de segmentación CTG | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

No se han identificado en la información disponible modelos comparables de segmentación de tiras CTG en papel; las alternativas listadas son componentes del mismo pipeline del autor.

## Limitaciones y advertencias

- Prototipo de investigación: el autor indica explícitamente que no está aprobado como dispositivo médico (SAHPRA/FDA/CE) y requiere verificación clínica obstétrica junto a la cama.
- Riesgo de alucinación visual en condiciones extremas: aunque v4 abstiene en el 100 % de los casos de deslumbramiento y desenfoque severos, el benchmark anterior (v1) alucinaba trazas en esos escenarios; la fiabilidad depende del mecanismo de abstención.
- Dependencia de Apple Silicon: la librería MLX limita el despliegue a hardware Apple; no hay pesos GGUF/ONNX publicados para entornos CUDA o CPU estándar.
- Sesgos y cobertura de fabricantes: el entrenamiento cubre tres estilos de papel (Edan/M1911A, Huntleigh/Sonicaid, Philips/GE); papeles de otros fabricantes o formatos no validados podrían degradar la precisión.
- Sin metadatos de idioma ni de parámetros: la información disponible no detalla el número de parámetros totales, composición del dataset de entrenamiento ni número de imágenes.
- Sin datos de latencia o throughput: no se publican mediciones de rendimiento de inferencia.
- Uso clínico: los resultados de detección de acidemia (100 % en casos patológicos) provienen de una cohorte concreta (CTU-UHB, n = 406) y no sustituyen la valoración clínica; la decisión final debe recaer en el obstetra.
- Licencia Apache 2.0: permite uso comercial, pero la advertencia de "no dispositivo médico" debe respetarse en cualquier despliegue en producción sanitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tirab/ctg-photo-unet-mlx
- Modelo clínico complementario (4-bit MLX): https://huggingface.co/tirab/medgemma2-e4b-ctg-mlx-4bit
- Modelo clínico complementario (BF16): https://huggingface.co/tirab/medgemma2-e4b-ctg
- Ablación experimental v2: https://huggingface.co/tirab/medgemma2-e4b-ctg-v2
- ORCID del autor: https://orcid.org/0009-0007-2967-4825

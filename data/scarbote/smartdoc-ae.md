# Scarbote/smartdoc-ae

## Resumen

SmartDoc AE es un autoencoder convolucional desarrollado por Scarbote (proyecto academico de la ECE, curso 2026-2027) para la restauracion de documentos escaneados en escala de grises: facturas, cartas, formularios, contratos y fichas de producto. El modelo elimina ruido, manchas, pliegues, sombras y artefactos de compresion JPEG, y devuelve una imagen limpia del documento. Se distribuye en dos variantes: la 1.1.0, con 1,5 millones de parametros y pensada para produccion, y la 1.0.0, con 24,4 millones de parametros y orientada a maxima calidad.

La arquitectura es totalmente convolucional y sigue los bloques de NAFNet (LayerNorm por pixel, convolucion depthwise, SimpleGate) sin atencion global, con un cuello de botella latente de 8 x H/8 x W/8. El modelo opera sobre la densidad de tinta (1 - x) y produce una salida acotada en [0, 1]. Su interes practico radica en el reducido coste computacional de la variante 1.1.0: funciona en un contenedor de 0,25 vCPU y 512 MB con un pico de memoria de 252 MB, lo que lo hace viable en infraestructura muy limitada.

El proyecto incluye pesos en PyTorch y ONNX, y se evalua tanto sobre paginas sinteticas como sobre 30 pares reales del conjunto DESCAN-18K. La model card documenta resultados detallados de PSNR y SSIM, tiempos de inferencia en CPU ARM y GPU GB10, y limitaciones conocidas, lo que facilita una evaluacion rapida antes de integrarlo en un pipeline de digitalizacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Autoencoder convolucional totalmente convolucional con bloques NAFNet (LayerNorm por pixel, convolucion depthwise, SimpleGate), sin atencion global |
| Parametros totales | 1,5 M (version 1.1.0); 24,4 M (version 1.0.0) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de imagen a imagen); procesa por mosaicos de 256 px con solapamiento |
| Tipos de cuantizacion | No disponible (se distribuyen pesos PyTorch y ONNX; no se documentan variantes cuantizadas) |
| Idiomas soportados | Frances (fr) |
| Licencia | No disponible |
| Formato de pesos | PyTorch (`model.pt`, `model_large.pt`) y ONNX (`smartdoc_ae.onnx`, `smartdoc_ae_large.onnx`), con `config.json` |

## Arquitectura y entrenamiento

El modelo es un autoencoder convolucional con un latente de 8 x H/8 x W/8 (ocho veces menos valores que pixeles) y sin conexiones que lo eviten. Emplea los bloques de NAFNet sin atencion global. La version 1.1.0 usa canales (32, 64, 128) con bloques (2, 3, 6) en el codificador y (6, 3, 2) en el decodificador; la 1.0.0 escala a canales (96, 192, 384) con bloques (2, 4, 12) y (12, 4, 2). El modelo trabaja sobre la densidad de tinta (1 - x) y acota la salida a [0, 1].

El entrenamiento se realizo sobre paginas A4 sinteticas a 150 dpi generadas con el script `model/datasets/generate.py` (semilla 42): textos y maquetas variadas, fuentes TeX Gyre, tablas, sellos y firmas. La version 1.1.0 anade contenido gris legitimo (fotos procedurales, recuadros grises, bandas oscuras con texto blanco, subrayado, fichas de producto). Las degradaciones se aplican en tres fases (tinta, papel, escaner): difuminado y falta de tinta, transparencia del reverso, textura y tono del papel, iluminacion, sombras, manchas, pliegues, polvo, desenfoque, remuestreo, ruido, binarizacion fax y JPEG simple o doble. Se usan recortes de 128 x 128 centrados en el contenido, con la mitad re-degradada en cada iteracion. La funcion de perdida combina L1 y L1 sobre gradientes, con AdamW (0,9; 0,9), warmup y decaimiento coseno, media exponencial de pesos y bf16. La 1.1.0 se entreno con 3 000 paginas (dataset v5) durante 90 000 iteraciones en lotes de 64, quedandose con los pesos de la mejor validacion en la iteracion 70 000; la 1.0.0 uso 3 000 paginas sin fotos (dataset v4) y 90 000 iteraciones en lote global de 64 sobre dos DGX Spark con DDP, con mejores pesos en la iteracion 80 000.

## Capacidades

- Restauracion de documentos escaneados en escala de grises: eliminacion de ruido, manchas, pliegues, sombras y artefactos de compresion JPEG.
- Correccion de degradaciones tipicas de fax y fotocopia, incluida la binarizacion agresiva.
- Conservacion de contenido gris legitimo (fotos procedurales, recuadros grises, bandas oscuras con texto blanco) en la version 1.1.0.
- Procesamiento por mosaicos de 256 px con solapamiento para paginas completas de gran tamano.
- Inferencia sin PyTorch mediante ONNX Runtime, con un unico hilo y bajo consumo de memoria.
- Capacidad multilingue limitada al frances en el material de entrenamiento (fuentes y contenidos sinteticos en frances).
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: es un modelo puramente de imagen a imagen.

## Casos de uso

- Digitalizacion masiva de archivos administrativos: el modelo limpia facturas, contratos y formularios escaneados antes de pasarlos por OCR, reduciendo errores de reconocimiento en documentos con ruido de fax o fotocopia. La version 1.1.0 cabe en un contenedor de 0,25 vCPU y 512 MB, por lo que se puede desplegar en infraestructura de bajo coste.
- Preprocesado en pipelines de OCR: al mejorar el PSNR de texto de 15,61 dB a 21,58 dB en paginas sinteticas degradadas, reduce la carga de correccion posterior y mejora la tasa de acierto de motores como Tesseract o similares.
- Restauracion de documentos historicos o mal conservados: elimina manchas, pliegues y sombras de escaneos de baja calidad, aunque sin correccion geometrica (inclinacion o deformacion).
- Limpieza de faxes recibidos: el perfil `fax` pasa de 9,76 dB a 14,99 dB de PSNR de texto con la version 1.1.0, lo que hace legibles documentos que de otro modo serian dificiles de procesar.
- Procesamiento en el borde o en dispositivos de bajos recursos: con 1,5 M de parametros, 6,9 MB en ONNX y 252 MB de pico de memoria, puede ejecutarse en un solo nucleo ARM (4,7 s por pagina A4) o en GPU GB10 (0,26 s).
- Normalizacion de lotes de escaneos heterogeneos: la version 1.1.0 conserva fotos y zonas grises mientras limpia el texto, lo que permite uniformizar documentos mixtos (informes con imagenes, fichas de producto) sin destruir el contenido grafico.
- Integracion en APIs de gestion documental: el ejemplo de la model card muestra un servicio en Azure Container Apps con 0,25 vCPU y 0,5 GiB, adecuado para volumenes moderados con latencia de 19,5 s por pagina A4.

## Benchmarks y rendimiento

Paginas de test sinteticas (60 paginas completas, 10 por perfil de degradacion, procesadas por mosaicos de 256 con solapamiento):

| Metodo | PSNR (dB) | SSIM | PSNR texto (dB) |
|---|---:|---:|---:|
| Pagina degradada | 21,85 | 0,852 | 15,61 |
| Filtro mediano 3 x 3 | 20,45 | 0,887 | 13,51 |
| SmartDoc AE 1.1.0 | 30,01 | 0,980 | 21,58 |
| SmartDoc AE 1.0.0 | 30,66 | 0,975 | 22,31 |

PSNR de texto por perfil de degradacion (pagina degradada frente a 1.1.0):

| Perfil | Pagina degradada | 1.1.0 |
|---|---:|---:|
| `clean_scan` | 24,96 | 26,17 |
| `office_scan` | 16,13 | 23,80 |
| `photocopy` | 13,64 | 22,45 |
| `low_resolution` | 14,43 | 20,63 |
| `damaged` | 14,72 | 21,44 |
| `fax` | 9,76 | 14,99 |

Escaneres reales (30 pares del conjunto de test de DESCAN-18K, paginas de revista impresas y escaneadas, en escala de grises):

| Metodo | PSNR (dB) | SSIM | PSNR texto (dB) |
|---|---:|---:|---:|
| Escaner original | 21,98 | 0,844 | 18,92 |
| SmartDoc AE 1.1.0 | 18,36 | 0,784 | 15,53 |
| SmartDoc AE 1.0.0 | 12,39 | 0,698 | 9,35 |

Tiempos de inferencia:

| Entorno | Imagen | 1.1.0 | 1.0.0 |
|---|---|---:|---:|
| Contenedor de API, 0,25 vCPU, 512 MB, 1 hilo | A4 1240 x 1754 | 19,5 s | demasiado lento |
| Contenedor de API, 0,25 vCPU, 512 MB, 1 hilo | 1448 x 2048 | 24,7 s | demasiado lento |
| 1 nucleo CPU ARM (Grace) | A4 1240 x 1754 | 4,7 s | 35,5 s |
| GPU GB10 | A4 1240 x 1754 | 0,26 s | 1,1 s |

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el modelo es pequeno (1,5 M o 24,4 M de parametros) y en el contenedor de la API la 1.1.0 alcanza un pico de 252 MB de memoria.
- GPU recomendadas: GB10 (DGX Spark) para la 1.0.0, con 1,1 s por pagina A4; la 1.1.0 funciona en GPU y en CPU. No se documentan requisitos para A100, H100 o RTX 4090.
- Cabe en GPU de consumo: si, por tamano (6,9 MB en ONNX la 1.1.0 y 98,8 MB la 1.0.0), aunque no se publican mediciones en tarjetas de consumo.
- Opciones de despliegue: ONNX Runtime (sin PyTorch) y PyTorch; API desplegada en Azure Container Apps con 0,25 vCPU y 0,5 GiB.
- Latencia y throughput: 19,5 s por pagina A4 en el contenedor de la API (1 hilo), 4,7 s en un nucleo ARM Grace y 0,26 s en GPU GB10 para la 1.1.0; la 1.0.0 tarda 35,5 s en CPU ARM y 1,1 s en GB10.

## Comparativa con modelos similares

| Modelo | Parametros | Tipo | PSNR texto (sintetico) | Licencia | Disponibilidad |
|---|---:|---|---:|---|---|
| SmartDoc AE 1.1.0 | 1,5 M | Autoencoder NAFNet | 21,58 dB | No disponible | Hugging Face (PyTorch + ONNX) |
| SmartDoc AE 1.0.0 | 24,4 M | Autoencoder NAFNet | 22,31 dB | No disponible | Hugging Face (PyTorch + ONNX) |
| Filtro mediano 3 x 3 | No aplica | Filtro clasico | 13,51 dB | No aplica | Implementacion estandar |

No se dispone de datos publicados en la informacion proporcionada sobre otros modelos de restauracion de documentos comparables (por ejemplo, variantes de NAFNet o modelos especificos de dewarping y limpieza documental) con los que establecer una comparacion cuantitativa.

## Limitaciones y advertencias

- Entrenado unicamente con documentos sinteticos; el rendimiento en escaneos reales es inferior al de las paginas sinteticas (PSNR de 18,36 dB frente a 30,01 dB).
- Los fondos tintados impresos se blanquean, ya que el modelo los trata como papel amarillento.
- El latente es con perdida: algunos caracteres finos pueden reconstruirse mal y las fotos pierden detalle.
- No realiza correccion geometrica (inclinacion ni deformacion de perspectiva).
- La version 1.0.0 borra fotos y zonas grises en escaneos reales; solo la 1.1.0 las conserva.
- El modelo esta orientado al frances y no se documenta soporte para otros idiomas.
- Licencia no disponible: no se puede confirmar el uso comercial sin consultar al autor.
- Riesgo de alucinacion no aplica en el sentido de generacion de texto, pero existe riesgo de reconstruccion incorrecta de trazos finos.
- No se documentan sesgos demograficos ni de otro tipo, aunque el entrenamiento sintetico con fuentes TeX Gyre puede limitar la generalizacion a tipografias reales.

## Enlaces

- Hugging Face: https://huggingface.co/Scarbote/smartdoc-ae
- Repositorio de codigo: https://github.com/smartdoc-project/smartdoc
- Dataset de evaluacion DESCAN-18K: https://huggingface.co/datasets/ENCLab/DESCAN-18K

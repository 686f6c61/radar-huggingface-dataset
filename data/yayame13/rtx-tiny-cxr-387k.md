# YayaMe13/rtx-tiny-cxr-387k

## Resumen

RTX-Tiny es un clasificador multi-etiqueta de radiografias de torax desarrollado por YayaMe13, un proyecto comunitario publicado en Hugging Face bajo licencia MIT. Con tan solo 387.145 parametros, aborda el problema de la deteccion automatizada de patologias toracicas en imagenes de rayos X en un regimen de extrema eficiencia computacional, pensado para despliegue en CPU x86 y dispositivos de borde (edge AI). Su relevancia radica en que consigue rendimiento competitivo frente a modelos 18 veces mayores, como DenseNet-121 de TorchXRayVision, manteniendo inferencia sub-milisegundo.

El modelo procesa imagenes de 384x384 pixeles y produce 21 mapas de activacion espacial (CAM) ademas de la clasificacion multi-etiqueta. Incorpora modulos guiados por fisica y radiologia, optimizacion basada en Muon (Turbo-Muon) y exportaciones a ONNX y OpenVINO en FP32 e INT8. Todo el material (pesos, calibraciones, benchmarks) esta publicado en la misma pagina de Hugging Face del proyecto.

Es importante senalar que se trata de un prototipo de investigacion de codigo abierto entrenado con datasets publicos desidentificados y no es un dispositivo medico certificado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal convolucional ligera con modulos FiLM y frecuencia (variante `p3_2_film_freq_bl`); detalles completos no disponibles en la informacion proporcionada |
| Parametros totales | 387.145 (version single); 1.551.630 (ensemble de 4 modelos) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (entrada de imagen 384x384 pixeles) |
| Tipos de cuantizacion | INT8, FP32 (exportaciones OpenVINO) |
| Idiomas soportados | no disponible (modelo de vision, sin procesamiento de lenguaje) |
| Licencia | MIT |
| Formato de pesos | PyTorch, ONNX, OpenVINO FP32 e INT8 |

## Arquitectura y entrenamiento

RTX-Tiny emplea una arquitectura convolucional compacta con micro-modulos guiados por fisica y radiologia, denominada en la model card `p3_2_film_freq_bl`. Segun el autor, incorpora modulacion FiLM (feature-wise linear modulation) y componentes de frecuencia, y no usa destilacion de profesor ("teacher-free"). El entrenamiento se realizo con el optimizador Turbo-Muon, que preserva el rango espectral, y a lo largo del desarrollo se descartaron empiricamente mas de 10 ideas populares mediante falsificacion.

Los datos de entrenamiento provienen exclusivamente de datasets publicos de radiografias de torax desidentificadas: NIH ChestX-ray14, CheXpert y RSNA Pneumonia. El autor destaca una higiene estricta contra fugas de datos y evaluacion en cohortes externas no vistas, como VinDr-CXR (15.000 imagenes de hospitales vietnamitas con triple lectura por radiologos certificados), sin ajuste fino y con preprocesado nativo de cada modelo. No se detalla la composicion exacta ni el numero de tokens (no aplica a vision) ni un proceso especifico de RLHF/DPO; la informacion disponible no lo indica.

## Capacidades

- Clasificacion multi-etiqueta de patologias en radiografias de torax (21 salidas, incluidas neumotorax, derrame pleural, consolidacion, cardiomegalia, infiltracion y opacidades pulmonares).
- Generacion de 21 mapas de activacion espacial (CAM) en un solo pase forward, lo que facilita la interpretabilidad.
- Inferencia en CPU x86 en menos de 1 ms con INT8 (0,94 ms; 1.064 FPS) y de 11,38 ms con DenseNet-121 de referencia.
- Exportacion a ONNX y OpenVINO, incluida cuantizacion INT8 con huella de 0,58 MB.
- Capacidad de ensemble: 4 modelos distintos (`p3_1`, `p3_2`, `p3_3` y otros no detallados) combinados mejoran el AUROC externo.
- Calibracion de confianza: ECE de 0,0134 en test con 15 bins.
- Capacidades multilingues, agentes, tool calling o vision general no disponibles; el modelo se limita a clasificacion de imagen medica.

## Casos de uso

- Triage en entornos con recursos limitados: el modelo puede ejecutarse en CPU sin GPU, con 0,94 ms por imagen, lo que permite procesar grandes volumenes de radiografias en hospitales con infraestructura modesta.
- Segunda opinion en investigacion: su AUROC externo de 0,8718 (Macro-9 en VinDr-CXR) lo hace util como referencia en pipelines de validacion de modelos clinicos o estudios de reproducibilidad.
- Prototipos de edge AI: con 0,58 MB en INT8 y exportaciones OpenVINO, es viable en dispositivos de red/edge, como estaciones de rayos X con procesamiento local sin conexion a la nube.
- Interpretabilidad radiologica: los 21 CAM generados en un solo pase permiten a investigadores visualizar regiones relevantes por patologia sin coste adicional de inferencia.
- Ensamble multi-modelo para mejora de rendimiento: combinar las cuatro variantes (1,55 M parametros totales) eleva el AUROC externo a 0,8790 y mejora la calibracion, a un coste de 3,76 ms por imagen.
- Benchmarking de cuantizacion: sirve como objeto de estudio para comparar el impacto de FP32 frente a INT8 en tareas de imagen medica, con calibraciones y JSON de resultados publicados.
- Educacion y practicas de ML: por su tamano reducido y su licencia MIT permeable, es adecuado para ensenar tecnicas de optimizacion (Turbo-Muon), higiene de datos y evaluacion externa en vision medica.

## Benchmarks y rendimiento

Los datos de benchmark proceden de la model card del autor:

| Benchmark / Metrica | RTX-Tiny single (387K) | RTX-Tiny 4x (1,55M) | DenseNet-121 "all" (7,0M) | DenseNet-121 "nih" (7,0M) |
|---|---:|---:|---:|---:|
| Parametros | 387.145 | 1.551.630 | 6.966.034 | 6.966.034 |
| Huella OpenVINO x86 | 0,58 MB (INT8) / 0,73 MB (FP32) | ~2,30 MB (INT8) | 13,19 MB (FP32) | 13,19 MB (FP32) |
| Latencia en CPU x86 | 0,94 ms (INT8) / 1,20 ms (FP32) | ~3,76 ms | 11,38 ms | 11,38 ms |
| VinDr-CXR external zero-shot, consenso >=2/3, Macro-9 | 0,8718 | 0,8790 | 0,8323 | 0,7543 |
| VinDr-CXR external zero-shot, any rad >=1/3, Macro-9 | 0,8425 | 0,8536 | 0,8155 | 0,7471 |
| NIH14 test oficial (25.703 imagenes, 14 clases) | 0,7978 (0,8023 sin RSNA) | 0,8069 | 0,7216* | 0,6720* |
| CheXpert valid oficial (202 frontal, Comp-5) | 0,8761 (0,8807 `p3_3`) | 0,8861 | 0,8354* | 0,7721* |
| RSNA test lung opacity | 0,8309 (0,8365 `p3_1`) | 0,8401 | 0,8337* | no disponible |
| ECE calibrado en test (15 bins) | 0,0134 (0,0119 `p3_3`) | 0,0137 | no disponible | no disponible |

\*El autor advierte que en los datasets in-domain (NIH14 y CheXpert) el padding letterbox a 384 px penaliza a TorchXRayVision, entrenado con recorte central a 224 px; en el benchmark externo de VinDr-CXR se respeto el preprocesado nativo de cada modelo y RTX-Tiny mantuvo la ventaja (+3,95 pp single, +4,67 pp ensemble).

## Requisitos de hardware

- VRAM: practicamente nula en CPU; en GPU la huella de memoria es inferior a 1 MB de pesos en INT8 y ~0,73 MB en FP32 (mas activaciones de 384x384).
- GPU recomendadas: no se requiere GPU; el modelo esta disenado para CPU x86. Puede ejecutarse en cualquier GPU por su tamano minimo (A100, H100, RTX 4090, RTX 3060, etc.), aunque el autor enfatiza el despliegue en CPU.
- Cabe en cualquier GPU consumer y tambien en dispositivos sin GPU (CPU x86, posiblemente ARM con ONNX/OpenVINO).
- Opciones de despliegue: OpenVINO (exportaciones FP32 e INT8 publicadas), ONNX Runtime, PyTorch.
- Latencia y throughput estimados (segun el autor): 0,94 ms/imagen (1.064 FPS) en CPU x86 de sobremesa con INT8; 1,20 ms con FP32; ~3,76 ms (265 FPS) para el ensemble de 4x.

## Comparativa con modelos similares

| Modelo | Parametros | Entrada | Huella INT8/FP32 | Latencia CPU x86 | Macro-9 VinDr-CXR (consenso) | Licencia | Disponibilidad |
|---|---:|---|---:|---:|---:|---|---|
| RTX-Tiny single | 387.145 | 384x384 + 21 CAM | 0,58 MB / 0,73 MB | 0,94 ms | 0,8718 | MIT | Hugging Face |
| RTX-Tiny 4x ensemble | 1.551.630 | 384x384 + 21 CAM | ~2,30 MB | ~3,76 ms | 0,8790 | MIT | Hugging Face |
| TorchXRayVision DenseNet-121 "all" | 6.966.034 | 224x224 sin CAM | no disponible | 11,38 ms | 0,8323 | no disponible en la informacion | TorchXRayVision |
| TorchXRayVision DenseNet-121 "nih" | 6.966.034 | 224x224 sin CAM | no disponible | 11,38 ms | 0,7543 | no disponible en la informacion | TorchXRayVision |

Otros modelos comparables de la misma categoria (clasificadores CXR ligeros) no se detallan en la informacion disponible.

## Limitaciones y advertencias

- No es un dispositivo medico certificado (no tiene aprobacion FDA ni marca CE); el autor prohibe explicitamente su uso en diagnostico, triage o decisiones clinicas.
- Entrenado solo con datasets publicos desidentificados (NIH ChestX-ray14, CheXpert, RSNA Pneumonia); la generalizacion a otros hospitales o poblaciones puede variar, aunque el propio autor reporta mejora sobre DenseNet-121 en cohortes externas (VinDr-CXR).
- En la clase Cardiomegaly, RTX-Tiny queda por debajo de DenseNet-121 "all" en Zero-Shot VinDr-CXR (0,9040 frente a 0,9126 en consenso; 0,8591 frente a 0,8907 en regimen any rad).
- Posible sesgo de los datasets de entrenamiento hacia poblaciones estadounidenses; no se detallan estudios de sesgo por sexo, edad o etnia.
- La model card advierte de riesgo de alucinacion o falsos positivos/negativos inherente a clasificadores de imagen medica; no se proporcionan tasas de error especificas por clase ademas del AUROC.
- La evaluacion in-domain (NIH14, CheXpert) esta sesgada por el padding letterbox en los shards de 384 px, como reconoce el autor; las cifras in-domain no son directamente comparables con las de DenseNet-121.
- No hay informacion sobre cuantizacion distinta de INT8/FP32 ni sobre compatibilidad con arquitecturas ARM o GPU movil.
- El soporte comunitario es minimo: 0 descargas y 0 likes en el momento de la consulta, sin historial de mantenimiento ni contribuciones externas.

## Enlaces

- Hugging Face: https://huggingface.co/YayaMe13/rtx-tiny-cxr-387k
- Modelo relacionado (Mars-CXR v2.1, 479K): https://huggingface.co/YayaMe13/mars-cxr-v21-479k
- TorchXRayVision (referencia comparativa): no se proporciona enlace en la informacion disponible
- Paper, blog o repositorio del autor: no disponibles en la informacion proporcionada

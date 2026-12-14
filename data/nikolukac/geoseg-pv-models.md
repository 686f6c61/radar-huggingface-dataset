# nikolukac/GeoSeg-PV-models

## Resumen

GeoSeg-PV-models es una coleccion de pesos entrenados para la segmentacion semantica de modulos fotovoltaicos individuales en imagenes satelitales de muy alta resolucion. No es un modelo de lenguaje ni un modelo generativo: es un conjunto de 85 archivos de pesos (11,2 GB en total) que corresponden a 10 arquitecturas de segmentacion, cada una con y sin modulo de optimizacion fina (FOM), y 5 pesos por configuracion (uno por cada particion de datos o split). Lo desarrolla Nikolina Lukac y colaboradores de la Universidad de Maribor y la Universidad de Ljubljana, en el marco del articulo publicado en *Applied Sciences* en 2025.

El modelo resuelve un problema concreto: detectar y delimitar paneles solares individuales en imagenes de satelite con una resolucion de aproximadamente 0,1 m por pixel (nivel de zoom 20 de Google). Esto permite inventariar instalaciones fotovoltaicas a escala regional y, combinado con datos de elevacion, estimar la inclinacion de los paneles. La relevancia actual reside en la expansion del autoconsumo solar y la necesidad de auditorias automaticas de infraestructura energetica distribuida.

La entrada es una imagen RGB de 8 bits normalizada con media y desviacion estandar de ImageNet; la salida son dos logits por pixel (clase 0: fotovoltaica, clase 1: fondo). Los pesos se distribuyen en formato safetensors y la licencia CC BY 4.0 permite uso comercial con atribucion mediante citacion del articulo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | 10 redes de segmentacion: UNetFormer (ResNet-18, EfficientNet-B5, SE-ResNeXt26d-32x4d), FT-UNetFormer (Swin-B), DCSwin (Swin-S), BANet (ResT-Lite), A2-FPN (ResNet-18), MANet (ResNet-18, EfficientNet-B5, SE-ResNeXt26d-32x4d) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; ventana de inferencia de 512 x 512 pixeles con solapamiento y mezcla |
| Tipos de cuantizacion | no disponible (pesos en safetensors, presumiblemente fp32 o fp16; no se documenta) |
| Idiomas soportados | no aplica (modelo de vision) |
| Licencia | CC BY 4.0 (pesos); codigo GeoSeg-PV bajo GPL-3.0 |
| Formato de pesos | safetensors (85 archivos, 11,2 GB) |

## Arquitectura y entrenamiento

El repositorio agrupa diez arquitecturas de segmentacion semantica adaptadas al dominio de teledeteccion. Las variantes mas ligeras usan codificadores convolucionales (ResNet-18, EfficientNet-B5, SE-ResNeXt26d-32x4d) sobre cabezas UNetFormer, MANet o A2-FPN. Las variantes mas pesadas emplean transformadores visuales: FT-UNetFormer con Swin-B y DCSwin con Swin-S. Cada red se ofrece en dos versiones: una directa y otra con un modulo de optimizacion fina (FOM) que refina las predicciones y mejora sistematicamente la F1 entre 2 y 4 puntos porcentuales.

El entrenamiento se realizo sobre imagenes de Google a nivel de zoom 20 remuestreadas a una distancia de muestreo en el suelo (GSD) de 0,096 a 0,099 m. Los detalles sobre numero de tokens o imagenes de entrenamiento, composicion del dataset y uso de tecnicas de aumento no estan disponibles en la informacion proporcionada. Cada configuracion se entreno en cinco particiones (fold 0 a 4), lo que permite validacion cruzada y promediado de predicciones. La inferencia se realiza por parches de 512 x 512 pixeles con mezcla de solapamientos, y admite promediar varios modelos pasandolos como lista.

## Capacidades

- Segmentacion semantica binaria pixel a pixel de modulos fotovoltaicos en imagenes RGB satelitales.
- Deteccion de paneles individuales (no solo areas agregadas), gracias a la resolucion de ~0,1 m por pixel.
- Procesamiento de imagenes de cualquier tamano mediante division en parches de 512 x 512 con mezcla de solapamientos.
- Salida de probabilidad por pixel (`predict_proba`), lo que permite ajustar el umbral de decision (por defecto 0,5).
- Promediado de predicciones de multiples modelos o splits para reducir varianza.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues.
- No es un modelo generativo: no produce texto ni descripciones, solo mascaras de segmentacion.

## Casos de uso

- Inventario de instalaciones fotovoltaicas a escala regional: el modelo procesa ortoimagenes satelitales a 0,1 m y genera mascaras binarias de paneles, permitiendo contabilizar y localizar instalaciones en areas extensas con F1 superior a 0,95 en la mejor configuracion.
- Estimacion de inclinacion de paneles: combinando la mascara de segmentacion con datos de elevacion (LiDAR o estereoscopia), se puede derivar la orientacion e inclinacion de cada array, tal como propone el articulo asociado.
- Auditoria de subvenciones o autoconsumo: verificar mediante imagen satelital si las instalaciones declaradas existen y coinciden en superficie y ubicacion.
- Monitorizacion temporal de expansion solar: al procesar imagenes de distintas fechas, se detectan nuevas instalaciones y se mide el crecimiento de capacidad instalada.
- Planificacion energetica municipal: generar mapas de potencial solar por distrito o municipio a partir de la segmentacion automatica de cubiertas y suelo.
- Integracion en pipelines GIS: la salida por pixel se puede rasterizar, vectorizar y cruzar con catastros o capas de red electrica para estudios de viabilidad.
- Investigacion en teledeteccion: banco de 10 arquitecturas con 5 splits cada una para comparar metodos de segmentacion en un dominio especifico y reproducible.

## Benchmarks y rendimiento

Resultados de F1 e IoU de la clase fotovoltaica sobre los tiles de test de cada split (8 tiles de 512 x 512 pixeles centrales). Los datos provienen de la model card y del articulo asociado.

| Configuracion | Red | Codificador | FOM | F1 (media ± desv.) | IoU (media ± desv.) |
|---|---|---|---|---|---|
| `ftunetformer_fom` | FT-UNetFormer | Swin-B | si | 0,952 ± 0,008 | 0,908 ± 0,014 |
| `manet_effb5_fom` | MANet | EfficientNet-B5 | si | 0,949 ± 0,010 | 0,904 ± 0,019 |
| `unetformer_effb5_fom` | UNetFormer | EfficientNet-B5 | si | 0,948 ± 0,008 | 0,901 ± 0,014 |
| `manet_seresnext26d_fom` | MANet | SE-ResNeXt26d-32x4d | si | 0,948 ± 0,010 | 0,901 ± 0,018 |
| `unetformer_seresnext26d_fom` | UNetFormer | SE-ResNeXt26d-32x4d | si | 0,942 ± 0,018 | 0,891 ± 0,031 |
| `manet_r18_fom` | MANet | ResNet-18 | si | 0,941 ± 0,007 | 0,889 ± 0,012 |
| `unetformer_r18_fom` | UNetFormer | ResNet-18 | si | 0,939 ± 0,012 | 0,886 ± 0,022 |
| `banet_fom` | BANet | ResT-Lite | si | 0,937 ± 0,015 | 0,882 ± 0,026 |
| `dcswin_fom` | DCSwin | Swin-S | si | 0,934 ± 0,009 | 0,876 ± 0,015 |
| `a2fpn_fom` | A2-FPN | ResNet-18 | si | 0,934 ± 0,010 | 0,876 ± 0,018 |
| `ftunetformer` | FT-UNetFormer | Swin-B | no | 0,915 ± 0,006 | 0,843 ± 0,011 |
| `unetformer_effb5` | UNetFormer | EfficientNet-B5 | no | 0,914 ± 0,005 | 0,842 ± 0,009 |
| `unetformer_seresnext26d` | UNetFormer | SE-ResNeXt26d-32x4d | no | 0,911 ± 0,007 | 0,837 ± 0,012 |
| `unetformer_r18` | UNetFormer | ResNet-18 | no | 0,905 ± 0,007 | 0,827 ± 0,012 |
| `dcswin` | DCSwin | Swin-S | no | 0,899 ± 0,005 | 0,817 ± 0,008 |
| `a2fpn` | A2-FPN | ResNet-18 | no | 0,898 ± 0,005 | 0,815 ± 0,009 |
| `banet` | BANet | ResT-Lite | no | 0,927 ± 0,018 | 0,864 ± 0,031 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. Las variantes con Swin-B y EfficientNet-B5 son las mas pesadas; las variantes con ResNet-18 son las mas ligeras y probablemente inferiores a 2 GB en fp16.
- GPU recomendadas: no se especifican en la informacion proporcionada. El codigo usa PyTorch con `device='cuda'`; se puede ejecutar en cualquier GPU compatible con CUDA.
- Cabe en GPU de consumo: si, al menos las variantes con ResNet-18 y ResT-Lite; las variantes Swin-B y EfficientNet-B5 requieren mas memoria pero siguen siendo manejables en GPUs de consumo modernas (8-16 GB) para inferencia por parches.
- Opciones de despliegue: inferencia nativa con PyTorch a traves de `geoseg.pv.load_model` y `predict_proba`; script `pv_inference.py` del repositorio GeoSeg-PV. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplican a modelos de vision de este tipo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos comparativos con otros modelos de segmentacion de fotovoltaica en la informacion proporcionada. Como referencia interna, la comparativa entre las propias configuraciones muestra que la mejor variante (`ftunetformer_fom`, Swin-B con FOM) alcanza F1 0,952 frente a 0,915 de la misma red sin FOM, y que las variantes con FOM superan sistematicamente a sus equivalentes sin FOM. No se han publicado comparaciones con modelos externos en la informacion disponible.

## Limitaciones y advertencias

- Entrenado exclusivamente con imagenes de Google a zoom 20 y GSD ~0,1 m; otras fuentes o resoluciones requieren remuestreo previo (`--gsd 0.1`) y pueden degradar el rendimiento.
- El dominio de entrenamiento son imagenes RGB de satelite; no se ha validado en imagenes aereas de dron, Sentinel-2 (10 m) ni en otras bandas espectrales.
- Riesgo de falsos positivos en superficies con apariencia similar (cubiertas metalicas, invernaderos, paneles reflectantes) no cuantificado en la informacion disponible.
- La licencia CC BY 4.0 permite uso comercial, pero exige atribucion mediante citacion del articulo; el codigo GeoSeg-PV esta bajo GPL-3.0, lo que impone obligaciones adicionales si se distribuye una obra derivada del codigo.
- Las imagenes de ejemplo incluidas en el repositorio (overlay) estan sujetas a copyright de Google y socios y no estan cubiertas por la licencia CC BY.
- No se documentan sesgos geograficos, pero al entrenarse con imagenes de una region concreta (no especificada) puede tener menor rendimiento en otras latitudes, tipos de cubierta o practicas de instalacion.
- No es un modelo de lenguaje: no admite prompts textuales, tool calling ni razonamiento; cualquier uso debe ser como segmentador de imagenes.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/nikolukac/GeoSeg-PV-models
- Codigo GeoSeg-PV: https://github.com/nikolukac/GeoSeg-PV
- GeoSeg original: https://github.com/WangLibo1995/GeoSeg
- Articulo: N. Lukac et al., "Detection and Optimization of Photovoltaic Arrays' Tilt Angles Using Remote Sensing Data", *Applied Sciences* 15(7), 3598, 2025. https://doi.org/10.3390/app15073598
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/

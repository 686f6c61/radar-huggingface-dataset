# Zain-1389/loomguard-bundles

## Resumen

LoomGuard es una coleccion de modelos de deteccion y localizacion de anomalias en tejidos, desarrollada por Zain-1389 (Zain-Shykh). No es un modelo de lenguaje: es un conjunto de checkpoints de vision por computador orientados a inspeccion textil industrial, publicados como bundles reproducibles con `model.pt`, `config.yaml` y `calibration.json`. El repositorio de Hugging Face ocupa 16,2 GB y contiene 97 perfiles de estudio y 90 objetos de checkpoint distintos por SHA-256.

La coleccion combina dos familias de algoritmos: PatchCore, que compara embeddings de parches de las capas 2 y 3 de un WideResNet-50-2 congelado contra un coreset de caracteristicas normales, y Reverse Distillation (RD4AD), que entrena un cuello de botella y un decodificador para reconstruir caracteristicas multiescala del mismo profesor congelado. A partir de los mapas de calor, el pipeline convierte las activaciones en regiones y en estimaciones de clasificacion de cuatro puntos.

Su relevancia es acotada pero concreta: ofrece una implementacion reproducible y verificable (con manifiestos de SHA-256 y calibraciones selladas) de metodos de anomaly detection sin necesidad de ejemplos defectuosos, aplicada a tres datasets textiles (RAW-FABRID, MVTec AD textures y ZJU-Leaper). El alcance declarado es exclusivamente de investigacion, docencia y demostracion academica no comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | PatchCore (memory bank de embeddings de parches) y Reverse Distillation RD4AD (cuello de botella + decodificador), ambos sobre backbone WideResNet-50-2 congelado preentrenado en ImageNet |
| Parametros totales | no disponible (depende del bundle; el backbone es WideResNet-50-2 y los cabezales varian por perfil) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de texto) |
| Tipos de cuantizacion | no disponible; los pesos se distribuyen en `model.pt` (PyTorch) sin variantes cuantizadas publicadas |
| Idiomas soportados | no disponible (modelo de imagen, sin capacidades linguisticas) |
| Licencia | `other` / `dataset-specific-creative-commons-terms`; los pesos heredan los terminos de los datasets de origen: RAW-FABRID CC BY 4.0, MVTec AD CC BY-NC-SA 4.0 y ZJU-Leaper CC BY-NC-SA 4.0 |
| Formato de pesos | PyTorch (`model.pt`) acompanado de `config.yaml` y `calibration.json` por bundle |

## Arquitectura y entrenamiento

PatchCore opera en modo one-class: durante el entrenamiento solo se usan imagenes normales, de las que se extraen embeddings de parches de las capas 2 y 3 del WideResNet-50-2 congelado y se almacenan en un coreset de caracteristicas normales. En inferencia, la distancia de cada parche al coreset produce un mapa de anomalia que se umbraliza y se convierte en regiones. RD4AD sigue el esquema de destilacion inversa: un cuello de botella y un decodificador se entrenan para reconstruir las caracteristicas multiescala del mismo profesor congelado, de modo que la discrepancia de reconstruccion actua como senal de anomalia. No hay datos de numero de tokens, composicion de dataset ni fases de RLHF/DPO porque no es un modelo generativo de texto.

La coleccion se organiza en bundles de runtime (`<dataset>/<fabric>/<method>/`) y bundles de investigacion (`experiments/<dataset>/<regime>/<fabric>/<method-or-variant>/<seed>/`). El reparto por dataset y metodo es: RAW-FABRID con 0 PatchCore y 31 RD4AD; MVTec AD textures con 0 PatchCore y 5 RD4AD; ZJU-Leaper con 26 PatchCore y 35 RD4AD; en total 26 PatchCore y 71 RD4AD, con 12 rutas de runtime y 85 experimentales. El estudio completo tiene 171 perfiles activos, de los que esta release aloja 97. Cada bundle incluye una calibracion: RD4AD usa un umbral sellado corregido contra el modelo serializado y PatchCore su calibracion original verificada. La carga se hace con deserializacion segura weights-only y el backbone se obtiene por separado desde torchvision.

## Capacidades

- Deteccion de anomalias en imagenes de tejido sin necesidad de ejemplos defectuosos en el entrenamiento (esquema one-class).
- Localizacion de la anomalia mediante mapas de calor convertidos en regiones, con pipeline de `image-segmentation`.
- Clasificacion en cuatro puntos (four-point grading) a partir de las regiones detectadas.
- Dos algoritmos complementarios seleccionables por bundle: PatchCore (basado en memoria de caracteristicas) y RD4AD (basado en reconstruccion).
- Ejecucion local mediante la app Streamlit del proyecto, con acceso opcional al Hub desactivado por defecto.
- Visualizacion de resultados guardados sin cargar pesos, util para revision de estudios.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues: no es un modelo de lenguaje.

## Casos de uso

- Inspeccion de tejido en linea de produccion (fase piloto): cargar el bundle de la tela concreta y ejecutar inferencia sobre cada fotograma para obtener mapa de calor y regiones; adecuado porque cada perfil esta calibrado para una tela y regimen especificos.
- Auditoria academica de metodos de anomaly detection: reproducir los 97 perfiles publicados con sus SHA-256 y calibraciones para comparar PatchCore frente a RD4AD en igualdad de condiciones.
- Estudio de ablaciones y semillas: usar los bundles de `experiments/` con su semilla y variante originales para analizar varianza entre entrenamientos.
- Prototipado de sistemas de control de calidad en telas con ZJU-Leaper: los 26 bundles PatchCore y 35 RD4AD por patron permiten evaluar el metodo por tipo de defecto antes de invertir en una linea real.
- Demostracion docente: la app Streamlit muestra resultados guardados sin necesidad de pesos, lo que facilita explicar el flujo mapa de calor a region a nota en clase.
- Validacion de calibracion de umbrales: comparar la calibracion sellada de RD4AD con la original de PatchCore para entender el impacto del umbral en falsas alarmas y defectos no detectados.
- Integracion como modulo de vision en un pipeline propio: el Inspector del proyecto carga los bundles con pesos seguros y expone la inferencia como paso reutilizable dentro de una aplicacion mayor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite a las mediciones del estudio en el repositorio de GitHub y advierte explicitamente de que los resultados historicos unificados de RAW-FABRID no cumplieron la banda de falsas alarmas del estudio.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el backbone es WideResNet-50-2, por lo que se espera un consumo moderado en inferencia, pero el repositorio completo de 16,2 GB no necesita cargarse entero en memoria.
- GPU recomendadas: no disponible; cualquier GPU con soporte CUDA y suficiente memoria para WideResNet-50-2 y el coreset del bundle.
- Cabe en GPU de consumo: previsiblemente si, dado que el backbone es un ResNet de 50 capas, aunque el tamano exacto del coreset de PatchCore por bundle no se detalla.
- Opciones de despliegue: PyTorch + torchvision; app Streamlit del proyecto; descarga selectiva de subtrees con `hf download --include` y `--local-dir`.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Enfoque | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LoomGuard (esta release) | PatchCore + RD4AD sobre WideResNet-50-2 | no disponible | no aplica | dataset-specific CC (no comercial en MVTec/ZJU) | Hugging Face, 97/171 perfiles |
| PatchCore original (Roth et al.) | Memory bank de parches | backbone variable | no aplica | codigo de investigacion | repositorio academico |
| RD4AD original (Deng y Li) | Destilacion inversa | backbone variable | no aplica | codigo de investigacion | repositorio academico |
| MVTec AD baselines publicados | Multiples metodos | variable | no aplica | CC BY-NC-SA 4.0 (dataset) | benchmark publico |

La comparativa se limita a familias de algoritmos porque no hay datos de parametros ni de rendimiento de LoomGuard en la informacion disponible.

## Limitaciones y advertencias

- El estudio completo registra 26 perfiles RD4AD con valores de BatchNorm guardados no finitos y seis discrepancias historicas de reproduccion.
- Seis calibraciones corregidas del estudio completo siguen marcadas para revision.
- Algunos umbrales tienen poco soporte de validacion y algunos puntos de operacion no cumplen sus criterios de calibracion.
- Los resultados historicos unificados de RAW-FABRID no alcanzaron la banda de falsas alarmas del estudio.
- La inferencia sobre telas no vistas o con la tela equivocada puede omitir defectos, generar falsas alarmas o localizar la zona incorrecta.
- La clasificacion en cuatro puntos depende de la escala fisica declarada o asumida y esta pensada para rollos.
- El rendimiento en produccion y las decisiones de nota no estan validados.
- Restricciones de licencia: los pesos derivados de MVTec AD y ZJU-Leaper son CC BY-NC-SA 4.0, por lo que el uso comercial no esta permitido; solo RAW-FABRID es CC BY 4.0.
- El uso declarado es investigacion, docencia y demostracion academica no comercial.
- El acceso al Hub en la app esta desactivado por defecto y solo siete rutas RD4AD de RAW-FABRID tienen ruta de Hub coincidente; las siete rutas PatchCore de RAW-FABRID requieren bundles separados.

## Enlaces

- Hugging Face: https://huggingface.co/Zain-1389/loomguard-bundles
- Repositorio fuente y release cientifica: https://github.com/Zain-Shykh/LoomGuard/tree/62f2c91e16ff947ddba41009971dc8032596236e/results/derived/loomguard-study-v1
- README del proyecto: https://github.com/Zain-Shykh/LoomGuard
- Inspector (pipeline): https://github.com/Zain-Shykh/LoomGuard/blob/62f2c91e16ff947ddba41009971dc8032596236e/loomguard/pipeline.py
- RAW-FABRID v1: https://data.mendeley.com/datasets/db6g85xsyg/1 (DOI 10.17632/db6g85xsyg.1)
- MVTec AD: https://www.mvtec.com/research-teaching/datasets/mvtec-ad
- ZJU-Leaper: https://nico-zck.github.io/zju-leaper/ (DOI 10.1109/TAI.2021.3057027)

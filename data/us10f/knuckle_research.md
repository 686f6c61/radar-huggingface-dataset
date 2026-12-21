# US10F/Knuckle_Research

## Resumen

Knuckle_Research es un repositorio de investigacion publicado por el usuario US10F en Hugging Face que contiene el codigo, los modelos entrenados y los resultados de un estudio sobre reconocimiento biometrico de nudillos de los dedos (finger-knuckle recognition) mediante aprendizaje metrico profundo. El objetivo central es evaluar si el preentrenamiento con datos sinteticos generados (denominados knuckle_GEN) mejora la verificacion 1:1 y la identificacion 1:N frente al entrenamiento solo con datos reales.

El estudio plantea cuatro experimentos (A1, A2, B1 y B2) que cruzan dos variables: si el conjunto PolyU 3D Finger Knuckle se usa en entrenamiento (A) o solo en test (B), y si se emplea primero datos sinteticos seguido de datos reales (2) o unicamente datos reales (1). El modelo base es una ConvNeXt-Small inicializada con pesos DINOv3 que produce embeddings de 512 dimensiones, entrenada con CircleLoss y memoria entre lotes.

El repositorio tiene un tamano de 0,6 GB y no dispone de model card convencional ni de metadatos de licencia, idiomas o pipeline. Se trata, por tanto, de un proyecto de investigacion biometrica mas que de un modelo de lenguaje, y su relevancia radica en la evidencia cuantitativa sobre el uso de datos sinteticos para mejorar la generalizacion entre dominios en reconocimiento de nudillos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ConvNeXt-Small (inicializada con DINOv3) como extractor de caracteristicas; salida de embedding de 512 dimensiones |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica: modelo de vision) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no aplica: modelo de vision) |
| Licencia | no disponible |
| Formato de pesos | no disponible (el repositorio incluye notebooks y "best model" en carpetas A1, A2, B1 y B2) |

## Arquitectura y entrenamiento

La arquitectura es una red neuronal convolucional de vision ConvNeXt-Small inicializada con pesos DINOv3, configurada para producir un embedding de 512 dimensiones por imagen de nudillo. La funcion de perdida es CircleLoss combinada con memoria entre lotes (cross-batch memory), con un tamano de lote de 640 (40 nudillos x 16 imagenes), imagenes redimensionadas a 300 px y optimizador AdamW con tasa de aprendizaje coseno.

El entrenamiento es identico para todos los experimentos en cuanto a hiperparametros, con 2.324 actualizaciones sobre datos reales; los experimentos A2 y B2 anaden 3.330 actualizaciones adicionales sobre datos sinteticos antes de las reales. Los conjuntos de datos empleados son 11k Hands (limpiado, 6.662 imagenes, 878 nudillos), un conjunto interno Inhouse (limpiado, 945 imagenes, 75 nudillos), PolyU 3D Finger Knuckle (40.128 imagenes, 456 nudillos) y el conjunto sintetico knuckle_GEN (1.420.800 imagenes, 44.400 nudillos).

## Capacidades

- Reconocimiento biometrico de nudillos de los dedos mediante verificacion 1:1 (comparacion de pares) e identificacion 1:N (busqueda en galeria).
- Generacion de embeddings de 512 dimensiones para cada imagen de nudillo, aptos para busqueda por similitud.
- Evaluacion de generalizacion entre dominios (inhouse frente a PolyU) y entre sesiones de captura.
- Analisis comparativo del impacto de datos sinteticos en el rendimiento biometrico.
- No es un modelo de lenguaje: no soporta generacion de texto, tool calling, agentes, razonamiento ni capacidades multilingues.

## Casos de uso

- Verificacion de identidad en control de acceso fisico: el modelo compara dos imagenes de nudillo y decide si pertenecen a la misma persona, con EER de 0,25 % en el conjunto combinado del experimento A2.
- Identificacion 1:N en galerias biometricas: dado un nudillo consulta, el modelo devuelve el candidato mas cercano en el espacio de embeddings de 512 dimensiones, con curvas CMC evaluadas en el repositorio.
- Investigacion sobre datos sinteticos: el repositorio permite reproducir el efecto del preentrenamiento sintetico (knuckle_GEN) sobre la generalizacion entre dominios, con comparaciones directas A1 frente a A2 y B1 frente a B2.
- Desarrollo de sistemas biometricos sin contacto: el reconocimiento de nudillos puede integrarse en escenarios donde las huellas dactilares no son capturables, usando las metricas de GAR@FAR 1 % y 0,1 % como referencia de diseno.
- Evaluacion de robustez entre sesiones: el repositorio incluye ejemplos de la misma sesion frente a sesiones cruzadas (Yousef P06 y PolyU PU004) para analizar variabilidad de captura.
- Benchmark academico de aprendizaje metrico: la combinacion CircleLoss con memoria entre lotes y el esquema de lotes 40x16 sirven como referencia reproducible para experimentos de reconocimiento de patrones en vision por computador.

## Benchmarks y rendimiento

Resultados de verificacion 1:1 publicados en la model card:

| Exp. | Entrenamiento PolyU | Datos sinteticos | Conjunto de test | EER | GAR@FAR 1 % | GAR@FAR 0,1 % | AUC |
|---|---|---|---|---|---|---|---|
| A1 | Si | No | inhouse | 1,17 % | 98,57 % | 94,95 % | 0,9993 |
| A1 | Si | No | polyu | 0,30 % | 99,78 % | 99,55 % | 0,9996 |
| A1 | Si | No | all | 0,32 % | 99,78 % | 99,49 % | 0,9996 |
| A2 | Si | Si | inhouse | 0,51 % (-0,66) | 99,92 % (+1,35) | 97,78 % (+2,83) | 0,9999 (+0,0006) |
| A2 | Si | Si | polyu | 0,27 % (-0,03) | 99,85 % (+0,07) | 99,64 % (+0,09) | 0,9999 (+0,0003) |
| A2 | Si | Si | all | 0,25 % (-0,07) | 99,87 % (+0,09) | 99,65 % (+0,16) | 0,9999 (+0,0003) |
| B2 | No | Si | polyu | 2,32 % | 96,82 % | 93,12 % | 0,9947 |

Los experimentos B1 y B2 en los conjuntos inhouse y all figuran como "in training" o "Pending" en la model card, por lo que no hay resultados cerrados para esas celdas. Los valores entre parentesis de A2 indican el cambio respecto a A1. En el conjunto polyu, A usa 50 personas retenidas y B usa las 228 personas completas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el modelo es una ConvNeXt-Small con salida de 512 dimensiones, lo que en la practica permite inferencia en GPU consumer de gama media, aunque el repositorio no publica mediciones.
- GPU recomendadas: no disponible; al tratarse de un modelo de vision de tamano pequeno, cabe en GPU consumer como RTX 3060 o superiores, aunque no se especifica en la informacion proporcionada.
- Cabe en GPU consumer: si, previsiblemente, dado que el backbone es ConvNeXt-Small; sin cifras oficiales de VRAM.
- Opciones de despliegue: no disponible; el repositorio incluye notebooks de Kaggle y Colab, y carpetas con el "best model" por experimento.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se han publicado comparativas con otros modelos en la informacion disponible. El repositorio se limita a comparar internamente sus cuatro experimentos (A1, A2, B1 y B2) y no referencia lineas base externas de reconocimiento de nudillos.

## Limitaciones y advertencias

- Licencia no disponible: no se especifica permiso de uso comercial ni condiciones de redistribucion, lo que impide asumir uso en produccion sin consultar al autor.
- Resultados incompletos: los experimentos B1 y B2 no tienen metricas cerradas en inhouse ni en all, y B1 no tiene resultados en polyu ("Pending").
- Dominio muy especifico: el modelo trabaja exclusivamente con imagenes de nudillos de los dedos; no es transferible a otras tareas de vision ni de lenguaje.
- Riesgo de sobreajuste al dominio: la diferencia entre A1 (PolyU en entrenamiento) y B2 (PolyU solo en test) muestra una caida notable de rendimiento (EER 0,27 % frente a 2,32 % en polyu), lo que evidencia sensibilidad a la disponibilidad de datos reales del dominio objetivo.
- Sesgos y privacidad: al ser un sistema biometrico, su uso implica datos personales sensibles; no se documentan medidas de privacidad ni evaluacion de sesgos demograficos.
- Repositorio sin model card estandar: faltan metadatos de pipeline, idiomas, cuantizacion y formato de pesos, lo que complica su integracion automatizada.
- Fecha de creacion futura (2026-12-21) en los metadatos: conviene verificar la procedencia y el estado real del repositorio antes de reutilizarlo.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/US10F/Knuckle_Research
- Carpetas de experimentos referenciadas en la model card: `A1/README.md`, `A2/README.md`, `B1/README.md`, `B2/README.md` (dentro del repositorio)
- Carpeta de evaluacion: `evaluation/` (resultados completos 1:1 y 1:N de A1 y A2, imagenes DET y CMC)
- No se han encontrado otros enlaces (paper, blog, demo) en la informacion proporcionada.

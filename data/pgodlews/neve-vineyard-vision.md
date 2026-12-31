# pgodlews/neve-vineyard-vision

## Resumen

Névé Vineyard Vision es un conjunto de modelos de visión por computador orientados a viticultura, desarrollado por el usuario pgodlews y publicado bajo licencia MIT en Hugging Face. Su propósito es clasificar la estructura de parcelas de viñedo a partir de ortofotografías aéreas de 20 cm de resolución (parches de 32 m × 32 m, 160 × 160 px) combinadas con características derivadas de LiDAR (pendiente, orientación, curvatura del terreno, entre otras). El modelo predice si una parcela requiere cable-vincha o trabajo manual frente a tractor, si está abancalada, si supera el 30 % de pendiente y estima la separación entre filas en centímetros.

No es un modelo de lenguaje ni un transformer multimodal generalista: se trata de una red convolucional pequeña (menos de un millón de parámetros) entrenada específicamente sobre datos públicos de Luxemburgo. Su relevancia radica en que aborda un problema cartográfico real (planificación de mecanización agrícola y estudios regionales) con métricas verificadas mediante validación cruzada leave-one-commune-out, y con una model card inusualmente honesta sobre qué gana y qué no gana frente a una regresión logística simple sobre LiDAR.

El repositorio incluye tres checkpoints: fusión RGB+LiDAR, solo RGB y solo terreno LiDAR, lo que permite desplegar la variante más adecuada según los datos disponibles en cada región.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN para clasificación/regresión sobre parches aéreos RGB, con fusión de 11 características tabulares LiDAR (checkpoint principal); variantes solo RGB y MLP sobre características de terreno |
| Parametros totales | 961.508 (aerial_lidar_fusion); 948.132 (aerial_rgb_only); 9.732 (terrain_only_13communes) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (entrada de imagen fija 160 × 160 px, equivalente a 32 m × 32 m a 20 cm/px) |
| Tipos de cuantizacion | no disponible (pesos safetensors en float; el tamaño reducido hace innecesaria la cuantización) |
| Idiomas soportados | no disponible (modelo de visión, sin componente de lenguaje) |
| Licencia | MIT (código) y CC0 Public Domain (datos de entrenamiento, según la model card) |
| Formato de pesos | safetensors (carpeta `checkpoints/`), código Python standalone en `modeling_vineyard_vision.py` |

## Arquitectura y entrenamiento

La variante principal, `aerial_lidar_fusion`, procesa un parche RGB de 160 × 160 px a 20 cm de resolución junto con 11 características LiDAR de terreno (pendiente, orientación, curvatura, entre otras) y produce cuatro salidas: probabilidad de requerir cable-vincha o trabajo manual, probabilidad de abancalamiento, probabilidad de pendiente ≥ 30 % y separación entre filas en centímetros. La cabeza de separación entre filas está acotada mediante `200 + 60 * tanh(...)`, lo que restringe la predicción al intervalo 140–260 cm. El modelo soporta test-time augmentation con 4 rotaciones (`tta4=True`).

El entrenamiento se realizó sobre 5.826 parches (3.076 parcelas) de 4 comunas de Luxemburgo para los checkpoints con imagen aérea, y sobre 3.886 parcelas estrictas de 13 comunas para el checkpoint solo-terreno. Todos los datos son de dominio público (CC0). La evaluación se hizo con validación cruzada leave-one-commune-out, lo que da una estimación realista de generalización geográfica. La model card advierte explícitamente que los pesos publicados se entrenaron con todas las comunas agregadas, por lo que no deben re-evaluarse sobre comunas luxemburguesas como si fueran out-of-sample.

## Capacidades

- Clasificación binaria de mecanización: predice si la parcela requiere cable-vincha o trabajo manual frente a tractor.
- Clasificación de abancalamiento (terrazas).
- Clasificación de pendiente pronunciada (≥ 30 % de grado).
- Regresión de separación entre filas de viñedo en centímetros, acotada a 140–260 cm.
- Fusión multimodal de imagen aérea RGB (20 cm/px) con 11 características LiDAR de terreno.
- Inferencia solo con imagen RGB (checkpoint `aerial_rgb_only`), útil cuando no hay LiDAR.
- Inferencia solo con características LiDAR (checkpoint `terrain_only_13communes`), útil cuando no hay ortofoto.
- Test-time augmentation con 4 rotaciones para mejorar la robustez.
- Procesamiento por lotes de parches georreferenciados para cartografía regional.
- No dispone de tool calling, agentes, capacidades multilingües ni modo de razonamiento: es un modelo de visión de dominio específico.

## Casos de uso

- Cartografía regional de mecanización agrícola: procesar ortofotos de 20 cm y LiDAR de una comuna completa, parche a parche, para generar un mapa de parcelas que requieren cable-vincha o trabajo manual, con el objetivo de priorizar inspecciones de campo y planificación de ayudas.
- Planificación de abancalamiento y riesgo de heladas: usar la probabilidad de terraza y la pendiente estimada para identificar parcelas candidatas a ventiladores antihelada o a estudios de reestructuración.
- Filtrado previo de parcelas para inspección manual: ordenar las parcelas por probabilidad de requerir cable-vincha y revisar solo el 10 % superior, donde el modelo captura el 73 % de los casos reales (149 de 204 en la evaluación leave-one-commune-out).
- Estimación de separación entre filas para inventario vitícola: obtener una estimación automática en centímetros (con MAE de 8,86 cm en la variante solo RGB) para caracterizar parcelas sin trabajo de campo, sabiendo que el modelo se concentra en torno a 160–205 cm en datos luxemburgueses.
- Análisis con datos incompletos: desplegar `terrain_only_13communes` en regiones donde solo hay LiDAR (sin ortofoto) para clasificar mecanización y pendiente, con AUC de 0,869 y 0,986 respectivamente en la evaluación de 13 comunas.
- Análisis con datos incompletos al contrario: desplegar `aerial_rgb_only` cuando solo hay ortofoto, asumiendo que no puede detectar pendiente ni terrazas (AUC de 0,517 en terrazas, cercano al azar).
- Integración en pipelines de teledetección: el código standalone `modeling_vineyard_vision.py` y los pesos safetensors permiten incorporar la inferencia a flujos existentes de GDAL/rasterio sin dependencias de frameworks pesados.
- Estudios comparativos de mecanización entre comunas: usar las métricas por comuna de `results/m4a_vineyard_vision_summary.csv` como referencia para calibrar expectativas de rendimiento en nuevas regiones.

## Benchmarks y rendimiento

Resultados de validación cruzada leave-one-commune-out (4 comunas aéreas, 3.076 parcelas, 204 con cable-vincha/manual):

| Modelo | Row Spacing MAE (cm) | Winch/Manual Brier | Winch/Manual AUC | Top-10 % Hits | Terrace AUC | Steep ≥30 % AUC |
|---|---:|---:|---:|---:|---:|---:|
| Median_200cm (baseline) | 8,919 | 0,06246 | 0,500 | 30/204 | 0,500 | 0,500 |
| Slope_Only_smooth2 (1 feat. LiDAR) | 8,919 | 0,04255 | 0,877 | 130/204 | 0,591 | 0,991 |
| F116_Ridge_Logistic (11 feat. LiDAR) | 10,469 | 0,04170 | 0,898 | 131/204 | 0,808 | 0,991 |
| GBDT_Terrain (11 feat. LiDAR) | 9,253 | 0,04698 | 0,880 | 131/204 | 0,756 | 0,991 |
| Aerial_CNN_RGB_only | 8,864 | 0,06164 | 0,731 | 55/204 | 0,517 | 0,688 |
| Aerial_LiDAR_Fusion | 9,459 | 0,04021 | 0,918 | 149/204 | 0,762 | 0,990 |

Resultados en 13 comunas solo-terreno (3.886 parcelas, 257 con cable-vincha/manual):

| Modelo | Row Spacing MAE (cm) | Winch/Manual Brier | Winch/Manual AUC | Top-10 % Hits | Terrace AUC | Steep ≥30 % AUC |
|---|---:|---:|---:|---:|---:|---:|
| F116_Ridge_Logistic | 10,531 | 0,04346 | 0,894 | 165/257 | 0,719 | 0,987 |
| GBDT_Terrain | 9,051 | 0,04901 | 0,868 | 156/257 | 0,768 | 0,985 |
| M4A_Terrain_NN | 9,387 | 0,04817 | 0,869 | 165/257 | 0,759 | 0,986 |

La conclusión que la propia model card destaca: la fusión RGB+LiDAR mejora la clasificación de mecanización (AUC 0,898 → 0,918; top-10 % 131 → 149), pero una regresión logística de 11 características LiDAR supera a la CNN en detección de terrazas (0,808 frente a 0,762) y una sola característica de pendiente LiDAR ya alcanza 0,991 en pendiente pronunciada.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 100 MB para el checkpoint de fusión (961.508 parámetros en float32 ≈ 3,8 MB de pesos, más activaciones de un parche 160 × 160 × 3). Cabe holgadamente en cualquier GPU consumer y también en CPU.
- GPU recomendadas: no requiere GPU dedicada; funciona en CPU para lotes pequeños y en cualquier GPU (RTX 3060, RTX 4090, A100, H100) para procesar miles de parches con rapidez. El cuello de botella real es el I/O de ortofotos y LiDAR, no el cómputo.
- Cabe en GPU consumer: sí, en cualquier modelo, incluida una GTX 1050 o una GPU integrada.
- Opciones de despliegue: inferencia directa con PyTorch y `modeling_vineyard_vision.py` (código standalone MIT); no hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponibles. Por el tamaño (menos de 1 M de parámetros) y la entrada (160 × 160 px), el throughput esperado es de miles de parches por segundo en GPU y cientos por segundo en CPU, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto / entrada | Rendimiento (mecanización AUC) | Licencia | Disponibilidad |
|---|---|---:|---|---:|---|---|
| Névé Vineyard Vision (aerial_lidar_fusion) | CNN + tabular LiDAR | 961.508 | 160 × 160 px + 11 feat. | 0,918 | MIT / CC0 datos | Hugging Face |
| Névé Vineyard Vision (aerial_rgb_only) | CNN RGB | 948.132 | 160 × 160 px | 0,731 | MIT / CC0 datos | Hugging Face |
| Névé Vineyard Vision (terrain_only_13communes) | MLP tabular | 9.732 | 11 feat. LiDAR | 0,869 | MIT / CC0 datos | Hugging Face |
| F116_Ridge_Logistic (baseline del propio estudio) | Regresión logística | 11 coeficientes | 11 feat. LiDAR | 0,898 (0,894 en 13 comunas) | no aplica (baseline) | no publicado como checkpoint |
| GBDT_Terrain (baseline del propio estudio) | Gradient boosting | no disponible | 11 feat. LiDAR | 0,880 (0,868 en 13 comunas) | no aplica (baseline) | no publicado como checkpoint |
| Detección de líneas por FFT 2D | Procesado de señal | no aplica | Imagen aérea | no disponible (la model card indica que fallaba entre comunas) | no aplica | no disponible |

No se han identificado en la información proporcionada modelos públicos comparables de clasificación de mecanización vitícola; las alternativas de la tabla son los propios baselines evaluados en el estudio del autor.

## Limitaciones y advertencias

- La model card advierte que los pesos publicados se entrenaron con todas las comunas agregadas; no deben re-evaluarse sobre comunas luxemburguesas como si fueran out-of-sample.
- Una sola característica de pendiente LiDAR iguala o supera a la CNN en pendiente pronunciada (AUC 0,991) y una regresión logística de 11 características LiDAR supera a la CNN en detección de terrazas (0,808 frente a 0,762). El valor añadido real de la fusión se limita a la clasificación de mecanización.
- La variante solo RGB no puede detectar pendiente ni terrazas: AUC de 0,517 en terrazas (cercano al azar) y 0,688 en pendiente.
- La separación entre filas está acotada artificialmente al intervalo 140–260 cm y, en datos luxemburgueses, se concentra en 157–202 cm. El MAE de la variante solo RGB (8,864 cm) apenas mejora el de predecir una constante de 200 cm (8,919 cm).
- El modelo está entrenado exclusivamente con datos de Luxemburgo; su generalización a otras regiones vitícolas no está verificada.
- El dominio de aplicación es estrecho: solo viticultura y estructura de parcelas. No debe usarse para otras tareas de clasificación de imágenes.
- Riesgo de alucinación no aplica en el sentido de modelos generativos, pero sí existe riesgo de predicciones sobreconfiadas fuera de la distribución de entrenamiento (otras resoluciones, otras variedades de cultivo, otras condiciones de iluminación).
- La licencia MIT cubre el código; los datos de entrenamiento son CC0 según la model card. No se documentan restricciones adicionales para uso comercial.
- No hay información publicada sobre sesgos geográficos, temporales o de resolución más allá de la advertencia de que los datos son luxemburgueses.
- El repositorio ocupa 0,0 GB según Hugging Face, lo que confirma el tamaño reducido, pero también implica que no se incluyen los datos de entrenamiento ni los resultados completos en el propio repo (solo referencias a `results/m4a_vineyard_vision_summary.csv`).

## Enlaces

- Hugging Face: https://huggingface.co/pgodlews/neve-vineyard-vision
- Código de inferencia standalone: `modeling_vineyard_vision.py` dentro del repositorio de Hugging Face
- Resultados de benchmarks: `results/m4a_vineyard_vision_summary.csv` dentro del repositorio de Hugging Face
- Resumen visual del modelo: `assets/m4a_vineyard_vision_summary.svg` dentro del repositorio de Hugging Face
- No se han encontrado en la información proporcionada papers, blogs, repositorios adicionales ni demos enlazados por el autor.

# YayaMe13/mars-cxr-v21-479k

## Resumen

Mars-CXR v2.1 479K es un modelo de clasificación multi-etiqueta de radiografías de tórax desarrollado por YayaMe13, con pesos publicados en Hugging Face bajo el identificador `YayaMe13/mars-cxr-v21-479k`. Se presenta como un prototipo de investigación cuya principal propuesta técnica es ejecutar una red neuronal descrita como ecuación en derivadas parciales (PDE) de espinores sobre la esfera S², escrita desde cero en C++17 y CUDA, sin depender de PyTorch en tiempo de inferencia y sin preentrenamiento en ImageNet.

El modelo tiene 479.256 parámetros y una huella de pesos de 468,02 KB en INT8 (1,83 MB en FP32), lo que lo sitúa en el rango de los modelos ultracompactos de tipo TinyML. Se entrenó desde cero sobre 249.500 radiografías frontales públicas (NIH ChestX-ray14, CheXpert y RSNA Pneumonia) y se evalúa frente a CNN preentrenadas en ImageNet y frente a DenseNet-121 de 7,0 millones de parámetros.

Su relevancia actual reside en dos afirmaciones verificables en la documentación del autor: la cuantización INT8 dinámica por fila sin imágenes de calibración (con una caída de AUROC inferior a 0,0005) y una diversidad arquitectónica real frente a CNN convencionales, medida mediante un ensemble cruzado evaluado en la cohorte externa VinDr-CXR (n = 15.000). El repositorio de Hugging Face ocupa 0,0 GB en el momento de la consulta y no registra descargas ni valoraciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal tipo PDE de espinores sobre S² (Ewald + Landau-Lifshitz-Gilbert), implementada en C++17 + CUDA; sin PyTorch |
| Parametros totales | 479.256 |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible (modelo de visión, entrada de imagen) |
| Tipos de cuantizacion | INT8 simétrica dinámica por fila, sin calibración; FP32 |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | no disponible en la información proporcionada (no se especifica safetensors, GGUF ni otro formato) |

## Arquitectura y entrenamiento

La arquitectura se describe como una PDE de espinores nativa sobre S² con dinámica multi-escala de Ewald y Landau-Lifshitz-Gilbert, elevación estereográfica con cota suave (`R_max = 1,8`) y optimización espectral de Marchenko-Pastur bilateral (`MP-2S`). No utiliza pesos preentrenados de ImageNet: el autor denomina al esquema de preentrenamiento «Spinor Masked Image Modeling» con objetivo físico (Stage 0). El conjunto de entrenamiento lo componen 249.500 radiografías frontales de los conjuntos públicos NIH ChestX-ray14, CheXpert y RSNA Pneumonia, todos ellos desidentificados.

La inferencia y el entrenamiento se ejecutan en C++17 con kernels CUDA, lo que permite un despliegue con huella de memoria muy reducida. Se menciona también el uso de mapas de activación de clase (CAM) para interpretabilidad y una cuantización INT8 de 468,02 KB que, según la model card, mantiene las métricas con una variación de AUROC inferior a 0,0005 y sin necesidad de imágenes de calibración. No se documenta el uso de RLHF, DPO ni datos de preferencias humanas.

## Capacidades

- Clasificación multi-etiqueta de radiografías de tórax en las 14 patologías de NIH ChestX-ray14 y en el esquema comparativo de 5 clases de CheXpert (Comp-5), además de opacidad pulmonar de RSNA.
- Detección de nódulo pulmonar (NIH14 Nodule) con AUROC de 0,7322 en FP32 y 0,7314 en INT8.
- Inferencia en un único pase de imagen, con salida de probabilidades calibradas (ECE de 0,0123 en test calibrado).
- Cuantización INT8 dinámica sin calibración, que permite empaquetar los pesos en 468,02 KB.
- Generación de mapas de activación de clase (CAM) para localización visual de las regiones relevantes.
- Ejecución nativa en C++17 + CUDA, sin dependencia de PyTorch en tiempo de inferencia.
- Participación en ensembles de familias cruzadas junto a CNN preentrenadas (evaluado con RTX-Tiny p3_2 de 387K).
- No se documentan capacidades de generación de texto, razonamiento lingüístico, tool calling, agentes, visión general fuera del dominio radiográfico, audio ni modo de razonamiento extendido.

## Casos de uso

- Preselección de estudios en un pipeline de radiología: el modelo clasifica cada radiografía frontal en las 14 etiquetas de NIH14 con AUROC de 0,8011 y puede ordenar la cola de lectura priorizando estudios con opacidad o nódulo. Su tamaño de 468 KB permite ejecutarlo en el propio modalidad de captura o en un nodo de borde junto al PACS.
- Control de calidad de imágenes en el borde: al ser un binario C++ + CUDA sin PyTorch, puede embeberse en el firmware de un detector o estación de adquisición para marcar estudios con hallazgos anómalos antes de enviarlos al servidor.
- Experimentación académica en modelos sin preentrenamiento: permite reproducir comparativas entre redes entrenadas desde cero y CNN preentrenadas en ImageNet sobre el mismo conjunto de datos, útil para estudiar diversidad arquitectónica y aprendizaje sin sesgos de dominio natural.
- Ensemble heterogéneo para mejora de robustez: combinado con una CNN pequeña (por ejemplo, RTX-Tiny p3_2 de 387K), el conjunto de 866K parámetros se evaluó en la cohorte externa VinDr-CXR (n = 15.000) con AUROC de 0,8512 en el modelo individual, lo que sirve para construir sistemas de detección con diversidad de familias y menor coste que un ensemble homogéneo de CNN.
- Investigación en cuantización sin calibración: el esquema INT8 dinámico por fila con caída inferior a 0,0005 sirve de referencia para estudios sobre compresión de modelos médicos en entornos con datos sensibles donde no se pueden usar imágenes de calibración por restricciones de privacidad.
- Docencia y prototipado en TinyML médico: la huella de 468 KB y la implementación en C++ permiten usarlo en cursos y talleres sobre clasificación de imágenes médicas en dispositivos de recursos limitados, sin requerir infraestructura de GPU de gran tamaño.
- Validación de generalización entre hospitales: las métricas zero-shot en VinDr-CXR (0,8512 en consenso ≥ 2/3 y 0,8268 en cualquier etiqueta) permiten usarlo como referencia en estudios de deriva de dominio entre cohortes de distintos países.

## Benchmarks y rendimiento

| Benchmark / metrica | Mars-CXR v2.1 FP32 (479K) | Mars-CXR v2.1 INT8 (468 KB) | RTX-Tiny p3_2 (387K, IN1K) | RTX-Tiny 4x CNN (1,55M, IN1K) | DenseNet-121 "all" (7,0M, XRV) |
|---|---:|---:|---:|---:|---:|
| NIH14 test (n = 25.703, 14 clases), AUROC | 0,8011 | 0,8006 | 0,7978 | 0,8069 | 0,7216* |
| NIH14 Nodule, AUROC | 0,7322 | 0,7314 | 0,7224 | 0,7274 | no disponible |
| CheXpert valid (n = 202, Comp-5), AUROC | 0,8776 | 0,8782 | 0,8761 | 0,8861 | 0,8354* |
| RSNA test Lung Opacity, AUROC | 0,8472 | 0,8472 | 0,8309 | 0,8401 | 0,8337* |
| ECE calibrado en test (15 bins) | 0,0123 | no disponible | 0,0134 | 0,0137 | no disponible |
| VinDr-CXR zero-shot (n = 15.000), Cons ≥ 2/3 | 0,8512 | 0,8508 | 0,8718 | 0,8790 | 0,8323 |
| VinDr-CXR zero-shot (n = 15.000), Any ≥ 1/3 | 0,8268 | 0,8276 | 0,8425 | 0,8535 | 0,8155 |

\* Valores tomados de la tabla publicada en la model card del autor; la cifra de DenseNet-121 "nih" citada en el texto es 0,7543 en VinDr-CXR.

Desglose por patología en VinDr-CXR zero-shot (Mars-CXR v2.1 FP32, Cons ≥ 2/3): NoFind 0,8647; Cardio 0,8854; Effus 0,9642; PTX 0,9025; Consol 0,9538; Atelect 0,6435; Infilt 0,8485; Fibros 0,7727; PlThick 0,8492; Nod/Mass 0,8412.

## Requisitos de hardware

- VRAM estimada: inferior a 1 MB para los pesos en INT8 (468,02 KB) o FP32 (1,83 MB); el consumo dominante será el de los búferes de activación de la imagen de entrada, no disponible en la documentación.
- GPU recomendadas: cualquier GPU NVIDIA con soporte CUDA; el autor no publica una lista de modelos probados. Por el tamaño de los pesos, modelos de gama de entrada como GTX 1650, RTX 3050 o incluso Jetson Nano son suficientes en términos de memoria.
- Cabe en GPU de consumo: sí, con margen amplio, dado que el modelo completo ocupa menos de 2 MB.
- Opciones de despliegue: binario nativo C++17 + CUDA (repositorio `FufuMeye/rtx-tiny-cxr`); no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a este tipo de modelo.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento clave | Licencia | Disponibilidad |
|---|---:|---|---|---|---|
| Mars-CXR v2.1 479K | 479.256 | Radiografía frontal (sin tamaño documentado) | NIH14 AUROC 0,8011; VinDr-CXR 0,8512 | MIT | Hugging Face y GitHub |
| RTX-Tiny p3_2 | 387.145 | Radiografía frontal | NIH14 AUROC 0,7978; VinDr-CXR 0,8718 | no disponible | GitHub `FufuMeye/rtx-tiny-cxr` |
| RTX-Tiny 4x CNN | 1.551.630 | Radiografía frontal | NIH14 AUROC 0,8069; VinDr-CXR 0,8790 | no disponible | GitHub `FufuMeye/rtx-tiny-cxr` |
| DenseNet-121 "all" | 6.966.034 | Radiografía frontal | NIH14 AUROC 0,7216*; VinDr-CXR 0,8323 | no disponible | Configuraciones de referencia de la literatura XRV |

El modelo supera a RTX-Tiny p3_2 en cuatro de las cinco métricas internas (NIH14, CheXpert Comp-5, RSNA Lung Opacity, NIH14 Nodule y ECE calibrado) y supera a DenseNet-121 "all" en VinDr-CXR por 1,89 puntos porcentuales, pero queda por debajo de RTX-Tiny p3_2 y del ensemble 4x CNN en la cohorte externa VinDr-CXR (0,8512 frente a 0,8718 y 0,8790).

## Limitaciones y advertencias

- No es un dispositivo médico certificado: la model card indica explícitamente que no cuenta con aprobación FDA ni marca CE y que no debe usarse para diagnóstico clínico, triaje ni decisiones sobre pacientes.
- Entrenado únicamente con datos públicos desidentificados (NIH ChestX-ray14, CheXpert, RSNA Pneumonia); el rendimiento en cohortes con distribuciones distintas puede degradarse, como muestra la brecha en VinDr-CXR frente a CNN preentrenadas.
- Riesgo de alucinación y de falsos positivos en clasificación multi-etiqueta: el modelo emite probabilidades por patología sin umbral clínico validado, por lo que requiere calibración y umbrales específicos antes de cualquier uso.
- Sesgos conocidos: no se documentan análisis de sesgo por edad, sexo, etnia ni tipo de equipo; el autor no publica subgrupos.
- Limitaciones de dominio: solo radiografía frontal de tórax; no se documenta soporte para otras modalidades, vistas laterales ni texto asociado.
- Restricciones de licencia: MIT permite uso comercial y modificación, pero la advertencia clínica de la model card debe respetarse.
- Estado del repositorio: 0 descargas, 0 valoraciones, tamaño de repositorio de 0,0 GB y actualización del 28 de diciembre de 2026, lo que indica un artefacto recién publicado y sin validación externa independiente.
- No se especifica el formato de pesos ni los procedimientos de carga, por lo que la integración en pipelines estándar (transformers, ONNX, etc.) no está documentada.

## Enlaces

- Hugging Face: https://huggingface.co/YayaMe13/mars-cxr-v21-479k
- GitHub: https://github.com/FufuMeye/rtx-tiny-cxr
- Repositorio de configuración de licencia: https://github.com/FufuMeye/rtx-tiny-cxr/blob/main/pyproject.toml
- Figura de benchmarks: figures/fig5_mars_cxr_v21_benchmarks.png (referenciada en la model card)
- Figura de diversidad arquitectónica: figures/fig6_cross_family_diversity.png (referenciada en la model card)
- Paper, blog y demo: no disponibles en la información proporcionada.

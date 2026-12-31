# Qualzz20/atlas-fiber-2D

## Resumen

atlas-fiber-2D es un modelo de segmentación de imagen desarrollado por Qualzz20 que detecta y traza fibras anchas de papiro sobre imágenes de TC aplanadas en escala de grises. El modelo predice un mapa denso de probabilidad de cinta (ribbon), geometría de línea central, anchura local y evidencia de interrupciones, y dispone de código de trazado asociado que exporta fibras individuales como polilíneas de anchura variable, permitiendo mantener una identidad compartida entre tramos visiblemente separados. Su relevancia radica en el contexto del Vesuvius Challenge, donde la lectura automatizada de papiros carbonizados requiere reconstruir la estructura física de las fibras a partir de tomografías de rayos X.

El modelo es un encoder–decoder residual con 6.881.752 parámetros totales en el repositorio (la model card detalla 6.864.232 parámetros en el encoder–decoder descrito) que opera sobre ventanas de 448 × 448 píxeles y predice ocho canales a la resolución de entrada. Se distribuye bajo licencia MIT y los pesos en formato safetensors, junto con los umbrales de trazado almacenados en el mismo fichero. El pipeline declarado es `image-segmentation`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder–decoder residual (PyTorch); 8 canales de salida a resolución de entrada |
| Parametros totales | 6.881.752 (metadatos del Hub); 6.864.232 según la model card |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje; ventana de entrenamiento de 448 × 448 píxeles) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | MIT (código y pesos) |
| Formato de pesos | safetensors (`model.safetensors`); salidas en TIFF float32, SVG y JSON |

## Arquitectura y entrenamiento

El modelo es un encoder–decoder residual de aproximadamente 6,86 millones de parámetros que toma un plano en escala de grises renderizado y predice ocho canales a la resolución de entrada. Entre las salidas descritas están la probabilidad densa de cinta, la geometría de línea central, la anchura local y la evidencia de interrupciones. Los pesos y los umbrales globales de trazado se almacenan juntos en `model.safetensors`; la validación selecciona los pesos de media móvil y los umbrales.

El entrenamiento parte de inicialización aleatoria con ventanas de 448 × 448 píxeles, 22 muestras por actualización, optimizador AdamW, tasa de aprendizaje máxima de 0.0013 y 14.500 actualizaciones. Toda la supervisión de fibras procede de la tabla de superficies de ATLAS-30K (las anotaciones de fibras se generaron con un modelo privado). La división del dataset es: entrenamiento con 27.597 superficies y 95.359 trazos de fibra; validación con 881 superficies y 2.892 trazos; test con 881 superficies y 3.013 trazos. Los parches con un identificador de grupo común o con cajas delimitadoras 3D cercanas permanecen en la misma partición, y los 36 papiros contribuyen con imágenes de entrenamiento. No se menciona RLHF ni DPO, al no tratarse de un modelo de lenguaje.

## Capacidades

- Segmentación de fibras anchas de papiro sobre imágenes de TC aplanadas en escala de grises (8 y 16 bits, PNG o TIFF).
- Predicción de un mapa denso de probabilidad de cinta (campo float32 en TIFF).
- Estimación de geometría de línea central y anchura local de cada fibra.
- Detección de evidencia de interrupciones en las fibras.
- Exportación de fibras individuales como polilíneas de anchura variable (SVG y JSON), con coordenadas `[x_px, y_px, full_width_px]`.
- Enlazado de tramos separados que comparten identidad de fibra (desactivable con `--max-gap 0`).
- Soporte de coordenadas TIFXYZ mediante `--tifxyz` y `--volume`.
- Modo `--fields` para añadir mapas densos de puntuación y geometría.
- Inferencia en CPU verificada en el ejemplo de release (5 fibras en 7 tramos visibles sobre una imagen de 390 × 340).

## Casos de uso

- Reconstrucción de papiros del Vesuvius Challenge: el modelo traza fibras anchas sobre cortes aplanados de TC y exporta polilíneas que sirven como paso previo para reconstruir la estructura física del papiro antes de tareas de lectura o segmentación de capas.
- Anotación asistida de datasets de TC de papiros: las salidas JSON con identificadores, puntuaciones y tramos permiten generar candidatos de anotación que revisores humanos validan, acelerando la creación de nuevas superficies etiquetadas al estilo de ATLAS-30K.
- Análisis de continuidad de fibras entre interrupciones: el enlazado de tramos (con `--max-gap`) propone vínculos entre fragmentos separados por roturas, útil para estudiar la integridad física de una hoja dañada.
- Control de calidad de escaneos: comparar la densidad y trazado de fibras detectadas entre volúmenes o segmentos permite detectar anomalías de reconstrucción (por ejemplo, zonas con material ausente marcado con píxeles a cero).
- Investigación en morfometría de fibras: la anchura local y la longitud de línea central exportadas permiten medir estadísticas de anchura y curvatura de fibras en colecciones de cortes, con un error absoluto medio de anchura de 0,51 px sobre líneas centrales emparejadas.
- Integración en pipelines de imagen científica: al admitir TIFF/PNG de 8 y 16 bits y coordenadas TIFXYZ con volúmenes zarr, el modelo puede insertarse en flujos existentes de renderizado y aplanado de cortes sin conversiones adicionales.
- Prototipado rápido en CPU: el ejemplo de release funciona en CPU sobre parches de unos cientos de píxeles, lo que permite validar el pipeline completo (descarga de pesos, reconstrucción del parche y trazado) antes de escalar a GPU.

## Benchmarks y rendimiento

Los datos publicados miden la concordancia con las anotaciones de ATLAS-30K sobre las 881 imágenes de test a resolución original (una vista por imagen). No hay verdad de referencia independiente de identidad física de fibra en esta evaluación.

| Medición | Precision | Recall | F1 |
|---|---:|---:|---:|
| Longitud de línea central visible | 94,89% | 98,23% | 96,53% |
| Fibras individuales | 95,41% | 97,91% | 96,64% |
| Enlaces entre interrupciones | 84,95% | 86,81% | 85,87% |

Métricas adicionales: Dice de cinta con umbral 0,5 de **95,80%**; error absoluto medio de anchura sobre líneas centrales emparejadas de **0,51 px**. Criterios de evaluación: las líneas centrales coinciden dentro de 3 px y se ponderan por longitud de arco; el emparejamiento uno a uno de fibras exige al menos la mitad de la longitud visible de cada trazo; los enlaces se puntúan por separado con ambos extremos dentro de 10 px en cualquier orden. El modelo emparejó 2.950 de 3.013 fibras de referencia y 237 de 273 enlaces de referencia.

## Requisitos de hardware

- VRAM estimada: el modelo tiene ~6,88 millones de parámetros; con pesos en punto flotante de 32 bits el peso ronda los 27,5 MB, por lo que la inferencia cabe holgadamente en cualquier GPU de consumo y también en CPU (verificado en el ejemplo de release: 5 fibras en 7 tramos sobre 390 × 340 píxeles).
- GPU recomendadas: no se especifican en la documentación; por tamaño, cualquier GPU consumer (por ejemplo, gamas RTX) es suficiente, y el entrenamiento con ventanas de 448 × 448 y lotes de 22 muestras puede requerir más memoria que la inferencia.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU con unos pocos cientos de MB de VRAM libre; no hay cifras oficiales de VRAM publicadas.
- Opciones de despliegue: PyTorch (script `predict.py` del repositorio), con soporte de CPU y GPU; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de segmentación).
- Latencia y throughput: no disponibles; solo se documenta la inferencia de ejemplo en CPU.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de segmentación o trazado de fibras en papiros con los que contrastar parámetros, contexto o rendimiento.

## Limitaciones y advertencias

- Las fibras muy finas, muy curvas, con grandes cambios de tamaño de píxel, superficies rasgadas o hojas superpuestas pueden degradar la precisión.
- La mayoría de los parches tienen fibras aproximadamente horizontales; el rendimiento en orientaciones muy distintas no está caracterizado.
- El rango de resolución de origen es de aproximadamente 7,9 a 9,6 µm por píxel; fuera de ese rango la precisión puede resentirse.
- Todas las imágenes de test contienen al menos una fibra anotada, por lo que los falsos positivos en superficies vacías no están medidos.
- Los vínculos propuestos entre interrupciones necesitan verificación independiente antes de establecer continuidad física.
- Los identificadores de fibra son locales a una única imagen de entrada.
- Las métricas miden concordancia con anotaciones de ATLAS-30K generadas con un modelo privado; no existe verdad de referencia independiente de identidad física de fibra.
- Los datos de imagen del Vesuvius Challenge (por ejemplo, el recorte de Cass94) conservan la licencia CC BY-NC 4.0, con restricción de uso no comercial de esas imágenes fuente, aunque el código y los pesos son MIT.
- No hay información sobre sesgos ni sobre idiomas (no aplica a un modelo de segmentación).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Qualzz20/atlas-fiber-2D
- Pesos: https://huggingface.co/Qualzz20/atlas-fiber-2D/blob/main/model.safetensors
- Código y entrenamiento: https://github.com/Qualzz/atlas-fiber-2D
- Dataset ATLAS-30K: https://huggingface.co/datasets/Qualzz20/ATLAS-30K
- Tabla de superficies ATLAS-30K: https://huggingface.co/datasets/Qualzz20/ATLAS-30K/tree/b1761069bea4b9aa3fe8f788c8417e5dd18b7fed/surfaces
- Informe de test completo: https://huggingface.co/Qualzz20/atlas-fiber-2D/blob/main/test.json
- Código de evaluación: https://github.com/Qualzz/atlas-fiber-2D/blob/main/atlas_fiber/metrics.py
- Licencia: https://huggingface.co/Qualzz20/atlas-fiber-2D/blob/main/LICENSE
- Imagen de ejemplo Cass94 (resolución completa): https://huggingface.co/Qualzz20/atlas-fiber-2D/resolve/main/cass94-fibers-full.png
- Escaneo de referencia Cass94: https://dl.ash2txt.org/community-uploads/qual/cass94snumero/sandwich-cass94/segments/000167/
- Datos del Vesuvius Challenge: https://scrollprize.org/data
- Licencia CC BY-NC 4.0: https://creativecommons.org/licenses/by-nc/4.0/

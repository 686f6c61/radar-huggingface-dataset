# shadow-cann/hispark-modelzoo-xfeat

## Resumen

XFeat es un modelo ligero de visión por computador para detección y emparejamiento de puntos característicos (keypoints), que produce descriptores locales, un mapa de clasificación de keypoints y un mapa de calor de fiabilidad. Lo publica el repositorio HiSpark modelzoo de HiSilicon (autor del espejo en Hugging Face: `shadow-cann`), orientado a ejecución en NPU de la plataforma Hi3516CV610 con OpenHarmony/Linux.

El modelo resuelve el problema de extracción y correspondencia de características locales con un coste muy bajo: 0,66 M de parámetros y 2,66 GFLOPs para una entrada de 640 x 480. Su relevancia práctica está en que permite ejecutar detección y matching de features en dispositivos de borde con NPU, sin depender de descriptores clásicos como SIFT u ORB ni de redes pesadas tipo SuperPoint.

Se distribuye en formato ONNX (modelo fuente) y en formato `.om` compilado para NPU con cuantización A8W8. La evaluación indicada en la model card es la estimación de homografía sobre el conjunto de datos HPatches.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal ligera de extracción de características locales (detalles de capas no disponibles) |
| Parametros totales | 0,66 M |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de visión; entrada de imagen 640 x 480) |
| Tipos de cuantizacion | A8W8 (modelo compilado `.om`) |
| Idiomas soportados | No aplica (visión por computador); la metadata declara `zh` |
| Licencia | No disponible en el repo; referencia a la licencia del proyecto upstream `verlab/accelerated_features` |
| Formato de pesos | ONNX (`xfeat_sim.onnx`) y modelo compilado `.om` para NPU |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna ni el proceso de entrenamiento. Se describe como un modelo ligero de características locales que, a partir de una imagen de entrada de 640 x 480, genera tres salidas: descriptores locales, mapa de clasificación de keypoints y mapa de calor de fiabilidad. El coste computacional declarado es de 2,66 GFLOPs con 0,66 M de parámetros.

El modelo se distribuye ya compilado para la NPU Hi3516CV610 en cuantización A8W8, y como modelo fuente en ONNX. No se proporciona información sobre el número de tokens, la composición del dataset de entrenamiento, el uso de RLHF/DPO ni innovaciones técnicas concretas más allá de la evaluación de homografía sobre HPatches. El modelo se enmarca en el ecosistema HiSpark modelzoo de HiSilicon para OpenHarmony y Linux.

## Capacidades

- Detección de puntos característicos (keypoints) en imágenes.
- Generación de descriptores locales para emparejamiento entre imágenes.
- Mapa de clasificación de keypoints.
- Mapa de calor de fiabilidad de las detecciones.
- Estimación de homografía evaluable sobre el conjunto HPatches.
- Ejecución en NPU Hi3516CV610 mediante modelo compilado `.om` con cuantización A8W8.
- No se documentan capacidades de generación de texto, razonamiento, código, tool calling, agentes ni multilingüismo.

## Casos de uso

- Emparejamiento de imágenes en dispositivos de borde: el modelo extrae keypoints y descriptores en NPU con 2,66 GFLOPs, adecuado para aplicaciones de visión en tiempo real con recursos limitados.
- Estimación de homografía y registro de imágenes: las salidas de keypoints y descriptores permiten calcular transformaciones entre pares de imágenes, tarea para la que el modelo se evalúa con HPatches.
- Localización y seguimiento visual: el mapa de fiabilidad y los descriptores facilitan el seguimiento de puntos entre fotogramas en cámaras embebidas.
- SLAM y odometría visual ligera: la detección de features con bajo coste computacional encaja en pipelines de estimación de movimiento en dispositivos con NPU.
- Costura y alineación de imágenes (stitching): el emparejamiento de descriptores permite alinear vistas solapadas en aplicaciones de cámara.
- Reconocimiento de objetos basado en correspondencias: los descriptores locales sirven para comparar una imagen de consulta con una base de referencia en escenarios de búsqueda visual.
- Inspección industrial en borde: la detección de puntos y el matching permiten comparar piezas o patrones en cámaras conectadas a plataformas Hi3516CV610.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card únicamente indica que el modelo admite evaluación de estimación de homografía sobre el conjunto HPatches, sin cifras concretas.

## Requisitos de hardware

- Plataforma objetivo: NPU Hi3516CV610 (SoC de HiSilicon), con modelo compilado `.om` en cuantización A8W8.
- El modelo fuente en ONNX puede ejecutarse en CPU/GPU mediante runtimes ONNX, aunque no se documentan requisitos de VRAM.
- Con 0,66 M de parámetros y 2,66 GFLOPs, el modelo es apto para dispositivos de borde y no requiere GPU de datacenter.
- No se especifican GPU recomendadas (A100, H100, RTX 4090) ni si cabe en GPU de consumo; por tamaño, es viable en hardware muy modesto.
- Opciones de despliegue documentadas: runtime de NPU HiSilicon para `.om` y ONNX Runtime para `xfeat_sim.onnx`. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de especificaciones detalladas de alternativas en la información proporcionada, por lo que la comparativa cuantitativa no está disponible.

| Modelo | Parametros | Contexto/entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| XFeat (HiSpark modelzoo) | 0,66 M | Imagen 640 x 480 | No disponible (evaluación HPatches sin cifras) | No disponible (referencia a licencia upstream) | ONNX y `.om` en Hugging Face |
| Alternativas de extracción de features locales | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos ni tasas de error; el riesgo de falsos emparejamientos en texturas repetitivas o condiciones de iluminación adversas no está cuantificado.
- La entrada está fijada en 640 x 480 según los parámetros declarados; no se indica soporte para otras resoluciones.
- El modelo está orientado a la NPU Hi3516CV610 y al sistema Linux/OpenHarmony; el despliegue en otras plataformas requiere usar el ONNX fuente y validar la precisión tras la cuantización A8W8.
- La licencia no está declarada en el repositorio de Hugging Face; se referencia la licencia del proyecto upstream `verlab/accelerated_features`, que debe consultarse antes de uso comercial.
- El repositorio es un espejo del portal de HiSilicon con 0 descargas y 0 likes; no hay evidencia de mantenimiento activo ni de soporte comunitario.
- No se proporcionan métricas de precisión, latencia ni consumo energético en la NPU, lo que impide validar el rendimiento en producción sin pruebas propias.
- La metadata declara el idioma `zh`, pero el modelo es de visión y no procesa texto.

## Enlaces

- Hugging Face: https://huggingface.co/shadow-cann/hispark-modelzoo-xfeat
- Ficha del portal HiSilicon (espejo): https://gitbubble.github.io/hisilicon-developer-portal-mirror/model-detail.html?id=ku59qr0kts00
- Repositorio upstream (HiSpark modelzoo): https://gitcode.com/HiSpark/modelzoo/tree/master/samples/built-in/point/Xfeat/README.md
- Licencia de referencia (verlab/accelerated_features): https://github.com/verlab/accelerated_features/blob/main/LICENSE

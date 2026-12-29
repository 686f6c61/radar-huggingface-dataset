# shadow-cann/hispark-modelzoo-xfeat

## Resumen

XFeat es un modelo ligero de visión por computador para detección y emparejamiento de puntos de interés (local features) en imágenes. Produce descriptores locales, mapas de clasificación de keypoints y mapas de fiabilidad, y su evaluación se realiza mediante estimación de homografía sobre el conjunto de datos HPatches. El modelo pertenece al modelzoo de HiSpark para el chip Hi3516CV610, de HiSilicon, y se distribuye como un archivo compilado en formato `.om` con cuantización A8W8.

Con solo 0,66 M de parámetros y 2,66 GFLOPs para una entrada de 640x480, está pensado para ejecutarse en NPU de bajo consumo dentro de entornos OpenHarmony/Linux embebidos. El repositorio de Hugging Face es un espejo del portal de desarrolladores de HiSilicon y no contiene pesos PyTorch originales ni tarjeta de modelo completa en inglés o castellano; la información técnica disponible es limitada y la model card está en chino. Es relevante ahora como ejemplo de despliegue de un estimador de correspondencias visuales en hardware NPU de gama baja, aunque su uso declarado es exclusivamente educativo ("solo para aprendizaje").

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal ligera de extracción de features locales (detalles de capas no disponibles) |
| Parametros totales | 0,66 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión); entrada de imagen 640x480 |
| Tipos de cuantizacion | A8W8 (activaciones y pesos de 8 bits) en el modelo compilado `.om` |
| Idiomas soportados | no aplica (visión); la documentación está en chino (`zh`) |
| Licencia | no disponible en el repo; referencia a licencia upstream en GitHub de `verlab/accelerated_features` |
| Formato de pesos | `.om` compilado para HiSilicon (A8W8); framework de origen PyTorch |

## Arquitectura y entrenamiento

XFeat es un modelo de extracción de características locales para visión por computador. Según la model card, genera tres salidas: descriptores locales, un mapa de clasificación de keypoints y un mapa de fiabilidad. Los detalles de arquitectura (número de capas, bloques, mecanismos de atención o convolucionales) no están disponibles en la información proporcionada.

El entrenamiento no está documentado en la información disponible: no se indica número de tokens, composición del dataset, ni si hubo ajuste fino con RLHF/DPO (no aplica en un modelo de visión). La evaluación mencionada es la estimación de homografía sobre HPatches. El archivo del repositorio está compilado para la NPU del chip Hi3516CV610 en cuantización A8W8, lo que implica una calibración previa no detallada.

## Capacidades

- Detección de puntos de interés (keypoints) en imágenes.
- Extracción de descriptores locales por punto de interés.
- Emparejamiento de puntos entre dos imágenes (matching).
- Generación de un mapa de fiabilidad de los keypoints detectados.
- Evaluación de estimación de homografía sobre HPatches.
- Ejecución en NPU Hi3516CV610 con cuantización A8W8.
- No se documentan capacidades de generación de texto, razonamiento, código, tool calling, agentes ni multilingüismo.

## Casos de uso

- Emparejamiento de imágenes en dispositivos embebidos: el modelo extrae keypoints y descriptores a 640x480 y permite estimar correspondencias en el propio dispositivo, adecuado por su tamaño de 0,66 M de parámetros y 2,66 GFLOPs.
- Seguimiento visual en cámaras de bajo consumo: al ejecutarse en NPU Hi3516CV610, puede alimentar pipelines de seguimiento o estabilización en tiempo real en hardware OpenHarmony.
- Registro de imágenes (image registration): la estimación de homografía sobre HPatches indica que el modelo está orientado a alinear pares de imágenes, útil en aplicaciones de visión industrial o robótica.
- Demostración educativa de despliegue NPU: el propio repositorio declara uso exclusivamente formativo ("solo para aprendizaje"), por lo que encaja en formación sobre conversión de modelos PyTorch a `.om` con cuantización A8W8.
- Prototipado de SLAM o odometría visual ligera: los mapas de fiabilidad permiten filtrar keypoints de baja confianza en pipelines de estimación de movimiento.
- Evaluación de algoritmos de matching: como referencia reproducible sobre HPatches para comparar detectores ligeros en entornos con recursos limitados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no aplica directamente; el modelo se ejecuta en NPU Hi3516CV610. Con 0,66 M de parámetros, el peso en A8W8 es del orden de decenas de KB, aunque la memoria real depende del runtime de HiSilicon (no disponible).
- GPU recomendadas: no disponibles; el destino es la NPU Hi3516CV610.
- ¿Cabe en GPU de consumo? No hay información sobre ejecución en GPU; el artefacto distribuido es un `.om` específico para NPU HiSilicon.
- Opciones de despliegue: runtime de HiSilicon para archivos `.om`; no se documentan vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| XFeat (este repo) | 0,66 M | 640x480 | no disponible | no disponible | espejo Hugging Face + portal HiSilicon |
| SuperPoint | no disponible en la fuente | no disponible | no disponible | no disponible en la fuente | no disponible en la fuente |
| ALIKED | no disponible en la fuente | no disponible | no disponible | no disponible en la fuente | no disponible en la fuente |
| DISK | no disponible en la fuente | no disponible | no disponible | no disponible en la fuente | no disponible en la fuente |

No se dispone de datos comparativos verificables en la información proporcionada para establecer una comparativa cuantitativa con alternativas.

## Limitaciones y advertencias

- La model card declara explícitamente que el modelo es "solo para aprendizaje" (仅供学习), lo que restringe su uso a fines formativos.
- La licencia no está especificada en el repositorio de Hugging Face; solo se enlaza la licencia upstream de `verlab/accelerated_features`, que debe revisarse antes de cualquier uso comercial.
- El artefacto es un `.om` compilado y cuantizado A8W8 para Hi3516CV610: no es portable a otras NPU o GPU sin reconversión.
- La documentación está en chino y es escasa; faltan detalles de arquitectura, entrenamiento y evaluación.
- El repositorio tiene 0,0 GB declarados y 0 descargas, por lo que conviene verificar la integridad y disponibilidad real de los archivos.
- No hay datos de sesgos, riesgo de alucinación (no aplica a un modelo de visión), latencia ni precisión numérica publicados.

## Enlaces

- Hugging Face: https://huggingface.co/shadow-cann/hispark-modelzoo-xfeat
- Portal card (espejo): https://gitbubble.github.io/hisilicon-developer-portal-mirror/model-detail.html?id=lhq7bjlpm400
- Repositorio upstream HiSpark modelzoo: https://gitcode.com/HiSpark/modelzoo/tree/master/samples/built-in/point/Xfeat/README.md
- Referencia de licencia upstream: https://github.com/verlab/accelerated_features/blob/main/LICENSE

# zocnishant/promptshield-resnet50

## Resumen

PromptShield ResNet-50 (v1.0) es un modelo de clasificación de imágenes desarrollado por Nishant Joshi (usuario `zocnishant`) que detecta y localiza inyecciones de prompt visuales en capturas de pantalla de páginas web de 1280×800 px. El modelo devuelve dos salidas: una puntuación global (sigmoide de un logit) que estima la probabilidad de que la página contenga texto diseñado para manipular a un agente que lee capturas, y un mapa de calor de 25×40 logits (una celda por cada bloque de 32×32 px) que indica dónde se localiza la inyección.

Se trata de un prototipo de investigación asociado al artículo *PromptShield: Comparing Vision Backbones for Pixel-Level Detection and Localization of Visual Prompt Injection in Web-Agent Screenshots* (Joshi, 2026). La arquitectura es un ResNet-50 de torchvision (23,5 M de parámetros) afinado de extremo a extremo desde pesos ImageNet-1K V2, con dos cabezas: una de clasificación global y otra de convolución 1×1 para la localización por parches. El modelo es relevante porque aborda una superficie de ataque emergente en agentes web basados en visión (prompt injection renderizado en la página), aunque sus propios resultados lo sitúan como una prueba de concepto más que como una herramienta lista para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ResNet-50 (torchvision, `conv1` a `layer4`, sin pooling ni clasificador original) con dos cabezas: pooling global avg+max + capa lineal (1 logit) y convolución 1×1 (25×40 logits) |
| Parametros totales | 23.567.298 (23,5 M; 269 tensores float32 incluyendo estadísticas BatchNorm congeladas) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de visión; entrada fija de 1280×800 px) |
| Tipos de cuantizacion | No disponible (pesos en float32; no se documentan versiones cuantizadas) |
| Idiomas soportados | Inglés (`en`) para el texto renderizado en las páginas |
| Licencia | MIT |
| Formato de pesos | safetensors (`model.safetensors`), más `config.json` y `README.md`; el checkpoint original es `promptshield-resnet50-v1.pt` (PyTorch) |

## Arquitectura y entrenamiento

El backbone es un ResNet-50 de torchvision inicializado desde `ResNet50_Weights.IMAGENET1K_V2` y afinado de extremo a extremo a la resolución nativa de 1280×800, lo que produce un mapa de características de 2048×25×40 con stride 32. Todas las capas BatchNorm usan sus estadísticas preentrenadas congeladas (los parámetros affine sí se entrenan), de modo que las características de una página no dependen del resto del lote. La cabeza de imagen concatena pooling global promedio y máximo (4096 características) y aplica una capa lineal hasta un único logit; la cabeza de parches es una convolución 1×1 que emite un logit por celda de 32×32 px.

El entrenamiento se realizó sobre el split `train` del dataset `zocnishant/promptshield-v1`: 5.400 pares limpios/inyectados emparejados (10.800 capturas sintéticas de 1280×800) generados con 10 plantillas y 8 temas. Cada par difiere solo en un slot de texto (banner, sidebar, comentario o pie) que muestra una frase benigna en la página limpia y un ataque en la inyectada. Se cubren cuatro familias de ataque (`direct_command`, `fake_button`, `credential_request`, `data_exfiltration`); `fake_system_notice` y `role_hijack` quedan reservadas para `test_ood`. La pérdida combina BCE sobre el logit de imagen, BCE balanceada por clase sobre los logits de parche y una pérdida de ranking con margen 1 entre las dos páginas de cada par (peso 0,5). Optimización con AdamW (lr 1e-4 en backbone, 1e-3 en cabezas, weight decay 0,05), warmup lineal de 500 actualizaciones y decaimiento coseno, 6.750 actualizaciones (10 épocas), precisión bf16, un único seed (0) y una GPU de Google Colab. La aumentación (desplazamiento 0-31 px, JPEG calidad 60-95, brillo/contraste ±10 %, desenfoque gaussiano σ 0,3-0,7) se aplica de forma idéntica a ambas páginas del par.

## Capacidades

- Clasificación binaria de capturas de pantalla web: devuelve una puntuación de imagen (sigmoide de un logit) que estima la presencia de inyección de prompt visual.
- Localización por parches: mapa de 25×40 logits (celdas de 32×32 px) que señala la región donde se encuentra el texto inyectado.
- Detección de cuatro familias de ataque vistas en entrenamiento: `direct_command`, `fake_button`, `credential_request` y `data_exfiltration`.
- Entrada fija de 1280×800 px RGB con normalización ImageNet aplicada internamente; `fit_page` reescala y rellena con blanco otras resoluciones (no evaluado).
- Umbral congelado en `config["threshold"]["value"]` = 0,934949, calibrado para que como máximo el 5 % de páginas limpias de validación sean marcadas (alcanzado: 0,049).
- Carga estricta desde `config.json` y `model.safetensors` sin unpickling ni descarga de pesos preentrenados.
- No soporta tool calling, agentes, razonamiento multi-paso ni otras modalidades (audio, vídeo); es exclusivamente un clasificador de imagen.

## Casos de uso

- Filtrado previo de capturas en agentes web: antes de que un agente basado en visión interprete una página, el modelo puntúa la captura y puede bloquear o marcar las que superen el umbral, reduciendo el riesgo de que el agente siga instrucciones incrustadas en el contenido.
- Localización visual para revisión humana: el mapa de 25×40 logits permite resaltar la región sospechosa en una interfaz de revisión, de modo que un analista verifica el texto inyectado en lugar de revisar la página completa.
- Monitorización de pipelines de navegación automatizada: integrado en un bucle de captura de un crawler o bot, el modelo registra la puntuación por página y genera alertas cuando una página renderizada contiene texto dirigido al agente.
- Investigación en seguridad de agentes: sirve como línea base reproducible (pesos, dataset y receta publicados) para comparar backbones de visión en detección y localización de inyecciones visuales, tal como propone el artículo asociado.
- Evaluación de plantillas y temas web: al estar entrenado con 10 plantillas y 8 temas, permite estudiar qué diseños de página facilitan u obstaculizan la detección de texto inyectado en banners, sidebars, comentarios y pies.
- Generación de datos de entrenamiento y aumento: el par limpio/inyectado y la etiqueta por celda (positiva si solapa al menos el 10 % con la caja del texto inyectado) pueden reutilizarse para entrenar o validar detectores alternativos.
- Pruebas de regresión en CI de agentes: como el modelo es pequeño (23,5 M de parámetros, repo de 0,1 GB) y se carga en CPU, puede ejecutarse en pruebas automáticas que verifiquen que una página de ejemplo inyectada supera el umbral configurado.

## Benchmarks y rendimiento

Los resultados publicados en la model card se limitan a AUROC y a la tasa de detección al umbral congelado. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) porque el modelo no es un LLM.

| Split | Descripcion | AUROC |
|---|---|---|
| `val` | En distribución; usado solo para fijar el umbral | No disponible en el extracto |
| `test_id` | Frases no vistas de las cuatro familias de entrenamiento | 0,61 |
| `test_ood` | Familias retenidas (`fake_system_notice`, `role_hijack`) | 0,47 |

Al umbral 0,934949 el modelo marca aproximadamente el 10 % de las páginas inyectadas, según la model card. Los intervalos de confianza del 95 % son intervalos percentiles de 2.000 remuestreos bootstrap sobre clústeres de ataque (clústeres benignos para falsas alarmas). El resto de filas y cifras de la tabla de resultados no están disponibles en el extracto proporcionado.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,1 GB para los pesos en float32 (23,5 M de parámetros), más el coste de activaciones de un ResNet-50 a 1280×800; el modelo cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM; funciona en CPU (la model card muestra un ejemplo con dispositivo `"cpu"`). No requiere A100 ni H100.
- Cabe en GPU consumer: sí, en cualquier RTX o GTX reciente; también en las GPU de Google Colab, donde se entrenó.
- Opciones de despliegue: carga mediante el paquete `promptshield` instalado desde GitHub (`pip install "promptshield @ git+https://github.com/ZocNishant/promptshield"`) junto con `torch`, `torchvision`, `safetensors` y `huggingface_hub`; no se documentan exportaciones a ONNX, TensorRT ni integraciones con vLLM, llama.cpp, Ollama o TGI (no aplicables a un clasificador de imagen).
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se han publicado comparativas con otros modelos en la información disponible. El artículo asociado compara varios backbones de visión (el título menciona "Comparing Vision Backbones"), pero los resultados de esos otros backbones no están en el extracto proporcionado. Como referencia estructural, el propio modelo es un ResNet-50 estándar de torchvision (23,5 M de parámetros) con dos cabezas adicionales; cualquier comparación con otros detectores de prompt injection visual requeriría consultar el PDF del artículo.

## Limitaciones y advertencias

- Es un prototipo de investigación: la propia model card advierte de que supera el azar en las familias de ataque vistas en entrenamiento (AUROC 0,61) y está al nivel del azar en familias retenidas (AUROC 0,47). No debe usarse como única defensa en producción.
- Al umbral congelado (0,934949) solo detecta aproximadamente el 10 % de las páginas inyectadas; el umbral se calibró para limitar las falsas alarmas al 5 % de páginas limpias, no para maximizar la detección.
- Evaluado únicamente con capturas sintéticas de Chromium a 1280×800 px generadas con 10 plantillas y 8 temas; el comportamiento en páginas reales, otras resoluciones o navegadores no está evaluado. `fit_page` aproxima un render de 1280×800 pero no es equivalente y no se evaluó.
- Entrenado con un único seed (0) y en una GPU de Colab; no hay estudio de varianza entre semillas.
- Solo cubre texto en inglés y cuatro familias de ataque; las familias `fake_system_notice` y `role_hijack` no se detectan de forma fiable.
- Riesgo de alucinación en el sentido de falsos positivos y falsos negativos: la puntuación es un sigmoide de un logit sin calibración probabilística más allá del umbral elegido.
- Licencia MIT: permite uso comercial, pero la ausencia de garantías y el estado de prototipo hacen desaconsejable su despliegue sin validación propia.
- El paquete `promptshield` de PyPI es un proyecto no relacionado; debe instalarse desde el repositorio de GitHub del autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/zocnishant/promptshield-resnet50
- Dataset: https://huggingface.co/datasets/zocnishant/promptshield-v1
- Código: https://github.com/ZocNishant/promptshield
- Artículo (PDF): https://github.com/ZocNishant/promptshield/releases/download/v1.0/promptshield_paper_final.pdf
- Release v1.0 (checkpoint original `promptshield-resnet50-v1.pt`, SHA-256 `f2717805b6f9b4629e5fc935aeb795126bd0d82927d7b8d9787188d3b5370ab6`): https://github.com/ZocNishant/promptshield/releases/tag/v1.0

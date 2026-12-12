# ruslanmv/autoteach-flare-screens

## Resumen

AutoTeach · Flare screens es un clasificador de imágenes ligero entrenado para identificar el estado de la interfaz de usuario en capturas de pantalla del videojuego libre Flare (RPG de acción de código abierto). A partir de una captura de 160×120 píxeles en RGB, el modelo predice una de seis clases discretas: `walking`, `inventory`, `character`, `powers`, `log` y `game_menu`. Lo desarrolla ruslanmv como parte del proyecto BOT-MMORPG-AI, un marco de automatización de bots para juegos de rol multijugador masivo.

El modelo se basa en una red MobileNetV3 adaptada a la entrada de baja resolución y seis clases de salida, y se distribuye como un bundle de pesos PyTorch dentro del pipeline AutoTeach, que entrena clasificadores a partir de capturas etiquetadas de forma automática por un script que abre cada panel del juego. El repositorio de Hugging Face no contiene los pesos en el momento de redactar esta ficha (tamaño de 0,0 GB), por lo que la descarga directa no está disponible.

Su relevancia es acotada y experimental: demuestra de extremo a extremo el funcionamiento del pipeline AutoTeach (captura, etiquetado, entrenamiento, evaluación y empaquetado), y sirve como ejemplo didáctico de visión por computador aplicada a la automatización de interfaces de juego en entornos de un solo jugador y sin conexión. No es un modelo de lenguaje ni un modelo de propósito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MobileNetV3 (red neuronal convolucional para clasificación de imágenes) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, entrada de 160×120 RGB) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no procesa texto) |
| Licencia | CC-BY-SA 3.0 |
| Formato de pesos | PyTorch (`torch.load` con `weights_only=True`, hash SHA-256 verificado) |

## Arquitectura y entrenamiento

El modelo es una MobileNetV3 configurada para recibir imágenes RGB de 160×120 píxeles y producir seis logits correspondientes a las clases de pantalla de Flare. MobileNetV3 es una CNN eficiente basada en bloques invertidos con conexiones residuales y módulos de atención (SE), diseñada para inferencia de bajo coste en hardware modesto. El autor no detalla la variante exacta (Small o Large) ni el número de parámetros.

El entrenamiento se realizó con el pipeline Premium AutoTeach de BOT-MMORPG-AI sobre 240 capturas de pantalla de Flare 1.14 (campaña Empyrean) jugadas en modo offline en una máquina de pruebas. Las etiquetas se generaron de forma determinista mediante un script que abría cada panel del juego, lo que garantiza su corrección. La evaluación se hizo sobre dos sesiones de juego completas reservadas (48 capturas), con una puerta de validación que exigía superar la línea base de adivinación aleatoria antes de aceptar el modelo. No se documentan detalles sobre aumento de datos, hiperparámetros, función de pérdida ni número de épocas.

## Capacidades

- Clasificación de capturas de pantalla de Flare en seis estados de interfaz: `walking`, `inventory`, `character`, `powers`, `log` y `game_menu`.
- Entrada de imagen RGB de 160×120 píxeles con preprocesamiento definido en `student_manifest.json`.
- Inferencia local mediante la CLI del plugin `ai_training` de BOT-MMORPG-AI.
- Carga segura de pesos con `torch.load(weights_only=True)` y verificación de hash SHA-256.
- No soporta tool calling, agentes, razonamiento multi-paso, texto, audio ni otras modalidades.
- No tiene capacidades multilingües: no procesa lenguaje natural.

## Casos de uso

- Automatización de bots en Flare de un solo jugador: el clasificador permite al bot saber en qué panel se encuentra antes de decidir la siguiente acción (abrir inventario, consultar poderes, etc.).
- Detección de estado de la interfaz en pipelines de grabación: procesar una secuencia de capturas para segmentar sesiones de juego por pantalla activa y generar métricas de uso.
- Ejemplo didáctico de AutoTeach: reproducir el flujo completo de captura, etiquetado automático, entrenamiento y evaluación con una puerta de calidad, útil para aprender a construir clasificadores de imágenes con datos autoetiquetados.
- Base para extender a otros juegos: el mismo pipeline puede reentrenarse con capturas de otros títulos cambiando el manifiesto de clases, sirviendo este modelo como referencia de estructura del bundle.
- Investigación sobre visión por computador en entornos de baja resolución: permite estudiar el rendimiento de MobileNetV3 con entradas de 160×120 y clases visualmente muy distintas.
- Telemetría de accesibilidad: detectar automáticamente qué pantalla está abierta para adaptar ayudas visuales o lectores de pantalla en el juego.
- Pruebas de regresión de interfaz: comparar la clasificación de capturas antes y después de actualizar el juego para detectar cambios en los paneles.

## Benchmarks y rendimiento

| Prueba | Aciertos |
|---|---|
| Capturas no vistas previamente (48) | 48 / 48 |
| Línea base de adivinación | 8 / 48 |

El autor advierte que las pantallas son visualmente muy distintas entre sí, por lo que la prueba es fácil y solo demuestra que el pipeline AutoTeach funciona de extremo a extremo. No se han publicado resultados en benchmarks estándar (ImageNet, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible con precisión; por el tamaño de MobileNetV3 y la entrada de 160×120, la inferencia cabe holgadamente en cualquier GPU consumer con 2 GB o más, e incluso en CPU.
- GPU recomendadas: cualquier GPU moderna (RTX 3060, RTX 4090, A100, H100) es sobredimensionada para este modelo; una CPU es suficiente para inferencia por lotes pequeños.
- Cabe en GPU consumer: sí, en todas las GPU consumer actuales y en la mayoría de iGPU.
- Opciones de despliegue: PyTorch nativo mediante la CLI de BOT-MMORPG-AI; exportación a TorchScript u ONNX no documentada.
- Latencia y throughput: no disponibles; por la arquitectura y resolución, se espera latencia de milisegundos por imagen en CPU y sub-milisegundo en GPU.

## Comparativa con modelos similares

| Modelo | Tarea | Entrada | Clases | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AutoTeach · Flare screens | Clasificación de pantallas de Flare | 160×120 RGB | 6 | CC-BY-SA 3.0 | Pesos no presentes en el repo (0,0 GB) |
| MobileNetV3 (ImageNet) | Clasificación general de imágenes | 224×224 RGB | 1000 | Apache 2.0 (referencia) | Público en torchvision |
| ResNet-18 (ImageNet) | Clasificación general de imágenes | 224×224 RGB | 1000 | BSD-3 (referencia) | Público en torchvision |

No se dispone de comparativas directas con otros clasificadores específicos de juegos en la información proporcionada.

## Limitaciones y advertencias

- El repositorio no contiene los pesos en el momento de la ficha (tamaño 0,0 GB), por lo que no es posible descargar ni ejecutar el modelo tal cual.
- El modelo solo reconoce seis pantallas concretas de Flare 1.14; cambios en la interfaz del juego pueden degradar la clasificación.
- Entrenado con 240 capturas de una única máquina y resolución; probablemente sensible a cambios de resolución, escalado o temas visuales.
- La prueba de evaluación es fácil según el propio autor; el 48/48 no debe interpretarse como rendimiento robusto en condiciones diversas.
- Uso restringido a investigación y aprendizaje en Flare, en modo un jugador y offline; el autor prohíbe explícitamente su uso en juegos en línea.
- Licencia CC-BY-SA 3.0: permite uso comercial con atribución y compartir bajo la misma licencia; no se incluyen archivos del juego.
- No se documentan sesgos, pero al derivar del arte de Flare hereda sus características visuales.
- Riesgo de falsos positivos en pantallas ambiguas o transiciones; no hay umbral de confianza documentado.

## Enlaces

- Hugging Face: https://huggingface.co/ruslanmv/autoteach-flare-screens
- Repositorio BOT-MMORPG-AI: https://github.com/ruslanmv/BOT-MMORPG-AI
- Sitio oficial de Flare: https://flarerpg.org/

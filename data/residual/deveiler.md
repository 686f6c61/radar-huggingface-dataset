# Residual/DeVeiler

## Resumen

DeVeiler es un modelo de restauración de imagen (image-to-image) desarrollado por el autor Residual, asociado al artículo "Learning Latent Transmission and Glare Maps for Lens Veiling Glare Removal" presentado en CVPR 2026. Su propósito es eliminar el velo o deslumbramiento óptico (veiling glare) que se produce en imágenes capturadas a través de lentes, un fenómeno que degrada el contraste y la fidelidad cromática en fotografía y sistemas de visión por computador.

El repositorio incluye dos componentes: DeVeiler, la red de restauración que recibe una imagen RGB y devuelve la imagen limpia sin necesidad de mapas externos ni pesos de difusión; y VeilGen, un pipeline de síntesis de datos basado en Stable Diffusion 2.1 con ControlNet y modulación FiLM que genera pares de mapas de transmisión y deslumbramiento. Se distribuyen cuatro presets según el sistema óptico (SL, lente simple; MRL, lente híbrida metasuperficie-refractiva) y el dominio (screen, captura de pantalla; realworld, fotografía en condiciones reales).

El modelo es relevante porque aborda un problema de degradación óptica poco tratado en la literatura de restauración de imagen, con una aproximación que aprende representaciones latentes de transmisión y glare en lugar de depender de correcciones heurísticas. La licencia Apache 2.0 facilita su uso comercial e integración en pipelines de procesado de imagen.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de restauración image-to-image (detalles no disponibles); VeilGen basado en Stable Diffusion 2.1 + ControlNet + modulación FiLM |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de imagen) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (modelo de imagen) |
| Licencia | Apache 2.0 |
| Formato de pesos | .pth (PyTorch); VeilGen incluye pesos de ControlNet, LOTGMP y FiLM |

## Arquitectura y entrenamiento

DeVeiler es una red de restauración de imagen que opera sobre entradas RGB y utiliza un diccionario `params` incluido en el checkpoint. No requiere mapas externos ni pesos de difusión en inferencia, lo que simplifica el despliegue. El artículo asociado (arXiv:2511.17353) describe el aprendizaje de mapas latentes de transmisión y deslumbramiento para guiar la eliminación del veiling glare.

VeilGen es un componente de síntesis de datos que combina Stable Diffusion 2.1 (resolución 512) con ControlNet, LOTGMP y modulación FiLM, junto con bancos de 50 pares de mapas de transmisión y glare. El entrenamiento se realizó sobre el dataset Residual/VeilingGlareData, con particiones de test de 42 imágenes SL y 25 MRL en dominio screen, y 51 SL y 11 MRL en dominio realworld. Los pesos liberados son únicamente para inferencia y no incluyen estado del optimizador ni checkpoints de entrenamiento DDN. No se dispone de información sobre el número de tokens, composición del dataset ni uso de RLHF/DPO (no aplica en modelos de imagen).

## Capacidades

- Eliminación de veiling glare en imágenes RGB mediante restauración image-to-image.
- Funcionamiento sin mapas externos ni pesos de difusión adicionales en la fase de restauración.
- Cuatro presets especializados: SL-screen, SL-realworld, MRL-screen y MRL-realworld, adaptados al sistema óptico y al dominio de captura.
- Síntesis de datos de entrenamiento mediante VeilGen, que genera pares de mapas de transmisión y glare.
- Integración con Stable Diffusion 2.1 (512) para el componente de síntesis.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües (es un modelo de imagen).

## Casos de uso

- Restauración de fotografías en condiciones de contraluz o con lentes de bajo coste: DeVeiler elimina el velo óptico que reduce el contraste, mejorando la calidad de imágenes capturadas con lentes simples (preset SL-realworld).
- Procesado de capturas de pantalla en sistemas de visión: el preset SL-screen corrige el glare introducido en capturas de pantalla, útil en pipelines de OCR o análisis de interfaz.
- Visión por computador en sistemas con lentes híbridas metasuperficie-refractivas: el preset MRL permite restaurar imágenes de sistemas ópticos compactos empleados en dispositivos de realidad aumentada o cámaras miniaturizadas.
- Generación de datos sintéticos para entrenamiento: VeilGen sintetiza pares de imágenes con y sin glare, permitiendo aumentar datasets de restauración sin capturas reales costosas.
- Preprocesado en pipelines de fotografía computacional: integración de DeVeiler como paso previo a tareas de detección, segmentación o reconocimiento, donde el glare degrada la precisión.
- Evaluación reproducible de métodos de restauración: el split de test liberado (42 SL + 25 MRL screen, 51 SL + 11 MRL realworld) permite comparar resultados de forma estandarizada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card remite a las métricas del artículo original (CVPR 2026) para los experimentos publicados, pero no se incluyen cifras en la información proporcionada.

## Requisitos de hardware

- Tamaño del repositorio: 6,6 GB, que incluye los checkpoints de DeVeiler y los directorios de VeilGen.
- VRAM estimada para inferencia de DeVeiler: no disponible de forma explícita; al ser una red de restauración image-to-image sin difusión, el requisito es inferior al de modelos generativos, pero no se especifica.
- Para VeilGen se requiere además Stable Diffusion 2.1 (512) y sus pesos, lo que incrementa los requisitos de VRAM (no cuantificados en la información).
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no confirmada en la información; el tamaño del repo (6,6 GB) sugiere que puede ejecutarse en GPUs con al menos 8-12 GB de VRAM, pero es una estimación no verificada.
- Opciones de despliegue: el repositorio de código (github.com/XiaolongQian/DeVeiler) proporciona scripts de instalación; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a modelos de imagen).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. No obstante, por categoría (restauración de imagen y eliminación de degradaciones ópticas), podría compararse con modelos de deblurring o dehazing, pero no se incluyen datos de parámetros, contexto ni rendimiento de alternativas en la información disponible.

## Limitaciones y advertencias

- Los pesos liberados son solo para inferencia; no incluyen estado del optimizador ni checkpoints de entrenamiento DDN, por lo que no permiten reproducir el entrenamiento completo.
- El banco de 50 pares de mapas de VeilGen soporta generación, pero el banco exacto usado en el lote histórico de experimentos SL-screen no está confirmado.
- VeilGen requiere obtener Stable Diffusion 2.1 (512) por separado bajo sus propios términos, lo que añade una dependencia externa y posibles restricciones adicionales.
- Las métricas del artículo se refieren a los experimentos originales y pueden no coincidir exactamente con los resultados de los pesos liberados.
- No hay información sobre sesgos, riesgo de alucinación (no aplica en el mismo sentido que en modelos de lenguaje) ni limitaciones de idioma.
- La licencia Apache 2.0 permite uso comercial, pero debe verificarse el cumplimiento de los términos de Stable Diffusion 2.1 para el componente de síntesis.
- El modelo está especializado en veiling glare; su rendimiento en otras degradaciones ópticas no está documentado.

## Enlaces

- Hugging Face: https://huggingface.co/Residual/DeVeiler
- Artículo (arXiv): https://arxiv.org/abs/2511.17353
- Repositorio de código: https://github.com/XiaolongQian/DeVeiler
- Dataset: https://huggingface.co/datasets/Residual/VeilingGlareData
- Pesos DeVeiler SL-screen: https://huggingface.co/Residual/DeVeiler/resolve/main/DeVeiler/SL-screen.pth
- Pesos DeVeiler SL-realworld: https://huggingface.co/Residual/DeVeiler/resolve/main/DeVeiler/SL-realworld.pth
- Pesos DeVeiler MRL-screen: https://huggingface.co/Residual/DeVeiler/resolve/main/DeVeiler/MRL-screen.pth
- Pesos DeVeiler MRL-realworld: https://huggingface.co/Residual/DeVeiler/resolve/main/DeVeiler/MRL-realworld.pth
- Directorio VeilGen SL-screen: https://huggingface.co/Residual/DeVeiler/tree/main/VeilGen/SL-screen
- Directorio VeilGen SL-realworld: https://huggingface.co/Residual/DeVeiler/tree/main/VeilGen/SL-realworld
- Directorio VeilGen MRL-screen: https://huggingface.co/Residual/DeVeiler/tree/main/VeilGen/MRL-screen
- Directorio VeilGen MRL-realworld: https://huggingface.co/Residual/DeVeiler/tree/main/VeilGen/MRL-realworld

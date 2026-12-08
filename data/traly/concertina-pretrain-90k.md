# Traly/concertina-pretrain-90k

## Resumen

Concertina es un modelo visión-lenguaje-acción (VLA) difusor orientado a robótica de manipulación, desarrollado por el equipo de Traly (Chengcheng Wang, Wei He, Wenhao Li, Hongguang Li, Kai Han, Jianyuan Guo y Chang Xu). El checkpoint publicado en Hugging Face, `Traly/concertina-pretrain-90k`, es el resultado de las dos etapas de preentrenamiento (90.000 actualizaciones en total) descritas en el artículo arXiv 2611.07513, y sirve como punto de partida para los ajustes finos en CALVIN y LIBERO.

El modelo parte del backbone `fudan-generative-ai/Bard-VL-B4-Mask-4B-Instruct` y lo convierte en una política de LeRobot de tipo `concertina`, es decir, un directorio autocontenido con `config.json`, pesos en bf16 (`model.safetensors`, 4.447.963.669 parámetros) y los pre/post-procesadores guardados. La idea central del trabajo es unificar manipulación y cognición en un único modelo de difusión visión-lenguaje, de modo que el mismo backbone que razona sobre imágenes y texto emite acciones motoras.

Es relevante porque propone una arquitectura VLA basada en difusión que integra el backbone VLM de 4B con un cabezal de acciones, entrenado sobre 39 datasets de robótica (DROID, AgiBot World, RoboMIND) con todos los parámetros descongelados. El checkpoint publicado permite reproducir los fine-tunes del artículo y reutilizar el preentrenamiento como base para nuevas tareas de manipulación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language-action (VLA) de difusion sobre backbone VLM Bard-VL-B4-Mask-4B-Instruct; politica LeRobot de tipo `concertina` |
| Parametros totales | 4.447.963.669 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (bf16); directorio LeRobot con `config.json`, `model.safetensors`, pre/post-procesadores y `backbone/` |

## Arquitectura y entrenamiento

Concertina es un modelo de difusión visión-lenguaje que combina un backbone VLM (Bard-VL-B4-Mask-4B-Instruct, ~4B parámetros) con un mecanismo de generación de acciones por difusión, empaquetado como política de LeRobot. El checkpoint publicado es el padre de las configuraciones de ajuste fino `configs/train/calvin.yaml` y `configs/train/libero.yaml`, que se cargan mediante `policy.pretrained_path`.

El entrenamiento consta de dos etapas: una primera de 60.000 pasos (checkpoint no publicado) y una segunda de 30.000 actualizaciones adicionales con 1.536 muestras por paso (8 GPUs, batch size 192), sumando los 90.000 updates del checkpoint. Se usaron 39 datasets de preentrenamiento robótico, entre ellos DROID, AgiBot World y RoboMIND, que no se han publicado. Ningún parámetro quedó congelado: todos los pesos se entrenaron. La configuración exacta está en `configs/train/pretrain_90k.yaml` del repositorio de código.

## Capacidades

- Generación de acciones motoras para manipulación robótica a partir de observaciones visuales e instrucciones en lenguaje natural.
- Razonamiento visión-lenguaje heredado del backbone Bard-VL-B4-Mask-4B-Instruct.
- Política de difusión para modelar distribuciones multimodales de acciones.
- Integración nativa con LeRobot (`lerobot` como librería, `pipeline_tag: robotics`).
- Punto de partida para ajuste fino en CALVIN y LIBERO.
- Soporte de tool calling, agentes multi-paso, audio o thinking mode: no disponible en la información proporcionada.

## Casos de uso

- Ajuste fino en LIBERO: usar el checkpoint como `policy.pretrained_path` en `configs/train/libero.yaml` para entrenar tareas de manipulación de largo horizonte sobre el benchmark LIBERO, aprovechando el preentrenamiento sobre 39 datasets.
- Ajuste fino en CALVIN: análogamente, partir de este checkpoint con `configs/train/calvin.yaml` para el benchmark CALVIN de instrucciones continuas.
- Preentrenamiento base para nuevos dominios robóticos: reutilizar los 4.4B parámetros ya entrenados y continuar el entrenamiento con datasets propios, dado que todos los pesos están descongelados.
- Investigación en VLA de difusión: comparar el enfoque de difusión de Concertina frente a políticas autorregresivas o de regresión directa sobre el mismo backbone.
- Evaluación de generalización: medir la transferencia del preentrenamiento multi-dataset (DROID, AgiBot World, RoboMIND) a entornos no vistos.
- Reproducción de resultados del artículo: el checkpoint permite reproducir los fine-tunes publicados en arXiv 2611.07513 sin reentrenar desde el backbone.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 4.447.963.669 parámetros en bf16, los pesos ocupan aproximadamente 8,9 GB; el uso real de VRAM depende del tamaño de las observaciones visuales y del proceso de difusión, no disponible en la información proporcionada.
- GPU recomendadas: el entrenamiento usó 8 GPUs con batch size 192 (modelo de GPU no especificado); para inferencia se requiere al menos una GPU con 16 GB o más.
- Cabe en GPU de consumo: previsiblemente sí en tarjetas con 16-24 GB (RTX 4090, RTX 3090) en bf16, aunque no se confirma en la información disponible.
- Opciones de despliegue: LeRobot (`lerobot`), con el comando `concertina-train` para entrenamiento distribuido con `torchrun`. Soporte de vLLM, llama.cpp, Ollama o TGI: no disponible.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No disponible: la información proporcionada no incluye datos de rendimiento ni especificaciones de modelos comparables de la misma categoría.

## Limitaciones y advertencias

- Los datasets de preentrenamiento (DROID, AgiBot World, RoboMIND y los 39 en total) no se han publicado, lo que dificulta la reproducibilidad completa del entrenamiento.
- El checkpoint de la etapa 1 (60.000 pasos) no está liberado; solo se publica el de 90.000 pasos.
- No se han publicado benchmarks en la información disponible, por lo que no hay evidencia cuantitativa de rendimiento.
- El modelo está diseñado para robótica de manipulación; su uso fuera de ese dominio no está documentado.
- Idiomas soportados no disponibles; el backbone es un VLM, pero no se especifica cobertura lingüística.
- Licencia MIT: permite uso comercial, pero conviene verificar las licencias del backbone base y de los datasets utilizados.
- Riesgo de alucinación y sesgos: no documentado en la información disponible; al ser un modelo de acciones, el riesgo principal es la ejecución de acciones incorrectas en entornos reales.

## Enlaces

- Hugging Face: https://huggingface.co/Traly/concertina-pretrain-90k
- Página del proyecto: https://concertina.traly.org/
- arXiv: https://arxiv.org/abs/2611.07513
- GitHub: https://github.com/lose4578/Concertina
- Colección en Hugging Face: https://huggingface.co/collections/Traly/concertina
- Modelo base: https://huggingface.co/fudan-generative-ai/Bard-VL-B4-Mask-4B-Instruct

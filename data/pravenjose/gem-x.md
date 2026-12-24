# PravenJose/GEM-X

## Resumen

GEM-X (Generalist Model for Human Motion) es un modelo de estimación de pose corporal 3D humana a partir de vídeo monocámara desarrollado por NVIDIA. Reconstruye el movimiento completo del cuerpo, incluidas las manos, en secuencias de vídeo sin restricciones con cámaras dinámicas, generando pose 3D por fotograma y trayectorias globales de movimiento en espacio de mundo en formato SOMA (Unifying Parametric Human Body Models).

El modelo produce poses de 77 articulaciones mediante el modelo corporal paramétrico SOMA, recuperando tanto la cinemática corporal local como las trayectorias globales de movimiento a partir de vídeo monocámara. La red temporal de Motion cuenta con 46,8 millones de parámetros (44,2 millones entrenables) y consume condiciones preparadas por un codificador de Body Pose congelado, en lugar de píxeles RGB directamente.

Es relevante porque NVIDIA distribuye los pesos y el modelo SOMA bajo licencias permisivas, lo que lo habilita para uso comercial en captura de movimiento, animación de personajes, humanos digitales y análisis biomecánico. El repositorio ocupa 10,5 GB e incluye pesos de Body Pose para entradas de imagen; las manos se cubren con el checkpoint separado EgoHand-v1.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer temporal de 12 capas, hidden size 512, 8 cabezas de atención |
| Parametros totales | 46,8 M en la red temporal de Motion (46.762.136), de los cuales 44,2 M son entrenables (44.202.136); excluye el extractor de Body Pose, el modelo de Hand Pose y los detectores |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | ONNX disponible para detección de personas opcional; no se detallan cuantizaciones del modelo temporal |
| Idiomas soportados | No disponible (modelo de visión, no de texto) |
| Licencia | NVIDIA Open Model License Agreement para el modelo; Apache License 2.0 para el código fuente |
| Formato de pesos | No disponible de forma explícita; el repositorio usa la librería `gem` y ONNX Runtime para detección opcional; tamaño del repo 10,5 GB |

## Arquitectura y entrenamiento

GEM-X se compone de un Transformer temporal de 12 capas con hidden size de 512 y 8 cabezas de atención, que procesa condiciones preparadas por un codificador de Body Pose congelado (entradas de imagen) más observaciones 2D de 77 articulaciones, condiciones de movimiento de cámara y tiempo por fotograma. La red temporal de Motion no consume píxeles RGB directamente: recibe bounding boxes de persona `(T, 4)` en coordenadas `xyxy`, matrices intrínsecas de cámara `(T, 3, 3)` por fotograma y características de query del Body Pose congelado. La condición CLIFF de tres valores por fotograma se deriva de la bounding box y las intrínsecas.

El cómputo acumulado de entrenamiento es de 1,9×10^19 FLOP, con una estimación de 58 kWh de energía y emisiones. La salida son parámetros corporales 3D por fotograma en formato SOMA en espacio de mundo, incluyendo trayectorias globales. El pipeline de vídeo RGB detecta y sigue a una persona, extrae observaciones 2D de 77 articulaciones y características de query de Body Pose congeladas. No se detalla composición del dataset, número de tokens de entrenamiento ni uso de RLHF/DPO en la información disponible.

## Capacidades

- Reconstrucción de pose corporal 3D de 77 articulaciones por fotograma en formato SOMA.
- Estimación de movimiento global en espacio de mundo con cámaras dinámicas.
- Reconstrucción de manos mediante el checkpoint separado EgoHand-v1.
- Procesamiento de vídeo monocámara RGB de cualquier resolución `(T, H, W, 3)`.
- Aceptación de bounding boxes de persona y matrices intrínsecas de cámara por fotograma.
- Estimación automática de calibración de cámara cuando no se suministra.
- Detección de personas opcional mediante ONNX Runtime.
- Inferencia temporal sobre secuencias, no solo fotograma aislado (Body Pose para imagen y Motion temporal).

## Casos de uso

- Captura de movimiento desde vídeo: recuperación de pose 3D y trayectorias globales en entornos no restringidos con cámaras en movimiento, útil para reconstruir movimiento corporal completo sin estudio.
- Animación de personajes: generación de animaciones corporales realistas a partir de grabaciones reales para videojuegos y cine, usando la salida SOMA por fotograma.
- Humanos digitales: conducción directa de rigs de avatar compatibles con SOMA a partir de la entrada de vídeo.
- Análisis biomecánico: estudio del movimiento humano en deporte, rehabilitación y medicina con poses de 77 articulaciones y trayectorias globales.
- Investigación en visión por computador: evaluación de métodos de estimación de pose 3D monocámara con cámaras dinámicas y reconstrucción temporal.
- Creación de contenido 3D: generación de datos de movimiento para pipelines de contenido interactivo y previsualización con avatares.
- Integración en sistemas de seguimiento: combinación con EgoHand-v1 para reconstrucción conjunta de cuerpo y manos en aplicaciones de manipulación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Entrenado y optimizado para GPU NVIDIA con microarquitectura Ampere o superior; usa PyTorch para extracción de Body Pose e inferencia temporal de Motion y ONNX Runtime para detección opcional.
- Tamaño del repositorio: 10,5 GB; el presupuesto de VRAM depende del checkpoint completo, del codificador de Body Pose congelado, del modelo EgoHand-v1 y del detector, no solo de los 46,8 M parámetros temporales.
- Compatibilidad declarada con Linux, Windows y macOS.
- Opciones de despliegue: PyTorch y ONNX Runtime; no se detallan vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo de lenguaje.
- Latencia y throughput estimados: no disponibles.
- No se especifica si cabe en GPU de consumo; la compatibilidad con Ampere incluye gamas consumer, pero no hay cifras de VRAM verificadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GEM-X (NVIDIA) | 46,8 M temporales | No disponible | Sin benchmarks publicados | NVIDIA Open Model License | Hugging Face y GitHub NVlabs |
| EgoHand-v1 (NVIDIA) | No disponible | No disponible | Sin datos | No disponible | Hugging Face nvidia/EgoHand-v1 |
| Otros estimadores de pose 3D (p. ej., SMPL-based) | No disponible | No disponible | No disponible | Variable | No disponible |

## Limitaciones y advertencias

- Modelo especializado en visión y movimiento; no es un modelo de lenguaje ni genera texto, por lo que no aplican benchmarks de MMLU, HumanEval o GSM8K.
- No se han publicado resultados de benchmarks en la información disponible, lo que impide verificar su precisión frente a alternativas.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: aplica como riesgo de reconstrucción errónea de pose en oclusiones, cámaras dinámicas o vídeo de baja calidad, pero no se detallan métricas ni umbrales.
- Limitaciones de idioma no aplican; la entrada es vídeo, bounding boxes e intrínsecas de cámara.
- Restricciones de licencia: el uso del modelo se rige por NVIDIA Open Model License Agreement, con condiciones específicas; el código fuente usa Apache 2.0. Verificar términos antes de uso comercial.
- La model card indica que el repositorio distribuye pesos de Body Pose para imagen y que Hand Pose requiere el checkpoint EgoHand-v1 distribuido por separado.
- Requiere integración y validación adicional específica del caso de uso antes de producción, según la propia model card.
- La salida está acoplada al formato SOMA; otros rigs o modelos corporales pueden requerir conversión.

## Enlaces

- Hugging Face: https://huggingface.co/PravenJose/GEM-X
- Modelo oficial NVIDIA: https://huggingface.co/nvidia/GEM-X
- GitHub NVlabs: https://github.com/NVlabs/GEM-X
- Paper: https://arxiv.org/abs/2505.01425
- EgoHand-v1: https://huggingface.co/nvidia/EgoHand-v1
- Licencia NVIDIA Open Model: https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-open-model-license/
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0

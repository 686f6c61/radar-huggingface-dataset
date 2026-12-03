# nvidia/Alpamayo2-Super

## Resumen

Alpamayo 2 Super es un modelo fundacional de 34B parámetros desarrollado por NVIDIA para tareas de desarrollo de vehículos autónomos (AV). Combina un backbone VLM (vision-language model) de 32B parámetros con un experto de difusión de 2.3B parámetros que actúa como decodificador de acciones, dando lugar a una arquitectura Vision-Language-Action (VLA). El modelo deriva del Cosmos 3 Super Reasoner de NVIDIA y se distribuye como parte de la plataforma abierta Alpamayo.

El modelo resuelve la necesidad de unificar percepción, razonamiento y planificación de movimiento en un único modelo, sustituyendo pipelines fragmentados por una arquitectura end-to-end. Genera trazas de trayectoria de 64 waypoints que cubren de 0.1 a 6.4 segundos a intervalos de 0.1 segundos, además de texto en forma de razonamiento Chain-of-Causation, meta-acciones, respuestas a preguntas visuales y coordenadas de grounding 2D.

Es relevante ahora porque NVIDIA lo publica bajo licencia OpenMDW-1.1 con pesos abiertos (safetensors) y código Apache 2.0, lo que permite a equipos de investigación y desarrollo de AV hacer fine-tuning e integrarlo en sus propios sistemas, algo poco habitual en modelos de esta escala orientados a conducción autónoma. La versión Edge de 2B parámetros complementa esta variante Super para despliegue en vehículo.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer Vision-Language-Action (VLA): backbone VLM + decodificador de acciones por difusión |
| Parámetros totales | 35.813.934.322 (~34B; backbone 32B + action expert 2.3B) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | en (inglés) |
| Licencia | OpenMDW-1.1 (pesos); código Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

Alpamayo 2 Super es un transformer con arquitectura VLA compuesta por dos bloques: un backbone vision-language de 32B parámetros basado en Cosmos 3 Super Reasoner y un experto de acciones de 2.3B parámetros con decodificación por difusión. El modelo acepta como entrada imágenes y vídeo multi-cámara (RGB), texto y un historial de egomoción expresado como traslación 3D `(x, y, z)` y rotación 9D (matriz 3x3) a lo largo de múltiples pasos temporales. Los perfiles validados usan seis cámaras y cuatro frames históricos sincronizados por cámara, con identificadores de cámara distintos según la tarea (VQA frente a trayectoria, meta-acciones, auto-labeling y grounding). El procesador empaquetado realiza el redimensionado y la normalización de imagen, sin una resolución cruda pública fija.

El entrenamiento combina imagen, texto, vídeo y acciones. La model card declara más de mil millones de imágenes, menos de mil millones de tokens de texto y entre 10.000 y un millón de horas de vídeo, con recogida automática por sensores y etiquetado híbrido (automático y manual). El dataset principal es PhysicalAI-Autonomous-Vehicles junto con su variante NuRec, y se mencionan aproximadamente 115.000 horas de datos multi-cámara. No se detalla en la información disponible si hubo RLHF, DPO ni el número exacto de tokens de entrenamiento del backbone.

## Capacidades

- Generación de trayectorias de conducción: salida de 64 waypoints de 0.1 a 6.4 segundos a 0.1 s de intervalo, con posiciones XYZ en marco ego y matrices de rotación 3x3.
- Razonamiento Chain-of-Causation: trazas de texto que explican la causalidad de la decisión de conducción.
- Meta-acciones: generación de acciones estructuradas de alto nivel para el vehículo.
- Visual question answering (VQA) sobre escenas multi-cámara.
- Grounding 2D: localización de objetos o regiones en imagen mediante coordenadas.
- Auto-labeling: etiquetado automático estructurado de datos de conducción.
- Procesamiento multi-cámara y multi-timestamp con historial de egomoción.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible explícitamente en la información proporcionada.
- Capacidades multilingües: limitadas al inglés según los metadatos del modelo.
- Capacidades especiales: decodificador de acciones por difusión; no se documentan visión general fuera del dominio AV ni audio.

## Casos de uso

- Planificación de movimiento end-to-end en la nube: el modelo genera trayectorias de 6.4 segundos con orientación completa, aptas para integrarse en el bucle de planificación de un stack de conducción autónoma y comparar contra planificadores clásicos.
- Predicción de trayectorias para validación offline: usar los 64 waypoints como referencia en simulaciones y re-simulaciones de escenarios, aprovechando el historial de egomoción y las seis cámaras.
- Auto-labeling de datasets de conducción: generar etiquetas estructuradas sobre clips multi-cámara para acelerar la anotación de nuevos datos y reducir el coste del etiquetado manual.
- Grounding 2D para percepción: localizar objetos relevantes (peatones, vehículos, señalización) en imágenes de cámara para tareas de anotación y verificación de percepción.
- VQA sobre escenas de tráfico: responder preguntas en lenguaje natural sobre lo que ocurre en una escena multi-cámara, útil para auditoría de decisiones y análisis de incidentes.
- Razonamiento Chain-of-Causation para interpretabilidad: obtener explicaciones textuales de por qué el modelo propone una trayectoria, lo que facilita la revisión por parte de ingenieros de seguridad y la documentación regulatoria.
- Fine-tuning específico de flota: al liberarse pesos en safetensors y código Apache 2.0, los equipos pueden adaptar el modelo a su propio dominio (ciudad, país, tipo de vehículo) sin depender de destilación desde cero.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con ~35.8B parámetros en safetensors (71.6 GB de repo), la inferencia en precisión completa requiere del orden de 70 GB o más, sin contar activaciones ni el procesador de visión.
- GPU validadas: NVIDIA H100 80GB HBM3 (única arquitectura probada según la model card); otras arquitecturas no han sido validadas.
- Cabe en GPU de consumo: no disponible; el tamaño del modelo y la validación exclusiva en H100 sugieren que no es viable en GPUs de consumo sin cuantización, y no se documentan recetas de cuantización.
- Opciones de despliegue: PyTorch (>= 2.8), Hugging Face Transformers (>= 4.57.1) y DeepSpeed (>= 0.17.4). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Sistema operativo: Linux.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Alpamayo 2 Super | ~34B (32B VLM + 2.3B difusión) | no disponible | VLA para AV (percepción, planificación, VQA, labeling) | OpenMDW-1.1 | Pesos abiertos en HF |
| Alpamayo 2 Edge | 2B | no disponible | VLA compacto para despliegue en vehículo | no disponible en la información | HF (nvidia/Alpamayo2-Edge) |
| Cosmos 3 Super | no disponible | no disponible | Modelo base del que deriva Alpamayo 2 Super | no disponible en la información | HF (nvidia/Cosmos3-Super) |

No se dispone de datos de benchmarks ni de especificaciones completas de los modelos comparables en la información proporcionada, por lo que no es posible una comparación cuantitativa de rendimiento.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la información disponible; al entrenarse con datos de sensores de flotas concretas, puede heredar sesgos de geografía, condiciones meteorológicas y composición del tráfico de esos datos.
- Riesgo de alucinación: presente en las salidas de texto (razonamiento Chain-of-Causation, VQA, meta-acciones); las trayectorias generadas deben validarse antes de cualquier uso en bucle cerrado.
- Limitaciones de contexto e idioma: el modelo está etiquetado solo en inglés y no se publica la longitud de contexto; las entradas requieren timestamps asociados y un esquema de cámaras concreto.
- Restricciones de licencia: los pesos usan OpenMDW-1.1, que conviene revisar para uso comercial; el código es Apache 2.0. No se detallan restricciones adicionales en la información disponible.
- Validación limitada: solo se ha probado en H100 80GB HBM3; otras GPUs no están validadas.
- Uso en producción: NVIDIA advierte explícitamente de que la integración requiere pruebas específicas del caso de uso siguiendo la metodología V-model, con validación a nivel de unidad y de sistema antes del despliegue.
- Dominio restringido: es un modelo para desarrollo de AV; no se documentan capacidades generales fuera de ese ámbito.

## Enlaces

- Hugging Face: https://huggingface.co/nvidia/Alpamayo2-Super
- Código: https://github.com/NVlabs/alpamayo2
- Plataforma Alpamayo: https://www.nvidia.com/en-us/solutions/autonomous-vehicles/alpamayo/
- Modelo Edge: https://huggingface.co/nvidia/Alpamayo2-Edge
- Modelo base: https://huggingface.co/nvidia/Cosmos3-Super
- Licencia OpenMDW-1.1: https://openmdw.ai/license/1-1/
- Dataset PhysicalAI-Autonomous-Vehicles: https://huggingface.co/datasets/nvidia/PhysicalAI-Autonomous-Vehicles
- Dataset PhysicalAI-Autonomous-Vehicles-NuRec: https://huggingface.co/datasets/nvidia/PhysicalAI-Autonomous-Vehicles-NuRec

# ReNothingg/drone-studio

## Resumen

Drone Studio es una colección de modelos de detección de objetos basados en la familia YOLO (YOLO26 y YOLOv8), desarrollada por el usuario ReNothingg y publicada en Hugging Face bajo el identificador `ReNothingg/drone-studio`. El paquete incluye varias variantes entrenadas para detectar drones aéreos (UAV) y vehículos terrestres no tripulados en imágenes RGB diurnas, vídeo nocturno e imágenes infrarrojas, con especial énfasis en la detección de objetos pequeños y en la reducción de falsos positivos frente a aves.

La variante principal, denominada «Сокал-2» (Sokal-2), se basa en YOLO26m y es una red de dos clases (dron aéreo y vehículo terrestre no tripulado) entrenada con una mezcla de datasets públicos como DUT Anti-UAV, Anti-UAV300, FRED y Seraphim. Según la model card, alcanza un mAP50 medio del 91,47 % en tres pruebas RGB (DUT clean, Halmstad y Anti-UAV300) y un 90,14 % en infrarrojo sobre Anti-UAV300.

El repositorio, de 0,3 GB, agrupa tanto modelos de producción como candidatos y variantes experimentales, lo que lo convierte en un recurso práctico para evaluar distintas relaciones entre precisión, tamaño y latencia en tareas de vigilancia aérea y anti-UAV.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | YOLO (YOLO26m en la variante principal; también YOLO26n, YOLO26s y YOLOv8s/n en otras variantes) |
| Parámetros totales | No disponible (no se especifican cifras por variante) |
| Parámetros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No aplica (modelo de visión, detección por imagen) |
| Tipos de cuantización | No disponible (se menciona exportación a CoreML; no se detallan cuantizaciones) |
| Idiomas soportados | Ruso (etiqueta `ru` del repositorio; relevante para documentación y nombres de clases) |
| Licencia | AGPL-3.0 |
| Formato de pesos | PyTorch (`best.pt`), CoreML (según etiquetas) |

## Arquitectura y entrenamiento

Las variantes del paquete son detectores de objetos de una etapa basados en la familia YOLO de Ultralytics. La variante principal, «Сокал-2», emplea YOLO26m con entrada de 576 px y está diseñada para detectar dos clases: drones aéreos y vehículos terrestres no tripulados. Otras variantes usan YOLO26n (Drozd), YOLO26s y YOLO26s-P2 (con capa adicional para objetos pequeños), YOLOv8s (Yastreb) y YOLOv8n (Sokal, primera versión). Algunas variantes se entrenaron o ajustaron con entradas de 960 px (Berkut) o con imágenes de simulador (Yastreb Studio).

El entrenamiento combina datasets públicos de detección de drones: `ReNothingg/Drones`, `aegean-ai/dut-anti-uav`, `VoyageWang/antiuav`, `GabrieleMagrini/FRED` y `lgrzybowski/seraphim-drone-detection-dataset`. La model card indica que se incluyeron fotogramas RGB diurnos y nocturnos, vídeo infrarrojo y ejemplos con aves para reducir falsos positivos. No se detallan el número de tokens, épocas, funciones de pérdida ni si se aplicó algún tipo de ajuste fino con refuerzo (RLHF/DPO), por lo que esos datos se consideran no disponibles.

## Capacidades

- Detección de objetos en imágenes RGB diurnas y nocturnas.
- Detección en vídeo infrarrojo (térmico).
- Detección de dos clases: drones aéreos (UAV) y vehículos terrestres no tripulados.
- Detección de objetos pequeños, con variantes específicas como YOLO26s-P2 y «Specialist v5».
- Discriminación frente a aves, gracias a la inclusión de ejemplos de aves en el entrenamiento.
- Exportación a CoreML para despliegue en dispositivos Apple (según etiquetas del repositorio).
- No se documentan capacidades de generación de texto, razonamiento, tool calling, agentes ni multilingüismo más allá de la etiqueta `ru`.

## Casos de uso

- Vigilancia perimetral anti-UAV: el modelo puede procesar flujos de vídeo de cámaras fijas y detectar drones entrantes en tiempo real; la variante Drozd (YOLO26n, 13,03 ms/cuadro en Apple M5) es adecuada para despliegue en dispositivos con recursos limitados.
- Monitorización nocturna con cámaras térmicas: «Сокал-2» alcanza un 90,14 % de mAP50 en infrarrojo sobre Anti-UAV300, lo que lo hace apto para vigilancia nocturna en infraestructuras críticas.
- Protección de infraestructuras aeroportuarias: la detección de objetos pequeños y la discriminación frente a aves reducen falsas alarmas en entornos con fauna.
- Seguimiento de vehículos terrestres no tripulados: la clase terrestre (87,11 % de mAP50 en una validación de 53 cuadros) permite aplicaciones en logística o inspección de terrenos.
- Integración en sistemas de defensa o seguridad: el paquete incluye variantes de producción (`production/best.pt`, `production/specialist.pt`) listas para pipelines de detección en tiempo real.
- Evaluación comparativa de modelos YOLO: el repositorio agrupa múltiples variantes con métricas de latencia y mAP50, útil para seleccionar el compromiso precisión/velocidad en un proyecto concreto.
- Despliegue en dispositivos Apple: la exportación a CoreML permite ejecutar la inferencia en macOS/iOS con aceleración por Neural Engine.

## Benchmarks y rendimiento

Los datos disponibles provienen de la model card y se refieren a la prueba Halmstad RGB (1340 cuadros con anotación de clase aérea). La latencia es la mediana de 90 mediciones en Apple M5 (mps).

| Modelo | Descripción | Entrada (px) | mAP50 | ms/cuadro |
|---|---|---:|---:|---:|
| Сокал-2 | YOLO26m, modelo principal RGB e IR | 576 | 83,31 % | 46,07 |
| Дрозд | YOLO26n ligera de dos clases | 640 | 86,14 % | 13,03 |
| YOLO26s | YOLO26 de tamaño intermedio | 640 | 82,30 % | 28,47 |
| YOLO26s-P2 | YOLO26s con capa adicional para objetos pequeños | 640 | 81,53 % | 36,34 |
| Ястреб | YOLOv8s base para drones aéreos | 640 | 84,10 % | 21,17 |
| Беркут | Ястреб ajustado con cuadros de 960 px | 960 | 78,53 % | 42,13 |
| Ястреб Studio | Ястреб ajustado con cuadros de simulador | 640 | 83,00 % | 26,18 |
| Сокал | Primera versión basada en YOLOv8n | 640 | 83,55 % | 12,23 |
| Student v7 | Versión para observación con fondos complejos | 640 | 83,45 % | 12,24 |
| Specialist v5 | Detector separado de drones pequeños | 640 | 79,46 % | 15,07 |

Además, la model card indica un mAP50 medio del 91,47 % para «Сокал-2» en tres pruebas RGB (DUT clean, Halmstad y Anti-UAV300) y un 90,14 % en infrarrojo sobre Anti-UAV300. No se han publicado resultados de benchmarks adicionales (por ejemplo, MMLU, HumanEval o GSM8K, que no aplican a un detector de objetos) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; por el tamaño del repositorio (0,3 GB) y el uso de modelos YOLO de tamaño n/s/m, la inferencia cabe holgadamente en GPU de consumo.
- GPU recomendadas: no se especifican; la model card reporta latencias en Apple M5 (mps). Por el tipo de modelo, caben en RTX 3060, RTX 4090, A100 o H100 sin problema.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU con al menos 4 GB de VRAM para las variantes n/s; no se detallan requisitos exactos.
- Opciones de despliegue: Ultralytics (PyTorch), CoreML (según etiquetas); no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a detectores YOLO.
- Latencia y throughput estimados: según la tabla, entre 12,23 ms/cuadro (Сокал, YOLOv8n) y 46,07 ms/cuadro (Сокал-2, YOLO26m) en Apple M5; no se reportan throughput en GPU.

## Comparativa con modelos similares

| Modelo | Arquitectura | Entrada (px) | mAP50 (Halmstad) | Licencia | Disponibilidad |
|---|---|---:|---:|---|---|
| Сокал-2 (Drone Studio) | YOLO26m | 576 | 83,31 % | AGPL-3.0 | Hugging Face |
| Дрозд (Drone Studio) | YOLO26n | 640 | 86,14 % | AGPL-3.0 | Hugging Face |
| Ястреб (Drone Studio) | YOLOv8s | 640 | 84,10 % | AGPL-3.0 | Hugging Face |
| Сокал (Drone Studio) | YOLOv8n | 640 | 83,55 % | AGPL-3.0 | Hugging Face |

No se dispone de datos de modelos externos comparables en la información proporcionada; la comparativa se limita a las variantes del propio paquete.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos; el entrenamiento con datasets públicos puede reflejar sesgos de dominio (condiciones de iluminación, tipos de dron, fondos).
- Riesgo de alucinación: no aplica en el sentido de generación de texto, pero sí existe riesgo de falsos positivos en detección (por ejemplo, confundir aves con drones), mitigado parcialmente con ejemplos de aves en el entrenamiento.
- Limitaciones de contexto o idioma: no aplica contexto textual; la etiqueta de idioma es `ru`, pero el modelo es visual y no procesa lenguaje.
- Restricciones de licencia: AGPL-3.0 impone obligaciones de copyleft; el uso comercial en productos propietarios puede requerir revisión legal, ya que la AGPL exige liberar el código fuente de las obras derivadas y de los servicios en red que la utilicen.
- Caveats para producción: las métricas de la clase terrestre provienen de una validación pequeña (53 cuadros), por lo que su generalización es incierta; las latencias se midieron solo en Apple M5 y no en GPU; no se detallan cuantizaciones ni requisitos exactos de VRAM.

## Enlaces

- Hugging Face: https://huggingface.co/ReNothingg/drone-studio
- Pesos de Сокал-2: https://huggingface.co/ReNothingg/drone-studio/resolve/main/sokal2/best.pt
- Pesos de Дрозд: https://huggingface.co/ReNothingg/drone-studio/resolve/main/drozd/best.pt
- Pesos de YOLO26s: https://huggingface.co/ReNothingg/drone-studio/resolve/main/candidates/yolo26s/best.pt
- Pesos de YOLO26s-P2: https://huggingface.co/ReNothingg/drone-studio/resolve/main/candidates/yolo26s-p2/best.pt
- Pesos de Ястреб: https://huggingface.co/ReNothingg/drone-studio/resolve/main/production/best.pt
- Pesos de Беркут: https://huggingface.co/ReNothingg/drone-studio/resolve/main/berkut/best.pt
- Pesos de Ястреб Studio: https://huggingface.co/ReNothingg/drone-studio/resolve/main/studio/best.pt
- Pesos de Сокал: https://huggingface.co/ReNothingg/drone-studio/resolve/main/observation/primary.pt
- Pesos de Student v7: https://huggingface.co/ReNothingg/drone-studio/resolve/main/observation/student.pt
- Pesos de Specialist v5: https://huggingface.co/ReNothingg/drone-studio/resolve/main/production/specialist.pt

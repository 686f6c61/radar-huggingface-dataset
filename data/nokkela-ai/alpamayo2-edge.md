# nokkela-ai/Alpamayo2-Edge

## Resumen

Alpamayo 2 Edge es un modelo de visión-lenguaje-acción (VLA) de 2.651 millones de parámetros desarrollado por NVIDIA dentro de su plataforma abierta Alpamayo para vehículos autónomos. El modelo combina un backbone de lenguaje visual (VLM) basado en Nemotron —el mismo de Cosmos 3 Edge— con un decodificador de acciones de tipo difusión, y está diseñado para generar trayectorias de conducción condicionadas por navegación junto con explicaciones causales en texto. Su propuesta central es el razonamiento adaptativo: el modelo decide cuándo razonar y produce una cadena de causalidad (Chain-of-Causation) que justifica cada maniobra.

El modelo resuelve un problema concreto en el despliegue de conducción autónoma: la necesidad de un planificador compacto que quepa en plataformas de a bordo y que, además, sea interpretable. Con 2,45B de parámetros en el backbone (1,96B de lenguaje, 0,41B de codificador visual SigLIP2 y 0,08B de proyector) más 0,2B en el experto de acciones, NVIDIA lo posiciona para ejecución eficiente en NVIDIA DRIVE AGX Thor, lo que lo sitúa en la categoría de modelos edge para robótica y automoción.

Esta ficha cubre la copia independiente publicada por nokkela-ai en Hugging Face, un fork del modelo original de NVIDIA con licencia OpenMDW-1.1. Es relevante ahora porque representa uno de los primeros VLA de razonamiento publicados con pesos abiertos y orientados explícitamente a la planificación en vehículo, un nicho hasta hace poco dominado por modelos propietarios de mayor tamaño.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer VLA: backbone VLM (Nemotron) + decodificador de acciones basado en difusión |
| Parámetros totales | 2.651.163.378 (2,45B backbone + 0,2B experto de acciones) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (pesos publicados en BF16) |
| Idiomas soportados | inglés (en) |
| Licencia | OpenMDW-1.1 (pesos); código Apache 2.0 |
| Formato de pesos | safetensors (BF16) |

## Arquitectura y entrenamiento

La arquitectura es un transformer VLA compuesto por dos módulos. El backbone es un VLM de la familia Nemotron heredado de Cosmos 3 Edge, con 1,96B de parámetros de lenguaje, un codificador visual SigLIP2 de 0,41B y un proyector de 0,08B que alinea ambos espacios. Sobre él se acopla un experto de acciones de 0,2B parámetros que predice, paso a paso, aceleración y curvatura; estas se integran mediante un modelo de bicicleta (unicycle model) en un espacio de acción curso-rumbo para producir trayectorias de 64 waypoints entre 0,1 y 6,4 segundos a intervalos de 0,1 segundos, con posiciones XYZ en el marco del ego y matrices de rotación 3x3.

La entrada combina seis cámaras con un esquema temporal asimétrico: cinco fotogramas para las cámaras frontal amplia y frontal tele (IDs 1 y 6) en −2, −1, −0,5, −0,1 y 0 segundos, y tres fotogramas para las cámaras cruzada izquierda, cruzada derecha, trasera izquierda y trasera derecha (IDs 0, 2, 3 y 5) en −1, −0,1 y 0 segundos. A ello se suma una instrucción de navegación en texto y 20 poses históricas del ego a pasos fijos de 0,1 segundos entre −1,9 y 0 segundos. El prompt de conducción termina con un bloque de etiquetas think vacío y el modelo escribe su razonamiento justo después; la plantilla de chat debe aplicarse con `enable_thinking=False` porque por defecto activa el modo de pensamiento.

Los datasets declarados son nvidia/PhysicalAI-Autonomous-Vehicles y nvidia/PhysicalAI-Autonomous-Vehicles-NuRec. La model card no detalla el número de tokens de entrenamiento, la composición exacta del dataset ni si hubo RLHF o DPO, por lo que esos datos deben considerarse no disponibles.

## Capacidades

- Generación de trayectorias de conducción: 64 waypoints a 0,1 s con posiciones XYZ y matrices de rotación 3x3 en el marco del ego.
- Razonamiento causal en texto: cadena de causalidad que explica cada maniobra planificada.
- Razonamiento adaptativo: el modelo decide cuándo razonar en función de la escena.
- Respuesta a preguntas visuales de formato libre sobre la escena de conducción.
- Condicionamiento por instrucción de navegación en lenguaje natural.
- Integración de historial de egomoción (20 poses a 0,1 s) para estimar dinámica del vehículo.
- Entrada multi-cámara sincronizada con marcas temporales relativas codificadas en el prompt.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible explícitamente.
- Capacidades multilingües: limitadas al inglés.
- Capacidades de audio: no disponibles.

## Casos de uso

- Planificación en vehículo en tiempo real: el modelo genera trayectorias de 6,4 s de horizonte con un backbone de 2,45B, lo que permite ejecución en NVIDIA DRIVE AGX Thor y encaja en bucles de control a bordo donde el presupuesto de cómputo es limitado.
- Auditoría e interpretabilidad de decisiones: la cadena de causalidad en texto permite a los equipos de seguridad revisar por qué el planificador eligió una maniobra, algo útil en procesos de validación y certificación funcional.
- Fine-tuning para flotas específicas: al ser un modelo compacto con pesos abiertos, un equipo puede ajustarlo con datos propios de una región o tipo de vehículo sin necesidad de infraestructura de entrenamiento masiva.
- Asistencia a la conducción con explicación al conductor: el modelo puede responder preguntas de formato libre sobre la escena ("¿por qué frenamos?") usando las mismas seis cámaras, lo que habilita interfaces de copiloto explicables.
- Generación de datos sintéticos de conducción: las trayectorias y explicaciones pueden emplearse para etiquetar o aumentar datasets de planificación en pipelines de entrenamiento posteriores.
- Investigación en VLA para robótica: la combinación de VLM con decodificador de difusión es reutilizable en otros dominios de acción continua (manipulación, navegación de robots móviles) mediante fine-tuning.
- Prototipado rápido en simulación: al integrarse con PyTorch 2.8 y Transformers 5.17, permite montar un bucle cerrado en simuladores antes de pasar a hardware de a bordo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en BF16, los 2,65B parámetros ocupan aproximadamente 5,3 GB de pesos; con overhead de activaciones y caché de atención para seis cámaras y 22 fotogramas, se recomienda un mínimo de 12-16 GB de VRAM.
- GPU recomendadas: NVIDIA DRIVE AGX Thor (plataforma objetivo declarada), A100 y H100 para entrenamiento y evaluación; RTX 4090 para desarrollo.
- Cabe en GPU de consumo: sí, en RTX 4090 (24 GB) y previsiblemente en RTX 4080 (16 GB) en BF16; en GPUs de 8 GB requeriría cuantización, cuyos formatos no están documentados.
- Opciones de despliegue: PyTorch 2.8.0 con torchvision 0.23.0 y Hugging Face Transformers 5.17.0; atención mediante PyTorch SDPA por defecto, con FlashAttention 2.8.3 opcional.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Alpamayo 2 Edge (nokkela-ai) | 2,65B | no disponible | VLA conducción | OpenMDW-1.1 | Hugging Face |
| NVIDIA Alpamayo 2 Edge (original) | 2,65B | no disponible | VLA conducción | OpenMDW-1.1 | Hugging Face |
| NVIDIA Cosmos 3 Edge | no disponible | no disponible | VLM base | no disponible | Hugging Face |

No se dispone de datos de benchmarks que permitan comparar el rendimiento de estos modelos entre sí.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la model card; al entrenarse con datasets de conducción de NVIDIA, puede heredar sesgos de distribución geográfica y de condiciones de iluminación y meteorología presentes en esos datos.
- Riesgo de alucinación: la cadena de causalidad es texto generado y puede no reflejar fielmente el proceso real de planificación; no debe tratarse como una explicación certificada.
- Limitaciones de idioma: solo inglés, lo que restringe su uso en mercados no anglófonos sin fine-tuning.
- Limitaciones de contexto: la longitud de contexto no está publicada; el esquema de entrada fija 22 fotogramas y 20 poses, lo que acota la ventana temporal efectiva.
- Restricciones de licencia: OpenMDW-1.1 para pesos y Apache 2.0 para código; conviene revisar los términos de OpenMDW-1.1 antes de un uso comercial en producción.
- Dependencia de hardware NVIDIA: el modelo está optimizado para GPUs NVIDIA y CUDA, lo que limita su despliegue en otras plataformas.
- Modo de pensamiento: la plantilla de chat activa el razonamiento por defecto; en producción debe aplicarse con `enable_thinking=False` para evitar comportamiento no deseado.
- Este repositorio es un fork independiente de nokkela-ai, no el oficial de NVIDIA; para producción conviene referenciar el repositorio original.

## Enlaces

- [Modelo en Hugging Face (fork de nokkela-ai)](https://huggingface.co/nokkela-ai/Alpamayo2-Edge)
- [Modelo original de NVIDIA](https://huggingface.co/nvidia/Alpamayo2-Edge)
- [Código en GitHub (NVlabs)](https://github.com/NVlabs/alpamayo2-edge)
- [Plataforma Alpamayo de NVIDIA](https://www.nvidia.com/en-us/solutions/autonomous-vehicles/alpamayo/)
- [Licencia OpenMDW-1.1](https://openmdw.ai/license/1-1/)
- [Dataset PhysicalAI-Autonomous-Vehicles](https://huggingface.co/datasets/nvidia/PhysicalAI-Autonomous-Vehicles)
- [Dataset PhysicalAI-Autonomous-Vehicles-NuRec](https://huggingface.co/datasets/nvidia/PhysicalAI-Autonomous-Vehicles-NuRec)

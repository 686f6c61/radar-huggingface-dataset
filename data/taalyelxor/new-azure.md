# taalyelxor/new-azure

## Resumen

New Azure es un conjunto de checkpoints de fine-tuning del modelo OpenVLA-OFT para control robótico en simulación, concretamente sobre el entorno FR3 (Franka Research 3). Lo publica el usuario taalyelxor en Hugging Face y parte del checkpoint combinado LIBERO OFT en el paso 300000. No se trata de un modelo de lenguaje generalista, sino de un artefacto de investigación orientado a políticas visomotoras que combinan un backbone VLM con cabezas de acción (OFT heads) y un adaptador LoRA.

El repositorio contiene ocho versiones de checkpoint (pasos 302500 a 320000), cada una con pesos, cabezas OFT, adaptador LoRA, configuración de cámara y entrenamiento, y un manifiesto de ejecución. El entrenamiento emplea una cámara cenital medida que replica la alimentación real corregida y una cámara de muñeca desplazada hacia fuera, lo que sugiere un esfuerzo por reducir la brecha sim-a-real.

Es relevante ahora para investigadores en manipulación robótica que quieran reproducir o comparar políticas OpenVLA-OFT con configuraciones de cámara específicas. El tamaño del repositorio (126,6 GB) refleja que acumula múltiples checkpoints completos, no un único modelo. La licencia heredada es Llama 2 Community License.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | OpenVLA-OFT (VLM con cabezas de acción y adaptador LoRA) |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Llama 2 Community License |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura subyacente es OpenVLA-OFT, un modelo viso-lenguaje-acción que parte de un VLM y añade cabezas de acción específicas (OFT heads) junto con un adaptador LoRA para el ajuste fino. El punto de partida es el checkpoint combinado LIBERO OFT en el paso 300000, sobre el que se continúa el entrenamiento en el entorno de simulación FR3. Se emplean dos cámaras: una cenital "medida" que replica la alimentación real corregida y una cámara de muñeca con desplazamiento hacia fuera.

El autor indica que los checkpoints se suben a medida que avanza el entrenamiento, con versiones cada 2500 pasos entre 302500 y 320000. Cada versión incluye pesos, cabezas OFT, adaptador LoRA, configuración de cámara y entrenamiento, y manifiesto de ejecución, verificados contra el commit inmutable de subida. No se especifican el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO; tampoco se detallan innovaciones técnicas adicionales más allá del uso de LoRA y las cabezas OFT.

## Capacidades

- Control robótico visomotor en simulación sobre el entorno FR3 (Franka Research 3).
- Generación de acciones a partir de observaciones visuales de dos cámaras (cenital y de muñeca).
- Fine-tuning específico para una configuración de cámara concreta, lo que permite evaluar el efecto de la calibración de cámara.
- Checkpoints intermedios para analizar la evolución del entrenamiento paso a paso.
- Integración con el ecosistema OpenVLA-OFT (cabezas de acción y adaptador LoRA).
- No se documentan capacidades de texto general, tool calling, agentes ni multilingüismo.

## Casos de uso

- Investigación en manipulación robótica: usar los checkpoints para reproducir experimentos de OpenVLA-OFT en FR3 y comparar configuraciones de cámara. Es adecuado porque el autor incluye configuración y manifiesto de ejecución.
- Análisis de curvas de entrenamiento: los ocho checkpoints (302500 a 320000) permiten estudiar la evolución del rendimiento y la estabilidad del fine-tuning a lo largo del tiempo.
- Estudio de sim-a-real: la cámara cenital "medida" que replica la alimentación real corregida sirve para evaluar la transferencia entre simulación y hardware.
- Comparación de políticas: el autor menciona una política real (`fr3_real_bowl_oft/20261005T130437Z-real-bowl--310000`) inicializada desde el paso 305000, útil para contrastar resultados de simulación frente a hardware.
- Desarrollo de pipelines de evaluación: los manifiestos y configuraciones permiten automatizar la evaluación de cada checkpoint en el entorno FR3.
- Reproducibilidad de experimentos: la verificación contra el commit inmutable de subida facilita la replicación exacta de los resultados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (depende del tamaño del backbone VLM y de las cabezas OFT; el repositorio completo ocupa 126,6 GB por acumular ocho checkpoints).
- GPU recomendadas: no disponible en la información proporcionada.
- ¿Cabe en GPU de consumo? no disponible.
- Opciones de despliegue: no disponible; el ecosistema OpenVLA-OFT suele requerir entornos de simulación robótica, pero no se detalla en la model card.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Arquitectura | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| New Azure (taalyelxor) | OpenVLA-OFT + LoRA | no disponible | Llama 2 | Público en HF |
| OpenVLA-OFT (base) | OpenVLA-OFT | no disponible | no disponible | no disponible en la información |
| Otros fine-tunes de OpenVLA | OpenVLA / variantes | no disponible | variable | no disponible en la información |

No se dispone de datos suficientes para una comparativa cuantitativa con alternativas concretas.

## Limitaciones y advertencias

- Modelo altamente especializado en control robótico en simulación FR3; no es un modelo de lenguaje general.
- Los resultados de comparación entre Azure y cámara medida son evidencia de simulación, no de hardware real.
- El autor advierte que cualquier texto anterior que nombrara la política Azure como política de hardware queda superado.
- La licencia Llama 2 Community License impone restricciones de uso comercial y obligaciones de atribución; conviene revisar LICENSE y NOTICE, así como la política de uso aceptable de Meta.
- No se documentan sesgos, riesgos de alucinación ni limitaciones idiomáticas.
- El tamaño del repositorio (126,6 GB) puede dificultar la descarga y el almacenamiento.
- No hay información sobre el rendimiento real ni sobre la validez de los checkpoints fuera del entorno FR3.

## Enlaces

- Hugging Face: https://huggingface.co/taalyelxor/new-azure
- Política de uso aceptable de Llama 2: https://ai.meta.com/llama/use-policy
- Repositorio relacionado mencionado: `taalyelxor/real-fine-tuned` (no se proporciona URL directa en la información disponible)

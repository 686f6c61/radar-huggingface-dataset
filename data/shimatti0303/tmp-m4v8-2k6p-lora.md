# shimatti0303/tmp-m4v8-2k6p-lora

## Resumen

`shimatti0303/tmp-m4v8-2k6p-lora` es un adaptador LoRA de tipo imagen-a-vídeo entrenado sobre el modelo base `Wan-AI/Wan2.2-I2V-A14B`, un modelo de generación de vídeo de la familia Wan 2.2. Lo publica el usuario `shimatti0303` en Hugging Face y está pensado para añadir un concepto concreto (activado mediante la palabra clave `RINO`) a las generaciones del modelo base, sin necesidad de reentrenar los pesos completos.

El adaptador se entrenó con `kohya-ss/musubi-tuner` (v0.3.6) sobre Runpod Serverless, usando la tarea `i2v-A14B`, con 600 pasos, rango y alpha de 16/16, tasa de aprendizaje de 0.0002 y resolución 480x832 con 81 fotogramas objetivo. El resultado es un fichero `.safetensors` de aproximadamente 0.6 GB en formato kohya/musubi, listo para cargarse junto al modelo base en pipelines de generación de vídeo.

Su relevancia es acotada pero práctica: demuestra un flujo reproducible de ajuste fino ligero (LoRA) para modelos de vídeo de gran tamaño, con licencia Apache-2.0 tanto en el adaptador como en el modelo base. No obstante, el repositorio no incluye documentación sobre rendimiento, benchmarks ni idiomas, y no registra descargas ni valoraciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre modelo de difusion de video (Wan 2.2 I2V A14B); arquitectura del base no detallada en la model card |
| Parametros totales | No disponible (adaptador LoRA de rango 16; tamano del repo 0.6 GB) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible (modelo de difusion, no de lenguaje) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (formato kohya / musubi; convertible a ComfyUI con `convert_lora.py --target other`) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 16 y alpha 16 aplicado sobre `Wan-AI/Wan2.2-I2V-A14B`, un modelo de generación de vídeo a partir de imagen (image-to-video) de la familia Wan 2.2. El entrenamiento se realizó con `kohya-ss/musubi-tuner` v0.3.6 bajo la tarea `i2v-A14B`, sobre Runpod Serverless mediante el worker `prilojject/runpod-video-lora-trainer`.

Los hiperparámetros documentados son: 600 pasos, tasa de aprendizaje 0.0002, resolución 480x832, 81 fotogramas objetivo y una pérdida media final (`avr_loss`) de 0.0575. La palabra clave de activación es `RINO`. No se detalla la composición del dataset de entrenamiento, el número de tokens del modelo base ni si hubo etapas de ajuste adicionales. El adaptador se distribuye en `.safetensors` en formato kohya/musubi y puede convertirse a formato ComfyUI con `convert_lora.py --target other`; el worker de entrenamiento puede realizar esa conversión automáticamente si `convert_lora` está activado.

## Capacidades

- Generación de vídeo a partir de una imagen de entrada (image-to-video) mediante el modelo base Wan 2.2 I2V A14B.
- Inyección de un concepto o estilo concreto mediante la palabra clave `RINO` (trigger word).
- Compatibilidad con el ecosistema musubi-tuner y con ComfyUI tras conversión del LoRA.
- No se documentan capacidades de generación de texto, razonamiento, código, matemáticas, visión, tool calling, agentes ni multilingüismo, al no ser un modelo de lenguaje.
- No se documentan modos especiales (thinking, audio, etc.).

## Casos de uso

- Personalización de vídeo generado a partir de imagen: cargar el LoRA junto a `Wan-AI/Wan2.2-I2V-A14B` y usar la palabra clave `RINO` para incorporar el concepto entrenado en los fotogramas generados, útil para prototipos de contenido de marca o personajes recurrentes.
- Pruebas de concepto en pipelines de imagen-a-vídeo: el adaptador permite evaluar cómo un ajuste ligero (600 pasos, rango 16) modifica la salida del modelo base sin reentrenar los pesos completos.
- Integración en ComfyUI: tras ejecutar `convert_lora.py --target other`, el LoRA puede cargarse en flujos de trabajo de ComfyUI para generación de clips de 81 fotogramas a 480x832.
- Reproducción de experimentos de ajuste fino: el repositorio documenta hiperparámetros e infraestructura (musubi-tuner, Runpod Serverless, worker de entrenamiento), lo que sirve como referencia para replicar el flujo con otros conceptos.
- Generación de vídeo corto para redes sociales: a resolución 480x832 y 81 fotogramas, el adaptador encaja en flujos de creación de clips verticales de formato corto.
- Investigación sobre adaptadores LoRA en modelos de difusión de vídeo: permite comparar el efecto de rango, pasos y tasa de aprendizaje sobre la fidelidad al concepto entrenado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; depende del modelo base `Wan-AI/Wan2.2-I2V-A14B`, cuyos requisitos no se detallan en la model card.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: musubi-tuner y ComfyUI (tras conversión del LoRA con `convert_lora.py --target other`); el entrenamiento se realizó en Runpod Serverless.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `shimatti0303/tmp-m4v8-2k6p-lora` | LoRA image-to-video sobre Wan 2.2 I2V A14B | No disponible (repo 0.6 GB) | No aplica | Apache-2.0 | Hugging Face (0 descargas, 0 likes) |
| `Wan-AI/Wan2.2-I2V-A14B` | Modelo base image-to-video | No disponible en la información | No aplica | Apache-2.0 | Hugging Face |
| Otros LoRA de Wan 2.2 | Adaptadores LoRA | No disponible | No aplica | Variable | No disponible |

No se dispone de datos de rendimiento ni de otros adaptadores comparables en la información proporcionada.

## Limitaciones y advertencias

- El repositorio no incluye información sobre sesgos, idiomas ni evaluación cualitativa de las salidas.
- Riesgo de alucinación no aplica en el sentido habitual de modelos de lenguaje, pero no hay evaluación de fidelidad del concepto `RINO` en las generaciones.
- El adaptador está entrenado a 480x832 y 81 fotogramas; no se documenta su comportamiento fuera de esa configuración.
- La licencia Apache-2.0 permite uso comercial, pero debe verificarse también la licencia y los términos del modelo base `Wan-AI/Wan2.2-I2V-A14B`.
- El nombre del repositorio (`tmp-m4v8-2k6p-lora`) sugiere un artefacto temporal; no hay garantía de mantenimiento ni soporte.
- No se documenta el dataset de entrenamiento, por lo que no puede evaluarse el riesgo de memorización ni de contenido no deseado.
- El repositorio registra 0 descargas y 0 likes, sin evidencia pública de validación por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/shimatti0303/tmp-m4v8-2k6p-lora
- Modelo base: https://huggingface.co/Wan-AI/Wan2.2-I2V-A14B
- musubi-tuner: https://github.com/kohya-ss/musubi-tuner
- Worker de entrenamiento: https://github.com/prilojject/runpod-video-lora-trainer

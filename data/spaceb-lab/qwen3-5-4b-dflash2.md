# SpaceB-Lab/Qwen3.5-4B-DFlash2

## Resumen

Qwen3.5-4B-DFlash2 es un modelo borrador (draft model) para decodificación especulativa, desarrollado por SpaceB-Lab como derivado afinado de z-lab/Qwen3.5-4B-DFlash. Su función no es generar respuestas por sí mismo, sino proponer los siguientes tokens que un modelo objetivo de mayor tamaño —Qwen/Qwen3.5-4B y sus afinamientos— verifica en cada paso. De este modo, todos los tokens finales provienen del modelo objetivo y el borrador solo acelera la decodificación.

El modelo emplea la arquitectura DFlash2, con 6 capas, dimensión oculta de 2560, FFN de 9216, 32 cabezas de consulta y 8 de clave-valor de 128 dimensiones, y una ventana deslizante de 2048 tokens. Lee las capas 1, 5, 9, 13, 17, 21, 25 y 29 del modelo objetivo, lo que le permite alinear sus predicciones con representaciones internas del modelo grande. Pese a su nombre comercial, el checkpoint contiene 782.004.736 parámetros reales en safetensors (aproximadamente 0,78 mil millones), no 4 mil millones.

Es relevante ahora porque la decodificación especulativa se ha consolidado como técnica estándar para reducir la latencia de inferencia sin degradar la calidad de salida. Este borrador se integra con el motor Splash mediante una pull request específica, y su licencia Apache-2.0 facilita su adopción en entornos comerciales.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | DFlash2 (draft model para decodificación especulativa), 6 capas |
| Parámetros totales | 782.004.736 (según safetensors) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | ventana deslizante de 2048 tokens |
| Tipos de cuantización | no disponible (pesos publicados en BF16) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (BF16, 1,56 GB) |

## Arquitectura y entrenamiento

El modelo sigue el layout DFlash2DraftModel, el mismo que carga el motor Splash y que emplean otros borradores de la familia como incoai/Qwen3.8-27B-DFlash2. Consta de 6 capas con dimensión oculta de 2560, FFN de 9216, 32 cabezas de consulta y 8 cabezas KV de 128 dimensiones cada una, y una ventana de atención deslizante de 2048 tokens. Un aspecto distintivo es que el borrador lee las capas 1, 5, 9, 13, 17, 21, 25 y 29 del modelo objetivo, de forma que condiciona sus propuestas a representaciones internas del modelo grande en lugar de operar de forma totalmente independiente.

El entrenamiento parte de los pesos de z-lab/Qwen3.5-4B-DFlash (revisión 9a1996ccf887b79ab3af4fcbf8c1d1f4b5658bcf) y continúa el ajuste sobre respuestas generadas por Qwen/Qwen3.5-4B a partir de prompts propios del autor, sin texto de datasets de terceros. El proceso consiste en convertir el checkpoint al formato DFlash2 y afinarlo posteriormente. No se especifican en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron técnicas de RLHF o DPO.

## Capacidades

- Generación de propuestas de tokens para decodificación especulativa: su única función es proponer los siguientes tokens que el modelo objetivo verifica.
- Aceleración de la decodificación de Qwen/Qwen3.5-4B y de sus afinamientos, manteniendo la distribución de salida del modelo objetivo.
- Alineación con las capas internas del modelo objetivo (capas 1, 5, 9, 13, 17, 21, 25 y 29) para mejorar la tasa de aceptación de propuestas.
- Integración con el motor de inferencia Splash mediante la pull request incoai/splash#1084.
- Soporte de tool calling, agentes, razonamiento multi-paso o capacidades multilingües: no disponible (el modelo no genera respuestas finales por sí mismo).
- Capacidades especiales como modo thinking, visión o audio: no disponible.

## Casos de uso

- Aceleración de inferencia en producción con Qwen3.5-4B: desplegar el borrador junto al modelo objetivo en Splash para reducir la latencia por token en servicios de generación de texto, dado que el borrador propone varios tokens que el objetivo valida en una sola pasada.
- Servidores de chat de baja latencia: usar el borrador para mantener tiempos de respuesta bajos en conversaciones multi-turno, donde la ventana deslizante de 2048 tokens del borrador cubre el contexto local relevante para proponer el siguiente fragmento.
- Despliegue en hardware modesto: al ocupar solo 1,56 GB en BF16, el borrador puede alojarse junto al modelo objetivo en GPUs de gama media sin agotar la memoria, a diferencia de borradores de mayor tamaño.
- Pipelines de generación por lotes: en tareas de resumen o extracción de datos con Qwen3.5-4B, el borrador incrementa el throughput del decodificado sin cambiar la calidad de las salidas verificadas.
- Investigación sobre decodificación especulativa: servir como referencia para estudiar la tasa de aceptación de propuestas en función de las capas del objetivo leídas y del tamaño de la ventana deslizante.
- Integración en herramientas de desarrollo con Splash: desplegar el par objetivo-borrador mediante el comando `splash serve` para entornos de prueba y evaluación comparativa de latencia frente a la decodificación autoregresiva estándar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para el borrador: aproximadamente 1,6 GB en BF16 (tamaño del repo: 1,6 GB). No se dispone de estimaciones para cuantizaciones inferiores.
- GPU recomendadas: no disponible de forma específica; el borrador debe convivir con el modelo objetivo Qwen3.5-4B, por lo que la VRAM total depende del despliegue de este último.
- Cabe en GPU de consumo: sí, el borrador por sí solo ocupa alrededor de 1,6 GB, aunque el requisito conjunto depende del modelo objetivo y de su cuantización.
- Opciones de despliegue: motor Splash, con soporte para Qwen3.5-4B en la pull request incoai/splash#1084. No se indica soporte para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Función | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SpaceB-Lab/Qwen3.5-4B-DFlash2 | 782.004.736 | ventana deslizante de 2048 tokens | Borrador para Qwen3.5-4B | Apache-2.0 | Hugging Face |
| z-lab/Qwen3.5-4B-DFlash | no disponible | no disponible | Borrador para Qwen3.5-4B (modelo base) | Apache-2.0 | Hugging Face |
| incoai/Qwen3.8-27B-DFlash2 | no disponible | no disponible | Borrador para Qwen3.8-27B con layout DFlash2 | no disponible | Hugging Face |

## Limitaciones y advertencias

- El modelo no es un generador autónomo: sin el modelo objetivo Qwen3.5-4B y el motor Splash, no produce respuestas útiles.
- El nombre "4B" del identificador no refleja el tamaño real del checkpoint, que contiene 782.004.736 parámetros; conviene no confundirlo con un modelo de 4 mil millones de parámetros.
- La ventana deslizante de 2048 tokens limita el contexto que el borrador considera al proponer tokens; en secuencias muy largas la tasa de aceptación puede degradarse.
- El soporte en Splash depende de una pull request (incoai/splash#1084) que puede no estar fusionada en la versión estable del motor.
- No se documentan sesgos, riesgos de alucinación ni limitaciones idiomáticas específicas, ya que el modelo no genera contenido final.
- Licencia Apache-2.0: permite uso comercial, pero se debe conservar el aviso NOTICE de la obra derivada de z-lab/Qwen3.5-4B-DFlash.
- No se especifican cuantizaciones publicadas; solo se distribuyen pesos en BF16.
- No hay datos de benchmarks ni métricas de tasa de aceptación publicadas en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SpaceB-Lab/Qwen3.5-4B-DFlash2
- Modelo base: https://huggingface.co/z-lab/Qwen3.5-4B-DFlash
- Modelo objetivo: https://huggingface.co/Qwen/Qwen3.5-4B
- Borrador de referencia con layout DFlash2: https://huggingface.co/incoai/Qwen3.8-27B-DFlash2
- Pull request de soporte en Splash: https://github.com/incoai/splash/pull/1084

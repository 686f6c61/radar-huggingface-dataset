# worrrrrr/wor-ai-modadd

## Resumen
wor-ai-modadd es un modelo de investigación de tipo "tiny model" desarrollado por el usuario worrrrrr que reproduce el clásico benchmark de grokking de suma modular `(a + b) mod 97`, popularizado por Power et al. (2022) y Nanda et al. (2023). Se trata de un transformer de una sola capa con 223.969 parámetros entrenados desde cero mediante AdamW con batch completo (lr 0,001, weight decay 1,0) sobre un split aleatorio del 30 % de los pares posibles (2.823 pares de entrenamiento y 6.586 de test).

El modelo no está pensado para tareas de producción, sino como una pieza didáctica y reproducible para estudiar cómo una red pequeña adquiere capacidad de generalización tras un largo periodo de memorización (grokking). Según la model card, el fenómeno se manifiesta en el paso 3.500 (primer paso con precisión de entrenamiento ≥ 0,99 y de test ≥ 0,90) y alcanza precisión 1,000 en ambos conjuntos al terminar (12.000 pasos).

Su relevancia actual reside en la comunidad de interpretabilidad mecanicista: al ser un modelo entrenado íntegramente desde cero, con pesos safetensors ligeros y código de arquitectura incluido, permite experimentar con circuitos, Fourier features y visualizaciones neuronales sin necesidad de grandes recursos computacionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de 1 capa (`ModAddModel`) entrenado desde cero |
| Parametros totales | 223.969 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (secuencia fija de entrada `[a, b, "="]`) |
| Tipos de cuantizacion | no disponible (pesos en safetensors, sin versiones GGUF publicadas) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento
`ModAddModel` es un transformer de una sola capa diseñado específicamente para la tarea de suma modular con `p = 97`. La entrada consiste en una secuencia fija de tres elementos: `[a, b, p]`, donde `a` y `b` son enteros y `p` actúa como token de consulta (`"="` según la card). La salida son logits sobre el vocabulario de resultados posibles.

El entrenamiento se realizó con AdamW, learning rate 0,001, weight decay 1,0 y batch completo, siguiendo la configuración canónica reportada en la literatura. Con un 70 % de los pares reservados para test, el modelo primero memoriza el conjunto de entrenamiento y, tras aproximadamente 3.500 pasos, generaliza bruscamente (grokking), alcanzando precisión 1,000 tanto en train como en test en 12.000 pasos. No se indica que se usara RLHF, DPO ni ningún ajuste por preferencias.

## Capacidades
- Realización de operaciones aritméticas de suma modular `(a + b) mod p` para `p = 97` con entradas codificadas como secuencias `[a, b, "="]`.
- Generalización fuera del conjunto de entrenamiento (split aleatorio 30 % train / 70 % test) una vez alcanzado el grokking.
- Administración de precisión 1,000 en train y test tras 12.000 pasos según la model card.
- No dispone de generación libre de texto, razonamiento abierto ni capacidades multilingües.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso.
- No incluye modo "thinking" ni capacidades multimodales.

## Casos de uso
- Reproducción del benchmark de grokking: investigación educativa para observar empíricamente el fenómeno de memorización seguida de generalización en una red pequeña, con una configuración reproducible en unas pocas horas de cómputo convencional.
- Análisis de interpretabilidad mecanicista: estudio de las representaciones intermedias del transformer de una capa para identificar circuitos, features de Fourier u otras estructuras asociadas al algoritmo aprendido (aplicable a la línea de Nanda et al., 2023).
- Validación de hipótesis sobre regularización y weight decay: dado que el entrenamiento emplea weight decay 1,0, el modelo sirve para experimentos controlados sobre cómo varía `step_to_grok` con distintos hiperparámetros.
- Docencia en deep learning: demostración de cómo una red con 224k parámetros aprende una tarea aritmética discreta y cómo se comporta la precisión train frente a test a lo largo del entrenamiento.
- Base para experimentos de variantes arquitectónicas: la arquitectura `ModAddModel` en `mod_add.py` puede usarse como punto de partida para comparar configuraciones (más capas, distintos embeddings, tokenización) manteniendo la misma tarea.
- Reproducción de resultados con bajo coste: la carga del modelo con `safetensors.torch.load_file` y `ModAddModel` ocupa pocos megabytes y no requiere GPU dedicada, lo que facilita su integración en notebooks y pipelines de evaluación junto a otros benchmarks.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. La model card únicamente reporta métricas propias de la tarea:

| Metrica | Valor |
|---|---|
| Punto de grokking (`step_to_grok`) | 3.500 |
| Precisión final en train (12.000 pasos) | 1,000 |
| Precisión final en test (12.000 pasos) | 1,000 |
| Tamaño del conjunto de train | 2.823 pares |
| Tamaño del conjunto de test | 6.586 pares |
| Módulo `p` | 97 |

## Requisitos de hardware
- VRAM estimada para inferencia: inferior a 1 GB en precisión completa (el modelo tiene 223.969 parámetros, aproximadamente 0,9 MB en fp32 y unos 0,45 MB en fp16); cabe en cualquier GPU consumer, CPU o incluso en un espacio de embedding muy reducido.
- GPU recomendadas: no requiere GPU. Funciona en CPU y en cualquier GPU consumer (GTX, RTX, Apple Silicon) sin restricciones prácticas.
- Cabe en cualquier GPU consumer: si.
- Opciones de despliegue: carga directa con PyTorch (`safetensors.torch.load_file` y `ModAddModel`). No se publican pesos en GGUF, ni configuraciones para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponible. Para entradas tan cortas (secuencia de 3 tokens) y 1 capa, la inferencia se completa en milisegundos en CPU.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| wor-ai-modadd | 223.969 | no disponible (secuencia fija `[a, b, "="]`) | Precisión train/test 1,000 tras grokking en 12.000 pasos | MIT | Hugging Face |
| Grokking baseline (Power et al., 2022) | no disponible | no disponible | Resultados publicados en el paper original | no disponible | Código de investigación |
| Nanda et al. (2023) reproducibilidad | no disponible | no disponible | Tarea idéntica `(a + b) mod 97` con análisis mecanicista | no disponible | Repositorio de investigación |

No se dispone de otros modelos públicos equivalentes en la información proporcionada para hacer una tabla comparativa más exhaustiva.

## Limitaciones y advertencias
- Sesgos conocidos: no disponible. El modelo solo ha sido entrenado en la tarea `(a + b) mod 97`, por lo que no es aplicable a ningún otro dominio.
- Riesgo de alucinación: no procede; la salida es siempre un índice sobre el rango `[0, p-1]`. Aun así, fuera de la distribución de entrada esperada (valores fuera de rango, longitudes distintas) el comportamiento no está garantizado.
- Limitaciones de contexto o idioma: el modelo no procesa lenguaje natural; su única entrada válida es la secuencia `[a, b, "="]` con `a, b ∈ [0, 96]`. Los datos de "idiomas soportados" no están disponibles porque la tarea no es lingüística.
- Restricciones de licencia: la licencia MIT permite uso comercial, modificación y redistribución manteniendo el aviso de copyright. No obstante, el modelo no tiene utilidad práctica fuera de investigación y docencia.
- Caveats para producción: no incluye tokenizador, no tiene pipeline de Hugging Face asociado y no se publican pesos en formatos GGUF ni configuraciones listas para servidores de inferencia estándar. El tamaño del repositorio se reporta como 0.0 GB, lo que indica que el fichero de pesos es del orden de kilobytes.
- La arquitectura se distribuye como código fuente (`mod_add.py`) y no como módulo de `transformers`, por lo que el usuario debe cargarla manualmente.

## Enlaces
- Hugging Face: https://huggingface.co/worrrrrr/wor-ai-modadd
- Modelo de grokking (Power et al., 2022): https://arxiv.org/abs/2201.02177
- Análisis mecanicista del grokking (Nanda et al., 2023): https://arxiv.org/abs/2301.05217
- Repositorio de reproducción de Nanda et al.: https://github.com/neelnanda-io/Grokking

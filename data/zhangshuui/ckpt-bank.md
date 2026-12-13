# zhangshuui/ckpt-bank

## Resumen

`zhangshuui/ckpt-bank` es un repositorio de artefactos de investigación publicado en Hugging Face que contiene un banco de checkpoints del modelo `WanModel`, la arquitectura de difusión para generación de vídeo de la familia Wan2.1. No se trata de un modelo entrenado de forma independiente, sino de una colección de state dicts derivados de Wan2.1-T2V-1.3B, el modelo texto-a-vídeo de 1.300 millones de parámetros publicado por Alibaba con licencia Apache-2.0. El autor, `zhangshuui`, lo describe explícitamente como "research artifacts stored as-is, no documentation", es decir, pesos intermedios sin model card técnica, sin pipeline declarado y sin métricas publicadas.

La relevancia de este repositorio es acotada y muy específica: sirve como material de partida para experimentos de fine-tuning, análisis de trayectorias de entrenamiento o comparación de checkpoints intermedios sobre la arquitectura Wan, no como un modelo listo para producción. El repositorio ocupa 1.928,6 GB, un tamaño coherente con un banco de múltiples checkpoints completos en precisión alta (bfloat16 y float32), lo que lo convierte en un recurso pesado pensado para descarga selectiva de ficheros concretos.

La información disponible es mínima: no hay pipeline declarado, no se listan idiomas soportados, no hay benchmarks ni documentación de entrenamiento. Todo lo que se puede afirmar con rigor sobre el modelo subyacente procede de la referencia al modelo base Wan2.1-T2V-1.3B, no de datos propios de este repositorio.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | `WanModel` (difusión para generación de vídeo, variante causal `c3-3`, derivada de Wan2.1-T2V-1.3B) |
| Parámetros totales | 1,3 B (según el modelo base referenciado) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (pesos en bfloat16 y float32 según el fichero) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (state dicts planos de `WanModel`) |

## Arquitectura y entrenamiento

El repositorio almacena state dicts planos de `WanModel`, la arquitectura de difusión utilizada en la familia Wan2.1 para generación de vídeo texto-a-vídeo. La variante indicada es `c3-3` con resolución de 480p y 1,3 B de parámetros, coherente con Wan2.1-T2V-1.3B. Los pesos se guardan en bfloat16, salvo los ficheros de 5,3 GB, que están en float32. No se documenta el número de pasos de entrenamiento, la composición del dataset, ni si hubo etapas de ajuste fino con preferencias o RLHF.

No hay información sobre innovaciones técnicas propias de este repositorio: ni decodificación especulativa, ni mecanismos de atención alternativa, ni recetas de destilación. El autor declara que son artefactos de investigación almacenados tal cual, sin documentación, por lo que cualquier detalle sobre el proceso de entrenamiento de los checkpoints intermedios debe considerarse no disponible.

## Capacidades

- Generación de vídeo a partir de texto (texto-a-vídeo), heredada de la arquitectura Wan2.1-T2V-1.3B, en resolución 480p.
- Almacenamiento de múltiples checkpoints intermedios de un mismo entrenamiento, útil para estudiar la evolución del modelo a lo largo del proceso.
- Compatibilidad con flujos de difusión estándar para `WanModel` (carga de state dict en lugar de pipeline completo).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible.
- Modo thinking, visión o audio: no disponible.

## Casos de uso

- Investigación sobre trayectorias de entrenamiento: cargar checkpoints de distintos momentos del entrenamiento y comparar la calidad de las muestras generadas para estudiar la dinámica de convergencia del modelo de difusión.
- Fine-tuning sobre el modelo base Wan2.1-T2V-1.3B: usar los state dicts como inicialización alternativa o como referencia para experimentos de ajuste fino en dominios concretos de vídeo.
- Análisis de estabilidad numérica: comparar los ficheros en bfloat16 frente a los de 5,3 GB en float32 para medir el impacto de la precisión en la calidad de la generación.
- Reproducibilidad de experimentos académicos: disponer de un banco de pesos congelados que permita replicar resultados sin depender de un único checkpoint final.
- Estudio de la variante causal `c3-3`: analizar el comportamiento de la atención causal en generación de vídeo a 480p frente a variantes no causales del mismo modelo base.
- Integración en pipelines de investigación con `diffusers` o código propio de Wan: cargar el state dict en un `WanModel` instanciado manualmente para generar clips cortos en entornos controlados de laboratorio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; para un modelo de difusión de 1,3 B en bfloat16, una estimación razonable ronda los 3-6 GB solo para pesos, más el coste de activaciones y del VAE/decodificador de vídeo, que suele dominar el consumo en generación de vídeo a 480p.
- GPU recomendadas: no disponible en la información del repositorio. Por tamaño del modelo base, GPUs de 24 GB o más (RTX 4090, A100, H100) son el entorno habitual para generación de vídeo a 480p.
- Cabe en GPU de consumo: probablemente sí en cuanto a pesos, pero la generación de vídeo a 480p con múltiples frames requiere gestionar memoria de activaciones; no hay datos verificados en este repositorio.
- Opciones de despliegue: no disponible. Al ser state dicts planos de `WanModel`, no se pueden cargar directamente con `pipeline()` de `diffusers` sin construir el pipeline y el resto de componentes (VAE, text encoder, scheduler).
- Latencia y throughput: no disponible.
- Almacenamiento: el repositorio completo ocupa 1.928,6 GB, por lo que se recomienda descarga selectiva de ficheros concretos mediante `huggingface_hub` en lugar de clonado completo.

## Comparativa con modelos similares

| Modelo | Parámetros | Resolución / tarea | Licencia | Disponibilidad |
|---|---|---|---|---|
| `zhangshuui/ckpt-bank` | 1,3 B (WanModel) | Vídeo 480p, banco de checkpoints | Apache-2.0 | Hugging Face, 0 descargas |
| Wan2.1-T2V-1.3B (modelo base) | 1,3 B | Vídeo 480p, texto-a-vídeo | Apache-2.0 | Hugging Face, ampliamente utilizado |
| Modelos de vídeo de mayor tamaño de la familia Wan2.1 | no disponible | Vídeo de mayor resolución | Apache-2.0 | Hugging Face |

La comparación relevante es con el propio modelo base Wan2.1-T2V-1.3B: este repositorio no aporta un modelo nuevo, sino pesos derivados del mismo. Frente al modelo base, la diferencia es de empaquetado y propósito (artefactos de investigación sin pipeline) y no de capacidades. No se dispone de datos de benchmarks para comparar rendimiento con alternativas.

## Limitaciones y advertencias

- No es un modelo listo para producción: son state dicts planos sin pipeline, sin tokenizer, sin VAE ni scheduler asociados en el repositorio.
- Ausencia total de documentación: no hay model card técnica, ni descripción de los checkpoints, ni indicación de qué representa cada fichero.
- Sin benchmarks ni evaluación publicada: no se puede afirmar nada sobre la calidad de las muestras generadas.
- Sesgos conocidos: no documentados; al derivar de Wan2.1, hereda los sesgos del dataset de entrenamiento de ese modelo base, no descritos aquí.
- Riesgo de alucinación visual y artefactos: inherente a los modelos de difusión de vídeo, sin métricas disponibles para cuantificarlo.
- Idiomas: no disponible; la capacidad multilingüe depende del text encoder del pipeline completo, que no se incluye.
- Licencia Apache-2.0: permite uso comercial, pero al no incluir el pipeline completo, el cumplimiento de licencias de los componentes adicionales (VAE, text encoder) debe verificarse por separado contra el repositorio oficial de Wan2.1.
- Tamaño del repositorio: 1.928,6 GB, con riesgo de agotar cuotas de almacenamiento y ancho de banda si se descarga completo.
- Ficheros de 5,3 GB en float32: hay que prever el doble de memoria respecto a los bfloat16 al cargarlos.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/zhangshuui/ckpt-bank
- Modelo base referenciado (Wan2.1-T2V-1.3B): no se proporciona URL directa en la información disponible; se puede localizar en el espacio oficial de Wan en Hugging Face.

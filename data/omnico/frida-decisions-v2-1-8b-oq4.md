# Omnico/FRIDA-Decisions-V2-1.8B-oQ4

## Resumen

FRIDA-Decisions-V2-1.8B-oQ4 es una versión cuantizada del modelo FRIDA-Decisions-V2, publicado por Omnico. Se distribuye en formato MLX, lo que lo orienta a la inferencia en hardware Apple Silicon (chips M-series) a través del framework MLX y de la herramienta de cuantización oQ (oMLX). El checkpoint contiene 1.755.489.249 parámetros reales según los safetensors, y su tamaño en repositorio es de 1,5 GB.

El modelo parte de una arquitectura etiquetada como `qwen3_5`, presumiblemente una variante de la familia Qwen3, y presenta una composición multimodal: 1,424 mil millones de parámetros corresponden al modelo de lenguaje y 331 millones a un componente de visión. Esto sugiere un modelo pequeño con capacidad de procesamiento de imágenes integrada, si bien la model card no detalla el pipeline ni las capacidades concretas.

La relevancia de esta ficha es doble. Por un lado, ilustra el uso de cuantización de precisión mixta (mezcla de 4, 5, 6 bits y BF16) aplicada de forma selectiva por tensor, con un promedio efectivo de 6,927 bits por peso. Por otro, es un ejemplo de despliegue local en Apple Silicon de un modelo multimodal de ~1,8B. No obstante, la información pública disponible es muy limitada: no se especifican licencia, idiomas, datos de entrenamiento ni benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (etiqueta `qwen3_5`), con componente de visión |
| Parametros totales | 1.755.489.249 (1,755B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Precisión mixta: affine 4-bit (grupo 64), 5-bit, 6-bit y BF16; promedio 6,927 bits/peso |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (MLX), cuantización oQ |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna más allá de la etiqueta `qwen3_5` y del desglose de componentes. El checkpoint se compone de un modelo de lenguaje de 1,424B parámetros y un módulo de visión de 0,331B parámetros, lo que indica un diseño multimodal con torre visual separada. No se detalla si emplea atención lineal, decodificación especulativa u otras innovaciones.

En cuanto al entrenamiento, no hay información sobre volumen de tokens, composición del dataset ni si se aplicaron técnicas de alineación como RLHF o DPO. La única información técnica verificable se refiere al proceso de cuantización: la distribución de bits por componente es la siguiente.

| Formato de almacenamiento | Pesos lógicos | Porcentaje | Almacenamiento | Bits/peso efectivos |
|---|---|---|---|---|
| Affine 4-bit, grupo 64 | 1,083B | 61,703% | 0,567 GiB | 4,50 |
| Affine 5-bit, grupo 64 | 0,236B | 13,460% | 0,151 GiB | 5,50 |
| Affine 6-bit, grupo 64 | 0,104B | 5,938% | 0,079 GiB | 6,50 |
| BF16 | 0,332B | 18,900% | 0,618 GiB | 16,00 |
| Total | 1,755B | 100% | 1,416 GiB | 6,927 |

El desglose por componente muestra que el modelo de lenguaje ocupa 0,857 GB (0,798 GiB) y el módulo de visión 0,663 GB (0,617 GiB). La re-cuantización con oMLX v0.8.5 se realizó el 2026-12-09, por lo que versiones anteriores del checkpoint deben descartarse.

## Capacidades

- Generación de texto: el componente de lenguaje de 1,424B parámetros permite generación de texto, aunque no se documentan sus capacidades específicas.
- Procesamiento de visión: la presencia de un módulo visual de 0,331B parámetros sugiere capacidad de comprensión de imágenes, sin que la model card lo confirme explícitamente.
- Tool calling / function calling: no disponible.
- Razonamiento multi-paso y agentes: no disponible.
- Capacidades multilingües: no disponible.
- Modo thinking, audio u otras capacidades especiales: no disponible.

## Casos de uso

- Inferencia local en Mac: el formato MLX y el tamaño de 1,5 GB permiten ejecutar el modelo en equipos Apple Silicon con memoria unificada, ideal para prototipos sin GPU dedicada.
- Procesamiento de documentos con imágenes: si el módulo de visión funciona como se espera, podría usarse para extraer información de capturas, formularios o gráficos en un flujo local.
- Clasificación y toma de decisiones: el nombre "Decisions" sugiere un ajuste orientado a tareas de decisión o clasificación, adecuado para enrutamiento de consultas o etiquetado.
- Asistentes de escritorio offline: al no requerir conexión ni servidores, encaja en aplicaciones de escritorio con privacidad de datos.
- Experimentación con cuantización mixta: sirve como referencia para estudiar el impacto de precisiones mixtas (4/5/6/BF16) en modelos multimodales pequeños.
- Evaluación comparativa de modelos pequeños: útil para pruebas de calidad frente a otros modelos de ~2B en tareas concretas, siempre que se validen sus capacidades reales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: ~1,5 GB para los pesos; con overhead de ejecución, se recomienda al menos 4 GB de memoria disponible.
- GPU recomendadas: hardware Apple Silicon (M1, M2, M3, M4 y variantes Pro/Max/Ultra) por el formato MLX. No se documenta soporte para CUDA.
- GPU de consumo: cabe en cualquier Mac con memoria unificada de 8 GB o superior; no se garantiza en GPUs NVIDIA/AMD sin conversión previa.
- Opciones de despliegue: MLX y oMLX (oQ). No se documenta compatibilidad con vLLM, llama.cpp, Ollama o TGI en su formato actual.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Multimodal | Licencia | Formato |
|---|---|---|---|---|---|
| FRIDA-Decisions-V2-1.8B-oQ4 | 1,755B | no disponible | Sí (visión) | no disponible | MLX/safetensors |
| Qwen2.5-VL-3B | ~3B | no disponible | Sí | Apache 2.0 (según familia Qwen) | safetensors/GGUF |
| SmolVLM-2B | ~2B | no disponible | Sí | Apache 2.0 | safetensors/GGUF |

La comparación es orientativa: no se dispone de datos de rendimiento del modelo de Omnico, y las alternativas citadas pertenecen a familias con documentación pública mucho más completa. La ventaja diferencial de FRIDA es su empaquetado específico para MLX con cuantización mixta; su desventaja es la ausencia de información sobre licencia y evaluación.

## Limitaciones y advertencias

- Licencia no especificada: no puede confirmarse el uso comercial; es imprescindible contactar con el autor antes de integrarlo en producción.
- Idiomas no documentados: se desconoce si soporta castellano u otras lenguas distintas del inglés.
- Sin benchmarks: no hay evidencia pública de calidad, por lo que cualquier despliegue requiere evaluación propia.
- Riesgo de alucinación: inherente a modelos de este tamaño; no hay datos de alineación que lo mitiguen.
- Contexto desconocido: no se puede planificar para conversaciones largas sin verificar la ventana real.
- Dependencia de MLX: el checkpoint está pensado para Apple Silicon; su uso en otras plataformas requiere conversión y posible pérdida de fidelidad.
- Modelo con 0 descargas y 0 likes: no hay retroalimentación de la comunidad que valide su funcionamiento.
- Re-cuantización reciente: la nota del autor indica que copias anteriores deben descartarse, lo que sugiere posibles correcciones de calidad.

## Enlaces

- Hugging Face: https://huggingface.co/Omnico/FRIDA-Decisions-V2-1.8B-oQ4
- Repositorio de oQ/oMLX: https://github.com/jundot/omlx

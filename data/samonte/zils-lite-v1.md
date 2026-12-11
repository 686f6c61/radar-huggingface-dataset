# Samonte/zils-lite-v1

## Resumen

zils-lite-v1 (v5) es un modelo de decisión de 852.985.920 parámetros desarrollado por Samonte, obtenido mediante un ajuste fino LoRA (rango 64, fusionado en los pesos) sobre Qwen/Qwen3.5-0.8B en la revisión `2fc06364715b967f1860aea9cf38778875588b17`. Su propósito no es la generación de texto abierta, sino actuar como "cuerpo entrenado" (trained soup body) para el pool `d3-lite` de la subred 127 de Bittensor, es decir, un componente de decisión dentro de un sistema mayor denominado chasis `d3-lite`.

El entrenamiento se realizó a través de la capa de respuesta congelada del chasis `d3-lite`, sobre datos etiquetados de resultados reales: cierres y respuestas aceptadas de Stack Exchange, resultados de reversiones y revisiones de Wikipedia, categorías de arXiv y fusiones de Gerrit. La versión v5 continúa a v4 sobre el conjunto completo de respuestas públicas de Zils Relay (probabilidades `d3-ultra` en tareas de decisión tipo banco), mezclado con una repetición de los datos de resultados reales. La torre de visión es la del chasis, sin modificar.

Es relevante por su enfoque poco habitual: un modelo pequeño (menos de mil millones de parámetros) especializado en tareas de decisión con resultados verificables, en lugar de generación generalista, y por su integración en un ecosistema de validación descentralizada (Bittensor). La licencia Apache 2.0 facilita su reutilización comercial, aunque la documentación pública es muy escasa y no se han publicado benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen/Qwen3.5-0.8B) con torre de visión del chasis `d3-lite` |
| Parametros totales | 852.985.920 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos almacenados en bf16 en el layout del chasis) |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (bf16) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-0.8B y aplica un ajuste fino LoRA de rango 64 que se fusiona en los pesos finales. El entrenamiento se realiza a través de la capa de respuesta congelada del chasis `d3-lite`, lo que implica que el modelo no se entrena para generar texto libre, sino para producir decisiones dentro de un pipeline predefinido. La torre de visión del chasis se mantiene intacta, por lo que el modelo conserva capacidades multimodales heredadas del chasis, aunque la model card no detalla su funcionamiento.

Los datos de entrenamiento combinan resultados reales etiquetados (cierres y respuestas aceptadas de Stack Exchange, reversiones y revisiones de Wikipedia, categorías de arXiv, fusiones de Gerrit) con el conjunto público de respuestas de Zils Relay, que contiene probabilidades `d3-ultra` sobre tareas de decisión tipo banco. La versión v5 mezcla ambos conjuntos con una repetición de los datos de resultados reales para evitar el olvido catastrófico. La model card indica un cambio relativo de las capas de lenguaje respecto al padre Qwen de 0.040, un valor bajo que sugiere una modificación moderada de los pesos. No se especifican el número de tokens de entrenamiento, la composición exacta del dataset ni si hubo RLHF o DPO.

## Capacidades

- Tareas de decisión con resultados verificables: clasificación de cierres y respuestas aceptadas, predicción de reversiones y revisiones, categorización de arXiv y evaluación de fusiones en Gerrit.
- Producción de probabilidades de decisión (probabilidades `d3-ultra`) en tareas tipo banco.
- Capacidades multimodales heredadas del chasis `d3-lite` mediante su torre de visión, aunque no se detallan en la model card.
- Integración en el pool `d3-lite` de la subred 127 de Bittensor como cuerpo entrenado.
- No se documenta soporte de tool calling, function calling, agentes multi-paso ni modo de razonamiento explícito.
- Capacidades multilingües no documentadas.

## Casos de uso

- Moderación de comunidades técnicas: el modelo puede evaluar si una respuesta debe aceptarse o cerrarse en foros tipo Stack Exchange, usando los patrones aprendidos de cierres y respuestas aceptadas reales.
- Control de calidad en Wikipedia: predicción de si una edición será revertida o aprobada en revisión, útil para priorizar la cola de patrullaje.
- Clasificación de preprints: asignación de categorías de arXiv a nuevos envíos basándose en los resultados etiquetados del entrenamiento.
- Revisión de cambios en repositorios: evaluación de si una fusión en Gerrit se aceptará, integrable en pipelines de integración continua para triaje previo.
- Componente de decisión en sistemas Bittensor: participación como cuerpo entrenado en el pool `d3-lite` de la subred 127 para tareas de validación y consenso.
- Filtrado previo en pipelines de datos: descarte o priorización de contribuciones antes de una revisión humana, aprovechando su tamaño reducido para despliegue de bajo coste.
- Experimentación en investigación sobre modelos de decisión: base pequeña y de licencia permisiva para estudiar ajustes LoRA fusionados sobre Qwen3.5-0.8B.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 1,7 GB solo para pesos (852.985.920 parámetros × 2 bytes), más overhead de activaciones y del chasis.
- VRAM estimada en cuantización de 8 bits: alrededor de 0,9 GB; en 4 bits, alrededor de 0,5 GB (estimaciones teóricas, no confirmadas por el autor).
- GPU recomendadas: cualquier GPU consumer con al menos 4-6 GB de VRAM debería poder alojar los pesos en cuantización; para bf16 se recomienda 8 GB o más (RTX 3060, RTX 4060, RTX 4090). Para despliegue en servidor, A100 o H100 no son necesarias por tamaño, pero pueden usarse para alto throughput.
- Cabe en GPU consumer: sí, previsiblemente en la mayoría de tarjetas con 8 GB o más en bf16 y en tarjetas con 4-6 GB en cuantización.
- Opciones de despliegue: al ser safetensors con arquitectura Qwen, es compatible con vLLM, TGI y transformers; llama.cpp y Ollama requerirían conversión a GGUF, no documentada por el autor.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| zils-lite-v1 | 852.985.920 | No disponible | Apache 2.0 | Decisión especializada (chasis `d3-lite`) |
| Qwen/Qwen3.5-0.8B | ~0,8 B | No disponible | No disponible en la informacion | Generación generalista (modelo base) |
| Modelos de decisión tipo clasificador | Variable | Variable | Variable | Clasificación de resultados |

No se dispone de datos de rendimiento comparables publicados para zils-lite-v1, por lo que la comparación se limita a parámetros, licencia y enfoque. El modelo base Qwen3.5-0.8B es la referencia directa, del que zils-lite-v1 difiere en un cambio relativo de capas de lenguaje de 0.040.

## Limitaciones y advertencias

- Documentación muy escasa: no se detallan idiomas, contexto, cuantizaciones ni benchmarks, lo que dificulta evaluar su idoneidad en producción.
- Sesgos potenciales heredados de los datos de entrenamiento (Stack Exchange, Wikipedia, arXiv, Gerrit), que sobrerrepresentan comunidades técnicas y anglófonas.
- Riesgo de alucinación en tareas fuera de su dominio de decisión; no está diseñado para generación abierta.
- El modelo depende del chasis `d3-lite` y de la capa de respuesta congelada; su uso fuera de ese ecosistema puede no reproducir el comportamiento previsto.
- No se documenta soporte de tool calling ni de agentes, por lo que no debe asumirse.
- Aunque la licencia es Apache 2.0, la model card no aclara restricciones adicionales derivadas del chasis o del pool de Bittensor.
- El cambio relativo de capas de lenguaje es bajo (0.040), lo que sugiere que las capacidades generales son mayoritariamente las del Qwen base, no las de un modelo nuevo.
- Fecha de creación futura (2026-11-05) en los metadatos, lo que puede indicar inconsistencias en el registro.

## Enlaces

- Hugging Face: https://huggingface.co/Samonte/zils-lite-v1
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Subred Bittensor 127: no disponible en la informacion
- Paper, blog o repositorio del chasis `d3-lite`: no disponible en la informacion

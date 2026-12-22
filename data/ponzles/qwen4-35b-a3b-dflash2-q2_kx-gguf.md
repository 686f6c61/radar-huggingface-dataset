# ponzles/Qwen4-35B-A3B-DFlash2-Q2_KX-GGUF

## Resumen

`ponzles/Qwen4-35B-A3B-DFlash2-Q2_KX-GGUF` es una cuantización GGUF en formato Q2_KX de un modelo borrador (*draft model*) para decodificación especulativa, derivado de `RadixArk/Qwen4-35B-A3B-Dflash2` y, en última instancia, del modelo base `Qwen/Qwen4-35B-A3B`. Lo publica el usuario `ponzles` en Hugging Face bajo licencia Apache 2.0 y está pensado para su uso con llama.cpp y LM Studio.

El repositorio no contiene un modelo generativo autónomo de 35B, sino un *drafter* de aproximadamente 395 millones de parámetros (según los metadatos del Hub) que se empareja con el modelo objetivo Qwen4-35B-A3B para acelerar la inferencia mediante decodificación especulativa: el borrador propone varios tokens y el modelo grande los verifica en paralelo. El repo ocupa solo 0,2 GB, lo que refleja su naturaleza ligera y su cuantización agresiva a 2 bits.

Su relevancia práctica radica en que permite reducir la latencia de modelos MoE grandes en hardware consumer sin cambiar el modelo objetivo, a costa de una posible pérdida de tasa de aceptación por la cuantización Q2. El modelo se publicó en diciembre de 2026 y acumula 1745 descargas y 2 likes en el momento de la consulta.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (modelo borrador para decodificación especulativa, familia Qwen4) |
| Parámetros totales | 395.158.784 (metadatos del Hub) |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | GGUF Q2_KX (2 bits) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo es un *drafter* de decodificación especulativa asociado al modelo base `Qwen/Qwen4-35B-A3B` y al checkpoint intermedio `RadixArk/Qwen4-35B-A3B-Dflash2`, con relación declarada `base_model_relation: drafter`. La arquitectura interna concreta (número de capas, dimensiones, mecanismo de atención) no está documentada en la información disponible; los metadatos solo indican que pertenece a la familia Qwen4 y que se ha convertido a GGUF con cuantización Q2_KX.

No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. La innovación técnica relevante es el propio esquema de decodificación especulativa: el borrador genera candidatos que el modelo objetivo Qwen4-35B-A3B valida en una sola pasada, lo que puede multiplicar el throughput efectivo cuando la tasa de aceptación es alta. La cuantización a 2 bits reduce el tamaño del borrador a unos 0,2 GB, pero puede degradar dicha tasa de aceptación.

## Capacidades

- Generación de texto como borrador para decodificación especulativa: propone secuencias de tokens que el modelo objetivo verifica.
- Integración con llama.cpp y LM Studio mediante formato GGUF.
- Compatible con endpoints de inferencia (`endpoints_compatible`) y con el pipeline `text-generation`.
- Soporte conversacional según los tags del repositorio.
- No se documentan capacidades de tool calling, agentes, visión, audio ni modo de razonamiento explícito.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Aceleración de inferencia local de Qwen4-35B-A3B: emparejar este borrador con el modelo objetivo en llama.cpp para reducir la latencia por token en equipos con GPU consumer, aprovechando que el borrador ocupa solo 0,2 GB.
- Despliegue en LM Studio: cargar el GGUF como *draft model* junto al modelo principal para mejorar la velocidad de generación en estaciones de trabajo con VRAM limitada.
- Servidores de inferencia con presupuesto de VRAM ajustado: al ser un borrador de 395M parámetros cuantizado a 2 bits, deja casi toda la memoria disponible para el modelo objetivo.
- Prototipado de pipelines de decodificación especulativa: útil para investigadores que quieran medir tasas de aceptación y latencia con distintas configuraciones de cuantización del borrador.
- Evaluación comparativa de cuantizaciones: como variante Q2_KX, sirve para estudiar el compromiso entre tamaño del borrador y tasa de aceptación frente a cuantizaciones de mayor precisión.
- Integración en flujos de generación de texto conversacional de baja latencia donde el modelo objetivo ya está desplegado y solo se necesita un acelerador ligero.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para el borrador: alrededor de 0,2 GB en disco y una huella en memoria del orden de unos cientos de MB, según el tamaño del repo (0,2 GB).
- La VRAM total dependerá del modelo objetivo Qwen4-35B-A3B, no disponible en la información proporcionada.
- GPU recomendadas: no disponibles para el modelo objetivo; el borrador es lo bastante pequeño para caber en cualquier GPU consumer.
- Cabe en GPU consumer: sí, el borrador por sí solo cabe en cualquier GPU moderna; el conjunto borrador más objetivo depende del modelo principal.
- Opciones de despliegue: llama.cpp y LM Studio (según los tags del repositorio).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| ponzles/Qwen4-35B-A3B-DFlash2-Q2_KX-GGUF | 395M (borrador) | no disponible | GGUF Q2_KX | Apache 2.0 | Borrador cuantizado a 2 bits para Qwen4-35B-A3B |
| RadixArk/Qwen4-35B-A3B-Dflash2 | no disponible | no disponible | no disponible | no disponible | Checkpoint original del borrador |
| Qwen/Qwen4-35B-A3B | 35B (MoE, según el nombre) | no disponible | no disponible | no disponible | Modelo objetivo |

No se dispone de datos suficientes para comparar rendimiento con alternativas de la misma categoría.

## Limitaciones y advertencias

- La cuantización Q2_KX a 2 bits puede reducir la tasa de aceptación del borrador, lo que disminuiría la ganancia de velocidad de la decodificación especulativa.
- No es un modelo generativo autónomo: requiere el modelo objetivo Qwen4-35B-A3B para producir salida final.
- No hay información sobre sesgos, riesgo de alucinación ni comportamiento multilingüe.
- No se documentan restricciones adicionales de licencia más allá de Apache 2.0, pero conviene verificar las condiciones del modelo base y del checkpoint intermedio.
- La model card contiene principalmente estilos CSS y no documenta detalles técnicos de uso, parámetros de muestreo ni configuración recomendada.
- Para producción, es necesario validar la compatibilidad de la versión de llama.cpp o LM Studio con este GGUF concreto.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ponzles/Qwen4-35B-A3B-DFlash2-Q2_KX-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Checkpoint del borrador: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2

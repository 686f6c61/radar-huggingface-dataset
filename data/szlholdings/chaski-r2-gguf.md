# SZLHOLDINGS/chaski-r2-GGUF

## Resumen

chaski-r2-GGUF es la versión cuantizada en formato GGUF del modelo chaski-r2, publicado por SZLHOLDINGS. Se trata de una conversión a Q4_K_M realizada el 2 de diciembre de 2026 sobre una infraestructura de GPUs A6000 (denominada "estate acceleration campaign 1"), y distribuida bajo licencia Apache 2.0. El repositorio ocupa 0,5 GB y acumula 451 descargas.

El modelo base cuenta con 752.393.024 parámetros totales (aproximadamente 752 millones), lo que lo sitúa en la categoría de modelos pequeños, aptos para inferencia en hardware de consumo. La model card del autor es deliberadamente minimalista: se limita a declarar el origen de la cuantización y advierte explícitamente que no formula afirmaciones sobre capacidades ("facts only; no capability claims").

La relevancia de esta ficha es limitada por la escasez de documentación técnica publicada: no se detallan arquitectura, datos de entrenamiento, idiomas ni resultados de benchmarks. Cualquier evaluación rigurosa del modelo requerirá pruebas empíricas directas sobre los pesos publicados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | 752.393.024 |
| Parametros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (GGUF) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repo de 0,5 GB) |

## Arquitectura y entrenamiento

No se ha publicado información sobre la arquitectura del modelo base chaski-r2 en la documentación disponible. El recuento de parámetros (752.393.024) es compatible con un transformer de escala pequeña, pero no se confirma el tipo de arquitectura, la composición del dataset de entrenamiento, el número de tokens procesados ni si se aplicaron técnicas de alineación como RLHF o DPO.

La única información técnica verificable se refiere al proceso de cuantización: conversión a Q4_K_M en formato GGUF ejecutada el 2 de diciembre de 2026 sobre GPUs A6000. No se documentan innovaciones técnicas adicionales (decodificación especulativa, atención lineal, arquitecturas híbridas u otras).

## Capacidades

- Generación de texto conversacional: la etiqueta "conversational" del repositorio sugiere uso en diálogo, aunque no se detallan capacidades específicas.
- Compatibilidad con endpoints: el tag "endpoints_compatible" indica que el formato GGUF es desplegable mediante endpoints de inferencia estándar.
- Capacidades de razonamiento, código, matemáticas o visión: no disponibles en la documentación.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponibles (no se declaran idiomas).
- Capacidades especiales (modo thinking, visión, audio): no disponibles.

## Casos de uso

- Prototipado local de asistentes conversacionales: con 752 millones de parámetros y cuantización Q4_K_M, el modelo puede ejecutarse en equipos de consumo para validar flujos de diálogo antes de migrar a modelos mayores.
- Despliegue en entornos con recursos limitados: el tamaño del repo (0,5 GB) permite incluirlo en contenedores ligeros o dispositivos edge donde no cabe un modelo de mayor escala.
- Pruebas de integración de pipelines GGUF: útil para verificar compatibilidad con llama.cpp, Ollama u otros runners antes de adoptar modelos más grandes en el mismo formato.
- Generación de texto de baja latencia en CPU: la cuantización Q4_K_M está optimizada para inferencia en CPU, adecuada para tareas de generación simple sin requisitos de GPU.
- Filtrado y clasificación de texto conversacional: si el modelo base fue entrenado para diálogo, puede emplearse en tareas de etiquetado o respuesta breve en entornos de bajo coste.
- Evaluación comparativa de cuantizaciones: sirve como referencia para medir la degradación de calidad entre el modelo base y su versión Q4_K_M en tareas concretas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,6-1 GB en Q4_K_M (los 752 millones de parámetros a ~4,5 bits por peso ocupan en torno a 0,45 GB, más overhead de contexto y KV cache).
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; A6000, A100 o H100 no son necesarias para este tamaño, pero se usaron para la cuantización.
- Compatibilidad con GPU de consumo: sí, cabe holgadamente en RTX 3060, RTX 4060, RTX 4090 y GPUs integradas con memoria compartida suficiente.
- Opciones de despliegue: llama.cpp, Ollama, y runners compatibles con GGUF; el tag "endpoints_compatible" sugiere soporte en plataformas de inferencia gestionada.
- Latencia y throughput: no disponibles; en CPU moderna se espera un rendimiento de decenas de tokens por segundo para este tamaño, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| chaski-r2-GGUF | 752 M | no disponible | Apache 2.0 | GGUF Q4_K_M | Hugging Face |
| Qwen2.5-0.5B-Instruct | 494 M | 32 768 | Apache 2.0 | safetensors, GGUF | Hugging Face |
| Llama-3.2-1B-Instruct | 1,24 B | 131 072 | Llama 3.2 Community | safetensors, GGUF | Hugging Face |
| SmolLM2-1.7B-Instruct | 1,71 B | 8 192 | Apache 2.0 | safetensors, GGUF | Hugging Face |

La comparativa se ofrece como referencia de categoría; no se dispone de datos de rendimiento de chaski-r2 que permitan una comparación cuantitativa.

## Limitaciones y advertencias

- Documentación insuficiente: la model card no declara arquitectura, idiomas, contexto ni datos de entrenamiento, lo que impide evaluar su idoneidad sin pruebas empíricas.
- Riesgo de alucinación: no evaluado; en modelos pequeños sin alineación documentada el riesgo suele ser elevado.
- Sesgos conocidos: no documentados; al no publicarse la composición del dataset, no es posible anticipar sesgos de idioma, género o dominio.
- Limitaciones de contexto e idioma: desconocidas; la ausencia de idiomas declarados impide garantizar calidad en castellano u otras lenguas.
- Licencia: Apache 2.0 permite uso comercial y modificación, pero el autor no ofrece garantías ni soporte.
- Producción: sin benchmarks ni evaluación de robustez, no se recomienda su uso en sistemas críticos sin una validación previa exhaustiva.
- Cuantización: Q4_K_M introduce pérdida de precisión respecto al modelo base; no se ha publicado comparación de calidad entre ambos.

## Enlaces

- Repositorio GGUF: https://huggingface.co/SZLHOLDINGS/chaski-r2-GGUF
- Modelo base: https://huggingface.co/SZLHOLDINGS/chaski-r2

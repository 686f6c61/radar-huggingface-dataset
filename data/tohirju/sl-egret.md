# Tohirju/sl-egret

## Resumen

`sl-egret` es un modelo de pesos abiertos publicado por el usuario Tohirju en Hugging Face bajo el identificador `Tohirju/sl-egret`. Los metadatos del Hub indican que se distribuye en formato safetensors y que su arquitectura declarada es `gemma4_unified`, lo que sugiere una implementación derivada o compatible con la familia Gemma 4 de Google. El repositorio ocupa 24,0 GB y los metadatos de pesos completos registran 11.959.730.224 parámetros (aproximadamente 12.000 millones), un tamaño coherente con un modelo denso de la gama de 12B.

El acceso está restringido (gated): es necesario aceptar las condiciones en Hugging Face antes de descargar los pesos. La licencia figura como `other`, sin que la información disponible detalle las cláusulas concretas. No constan descargas ni "likes" en el momento de la consulta, y el pipeline, los idiomas soportados y la model card no están disponibles en la información proporcionada.

Su relevancia radica en ser una variante de pesos abiertos de arquitectura Gemma 4 con acceso controlado, lo que la hace candidata a evaluación en entornos de investigación, pero la ausencia de documentación publicada limita seriamente cualquier valoración de rendimiento o idoneidad para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | gemma4_unified (según tag del Hub) |
| Parametros totales | 11.959.730.224 (~12B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | other (acceso restringido, requiere aceptar condiciones) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La única referencia arquitectónica disponible es el tag `gemma4_unified` de Hugging Face, que apunta a una implementación unificada de la familia Gemma 4. No se dispone de información sobre el número de capas, la dimensión del modelo, el tipo de atención (completa, lineal o híbrida), la presencia de mezcla de expertos ni la configuración de cabezas de atención.

Tampoco hay datos sobre el proceso de entrenamiento: no consta el volumen de tokens utilizados, la composición del dataset, ni si se aplicaron técnicas de ajuste como RLHF, DPO o destilación. Se desconoce igualmente si el modelo parte de un checkpoint oficial de Gemma 4 o si es un ajuste fino, una fusión de pesos o un modelo entrenado desde cero. Cualquier afirmación sobre innovaciones técnicas (decodificación especulativa, atención lineal, ventana deslizante) sería especulativa y no se incluye.

## Capacidades

- Generación de texto: capacidad esperable en un modelo de ~12B de arquitectura tipo transformer, aunque no está documentada.
- Razonamiento y matemáticas: no disponible.
- Generación de código: no disponible.
- Visión: no disponible (el tag `gemma4_unified` no aclara si incluye torre de visión).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible.
- Modo de razonamiento extendido (etiquetas think): no disponible.
- Capacidades de audio: no disponible.

## Casos de uso

- Evaluación comparativa de variantes Gemma 4: el modelo puede utilizarse como punto de comparación frente a checkpoints oficiales de la familia Gemma 4 en tareas de generación de texto, siempre que se obtenga acceso al repositorio y se documente la configuración de inferencia empleada.
- Investigación sobre ajustes finos comunitarios: al tratarse de un checkpoint de ~12B en safetensors, es apto para estudios de reproducibilidad de ajustes finos o fusiones de pesos en entornos académicos con GPU de 24-80 GB.
- Experimentación con cuantización: los pesos safetensors de 24 GB permiten generar versiones GGUF o AWQ/GPTQ para medir la degradación de calidad en cuantizaciones de 4 y 8 bits.
- Servido en infraestructura propia: con acceso concedido, puede desplegarse mediante vLLM o TGI en una GPU A100 40GB o H100 para pruebas de latencia y throughput en cargas internas.
- Benchmarking de pipelines de evaluación: útil como sujeto de prueba en harnesses tipo lm-evaluation-harness para validar que el pipeline de evaluación funciona correctamente antes de aplicarlo a modelos documentados.
- Base para prototipos internos sujetos a revisión legal: dado que la licencia es `other` y el acceso es restringido, solo es razonable usarlo en prototipos internos tras revisar las condiciones aceptadas en el Hub.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: aproximadamente 24 GB de pesos más overhead de activaciones y caché KV, lo que sitúa el requisito práctico en torno a 28-32 GB para contextos moderados.
- VRAM estimada en cuantización de 8 bits: en torno a 12-14 GB de pesos.
- VRAM estimada en cuantización de 4 bits: en torno a 7-9 GB de pesos.
- GPU recomendadas: A100 40GB, H100 80GB o L40S para FP16 con contexto largo; RTX 4090 (24 GB) para FP16 con contexto corto o cuantización de 8 bits; RTX 3090/4080 para cuantización de 4 bits.
- Cabe en GPU de consumo: sí, en RTX 4090 con cuantización de 8 o 4 bits, y en GPUs de 16 GB únicamente con cuantización de 4 bits y contexto reducido.
- Opciones de despliegue: vLLM, TGI y llama.cpp (previa conversión a GGUF); Ollama si se publica una conversión comunitaria. No consta que existan pesos GGUF en el repositorio.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Tohirju/sl-egret | ~12B | no disponible | other (gated) | Restringida, requiere aceptación | Sin model card ni benchmarks publicados |
| Gemma 2 9B (Google) | 9,2B | 8.192 tokens | Gemma Terms of Use | Abierta en Hugging Face | Documentación completa y benchmarks publicados |
| Gemma 2 27B (Google) | 27,2B | 8.192 tokens | Gemma Terms of Use | Abierta en Hugging Face | Mayor tamaño y rendimiento documentado |
| Qwen2.5 14B (Alibaba) | 14,7B | 32.768 tokens (hasta 131K con RoPE) | Apache 2.0 | Abierta en Hugging Face | Licencia permisiva y benchmarks públicos |

La comparativa debe tomarse con cautela: `sl-egret` carece de contexto declarado, benchmarks y documentación, por lo que la única dimensión objetivamente comparable es el número de parámetros.

## Limitaciones y advertencias

- Ausencia total de model card: no hay información sobre datos de entrenamiento, evaluación ni uso previsto, lo que impide auditar sesgos o riesgos.
- Licencia `other` con acceso restringido: es imprescindible revisar las condiciones aceptadas en el Hub antes de cualquier uso comercial; no se garantiza permiso de explotación comercial.
- Riesgo de alucinación: no evaluado; sin benchmarks ni evaluaciones publicadas no puede estimarse su fiabilidad factual.
- Contexto e idiomas desconocidos: no se puede planificar su uso en tareas multilingües ni en conversaciones de contexto largo.
- Repositorio sin tracción: 0 descargas y 0 "likes" en el momento de la consulta, sin señales de mantenimiento comunitario ni soporte.
- Arquitectura `gemma4_unified`: al no existir documentación pública de esa arquitectura, la compatibilidad con frameworks estándar (transformers, vLLM) no está garantizada y puede requerir código específico.
- Fecha de creación futura en los metadatos (2026-08-18): conviene verificar la integridad y procedencia del repositorio antes de su uso en producción.
- No apto para producción sin evaluación propia: la falta de benchmarks y de documentación desaconseja su despliegue en sistemas con usuarios finales.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Tohirju/sl-egret
- No se han encontrado otros enlaces (papers, blogs, repositorios de código o demos) en la información disponible.

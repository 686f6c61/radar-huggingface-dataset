# Xylolabs/Qwen3.5-4B-Uncensored-GGUF

## Resumen

Xylolabs/Qwen3.5-4B-Uncensored-GGUF es una versión cuantizada en formato GGUF del modelo Qwen3.5-4B de Alibaba, publicada por Xylolabs con un proceso de "abliteration" destinado a eliminar las capas de rechazo del modelo original (modelo "uncensored"). El objetivo es ofrecer un modelo de 4B parámetros con menor censura ante peticiones que el modelo base rechazaría, empaquetado para ejecutarse con llama.cpp y otros motores compatibles con GGUF.

El repositorio acumula 26.017 descargas y 5 likes, y se distribuye bajo licencia Apache 2.0, pero con acceso restringido (gated) en Hugging Face: es necesario aceptar las condiciones del autor para descargarlo. El tamaño del repositorio (16,3 GB) indica que incluye varias cuantizaciones del modelo, con pesos base de 4.205.751.296 parámetros.

Su relevancia radica en que permite despliegue local en hardware de consumo de un derivado de Qwen3.5-4B sin filtros de contenido, algo demandado por desarrolladores que trabajan en entornos controlados de investigación o generación creativa, aunque con implicaciones éticas y legales que deben evaluarse antes de usarlo en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (heredada de Qwen/Qwen3.5-4B); detalles internos no disponibles |
| Parametros totales | 4.205.751.296 |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF cuantizado; cuantizaciones concretas no detalladas (el repo de 16,3 GB sugiere múltiples variantes); método imatrix mencionado en tags |
| Idiomas soportados | Ingles (en) segun metadatos |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

La ficha del modelo no documenta la arquitectura interna más allá de estar basada en Qwen/Qwen3.5-4B. Los tags confirman que es un transformer conversacional de 4.205.751.296 parámetros derivado del modelo base mediante una técnica de abliteration o eliminación de direcciones de rechazo en los pesos, lo que da lugar a la variante "uncensored" y "abliterated".

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron procesos de RLHF o DPO adicionales durante la modificación. El tag imatrix indica que la cuantización GGUF se generó con importance matrix, una técnica que reduce la pérdida de calidad en cuantizaciones de baja precisión. No se reportan innovaciones técnicas adicionales en la información proporcionada.

## Capacidades

- Generación de texto conversacional en inglés, con pipeline text-generation.
- Modelo "uncensored"/"abliterated": se reduce la probabilidad de rechazos automáticos en peticiones que el modelo base filtraría.
- Compatible con endpoints de inferencia (tag endpoints_compatible).
- Ejecución local mediante llama.cpp y motores que consumen GGUF.
- Capacidades multilingües: solo inglés documentado.
- Soporte de tool calling, agentes o razonamiento multi-paso: no disponible en la información proporcionada.
- Visión o multimodalidad: no disponible; el modelo se describe únicamente como conversacional de texto.

## Casos de uso

- Investigación sobre alineamiento y censura: usar el modelo para comparar respuestas frente al Qwen3.5-4B original y estudiar cómo cambia el comportamiento tras la abliteration, en entornos controlados.
- Generación creativa sin filtros: escritura de narrativa, guiones o diálogos en los que el modelo base rechazaría temáticas sensibles, ejecutando el modelo en local mediante llama.cpp.
- Despliegue offline en estaciones de trabajo: con 4.205 millones de parámetros cuantizados en GGUF, puede correr en una GPU de consumo o incluso en CPU, útil en entornos sin conectividad.
- Prototipado rápido de chatbots conversacionales en inglés: el modelo es ligero y cabe en hardware modesto, permitiendo iterar sobre prompts y flujos antes de pasar a modelos mayores.
- Evaluación de riesgos de modelos abliterated: servir el modelo en un sandbox para medir tasas de respuestas dañinas y diseñar filtros externos que compensen la falta de alineamiento.
- Pruebas de jailbreak y seguridad: emplear el modelo como referencia de "unfiltered" frente al modelo base en benchmarks de robustez de alineamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: para 4.205 millones de parámetros en GGUF, una cuantización Q4 ocupa aproximadamente 2,4-2,8 GB; Q5 en torno a 3,0-3,3 GB; Q8 alrededor de 4,5 GB. En FP16 serían ~8,4 GB, aunque el repositorio no desglosa qué cuantizaciones incluye.
- GPU recomendadas: cabe con holgura en RTX 3060 12 GB, RTX 4070, RTX 4090; en GPUs de datacenter (A100, H100) se puede usar el modelo como carga pequeña con alta concurrencia.
- Compatibilidad con GPU de consumo: sí, cualquier GPU con ≥4 GB de VRAM para cuantizaciones Q4/Q5, e incluso ejecución parcial o total en CPU vía llama.cpp.
- Opciones de despliegue: llama.cpp (formato nativo GGUF), Ollama, y motores compatibles con GGUF; vLLM y TGI requieren variantes no GGUF, no disponibles en esta información.
- Latencia y throughput: no disponible; el rendimiento dependerá del motor y la cuantización elegida.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Xylolabs/Qwen3.5-4B-Uncensored-GGUF | 4.205.751.296 | No disponible | Apache 2.0 | Gated en HF | GGUF cuantizado, abliterated |
| Qwen/Qwen3.5-4B (base) | ~4B | No disponible | Apache 2.0 | Público | Modelo original alineado |
| Otras variantes abliterated de 4B (p. ej. de Llama 3.1/Mistral 7B) | 4B-7B | Variable | Variable | Variable | No disponible en esta información |

Los datos comparativos de benchmarks entre el modelo y alternativas no están disponibles en la información proporcionada.

## Limitaciones y advertencias

- Modelo "uncensored" por abliteration: puede generar contenido inapropiado, dañino o ilegal sin rechazo, con la responsabilidad legal que ello implica.
- Riesgo de alucinación inherente a modelos de 4B parámetros, potencialmente agravado por la modificación de pesos.
- Solo inglés documentado; el español no está declarado entre los idiomas soportados.
- Licencia Apache 2.0 permite uso comercial del modelo, pero el acceso está restringido (gated) y el usuario debe aceptar las condiciones del autor en Hugging Face.
- La cuantización GGUF introduce pérdida de precisión; no se documentan benchmarks tras cuantizar, por lo que el impacto real no está medido.
- No se documenta la longitud de contexto ni la arquitectura interna; no usar en producción sin validación previa.
- Sesgos: no se dispone de análisis de sesgos del modelo base ni de la variante abliterated en la información proporcionada.
- Antes de usar en producción, verificar que la abliteration no degrade capacidades de razonamiento ni seguridad de integración con herramientas.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3.5-4B-Uncensored-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B

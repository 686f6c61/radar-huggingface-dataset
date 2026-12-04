# woofwoof61/zils-flash-s30c

## Resumen

Zils d3-flash s30c es un checkpoint publicado por el usuario woofwoof61 en Hugging Face que no introduce pesos nuevos: se trata del cuerpo (body) sin modificar del modelo abhinand/Osler-9B, un fine-tune a su vez de vllm-sr/d3-flash. El autor lo presenta como una contribución al pool «d3-flash» de la subred 127 de Zils, un ecosistema de modelos de decisión que ejecuta cada cuerpo con su propia capa de respuesta (readout) fijada por el pool, de modo que este repositorio excluye deliberadamente dicha capa.

El modelo conserva los pesos de lenguaje y visión del original, con 8.392.695.024 parámetros en formato safetensors y un tamaño de repositorio de 16,8 GB, lo que encaja con un transformer denso de aproximadamente 8B en precisión bf16/fp16. La relevancia es acotada: no es un modelo listo para uso general, sino un artefacto intermedio pensado para que los operadores del pool lo evalúen con su propio readout. Para cualquier uso fuera de ese contexto, el punto de partida recomendable es el modelo base original.

La licencia Apache-2.0 se hereda del modelo base, y el autor reconoce explícitamente la autoría de los pesos originales en LICENSE y NOTICE. No hay información publicada sobre datos de entrenamiento, idiomas, benchmarks ni pipeline de inferencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (heredada de abhinand/Osler-9B; detalles no disponibles) |
| Parametros totales | 8.392.695.024 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors, presumiblemente bf16/fp16) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El checkpoint es una copia sin cambios de los pesos de lenguaje y visión de abhinand/Osler-9B, revisión `da01325d23c846f2b8cbc1a11eed74c0cc769ae1`. Ese modelo es a su vez un fine-tune de vllm-sr/d3-flash. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en ninguna de las etapas de la cadena.

La innovación declarada no está en los pesos sino en el mecanismo de despliegue: el pool de la subred 127 de Zils ejecuta cada cuerpo con una capa de respuesta propia y fijada, por lo que el repositorio omite el readout del modelo original. Esto implica que cargar este checkpoint de forma aislada no reproduce el comportamiento del modelo base, ya que falta la cabeza de salida original.

## Capacidades

- Generación de texto y razonamiento: heredadas del modelo base, sin verificación independiente en este repositorio.
- Procesamiento de visión: el autor indica que los pesos de visión se conservan intactos.
- Tool calling y function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible.
- Modo thinking, audio u otras capacidades especiales: no disponible.

## Casos de uso

- Evaluación en el pool d3-flash de Zils: el caso de uso declarado. El cuerpo se carga con el readout fijado por el pool y se compara frente a otros cuerpos de la misma subred.
- Investigación sobre ensembles y model soups: al ser un body sin cabeza, sirve para estudiar cómo distintos readouts se comportan sobre un mismo conjunto de pesos.
- Reproducibilidad de la cadena de fine-tunes: permite auditar la relación entre vllm-sr/d3-flash, abhinand/Osler-9B y este checkpoint.
- Base para fine-tunes propios: al estar en Apache-2.0 y safetensors, puede servir como punto de partida si se reincorpora una cabeza de salida compatible.
- Análisis de pesos y comparación de revisiones: útil para estudiar diferencias entre revisiones del modelo base.
- Docencia sobre ecosistemas de subredes de modelos: ejemplo de artefacto intermedio en un pipeline de evaluación descentralizada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM para inferencia en bf16/fp16: aproximadamente 16,8 GB solo para pesos, más overhead de activaciones y caché KV; en la práctica, 20-24 GB como mínimo.
- VRAM en cuantización de 8 bits: en torno a 8-9 GB; en 4 bits, en torno a 4-5 GB (estimaciones, no verificadas para este checkpoint).
- GPU recomendadas: A100 40 GB, H100, L40S o RTX 4090 (24 GB) para precisión completa.
- GPU de consumo: viable en RTX 4090 en bf16; en RTX 3090/4080 con cuantización.
- Despliegue: vLLM, TGI o llama.cpp una vez generado un GGUF; requiere reincorporar una cabeza de salida compatible con el modelo base.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Estado |
|---|---|---|---|---|
| Zils d3-flash s30c | 8,39B | no disponible | Apache-2.0 | Body sin readout, 0 descargas |
| abhinand/Osler-9B | ~9B (nominal) | no disponible | Apache-2.0 | Modelo base completo |
| vllm-sr/d3-flash | no disponible | no disponible | no disponible | Origen de la cadena de fine-tunes |

No se dispone de datos de rendimiento para establecer una comparación cuantitativa.

## Limitaciones y advertencias

- El repositorio no incluye la capa de respuesta original; cargarlo de forma aislada no reproduce el modelo base.
- Sin descargas ni likes y con fecha de creación posterior a la actual: trazabilidad y mantenimiento inciertos.
- No hay información sobre sesgos, riesgo de alucinación ni comportamiento multilingüe.
- La licencia Apache-2.0 permite uso comercial, pero debe conservarse el aviso de atribución a los autores originales (LICENSE y NOTICE).
- No se han publicado benchmarks; no debe asumirse ningún nivel de rendimiento.
- Para producción, se recomienda partir de abhinand/Osler-9B o de vllm-sr/d3-flash en lugar de este artefacto intermedio.

## Enlaces

- Hugging Face: https://huggingface.co/woofwoof61/zils-flash-s30c
- Modelo base: https://huggingface.co/abhinand/Osler-9B
- Origen de la cadena: https://huggingface.co/vllm-sr/d3-flash

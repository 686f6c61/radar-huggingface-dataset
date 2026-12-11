# skywood/realtrans-hy-mt3-1.8b-onnx-cpu

## Resumen

RealTrans Hy-MT3-1.8B ONNX CPU es una conversión a formato ONNX Runtime GenAI, cuantizada a 4 bits, del modelo de traducción tencent/Hy-MT3-1.8B. La publica el usuario skywood como artefacto listo para inferencia en CPU, orientado específicamente a la aplicación RealTrans, un traductor de voz en tiempo real para Windows escrito en C++ sobre ONNX Runtime. No se trata de un modelo nuevo ni de un ajuste fino: los pesos son los originales de Tencent, únicamente convertidos y cuantizados.

El interés de esta ficha radica en su carácter de artefacto de despliegue: empaqueta un modelo de traducción de 1.8B parámetros en un binario ONNX de 1,25 GB ejecutable en CPU sin GPU, con latencias medidas de 30 a 38 ms por token en un Intel i5-12600KF. Está pensado para escenarios de traducción simultánea o por turnos donde el coste de hardware y la latencia importan más que la calidad máxima alcanzable con modelos mayores.

La información pública es limitada: el repositorio no declara idiomas soportados, no publica benchmarks de calidad y no incluye documentación sobre el entrenamiento del modelo base. Los datos técnicos disponibles provienen de la model card del autor y de los tags del repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base tencent/Hy-MT3-1.8B; detalles de arquitectura no disponibles) |
| Parametros totales | 1.8B (según nombre del modelo base) |
| Parametros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int4 (pesos a 4 bits) |
| Idiomas soportados | no disponible (la model card solo cita direcciones en↔ko, en→ja, en→zh, en→de en las mediciones) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (model.onnx + model.onnx.data), tokenizer.json, genai_config.json, chat_template.jinja |

## Arquitectura y entrenamiento

El modelo base es tencent/Hy-MT3-1.8B, un transformer de 1.8B parámetros especializado en traducción. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. La model card del artefacto no documenta ninguno de estos aspectos.

Esta conversión concreta se generó con el model builder de onnxruntime-genai 0.20.0 usando los parámetros `-p int4 -e cpu`, es decir, cuantización a 4 bits para el execution provider de CPU. No hay ajuste fino ni modificación de los pesos más allá de la cuantización. El tokenizador y la plantilla de chat (`chat_template.jinja`) se mantienen sin cambios respecto al original. El repositorio incluye también una variante CUDA en un repositorio hermano (realtrans-hy-mt3-1.8b-onnx).

## Capacidades

- Traducción automática entre idiomas; las mediciones publicadas cubren en↔ko, en→ja, en→zh y en→de.
- Inferencia en CPU mediante ONNX Runtime GenAI, sin necesidad de GPU.
- Procesamiento por fragmentos: la aplicación de referencia divide las entradas largas en trozos de hasta 150 tokens de origen.
- Construcción de prompt mediante plantilla de chat Jinja, sin mensaje de sistema y con `add_generation_prompt=True`.
- No se documentan capacidades de tool calling, agentes, visión, audio ni modo de razonamiento explícito.

## Casos de uso

- Traducción de voz en tiempo real en Windows: es el caso de uso para el que se construyó el artefacto, integrado en RealTrans; la latencia de 30-38 ms por token en CPU permite subtitulado o interpretación casi simultánea sin GPU.
- Subtitulado de reuniones y videollamadas: el modelo puede traducir por turnos fragmentos de hasta 150 tokens, encajando con la segmentación típica del habla.
- Traducción en equipos de sobremesa sin GPU dedicada: al ejecutarse en el execution provider de CPU, funciona en portátiles y estaciones de trabajo convencionales con 1,25 GB de pesos en disco.
- Aplicaciones de escritorio offline: al no requerir servicio en la nube, encaja en herramientas de traducción local para entornos con requisitos de privacidad o sin conectividad.
- Prototipado y evaluación de pipelines de traducción: sirve para validar arquitecturas de traducción con ONNX Runtime antes de escalar a modelos mayores o a la variante CUDA.
- Traducción de documentación técnica o correos en flujos por lotes pequeños: la cuantización int4 reduce el coste de despliegue en servidores sin acelerador.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (BLEU, COMET, MMLU u otros) en la información disponible. La model card solo incluye mediciones de latencia:

| Direccion | Latencia por token | Hardware |
|---|---|---|
| en↔ko, en→ja, en→zh, en→de | 30-38 ms | Intel i5-12600KF, ONNX Runtime 1.32.0 |

## Requisitos de hardware

- VRAM: no aplica; el artefacto está destinado al execution provider de CPU.
- Memoria RAM estimada: no disponible con precisión; los pesos ocupan 1,25 GB en disco y la inferencia en CPU requiere espacio adicional para activaciones y caché KV.
- GPU recomendadas: ninguna para esta variante; para GPU existe la variante CUDA en realtrans-hy-mt3-1.8b-onnx.
- CPU de referencia: Intel i5-12600KF, con la que se midieron 30-38 ms por token.
- Despliegue: ONNX Runtime GenAI 0.20.0 o superior (mediciones con ONNX Runtime 1.32.0); no se indica compatibilidad con vLLM, llama.cpp, Ollama ni TGI, ya que el formato es ONNX.
- Throughput: no disponible más allá de la latencia por token publicada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| skywood/realtrans-hy-mt3-1.8b-onnx-cpu | 1.8B | no disponible | ONNX int4 (CPU) | Apache 2.0 | Artefacto de despliegue para RealTrans |
| skywood/realtrans-hy-mt3-1.8b-onnx | 1.8B | no disponible | ONNX (CUDA) | Apache 2.0 | Misma conversión para GPU |
| tencent/Hy-MT3-1.8B | 1.8B | no disponible | safetensors (original) | Apache 2.0 | Modelo base sin cuantizar |

No se dispone de datos de rendimiento comparativo entre estas variantes ni frente a otros modelos de traducción, por lo que la comparación se limita a parámetros, formato y licencia.

## Limitaciones y advertencias

- No se han publicado evaluaciones de calidad de traducción; la cuantización int4 puede degradar la fidelidad respecto al modelo original y no hay datos que lo cuantifiquen.
- El repositorio no declara la lista completa de idiomas soportados; las mediciones solo cubren cuatro pares con el inglés como origen.
- No se documenta la longitud de contexto del modelo base, lo que limita el diseño de pipelines con entradas largas; la aplicación de referencia fragmenta a 150 tokens.
- Riesgo de alucinación inherente a los modelos generativos de traducción, especialmente en segmentos ambiguos o con jerga; no hay datos específicos sobre este modelo.
- Sesgos: no disponibles; no se documenta la composición del corpus de entrenamiento del modelo base.
- Licencia Apache 2.0 permite uso comercial, pero el repositorio contiene pesos modificados (convertidos y cuantizados) y conserva el archivo de licencia original de Tencent; conviene revisar los términos del modelo base.
- El artefacto está optimizado para ONNX Runtime GenAI; no es directamente utilizable con otros runtimes sin conversión adicional.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de uso en producción por parte de terceros.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/skywood/realtrans-hy-mt3-1.8b-onnx-cpu
- Modelo base: https://huggingface.co/tencent/Hy-MT3-1.8B
- Variante CUDA: https://huggingface.co/skywood/realtrans-hy-mt3-1.8b-onnx
- Aplicación RealTrans: https://github.com/Daniel-Heo/realtrans
- ONNX Runtime GenAI: https://github.com/microsoft/onnxruntime-genai

# onocloud/onoai-basalt-2.6-pro

## Resumen

Onoai Basalt 2.6 Pro es un ajuste fino (fine-tuning) del modelo Qwen2.5-Coder-7B-Instruct, desarrollado por el usuario onocloud y publicado en Hugging Face bajo licencia Apache 2.0. Se trata de un modelo de generacion de texto orientado a conversacion, derivado especificamente de la version cuantizada en 4 bits de Unsloth (unsloth/Qwen2.5-Coder-7B-Instruct-bnb-4bit), lo que lo vincula directamente a la familia Qwen2.5 de Alibaba.

El modelo hereda la arquitectura transformer decoder-only de Qwen2.5-Coder, con 7.000 millones de parametros y una ventana de contexto de 32.768 tokens en su version original. Su proposito declarado es la generacion de texto conversacional, aunque al partir de un modelo especializado en codigo conserva capacidades de programacion. El ajuste se realizo con Unsloth y la libreria TRL de Hugging Face, segun indica la model card.

La relevancia de este modelo es limitada en el momento de su publicacion: cuenta con cero descargas y cero likes, el repositorio tiene un tamano de 0.0 GB (lo que sugiere que los pesos no estan subidos o el repositorio esta vacio) y la model card es generica, sin documentacion tecnica detallada. Debe evaluarse con cautela antes de cualquier uso en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2) |
| Parametros totales | 7.000 millones (heredados del modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base Qwen2.5-Coder-7B-Instruct soporta 32.768 tokens) |
| Tipos de cuantizacion | no disponible (el modelo base de partida esta en 4 bits, bnb-4bit) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un ajuste fino del Qwen2.5-Coder-7B-Instruct, un transformer decoder-only con atencion causal, normalizacion RMSNorm, activacion SwiGLU y embeddings rotatorios (RoPE). El modelo base incorpora atencion con query-key normalization y sesgo de atencion (QKV bias), caracteristicas propias de la familia Qwen2. La version de partida concreta es la cuantizada en 4 bits mediante bitsandbytes (bnb-4bit) publicada por Unsloth.

El entrenamiento se realizo con Unsloth y TRL, segun la model card, que afirma que el modelo se entreno "2x mas rapido" gracias a estas herramientas. No se especifica el numero de tokens de entrenamiento, la composicion del dataset, si hubo RLHF, DPO o alguna tecnica de alineacion adicional, ni hiperparametros como la tasa de aprendizaje o el numero de epocas. Tampoco se documenta ninguna innovacion tecnica propia mas alla del uso de las herramientas mencionadas.

## Capacidades

- Generacion de texto conversacional en ingles, segun el tag `conversational` y el idioma declarado.
- Generacion de codigo y asistencia en programacion, heredadas del modelo base Qwen2.5-Coder-7B-Instruct.
- Razonamiento matematico y logico basico, heredado del modelo base.
- Soporte de tool calling / function calling: no documentado en la model card, aunque el modelo base Qwen2.5-Coder-Instruct lo soporta.
- Capacidades de agente y razonamiento multi-paso: no documentadas.
- Capacidades multilingues: limitadas al ingles segun la model card; el modelo base soporta varios idiomas, pero este ajuste declara solo `en`.
- Capacidades especiales (thinking mode, vision, audio): no disponibles.

## Casos de uso

- Asistencia conversacional en ingles: el modelo puede mantener dialogos multi-turno en ingles, aunque se desconoce la longitud de contexto efectiva tras el ajuste.
- Generacion de codigo en entornos de desarrollo: al derivar de Qwen2.5-Coder, puede emplearse para autocompletar funciones, generar tests unitarios o explicar fragmentos de codigo en ingles.
- Prototipado rapido de chatbots: su naturaleza conversacional permite integrarlo en demos y pruebas de concepto de asistentes, siempre que se valide su calidad previamente.
- Educacion y tutoria tecnica: puede explicar conceptos de programacion o resolver dudas de sintaxis en ingles.
- Generacion de documentacion tecnica: redaccion de comentarios de codigo y documentacion en ingles a partir de fragmentos de codigo.
- Experimentacion e investigacion: sirve como ejemplo de fine-tuning con Unsloth y TRL para estudiar el proceso, dado que su model card documenta la cadena de herramientas utilizada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma especifica para este ajuste. Como referencia, un modelo de 7.000 millones de parametros en FP16 requiere aproximadamente 14-16 GB de VRAM; en cuantizacion de 4 bits, alrededor de 4-5 GB.
- GPU recomendadas: no documentadas. Por tamano, cabria en GPUs con 16 GB o mas en FP16 (RTX 4090, A100 40GB, H100) y en GPUs de 8 GB en cuantizacion de 4 bits.
- Cabe en GPU consumer: probablemente si, en tarjetas con 8 GB o mas segun cuantizacion, aunque no esta verificado para este ajuste concreto.
- Opciones de despliegue: transformers (libreria declarada), text-generation-inference (tag presente), llama.cpp u Ollama si se generan pesos GGUF (no disponibles en el repositorio).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Onoai Basalt 2.6 Pro | 7.000 M | no disponible | Apache 2.0 | Repositorio sin pesos aparentes (0.0 GB) |
| Qwen2.5-Coder-7B-Instruct | 7.000 M | 32.768 tokens | Apache 2.0 | Publico en Hugging Face, documentado y con benchmarks |
| Qwen2.5-7B-Instruct | 7.000 M | 32.768 tokens | Apache 2.0 | Publico en Hugging Face, documentado y con benchmarks |
| Mistral-7B-Instruct-v0.3 | 7.000 M | 32.768 tokens | Apache 2.0 | Publico en Hugging Face, ampliamente utilizado |

El modelo comparado mas directo es su propio modelo base, Qwen2.5-Coder-7B-Instruct, que ofrece documentacion completa, benchmarks publicados y pesos verificables. Cualquier uso en produccion deberia considerar el modelo base antes que este ajuste sin documentar.

## Limitaciones y advertencias

- Repositorio con 0.0 GB de tamano: los pesos pueden no estar disponibles o el repositorio esta incompleto; verificar antes de descargar.
- Cero descargas y cero likes: no hay evidencia de uso ni validacion por parte de la comunidad.
- Model card generica: no documenta datos de entrenamiento, hiperparametros, evaluacion ni limitaciones.
- Idioma declarado unicamente ingles: no se garantiza un rendimiento adecuado en castellano ni en otros idiomas.
- Riesgo de alucinacion inherente a los modelos de lenguaje de 7.000 millones de parametros, agravado por la falta de evaluacion del ajuste.
- Sesgos conocidos: no documentados; el modelo base Qwen2.5 puede presentar sesgos de sus datos de entrenamiento.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantias ni soporte.
- El ajuste parte de una version cuantizada en 4 bits, lo que puede degradar la calidad respecto al modelo base en precision completa.
- No apto para produccion sin una evaluacion independiente previa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/onocloud/onoai-basalt-2.6-pro
- Modelo base en Hugging Face: https://huggingface.co/unsloth/Qwen2.5-Coder-7B-Instruct-bnb-4bit
- Repositorio de Unsloth: https://github.com/unslothai/unsloth
- Repositorio de TRL: https://github.com/huggingface/trl

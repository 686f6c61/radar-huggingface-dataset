# nishantraj4u/class-1-to-12-ai

## Resumen

`nishantraj4u/class-1-to-12-ai` es un ajuste fino (fine-tuning) del modelo instructivo Qwen2.5-1.5B-Instruct en su variante cuantizada a 4 bits publicada por Unsloth. Lo desarrolla el usuario nishantraj4u y se distribuye en Hugging Face bajo licencia Apache 2.0. Por su nombre, el modelo parece orientado a tareas educativas de nivel escolar (clases de 1.º a 12.º), aunque la model card no documenta el dataset ni el objetivo exacto del ajuste.

Tecnicamente es un transformer decoder-only de la familia Qwen2, con aproximadamente 1.500 millones de parametros, derivado de `unsloth/Qwen2.5-1.5B-Instruct-bnb-4bit` y entrenado con el stack de Unsloth (TRL). El repositorio ocupa 0,1 GB, lo que confirma que se publican pesos cuantizados a 4 bits en formato safetensors.

Su relevancia practica es limitada pero util como ejemplo de fine-tuning ligero y desplegable en hardware de consumo. Al heredar la arquitectura y el tokenizador de Qwen2.5 y mantener la licencia Apache 2.0, puede servir como punto de partida para prototipos educativos o como caso de estudio de pipelines Unsloth + TRL.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen2) |
| Parametros totales | Aproximadamente 1.500 millones (heredados de Qwen2.5-1.5B-Instruct) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (Qwen2.5-1.5B soporta hasta 32.768 tokens en su version original; el dato no se documenta en este ajuste) |
| Tipos de cuantizacion | 4 bits (BNB) en el modelo base; no se documentan otras variantes |
| Idiomas soportados | Ingles (segun la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (cuantizado a 4 bits); repo de 0,1 GB |

## Arquitectura y entrenamiento

El modelo parte de `unsloth/Qwen2.5-1.5B-Instruct-bnb-4bit`, un ajuste de Qwen2.5-1.5B-Instruct cuantizado a 4 bits con bitsandbytes y distribuido por Unsloth. Sobre esa base se ha realizado un fine-tuning con TRL usando las optimizaciones de Unsloth, que el autor presenta como "2x mas rapido" que un entrenamiento estandar. No se especifica si el ajuste fue LoRA/QLoRA o completo, ni el numero de pasos, tokens o epochs.

La model card no aporta informacion sobre el dataset de entrenamiento, su composicion, si hubo etapas de RLHF o DPO adicionales, ni innovaciones tecnicas propias. Tampoco se documentan modificaciones al tokenizador ni a la ventana de contexto respecto al modelo base. Por tanto, las capacidades tecnicas efectivas deben asumirse equivalentes a las del Qwen2.5-1.5B-Instruct de partida, salvo el efecto (no cuantificado ni publicado) del fine-tuning.

## Capacidades

- Generacion de texto en ingles (unico idioma declarado en la model card).
- Heredadas del modelo base Qwen2.5-1.5B-Instruct, susceptibles de ajuste por el fine-tuning: razonamiento, matematicas basicas, generacion de codigo y comprension de instrucciones.
- Soporte de conversacion de un turno y multi-turno segun el esquema de chat del modelo base (no verificado tras el ajuste).
- Soporte de tool calling: no documentado en este ajuste; el modelo base Qwen2.5-Instruct si lo incluye.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingues: restringidas al ingles segun la model card.
- Capacidades especiales (modo thinking, vision, audio): no disponibles.

## Casos de uso

- Prototipos de tutoria escolar en ingles: el modelo, por su nombre y origen educativo, puede usarse para generar explicaciones breves de contenidos de primaria y secundaria en ingles, siempre con supervision humana y evaluacion previa.
- Clasificacion o etiquetado de preguntas escolares: gracias a su tamano reducido (1,5B parametros en 4 bits) puede desplegarse en servidores modestos para tareas de categorizacion de consultas educativas.
- Estudio de pipelines de fine-tuning: sirve como ejemplo reproducible de como ajustar Qwen2.5-1.5B con Unsloth + TRL y publicar el resultado en Hugging Face.
- Despliegue en entornos con recursos limitados: su cuantizacion a 4 bits permite ejecutarlo en GPU de consumo (por ejemplo, RTX 3060 o superiores) para pruebas internas.
- Generacion de borradores de contenido didactico: textos cortos, preguntas tipo test o resumenes, que luego se revisan por docentes.
- Base para comparativas academicas: al estar disponible en safetensors y Apache 2.0, puede incluirse en estudios sobre el impacto del fine-tuning en modelos de 1,5B.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,2-1,5 GB en 4 bits (dado que el repo pesa 0,1 GB en safetensors cuantizados, mas overhead de runtime y KV cache). En 16 bits requeriria aproximadamente 3-4 GB.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para inferencia en 4 bits (RTX 3050, GTX 1660 Super, RTX 3060 o superiores). En entornos de servidor, T4, L4, A10G o A100 son sobredimensionadas pero validas.
- Cabe en consumer GPU: si, en la mayoria de GPUs de gama media con soporte CUDA y bitsandbytes.
- Opciones de despliegue: transformers con bitsandbytes (requerido por la cuantizacion BNB), text-generation-inference si el modelo es compatible, y potencialmente conversiones a GGUF no documentadas. Ollama, vLLM o llama.cpp no han sido verificados con este ajuste.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| nishantraj4u/class-1-to-12-ai | ~1,5B (4 bits) | No disponible | Apache 2.0 | Hugging Face | Fine-tuning educativo no documentado |
| unsloth/Qwen2.5-1.5B-Instruct-bnb-4bit | ~1,5B (4 bits) | Hasta 32.768 tokens (modelo base) | Apache 2.0 | Hugging Face | Modelo base directo, sin fine-tuning adicional |
| Qwen/Qwen2.5-1.5B-Instruct | ~1,5B | Hasta 32.768 tokens | Apache 2.0 | Hugging Face | Modelo oficial en 16 bits |
| Qwen/Qwen2.5-0.5B-Instruct | ~0,5B | Hasta 32.768 tokens | Apache 2.0 | Hugging Face | Alternativa mas ligera |

## Limitaciones y advertencias

- Alucinacion: sin benchmarks ni evaluaciones del fine-tuning, no hay garantia de menor alucinacion que el modelo base 1,5B, que ya es propenso a errores en tareas complejas.
- Sesgos conocidos: no evaluados en este ajuste; hereda los sesgos del corpus de entrenamiento de Qwen2.5.
- Idioma: la model card solo declara ingles; no hay evidencia de rendimiento en castellano.
- Contexto: la longitud de contexto real no se documenta; debe asumirse la del modelo base (32.768 tokens) con incertidumbre.
- Licencia: Apache 2.0 permite uso comercial, pero el modelo base hereda la misma licencia y no hay garantias explicitas de calidad o soporte.
- Produccion: es un modelo de 1,5B cuantizado a 4 bits, con 0 descargas y 0 likes; no debe usarse en produccion sin evaluacion propia, especialmente al ser un fine-tuning sin documentacion de datos.
- Datos de entrenamiento desconocidos: no se puede auditar el contenido usado en el ajuste ni verificar que no contenga informacion proteccionada o sesgada.

## Enlaces

- Hugging Face: https://huggingface.co/nishantraj4u/class-1-to-12-ai
- Modelo base (Unsloth): https://huggingface.co/unsloth/Qwen2.5-1.5B-Instruct-bnb-4bit
- Qwen2.5-1.5B-Instruct oficial: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Unsloth (repositorio): https://github.com/unslothai/unsloth
- TRL: https://huggingface.co/docs/trl

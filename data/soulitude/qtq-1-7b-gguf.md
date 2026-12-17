# Soulitude/QtQ-1.7B-GGUF

## Resumen

QtQ-1.7B-GGUF es un ajuste fino del modelo Qwen3-1.7B de Alibaba, desarrollado por el usuario Soulitude y distribuido en formato GGUF para inferencia local. El modelo se ha entrenado mediante destilacion de conocimiento basada en respuestas (response-based knowledge distillation) a partir de un modelo profesor de gran escala, Qwen3.8-2.4T-A95B, utilizando QLoRA de 4 bits. El nombre QtQ resume el proceso: Qwen3.8-2.4T-A95B-dis**t**ill-**Q**wen3-1.7B.

El objetivo del proyecto es transferir capacidades de razonamiento y generacion de codigo desde un modelo profesor masivo a un estudiante compacto de 1.700 millones de parametros, todo ello con hardware de consumo. Segun la model card, el ajuste completo se realizo en una unica GPU NVIDIA GeForce RTX 5060 Laptop de 8 GB de VRAM en aproximadamente 80 minutos, lo que lo convierte en un ejemplo reproducible de destilacion accesible.

Su relevancia actual radica en que ofrece una alternativa ligera y con licencia Apache 2.0 para despliegues en local, con cuantizaciones GGUF que van desde 1,11 GB (Q4_K_M) hasta 3,45 GB (BF16), compatible con llama.cpp, Ollama y motores similares. No obstante, se trata de un experimento con un conjunto de datos pequeno (9.815 muestras tras filtrado) y sin evaluaciones independientes publicadas frente al Qwen3-1.7B original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen3-1.7B); detalles internos no disponibles en la model card |
| Parametros totales | 1,7 mil millones (segun el nombre del modelo y el modelo base Qwen/Qwen3-1.7B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 4.096 tokens (longitud maxima de entrenamiento; la ventana nativa de Qwen3-1.7B no se especifica en la model card) |
| Tipos de cuantizacion | Q4_K_M, Q8_0, BF16 (archivos GGUF) |
| Idiomas soportados | No disponible (la model card no detalla idiomas; hereda los del modelo base Qwen3-1.7B) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (Q4_K_M de 1,11 GB; Q8_0 de 1,83 GB; BF16 de 3,45 GB) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-1.7B, un transformer decoder-only de 1.700 millones de parametros. Sobre esa base se aplico un ajuste supervisado (SFT) con QLoRA de 4 bits, con rango 16, alpha 32 y dropout 0,0. El entrenamiento uso 8-bit AdamW con weight decay de 0,01, tasa de aprendizaje pico de 1e-4 con planificador coseno y 60 pasos de warmup (aproximadamente el 5 % del total). Se ejecuto 1 epoca con micro-batch de 1 y acumulacion de gradientes de 8, sobre una unica NVIDIA GeForce RTX 5060 Laptop de 8 GB de VRAM, durante unos 80 minutos.

Los datos provienen del dataset Jackrong/Qwen3.8-2.4T-A95B-Distill, con 11.536 ejemplos generados por el modelo profesor Qwen3.8-2.4T-A95B. Se convirtieron al formato ShareGPT conservando solo los turnos `human` y `gpt`, y se filtraron las muestras que superaban los 4.096 tokens segun el tokenizador y la plantilla de chat de Qwen3-1.7B, quedando 9.815 muestras. El filtrado busca preservar las trazas de razonamiento completas junto con la respuesta final. El marco de ajuste fue Unsloth y la conversion, cuantizacion e inferencia se realizaron con llama.cpp.

## Capacidades

- Generacion de texto conversacional en formato multi-turno (pipeline text-generation, etiqueta conversational).
- Razonamiento con modo thinking y modo no-thinking, con parametros de muestreo recomendados distintos para cada uno (temperatura 0,6 y top-p 0,95 en thinking; temperatura 0,7 y top-p 0,8 en no-thinking; top-k 20 y min-p 0,0 en ambos). La model card menciona etiquetas think para delimitar el razonamiento.
- Generacion de codigo: la destilacion se orienta explicitamente a transferir capacidades de codigo y razonamiento del profesor.
- Razonamiento matematico y de varios pasos, derivado de las trazas de razonamiento del dataset de destilacion.
- Capacidades multilingues: no disponibles de forma explicita en la model card; dependen del modelo base Qwen3-1.7B.
- Soporte de tool calling / function calling: no disponible en la model card (no se documenta).
- Soporte de agentes: no disponible en la model card (no se documenta).
- Vision y audio: no disponibles; el modelo es exclusivamente de texto.

## Casos de uso

- Asistente conversacional local en portatil: con la cuantizacion Q4_K_M (1,11 GB) el modelo cabe en GPUs de consumo con 4-8 GB de VRAM y permite mantener conversaciones multi-turno con hasta 4.096 tokens de contexto, adecuado para prototipos y uso personal sin conexion.
- Generacion de codigo en entornos con recursos limitados: al estar destilado desde un profesor orientado a codigo, puede emplearse para autocompletado, explicacion de fragmentos y generacion de funciones sencillas integrado en editores o scripts mediante llama.cpp.
- Razonamiento paso a paso en tareas educativas: el modo thinking con trazas de razonamiento permite usarlo como tutor para problemas de matematicas o logica, siempre con revision humana por el riesgo de alucinacion documentado.
- Despliegue en edge o dispositivos sin GPU dedicada: la version Q4_K_M de 1,11 GB puede ejecutarse en CPU con llama.cpp u Ollama, util para aplicaciones de escritorio o Raspberry Pi de gama alta.
- Evaluacion de pipelines de destilacion: el proyecto sirve como referencia reproducible para investigadores que quieran replicar destilacion QLoRA de un profesor grande a un estudiante de 1.7B en una sola GPU de 8 GB.
- Filtrado y clasificacion de texto en local: con la version BF16 (3,45 GB) se obtiene mayor fidelidad numerica para tareas de etiquetado o resumen en lotes pequenos, evitando enviar datos a la nube.
- Base para ajustes especificos: al tener licencia Apache 2.0 y formato GGUF, puede servir como punto de partida para fine-tuning adicional o cuantizaciones mas agresivas (por ejemplo, Q3 o Q2) en escenarios de muy baja memoria.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que no se han realizado evaluaciones independientes frente al Qwen3-1.7B original.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,5-2 GB con Q4_K_M (archivo de 1,11 GB), 2,5-3 GB con Q8_0 (1,83 GB) y 4-5 GB con BF16 (3,45 GB), incluyendo overhead de contexto y KV cache para 4.096 tokens.
- GPU recomendadas: cualquier GPU con 4 GB o mas de VRAM para Q4_K_M; 6-8 GB para Q8_0 o BF16. El propio autor uso una RTX 5060 Laptop de 8 GB para el entrenamiento, no para inferencia.
- Cabe en GPU de consumo: si, en tarjetas como RTX 3060, RTX 4060, RTX 5060 o superiores; en GPUs integradas o con menos de 4 GB conviene usar Q4_K_M o cuantizaciones menores.
- Opciones de despliegue: llama.cpp (herramienta usada por el autor para conversion y cuantizacion), Ollama, y cualquier runtime compatible con GGUF. Los endpoints compatibles estan indicados en las etiquetas del repositorio.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| QtQ-1.7B-GGUF | 1,7B | 4.096 tokens de entrenamiento | Apache 2.0 | GGUF (Q4_K_M, Q8_0, BF16) | Destilado de Qwen3.8-2.4T-A95B con QLoRA; sin benchmarks publicados |
| Qwen3-1.7B | 1,7B | No disponible en esta ficha | Apache 2.0 | Safetensors y GGUF (via terceros) | Modelo base oficial; referencia directa del ajuste |
| Llama 3.2 1B | 1,23B | 128.000 tokens (segun documentacion publica del modelo) | Llama 3.2 Community License | Safetensors y GGUF | Alternativa ligera de Meta; licencia con restricciones para uso comercial a gran escala |
| Gemma 2 2B | 2,6B | 8.192 tokens (segun documentacion publica del modelo) | Gemma Terms of Use | Safetensors y GGUF | Alternativa de Google con contexto mayor; licencia con condiciones de uso |

La comparativa se limita a datos publicos de los modelos citados; para QtQ-1.7B no hay evaluaciones que permitan afirmar superioridad o inferioridad frente al Qwen3-1.7B original.

## Limitaciones y advertencias

- El ajuste se realizo sobre un conjunto de datos relativamente pequeno (9.815 muestras tras filtrado), lo que limita la generalizacion.
- La longitud de entrenamiento se limito a 4.096 tokens y el rendimiento en secuencias mas largas no se ha evaluado.
- El modelo puede generar razonamientos incorrectos, alucinaciones o codigo no funcional, segun advierte la propia model card.
- La cuantizacion puede afectar a la calidad de generacion y a la precision numerica; se recomienda validar la version Q4_K_M frente a BF16 en tareas criticas.
- No hay evaluaciones independientes publicadas frente a Qwen3-1.7B, por lo que no se puede cuantificar la mejora obtenida con la destilacion.
- En modo thinking se desaconseja la decodificacion greedy para reducir el riesgo de generacion repetitiva.
- Los idiomas soportados no se detallan; el comportamiento multilingue depende del modelo base y no esta verificado.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen3-1.7B y el dataset de destilacion deben revisarse para confirmar compatibilidad en produccion.
- El repositorio ocupa 6,4 GB en total (incluye varias cuantizaciones e imagen), lo que puede ser relevante al descargar en entornos con poco ancho de banda.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Soulitude/QtQ-1.7B-GGUF
- Modelo base Qwen3-1.7B: https://huggingface.co/Qwen/Qwen3-1.7B
- Dataset de destilacion: https://huggingface.co/datasets/Jackrong/Qwen3.8-2.4T-A95B-Distill
- Marco de ajuste Unsloth: https://github.com/unslothai/unsloth
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Recomendaciones de muestreo de Qwen3-1.7B: https://huggingface.co/Qwen/Qwen3-1.7B#best-practices

# shoumenchougou/RWKV7-G1n-2.9B-GGUF

## Resumen

RWKV7-G1n-2.9B-GGUF es una cuantización en formato GGUF del modelo base RWKV-7 "Goose" de 2.900 millones de parámetros, publicada por el usuario shoumenchougou a partir del checkpoint original de BlinkDL (rwkv7-g1). RWKV-7 es una arquitectura de lenguaje autorregresiva sin atención (attention-free), de tipo recurrente, que mantiene un estado recurrente de tamaño constante en lugar de una caché KV que crece con la secuencia. Esto se traduce en un coste de inferencia constante por token generado, mientras que el entrenamiento sigue siendo paralelizable.

El modelo está pensado para inferencia local con Ollama (versión 0.33.2 o superior, con soporte para RWKV-7) y llama.cpp, y se distribuye en varias cuantizaciones (Q4_K_M, Q5_K_M, Q6_K, Q8_0 y FP16). El checkpoint G1n corresponde a una revisión concreta con contexto declarado de 65.536 tokens. Es un modelo base, no un asistente alineado por instrucciones, por lo que puede no seguir instrucciones de forma consistente pese a incluir plantillas conversacionales.

Su relevancia actual radica en que ofrece una alternativa a los transformers con atención para despliegues con memoria acotada y contextos largos, con licencia Apache 2.0 y soporte multilingüe declarado en doce idiomas.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | RWKV-7 "Goose", recurrente sin atención (attention-free), causal-LM |
| Parámetros totales | 2.948.229.120 (2,9B) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 65.536 tokens (según nombre del checkpoint y `num_ctx` del Modelfile) |
| Tipos de cuantización | Q4_K_M, Q5_K_M, Q6_K, Q8_0, FP16 |
| Idiomas soportados | en, zh, fr, es, de, pt, ru, it, ja, ko, vi, ar |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (modelo base original en `.pth`) |

## Arquitectura y entrenamiento

RWKV-7, denominado "Goose", es un modelo de lenguaje causal recurrente que prescinde del mecanismo de atención. En lugar de una caché KV que crece linealmente con la longitud de la secuencia, mantiene un estado recurrente de tamaño fijo, lo que proporciona un tamaño de estado constante y un trabajo de inferencia constante por cada token generado. La propiedad de estado fijo se refiere al estado de secuencia de la arquitectura; el uso total de memoria sigue dependiendo de los pesos seleccionados, el runtime, la configuración de contexto, el tamaño de batch y el backend de hardware. El entrenamiento, según la model card, sigue siendo paralelizable.

El checkpoint G1n deriva del modelo original BlinkDL/rwkv7-g1 (archivo `rwkv7-g1n-2.9b-20261212-ctx65536.pth`, de 5.896.273.469 bytes). La model card no detalla el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO; esa información no está disponible en la documentación proporcionada. El repositorio incluye los pesos cuantizados con sus hashes SHA-256 para verificación de integridad, y el GGUF embebe la plantilla de chat Jinja original (NAS G1n) en `tokenizer.chat_template`.

## Capacidades

- Generación de texto autoregresiva en modo causal-LM (modelo base).
- Interfaz conversacional mediante plantillas (Go Bot en Ollama y plantilla Jinja embebida), aunque al ser un modelo base puede no seguir instrucciones de forma consistente.
- Modo "thinking": el flag `.Think` de Ollama abre la etiqueta think cuando está activo, con soporte para ambos modos de razonamiento según la configuración de la plantilla.
- Soporte multilingüe declarado para doce idiomas: inglés, chino, francés, español, alemán, portugués, ruso, italiano, japonés, coreano, vietnamita y árabe.
- Inferencia local con estado recurrente constante, adecuada para secuencias largas sin crecimiento de la caché KV.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, visión ni audio en la información disponible.

## Casos de uso

- Generación de texto local en equipos de gama media: con la cuantización Q4_K_M (1,79 GiB) el modelo cabe en memoria de sistemas modestos y permite generar texto sin conexión mediante Ollama o llama.cpp, lo que resulta adecuado para prototipos y pruebas en local.
- Procesamiento de documentos largos: el contexto declarado de 65.536 tokens y el estado recurrente de tamaño fijo permiten alimentar documentos extensos sin que la memoria crezca con la longitud de la entrada, útil para resumen o extracción sobre textos largos.
- Experimentación en investigación sobre arquitecturas recurrentes: sirve como banco de pruebas para comparar RWKV-7 frente a transformers con atención en tareas de modelado de lenguaje, gracias a su licencia Apache 2.0 y a la disponibilidad de cuantizaciones.
- Generación multilingüe: al declarar soporte para doce idiomas, puede emplearse en tareas de generación o continuación de texto en entornos multilingües, con la cautela de que es un modelo base y la calidad por idioma no está documentada.
- Despliegue con memoria acotada en producción ligera: el coste constante por token y las cuantizaciones de 2 a 3 GiB permiten integrar el modelo en servicios con presupuesto de VRAM o RAM reducido, siempre que no se requiera un asistente alineado.
- Base para ajuste fino posterior: al ser un modelo base con licencia permisiva, puede servir como punto de partida para tareas específicas mediante fine-tuning, aunque el ecosistema de herramientas para RWKV-7 es más limitado que el de transformers.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia según cuantización: Q4_K_M ~1,79 GiB de pesos; Q5_K_M ~2,08 GiB; Q6_K ~2,39 GiB; Q8_0 ~3,03 GiB; FP16 ~5,53 GiB. El uso total de memoria es superior al tamaño del archivo y depende del runtime, contexto, batch y backend.
- GPU recomendadas: no disponible en la información proporcionada.
- Compatibilidad con GPU de consumo: por tamaño de pesos, las cuantizaciones Q4 a Q8 caben en GPUs de consumo con 4-8 GB de VRAM, aunque el fabricante no confirma backend ni rendimiento concreto.
- Opciones de despliegue: Ollama (versión 0.33.2 o superior con soporte RWKV-7, usando el `Modelfile.ollama` incluido) y llama.cpp (formato GGUF). No se documentan vLLM ni TGI para esta arquitectura.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Arquitectura | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RWKV7-G1n-2.9B-GGUF | 2,9B | 65.536 | Recurrente sin atención (RWKV-7) | Apache 2.0 | GGUF en HF, Ollama, llama.cpp |
| Alternativas de ~3B con atención | no disponible | no disponible | Transformer | no disponible | no disponible |

No se dispone en la información proporcionada de datos de benchmarks ni de especificaciones de modelos comparables de la misma categoría, por lo que la comparación cuantitativa no está disponible.

## Limitaciones y advertencias

- Es un modelo base, no un asistente alineado por instrucciones: aunque las plantillas ofrezcan una interfaz conversacional, puede no seguir instrucciones de forma consistente.
- Riesgo de alucinación inherente a los modelos de lenguaje; no se documentan evaluaciones de fiabilidad.
- No se documentan sesgos conocidos ni evaluaciones de seguridad en la información disponible.
- El soporte multilingüe está declarado para doce idiomas, pero no se aportan métricas de calidad por idioma.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías sobre el comportamiento del modelo en producción.
- El ecosistema de herramientas para RWKV-7 es más reducido que el de transformers; el despliegue requiere Ollama 0.33.2 o superior o llama.cpp con soporte para esta arquitectura.
- La verificación de integridad de los archivos debe hacerse con los hashes SHA-256 publicados antes de usar los pesos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/shoumenchougou/RWKV7-G1n-2.9B-GGUF
- Modelo base: https://huggingface.co/BlinkDL/rwkv7-g1
- Checkpoint original G1n: https://huggingface.co/BlinkDL/rwkv7-g1/blob/e2703625592aac50693ba6fa95d07f03f6ae067d/rwkv7-g1n-2.9b-20261212-ctx65536.pth
- Paper RWKV-7: https://arxiv.org/abs/2503.14456v2
- Repositorio GitHub RWKV-LM: https://github.com/BlinkDL/RWKV-LM
- Sitio web oficial RWKV: https://www.rwkv.com/
- Documentación de la CLI de Hugging Face: https://huggingface.co/docs/huggingface_hub/guides/cli

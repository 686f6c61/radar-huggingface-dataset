# shoumenchougou/RWKV7-G1o-1.5B-GGUF

## Resumen

RWKV7-G1o-1.5B-GGUF es una cuantización en formato GGUF del modelo base RWKV-7 "Goose" de 1.5B parámetros, publicada por el usuario shoumenchougou a partir del checkpoint original de BlinkDL (revisión G1o, con contexto declarado de 65.536 tokens). El modelo emplea una arquitectura recurrente sin atención (attention-free), que mantiene un estado recurrente de tamaño constante en lugar de una caché KV que crece con la secuencia, lo que implica un coste de inferencia constante por token generado.

El paquete incluye cinco archivos GGUF (Q4_K_M, Q5_K_M, Q6_K, Q8_0 y FP16) junto con un `Modelfile.ollama`, pensados para ejecución local con llama.cpp y Ollama (versión 0.33.2 o superior con soporte RWKV-7). Es relevante porque facilita desplegar un modelo recurrente de 1.5B en hardware de consumo con un consumo de memoria predecible y estable, independientemente de la longitud de la conversación.

Se trata de un modelo base, no de un asistente alineado con instrucciones: la model card advierte explícitamente de que puede no seguir instrucciones de forma consistente, aunque incluye plantillas conversacionales (plantilla "Go Bot" y soporte de "etiquetas think").

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RWKV-7 ("Goose"), recurrente y causal, sin atención (attention-free) |
| Parametros totales | 1.527.799.808 (1,5B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 65.536 tokens (según nombre del archivo FP16 y `num_ctx` del Modelfile) |
| Tipos de cuantizacion | Q4_K_M (0,92 GiB), Q5_K_M (1,08 GiB), Q6_K (1,24 GiB), Q8_0 (1,58 GiB), FP16 (2,87 GiB); Q4_K_M, Q5_K_M, Q6_K y Q8_0 con cuantización activation-aware |
| Idiomas soportados | en, zh, fr, es, de, pt, ru, it, ja, ko, vi, ar |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors no disponible en este repositorio) |
| Modelo base | BlinkDL/rwkv7-g1 (checkpoint G1o del 31/12/2026) |
| Librería | rwkv |
| Tamaño del repositorio | 8,3 GB |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

RWKV-7, apodado "Goose", es un modelo de lenguaje causal recurrente que sustituye la atención por autoatención por un estado recurrente de tamaño fijo. Frente a un transformer clásico, cuya caché KV crece linealmente con la longitud de la secuencia, RWKV mantiene un estado constante y un trabajo de inferencia constante por token generado, mientras que el entrenamiento sigue siendo paralelizable. Esta propiedad es la que permite ventanas de contexto largas (aquí 65.536 tokens) sin el crecimiento de memoria asociado a la caché KV.

La revisión G1o corresponde al checkpoint original `rwkv7-g1o-1.5b-20261231-ctx65536.pth` (3.055.444.605 bytes, SHA-256 `6326f7e3...09ca5ccc`). En esta versión GGUF, Q4_K_M, Q5_K_M y Q6_K utilizan embeddings de token en Q6_K, Q8_0 usa embeddings Q8_0 y FP16 se exporta directamente del checkpoint original. No se dispone en la información proporcionada de detalles sobre el número de tokens de entrenamiento, la composición del dataset ni sobre fases de RLHF o DPO.

## Capacidades

- Generación de texto causal en 12 idiomas (inglés, chino, francés, español, alemán, portugués, ruso, italiano, japonés, coreano, vietnamita y árabe).
- Modelo base: no es un asistente alineado con instrucciones; la consistencia al seguir instrucciones puede ser limitada.
- Interfaz conversacional mediante la plantilla "Go Bot" incluida en el `Modelfile.ollama` y la plantilla Jinja embebida en `tokenizer.chat_template`.
- Soporte de dos modos de razonamiento ("thinking modes") según menciona la model card al referirse a la verificación de importación y generación en ambos modos; las etiquetas concretas no se detallan en la información disponible.
- Estado recurrente de tamaño constante, lo que facilita conversaciones de varios turnos con memoria estable.
- No se documentan capacidades de tool calling, function calling, visión, audio ni agentes multi-paso.
- No se documentan resultados de matemáticas ni de generación de código específicos.

## Casos de uso

- Asistentes conversacionales locales: el modelo puede gestionar conversaciones multi-turno en un portátil o equipo de escritorio sin GPU dedicada, usando `num_ctx 65536` con un coste de memoria estable gracias al estado recurrente de tamaño constante.
- Procesamiento de documentos largos en local: con 65.536 tokens de contexto se pueden resumir o analizar contratos, informes o artículos sin fragmentación agresiva, manteniendo un consumo de memoria predecible.
- Generación de texto multilingüe: útil para prototipos que deban cubrir los 12 idiomas listados (por ejemplo, atención al cliente en español, inglés, francés o árabe) sin desplegar varios modelos.
- Aplicaciones embebidas y de borde: el archivo Q4_K_M de 0,92 GiB permite integrar el modelo en dispositivos con 1-2 GB de RAM disponible mediante llama.cpp, con una huella estable durante sesiones largas.
- Competición y experimentación con arquitecturas recurrentes: entorno de pruebas para comparar RWKV-7 frente a transformers de tamaño equivalente en tareas de generación con contexto largo y medir la ventaja en memoria de la caché.
- Base para ajuste fino (fine-tuning): al ser un modelo base bajo licencia Apache 2.0, sirve como punto de partida para especialización en dominios concretos antes de cuantizar a GGUF.
- Chat offline con Ollama: despliegue con `ollama create` y `ollama run` para asistentes internos sin conexión, usando el `Modelfile.ollama` incluido con temperatura 0,96 y top_p 0,9.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/RAM estimada: desde ~1 GB con Q4_K_M (0,92 GiB de archivo), ~1,1 GB con Q5_K_M, ~1,3 GB con Q6_K, ~1,7 GB con Q8_0 y ~3 GB con FP16, más el estado recurrente y buffers de runtime. El tamaño del archivo no garantiza el uso total de memoria.
- GPU recomendadas: no se especifican en la información disponible. Cualquier GPU con 2-4 GB de VRAM es suficiente para las cuantizaciones Q4_K_M a Q8_0; el modelo cabe holgadamente en RTX 3060, RTX 4060, RTX 4090 y GPUs de centro de datos como A100 o H100.
- Consumer GPU y CPU: sí, cabe en prácticamente cualquier GPU de consumo y en CPU; el tamaño reducido lo hace apto también para portátiles sin GPU dedicada.
- Despliegue: Ollama 0.33.2 o superior con soporte RWKV-7 (recomendado con el `Modelfile.ollama` y Q6_K como opción por defecto), llama.cpp. No se documenta vLLM ni TGI en la información disponible.
- Latencia y throughput: no disponibles. La arquitectura recurrente garantiza un trabajo por token constante con independencia de la longitud del contexto.
- Verificación de integridad: SHA-256 de cada archivo GGUF publicado en la model card (por ejemplo, Q6_K: `017d5d80...6592a461`).

## Comparativa con modelos similares

No se dispone de datos comparativos de benchmarks en la información proporcionada. La model card y el repositorio no incluyen resultados frente a modelos de tamaño equivalente (Qwen2.5-1.5B, Llama 3.2 1B o Mamba-1.4B, por ejemplo), por lo que no es posible ofrecer una comparativa cuantitativa rigurosa.

| Aspecto | RWKV7-G1o-1.5B-GGUF | Alternativas de 1-2B con atención | No disponible |
|---|---|---|---|
| Arquitectura | Recurrente sin atención (RWKV-7) | Transformer con atención | No disponible |
| Parámetros | 1,5B | 1-2B (rango habitual) | No disponible |
| Contexto | 65.536 | Variable según modelo | No disponible |
| Licencia | Apache 2.0 | Variable | No disponible |
| Benchmarks | No disponibles | No comparados | No disponibles |

## Limitaciones y advertencias

- Es un modelo base, no un asistente alineado: puede no seguir instrucciones de forma consistente y la model card lo advierte explícitamente.
- Riesgo de alucinación inherente a los modelos de 1,5B sin alineación; las respuestas factuales deben verificarse.
- La propiedad de estado fijo describe el estado de secuencia; el consumo total de memoria depende de los pesos, del runtime, de la configuración de contexto, del tamaño de lote y del backend de hardware.
- El soporte de RWKV-7 en Ollama requiere la versión 0.33.2 o superior; versiones anteriores pueden no importar el modelo correctamente.
- Las cuantizaciones más pequeñas reducen almacenamiento y memoria a cambio de cierta pérdida de calidad de salida.
- La plantilla conversacional 'Go Bot' y las plantillas incluidas proporcionan una interfaz de chat, pero no convierten al modelo en un asistente instruccional fiable.
- El repositorio es un proyecto de terceros (shoumenchougou) derivado de BlinkDL/rwkv7-g1; conviene verificar los hashes SHA-256 antes de usarlo en producción.
- La licencia Apache 2.0 permite uso comercial con las obligaciones habituales de atribución y aviso; no se identifican restricciones adicionales, aunque no se detalla el acuerdo de licencia del checkpoint original en la información disponible.
- No se documentan resultados de seguridad ni de evaluación de sesgos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/shoumenchougou/RWKV7-G1o-1.5B-GGUF
- Modelo base: https://huggingface.co/BlinkDL/rwkv7-g1
- Checkpoint original: https://huggingface.co/BlinkDL/rwkv7-g1/blob/bfad4172c32f2e819e5d03afd160c9ca8ad725f5/rwkv7-g1o-1.5b-20261231-ctx65536.pth
- Repositorio de código RWKV-LM: https://github.com/BlinkDL/RWKV-LM
- Artículo arXiv: https://arxiv.org/abs/2503.14456v2
- Sitio web de RWKV: https://www.rwkv.com/
- Documentación de la CLI de Hugging Face: https://huggingface.co/docs/huggingface_hub/guides/cli

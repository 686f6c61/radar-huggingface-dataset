# xd00x/Neurolenin-2B-GGUF

## Resumen

Neurolenin-2B-GGUF es un ajuste fino en ruso del modelo Qwen/Qwen3.5-2B, publicado por el usuario xd00x en Hugging Face. El modelo está diseñado como una estilización en ruso para conversación de rol (roleplay): responde encarnando a un personaje literario, con un corpus de entrenamiento basado en las Obras Completas de Lenin (5.ª edición, excepto los tomos 28 y 29). El autor advierte explícitamente de que las respuestas sobre acontecimientos contemporáneos son inventadas y no deben usarse como citas de Lenin ni como testimonio histórico.

El modelo tiene 2.390.384.448 parámetros (aproximadamente 2,39 mil millones) y se distribuye exclusivamente en formato GGUF para llama.cpp, con dos cuantizaciones: Q4_K_M (1,57 GB) y BF16 (4,79 GB). El repositorio ocupa 6,4 GB en total. La licencia es Apache 2.0, heredada del modelo base. Su relevancia es limitada y muy específica: es un experimento de estilización lingüística y de rol en ruso sobre un modelo pequeño, no un modelo de propósito general ni un lanzamiento con benchmarks publicados.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3.5-2B; detalles de arquitectura del base no disponibles en la información proporcionada) |
| Parámetros totales | 2.390.384.448 (≈2,39 B) |
| Parámetros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible en la información del modelo; el ejemplo de ejecución usa `-c 4096` |
| Tipos de cuantización | Q4_K_M (1,57 GB) y BF16 (4,79 GB) |
| Idiomas soportados | Ruso (ru) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-2B, un transformer de 2,39 mil millones de parámetros. Sobre el modelo base se aplicó primero un procesamiento de pesos denominado "unveto v2", seguido de un ajuste LoRA de rango 32 sobre 186 proyecciones. El ajuste lingüístico se realizó sobre 3.954 ventanas de 2.048 tokens; el SFT se hizo únicamente sobre respuestas, con 10.350 ejemplos; y el DPO se aplicó sobre 450 pares de preferencias. Los adaptadores se fusionaron en BF16, la matriz de salida se separó de los embeddings y se corrigió mediante "head-fix". La variante Q4_K_M se generó con `llama-quantize`.

El material de entrenamiento procede de las Obras Completas de Lenin (5.ª edición), excluyendo los tomos 28 y 29. Parte de las respuestas de entrenamiento reproduce fragmentos del corpus y el resto se estilizó con ayuda de Swift-Qwen4-35B. El autor indica que el modo de razonamiento está desactivado en la plantilla y que el comportamiento de los mecanismos de seguridad del modelo original se ha modificado. No se dispone de más detalles sobre la composición del dataset, el número total de tokens de entrenamiento ni el proceso de RLHF.

## Capacidades

- Generación de texto en ruso con estilización de personaje literario (roleplay).
- Conversación multi-turno orientada a chat, según la etiqueta `conversational`.
- Respuestas estilizadas a partir de un corpus de obras de Lenin, con advertencia de que los contenidos sobre eventos actuales son inventados.
- Modo de razonamiento desactivado en la plantilla del modelo.
- Solo texto: no se declaran capacidades de visión, audio ni multimodalidad.
- No se documenta soporte de tool calling ni de function calling.
- No se documenta soporte de agentes ni de razonamiento multi-paso.
- El autor indica que requiere un cliente con soporte para `qwen35` (plantilla/arquitectura del modelo base).

## Casos de uso

- Chat de rol en ruso: el modelo encarna a un personaje literario con estilo basado en el corpus de Lenin; adecuado para prototipos de conversación estilizada en ruso, no para consultas factuales.
- Experimentación con ajuste fino LoRA y DPO sobre modelos pequeños: el repositorio documenta el pipeline (unveto v2, LoRA rango 32, SFT, DPO, head-fix) como referencia reproducible para investigadores.
- Evaluación de cuantización GGUF en llama.cpp: permite comparar Q4_K_M (1,57 GB) frente a BF16 (4,79 GB) en un modelo de 2,39 B parámetros.
- Despliegue local en Apple Silicon: el autor verificó la ejecución con `llama-server` en Apple Silicon, lo que lo hace adecuado para pruebas locales sin GPU dedicada.
- Generación de texto creativo en ruso con personajes históricos o literarios, siempre que se asuma que las respuestas no son citas verificadas.
- Base para estudios de sesgo y atribución errónea: el propio autor advierte de posibles errores de atribución y respuestas sesgadas, lo que lo convierte en un caso de estudio sobre riesgos de estilización con corpus históricos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor solo reporta una verificación cualitativa: 100 preguntas en ruso a temperatura 0,85 sin prompt de sistema, en las que todas las respuestas terminaron correctamente y las reglas automáticas no detectaron rechazos típicos, salidas de rol ni mezcla de alfabetos dentro de palabras. El autor aclara que esto no es una verificación de hechos ni una garantía de comportamiento en otras consultas.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,6-2 GB con Q4_K_M (archivo de 1,57 GB) y aproximadamente 4,8-5,5 GB con BF16 (archivo de 4,79 GB), según el overhead del runtime.
- GPU recomendadas: no se especifican en la información proporcionada; por tamaño, cabe en GPUs de consumo con 6-8 GB de VRAM o más (por ejemplo, RTX 3060, RTX 4060, RTX 4090) con Q4_K_M.
- Cabe en GPU de consumo: sí, con la cuantización Q4_K_M; BF16 requiere al menos unos 6 GB de VRAM.
- Opciones de despliegue: llama.cpp (`llama-server`, `llama-quantize`); se requiere un cliente con soporte para `qwen35`. El ejemplo del autor es `llama-server -m neurolenin-2b-Q4_K_M.gguf --host 127.0.0.1 --port 8080 -c 4096 --reasoning off`.
- Latencia y throughput estimados: no disponibles. El autor solo indica que se probó localmente en Apple Silicon, no en teléfono.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| Neurolenin-2B-GGUF | 2,39 B | No disponible (ejemplo con 4096) | Ruso | Apache 2.0 | GGUF | Ajuste de rol en ruso sobre Qwen3.5-2B |
| Qwen/Qwen3.5-2B (base) | 2,39 B | No disponible | No disponible | Apache 2.0 | No disponible | Modelo base sin estilización; comportamiento de seguridad original |
| Otros modelos GGUF de ~2-3 B | No disponible | No disponible | Variable | Variable | GGUF | No se dispone de datos comparables en la información proporcionada |

No se dispone de benchmarks ni de modelos comparables documentados en la información proporcionada más allá del propio modelo base.

## Limitaciones y advertencias

- El autor advierte de que las respuestas sobre acontecimientos contemporáneos son inventadas y no deben usarse como citas de Lenin ni como testimonio histórico.
- Posibles errores de atribución, información inexacta y respuestas sesgadas, según el propio autor.
- El comportamiento de los mecanismos de seguridad del modelo original se ha modificado; no se detalla cómo.
- Solo ruso: no se declara soporte multilingüe.
- Solo texto: sin visión, audio ni multimodalidad.
- Modo de razonamiento desactivado en la plantilla.
- La verificación reportada (100 preguntas) no es una comprobación factual ni garantiza el comportamiento en otros dominios.
- La licencia Apache 2.0 permite uso comercial, pero el contenido generado puede reproducir sesgos o afirmaciones falsas del corpus de entrenamiento.
- Requiere un cliente con soporte para `qwen35`; no se garantiza compatibilidad con runtimes que no reconozcan esa arquitectura.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia comunitaria de uso en producción.

## Enlaces

- Hugging Face: https://huggingface.co/xd00x/Neurolenin-2B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Corpus de entrenamiento (PSS, 5.ª edición): https://leninism.su/works.html
- Licencia: https://huggingface.co/xd00x/Neurolenin-2B-GGUF/blob/main/LICENSE

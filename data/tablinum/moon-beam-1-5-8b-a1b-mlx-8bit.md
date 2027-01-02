# tablinum/Moon-Beam-1.5-8B-A1B-MLX-8bit

## Resumen

Moon-Beam 1.5 (8B-A1B) es un modelo de lenguaje de pesos abiertos de tipo mezcla de expertos (MoE) desarrollado por tablinum, publicado en estado de vista previa (`GRPO-R3`). Parte del checkpoint base Moon-Beam 1.0 (`merged-r2`) y mantiene una arquitectura híbrida denominada `bailing_hybrid`, con 7,89B parámetros totales y aproximadamente 1B de parámetros activos por token, repartidos en 18 capas KDA y 6 capas MLA.

Esta ficha corresponde específicamente a la build MLX de 8 bits con grupo de 64 (`MLX 8-bit g64`) para Apple Silicon, de 8,88 GB. La versión de 8 bits convive con otras variantes del mismo modelo (BF16, GGUF con cabezal MTP, FP8 y MLX Beam Mix de 4/8 bits), lo que facilita desplegarlo en distintos entornos de hardware sin cambiar de familia.

Su relevancia actual radica en que combina un MoE de ~8B totales con solo ~1B activos (inferencia barata), una ventana de contexto amplia y funciones orientadas a agentes, como `Adaptive Swarm` (múltiples candidatos con verificación en navegador y votación) y `RalphLoop`, además de decodificación especulativa con un cabezal MTP en las variantes GGUF. Es un modelo en inglés, con licencia MIT, orientado a generación de texto y conversación, y todavía en fase de vista previa pública.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos híbrida (`bailing_hybrid`): 18 capas KDA + 6 capas MLA, 128 expertos enrutados (top-8) + 1 experto compartido |
| Parametros totales | 7,89B (según model card; el recuento de parámetros del Hub no está verificado) |
| Parametros activos | ~1B por token |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | MLX 8-bit g64 (esta build); existen BF16, FP8 Block-128, GGUF (Q8_0 hasta LB3-IQ1_S-Ultra-Healed) y MLX Beam Mix 4b/8b |
| Idiomas soportados | Inglés (`en`) |
| Licencia | MIT |
| Formato de pesos | MLX en safetensors (8,88 GB; repositorio de 8,9 GB) |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura híbrida de mezcla de expertos (`bailing_hybrid`) que alterna 18 capas KDA y 6 capas MLA, con 128 expertos enrutados mediante top-8 más un experto compartido. Con 7,89B parámetros totales y ~1B activos por token, el coste computacional por token es propio de un modelo de ~1B pese a la capacidad representacional de un ~8B. Se construyó a partir del checkpoint liberado Moon-Beam 1.0 (`merged-r2`).

El checkpoint de vista previa corresponde a la fase denominada `GRPO-R3`, entrenada con GRPO (refuerzo con retroalimentación preferente). La model card reporta una reducción del 31% en tokens por respuesta típica frente a Moon-Beam 1 (mediana de 617 frente a 894) y de 11,488 frente a 16,397 tokens por pregunta en ejecuciones de enjambre. También incluye mejoras específicas de cuantización (Lite-Beam v3, con suavizado de puntos de potencia exactos y "saneado" de expertos en 1 bit) y un cabezal de decodificación especulativa MTP en la capa 24 de 0,55 GB, presente en las builds GGUF.

## Capacidades

- Generación de texto y conversación multi-turno en inglés.
- Razonamiento matemático y de tipo científico evaluado con MATH-500, AIME 24/26 y GPQA Diamond.
- Generación de código y prototipos de interfaz (por ejemplo, la demo Orbit Editions produce una tienda funcional con galería, títulos y precios).
- Modos de razonamiento propios: `RalphLoop` y `Adaptive Swarm` (varias generaciones candidatas, comprobaciones automáticas en navegador y votación).
- Decodificación especulativa mediante cabezal MTP (disponible en las builds GGUF).
- Optimizaciones de cuantización agresivas (GGUF hasta 1 bit con "saneado" de expertos mediante Lite-Beam v3).
- No se documentan capacidades de visión, audio ni tool calling nativo en la información disponible.

## Casos de uso

- Prototipado web y generación de código front-end: la demo incluida genera una tienda web funcional en 22,6 s en un solo pase (Q4_K_M, RTX 4050 Laptop), útil para maquetas y pruebas de concepto.
- Agentes con verificación automática: el modo `Adaptive Swarm` lanza hasta cinco candidatos, los ejecuta en un navegador y vota; sirve cuando la corrección del resultado importa más que la latencia (103,8 s frente a 22,6 s en la demo).
- Razonamiento matemático y científico: los benchmarks reportados con `RalphLoop @ 2K` y `Adaptive Swarm` sobre MATH-500, AIME 24/26 y GPQA Diamond lo orientan a resolver problemas de varias etapas.
- Desarrollo local en Apple Silicon: la build MLX 8-bit (8,88 GB) se integra en el ecosistema MLX y permite inferencia en Macs con memoria unificada amplia.
- Experimentación en investigación con RL y prompts de razonamiento: al ser open-weight y MIT, se puede ajustar con GRPO y reproducir los modos RalphLoop y Adaptive Swarm.
- Evaluación y cuantización extrema en GPU de consumo: las builds GGUF de 2,57 GB (1 bit "saneado") permiten probar el modelo en hardware muy limitado.
- Asistencia conversacional en inglés: la reducción del 31% en tokens por respuesta (617 de mediana frente a 894) abarata conversaciones largas.

## Benchmarks y rendimiento

La model card menciona evaluaciones en MATH-500, AIME 24/26 y GPQA Diamond con `AdaptiveSwarm` y `RalphLoop @ 2K`, además de pruebas retenidas `RLVR RalphLoop` y `W2-Hard` y una prueba pública de la build `LB3-IQ1_S-Ultra-Healed` (2,57 GB). Sin embargo, no se han publicado en la información disponible las cifras numéricas de esos benchmarks, por lo que no se pueden reproducir en tabla.

No se han publicado resultados de benchmarks numéricos en la información disponible.

Resultados medidos en demo (no son benchmarks):
- Generación web en un solo pase: 22,6 s; `Adaptive Swarm` con cinco candidatos, comprobaciones en navegador y votación: 103,8 s (Q4_K_M, llama.cpp b13368, caché KV Q4_0, temperatura 1.0, RTX 4050 Laptop; sin carga de modelo).
- Tokens por respuesta típica: mediana de 617 frente a 894 en Moon-Beam 1 (-31%); en enjambre, 11,488 frente a 16,397 tokens por pregunta.

## Requisitos de hardware

- Build MLX 8-bit (esta ficha): 8,88 GB de pesos; en Macs con memoria unificada se recomienda al menos 12–16 GB de memoria total para cubrir pesos, caché KV y sistema.
- Alternativa MLX Beam Mix 4b/8b: 4,93 GB de pesos (expertos en 4 bits, atención/embeddings en 8 bits), apta para Macs con 8–16 GB de memoria unificada.
- Alternativa GGUF: desde 2,57 GB (1 bit "saneado") hasta 15,80 GB (Q8_0); la demo se ejecutó con Q4_K_M en una RTX 4050 Laptop.
- BF16 completo: 15,81 GB, propio de GPU de 24 GB o superiores (RTX 3090/4090 dentro de datos de modelo; no confirmado en la info).
- FP8 Block-128: 8,43 GB, diseñado para GPUs Hopper/Blackwell (H100, etc.).
- Opciones de despliegue: MLX (Apple Silicon) para esta build; llama.cpp para GGUF; no se documentan recetas de vLLM, TGI u Ollama en la información disponible.
- Latencia y throughput: sin datos oficiales; en la demo descrita, 22,6 s en un pase para una tienda web (Q4_K_M, RTX 4050 Laptop), sin medir tokens/s.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Formatos | Estado |
|---|---|---|---|---|---|---|
| Moon-Beam 1.5 8B-A1B (esta build MLX 8-bit) | 7,89B | ~1B | No disponible | MIT | MLX, BF16, FP8, GGUF | Vista previa (`GRPO-R3`) |
| Moon-Beam 1.0 (`merged-r2`) | ~8B | ~1B | No disponible | MIT (según repositorio base) | BF16 y otros | Checkpoint base |
| inclusionAI/Ling-3.0-tiny (referido por layout FP8) | No disponible | No disponible | No disponible | No disponible | FP8 Block-128 | Referencia de compatibilidad de layout |
| Otros MoE de ~8B activos ~1B | No disponible | No disponible | No disponible | No disponible | No disponible | No se documenta comparación en la info |

La comparativa se limita a las variantes de la propia familia y a Ling-3.0-tiny, que se menciona únicamente como referencia de disposición de tensores FP8.

## Limitaciones y advertencias

- Modelo en estado de vista previa pública (`GRPO-R3`): la API, los pesos y el comportamiento pueden cambiar.
- Solo inglés: la model card declara `en` y no documenta soporte multilingüe.
- Sin cifras de benchmarks numéricos publicadas en la información disponible, pese a mencionarse evaluaciones; la validación independiente está pendiente.
- No se documenta longitud de contexto; es un parámetro crítico para aplicaciones de contexto largo y debe confirmarse antes de producción.
- Licencia MIT: permite uso comercial, pero los archivos base y la model card no incluyen garantías ni declaraciones de evaluación de seguridad.
- Las variantes GGUF de 1 bit ("Ultra-Healed") modifican los expertos y pueden degradar calidad; se recomienda validar tareas concretas.
- La cuantización 8-bit g64 de MLX está pensada para Apple Silicon; en otras plataformas debe usarse BF16, FP8 o GGUF.
- Las etiquetas de razonamiento de los modos RalphLoop/Adaptive Swarm requieren que el servidor admita las etiquetas think si se aplica plantilla de chat.
- No se documenta función de tool calling ni capacidades de visión/audio; no deben asumirse.
- Las medidas de latencia de la demo corresponden a un entorno concreto (Q4_K_M, llama.cpp b13368, RTX 4050 Laptop) y no son extrapolables.

## Enlaces

- Hugging Face (esta build): https://huggingface.co/tablinum/Moon-Beam-1.5-8B-A1B-MLX-8bit
- Versión BF16: https://huggingface.co/tablinum/Moon-Beam-1.5-8B-A1B
- Versión GGUF: https://huggingface.co/tablinum/Moon-Beam-1.5-8B-A1B-GGUF
- Versión FP8: https://huggingface.co/tablinum/Moon-Beam-1.5-8B-A1B-FP8
- Versión MLX Beam Mix: https://huggingface.co/tablinum/Moon-Beam-1.5-8B-A1B-MLX
- Modelo base Moon-Beam 1.0: https://huggingface.co/tablinum/Moon-Beam-8B-A1B
- Demo Orbit Editions (vídeo): https://huggingface.co/tablinum/Moon-Beam-1.5-8B-A1B/resolve/main/assets/orbit-editions.mp4
- Resultados de la demo (CSV): https://huggingface.co/tablinum/Moon-Beam-1.5-8B-A1B/resolve/main/assets/orbit-editions-votes.csv

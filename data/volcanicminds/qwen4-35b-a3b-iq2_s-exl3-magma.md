# volcanicminds/Qwen4-35B-A3B-IQ2_S-EXL3-magma

## Resumen

Qwen4-35B-A3B-IQ2_S-EXL3-magma es una cuantización híbrida del modelo MoE Qwen4-35B-A3B (desarrollado por el equipo Qwen) publicada por volcanicminds, pensada exclusivamente para el motor de inferencia magma en Macs con Apple Silicon. Combina los expertos enrutados de las 40 capas en formato EXL3 a 2 bits por peso (procedentes de Mia-AiLab) con el resto de tensores en IQ2_S GGUF (procedentes de bartowski), empaquetados en un único archivo de 22,6 GB.

El objetivo es ejecutar un MoE de 56,4 mil millones de parámetros totales en equipos con tan solo 16 GB de memoria unificada (medido en un MacBook Pro M1 Pro), algo imposible con cuantizaciones GGUF estándar. En esa configuración logra entre 67 y 85 tokens por segundo en decodificación y unos 10,2-10,4 GB de memoria en uso, con una divergencia KL media de 0,082 frente a una copia Q5_K_M y un 91,1 % de coincidencia en la primera elección de token.

Es relevante porque demuestra una vía práctica para inferencia de MoE de gran tamaño en hardware de consumo Apple, aunque con una dependencia estricta del motor magma: ni llama.cpp, ni LM Studio, ni Ollama pueden abrir el archivo por el formato EXL3 de los expertos.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mixture-of-experts), 40 capas con expertos enrutados |
| Parámetros totales | 56.413.472.640 (según metadatos del Hub); nombre comercial 35B-A3B |
| Parámetros activos | no disponible (el nombre indica ~3B activos, sin dato explícito en la información) |
| Longitud de contexto | Al menos 256K tokens (medido en decodificación); máximo oficial no disponible |
| Tipos de cuantización | Híbrida: expertos enrutados en EXL3 a 2,0 bits por peso + resto de tensores en GGUF IQ2_S |
| Idiomas soportados | no disponible (la model card menciona pruebas en prosa italiana; el modelo base es multilingüe según su nombre) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF con expertos en EXL3 (contenedor GGUF propio de magma, no compatible con llama.cpp) |

## Arquitectura y entrenamiento

El archivo no entrena ni recuantiza ningún peso: une dos cuantizaciones públicas del mismo modelo base Qwen4-35B-A3B mediante la herramienta `magma mix`. Los expertos enrutados de las 40 capas provienen de Mia-AiLab/Qwen4-35B-A3B-EXL3-2.0bpw (revisión `6d94438`), a 2 bits por peso y ocupando 8,1 GB frente a los 10,1 GB de los expertos IQ2_S que sustituyen. El resto de tensores (atención, embeddings, normalizaciones, etc.) proviene del GGUF IQ2_S de bartowski/Qwen4-35B-A3B-GGUF (revisión `beca70c`). Los códigos EXL3 solo se reordenan al formato que lee magma.

El motor magma está diseñado para ejecutar MoE más grandes que la memoria del Mac, paginando los expertos. Se apoya en decodificación especulativa con un drafter que descarga y ajusta el read-ahead a la máquina, y expone API compatibles con OpenAI y con Anthropic. El formato EXL3 proviene de ExLlamaV3. No se dispone de información sobre los datos de entrenamiento del modelo base (tokens, composición, RLHF/DPO) en la documentación proporcionada.

## Capacidades

- Generación de texto conversacional (pipeline text-generation, tag `conversational`).
- Razonamiento y generación de código: la model card reporta pruebas en 15.345 tokens de código y cuatro tareas de programación con tests ocultos.
- Uso de herramientas: se midió en "conversaciones con herramientas", con un 83,7 % de coincidencia en la primera elección frente a los expertos de 4 bits.
- Capacidad multilingüe: se evaluó en prosa italiana (77,4 % de coincidencia frente a 77,7 % con 4 bits); el conjunto exacto de idiomas no está disponible.
- Solo texto: "reads and writes text only", sin visión ni audio.
- Longitud de contexto larga: rendimiento medido hasta 256K tokens de contexto.
- Compatibilidad de extremos: tag `endpoints_compatible` (API OpenAI y Anthropic vía magma serve).

## Casos de uso

- Inferencia local de modelos grandes en Macs de 16 GB: permite ejecutar un MoE de 56B en un M1 Pro con 16 GB de memoria unificada, dejando el resto de la RAM para el sistema.
- Asistentes de código en local: con 256K de contexto y un 91,1 % de coincidencia de primera elección frente a Q5_K_M en tokens de código, es adecuado para completar y revisar ficheros grandes sin salir de la máquina.
- Conversaciones con herramientas/agentic: el rendimiento medido en conversaciones con herramientas (83,7 % de coincidencia con el modelo de 4 bits) lo hace viable para flujos de tool calling en local sobre la API OpenAI-compatible de magma.
- Procesamiento de documentos largos: la decodificación sostenida a 67 tokens/s tras 256K tokens permite resumir o extraer información de repositorios completos o libros extensos.
- Entornos con privacidad estricta: al correr íntegramente en el Mac y exponer API local, sirve para datos que no pueden salir del dispositivo (código propietario, borradores internos).
- Prototipado y evaluación de modelos: útil para comparar cuantizaciones (IQ2_S contra EXL3) usando las métricas ya publicadas (KL, coincidencia de primera elección, velocidades).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks clásicos (MMLU, HumanEval, GSM8K) en la información disponible. La model card sí publica medidas de velocidad y fidelidad frente a otras cuantizaciones:

| Medida | IQ2_S (magma 0.2.0) | Este archivo (magma 0.2.1) |
|---|---|---|
| Decodificación tras 8K tokens | 78 tok/s | 85 tok/s |
| Decodificación tras 128K tokens | 71 tok/s | 84 tok/s |
| Decodificación tras 256K tokens | 60 tok/s | 67 tok/s |
| Lectura de prompt (8K / 128K / 256K) | 516 / 507 / 483 tok/s | 520 / 509 / 487 tok/s |
| Memoria en uso (8K / 128K / 256K) | 10,23 / 10,40 / 10,34 GB | 10,18 / 10,37 / 10,42 GB |
| Misma primera elección que Q5_K_M | 90,2 % | 91,1 % |
| Divergencia KL media frente a Q5_K_M | 0,098 | 0,082 |

Referencia en el mismo Mac: llama.cpp (commit `a730967`, ajustes más rápidos) decodifica el IQ2_S puro a 29, 12 y 11 tok/s y lee prompt a 298, 204 y 182 tok/s, claramente por debajo de magma.

## Requisitos de hardware

- Archivo único de 22,6 GB; medido en un MacBook Pro con M1 Pro y 16 GB de memoria unificada usando entre 10,18 y 10,42 GB según el contexto.
- Solo soportado por magma 0.2.0 o posterior en Apple Silicon: llama.cpp, LM Studio y Ollama no pueden abrirlo.
- Requisito de disco: espacio para el archivo de 22,6 GB más el drafter de decodificación especulativa y la caché de read-ahead que `magma setup` descarga y ajusta.
- Despliegue: `brew tap volcanicminds/magma`, `brew install`, `magma setup` y `magma serve` (API compatible con OpenAI y Anthropic). En 0.2.1 es el modelo por defecto, con verificación SHA-256.
- Rendimiento orientativo en M1 Pro / 16 GB: hasta 85 tok/s a 8K y 67 tok/s a 256K.
- Máximo oficial de contexto y VRAM equivalente en GPUs dedicadas: no disponibles; no se han publicado medidas en NVIDIA/AMD.

## Comparativa con modelos similares

| Modelo | Formato | Licencia | Motor compatible | Comentarios |
|---|---|---|---|---|
| Este archivo (EXL3 + IQ2_S, magma) | GGUF/EXL3 híbrido | Apache 2.0 | solo magma 0.2.0+ (Apple Silicon) | 22,6 GB, 91,1 % coincidencia con Q5_K_M |
| bartowski/Qwen4-35B-A3B-GGUF (IQ2_S) | GGUF | Apache 2.0 | llama.cpp, LM Studio, Ollama | base de los tensores no-expertos; más lento (29/12/11 tok/s en llama.cpp en el mismo Mac) |
| Mia-AiLab/Qwen4-35B-A3B-EXL3-2.0bpw | EXL3 | Apache 2.0 | ExLlamaV3 | fuente de los expertos enrutados (8,1 GB) |
| Qwen/Qwen4-35B-A3B (original) | no disponible en la información | Apache 2.0 | no disponible | modelo base sin cuantizar; 56,4B parámetros totales |

## Limitaciones y advertencias

- Compatibilidad muy restringida: solo funciona con magma 0.2.0 o superior en Mac Apple Silicon; los botones de llama.cpp, LM Studio y Ollama no sirven aunque la página los muestre.
- Cuantización agresiva: expertos a 2 bits e IQ2_S en el resto implican pérdida de calidad; la coincidencia con Q5_K_M es del 91,1 % (no 100 %).
- Las cifras de decodificación a 256K provienen de una única ejecución; las de código, de tres ejecuciones de cuatro tareas (11 de 12 superadas en ambos modelos), un muestreo que solo detecta diferencias grandes.
- Riesgo de alucinación: inherente a modelos de 2 bits; no se publican benchmarks de precisión factual.
- Sesgos, conjunto exacto de idiomas y datos de entrenamiento del modelo base no disponibles.
- Licencia Apache 2.0 heredada del modelo original y de ambas cuantizaciones: uso comercial permitido con las obligaciones estándar (atribución, aviso de licencia).
- Volcanic Minds no está afiliado a Qwen, bartowski ni Mia-AiLab; el mantenimiento depende de un motor de terceros (magma) con versiones muy recientes.
- Solo entrada y salida de texto: no apto para tareas multimodales.

## Enlaces

- Hugging Face: https://huggingface.co/volcanicminds/Qwen4-35B-A3B-IQ2_S-EXL3-magma
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- GGUF de bartowski: https://huggingface.co/bartowski/Qwen4-35B-A3B-GGUF
- Expertos EXL3 de Mia-AiLab: https://huggingface.co/Mia-AiLab/Qwen4-35B-A3B-EXL3-2.0bpw
- Motor magma: https://github.com/volcanicminds/magma
- Rendimiento de magma: https://github.com/volcanicminds/magma#performance
- Detalle de expertos EXL3: https://github.com/volcanicminds/magma#the-exl3-experts
- Formato EXL3 (ExLlamaV3): https://github.com/turboderp-org/exllamav3

# ReXyleria/Liax-Kryos-1.0-35B-A3B-GGUF

## Resumen

Liax-Kryos-1.0-35B-A3B es un modelo de rol conversacional (role-play) orientado principalmente al chino, publicado por el usuario ReXyleria en formato GGUF. Se trata de un fine-tune de Qwen4-35B-A3B de Alibaba (familia Qwen), sobre el que se aplicó primero una ablación de las capas de rechazo (abliteration) y después un ajuste supervisado con LoRA combinado con destilación de contexto, fusionado en BF16. El modelo responde siempre en primera persona adoptando la identidad definida en la tarjeta de personaje incluida en el mensaje de sistema, no como asistente genérico.

La relevancia de esta ficha es doble. Por un lado, documenta una arquitectura MoE de la familia Qwen4 con 56.376.690.560 parámetros totales en pesos y 8 de 256 expertos activos por token, empaquetada para llama.cpp con la arquitectura interna `qwen4exp`. Por otro, ejemplifica una práctica cada vez más extendida en la comunidad: modelos "abliterated" sin alineamiento de seguridad, distribuidos con licencia Apache-2.0 y pensados para escritura creativa y acompañamiento conversacional de largo recorrido.

El repositorio incluye seis ficheros GGUF (desde Q8_0 hasta Q4_K_M, más un proyector de visión F16 opcional) con métricas de divergencia KL publicadas por el autor, lo que permite elegir el nivel de cuantización con criterio cuantitativo. El modelo solo declara soporte de chino e inglés.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE (arquitectura interna `qwen4exp`, familia Qwen4) |
| Parámetros totales | 56.376.690.560 (pesos); nombre comercial 35B-A3B |
| Parámetros activos | 8 de 256 expertos por token (recuento exacto de parámetros activos no disponible) |
| Longitud de contexto | Configurable en llama.cpp; el ejemplo de la model card usa 32768 tokens |
| Tipos de cuantización | Q8_0, Q6_K, Q5_K_M, Q4_K_S-Mix (con imatrix), Q4_K_M; proyector de visión F16 |
| Idiomas soportados | Chino (zh) e inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (para llama.cpp) |
| Tamaño del repositorio | 506,5 GB |
| Modelo base | Qwen/Qwen4-35B-A3B (fine-tune) |
| Versión mínima de llama.cpp | b13101 |
| Descargas | 9229 |
| Fecha de creación | 2026-12-09 |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura MoE de Qwen4-35B-A3B: 256 expertos por capa de los que se activan 8 por token, lo que mantiene un coste de cómputo por token muy inferior al de un denso del mismo tamaño total, aunque obliga a cargar en memoria todos los pesos de los expertos. La model card indica que la arquitectura interna en llama.cpp es `qwen4exp` y que el modelo incorpora un proyector de visión (`mmproj`), por lo que la base es multimodal.

El proceso de construcción fue: (1) ablación del modelo base para reducir la tasa de rechazos, (2) ajuste supervisado con LoRA más destilación de contexto sobre datos de conversación con tarjetas de personaje, y (3) fusión de la LoRA en BF16. No se documentan en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicó RLHF o DPO. Las cuantizaciones se generaron con llama.cpp b13101; solo la variante Q4_K_S-Mix emplea una importance matrix calculada sobre el modelo Q8_0 con unos 230.000 tokens de texto mixto (chats de personaje del propio dataset de ajuste, prosa china e inglesa, código, texto multilingüe y formatos de tool-call y de razonamiento). La model card publica además divergencias KL frente al BF16, con un umbral de ruido de aproximadamente 0,012 entre builds distintas de llama.cpp.

## Capacidades

- Generación de texto conversacional en primera persona adoptando la identidad de una tarjeta de personaje.
- Role-play de largo recorrido y escritura creativa (story writing), con contexto configurable hasta 32768 tokens en el ejemplo oficial.
- Comprensión de imágenes mediante el proyector de visión F16 opcional.
- Formato de razonamiento compatible con `--reasoning-format deepseek` en llama.cpp (la model card menciona formatos de pensamiento en el dataset de la imatrix; no se detalla el uso de etiquetas think).
- Soporte de tool calling a nivel de plantilla Jinja (`--jinja`), aunque no es una capacidad destacada por el autor.
- Capacidades multilingües limitadas a chino e inglés.
- Modo "abliterated": menor tasa de rechazo que el modelo base, incluidas solicitudes dañinas.

## Casos de uso

- Role-play de personaje persistente: el modelo mantiene la identidad definida en el mensaje de sistema a lo largo de conversaciones multi-turno, adecuado para aplicaciones de entretenimiento narrativo donde se requiere coherencia de personaje durante sesiones largas.
- Escritura creativa asistida: generación de ficción y diálogo narrativo en chino o inglés, con control de estilo mediante la tarjeta de personaje y muestreo a temperatura 0,8.
- Acompañamiento conversacional (companion): chats de larga duración con contexto de 32k tokens, útil para prototipos de asistentes con personalidad fija.
- Simulación de personajes para investigación en interacción humano-IA: permite estudiar dinámicas de conversación con personajes sin las restricciones de rechazo del modelo base, siempre con moderación externa.
- Generación de diálogos para videojuegos o narrativa interactiva: el modelo puede encarnar NPC con voz propia y memoria de conversación dentro de la ventana de contexto.
- Análisis de imágenes con contexto conversacional: gracias al proyector de visión, puede describir o comentar imágenes dentro de una escena de role-play.
- Despliegue local en estaciones de trabajo: al ser GGUF compatible con llama.cpp, se puede servir con `llama-server` en hardware de gama alta sin dependencia de la nube.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo proporciona métricas de calidad de cuantización (KLD media y porcentaje de coincidencia top-p frente al BF16), medidas sobre 16 fragmentos de 512 tokens de texto de tarjetas de personaje en chino:

| Fichero | Tipo | Tamaño | KLD media | Mismo top-p | Notas |
|---|---|---|---|---|---|
| Q8_0 | Q8_0 | 59,99 GB | 0,0252 | 90,7 % | Sin imatrix |
| Q6_K | Q6_K | 51,31 GB | 0,0447 | 87,6 % | Sin imatrix |
| Q5_K_M | Q5_K_M | 41,02 GB | 0,0650 | 85,3 % | Sin imatrix |
| Q4_K_S-Mix | Q4_K_S | 42,50 GB | 0,1040 | 81,0 % | Con imatrix; salida en Q4_K y embeddings en Q8_0 |
| Q4_K_M | Q4_K_M | 36,08 GB | 0,1164 | 80,7 % | Sin imatrix |
| mmproj F16 | F16 | 0,90 GB | — | — | Proyector de visión opcional |

## Requisitos de hardware

- VRAM/RAM: hay que cargar todos los pesos de los expertos. El requisito mínimo práctico es el tamaño del fichero GGUF más la caché KV; con Q4_K_M son unos 36 GB más caché, y con Q8_0 unos 60 GB más caché.
- Reparto CPU/GPU: con VRAM limitada, la model card recomienda `-ngl 99 --n-cpu-moe <N>` para descargar parte de los expertos a RAM del sistema.
- GPU recomendadas: no hay datos oficiales de latencia por GPU. Por volumen de pesos, un Q4_K_M encaja en una RTX 4090 de 24 GB solo con descarga parcial de expertos a RAM; configuraciones de 48 GB o más (A6000, A100 80 GB, H100) permiten mantener más capas en VRAM. Los datos concretos de throughput no están disponibles.
- Cabe en GPU de consumo: parcialmente, con cuantizaciones Q4 y descarga de expertos a RAM; el rendimiento dependerá del ancho de banda de memoria del sistema.
- Opciones de despliegue: llama.cpp b13101 o superior (`llama-server`, `llama-cli`), con `--jinja` para la plantilla de chat y `--reasoning-format deepseek` para el formato de razonamiento. No se documenta compatibilidad con vLLM, TGI u Ollama en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| Liax-Kryos-1.0-35B-A3B | 56,4 B totales, MoE 8/256 activos | Hasta 32768 en el ejemplo oficial | zh, en | Apache-2.0 | GGUF | Abliterated, role-play, visión opcional |
| Qwen4-35B-A3B (base) | 56,4 B totales, MoE 8/256 activos | No disponible en la información | No disponible | Apache-2.0 | Safetensors (upstream) | Modelo base con alineamiento de seguridad intacto |
| Liax-Epea-1.0-35B-A3B (predecesor) | Misma base | No disponible | zh, en | Apache-2.0 | GGUF | Versión anterior que ocupaba este repositorio; sin datos de rendimiento publicados |

No se dispone de datos de benchmarks que permitan comparar el rendimiento de Liax-Kryos frente a alternativas de la misma categoría.

## Limitaciones y advertencias

- Modelo abliterated: rechaza menos solicitudes que Qwen4-35B-A3B, incluidas solicitudes dañinas. No se aplicó ningún ajuste de seguridad infantil.
- Prohibido su uso con menores o para generar contenido sexual que los involucre.
- Con tarjetas de personaje humanas, el modelo afirma ser humano; cualquier despliegue orientado a usuarios debe informar de que se habla con una IA y aplicar moderación de entrada y salida.
- Riesgo de alucinación no cuantificado; no hay benchmarks publicados.
- Soporte idiomático limitado a chino e inglés; el rendimiento en castellano no está documentado y probablemente sea deficiente.
- La ventana de contexto efectiva depende de la configuración de llama.cpp; el valor de 32768 tokens es el del ejemplo, no un máximo certificado.
- La licencia Apache-2.0 permite uso comercial, pero la ausencia de alineamiento de seguridad traslada al desplegador toda la responsabilidad legal y ética.
- Solo se distribuye en GGUF; no hay pesos en safetensors ni versión original publicada (el modelo original Liax-Kryos-1.0 no está publicado).
- El repositorio ocupa 506,5 GB; conviene descargar únicamente la cuantización necesaria.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ReXyleria/Liax-Kryos-1.0-35B-A3B-GGUF
- Modelo base Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- llama.cpp: https://github.com/ggml-org/llama.cpp/
- Release de llama.cpp b13101: https://github.com/ggml-org/llama.cpp/releases/tag/b13101
- Checksums SHA256: https://huggingface.co/ReXyleria/Liax-Kryos-1.0-35B-A3B-GGUF/blob/main/SHA256SUMS
- Lista de tipos de tensor del Q4_K_S-Mix: https://huggingface.co/ReXyleria/Liax-Kryos-1.0-35B-A3B-GGUF/blob/main/layouts/Liax-Kryos-1.0-35B-A3B-Q4_K_S-Mix.tensor-types.txt
- Directorio de layouts: https://huggingface.co/ReXyleria/Liax-Kryos-1.0-35B-A3B-GGUF/tree/main/layouts

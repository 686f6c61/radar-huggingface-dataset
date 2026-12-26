# svpak/Qwen4-35B-A3B-Uncensored-STQ-12GB-16GB-Basalt

## Resumen

svpak/Qwen4-35B-A3B-Uncensored-STQ-12GB-16GB-Basalt es un paquete de pesos cuantizados en formato Basalt (STQ, trellis) del modelo Qwen4-35B-A3B en su variante "uncensored" de benthecarman, destinado a inferencia multimodal (imagen-texto-a-texto) en tarjetas NVIDIA Blackwell (RTX 50xx). El modelo es un transformer MoE de 35 000 millones de parámetros totales con 3 000 millones activos (A3B), y este repositorio ofrece tres cuantizaciones: 2,50 bpw para tarjetas de 8 GB, 2,75 bpw para 12 GB y 3,00 bpw para 16 GB.

El trabajo de svpak destaca por su método de construcción: en lugar de recuantizar el modelo completo, parte de los paquetes STQ del modelo base de florian862-art y sustituye únicamente las 100 proyecciones de atención modificadas por la versión uncensored de benthecarman, preservando intactos los expertos enrutados del modelo original. El repositorio incluye visión, dos drafters especulativos y una tabla n-gram de 10,7 GiB que se lee desde SSD, de ahí que los ficheros (24,7 a 26,6 GiB) superen la VRAM requerida.

Es relevante porque permite ejecutar un modelo MoE de 35B con visión y contexto de 131 072 tokens en GPUs de consumo de 8 a 16 GB, con un impacto medible en calidad (KLD entre 0,12 y 0,17 frente a BF16) y con la API compatible con OpenAI de Basalt.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Qwen4-35B-A3B), multimodal imagen-texto-a-texto |
| Parametros totales | 35.000 millones (35B) |
| Parametros activos | 3.000 millones (3B) |
| Longitud de contexto | 131.072 tokens (configurado con `--max-context 131072`) |
| Tipos de cuantizacion | STQ (trellis) a 2,50 bpw / 2,75 bpw / 3,00 bpw; KV cache en nvfp4 (8 GB) o int8 (12/16 GB) |
| Idiomas soportados | ingles (en), ruso (ru), multilingue |
| Licencia | apache-2.0 |
| Formato de pesos | Basalt (`.basalt`), libreria `basalt` |
| Tamano de los ficheros | 24,7 GiB (2,50 bpw) / 25,6 GiB (2,75 bpw) / 26,6 GiB (3,00 bpw) |
| Expertos enrutados en VRAM | 9,52 GiB / 10,46 GiB / 11,40 GiB |
| Tabla n-gram | 10,7 GiB (se lee desde SSD, no ocupa VRAM) |
| Modelo base | benthecarman/Qwen4-35B-A3B-uncensored (via florian862-art/Qwen4-35B-A3B-STQ-Basalt) |
| Descargas | 25.427 |
| Likes | 8 |

## Arquitectura y entrenamiento

La arquitectura subyacente es un transformer de mezcla de expertos (MoE) con 35B parámetros totales y 3B activos por token. No se dispone de información detallada sobre la composición del dataset de entrenamiento, el número de tokens vistos, ni si hubo fases de RLHF/DPO en la información proporcionada.

El proceso de construcción de este repositorio es una sustitución selectiva de tensores: la versión uncensored de benthecarman modifica solo 100 proyecciones de atención, manteniendo los expertos enrutados idénticos al modelo original. svpak aplicó su herramienta `tools/qwen4_attn_swap.py` para reemplazar esos 100 tensores en los paquetes STQ originales de florian862-art. Como control, la misma herramienta aplicada a los tensores originales reprodujo los 100 tensores byte a byte en los tres paquetes; todos los checksums de sección verifican. Los paquetes incluyen visión, dos drafters especulativos (MTP) y la tabla n-gram de 10,7 GiB que se lee desde SSD durante la inferencia.

## Capacidades

- Generación de texto y razonamiento de varios niveles de esfuerzo (`low`, `high`, `xhigh`).
- Generación de código (Python medido en los benchmarks de velocidad).
- Capacidad multimodal imagen-texto-a-texto (visión activada con `--vision dynamic`).
- Soporte de tool calling y tareas agénticas multi-paso (suite de 96 ejecuciones de uso de herramientas).
- Capacidades multilingües con inglés, ruso y otros idiomas.
- Decodificación especulativa con drafters MTP integrados.
- Modo de razonamiento "thinking" con niveles de esfuerzo configurables (las etiquetas think están presentes en la variante uncensored).
- API compatible con OpenAI servida por Basalt.

## Casos de uso

- **Asistente de código en local**: con 423 tok/s en generación de Python (3,00 bpw en RTX 5080) y soporte de tool calling, puede integrarse en un flujo de edición asistida o en un pipeline de revisión de código sin enviar datos a la nube.
- **Agente de uso de herramientas multi-paso**: la suite agéntica de 96 ejecuciones (8 semillas, 67 s y ~21 000 tokens por ejecución) demuestra capacidad para tareas encadenadas con herramientas; adecuado para automatización de tareas sobre APIs locales.
- **Análisis de imágenes con diálogo largo**: la pipeline image-text-to-text con 131 072 tokens de contexto permite conversaciones multi-turno sobre documentos o capturas extensas.
- **Atención al cliente o soporte técnico local**: el contexto de 128K tokens y la API OpenAI-compatible permiten desplegar un asistente de conversación con historial amplio en una RTX 5080 o similar.
- **Generación de contenido en ruso e inglés**: el modelo soporta ambos idiomas con velocidades medidas en historia en ruso (340 tok/s a 3,00 bpw); útil para contenido bilingüe sin depender de servicios externos.
- **Investigación sobre cuantización extrema**: la evaluación de KLD frente a BF16 (0,12 a 0,17) permite usar estos pesos como referencia en estudios de compresión STQ.
- **Prototipado de modelos sin filtros de contenido**: la variante uncensored es adecuada para investigación sobre comportamiento de modelos sin refusal, con las advertencias legales correspondientes.

## Benchmarks y rendimiento

**Velocidad y VRAM en RTX 5080 16 GB (128K contexto, una petición simultánea):**

| Metrica | 2,75 bpw (limitado a ~11 GiB) | 3,00 bpw |
|---|---|---|
| Rechazos, 6 prompts, thinking off | 0 | 0 |
| Rechazos, 6 prompts, esfuerzo `low` | 0 | 0 |
| Suite privada mixta, 45 tareas, `high` | 44 | 42 |
| Suite agéntica, 96 ejecuciones, `xhigh` | no probado | 88 |
| Decodificación, historia en ruso | 221 tok/s * | 340 tok/s |
| Decodificación, código Python | 128 tok/s * | 423 tok/s |
| Decodificación, razonamiento corto | 161 tok/s * | 478 tok/s |
| VRAM pico | 10,9 GiB | 15,1 GiB |

(*) El equipo tenía poca RAM libre; ~1,9 GiB de expertos se leyeron desde SSD y no se repitió la medición.

**Calidad frente a BF16 (Basalt quality suite v2: 417 conversaciones, 205 459 tokens):**

| Paquete | KLD (menor mejor) | Mismo token top | Ratio de perplejidad |
|---|---|---|---|
| 3,00 bpw, este repo | 0,1219 ± 0,0060 | 91,51% | 1,108 |
| 3,00 bpw, stock | 0,1117 ± 0,0055 | 91,95% | 1,093 |
| 2,75 bpw, este repo | 0,1430 ± 0,0069 | 90,72% | 1,136 |
| 2,75 bpw, stock | 0,1334 ± 0,0064 | 91,14% | 1,120 |
| 2,50 bpw, este repo | 0,1734 ± 0,0083 | 89,74% | 1,172 |

**Comparativa 2,50 bpw frente al paquete previo de 2,25 bpw (misma RTX 5080 con 8 400 MiB retenidos):**

| Metrica | 2,50 bpw (este repo) | 2,25 bpw (paquete antiguo) |
|---|---|---|
| KLD frente a BF16 | 0,1734 | 0,3099 |
| Rechazos, 12 respuestas | 0 | 0 |
| Suite privada, 45 tareas, `high` | 43 | 42 |
| Decodificación, ruso | 188 tok/s | 222 tok/s |
| Decodificación, Python | 89 tok/s | 179 tok/s |
| Decodificación, razonamiento | 103 tok/s | 221 tok/s |
| VRAM pico | 7,2 GiB | 7,2 GiB |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- **GPU**: NVIDIA Blackwell (RTX 50xx) obligatoria. Probado en RTX 5080 16 GB.
- **VRAM**: 8 GB (2,50 bpw, pico 7,2 GiB medido), 12 GB (2,75 bpw, pico 10,9 GiB con 4 700 MiB retenidos), 16 GB (3,00 bpw, pico 15,1 GiB).
- **RAM**: 32 GB recomendados; con poca RAM libre los expertos se leen desde SSD y la velocidad cae drásticamente.
- **Almacenamiento**: SSD NVMe recomendado (los ficheros son de 24,7 a 26,6 GiB por la tabla n-gram de 10,7 GiB).
- **Cabe en GPU de consumo**: sí, en RTX 5070 Ti / 5080 (16 GB) de forma nativa; en 12 y 8 GB con expertos parcialmente en RAM.
- **Despliegue**: servidor Basalt (`basalt serve`, API compatible con OpenAI); requiere Basalt ≥ v0.7.3 (v0.10.0 probado en 12/16 GB, v0.7.3 en 8 GB).
- **Latencia/throughput**: 340-478 tok/s en 3,00 bpw; 128-221 tok/s en 2,75 bpw con RAM escasa (ver tabla de benchmarks).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Este repo (svpak, 3,00 bpw) | 35B MoE / 3B activos | 131 072 | apache-2.0 | Hugging Face, formato Basalt | Vision, uncensored, RTX 50xx |
| florian862-art/Qwen4-35B-A3B-STQ-Basalt | 35B MoE / 3B activos | 131 072 | apache-2.0 | Hugging Face, formato Basalt | Paquete stock sin uncensored |
| benthecarman/Qwen4-35B-A3B-uncensored | 35B MoE / 3B activos | no disponible | no disponible | Hugging Face | Modelo fuente uncensored, sin cuantizar a 2,5-3 bpw en este repo |
| svpak/Qwen4-35B-A3B-Abliterated-STQ-2.25bpw-8GB-Basalt | 35B MoE / 3B activos | no disponible | apache-2.0 | Hugging Face, Basalt | Más rápido con poca RAM, pero KLD 0,3099, más lejos del original |

No se dispone de comparación con modelos de otros fabricantes en la información proporcionada.

## Limitaciones y advertencias

- El modelo es "uncensored": se eliminan filtros de rechazo, lo que implica riesgo de generar contenido dañino o inapropiado y responsabilidad total del operador.
- Riesgo de alucinación inherente a los modelos de lenguaje; no se han publicado evaluaciones de factualidad en la información disponible.
- La cuantización a 2,50-3,00 bpw introduce degradación medible frente a BF16 (KLD 0,12-0,17, ratio de perplejidad hasta 1,17).
- Requiere GPU NVIDIA Blackwell (RTX 50xx); no funciona en tarjetas anteriores ni en otros fabricantes con este formato.
- El rendimiento depende críticamente de la RAM libre: con poca RAM los expertos se leen desde SSD y la velocidad cae hasta 3-4 veces (128 vs 423 tok/s en Python).
- No probado en tarjetas reales de 8 GB ni de 12 GB; el 2,75 bpw se probó en RTX 5080 con VRAM retenida.
- La suite agéntica no se probó en los paquetes de 2,50 y 2,75 bpw.
- La tabla n-gram de 10,7 GiB debe residir en SSD; sin SSD NVMe la inferencia será lenta.
- Licencia apache-2.0 en los pesos, pero al ser una modificación "uncensored" del modelo fuente, conviene verificar la compatibilidad de licencias y el cumplimiento legal en uso comercial.
- Solo se han confirmado inglés y ruso como idiomas evaluados; el soporte multilingüe no está cuantificado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/svpak/Qwen4-35B-A3B-Uncensored-STQ-12GB-16GB-Basalt
- Modelo fuente uncensored: https://huggingface.co/benthecarman/Qwen4-35B-A3B-uncensored
- Paquetes stock de referencia: https://huggingface.co/florian862-art/Qwen4-35B-A3B-STQ-Basalt
- Paquete previo de 2,25 bpw: https://huggingface.co/svpak/Qwen4-35B-A3B-Abliterated-STQ-2.25bpw-8GB-Basalt
- Servidor Basalt: https://github.com/jesdga95/basalt
- Perfil del autor: https://huggingface.co/svpak

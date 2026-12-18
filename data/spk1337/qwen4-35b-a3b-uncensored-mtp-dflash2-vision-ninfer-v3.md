# SPK1337/Qwen4-35B-A3B-Uncensored-MTP-DFlash2-Vision-NInfer-v3

## Resumen

Qwen4-35B-A3B-Uncensored-MTP-DFlash2-Vision-NInfer-v3 es una conversión comunitaria, realizada por SPK1337, del checkpoint Heretic de Qwen4-35B-A3B (una variante MoE de 35.000 millones de parámetros totales con 3.000 millones activos) al formato propietario NInfer v3, optimizado para inferencia local en una única RTX 4090 de 24 GB. No es una versión oficial de Qwen: se trata de un derivado cuantizado y "abliterated" (sin las capas de rechazo del modelo original) que conserva el proyector de visión en BF16, el módulo MTP nativo y un borrador DFlash2 Q8_0 para decodificación especulativa.

El artefacto principal (UD-IQ3_S) ocupa 19,73 GB y requiere una tabla Engram IQ4_NL separada de 11,52 GB, lo que permite ejecutar el modelo completo con offloading de expertos a RAM del host. El autor reporta hasta 319,2 tokens/s de decodificación en una RTX 4090 con prompts cortos y 238,4 tokens/s con 200.000 tokens reales de contexto, además de 9.560 tokens/s de prefill a 200K. Su relevancia radica en demostrar que un MoE de 35B con contexto de 204.800 tokens puede servirse en hardware de consumo mediante decodificación especulativa y gestión agresiva de memoria.

La ficha se basa únicamente en la información publicada en la model card y los metadatos de Hugging Face; muchos datos técnicos del modelo base (entrenamiento, benchmarks de calidad, idiomas) no están disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (según nomenclatura A3B del checkpoint base) con módulo MTP y proyector de visión |
| Parametros totales | 35B (según nombre del checkpoint) |
| Parametros activos | 3B (según nombre del checkpoint) |
| Longitud de contexto | Hasta 204.800 tokens (configuración de servidor de ejemplo); probado con 200.000 tokens reales |
| Tipos de cuantizacion | UD-IQ3_S (artefacto principal), SMX3_XL (variantes heredadas), tabla Engram IQ4_NL, borrador DFlash2 Q8_0, KV cache INT8 |
| Idiomas soportados | No disponible |
| Licencia | Other / mixed-component-licensing (licencia mixta por componentes) |
| Formato de pesos | .ninfer (formato propietario de NInfer); el modelo base en Hugging Face está en GGUF |

## Arquitectura y entrenamiento

El modelo base es un Qwen4-35B-A3B, un transformer de mezcla de expertos con 35.000 millones de parámetros totales y 3.000 millones activos por token. Sobre ese checkpoint, la cadena de derivación es: el checkpoint Heretic (synthetic0x/Qwen4-35B-A3B-Heretic, revisión cfb94864) fue recuantizado por SPK1337 usando los tipos por tensor y la matriz de importancia de unsloth/Qwen4-35B-A3B-GGUF (revisión 85a51187), con coincidencia de 912/912 nombres, formas y tipos de tensor. El autor indica explícitamente que no realizó entrenamiento adicional ni abliteration: el carácter "uncensored" proviene del checkpoint Heretic original.

La conversión incluye el módulo MTP (multi-token prediction) nativo del modelo, un proyector de visión en BF16 y un borrador DFlash2 Q8_0 derivado de RadixArk/Qwen4-35B-A3B-Dflash2 para decodificación especulativa. El runtime NInfer v0.1.15 añade offloading de expertos al host, caché de expertos configurable (12.000 MiB en los benchmarks), tabla Engram en RAM y KV cache en INT8. No se dispone de datos sobre el número de tokens de entrenamiento, composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto en modo chat y modo "thinking" (etiquetas think), con soporte de salida estructurada (`--structured-output`).
- Razonamiento multi-paso y modo de pensamiento activable, medido en el benchmark de codificación con thinking activado.
- Generación de código: el autor reporta 314,2 tokens/s en un prompt de codificación con thinking activado.
- Capacidades de visión mediante el proyector BF16 incluido en el artefacto (calidad de visión no verificada según el propio autor).
- Decodificación especulativa con dos mecanismos: MTP nativo (K2/K3) y borrador DFlash2 (K4/K6).
- Contexto largo: probado con 200.000 tokens reales de prompt dentro de un límite de 204.800.
- Servidor HTTP local con API compatible con inferencia de texto (`ninfer-serve`), concurrencia configurable (1 en el ejemplo).
- Soporte multilingüe: no disponible en la información publicada.

## Casos de uso

- **Asistente de código local en una RTX 4090**: con 314,2 tokens/s en prompts de codificación y modo thinking, el modelo puede usarse como copiloto o generador de código en un equipo de desarrollo con una sola GPU de consumo, sin depender de APIs externas.
- **Análisis de repositorios y documentos largos**: el contexto efectivo de 200.000 tokens permite pasar ficheros completos, logs extensos o documentación técnica en una sola petición; el prefill de 9.560 tokens/s a 200K hace viable el procesamiento de entradas muy largas.
- **Servidor de inferencia personal con API HTTP**: `ninfer-serve` expone un endpoint local con salida estructurada y concurrencia configurable, adecuado para integrar el modelo en scripts, agentes o herramientas internas de automatización.
- **Procesamiento de documentos con imagen**: el proyector de visión BF16 permite tareas de descripción de imágenes o extracción de información de capturas y escaneos, aunque el autor advierte de que la calidad de visión no está verificada.
- **Generación de resúmenes con contexto masivo**: los benchmarks incluyen prompts de resumen de 8.000 y 32.768 tokens donde MTP K2 rinde mejor (260,2 y 243,7 tokens/s), útil para resumir informes o hilos de conversación largos.
- **Prototipado de agentes con razonamiento extendido**: el modo thinking y la salida estructurada permiten construir flujos de razonamiento multi-paso con formato de respuesta controlado, siempre que se acepte la ausencia de garantías de calidad del autor.
- **Investigación sobre decodificación especulativa**: el artefacto incluye dos mecanismos de draft (MTP y DFlash2) con resultados comparativos publicados, lo que lo convierte en un banco de pruebas para estudiar el compromiso entre velocidad y longitud de contexto.

## Benchmarks y rendimiento

El autor publica una matriz de velocidad de decodificación (tokens/s) medida con NInfer v0.1.12 Stable, RTX 4090, Ryzen 9 9950X3D, 64 GB DDR5, Windows, KV INT8, caché de expertos de 12.000 MiB, expertos en host, tabla IQ4_NL en RAM, prefill chunk 1024, greedy y una ejecución por celda. Son longitudes de prompt reales, no techos configurados.

| Tokens reales de prompt | MTP K2 | MTP K3 | DFlash2 K4 | DFlash2 K6 |
|---:|---:|---:|---:|---:|
| 133 | 267,6 | 263,5 | 307,3 | **319,2** |
| 8.000 | **260,2** | 253,3 | 241,8 | 243,9 |
| 32.768 | **243,7** | 235,5 | 235,0 | 206,5 |
| 65.130 | 220,6 | 221,3 | 237,4 | **248,5** |
| 128.000 | 242,1 | 234,6 | 256,5 | **267,4** |
| 200.000 | 230,3 | 211,9 | 233,7 | **238,4** |
| 132 (codificación, thinking on) | 279,0 | — | — | **314,2** |

Datos adicionales reportados: DFlash2 K6 alcanzó 9.560 tokens/s de prefill a 200K; el SHA256 de salida coincidió entre modos especulativos para el mismo prompt y ajuste de thinking. El autor advierte de que estos resultados no establecen calidad de respuesta, estabilidad con 204.800 tokens completamente ocupados, calidad de visión ni rendimiento sostenido en agentes. No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- **VRAM**: el artefacto UD-IQ3_S ocupa 19,73 GB y la tabla Engram IQ4_NL 11,52 GB; con offloading de expertos al host y caché de 12.000 MiB, el conjunto cabe en una RTX 4090 de 24 GB.
- **RAM del sistema**: el autor recomienda 64 GB de RAM del host (los benchmarks se midieron con 64 GB DDR5).
- **GPU recomendadas**: RTX 4090 (24 GB) es el objetivo declarado y probado; el runtime NInfer v0.1.15 soporta SM89 nativo con CUDA 12.9/13.4 en Windows y Linux. No hay datos para A100, H100 u otras GPU.
- **Consumer GPU**: sí, en RTX 4090; no se documenta compatibilidad con GPUs de menor VRAM.
- **Despliegue**: runtime NInfer v0.1.15 (binario `ninfer-serve.exe`), con opciones de contexto máximo, concurrencia, chunk de prefill, borrador especulativo, residencia de expertos y KV en INT8. No se menciona soporte de vLLM, llama.cpp, Ollama ni TGI para este formato .ninfer.
- **Latencia y throughput**: decodificación de 206,5 a 319,2 tokens/s según longitud de prompt y modo especulativo; prefill de 9.560 tokens/s a 200K. El autor indica que las cifras son históricas y específicas del artefacto, no afirmaciones de velocidad de v0.1.15.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (NInfer v3, UD-IQ3_S) | 35B totales / 3B activos | 204.800 (200K probado) | 238-319 tok/s decode en RTX 4090; sin benchmarks de calidad | Other / mixed-component-licensing | Hugging Face, formato .ninfer |
| synthetic0x/Qwen4-35B-A3B-Heretic-GGUF (base) | 35B / 3B | No disponible | No disponible | No disponible | Hugging Face, GGUF |
| unsloth/Qwen4-35B-A3B-GGUF | 35B / 3B | No disponible | No disponible | No disponible | Hugging Face, GGUF |
| RadixArk/Qwen4-35B-A3B-Dflash2 | 35B / 3B | No disponible | No disponible | Sin licencia explícita según el autor | Hugging Face |

La comparativa se limita a los artefactos citados en la model card; no hay datos de calidad ni de velocidad de los modelos base en la información proporcionada.

## Limitaciones y advertencias

- **Calidad no verificada**: el autor indica explícitamente que los benchmarks miden velocidad y no establecen calidad de respuesta, calidad de visión ni rendimiento sostenido en agentes.
- **Estabilidad a contexto máximo**: no se ha establecido la estabilidad con 204.800 tokens completamente ocupados; hay que reservar espacio para los tokens generados dentro del límite.
- **Modelo "uncensored"**: el checkpoint Heretic ha eliminado las capas de rechazo del modelo original; esto implica mayor riesgo de generar contenido inapropiado o dañino y sesgos no auditados.
- **Licencia mixta**: la licencia es "other" con nombre "mixed-component-licensing"; el autor señala que, a 5 de diciembre de 2026, el repositorio fuente de DFlash2 no especifica una licencia explícita. Es necesario revisar los términos de cada componente antes de uso comercial.
- **Formato propietario**: los pesos están en .ninfer, no en safetensors ni GGUF; solo son utilizables con el runtime NInfer, lo que limita la portabilidad y la integración con ecosistemas estándar.
- **Runtime no verificado**: el autor advierte de que los archivos publicados de v0.1.15 no han sido probados de forma independiente en GPU, aunque el código fusionado pasó pruebas locales.
- **Idiomas**: no hay información sobre idiomas soportados.
- **Alucinación y sesgos**: no se han publicado evaluaciones de sesgo ni de tasa de alucinación.
- **Configuración de servidor propuesta**: la configuración de `ninfer-serve` es una propuesta basada en mediciones de CLI, no una carga de servidor y visión plenamente cualificada.

## Enlaces

- Hugging Face: https://huggingface.co/SPK1337/Qwen4-35B-A3B-Uncensored-MTP-DFlash2-Vision-NInfer-v3
- Proyecto NInfer RTX 4090: https://github.com/spk-c/ninfer-all-rtx4090
- Release NInfer v0.1.15 Stable: https://github.com/spk-c/ninfer-all-rtx4090/releases/tag/rtx4090-v0.1.15
- Guía de configuración de Qwen4: https://spk-c.github.io/ninfer-all-rtx4090/qwen4.html
- Modelo base Heretic: https://huggingface.co/synthetic0x/Qwen4-35B-A3B-Heretic
- Modelo base Heretic GGUF: https://huggingface.co/synthetic0x/Qwen4-35B-A3B-Heretic-GGUF
- Referencia de cuantización Unsloth: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Borrador DFlash2: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Builds Heretic V2 (Unsloth): https://huggingface.co/SPK1337/Qwen4-35B-A3B-Uncensored-Unsloth-NInfer-v3
- Notas de benchmarks V2: https://huggingface.co/SPK1337/Qwen4-35B-A3B-Uncensored-Unsloth-NInfer-v3/blob/main/BENCHMARKS-V2.md
- Resultados estructurados de benchmarks: https://huggingface.co/SPK1337/Qwen4-35B-A3B-Uncensored-MTP-DFlash2-Vision-NInfer-v3/blob/main/benchmarks-ud-iq3_s-200k.json

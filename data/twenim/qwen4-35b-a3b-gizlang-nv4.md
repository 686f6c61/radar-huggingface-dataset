# twenim/Qwen4-35B-A3B-Gizlang-NV4

## Resumen

Qwen4-35B-A3B-Gizlang-NV4 es una conversión cuantizada del modelo Qwen4-35B-A3B de Qwen (Alibaba), publicada por el usuario twenim en Hugging Face. Se trata de un modelo de lenguaje multimodal de arquitectura MoE (Mixture of Experts) con 35.000 millones de parámetros totales y 3.000 millones activos por token, lo que permite una inferencia rápida en una sola GPU a pesar del tamaño total. El modelo procesa texto e imágenes (pipeline image-text-to-text) y está orientado a conversación, tool calling y agentes.

La conversión emplea el formato de pesos propietario de Vok (motor de IA local), con cuantización NV4/FP4 de 4 bits para los expertos y 8 bits para el resto de capas. No es cargable directamente por transformers, vLLM, SGLang ni llama.cpp: requiere el runtime `vok >= 0.4.16`. Se distribuye en tres ramas (fp4, cb3 y fp8) con tamaños de descarga de 35,28 GB, 23,34 GB y 49,79 GB respectivamente.

Su relevancia actual radica en que demuestra que un MoE de 35B puede ejecutarse en GPUs de consumo (desde 8 GB de VRAM con 32 GB de RAM, y más rápido desde 24 GB) gracias a la cuantización agresiva combinada con decodificación especulativa (DFlash-2 y MTP).

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE (transformer con mezcla de expertos) |
| Parámetros totales | 35B (35.000 millones) |
| Parámetros activos | 3B (3.000 millones) por token |
| Longitud de contexto | No disponible de forma explícita; las configuraciones de Vok muestran contextos operativos de 8.192 a 65.536 tokens |
| Tipos de cuantización | 4-bit FP4 (expertos) + 8-bit (resto) en rama fp4; 3-bit (expertos) + 4-bit (resto) en rama cb3; 8-bit completo en rama fp8 |
| Idiomas soportados | inglés, chino, coreano, japonés, multilingüe |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors con layout Vok (no compatible con transformers, vLLM, SGLang ni llama.cpp) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer con arquitectura de mezcla de expertos (MoE): 35.000 millones de parámetros totales de los cuales solo 3.000 millones se activan por token, lo que reduce el coste computacional de inferencia. La conversión añade un codificador visual (`visual.safetensors`, 893 MB) para capacidades de visión-lenguaje. Incluye además cabezales de decodificación especulativa: DFlash-2 (409 MB, por defecto) y MTP (872 MB, opcional), que predicen varios tokens por adelantado y son verificados por el modelo principal, aumentando el throughput sin degradar la calidad.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en la información proporcionada. La cuantización NV4/FP4 reduce los expertos a 4 bits mientras mantiene el resto de capas en 8 bits; la rama cb3 baja los expertos a 3 bits con menor calidad de respuesta.

## Capacidades

- Generación de texto conversacional multi-turno.
- Razonamiento, código y matemáticas (etiquetas think no mencionadas en la información disponible; las pruebas de código del autor pasan 57–59 de 59 tras la actualización de diciembre de 2026).
- Visión-lenguaje: procesamiento de imágenes junto con texto (pipeline image-text-to-text).
- Tool calling y function calling.
- Compatibilidad con APIs OpenAI y Anthropic, y con MCP (Model Context Protocol).
- Soporte de agentes y razonamiento multi-paso.
- Capacidades multilingües: inglés, chino, coreano, japonés.
- Decodificación especulativa integrada (DFlash-2 / MTP) para mayor velocidad.

## Casos de uso

- Asistente de chat local con privacidad total: desplegable en una única GPU de consumo mediante Vok, sin enviar datos a la nube, gracias a la cuantización FP4 y a su tamaño activo de 3B por token.
- Atención al cliente multilingüe: soporta inglés, chino, coreano y japonés en conversaciones multi-turno con soporte de tool calling para consultar sistemas internos.
- Análisis de documentos e imágenes: el codificador visual integrado permite procesar capturas, diagramas o fotos junto a preguntas en texto.
- Generación y revisión de código en pipelines CI/CD: el soporte de function calling y la API compatible con OpenAI facilitan la integración en herramientas de desarrollo automatizado.
- Agentes automatizados con MCP: su compatibilidad con Model Context Protocol permite conectar el modelo a servidores de herramientas externas para tareas multi-paso.
- Despliegue en entornos con memoria limitada: la rama cb3 (23,34 GB) permite ejecutar el modelo en GPUs de 12–16 GB de VRAM, útil para prototipado en equipos modestos.
- Servidor de inferencia multiusuario: con `--slots 32` o `--slots 64` en GPUs de 24–32 GB, puede atender decenas de chats simultáneos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible. Solo consta un dato de rendimiento del sistema: 591,0 tokens por segundo en una RTX 5090 para un chat individual (Vok 0.6.7 pre-release, 2026-12-31, VokBench) y la prueba de código del autor con 57–59 aciertos sobre 59 pruebas tras la actualización del paquete fp4 del 23 de diciembre de 2026 (frente a 31–35 en la versión anterior).

## Requisitos de hardware

- VRAM: mínimo 8 GB con 32 GB de RAM (modelo parcialmente en RAM, más lento); recomendado desde 24 GB de VRAM con 32 GB de RAM.
- GPU recomendadas: RTX 5090 (591 tokens/s medidas), GPUs de 24–32 GB para uso multiusuario; para la rama fp8, GPUs de 48–96 GB (RTX PRO 6000, H100/H200, L40S, multi-GPU).
- Cabe en GPU de consumo: sí, desde 8 GB (con RAM) y con mejor rendimiento desde 24 GB; la rama cb3 permite 12–16 GB de VRAM con 16–24 GB de RAM (menor calidad).
- Despliegue: únicamente mediante el motor Vok (`vok serve`). No es compatible con transformers, vLLM, SGLang ni llama.cpp.
- Opciones multimodales: la visión añade 893 MB (`visual.safetensors`); el drafter DFlash-2 añade 409 MB o MTP 872 MB. Se puede desactivar la visión con `--no-vision`.
- Plataformas: Linux (x86-64, ARM64), macOS (Apple Silicon e Intel) y Windows x64; Apple Silicon con 48 GB o más para el modelo de 35B; AMD Strix Halo soportado con configuración reducida.
- Throughput: 591 tokens/s en RTX 5090 para un chat (dato del autor).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Rendimiento |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Gizlang-NV4 (esta ficha) | 35B totales / 3B activos (MoE) | Hasta 65.536 (configurable en Vok) | Apache-2.0 | Solo runtime Vok | 591 tokens/s en RTX 5090; 57–59/59 en pruebas de código del autor |
| Qwen/Qwen4-35B-A3B (base) | 35B totales / 3B activos (MoE) | No disponible | Apache-2.0 | transformers, vLLM, SGLang, llama.cpp | No disponible |
| RadixArk/Qwen4-35B-A3B-NVFP4 | 35B totales / 3B activos (MoE) | No disponible | No disponible | No disponible | No disponible |
| Qwen3.5 9B (Vok Q4) | 9B | Hasta 65.536 (configurable) | No disponible | Vok | No disponible |

## Limitaciones y advertencias

- La rama cb3 tiene calidad de respuesta inferior por la cuantización de 3 bits en los expertos.
- El formato Vok no es portable: no puede cargarse en transformers, vLLM, SGLang ni llama.cpp, lo que limita la integración en infraestructuras estándar.
- El modelo base puede presentar sesgos y alucinaciones habituales en modelos de lenguaje; no se han publicado análisis específicos de sesgo en la información disponible.
- No se han publicado cifras de benchmarks estándar verificables más allá de las pruebas internas del autor.
- La atención con imágenes y muchos chats simultáneos degrada el rendimiento; el propio autor recomienda `--no-vision` para configuraciones de 24 GB con 32 chats.
- La cuantización FP4/3-bit puede afectar tareas de razonamiento y precisión numérica.
- Requiere `vok >= 0.4.16`; versiones anteriores producen respuestas incorrectas con caché de prompt.
- El soporte de macOS en Apple Silicon de 16–36 GB figura como no probado por el autor.

## Enlaces

- Hugging Face: https://huggingface.co/twenim/Qwen4-35B-A3B-Gizlang-NV4
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Conversión NVFP4 de referencia: https://huggingface.co/RadixArk/Qwen4-35B-A3B-NVFP4
- Conversión Dflash2 de referencia: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Repositorio Vok: https://github.com/vok-sh/vok
- Documentación del formato Vok: https://vok.sh/docs/platform/llm-formats
- VokBench (rendimiento por GPU): https://bench.vok.sh/models/qwen4-35b-a3b
- Paquetes Vok: https://vok.sh/packages
- Releases de Vok: https://github.com/vok-sh/vok/releases/latest

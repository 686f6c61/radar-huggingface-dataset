# riatlabs/Nemotron-3.5-Super-VL-120B-A12B-oQ5e

## Resumen

Nemotron-3.5-Super-VL-120B-A12B-oQ5e es una cuantización MLX mixta de 5/8 bits del modelo multimodal nvidia/NVIDIA-Nemotron-3.5-Super-VL-120B-A12B-BF16, publicada por riatlabs el 20 de diciembre de 2026 en el contexto del proyecto RECOMPUTE-AI. No es una versión oficial de NVIDIA: se trata de un derivado orientado a Apple Silicon (validado en un M5 Ultra con 256 GB de memoria unificada) que reduce el peso en disco hasta 87,7 GB en 16 shards safetensors para hacer viable la inferencia local de un modelo de 120B parámetros.

El modelo base es un híbrido multimodal `nemotron_h_omni` con torre de visión (pipeline `image-text-to-text`), y la cuantización emplea el cuantizador oQ de oMLX en nivel 5 con modo mejorado («oQ5e»). El resultado se distribuye en formato MLX con 5 bits afines (grupo de 64) y 274 matrices preservadas a 8 bits para mantener la calidad de embeddings, `lm_head`, proyecciones de atención, proyecciones SSM y expertos compartidos. La torre de visión queda sin cuantizar.

Su relevancia práctica reside en que permite ejecutar un modelo de razonamiento multimodal con soporte de tool calling y contexto largo en un ordenador de sobremesa Apple Silicon, con velocidades medidas de en torno a 60 tok/s en decodificación y más de 2.000 tok/s en prefill. La ausencia de la cabeza MTP (multi-token prediction) en esta cuantización descarta la decodificación especulativa, aunque el rendimiento base se mantiene estable.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Híbrida `nemotron_h_omni` (transformer + capas SSM y torre de visión); `model_type` del repo: `nemotron_h_omni` |
| Parámetros totales | 120B (según nombre del modelo base; no verificado en la información disponible) |
| Parámetros activos | 12B (según nombre del modelo base; no verificado en la información disponible) |
| Longitud de contexto | No disponible explícitamente; se han probado prompts de hasta 9.514 tokens |
| Tipos de cuantización | MLX oQ nivel 5 (5-bit afín, grupo 64) con 274 matrices a 8 bits; torre de visión sin cuantizar |
| Idiomas soportados | Inglés, español, francés, alemán, italiano y japonés |
| Licencia | openmdw-1.1 (https://openmdw.ai/license/1-1/); etiquetada como `other` en Hugging Face |
| Formato de pesos | Safetensors MLX (16 shards, 87,7 GB / 81,7 GiB); requiere librería `mlx` |

Detalles adicionales: la cuantización se generó con oMLX 0.8.5, calibración `oqe_code_multilingual` con longitud de secuencia 512 (353 de 353 entradas aplicadas), y el modelo base usado corresponde a la revisión `fb0ee0bc6b3f70342afd8d84cb80dbadbaa8a1fe` de `nvidia/NVIDIA-Nemotron-3.5-Super-VL-120B-A12B-BF16`.

## Arquitectura y entrenamiento

El modelo base `nemotron_h_omni` sigue una arquitectura híbrida que combina atención transformer con capas de espacio de estados (SSM) y un módulo de visión, integrando texto e imagen en una única pila de procesamiento. El tag `nemotron_h_omni` y las referencias en la model card a proyecciones SSM (`in_proj`/`out_proj`) y a expertos compartidos confirman un diseño tipo Mixture-of-Experts con componentes recurrentes. La cuantización mantiene sin cuantizar la torre de visión, por lo que las capacidades visuales se conservan en precisión completa mientras el backbone lingüístico se comprime a 5 bits.

El entrenamiento del modelo original (datos, composición del dataset, uso de RLHF/DPO, número de tokens) no está detallado en la información disponible: la model card de riatlabs remite explícitamente a la ficha de NVIDIA para esos datos. En cuanto a innovaciones, el modelo base incluye por diseño capas de multi-token prediction (MTP) para decodificación especulativa, pero esta cuantización **no contiene la cabeza MTP** (0 tensores MTP en el índice de pesos), por lo que esa ruta queda inactiva; una prueba separada con `mtp_enabled` confirmó la incompatibilidad (`mtp_heads=False`). Durante el desarrollo de la cuantización se aplicó una matriz de importancia calibrada con 353 muestras multilingües de código, refinando qué matrices mantener a 8 bits.

## Capacidades

- Generación de texto multimodal: responde a instrucciones que combinan imagen y texto (la prueba de humo con imagen roja/azul mitades se resolvió correctamente).
- Razonamiento explícito: emite tokens de razonamiento (etiquetas think activadas en las pruebas) en todas las solicitudes, con longitudes entre 57 y 593 tokens en la prueba de humo.
- Aritmética: cálculo mental verificado (347 × 29 = 10063 correcto).
- Generación de código: produce funciones Python funcionales (8/8 casos de test en la prueba `is_prime`); en benchmarking más amplio, 136 de 207 respuestas de LiveCodeBench v6 resueltas.
- Tool calling y function calling: soporte de llamadas simples (24/24), paralelas (3/3) y detección de no-llamada (3/3); tareas de agente multi-turno con 54/63 aciertos.
- Salida en JSON estructurado: 18/18 casos correctos en evaluación.
- Multilingüismo: 6 idiomas (inglés, español, francés, alemán, italiano, japonés); prueba en alemán con 26.795 palabras sin caracteres CJK, cirílico ni árabe y sin palabras inglesas insertadas.
- Capacidad de agente y razonamiento multi-paso: tareas de agente con uno o más turnos evaluadas con 54/63 aciertos (9 fallos concentrados en 4 tareas).
- Comprensión de imágenes: pipeline `image-text-to-text` con torre de visión sin cuantizar.

## Casos de uso

- Asistente de código local en macOS: el modelo puede ejecutarse en un Mac Studio o MacBook Pro con Apple Silicon y memoria unificada amplia para completar funciones, revisar código y generar tests, aprovechando el soporte de tool calling y la ventana de contexto de nivel 120B. Es adecuado porque evita enviar código propietario a la nube.
- Automatización de tareas de agente con herramientas: las pruebas de agente multi-turno (54/63) y de llamadas paralelas (3/3) muestran que puede orquestar herramientas como APIs de clima, búsqueda o escritura de ficheros en flujos de varios pasos.
- Análisis de documentos con imagen y texto: la combinación de torre de visión sin cuantizar y modelo de lenguaje permite extraer información de capturas de pantalla, diagramas o PDF renderizados en un flujo local de investigación.
- Chatbot multilingüe europeo: los seis idiomas soportados, incluido el alemán con calidad verificada, lo hacen apto para atención al usuario en mercados europeos sin depender de servicios externos.
- Generación y verificación de JSON para integración de pipelines: los 18/18 aciertos en salida JSON lo sitúan como candidato para extracción estructurada de datos en procesos ETL o integración con sistemas backend.
- Investigación en IA reproducible: el proyecto RECOMPUTE-AI y el repo permiten investigar cuantización MLX de modelos MoE multimodales grandes en hardware de consumo, con scripts y mediciones de rendimiento documentados.
- Prototipado de razonamiento lógico-matemático: el modo de razonamiento activado por defecto y los resultados correctos en aritmética y LiveCodeBench permiten usarlo como banco de pruebas para técnicas de prompting o evaluación de cuantización.

## Benchmarks y rendimiento

| Test | Resultado | Detalles |
|---|---|---|
| LiveCodeBench v6 (subconjunto fijo de 69 problemas: 45 difíciles, 24 medios), 3 semillas (42, 43, 44), límite 49.152 tokens | 136 de 207 respuestas resueltas (48, 52 y 36 de 69 por semilla) | oMLX 0.8.8 con kernels NAX, M5 Ultra, thinking activado sin presupuesto |
| Tool calls y JSON: 37 casos × 3 ejecuciones = 111 | 102 de 111 ejecuciones aprobadas | Simples 24/24, paralelas 3/3, sin llamada 3/3, JSON 18/18, tareas de agente 54/63; 9 fallos en 4 tareas, uno por error del servidor (`incomplete_tool_call`) |
| Alemán: 50 prompts × 2 semillas | Sin caracteres CJK, cirílico ni árabe y sin palabras inglesas insertadas en 26.795 palabras | Comprobación automática solo de respuestas finales |
| Prueba de humo (7 solicitudes) | Decodificación mediana 60,12 tok/s (rango 59,05-60,49) | Prefill 2.196,3 tok/s en prompt de 9.514 tokens; primer token en 4,33 s; proceso 92 GiB pico |

No se han publicado resultados de benchmarks comparativos del modelo base (MMLU, HumanEval, GSM8K u otros) en la información disponible. Las cifras anteriores corresponden a pruebas del cuantizado en hardware local y no equivalen a una evaluación completa de calidad.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 81,91 GiB para el modelo cargado y 92 GiB de pico del proceso con prompts de 9.514 tokens, medidos en Apple M5 Ultra con 256 GB (sin swap). No cabe en GPU de consumo de 24-48 GB.
- GPU recomendadas: Apple Silicon con al menos 128 GB de memoria unificada (para margen); la configuración validada es M5 Ultra con 256 GB. En GPUs NVIDIA (A100 80 GB, H100 80 GB) no es directamente utilizable en formato MLX, aunque el modelo base BF16 requiere el doble de memoria.
- ¿Cabe en GPU de consumo?: no en el formato cuantizado de 5/8 bits descrito; el modelo base BF16 es aún mayor.
- Opciones de despliegue: oMLX 0.8.8 con kernels NAX (validado); oMLX 0.8.6 sin NAX también funciona (prefill 864 tok/s, primer token 11,01 s en prompt largo). No hay soporte anunciado en vLLM, llama.cpp, Ollama ni TGI para este formato MLX.
- Latencia y throughput: decodificación estable en torno a 60 tok/s (mediana 60,12) tanto con kernels NAX como sin ellos; prefill de 2.196,3 tok/s con NAX frente a 864,0 tok/s sin NAX (diferencia no atribuible solo a NAX). Carga del modelo: 8,31 s. Sin decodificación especulativa MTP disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nemotron-3.5-Super-VL-120B-A12B-oQ5e (riatlabs) | 120B (12B activos) | No disponible | Decode ~60 tok/s local; 136/207 LiveCodeBench v6 | openmdw-1.1 | Hugging Face, formato MLX |
| nvidia/NVIDIA-Nemotron-3.5-Super-VL-120B-A12B-BF16 (original) | 120B (12B activos) | No disponible | No disponible | openmdw-1.1 | Hugging Face, BF16 |
| Modelos VL locales de 70B-120B en MLX (p. ej., Llama 3.2 Vision 90B cuantizado) | ~90B | No disponible | No disponible | Llama 3.2 License | Hugging Face, MLX |
| Modelos MoE multimodales en cuantización GGUF (p. ej., Qwen2.5-VL 72B) | 72B | No disponible | No disponible | Apache 2.0 en versiones base | Hugging Face, GGUF |

La comparativa se limita a categorías por tamaño y formato, ya que no se han proporcionado resultados de benchmarks comparativos directos en la información disponible.

## Limitaciones y advertencias

- Es un derivado no oficial: riatlabs no es NVIDIA; los datos de sesgo, seguridad y uso previsto del modelo original deben consultarse en la ficha de NVIDIA.
- Sin cabeza MTP: no se puede usar decodificación especulativa con MTP; intentarlo produce un aviso de incompatibilidad y la ruta queda inactiva, por lo que el rendimiento es el de decodificación directa.
- Dependencia de hardware: diseñado para Apple Silicon con memoria unificada muy amplia (256 GB en las pruebas); no es práctico en GPUs de consumo ni en servidores x86 con GPU NVIDIA en este formato.
- Riesgo de alucinación: inherente a modelos de lenguaje grandes; las pruebas de agente muestran 9 fallos de 111 ejecuciones, incluido un caso de `incomplete_tool_call` al escribir una etiqueta literal de tool call. No se han publicado evaluaciones exhaustivas de fidelidad.
- Evaluación limitada: los benchmarks publicados son pruebas de humo y subconjuntos reducidos (69 problemas de LiveCodeBench v6, 37 casos de tool calling); no sustituyen una evaluación completa de calidad.
- Idiomas: solo 6 idiomas soportados (en, es, fr, de, it, ja); no se verifica cobertura en otros.
- Licencia openmdw-1.1: debe revisarse antes de uso comercial; no se detallan restricciones específicas en la información disponible.
- Contexto: no se especifica la longitud máxima de contexto del modelo; las pruebas llegan a 9.514 tokens, pero la ventana real no está confirmada.
- Cuantización personalizada: el cuantizador oQ de oMLX y la matriz de importancia son específicos del procedimiento de riatlabs; la calidad puede variar frente al modelo BF16 original.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/riatlabs/Nemotron-3.5-Super-VL-120B-A12B-oQ5e
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Super-VL-120B-A12B-BF16
- Cuantizador oMLX: https://github.com/jundot/omlx
- Licencia openmdw-1.1: https://openmdw.ai/license/1-1/
- Proyecto RECOMPUTE-AI: no disponible
- Paper o documentación técnica del modelo base: no disponible

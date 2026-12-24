# Thi2011/HPKIA-Qwen2.5-14B-p3b

## Resumen
HPKIA-Qwen2.5-14B-p3b es una conversión cuantizada de Qwen2.5-14B-Instruct al formato propietario `.hpkia v2.0`, desarrollada por el usuario Thi2011 y publicada bajo el perfil `Thi2011/LB`. Se trata de un cartucho binario de 5.418,57 MB que empaqueta los pesos del modelo original mediante la técnica HPKIA (FWHT128 + RVQ asimétrico + calibración RMS) y se ejecuta con el motor HPKIA Open Reference Engine, disponible con implementaciones en Triton (Python) y en Go/CUDA.

El modelo base, Qwen2.5-14B-Instruct, es un transformer denso de ~14.700 millones de parámetros y 131.072 tokens de contexto, ampliamente utilizado por su buen rendimiento multilingüe y en tareas de razonamiento, código y tool calling. La versión HPKIA busca reducir drásticamente la huella de memoria del modelo para permitir su inferencia en GPUs de consumo como la RTX 5060 de 8 GB, manteniendo velocidades de prefill y decode razonables.

La relevancia de esta ficha radica en que propone un enfoque alternativo a los formatos estándar de cuantización (GGUF, AWQ, GPTQ) con un runtime propio, lo que implica tanto ventajas de compactación como dependencias específicas del ecosistema HPKIA.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Qwen2 (transformer decoder-only denso) |
| Parámetros totales | ~14.700 millones (modelo base) |
| Parámetros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible en la model card de la conversión (el original de Qwen2.5-14B-Instruct soporta hasta 131.072 tokens) |
| Tipos de cuantización | RVQ asimétrico con 2 niveles (G=4 L=3 en atención, G=8 L=2 en FFN/salida) + calibración RMS; formato binario `.hpkia v2.0` |
| Idiomas soportados | no disponibles (heredados del modelo base, Qwen2.5-14B-Instruct) |
| Licencia | Apache-2.0 |
| Formato de pesos | `.hpkia v2.0` (cartucho binario, `mmap`-ready, sin pickle) |
| Tamaño del cartucho | 5.418,57 MB (5,7 GB en el repo) |
| Librería | hpkia-v2 |
| Perfil de compresión | p3b |

## Arquitectura y entrenamiento
El modelo subyacente, Qwen2.5-14B-Instruct, es un transformer decoder-only denso de la familia Qwen2.5, entrenado por Alibaba Qwen con datos multilingües y ajustado por instrucciones mediante técnicas de post-entrenamiento (SFT + RLHF/DPO según la documentación oficial del modelo base). La model card de esta conversión no detalla el número de tokens de entrenamiento ni la composición exacta del dataset, por lo que esa información no está disponible en el material proporcionado.

La innovación técnica de esta ficha reside en la compresión HPKIA v2.0, que aplica una transformación Hadamard (FWHT128) sobre los pesos originales y posteriormente los codifica mediante Residual Vector Quantization asimétrica, con configuraciones distintas para atención (G=4, L=3) y para las capas FFN y de salida (G=8, L=2). Se añade una etapa de calibración RMS para compensar la distorsión introducida por la cuantización. El runtime hardware-aware está implementado en Triton, y el repositorio HPKIA ofrece además un motor nativo en Go/CUDA (v3.x) sin dependencias de Python.

## Capacidades
- Generación de texto y ajuste por instrucciones (heredadas de Qwen2.5-14B-Instruct).
- Razonamiento multi-paso y resolución de problemas matemáticos.
- Generación y comprensión de código fuente.
- Tool calling / function calling, según las capacidades del modelo base.
- Razonamiento en contexto largo, con reporte de 100% (12/12) en RULER 8K.
- Capacidades multilingües típicas de Qwen2.5 (idiomas exactos no disponibles en la model card de la conversión).
- Modalidad thinking: no disponible en la información proporcionada.
- Visión y audio: no disponibles.

## Casos de uso
- **Servicio de chat interactivo en GPU de consumo**: con ~5,7 GB de cartucho y la velocidad reportada de 23,59–26,2 tok/s en una RTX 5060 de 8 GB, es viable desplegar el modelo para demos locales o entornos de desarrollo individuales sin cloud.
- **Asistente de programación offline**: el modelo base Qwen2.5-14B-Instruct tiene buen rendimiento en generación de código; la versión HPKIA permite utilizarlo en una estación de trabajo con GPU modesta para autocompletado o revisión de código local.
- **Procesamiento de documentos largos (hasta ~8K tokens verificados)**: el RULER 8K al 100% lo hace adecuado para resúmenes de informes, contratos o expedientes que no excedan ese rango.
- **Prototipado de pipelines de razonamiento con contexto largo**: permite evaluar el comportamiento del modelo en tareas de pregunta-respuesta sobre corpus extensos antes de invertir en infraestructura GPU mayor.
- **Investigación sobre métodos de cuantización**: el cartucho HPKIA y su runtime son un objeto de estudio directo para comparar RVQ asimétrico + FWHT frente a GGUF/AWQ/GPTQ.
- **Despliegue embebido con runtime Go/CUDA**: el binario `hpkia-worker-v3.exe` permite integrar el modelo en aplicaciones nativas sin stack Python, útil para prototipos de escritorio o entornos con restricciones de dependencias.
- **Evaluación de tool calling en entornos controlados**: la combinación de 8K de contexto verificado y las capacidades heredadas del modelo base permite probar flujos multi-paso de agentes en un equipo local.

## Benchmarks y rendimiento

| Métrica | Valor | Contexto |
|---|---|---|
| Prefill (512 tokens, chunk 512) | 1,26 s / 405 tok/s | RTX 5060 8 GB, Windows WDDM |
| Decode (solo) | 23,59 tok/s | RTX 5060 8 GB, Windows WDDM |
| Decode con KV FP8 (`max_seq=256`) | 25,2–26,2 tok/s | RTX 5060 8 GB, Windows WDDM |
| RULER 8K | 100% (12/12) | — |

No se han publicado resultados de benchmarks estandarizados (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware
- **VRAM estimada**: el cartucho completo ocupa 5.418,57 MB; con overhead de KV cache y buffers en prefill, el autor reporta ejecución funcional en una GPU de 8 GB. El uso real de VRAM en decodificación dependerá de la longitud de secuencia y del modo KV (FP8 reduce el tamaño del caché).
- **GPU recomendadas**: RTX 5060 8 GB (probada por el autor), RTX 4090 / RTX 4080 / RTX 3090 (holgadas para el cartucho), A100 / H100 (para servidores o contextos más largos). No se han publicado pruebas en GPUs de datacenter.
- **Consumer GPU**: cabe en GPUs de 8 GB o más, siempre que el runtime HPKIA soporte la arquitectura (el runtime nativo es Go/CUDA; en Triton requiere GPU NVIDIA).
- **Opciones de despliegue**:
  - Motor nativo HPKIA v3.x en Go/CUDA (`hpkia.exe` + `hpkia-worker-v3.exe`), sin Python ni Triton.
  - Toolchain Python/Triton (`python -m engine.v2_triton chat|bench`).
  - No es compatible con vLLM, llama.cpp, Ollama, TGI ni otros runners estándar, al menos según la información disponible.
- **Latencia y throughput**: prefill ~405 tok/s y decode ~24–26 tok/s en RTX 5060 8 GB. No se han publicado cifras para otras GPUs.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Thi2011/HPKIA-Qwen2.5-14B-p3b | ~14,7B (dense) | 8K verificado en RULER (base: 131.072) | Apache-2.0 | `.hpkia v2.0` | Runtime propio HPKIA (Go/CUDA + Triton); cartucho 5,7 GB; sin benchmarks estándar |
| Qwen/Qwen2.5-14B-Instruct | 14,7B | 131.072 | Apache-2.0 | safetensors | Modelo base; requiere ~28 GB en BF16, ~10–11 GB en 4-bit GGUF/AWQ |
| Qwen2.5-14B-Instruct-GGUF (cuantizaciones comunitarias) | 14,7B | hasta 131.072 según implementación | Apache-2.0 (modelo) | GGUF | Compatible con llama.cpp, Ollama, LM Studio; ecosistema maduro |
| Otras cuantizaciones (AWQ/GPTQ) del mismo modelo | 14,7B | hasta 131.072 | Apache-2.0 | safetensors cuantizado | Amplia compatibilidad con vLLM y TGI |

Las comparativas de benchmarks con estos modelos no están disponibles en la información proporcionada; la elección entre HPKIA y GGUF dependerá del tamaño en memoria alcanzado y del ecosistema de despliegue preferido.

## Limitaciones y advertencias
- **Dependencia del ecosistema HPKIA**: el formato `.hpkia` solo se ejecuta con el runtime HPKIA; no es compatible con vLLM, llama.cpp, Ollama ni TGI según la documentación disponible.
- **Ec**osistema reducido**: 0 descargas y 0 likes en el momento de la publicación; el proyecto es reciente y de un único autor, sin comunidad consolidada.
- **Contexto verificado limitado**: aunque el modelo base soporta 131.072 tokens, la evaluación publicada se detiene en RULER 8K; no hay evidencia de comportamiento estable más allá de ese rango.
- **Riesgo de degradación por cuantización**: la compresión RVQ asimétrica con 2 niveles introduce error de reconstrucción no medido con benchmarks estándar (MMLU, HumanEval, GSM8K ausentes en la model card); no se garantiza que el modelo cuantizado mantenga el rendimiento del original.
- **Idiomas**: la model card de la conversión no enumera idiomas soportados; conviene asumir únicamente los del modelo base y validar idiomas específicos antes de producción.
- **Alucinaciones**: como todo LLM, el modelo puede inventar información, especialmente en contextos largos o con prompts ambiguos.
- **Licencia**: el cartucho se publica como Apache-2.0 y los pesos del modelo base también son Apache-2.0, por lo que el uso comercial está permitido según los términos de la model card, pero conviene revisar los términos aplicables a la redistribución del motor HPKIA.
- **Compatibilidad de hardware**: las pruebas se han realizado solo en Windows/WDDM con RTX 5060; no hay datos de rendimiento en Linux, macOS ni GPUs AMD.
- **Estado de mantenimiento**: el runtime se encuentra en evolución activa (v3.x vs. v2_triton), con cambios en la API entre versiones.

## Enlaces
- Hugging Face: https://huggingface.co/Thi2011/HPKIA-Qwen2.5-14B-p3b
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-14B-Instruct
- Repositorio del motor HPKIA: https://github.com/thiag02011/HPKIA
- Releases del motor HPKIA (binarios): https://github.com/thiag02011/HPKIA/releases

# nixlab/Qwen4-35B-A3B-Obliterated-GGUF

## Resumen

Qwen4-35B-A3B-Obliterated-GGUF es una conversión a GGUF del modelo Qwen4-35B-A3B, un modelo de mezcla de expertos (MoE) multimodal de Qwen con 35 000 millones de parámetros totales y 3 000 millones activos. La publicación corre a cargo del usuario nixlab y aplica una proyección ortogonal que preserva la norma (rank=4, capas 2–39, gamma ≈ 1.001) antes de cuantizar, técnica a la que el autor denomina "obliterated".

El resultado son dos cuantizaciones dinámicas (`UD-Q4_K_XL` y `UD-IQ4_XS`) generadas con `llama.cpp`, una matriz de importancia de 632 entradas y mapa de tensores dinámico de Unsloth, repartidas en dos shards para cada cuantización. El modelo conserva el pipeline `image-text-to-text` (visión y texto) mediante el proyector `mmproj-BF16.gguf`.

Es relevante porque permite ejecutar un MoE multimodal de 35B en hardware de consumo con una pérdida de perplejidad del 0,35 % respecto a la cuantización oficial de referencia, y porque se publica bajo licencia Apache 2.0 con compatibilidad con `llama.cpp` y endpoints compatibles.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos) multimodal, según la familia Qwen4 (`qwen4_moe`); detalles de capas y atención no disponibles |
| Parametros totales | 56 376 690 560 (metadatos del Hub); el nombre del modelo indica 35B-A3B |
| Parametros activos | 3 000 millones (indicado en el nombre del modelo, no verificado en ficha) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | `UD-Q4_K_XL` y `UD-IQ4_XS` (dynamic, Unsloth); proyector multimodal en BF16; matriz de importancia GGUF |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (dos shards de 24 GiB + 11 GiB por cuantización), `mmproj-BF16.gguf` (861 MiB), `imatrix.gguf` (371 MiB) |

## Arquitectura y entrenamiento

El modelo base Qwen/Qwen4-35B-A3B es un transformer de mezcla de expertos con capacidad multimodal de entrada imagen-texto, tal como indica el pipeline declarado (`image-text-to-text`) y la etiqueta `qwen4_moe`. La conversión se realizó desde el GGUF BF16 de `llama.cpp` (912 tensores) aplicando una proyección ortogonal que preserva la norma en las capas 2 a 39 con rango 4, lo que reduce la dimensionalidad de la representación antes de cuantizar. Los mapas de tensores dinámicos de Unsloth asignan precisión variable por tensor.

No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo base. La cuantización se validó con una matriz de importancia de 632 entradas y se partió en shards de 25 GiB. La revisión `v4` del repositorio actualiza la publicación `a2d83c88`.

## Capacidades

- Generación de texto e interacción conversacional (etiqueta `conversational`).
- Entrada multimodal imagen-texto mediante `mmproj-BF16.gguf`.
- Capacidad de razonamiento y codificación heredada del modelo base Qwen4, no verificada específicamente en la ficha.
- Soporte de plantillas de chat vía `--jinja` en `llama.cpp`.
- Compatibilidad con `llama-server` y endpoints compatibles (`endpoints_compatible`).
- Capacidades de tool calling, agentes y modo thinking: no disponibles en la información proporcionada.

## Casos de uso

- **Asistente conversacional local multimodal**: usando `llama-cli --jinja` o `llama-server` con `--mmproj mmproj-BF16.gguf`, se puede desplegar un chatbot que recibe texto e imágenes en una estación de trabajo con GPU de 24–48 GB, aprovechando que la cuantización `UD-Q4_K_XL` ocupa 35 GiB en disco y puede repartirse entre GPU y RAM.
- **Análisis de documentos escaneados en entornos privados**: el proyector BF16 de 861 MiB permite procesar capturas, facturas o formularios sin enviar datos a terceros, lo que encaja en flujos de cumplimiento normativo donde el modelo debe ejecutarse en local.
- **Prototipado de asistentes de visión con cuantización reducida**: `UD-IQ4_XS` ofrece el mismo tamaño (35 GiB) con una cuantización más agresiva, útil para pruebas de concepto en tarjetas con VRAM limitada o con offloading a CPU.
- **Integración en pipelines de `llama.cpp`**: al estar en formato GGUF con dos shards y plantilla Jinja, se puede cargar directamente con `llama-server` y exponer una API OpenAI-compatible para herramientas internas.
- **Evaluación de daño de cuantización en investigación**: la métrica de perplejidad publicada (6,2029 frente a 6,1815 del baseline, retención del 99,65 %) sirve como referencia reproducible para estudios sobre técnicas de cuantización dinámica en MoE.
- **Despliegue en Apple Silicon**: la ficha incluye instrucciones explícitas para Mac, lo que permite ejecutar el modelo en equipos con memoria unificada aprovechando el soporte Metal de `llama.cpp`.

## Benchmarks y rendimiento

| Modelo | Perplejidad (WikiText-2, 32 × 512 tokens) | Diferencia |
|---|---:|---:|
| `unsloth/Qwen4-35B-A3B-GGUF` `UD-Q4_K_XL` (baseline) | 6,1815 ± 0,1772 | — |
| Este `UD-Q4_K_XL` | 6,2029 ± 0,1775 | +0,0214 (+0,35 %) |

Retención respecto a la cuantización oficial: 99,65 %. Las barras de error cubren la diferencia.

No se han publicado en la información disponible resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K u otros) ni de la variante `UD-IQ4_XS`.

## Requisitos de hardware

- **VRAM estimada para inferencia**: cada cuantización ocupa 35 GiB en disco (24 GiB + 11 GiB en dos shards), a los que hay que sumar 861 MiB del proyector `mmproj-BF16.gguf`. El peso en memoria de inferencia ronda esa cifra con overhead de contexto y caché KV.
- **GPU recomendadas**: no disponibles en la ficha. Por tamaño, encaja en GPUs de 48 GB o superiores (A6000, L40S, A100 80 GB, H100) sin offloading; en RTX 4090 (24 GB) o A5000 (24 GB) requiere repartir capas entre GPU y CPU.
- **Consumer GPU**: el modelo no cabe completo en una RTX 4090; sí puede ejecutarse con offloading parcial a RAM del sistema (32–64 GB recomendables).
- **Apple Silicon**: se documenta explícitamente el uso en Mac con `llama-cli` y `llama-server`; se requiere memoria unificada suficiente para los 35 GiB más el contexto.
- **Opciones de despliegue**: `llama.cpp` (`llama-cli`, `llama-server`) con `--jinja`, `--temp 0` y `--mmproj mmproj-BF16.gguf` para multimodal. Otros servidores (vLLM, TGI, Ollama) no figuran en la información disponible.
- **Latencia y throughput**: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento (PPL) | Licencia | Formato |
|---|---|---:|---:|---|---|
| Este `Qwen4-35B-A3B-Obliterated` `UD-Q4_K_XL` | 56 376 690 560 (metadatos) | no disponible | 6,2029 | Apache 2.0 | GGUF |
| `unsloth/Qwen4-35B-A3B-GGUF` `UD-Q4_K_XL` | no disponible | no disponible | 6,1815 | no disponible | GGUF |
| Qwen/Qwen4-35B-A3B (base BF16) | 56 376 690 560 (metadatos) | no disponible | no disponible | Apache 2.0 (heredada, según el repo) | safetensors (no confirmado) |

No hay información suficiente para comparar con alternativas MoE multimodales de otros fabricantes.

## Limitaciones y advertencias

- La cuantización introduce una degradación medible de perplejidad (+0,35 %); en tareas sensibles al detalle (código, matemáticas) el impacto puede ser mayor que en el cálculo de PPL.
- El número de parámetros totales reportado por los metadatos del Hub (56,4B) no coincide con la nomenclatura "35B-A3B" del nombre; conviene verificar la configuración real antes de dimensionar infraestructura.
- No se documentan sesgos, idiomas soportados ni longitud de contexto efectiva en esta ficha; cualquier afirmación sobre multilingüismo o contexto debe comprobarse contra el modelo base.
- Riesgo de alucinación estándar en modelos generativos, agravado en este caso por la ausencia de evaluación en tareas específicas.
- La licencia Apache 2.0 del repositorio de cuantización no garantiza por sí sola los términos del modelo base; conviene revisar la licencia de Qwen/Qwen4-35B-A3B antes de uso comercial.
- La proyección "obliterated" (rank=4 en capas 2–39) es una modificación estructural sobre el modelo original; su efecto sobre capacidades concretas más allá de la perplejidad no está cuantificado en la información disponible.
- Las instrucciones de uso publicadas usan `--temp 0`; con temperatura cero pueden aparecer repeticiones en tareas creativas.
- El repositorio ocupa 141,7 GB, lo que obliga a descargar únicamente la carpeta de la cuantización deseada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/nixlab/Qwen4-35B-A3B-Obliterated-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Cuantización de referencia: `unsloth/Qwen4-35B-A3B-GGUF` (referenciada en la model card; URL no facilitada en la información disponible)
- Paper, blog, demo o repositorio adicionales: no disponibles

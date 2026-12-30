# robrary/dory2-4b-w8a16-halo

## Resumen

`robrary/dory2-4b-w8a16-halo` es una cuantización y empaquetado específico para el chip AMD Ryzen AI MAX+ 395 (Strix Halo, arquitectura `gfx1151`) del modelo base `nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16`, un transformer de 4.000 millones de parámetros desarrollado por NVIDIA Labs dentro de la familia Nemotron Dory 2.0. El artefacto lo publica el usuario `robrary` y está pensado para ejecutarse con el runtime `braid-halo`, una implementación propia orientada a ROCm en GPUs integradas de Strix Halo.

El problema que resuelve es claro: el modelo original en BF16 ocupa unos 8 GiB y no cabe cómodamente en la memoria unificada de un APU de escritorio. Esta variante reduce el peso en disco a 3,4 GiB mediante pesos simétricos en W8A16 por fila con una tabla de embeddings BF16 mapeada desde host (768 MiB), manteniendo una paridad numérica alta frente a la implementación de referencia en PyTorch BF16 (coseno de logits top-64 de 0,99988–0,99995 y argmax idéntico en 3 de 3 pruebas).

La relevancia es acotada pero real: es una de las primeras publicaciones verificables de inferencia LLM optimizada para GPUs AMD Strix Halo con ROCm 10.2.0, con cifras concretas de rendimiento (50,31 tok/s en modo `L=1`, 22,34 tok/s en `L=4`) y un paquete de pesos que incluye las 10 tablas de condicionamiento por bucle `(L, k)` precalculadas en FP32. No obstante, el repositorio tiene 0 descargas y 0 "likes" en el momento de la consulta, lo que indica un artefacto de nicho y de reciente creación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base NVIDIA Nemotron Labs Dory 2.0); empaquetado W8A16 con bucle de condicionamiento `(L, k)` |
| Parametros totales | 4B (4.000 millones, segun el modelo base Dory2.0-4B) |
| Parametros activos | No aplica (no es MoE, segun la informacion disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | W8A16 (pesos enteros de 8 bits, activaciones 16 bits), simetrica por fila; embeddings en BF16 mapeados desde host; tablas de condicionamiento en FP32 |
| Idiomas soportados | No disponible |
| Licencia | OpenMDW-1.1 (`license: other`, `license_name: openmdw-1.1`) |
| Formato de pesos | safetensors (`dory2_hp.safetensors`, 3,4 GiB) + `dory2.embed.bf16` (768 MiB) |
| Tamano del repositorio | 4,5 GB |
| Modelo base | `nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16` |
| Pipeline | text-generation |
| Hardware objetivo | AMD Ryzen AI MAX+ 395 (Strix Halo), `gfx1151`, ROCm 10.2.0 |
| Runtime | `braid-halo` |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del base `NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16`, un transformer denso de 4B parámetros de la familia Nemotron Dory 2.0 de NVIDIA Labs. La model card del artefacto no documenta el número de capas, dimensiones ocultas, mecanismo de atención ni la composición del dataset de entrenamiento, por lo que esos datos se consideran no disponibles.

La innovación técnica del artefacto no está en el entrenamiento, sino en el empaquetado para inferencia en APUs AMD. Los pesos se almacenan como enteros simétricos de 8 bits por fila (W8A16, es decir, pesos de 8 bits y activaciones de 16 bits) con una fila de escalas escalar, lo que reduce el peso en disco a 3,4 GiB. Los embeddings se mantienen en BF16 en un fichero separado mapeado desde memoria del host (`mmap`), una decisión típica en sistemas con memoria unificada CPU-GPU como Strix Halo. Adicionalmente, las 10 tablas de condicionamiento del bucle `(L, k)` (que parametrizan el número de iteraciones `L` del mecanismo de bucle de Dory 2.0 y el índice `k`) se precalculan en FP32 en el propio paquete. La model card reporta paridad numérica frente a PyTorch BF16 medida como coseno de logits top-64 de 0,99988 (`L=1`), 0,99995 (`L=2`) y 0,99989 (`L=4`), con coincidencia exacta de argmax en las 3 configuraciones probadas.

## Capacidades

- Generación de texto autoregresiva en modo `text-generation`, con soporte de configuraciones de bucle variables (`L=1` a `L=4`), que intercambian velocidad por calidad de razonamiento iterativo.
- Compatible con el mecanismo de condicionamiento de bucle `(L, k)` del modelo base Dory 2.0, con tablas precalculadas en FP32 incluidas en el paquete.
- Capacidad multilingüe: no disponible (la model card no declara idiomas).
- Soporte de tool calling / function calling: no disponible (no documentado en la información proporcionada).
- Soporte de agentes y razonamiento multi-paso: no documentado; el bucle iterativo `L` sugiere razonamiento iterativo, pero no se especifica el caso de uso.
- Capacidades especiales (visión, audio, modo "thinking"): no disponibles.
- Inferencia optimizada específicamente para ROCm 10.2.0 en `gfx1151`, con prefill de 2.048 tokens a 2.271,4 tok/s (`L=1`).

## Casos de uso

- **Asistente local en un PC con Ryzen AI MAX+ 395**: desplegar un modelo de 4B cuantizado a W8A16 que ocupa 3,4 GiB de disco y corre a 50 tok/s en modo `L=1`, lo que permite uso interactivo en un portátil o mini-PC sin GPU discreta. Es adecuado porque el paquete está optimizado exactamente para esa plataforma.
- **Razonamiento iterativo ajustable por presupuesto de latencia**: la parametrización `L=1/2/3/4` permite al operador elegir entre 50 tok/s y 22 tok/s según el coste de cada tarea, útil en clasificación o extracción donde se quiere calidad extra a cambio de tiempo.
- **Procesamiento por lotes en servidor de inferencia con memoria unificada**: un servidor con varios APU Strix Halo puede cargar el modelo en 3,4 GiB más 768 MiB de embeddings, dejando margen para concurrencia en un presupuesto de memoria reducido.
- **Prototipado de investigación sobre rocm y Strix Halo**: el repositorio es un artefacto reproducible con paridad numérica reportada frente a PyTorch BF16, útil para validar que una cuantización W8A16 por fila no degrada logits significativamente en un chip concreto.
- **Base para ajuste fino ligero (LoRA) sobre Strix Halo**: dado el tamaño reducido de los pesos y la disponibilidad de tablas de bucle precalculadas, un desarrollador puede estudiar adaptaciones de dominio con requisitos de memoria modestos, aunque la falta de documentación de entrenamiento limita este uso.
- **Evaluación de calidad en el bucle de código abierto Nemotron/Dory**: investigadores que quieran medir el impacto del cuantizado W8A16 en tareas estándar pueden usar este paquete como referencia en entornos ROCm.

## Benchmarks y rendimiento

Datos de rendimiento reportados en la model card (AMD Ryzen AI MAX+ 395, `gfx1151`, ROCm 10.2.0):

| Modo | Throughput de generación | Prefill 2.048 tokens |
|---|---|---|
| `L=1` | 50,31 tok/s | 2.271,4 tok/s |
| `L=2` | 35,56 tok/s | no disponible |
| `L=3` | 27,33 tok/s | no disponible |
| `L=4` | 22,34 tok/s | no disponible |

Paridad numérica frente a PyTorch BF16 (coseno de logits top-64 y argmax):

| Modo | Coseno logits top-64 | Argmax exacto |
|---|---|---|
| `L=1` | 0,99988 | 3/3 |
| `L=2` | 0,99995 | 3/3 |
| `L=4` | 0,99989 | 3/3 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible, ni comparativas numéricas con modelos similares.

## Requisitos de hardware

- **Memoria estimada de inferencia**: 3,4 GiB de pesos (safetensors) + 768 MiB de embeddings BF16 en host (mmap) + activaciones KV, que no se cuantifican en la model card; con memoria unificada, el total mínimo razonable ronda los 5–6 GiB.
- **GPU objetivo**: AMD Ryzen AI MAX+ 395 (Strix Halo, `gfx1151`), con ROCm 10.2.0. No se documenta compatibilidad con otras GPU AMD o NVIDIA.
- **¿Cabe en GPU de consumo?**: sí, específicamente en APU Strix Halo con memoria unificada; no se ha verificado en RTX 4090, RTX 5090 u otras tarjetas NVIDIA, cuyo soporte no está declarado.
- **Opciones de despliegue**: runtime `braid-halo` (repositorio https://github.com/robertefreeman/braid-halo), que consume directamente `dory2_hp.safetensors` y `dory2.embed.bf16`. No se documenta integración con vLLM, llama.cpp, Ollama, TGI ni otros motores; el formato de peso no es GGUF.
- **Latencia y throughput**: 50,31 / 35,56 / 27,33 / 22,34 tok/s para `L=1/2/3/4` y 2.271,4 tok/s de prefill con 2.048 tokens en `L=1` en la plataforma objetivo.
- **Caveat de portabilidad**: al depender de ROCm 10.2.0, `gfx1151` y el runtime `braid-halo`, el paquete no es directamente reutilizable en otros entornos sin reempaquetar.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato / Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `robrary/dory2-4b-w8a16-halo` | 4B | no disponible | safetensors + embed BF16, W8A16 | OpenMDW-1.1 | Hugging Face, 0 descargas |
| `nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16` | 4B | no disponible | BF16 (modelo base) | no disponible | Hugging Face (referenciado como base) |
| Alternativas de 4B consumer (Qwen, Llama, Gemma, etc.) | ~4B | no disponible | no disponible | no disponible | no evaluado en la información disponible |

No hay datos de benchmarks del modelo frente a alternativas en la información disponible; la comparativa se limita a parámetros, formato y licencia. La única ventaja diferencial documentada frente al modelo base es la reducción de huella en disco (3,4 GiB frente al tamaño BF16 no especificado) y el soporte explícito de ROCm en Strix Halo.

## Limitaciones y advertencias

- **Idiomas no declarados**: la model card no documenta idiomas soportados; no se puede asumir multilingüismo.
- **Contexto no documentado**: la longitud máxima de contexto no aparece en la información disponible, lo que impide planificar casos de uso con ventanas largas.
- **Sesgos y alucinación**: no se describen sesgos conocidos ni tasas de alucinación; al ser una cuantización W8A16, la paridad numérica reportada (coseno ≥ 0,9998) es buena pero no perfecta, y el argmax se compara solo en 3 pruebas.
- **Licencia**: OpenMDW-1.1 (`license: other`). No se ha verificado en la información proporcionada si permite uso comercial sin restricciones; debe revisarse el texto de la licencia antes de usos productivos.
- **Dependencia de hardware y de runtime**: está construido para `braid-halo` y ROCm 10.2.0 en `gfx1151`; el uso en otras GPU o en CUDA requeriría reconvertir o reempaquetar los pesos.
- **Madurez del artefacto**: 0 descargas y 0 "likes" en el momento de la consulta; creado y actualizado el mismo día, lo que indica que no ha sido ampliamente validado por la comunidad.
- **Sin integración con motores estándar**: no hay rollout documentado con vLLM, llama.cpp u Ollama; el despliegue depende del runtime del autor.
- **Datos ausentes**: no se documentan tamaño de contexto, composición del dataset de entrenamiento, número de capas ni detalles de implementación de la atención.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/robrary/dory2-4b-w8a16-halo
- Repositorio del runtime `braid-halo`: https://github.com/robertefreeman/braid-halo
- Modelo base en Hugging Face: https://huggingface.co/nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16
- Licencia OpenMDW-1.1: no se ha proporcionado URL en la información disponible.
- Paper, blog o demo: no disponible en la información proporcionada.

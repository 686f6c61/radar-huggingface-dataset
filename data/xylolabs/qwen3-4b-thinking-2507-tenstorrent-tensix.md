# Xylolabs/Qwen3-4B-Thinking-2507-Tenstorrent-Tensix

## Resumen

Qwen3-4B-Thinking-2507-Tenstorrent-Tensix es una version cuantizada del modelo Qwen3-4B-Thinking-2507 (desarrollado por el equipo Qwen de Alibaba) adaptada especificamente para su ejecucion en aceleradores NPU Tensix de Tenstorrent. La publica el usuario Xylolabs y su proposito es ofrecer los pesos del modelo base en formatos de bloque de coma flotante (block floating point, BFP) que el hardware Tensix puede procesar de forma nativa mediante la pila de software tt-metal y tt-forge.

El modelo base es un transformer denso de 4.000 millones de parametros con modo de razonamiento explicito (thinking) y una ventana de contexto de 262.144 tokens, disenado para tareas de razonamiento, matematicas y generacion de codigo. Esta version mantiene la licencia Apache 2.0 del original y se distribuye en dos carpetas, una con cuantizacion BFP4 (2,822 GB empaquetados) y otra con BFP8 (4,639 GB empaquetados), lo que reduce drasticamente el espacio frente a los pesos en BF16.

La relevancia de esta ficha radica en que ejemplifica el patron de portar modelos open source a hardware alternativo a las GPU de NVIDIA, en este caso las NPU Tensix, y en que documenta de forma medible la perdida de calidad introducida por la cuantizacion mediante divergencia KL frente a BF16. Es un artefacto de interes para quienes despliegan inferencia en hardware Tenstorrent o estudian tecnicas de cuantizacion orientadas a aceleradores.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base Qwen3-4B-Thinking-2507) |
| Parametros totales | 4.000 millones (modelo base) |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no especificada en la informacion proporcionada para esta variante; el modelo base Qwen3-4B-Thinking-2507 declara 262.144 tokens |
| Tipos de cuantizacion | BFP4 (bfloat4_b en atencion y MLP, resto bf16) y BFP8 (bfloat8_b en atencion y MLP, resto bf16) |
| Idiomas soportados | no disponible (la evaluacion KL cubre ingles y coreano) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (con metadatos de cuantizacion en quant4.json y model.safetensors.index.json) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la del Qwen3-4B-Thinking-2507, un transformer denso de 4.000 millones de parametros con atencion por cabezas y capas MLP convencionales, entrenado por el equipo Qwen y documentado en el Qwen3 Technical Report (arXiv:2505.09388). El modelo base incorpora un modo de razonamiento (thinking) que genera una cadena de pensamiento antes de la respuesta final, y esta optimizado para tareas de razonamiento, matematicas y codigo.

Esta variante no reentrena el modelo: aplica una cuantizacion de tipo block floating point (BFP) sobre las matrices de atencion y MLP, dejando el resto de tensores en bf16. La cuantizacion se realiza con la herramienta tensix-bfp-gptq v0.1.0, que empaqueta los pesos en formatos bfloat4_b y bfloat8_b compatibles con tt-metal/ttnn. El repositorio incluye scripts de empaquetado (pack_tensix.py) y verificacion (verify_grid.py) que permiten validar la ida y vuelta de los valores empaquetados contra los tensores originales. La calidad de la cuantizacion se mide como divergencia KL media frente a BF16 sobre 16.256 posiciones de texto en ingles y coreano (WikiText-2 test y Wikipedia en coreano), tanto en texto plano como aplicando la plantilla de chat.

## Capacidades

- Generacion de texto y razonamiento multi-paso gracias al modo thinking del modelo base.
- Razonamiento matematico y resolucion de problemas con cadenas de pensamiento.
- Generacion y comprension de codigo, herencia directa del modelo base Qwen3.
- Soporte de plantilla de chat (chat template) para conversaciones multi-turno.
- Capacidad multilingue heredada del modelo base; la evaluacion de esta variante solo documenta ingles y coreano.
- Ejecucion en hardware Tensix mediante ttnn, con pesos empaquetados en BFP4 o BFP8.
- No se documenta en la informacion disponible soporte explicito de tool calling, function calling, vision ni audio para esta variante cuantizada.

## Casos de uso

- Despliegue en NPU Tenstorrent: cargar la carpeta bfp4 o bfp8 en un dispositivo Tensix mediante ttnn para ejecutar inferencia de texto sin GPU de NVIDIA, aprovechando el formato BFP nativo del hardware.
- Prototipado de razonamiento en hardware de bajo consumo: usar la variante BFP4 (2,822 GB) para experimentar con cadenas de pensamiento en un acelerador Tensix con memoria limitada.
- Evaluacion de cuantizacion: comparar la divergencia KL de BFP4 (0,04599) y BFP8 (0,00087) frente a BF16 para decidir que formato usar en produccion segun la tolerancia a la perdida de calidad.
- Generacion de codigo asistida en entornos con hardware Tenstorrent: integrar el modelo en pipelines internos que ya operen sobre tt-metal, manteniendo el modo thinking para tareas de depuracion.
- Investigacion en tecnicas BFP: reutilizar los scripts pack_tensix.py y verify_grid.py como referencia para empaquetar otros modelos en formatos bfloat4_b y bfloat8_b.
- Educacion y divulgacion: demostrar el flujo completo de descarga, carga con transformers y empaquetado en Tensix para explicar como se porta un LLM a hardware alternativo.
- Servicio de chat multi-turno en ingles o coreano: usar la carpeta bfp8, cuya divergencia KL es muy baja, para conversaciones donde la fidelidad al modelo original es prioritaria.

## Benchmarks y rendimiento

La model card no publica resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.). El unico dato de rendimiento disponible es la divergencia KL media frente a BF16:

| Formato | Tamano empaquetado (GB) | KL media a BF16 |
|---|---|---|
| Xylolabs BFP4 | 2,822 | 0,04599 |
| Xylolabs BFP8 | 4,639 | 0,00087 |

La KL se calcula sobre 16.256 posiciones de texto en ingles y coreano (WikiText-2 test y Wikipedia en coreano), en texto plano y con plantilla de chat. No se han publicado resultados de benchmarks de tareas en la informacion disponible.

## Requisitos de hardware

- VRAM/DRAM: la carpeta BFP4 ocupa 2,822 GB empaquetados y la BFP8 4,639 GB; el repo completo son 16,1 GB.
- Hardware objetivo: NPU Tensix de Tenstorrent, con la pila tt-metal/ttnn y tt-forge; el ejemplo de la model card usa ttnn.open_device y ttnn.as_tensor con DRAM_MEMORY_CONFIG.
- GPU consumer: no es el objetivo del artefacto, pero la carga con transformers y dtype bfloat16 requiere aproximadamente 8 GB de memoria, por lo que cabe en GPUs consumer con 8 GB o mas si se usa el flujo estandar de transformers.
- Opciones de despliegue: transformers (AutoModelForCausalLM) para carga en GPU/CPU, y ttnn para ejecucion en Tensix; no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI para estos pesos BFP.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Hardware objetivo |
|---|---|---|---|---|---|
| Xylolabs Qwen3-4B-Thinking-2507-Tenstorrent-Tensix | 4.000 M | no especificado (base: 262.144) | BFP4 / BFP8 | Apache 2.0 | Tensix (Tenstorrent) |
| Qwen/Qwen3-4B-Thinking-2507 | 4.000 M | 262.144 | BF16 | Apache 2.0 | GPU/CPU generico |
| Versiones GGUF de Qwen3-4B (comunidad) | 4.000 M | 262.144 | Q4_K_M, Q8_0, etc. | Apache 2.0 | CPU/GPU consumer |

La comparativa se limita a variantes del mismo modelo base, ya que no se dispone de datos de benchmarks que permitan contrastar con otros modelos de 4.000 millones de parametros. La diferencia clave frente a las versiones GGUF es el formato de cuantizacion (BFP orientado a Tensix frente a cuantizacion por bloques para CPU/GPU) y el hardware de destino.

## Limitaciones y advertencias

- La cuantizacion BFP4 introduce una divergencia KL de 0,04599 frente a BF16, considerablemente mayor que la de BFP8 (0,00087); usar BFP4 solo si se tolera esa perdida de fidelidad.
- Los pesos estan pensados para Tensix; cargarlos en GPU mediante transformers funciona, pero no se aprovecha el formato BFP nativo y el rendimiento no esta documentado.
- No se publican benchmarks de tareas (MMLU, HumanEval, GSM8K) para esta variante, por lo que no se puede afirmar su rendimiento real en razonamiento o codigo.
- La evaluacion de calidad cubre solo ingles y coreano; el comportamiento en castellano u otros idiomas no esta medido.
- El modelo base puede alucinar y generar cadenas de pensamiento incorrectas; el modo thinking no garantiza correccion factual.
- Licencia Apache 2.0 permite uso comercial, pero se debe conservar el aviso de cambios (NOTICE) y la atribucion al modelo base.
- El repositorio es un artefacto de cuantizacion de un tercero (Xylolabs), no una publicacion oficial del equipo Qwen; la responsabilidad del empaquetado y de los scripts recae en el autor.
- No se documenta soporte de tool calling, vision ni audio en esta variante.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Qwen3-4B-Thinking-2507-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Thinking-2507
- Codigo de cuantizacion (tensix-bfp-gptq v0.1.0): https://github.com/XylolabsInc/tensix-bfp-gptq/tree/v0.1.0
- Documentacion de Tenstorrent: https://docs.tenstorrent.com
- Qwen3 Technical Report (arXiv): https://arxiv.org/abs/2505.09388
- Benchmarks del autor: https://huggingface.co/Xylolabs/Qwen3-4B-Thinking-2507-Tenstorrent-Tensix/blob/main/BENCHMARKS.md

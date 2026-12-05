# Xylolabs/granite-3.3-8b-instruct-Tenstorrent-Tensix

## Resumen

Granite-3.3-8b-instruct-Tenstorrent-Tensix es una cuantización del modelo ibm-granite/granite-3.3-8b-instruct de IBM, publicada por Xylolabs, orientada específicamente a la ejecución sobre aceleradores NPU de Tenstorrent con arquitecturas Tensix (Wormhole y Blackhole). No se trata de un modelo nuevo entrenado desde cero, sino de un artefacto de pesos optimizado para el hardware de Tenstorrent mediante cuantización en formato block-floating-point (bfloat8_b), con el objetivo de reducir el espacio en memoria y acelerar la inferencia en dichas NPUs.

El modelo base Granite 3.3 de 8.000 millones de parámetros es un transformer decoder-only instructivo de IBM, diseñado para generación de texto, razonamiento, código y tareas empresariales. Esta versión cuantizada conserva la arquitectura y el comportamiento del modelo original, pero reorganiza los pesos para que puedan cargarse directamente en el runtime ttnn/tt-metal de Tenstorrent. Los pesos de atención y MLP se almacenan en bfloat8_b (8 bits de bloque), mientras que el resto de tensores permanecen en bf16.

La relevancia de esta publicación radica en que facilita el despliegue de un modelo de 8B en hardware no convencional (NPUs Tensix) con una pérdida de calidad muy contenida: la divergencia KL media frente a BF16 es de 0,00262, un orden de magnitud inferior a la de una cuantización Q4_K_M de llama.cpp (0,33915). El repositorio ocupa 16,7 GB y la carpeta cuantizada empaquetada pesa 8,871 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (modelo base Granite 3.3 de IBM) |
| Parametros totales | 8.000 millones (aprox., según modelo base) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | bfloat8_b (block-floating-point, 8 bits) en atención y MLP; bf16 en el resto |
| Idiomas soportados | No disponible en la informacion proporcionada (la evaluación KL cubre inglés y coreano) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (carpeta `bfp8/`), con índices `quant4.json` y `model.safetensors.index.json` |

## Arquitectura y entrenamiento

El modelo base es un transformer decoder-only de 8.000 millones de parámetros desarrollado por IBM dentro de la familia Granite 3.3. Esta publicación no entrena ni afina el modelo: parte de los pesos de ibm-granite/granite-3.3-8b-instruct y aplica una cuantización post-entrenamiento en formato block-floating-point bfloat8_b sobre las matrices de atención y de las capas MLP, manteniendo el resto de tensores en bf16. El proceso se apoya en las herramientas `pack_tensix.py` y `verify_grid.py` de Xylolabs, que empaquetan y verifican los pesos para su carga en el runtime ttnn.

La innovación técnica principal es la adaptación del formato bfloat8_b al layout TILE de ttnn y a la memoria DRAM de las NPUs Tensix, de modo que las matrices puedan cargarse directamente en el dispositivo sin conversiones adicionales en tiempo de ejecución. La evaluación de calidad se realizó calculando la divergencia KL media frente a BF16 sobre 15.840 posiciones de texto en inglés y coreano (WikiText-2 test y Wikipedia en coreano), tanto en texto plano como con la plantilla de chat, con un límite de KL media fijado en 1,5 veces la referencia Q4_K_M.

## Capacidades

- Generación de texto instructivo y conversacional multi-turno, heredadas del modelo base Granite 3.3.
- Razonamiento y resolución de tareas de conocimiento general (capacidades del modelo base; no se detallan métricas específicas en esta publicación).
- Generación de código y tareas de programación, según las capacidades del modelo base.
- Soporte de plantilla de chat (`apply_chat_template`) para diálogos estructurados.
- Ejecución en NPUs Tenstorrent Tensix (Wormhole, Blackhole) mediante ttnn/tt-metal.
- Compatibilidad con el ecosistema Hugging Face Transformers para carga y ejecución en CPU/GPU con `dtype="bfloat16"`.
- Capacidades multilingües del modelo base (la validación de esta cuantización cubre inglés y coreano).
- No se documentan en esta publicación capacidades de tool calling, agentes, visión ni audio específicas de esta versión cuantizada.

## Casos de uso

- Despliegue en aceleradores Tenstorrent: el caso principal es ejecutar un modelo de 8B en NPUs Tensix (Wormhole o Blackhole) aprovechando la cuantización bfloat8_b para reducir el uso de DRAM y aumentar el throughput en comparación con BF16.
- Inferencia en entornos con memoria limitada: la carpeta empaquetada de 8,871 GB permite alojar el modelo en dispositivos con menos memoria que los 16,34 GB requeridos por BF16, manteniendo una divergencia KL muy baja (0,00262).
- Servicios de generación de texto conversacional: al conservar la plantilla de chat del modelo base, puede usarse para asistentes multi-turno en producción sobre hardware Tenstorrent.
- Prototipado e investigación en hardware no convencional: útil para equipos que evalúan el rendimiento de modelos instructivos en NPUs Tensix y comparan la calidad frente a cuantizaciones estándar como Q4_K_M.
- Pipelines de generación de código asistida: el modelo base está orientado a tareas de programación, por lo que esta versión puede integrarse en flujos de autocompletado o revisión de código ejecutados en NPUs.
- Validación de toolchains de cuantización: los scripts `pack_tensix.py` y `verify_grid.py` permiten verificar el empaquetado y la integridad de los pesos, lo que resulta útil para ingeniería de despliegue y control de calidad.
- Evaluación comparativa de calidad de cuantización: la métrica KL publicada facilita comparar bfloat8_b frente a BF16 y Q4_K_M en experimentos de compresión de modelos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la información disponible. La model card únicamente proporciona métricas de fidelidad de cuantización:

| Formato | Tamano empaquetado (GB) | KL media a BF16 |
|---|---|---|
| `bfp8/` (bfloat8_b) | 8,871 | 0,00262 |
| BF16 (modelo base) | 16,34 | 0 |
| Q4_K_M (llama.cpp) | 4,943 | 0,33915 |

La evaluación KL cubre 15.840 posiciones de texto en inglés y coreano (WikiText-2 test y Wikipedia en coreano), en texto plano y con plantilla de chat.

## Requisitos de hardware

- VRAM/memoria estimada: 8,871 GB para los pesos empaquetados en bfloat8_b; 16,34 GB si se carga en BF16.
- Hardware objetivo: NPUs Tenstorrent Tensix, arquitecturas Wormhole y Blackhole, mediante el runtime ttnn/tt-metal y tt-forge.
- GPU de consumo: no se documenta compatibilidad nativa con GPU de consumo; los pesos pueden cargarse en Transformers con `device_map="auto"` y `dtype="bfloat16"`, lo que requeriría aproximadamente 16 GB de memoria.
- Opciones de despliegue: ttnn (Tenstorrent), Hugging Face Transformers; no se mencionan vLLM, llama.cpp, Ollama ni TGI para esta versión.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| granite-3.3-8b-instruct-Tenstorrent-Tensix | 8B | No disponible | bfloat8_b / safetensors | Apache 2.0 | Hugging Face |
| ibm-granite/granite-3.3-8b-instruct (BF16) | 8B | No disponible | BF16 / safetensors | Apache 2.0 | Hugging Face |
| granite-3.3-8b-instruct Q4_K_M (llama.cpp) | 8B | No disponible | GGUF Q4_K_M | Apache 2.0 | Hugging Face / llama.cpp |

La comparación se limita a variantes del mismo modelo base, ya que la información proporcionada no incluye datos de rendimiento frente a otros modelos de 8B. La ventaja de esta versión es su fidelidad de cuantización (KL 0,00262 frente a 0,33915 de Q4_K_M) y su integración con NPUs Tensix; su desventaja es el mayor tamaño empaquetado (8,871 GB frente a 4,943 GB).

## Limitaciones y advertencias

- Es una cuantización post-entrenamiento: puede introducir degradaciones menores en tareas sensibles, aunque la KL media publicada es muy baja.
- El modelo base puede alucinar y presenta los sesgos inherentes a sus datos de entrenamiento; esta versión no los corrige.
- La longitud de contexto e idiomas soportados no se detallan en la información disponible; la validación de cuantización solo cubre inglés y coreano.
- La ejecución nativa requiere hardware Tenstorrent Tensix y el stack ttnn/tt-metal; no está optimizada para GPU convencionales.
- No se documentan capacidades de tool calling, agentes o multimodalidad específicas para esta versión.
- Licencia Apache 2.0 permite uso comercial, pero se recomienda revisar el archivo NOTICE y la licencia del modelo base.
- El repositorio fue renombrado el 2026-11-27 desde `granite-3.3-8b-instruct-Tenstorrent-Tensix-BFP8`; los enlaces antiguos pueden redirigir.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/granite-3.3-8b-instruct-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/ibm-granite/granite-3.3-8b-instruct
- Repositorio de código tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Documentación de Tenstorrent: https://docs.tenstorrent.com
- Licencia: https://huggingface.co/Xylolabs/granite-3.3-8b-instruct-Tenstorrent-Tensix/blob/main/LICENSE

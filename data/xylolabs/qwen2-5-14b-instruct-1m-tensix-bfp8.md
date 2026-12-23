# Xylolabs/Qwen2.5-14B-Instruct-1M-Tensix-BFP8

## Resumen

Xylolabs/Qwen2.5-14B-Instruct-1M-Tensix-BFP8 es una cuantización en bloque de punto flotante (block floating point) del modelo Qwen/Qwen2.5-14B-Instruct-1M, empaquetada en formato de teselas (tile-packed) para aceleradores Tenstorrent Tensix (Wormhole y Blackhole). El modelo mantiene la arquitectura y capacidades del Qwen2.5-14B-Instruct-1M original, pero reorganiza y cuantiza los pesos para ejecutarse mediante el runtime tensix-runner sobre NPUs de Tenstorrent en lugar de GPUs convencionales.

El repositorio publica dos variantes empaquetadas: BFP8 (atención y MLP en bfloat8_b, resto en bf16; 17,161 GB empaquetados) y BFP4 (gate/up del MLP en bfloat4_b, atención y down del MLP en bfloat8_b, resto en bf16; 13,764 GB). La variante BFP8 presenta una divergencia media de KL frente a BF16 de 0,00197 sobre 16.184 posiciones de texto en inglés y coreano, lo que la hace especialmente adecuada cuando se prioriza fidelidad numérica frente a ahorro de memoria.

Su relevancia actual radica en que ofrece una vía de despliegue de un modelo de 14B con ventana de contexto de 1M tokens sobre hardware no-GPU, con métricas de rendimiento y consumo energético medidas en un chip Blackhole p300c (78,1 W de consumo de placa y 2,749 J/token en decodificación con BFP4).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen2.5-14B-Instruct-1M), pesos en block floating point empaquetados en teselas Tensix |
| Parametros totales | No disponible (el recuento del Hub no está verificado; el modelo base es de 14B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 1M tokens (heredada del modelo base Qwen2.5-14B-Instruct-1M) |
| Tipos de cuantizacion | bfloat8_b (BFP8), bfloat4_b (BFP4), bf16 para capas no cuantizadas |
| Idiomas soportados | Inglés (etiqueta oficial); el modelo base Qwen2.5 soporta múltiples idiomas |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors empaquetados en teselas Tensix (carpetas bfp4-packed/ y bfp8-packed/) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen2.5-14B-Instruct-1M, un transformer denso de 14B parámetros con ventana de contexto extendida a 1M tokens. Xylolabs no reentrena el modelo: aplica una cuantización en bloque de punto flotante (block floating point) específica para el formato numérico de los núcleos Tensix de Tenstorrent, que emplea tipos como bfloat8_b y bfloat4_b con exponente compartido por bloque. Los pesos resultantes se empaquetan en teselas para su carga directa en Wormhole y Blackhole mediante el runtime tensix-runner (versión v0.2.0 o superior, con Dual-Chunk Attention).

En la variante BFP8 se cuantizan atención y MLP a bfloat8_b y el resto permanece en bf16; en la BFP4, las proyecciones gate/up del MLP pasan a bfloat4_b, atención y down del MLP a bfloat8_b y el resto a bf16. La fidelidad se mide como divergencia KL media frente a BF16 sobre 16.184 posiciones de WikiText-2 y Wikipedia en coreano: 0,00197 para BFP8 y 0,07850 para BFP4. No se dispone de información sobre datos de entrenamiento, RLHF/DPO ni innovaciones de decodificación especulativa en la información proporcionada.

## Capacidades

- Generación de texto en inglés con contexto de hasta 1M tokens (capacidad heredada del modelo base).
- Razonamiento, código y matemáticas (capacidades del Qwen2.5-14B-Instruct-1M original).
- Soporte de etiquetas think para modo de razonamiento (según el modelo base).
- Capacidades multilingües del modelo base, aunque la model card etiqueta únicamente inglés.
- Ejecución en NPUs Tenstorrent Wormhole y Blackhole mediante tensix-runner.
- Decodificación trazada (traced) con coincidencia exacta greedy 32/32 frente a modo eager en las pruebas publicadas.
- No se documenta soporte específico de tool calling, function calling ni agentes en la información disponible.

## Casos de uso

- Despliegue en hardware Tenstorrent: el modelo está empaquetado para Wormhole y Blackhole, por lo que se usa con tensix-runner en lugar de GPUs; es adecuado cuando se busca inferencia de un 14B con bajo consumo energético (78,1 W de placa en Blackhole p300c).
- Procesamiento de documentos largos: la ventana de 1M tokens permite analizar contratos, informes o bases de código extensas en una sola pasada sin troceado agresivo.
- Servicio de generación de texto en inglés con requisitos de fidelidad numérica: la variante BFP8 (KL 0,00197) es la opción cuando la precisión frente a BF16 es prioritaria.
- Escenarios con restricciones de memoria: la variante BFP4 reduce el peso empaquetado a 13,764 GB frente a 17,161 GB de BFP8, útil en configuraciones con NPUs de memoria limitada.
- Evaluación e investigación de cuantización block floating point: el repositorio publica métricas de KL y comparativas en BENCHMARKS.md, lo que lo convierte en material de referencia para estudiar el impacto de bfloat8_b y bfloat4_b.
- Prototipado en clústeres de bajo consumo: con 2,749 J/token en decodificación (BFP4, un chip), encaja en entornos donde el coste energético por token es un criterio de diseño.
- Integración en pipelines de inferencia con transformers: al publicarse en safetensors y con librería transformers, puede cargarse en flujos estándar cuando se disponga de soporte para el formato empaquetado.

## Benchmarks y rendimiento

Rendimiento medido en un chip Tenstorrent Blackhole p300c (QuietBox 2, tensix-runner y tensix-kernels del 21-12-2026, decodificación trazada de un solo usuario, mediana de 3 ejecuciones):

| Carpeta | Chips | pp512 (tok/s) | tg128 d0 (tok/s) | tg128 d4096 (tok/s) | tg512 (tok/s) | Consumo de placa | Energía |
|---|---:|---:|---:|---:|---:|---:|---:|
| bfp4-packed/ | 1 | 2.164,56 | 27,75 | 25,73 | 28,39 | 78,1 W | 2,749 J/tok |
| bfp4-packed/ | 2 | 1.722,49 | 36,61 | 33,21 | - | - | - |

Fidelidad frente a BF16 (divergencia KL media sobre 16.184 posiciones de WikiText-2 y Wikipedia en coreano):

| Carpeta | Formato | Tamaño empaquetado (GB) | KL media vs BF16 |
|---|---|---:|---:|
| bfp4-packed/ | gate/up MLP bfloat4_b; atención y down MLP bfloat8_b; resto bf16 | 13,764 | 0,07850 |
| bfp8-packed/ | atención y MLP bfloat8_b; resto bf16 | 17,161 | 0,00197 |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- Hardware objetivo: NPUs Tenstorrent Wormhole y Blackhole (no GPUs). El rendimiento publicado corresponde a un chip Blackhole p300c.
- VRAM: no aplica; el modelo se ejecuta en memoria de las NPUs Tensix. Tamaño empaquetado: 17,161 GB (BFP8) y 13,764 GB (BFP4).
- GPU consumer: no soportado de forma nativa; el formato de pesos está empaquetado en teselas Tensix y requiere tensix-runner.
- Despliegue: tensix-runner v0.2.0 o superior (con Dual-Chunk Attention); descarga mediante hf download con filtro --include "bfp4-packed/*".
- Latencia y throughput: 27,75 tok/s en tg128 d0 y 25,73 tok/s en tg128 d4096 con un chip (BFP4); 36,61 tok/s y 33,21 tok/s con dos chips; prefill pp512 de 2.164,56 tok/s con un chip.
- Consumo: 78,1 W de placa y 2,749 J/token en el caso de un chip con BFP4.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Qwen2.5-14B-Instruct-1M-Tensix-BFP8 (este) | 14B (base) | 1M | Tensix BFP8/BFP4 empaquetado | Apache 2.0 | Hugging Face, 42 descargas |
| Qwen/Qwen2.5-14B-Instruct-1M | 14B | 1M | safetensors BF16 | Apache 2.0 | Hugging Face (modelo base) |
| Xylolabs/Qwen2.5-14B-Instruct-1M-Tensix-BFP4 (misma familia) | 14B (base) | 1M | Tensix BFP4 empaquetado | Apache 2.0 | Incluido en el mismo repositorio (bfp4-packed/) |

No se dispone de datos de benchmarks de tareas para comparar el rendimiento frente a otras cuantizaciones (GPTQ, AWQ, GGUF) del mismo modelo base.

## Limitaciones y advertencias

- El modelo está empaquetado exclusivamente para NPUs Tenstorrent Tensix; no es ejecutable en GPUs ni en llama.cpp, vLLM u Ollama sin conversión.
- La model card etiqueta únicamente inglés como idioma, aunque las métricas de KL se calcularon también sobre coreano.
- La variante BFP4 introduce una divergencia KL de 0,07850 frente a BF16, unas 40 veces mayor que BFP8 (0,00197); puede degradar tareas sensibles a la precisión numérica.
- El recuento de parámetros del Hub no está verificado; no debe inferirse tamaño de pesos ni VRAM a partir de él.
- Proyecto comunitario independiente: no está afiliado, respaldado ni patrocinado por Tenstorrent Inc.; Tenstorrent, Tensix, Blackhole y Wormhole son marcas registradas de Tenstorrent Inc.
- Riesgo de alucinación inherente al modelo base Qwen2.5-14B-Instruct-1M; no se documentan evaluaciones de seguridad ni de sesgos en la información disponible.
- El rendimiento publicado corresponde a una configuración concreta (tensix-runner y tensix-kernels del 21-12-2026, decodificación trazada de un solo usuario); puede variar con otras versiones o cargas.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen2.5-14B-Instruct-1M-Tensix-BFP8
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-14B-Instruct-1M
- Guía de ejecución (Model Zoo): https://modelzoo.xylolabs.com/m/qwen2.5-14b-instruct-1m-tenstorrent-tensix/
- Repositorio tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks: https://huggingface.co/Xylolabs/Qwen2.5-14B-Instruct-1M-Tensix-BFP8/blob/main/BENCHMARKS.md

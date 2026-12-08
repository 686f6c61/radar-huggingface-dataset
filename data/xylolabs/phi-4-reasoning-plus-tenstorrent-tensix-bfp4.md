# Xylolabs/Phi-4-reasoning-plus-Tenstorrent-Tensix-BFP4

## Resumen

Phi-4-reasoning-plus-Tenstorrent-Tensix-BFP4 es una versión cuantizada del modelo microsoft/Phi-4-reasoning-plus, adaptada específicamente para su ejecución sobre aceleradores NPU de Tenstorrent (arquitectura Tensix) mediante el stack tt-metal y la librería ttnn. La cuantización la ha desarrollado Xylolabs y emplea formatos de bloque de coma flotante (block floating point) propios del hardware: bfloat4_b para las capas MLP y bfloat8_b para la atención, manteniendo el resto de tensores en bf16. El resultado es un checkpoint de 14.659.507.200 parámetros empaquetado en 11,03 GB, frente a los aproximadamente 29,3 GB del repositorio completo.

El modelo hereda las capacidades de razonamiento del Phi-4-reasoning-plus original de Microsoft, un transformer denso de 14B parámetros orientado a tareas de razonamiento multi-paso, matemáticas y código, que genera un bloque de pensamiento (etiquetas think) antes de emitir la respuesta final. Esta versión cuantizada conserva esa dinámica de generación y está pensada para desplegar cargas de inferencia de razonamiento en hardware Tenstorrent, no en GPU convencionales.

La relevancia actual radica en que permite ejecutar un modelo de razonamiento de 14B en NPUs Tensix con una degradación de calidad medida y acotada: la divergencia KL media frente a BF16 es de 0,0212 sobre 14.528 posiciones de una referencia bilingüe inglés/coreano. La licencia MIT, heredada del modelo original, facilita su uso comercial, aunque el soporte de idiomas declarado se limita al inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de microsoft/Phi-4-reasoning-plus) |
| Parametros totales | 14.659.507.200 |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | BFP4: MLP en bfloat4_b, atención en bfloat8_b, resto en bf16 (block floating point para Tensix) |
| Idiomas soportados | en (inglés) |
| Licencia | MIT |
| Formato de pesos | safetensors (empaquetados para tt-metal/ttnn; incluye quant4.json, model.safetensors.index.json, pack_tensix.py y verify_grid.py) |

## Arquitectura y entrenamiento

El modelo base, microsoft/Phi-4-reasoning-plus, es un transformer denso de 14B parámetros entrenado por Microsoft con un enfoque explícito en razonamiento: genera un bloque de pensamiento antes de la respuesta y está optimizado para matemáticas, código y razonamiento multi-paso. Esta ficha no dispone de los detalles del dataset de entrenamiento original (número de tokens, composición, uso de RLHF o DPO), por lo que se indican como no disponibles.

La innovación de esta variante es la cuantización para Tensix. Xylolabs aplica block floating point con dos formatos: bfloat4_b en las proyecciones MLP (donde el error es más tolerado) y bfloat8_b en las proyecciones de atención (más sensibles), dejando el resto de tensores en bf16. El repositorio incluye utilidades para empaquetar matrices en ttnn (pack_tensix.py) y verificar la rejilla de cuantización (verify_grid.py), además de un fichero quant4.json que describe el formato asignado a cada capa. La calidad se valida con la divergencia KL media frente a BF16 (0,0212) sobre 14.528 posiciones de una referencia inglés/coreano.

## Capacidades

- Generación de texto con razonamiento explícito: emite un bloque de pensamiento (etiquetas think) antes de la respuesta final.
- Razonamiento matemático y resolución de problemas multi-paso, heredado del Phi-4-reasoning-plus.
- Generación y comprensión de código.
- Generación de texto general y respuesta a instrucciones en inglés.
- Plantilla de chat compatible con apply_chat_template de transformers.
- Inferencia sobre NPU Tenstorrent Tensix mediante ttnn (bfloat4_b / bfloat8_b).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades multimodales (visión, audio): no disponibles; el pipeline es text-generation.
- Capacidades multilingües: limitadas al inglés según la model card.

## Casos de uso

- Inferencia de razonamiento en NPUs Tenstorrent: desplegar un modelo de 14B con cadena de pensamiento en aceleradores Tensix usando tt-metal y ttnn, aprovechando el empaquetado BFP4 para reducir la huella de memoria a 11,03 GB.
- Asistencia en matemáticas y problemas cuantitativos: el modelo genera pasos intermedios antes de la respuesta, útil en herramientas educativas o de validación de cálculos donde se requiere trazar el razonamiento.
- Generación de código en pipelines internos: integrado vía transformers con plantilla de chat, puede producir fragmentos de código y explicaciones paso a paso en entornos de desarrollo con hardware Tenstorrent.
- Prototipado de agentes de razonamiento: la estructura de bloque de pensamiento permite separar la traza de razonamiento de la salida final para auditoría o evaluación.
- Evaluación de cuantización en hardware: servir como referencia para medir el impacto de BFP4/BFP8 en calidad (KL 0,0212) frente a BF16 en despliegues Tensix.
- Investigación sobre eficiencia energética en NPU: comparar throughput y consumo de un modelo de razonamiento de 14B cuantizado en Tensix frente a alternativas en GPU.
- Servicio de texto en inglés con requisitos de licencia permisiva: al ser MIT, puede integrarse en productos comerciales que solo necesiten inglés.

## Benchmarks y rendimiento

La model card solo publica la métrica de fidelidad de cuantización frente a BF16. No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

| Metrica | Valor |
|---|---|
| Divergencia KL media vs BF16 | 0,0211821047483 |
| Posiciones evaluadas | 14.528 |
| Referencia | 16 secuencias inglés/coreano |
| Tamano empaquetado (BFP4) | 11,03 GB |

## Requisitos de hardware

- Hardware objetivo: NPU Tenstorrent Tensix (stack tt-metal + ttnn). No está pensado para GPU convencional, aunque los pesos safetensors pueden cargarse en transformers con dtype bfloat16 y device_map auto.
- VRAM/RAM estimada: 11,03 GB empaquetado en BFP4; en carga BF16 vía transformers el checkpoint completo ronda los 29,3 GB del repositorio.
- GPU recomendadas: no aplica para el formato Tensix; para la carga BF16 de referencia se necesitaría una GPU con al menos ~30 GB (A100 40 GB, H100, o varias consumer con suficiente memoria).
- Cabe en GPU consumer: solo en el formato BF16 con GPUs de 24 GB o más si se trocea; el objetivo real es la NPU Tensix.
- Opciones de despliegue: ttnn (tt-metal) para Tensix; transformers para la carga de referencia; vLLM, llama.cpp, Ollama y TGI no están documentados para este formato.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato/hardware | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Phi-4-reasoning-plus-Tenstorrent-Tensix-BFP4 (este) | 14,66B | no disponible | BFP4 Tensix (11,03 GB) | MIT | Hugging Face |
| microsoft/Phi-4-reasoning-plus | 14,66B | no disponible | BF16 safetensors | MIT | Hugging Face |
| Phi-4-reasoning (Microsoft) | ~14B | no disponible | BF16 safetensors | MIT | Hugging Face |
| Otras cuantizaciones de Phi-4-reasoning-plus (GGUF, AWQ) | ~14,66B | no disponible | GGUF/AWQ para GPU/CPU | MIT | Hugging Face (comunidad) |

La comparativa se limita a variantes del mismo modelo base porque no se dispone de datos de rendimiento de tareas que permitan contrastar con arquitecturas distintas.

## Limitaciones y advertencias

- Soporte de idiomas declarado únicamente en inglés; el rendimiento en castellano no está garantizado.
- La cuantización introduce degradación medible (KL 0,0212 frente a BF16); en tareas de razonamiento largo el error puede acumularse.
- Riesgo de alucinación inherente al modelo base, especialmente en dominios factuales y matemáticas complejas.
- El formato BFP4 está atado al hardware Tensix; no es portable directamente a GPUs sin reconversión.
- No hay datos publicados de benchmarks de tareas para esta variante cuantizada.
- La licencia MIT permite uso comercial, pero conviene revisar NOTICE y CODE_LICENSE (Apache 2.0 para las herramientas pack_tensix.py y verify_grid.py).
- La fecha de creación del repositorio (2026-11-13) y las actualizaciones recientes indican un artefacto joven; validar estabilidad antes de producción.
- El bloque de pensamiento consume tokens adicionales; hay que dimensionar max_new_tokens en consecuencia (el ejemplo usa 4096).

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Phi-4-reasoning-plus-Tenstorrent-Tensix-BFP4
- Modelo base: https://huggingface.co/microsoft/Phi-4-reasoning-plus
- Repositorio de código (tensix-bfp-gptq v0.1.0): https://github.com/XylolabsInc/tensix-bfp-gptq/tree/v0.1.0
- Herramientas: https://github.com/XylolabsInc/tensix-bfp-gptq/tree/v0.1.0/tools
- Documentación Tenstorrent: https://docs.tenstorrent.com
- Benchmarks detallados: BENCHMARKS.md dentro del repositorio de Hugging Face

# ruwwww/lightdecision-1-4b-w4a8-convrot

## Resumen

LightDecision-1 4B es un modelo de decisión desarrollado por el usuario shenjunhao (repo base `shenjunhao/lightdecision-1-4b`), y esta ficha describe la variante cuantizada publicada por el usuario ruwwww bajo el identificador `ruwwww/lightdecision-1-4b-w4a8-convrot`. No se trata de un modelo de lenguaje generativo al uso, sino de un checkpoint orientado a tareas de decisión, con una cabeza de decisión en FP32 y un backbone no lineal, según se desprende de la model card del artefacto.

El artefacto aplica cuantización W4A8 (pesos INT4, activaciones INT8) mediante la técnica ConvRot, con rotación Hadamard regular y kernels CUDA empaquetados del stack Comfy-Kitchen. El resultado es un checkpoint autocontenido que reduce el peso en reposo de 9,12 GB en bf16 a 2,88 GB, una reducción de 3,16x, manteniendo una paridad de decisión declarada de JS medio 1,4e-3 y 24/24 top-1 sobre una suite de 36 casos.

La relevancia de esta ficha es doble: por un lado documenta una técnica de cuantización poco habitual (W4A8 con rotación Hadamard) aplicada a un modelo de 4B parámetros; por otro, advierte de que la información pública disponible es muy limitada, ya que el repositorio no incluye pipeline declarado, idiomas ni benchmarks estándar, y el modelo base no está descrito en detalle en la información proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Backbone no lineal con linears y cabeza de decisión FP32 (detalle de arquitectura no disponible) |
| Parametros totales | 4B (según nombre del modelo; no confirmado en la model card) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | W4A8: pesos INT4, activaciones INT8; ConvRot con group size 256; embedding de tokens en INT8; cabeza de decisión en FP32 |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | Checkpoint propio del runtime LightDecision (no se indica safetensors ni GGUF) |

## Arquitectura y entrenamiento

La información disponible no describe la arquitectura interna del modelo base más allá de indicar que contiene linears, un token embedding, tensores de backbone no lineal y una cabeza de decisión en FP32. No se especifica si el backbone es un transformer, un SSM o una arquitectura híbrida, ni se detallan el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO.

La innovación técnica documentada corresponde al proceso de cuantización, no al entrenamiento. El artefacto emplea ConvRot con rotación Hadamard regular y group size 256, empaquetado con kernels CUDA de Comfy-Kitchen. El loader instala los módulos empaquetados sobre un esqueleto en meta-device, de modo que los linears bf16 de 9 GB nunca se asignan en memoria. La cuantización se describe como memory-first: prompts largos pueden ser más rápidos y prompts cortos ligeramente más lentos. Las mediciones se realizaron en una RTX 5060 Ti de 16 GB (sm_120) con PyTorch 2.13, Transformers 5.12.1 y `fla-core==0.5.2`.

## Capacidades

- Tareas de decisión: el modelo expone una cabeza de decisión en FP32 y se ejecuta mediante peticiones de tipo decisión (`examples/decision.json`), no mediante generación de texto libre.
- Inferencia con cuantización W4A8: soporta ejecución con pesos INT4 y activaciones INT8 a través del runtime LightDecision.
- Paridad de decisión: la model card declara JS medio de 1,4e-3 y 24/24 top-1 sobre una suite de 36 casos frente al modelo bf16.
- Servicio HTTP: el comando `lightdecision serve` levanta un endpoint en el puerto indicado y `GET /health` reporta `"quantization": "w4a8"`.
- Generación de texto: no disponible en la información proporcionada.
- Razonamiento, código, matemáticas o visión: no disponible en la información proporcionada.
- Tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y multi-step reasoning: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.

## Casos de uso

- Despliegue en GPU de consumo: el checkpoint de 2,88 GB permite ejecutar un modelo de 4B en tarjetas de 16 GB o menos, algo inviable con los linears bf16 de 9,12 GB, lo que facilita prototipado local en estaciones de trabajo con RTX 5060 Ti u similares.
- Servicio de decisión de baja latencia: mediante `lightdecision serve --port 8091` se puede exponer un endpoint HTTP para integrar el modelo en pipelines internos que necesiten clasificación o decisión automatizada, con verificación de estado vía `GET /health`.
- Evaluación de técnicas de cuantización: investigadores que estudien W4A8 con rotación Hadamard pueden usar este artefacto como referencia reproducible, comparando la paridad de decisión declarada (JS 1,4e-3) frente al modelo bf16.
- Entornos con VRAM restringida: la carga sobre meta-device evita asignar los linears de 9 GB, lo que permite desplegar en GPUs donde el modelo original no cabría, a costa de una posible penalización en prompts cortos.
- Pruebas de integración con Comfy-Kitchen: equipos que evalúen los kernels CUDA de Comfy-Kitchen pueden usar este checkpoint como caso de prueba real con group size 256 y activaciones bf16.
- Prototipado de sistemas de decisión en producción: al tener licencia MIT, el artefacto puede incorporarse en productos comerciales internos sin restricciones de licencia, siempre que se validen los sesgos y la precisión en el dominio concreto.

## Benchmarks y rendimiento

La model card solo aporta métricas de paridad de decisión frente al modelo bf16, no benchmarks estándar (MMLU, HumanEval, GSM8K, etc.).

| Metrica | bf16 | W4A8 ConvRot |
|---|---|---|
| Pesos en reposo | 9,12 GB | 2,88 GB |
| Reduccion de memoria | 1,00x | 3,16x |
| Paridad de decision (suite 36 casos) | referencia | JS medio 1,4e-3, 24/24 top-1 |

No se han publicado resultados de benchmarks estándar en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2,88 GB de pesos más overhead de activaciones y runtime; la model card no detalla el consumo total.
- GPU recomendadas: RTX 5060 Ti 16 GB (sm_120) es la plataforma de medición declarada; no se especifican otras.
- Cabe en GPU de consumo: sí, con 2,88 GB de pesos el modelo cabe en GPUs consumer de 8 GB o más, aunque no se confirma el consumo real de activaciones.
- Opciones de despliegue: runtime LightDecision (`lightdecision infer` y `lightdecision serve`); no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; la model card solo indica que prompts largos pueden ser más rápidos y prompts cortos ligeramente más lentos respecto a bf16.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables de la misma categoría (modelos de decisión de 4B) en la documentación proporcionada.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| LightDecision-1 4B W4A8 ConvRot | 4B (no confirmado) | no disponible | MIT | Hugging Face |
| Modelos comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Información pública muy escasa: el repositorio no declara pipeline, idiomas, contexto ni benchmarks estándar, lo que impide evaluar su calidad fuera de la suite de paridad de 36 casos.
- Paridad de decisión limitada: la métrica declarada (JS 1,4e-3, 24/24 top-1) procede de una suite reducida y del propio autor; no sustituye a una validación independiente.
- Penalización en prompts cortos: la cuantización es memory-first y puede ser más lenta que bf16 en entradas cortas.
- Dependencia del runtime: requiere el runtime LightDecision y los kernels Comfy-Kitchen; no hay soporte documentado para ecosistemas estándar como vLLM o llama.cpp.
- Sesgos conocidos: no disponible en la información proporcionada.
- Riesgo de alucinación: no evaluable sin benchmarks de generación; el modelo se orienta a decisión, no a texto libre.
- Restricciones de licencia: MIT, permite uso comercial, pero conviene revisar la licencia del modelo base `shenjunhao/lightdecision-1-4b` antes de producción.
- Fecha de creación del artefacto: 2026-12-05, sin descargas ni likes registrados en el momento de la consulta.

## Enlaces

- Repositorio Hugging Face del artefacto: https://huggingface.co/ruwwww/lightdecision-1-4b-w4a8-convrot
- Modelo base: https://huggingface.co/shenjunhao/lightdecision-1-4b
- Repositorio del proyecto LightDecision-1: https://github.com/LightDecision/lightdecision-1

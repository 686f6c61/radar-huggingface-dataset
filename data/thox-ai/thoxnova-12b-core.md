# Thox-ai/ThoxNova-12B-Core

## Resumen

ThoxNova-12B-Core es un ajuste fino de tipo chat publicado por Thox-ai (THOX.ai) sobre el modelo base google/gemma-4-12b-it. Se distribuye como un adaptador LoRA de rango 8 en formato safetensors, acompanado de dos builds GGUF cuantizados (Q4_K_M de 7,38 GB y Q5_K_M de 8,55 GB) dentro del mismo repositorio, de modo que el modelo ejecutable llega en un unico paquete. El mismo adaptador se publica tambien como ThoxNova-12B-Agent con una capa de persona distinta.

El modelo resuelve el caso de uso de chat local-first y en el borde (on-device y edge) dentro del ecosistema THOX, con una postura de generacion "conservadora" segun el autor. La relevancia actual radica en su empaquetado: adaptador mas GGUFs listos para Ollama y llama.cpp, con acceso publico y sin gating, lo que simplifica el despliegue en entornos con recursos limitados.

Los pesos del adaptador suman 11.907.350.576 parametros en safetensors (heredados del modelo base de 12B), el repositorio ocupa 16,1 GB y la licencia declarada es Apache-2.0, aunque el modelo base remite a los terminos de licencia de Gemma 4 de Google.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base google/gemma-4-12b-it) con adaptador LoRA de rango 8 |
| Parametros totales | 11.907.350.576 (12B, segun safetensors) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (7,38 GB), Q5_K_M (8,55 GB); adaptador en safetensors |
| Idiomas soportados | en (ingles) |
| Licencia | Apache-2.0 (adaptador y anadidos); modelo base sujeto a la licencia de Gemma 4 |
| Formato de pesos | safetensors (adaptador LoRA), GGUF (Q4_K_M, Q5_K_M) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de rango 8 aplicado sobre google/gemma-4-12b-it, un transformer denso de 12B parametros. El adaptador se entrena mediante SFT (supervised fine-tuning) segun las etiquetas del repositorio, y se distribuye junto con las conversiones GGUF realizadas por THOX. No se especifica en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo etapas de RLHF o DPO.

La innovacion practica del paquete es el empaquetado: el repositorio incluye el adaptador safetensors (131.234.472 bytes) y dos builds GGUF cuantizados, lo que permite dos rutas de carga (Transformers + PEFT o llama.cpp/Ollama) sin depender de conversiones externas. La plantilla de chat es la de Gemma (`<start_of_turn>user ... <end_of_turn>` y `<start_of_turn>model`).

## Capacidades

- Generacion de texto conversacional en ingles con postura "conservadora" segun el autor.
- Chat multi-turno mediante la plantilla de turnos de Gemma.
- Ejecucion local en Ollama y llama.cpp a traves de los GGUFs incluidos.
- Carga como adaptador PEFT sobre el modelo base con Transformers.
- Despliegue en el borde y en dispositivos con recursos limitados (local-first).
- No se documentan capacidades de tool calling, agentes, vision, audio ni modo thinking en la informacion disponible.

## Casos de uso

- Chat local en estaciones de trabajo: cargar el GGUF Q4_K_M (7,38 GB) en Ollama permite un asistente conversacional sin conexion en equipos con GPU de consumo.
- Despliegue en el borde: el build Q4_K_M cabe en GPUs de 8-12 GB de VRAM, adecuado para dispositivos locales con requisitos de privacidad.
- Prototipado rapido con PEFT: adjuntar el adaptador al modelo base con Transformers permite experimentar con la persona Core sin descargar pesos completos adicionales.
- Integracion en pipelines llama.cpp: usar el GGUF Q5_K_M (8,55 GB) para mayor fidelidad en tareas de generacion de texto en servidores sin GPU dedicada.
- Evaluacion de adaptadores LoRA: comparar Core frente a Agent (misma base, distinta capa de persona) para estudiar el efecto del ajuste fino en el comportamiento conversacional.
- Base para fine-tuning posterior: el adaptador de rango 8 sirve como punto de partida para ajustes especificos de dominio sobre Gemma-4-12B-IT.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: Q4_K_M unos 7,4 GB de pesos mas overhead de contexto (aproximadamente 8-10 GB en total); Q5_K_M unos 8,6 GB de pesos (aproximadamente 9-11 GB en total).
- GPU recomendadas: RTX 4090 (24 GB), RTX 3090 (24 GB), A100/H100 para despliegues de mayor concurrencia.
- Cabe en GPU de consumo: si, en tarjetas de 12 GB o mas para Q4_K_M; 16 GB o mas para Q5_K_M con contexto amplio.
- Opciones de despliegue: Ollama (`ollama run Thox-ai/thoxnova-12b-core`), llama.cpp (`llama-cli`), Transformers + PEFT para el adaptador.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| ThoxNova-12B-Core | 12B (LoRA r8 sobre Gemma-4-12B-IT) | no disponible | Apache-2.0 (adaptador) | Publico, sin gating, HF + Ollama |
| google/gemma-4-12b-it | 12B | no disponible | Licencia Gemma 4 | Publico en HF |
| ThoxNova-12B-Agent | 12B (mismo adaptador, otra persona) | no disponible | Apache-2.0 (adaptador) | Publico en HF |

No se dispone de datos de rendimiento comparativo en la informacion proporcionada.

## Limitaciones y advertencias

- Solo soporta ingles segun la model card; el rendimiento en castellano no esta verificado.
- Riesgo de alucinacion inherente a los modelos de 12B sin datos de evaluacion publicados.
- La licencia Apache-2.0 cubre el adaptador y los anadidos de THOX, pero el modelo base Gemma-4-12B-IT esta sujeto a los terminos de licencia de Gemma 4 de Google; es necesario conservar LICENSE/NOTICE upstream en cualquier redistribucion.
- No se documentan capacidades de tool calling ni de agentes; no asumir su disponibilidad en produccion.
- La longitud de contexto no esta especificada; conviene verificarla con el modelo base antes de disenar flujos de contexto largo.
- La postura "conservadora" del ajuste puede limitar la expresividad en dominios creativos o tecnicos.
- Sin benchmarks publicados, la calidad frente al modelo base no esta cuantificada.

## Enlaces

- Hugging Face: https://huggingface.co/Thox-ai/ThoxNova-12B-Core
- Modelo base: https://huggingface.co/google/gemma-4-12b-it
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- Ollama: `ollama run Thox-ai/thoxnova-12b-core`

# OnlyTextLLMs/Qwen4-35B-A3B-OnlyText

## Resumen

Qwen4-35B-A3B-OnlyText es una variante derivada del modelo multimodal Qwen/Qwen4-35B-A3B, publicada por el colectivo OnlyTextLLMs. No se trata de un modelo entrenado desde cero ni de un fine-tune con nuevos datos: es una cirugia de pesos que elimina las torres de vision y audio (embedders y proyectores) del modelo original, conservando intactos el backbone de texto, la cabeza LM y la cabeza MTP de decodificacion especulativa. El vocabulario se mantiene sin cambios, incluidos los tokens especiales multimodales, porque la arquitectura deriva caracteristicas a partir de los propios token ids.

El modelo emplea la arquitectura `Qwen4MoeForCausalLM`, un transformer de mezcla de expertos con 40 capas y un tamano oculto de 2048. El repositorio safetensors declara 56.376.690.595 parametros totales (56,38B), aunque la nomenclatura "35B-A3B" del modelo base sugiere del orden de 35B de parametros con aproximadamente 3B activos por token, dato que no se confirma de forma explicita en la informacion disponible.

Su relevancia es practica: ofrece el rendimiento del backbone de texto de Qwen4 sin el coste de memoria y complejidad de despliegue de los modulos multimodales, en un formato compatible con `transformers>=5.26` y con endpoints compatibles. Es util para quienes necesitan inferencia puramente textual y quieren evitar cargar torres de vision o audio que no van a utilizar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen4MoeForCausalLM (transformer MoE, 40 capas, hidden size 2048) |
| Parametros totales | 56.376.690.595 (56,38B) |
| Parametros activos | no disponible (la nomenclatura del base sugiere ~3B activos, sin confirmar) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en bfloat16) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (bfloat16) |

## Arquitectura y entrenamiento

El modelo es un transformer causal con mezcla de expertos (`Qwen4MoeForCausalLM`) de 40 capas y dimension oculta 2048. Conserva la cabeza MTP (multi-token prediction) del modelo base, lo que habilita decodificacion especulativa y acelera la generacion autorregresiva. La unica modificacion respecto al original es la eliminacion de las torres y proyectores de vision y audio, dejando el vocabulario y los tokens especiales multimodales intactos.

No hay entrenamiento adicional ni proceso de RLHF/DPO propio en este repositorio: la model card indica explicitamente que solo se eliminan modalidades y que todo el credito de los pesos y capacidades corresponde al equipo Qwen. Por tanto, los datos de entrenamiento, el numero de tokens vistos y la composicion del dataset heredan los del modelo base Qwen/Qwen4-35B-A3B, y no se detallan en la informacion disponible.

## Capacidades

- Generacion de texto causal y conversacional en modo texto puro.
- Razonamiento y generacion de codigo heredados del backbone del modelo base (no verificados de forma independiente en esta variante).
- Decodificacion especulativa mediante la cabeza MTP conservada.
- Compatibilidad con endpoints (tag `endpoints_compatible`) y con la libreria `transformers`.
- Capacidades multimodales (vision, audio): eliminadas en esta variante.
- Soporte de tool calling, agentes, thinking mode o multilingueismo: no disponible de forma explicita en la informacion proporcionada.

## Casos de uso

- Despliegue de inferencia puramente textual: al eliminar las torres de vision y audio se reduce el peso en memoria y la complejidad del grafo, lo que simplifica servir el modelo en infraestructura dedicada solo a texto.
- Backend conversacional en produccion: el modelo conserva el backbone y la cabeza LM del base, por lo que puede emplearse como motor de chat multi-turno alli donde no se necesiten entradas de imagen o audio.
- Generacion de codigo asistida: si el backbone base mantiene su capacidad de codigo, esta variante puede integrarse en asistentes de programacion sin arrastrar modulos multimodales innecesarios.
- Aceleracion de inferencia con decodificacion especulativa: la cabeza MTP preservada permite implementar generacion especulativa para reducir la latencia por token en servicios de alto throughput.
- Sustitucion directa del modelo base en pipelines existentes: al mantener el vocabulario y los tokens especiales, los tokenizers y prompts existentes siguen siendo validos, lo que facilita migrar de Qwen4-35B-A3B a esta variante cuando no se use vision ni audio.
- Investigacion sobre ablacion de modalidades: sirve como referencia para estudiar como afecta la eliminacion de torres multimodales al rendimiento del backbone de texto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: en torno a 113 GB solo para pesos (56,38B parametros x 2 bytes), mas overhead de activaciones y cache KV; requiere multiples GPU o GPU de gran memoria.
- GPU recomendadas: no disponible de forma explicita; por volumen de pesos, se necesitan configuraciones multi-GPU tipo A100/H100 de 80 GB en paralelo.
- GPU de consumo (RTX 4090, etc.): no cabe en una sola GPU de consumo en bfloat16; requeriria cuantizacion, cuyos formatos no se documentan en esta variante.
- Opciones de despliegue: `transformers>=5.26` (arquitectura `qwen4_moe_text`); compatibilidad con vLLM, llama.cpp, Ollama o TGI no confirmada en la informacion disponible.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Qwen4-35B-A3B-OnlyText | 56,38B (safetensors) | no disponible | apache-2.0 | Variante solo texto, sin torres de vision/audio |
| Qwen/Qwen4-35B-A3B | no disponible | no disponible | apache-2.0 | Modelo base multimodal original |
| Alternativas de mismo tamano | no disponible | no disponible | no disponible | No se dispone de datos de comparacion en la informacion proporcionada |

## Limitaciones y advertencias

- Al eliminar las torres de vision y audio, el modelo no procesa imagenes ni audio aunque el vocabulario conserve los tokens especiales multimodales.
- No se ha realizado entrenamiento adicional: el rendimiento depende integramente del backbone del modelo base y puede diferir del original en tareas que se beneficiaban de las modalidades eliminadas.
- Sesgos conocidos: no disponible en la informacion proporcionada; se heredan los del modelo base.
- Riesgo de alucinacion: no cuantificado en esta variante.
- Limitaciones de contexto e idioma: no disponibles.
- Requiere `transformers>=5.26`; versiones anteriores no reconocen la arquitectura `qwen4_moe_text`.
- Licencia apache-2.0, que permite uso comercial, pero conviene verificar las condiciones del modelo base y la atribucion al equipo Qwen.
- El repositorio tiene un volumen de 112,8 GB, lo que exige planificar el almacenamiento y la descarga.

## Enlaces

- Hugging Face: https://huggingface.co/OnlyTextLLMs/Qwen4-35B-A3B-OnlyText
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Equipo Qwen: https://huggingface.co/Qwen
- Licencia apache-2.0: https://www.apache.org/licenses/LICENSE-2.0

# StickmanCharles/Aiken-Coder-7B-v1

## Resumen

Aiken-Coder-7B-v1 es un modelo de generacion de codigo especializado en Aiken, el lenguaje de contratos inteligentes de la cadena Cardano. Lo desarrolla Charles Tao (StickmanCharles) como proyecto de investigacion de estudiante y se publica bajo licencia Apache 2.0. El modelo parte de Qwen/Qwen2.5-Coder-7B-Instruct y se afina con QLoRA sobre 10.319 ejemplos de preguntas y respuestas de Aiken procedentes del dataset AmiBening/cardano-aiken-stdlib-v2-1.

El objetivo es cubrir un nicho practico: los modelos generalistas de codigo no conocen la biblioteca estandar de Aiken y fallan al compilar contratos para Cardano. El autor publica de forma abierta tanto los resultados como los fallos del entrenamiento, incluida la curva de perdida y las comparativas con modelos cerrados. El modelo apunta a Aiken v1.1 y stdlib v2.2.1, con un unico idioma soportado (ingles).

Es relevante ahora por su caracter de estudio de caso sobre ajuste fino de bajo coste (QLoRA en un unico epoch) y por su utilidad como asistente de escritura de validadores en un lenguaje de nicho, siempre con revision humana antes de desplegar cualquier contrato.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Qwen2.5-Coder-7B-Instruct), afinado con LoRA/QLoRA |
| Parametros totales | Aproximadamente 7.600 millones (segun la familia Qwen2.5-Coder-7B; el autor no detalla el dato) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion facilitada |
| Tipos de cuantizacion | Q4_K_M (GGUF, 4,68 GB); adaptador LoRA en PEFT |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors y GGUF; adaptador LoRA en carpeta adapter/; Modelfile de Ollama |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura transformer decoder-only de Qwen2.5-Coder-7B-Instruct y se ajusta mediante QLoRA con cuantizacion NF4, rango 16, alpha 32, aplicada a todas las proyecciones de atencion y MLP. El entrenamiento usa 10.319 ejemplos del dataset AmiBening/cardano-aiken-stdlib-v2-1 (licencia MIT), con la perdida calculada solo sobre las respuestas y durante 1 epoch. El objetivo tecnico es Aiken v1.1 y la biblioteca estandar v2.2.1.

El autor no documenta el numero de tokens de entrenamiento ni procesos de RLHF o DPO. La innovacion principal del proyecto es procedimental: la publicacion del conjunto completo de artefactos (adaptador, cuantizacion GGUF, curva de perdida y resultados del examen), incluidos los fallos observados, lo que permite reproducir el afinar con recursos modestos.

## Capacidades

- Generacion de codigo Aiken: funciones, validadores y logicas que comprueban firmas, tiempo, tokens y salidas.
- Conocimiento de la biblioteca estandar de Aiken v2.2.1 y de los modulos de Cardano, parcialmente: el autor senala errores frecuentes en importaciones como `VerificationKeyHash` y `ScriptHash` desde `aiken/crypto`.
- Modo conversacional: el modelo admite interaccion de un turno o pocos turnos (etiqueta conversational), aunque el examen se realizo con una sola instruccion por tarea.
- Generacion de texto tecnico y explicaciones de codigo Aiken.
- Compatible con endpoints de inference (etiqueta endpoints_compatible).
- No se documenta soporte de tool calling, agents, vision, audio ni modo de razonamiento extendido.

## Casos de uso

- Asistente de escritura de validadores para desarrolladores de Cardano: el modelo puede generar plantillas de validadores Aiken a partir de una descripcion en lenguaje natural, lo que acelera la escritura inicial antes de la compilacion y la revision manual.
- Prototipado de funciones de nivel 1 (funciones puras): en el examen obtuvo 8 de 10 aciertos en este nivel, por lo que resulta util para generar codigo auxiliar que luego un desarrollador compila y completa.
- Educacion y formacion en Cardano: permite al alumnado obtener ejemplos de sintaxis Aiken y comparar su propia implementacion con una generada por el modelo.
- Generacion de pruebas unitarias de baja complejidad: puede producir casos de prueba basicos para funciones Aiken existentes, revisados posteriormente en el pipeline de compilacion.
- Traduccion asistida entre pseudocodigo o TypeScript y Aiken: el modelo puede proponer equivalencias con la biblioteca estandar, utiles como borrador de partida.
- Agente de revision preliminar en un flujo de integracion continua: el modelo puede analizar diff de codigo Aiken y sugerir correcciones sintacticas, sin capacidad probada de ejecutar el compilador.
- Demo docente y experimentos de investigacion sobre ajuste fino de codigo en dominios muy especificos, gracias a la disponibilidad del adaptador LoRA y de la curva de perdida.

## Benchmarks y rendimiento

El autor publica resultados en un "examen de Aiken" de 30 tareas con pruebas ocultas, evaluado con el compilador Aiken v1.1.24 y stdlib v2.2.1. La evaluacion se hizo a fecha de 2026-11-30. Las respuestas se generan con una sola instruccion, en modo greedy; los modelos cerrados comparados usaron modo agent con herramientas desactivadas.

| Modelo | Modo de respuesta | Aciertos (de 30) | Nivel 1 / 2 / 3 |
|---|---|---|---|
| Claude Sonnet 5.5 | agent, Medium | 30 | 10 / 10 / 10 |
| Gemini 4 Hy | agent, Medium | 30 | 10 / 10 / 10 |
| Gemini 3.8 Flash | agent, Medium | 19 | 10 / 5 / 4 |
| Claude Haiku 5.5 | agent, Medium | 15 | 10 / 4 / 1 |
| GPT-5.6 Terra | agent, Medium | 12 | 7 / 4 / 1 |
| Aiken-Coder 7B v1 (este modelo) | single prompt | 9 | 8 / 1 / 0 |
| GPT-5.6 luna | agent, Medium | 8 | 6 / 2 / 0 |
| DeepSeek v4.1 Flash (high) | agent | 8 | 8 / 0 / 0 |
| DeepSeek v4.1 Flash (low) | agent | 8 | 8 / 0 / 0 |
| Aiken-Coder 7B v1-clean | single prompt | 4 | 4 / 0 / 0 |
| v0 (3B, marzo 2026) | single prompt | 2 (entrenado) / 0 (publicado) | no disponible |
| gpt-oss-120B | agent, Medium | 0 | 0 / 0 / 0 |
| Qwen2.5-Coder-7B-Instruct (sin afinar) | single prompt | 0 | 0 / 0 / 0 |
| Qwen3-8B (sin afinar) | single prompt | 0 | 0 / 0 / 0 |
| Qwen3.5-9B (sin afinar) | single prompt | 0 | 0 / 0 / 0 |

No se han publicado resultados de benchmarks generalistas (MMLU, HumanEval, GSM8K) en la informacion disponible. El autor aclara que la tabla es un retrato de una habilidad muy estrecha y no una clasificacion general de los modelos. Ningun resultado se valida oficialmente fuera del proyecto; los datos proceden de la model card del autor.

## Requisitos de hardware

- VRAM estimada para inferencia con Q4_K_M: alrededor de 5 a 6 GB de VRAM, dado que el archivo GGUF pesa 4,68 GB y hay que anadir espacio de contexto y de activaciones.
- VRAM estimada con pesos en precisions altas (por ejemplo bf16 de la familia 7B): alrededor de 14 a 16 GB.
- GPU recomendadas: cabe en RTX 3060 12 GB, RTX 3080, RTX 4060 Ti o superior; para bf16 se recomienda RTX 4090, A100 40 GB o H100. El repositorio no documenta pruebas de latencia en estas GPU.
- En consumer GPU: si, en tarjetas de 8 GB o mas usando cuantizacion GGUF Q4_K_M.
- Opciones de despliegue: Ollama (incluye Modelfile), llama.cpp (formato GGUF), vLLM o TGI con pesos safetensors y el adaptador PEFT. No se documentan benchmarks de throughput ni de latencia.
- El adaptador LoRA permite cargarlo sobre Qwen2.5-Coder-7B-Instruct, reutilizando los requisitos de la base.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Examen Aiken (de 30) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Aiken-Coder-7B-v1 | Aprox. 7B | No disponible | 9 (single prompt) | Apache 2.0 | Hugging Face, GGUF, LoRA |
| Qwen2.5-Coder-7B-Instruct (base, sin afinar) | Aprox. 7B | No disponible | 0 | Apache 2.0 | Hugging Face |
| Aiken-Coder-7B-v1-clean | Aprox. 7B | No disponible | 4 | No disponible | Hugging Face |
| Cardano-Aiken-by-Charles-Tao-v0 | Aprox. 3B | No disponible | 2 | No disponible | Hugging Face |
| Modelos cerrados agenticos (Claude Sonnet 5.5, Gemini 4 Hy, etc.) | No disponible | No disponible | 12-30 (con agent y Medium) | Propietaria | API comercial |

Las comparativas con modelos cerrados no son directamente equivalentes: estos usaron modo agent mientras que Aiken-Coder se evalua en modo de una sola instruccion.

## Limitaciones y advertencias

- Es una release de investigacion: el autor advierte explicitamente de que no se despliegue codigo generado en contratos que custodien fondos reales sin revision y auditoria.
- Solo soporta ingles; no se documentan capacidades multilingues.
- Los errores de importacion en la biblioteca estandar (por ejemplo `VerificationKeyHash` y `ScriptHash` importados desde `cardano/address` en lugar de `aiken/crypto`) impiden compilar modulos enteros.
- Los ejemplos de nivel 3 (validadores complejos) no obtuvieron ningun acierto en la evaluacion publicada.
- El autor no detalla el contexto maximo del modelo ni datos sobre sesgos o tasas de alucinacion; el riesgo de alucinacion en APIs de la biblioteca estandar esta constatado por los fallos de importacion.
- La licencia Apache 2.0 permite uso comercial, pero la base Qwen2.5-Coder-7B-Instruct tambien se distribuye bajo Apache 2.0; el adaptador se puede reutilizar o combinar en otros proyectos.
- La evaluacion del examen procede del propio autor; no existe validacion independiente de los resultados.
- El alcance del recuento de parametros del repositorio no esta verificado; el dato de parametros se infiere de la familia base y no del tamano del repo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/StickmanCharles/Aiken-Coder-7B-v1
- Variante clean: https://huggingface.co/StickmanCharles/Aiken-Coder-7B-v1-clean
- Version v0 (3B, marzo de 2026): https://huggingface.co/StickmanCharles/Cardano-Aiken-by-Charles-Tao-v0
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-7B-Instruct
- Dataset de entrenamiento: https://huggingface.co/datasets/AmiBening/cardano-aiken-stdlib-v2-1
- Lenguaje Aiken: https://aiken-lang.org
- Autor: https://stickmancharles.com
- Segundo sitio del autor: https://echoforgeef.com

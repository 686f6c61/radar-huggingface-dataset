# Taimwe/securecoder-30b-pro-v3-merged

## Resumen

SecureCoder 30B Pro v3 (merged) es un ajuste fino por LoRA del modelo Qwen3-Coder-30B-A3B-Instruct de Unsloth, fusionado en pesos completos en formato safetensors. Lo desarrolla el usuario Taimwe y esta orientado a generacion de codigo, tool calling y ciberseguridad, tanto ofensiva como defensiva. La version v3 corrige un defecto grave de las versiones v1 y v2, que emitian la secuencia literal de dos caracteres `\n` en lugar de saltos de linea reales, lo que hacia que el codigo Python generado fallara al parsearse con `ast.parse`.

Arquitectonicamente hereda el diseno MoE de Qwen3 (`Qwen3MoeForCausalLM`), con 30.532 millones de parametros totales y aproximadamente 3.000 millones activos por token, tamano oculto de 2048 y una ventana de contexto de 262.144 tokens. Se distribuye en bfloat16 en 13 fragmentos que suman unos 56,9 GB, con un repositorio total de 61,1 GB.

Su relevancia es acotada pero concreta: es un modelo especializado en seguridad y generacion de codigo con licencia Apache-2.0, lo que permite uso comercial, y con soporte declarado de tool calling. No obstante, el propio autor reconoce que la evaluacion es muy limitada (15 prompts de codigo y 80 de tool calling) y que la seccion de conocimiento en seguridad del harness no llego a ejecutarse, por lo que no se reclama ninguna puntuacion en esa materia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `Qwen3MoeForCausalLM` (qwen3_moe), transformer con mezcla de expertos |
| Parametros totales | 30.532.122.624 (30B) |
| Parametros activos | Aproximadamente 3B por token |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | No disponible en el repositorio (el autor menciona un futuro GGUF Q4_K_M, aun no publicado) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (bfloat16, 13 fragmentos, ~56,9 GB) |

Datos adicionales: tamano oculto de 2048, pipeline de text-generation, libreria transformers, repositorio de 61,1 GB, 33 descargas y 0 likes en el momento de la consulta. Modelo base: `unsloth/Qwen3-Coder-30B-A3B-Instruct`.

## Arquitectura y entrenamiento

El modelo es un transformer con mezcla de expertos (MoE) de la familia Qwen3. Mantiene 30B parametros totales pero solo activa aproximadamente 3B por token, lo que reduce el coste computacional de inferencia a cambio de mantener una huella de memoria elevada, ya que todos los expertos deben residir en memoria. El tamano oculto es de 2048 y el contexto maximo alcanza los 262.144 tokens, coherente con la familia Qwen3-Coder.

El entrenamiento consistio en un ajuste fino por LoRA sobre el modelo base de Unsloth, posteriormente fusionado en pesos completos. La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. Si se documenta el proceso de correccion de la version v3: las versiones v1 y v2 generaban la secuencia literal `\n` en lugar de saltos de linea reales, un problema originado por texto de mensajes escapado en JSON dentro de partes de la mezcla de entrenamiento. Los scripts de entrenamiento, fusion y cuantizacion estan publicados en el repositorio `Taimwe/securecoder-scripts`.

## Capacidades

- Generacion de codigo en multiples lenguajes, con enfasis en Python y Rust segun los ejemplos de la model card.
- Tool calling y function calling, con validacion de parseo, nombre de funcion y esquema en el harness del autor.
- Razonamiento multi-paso y uso en agentes, heredado de la base Qwen3-Coder.
- Capacidades de ciberseguridad, incluyendo generacion de codigo de seguridad ofensiva funcional y, segun la descripcion, defensiva.
- Generacion de texto general y conversacion multi-turno mediante plantilla de chat.
- Capacidades multilingues: no disponibles como dato explicito, aunque se heredan las del modelo base Qwen3-Coder.

## Casos de uso

- Generacion de codigo en produccion: el modelo puede integrarse en pipelines de CI/CD para autogenerar funciones y pruebas, apoyandose en su contexto de 262.144 tokens para incluir varios ficheros del repositorio en el prompt.
- Asistentes de codificacion con tool calling: su validacion del 100% en parseo, nombre y esquema de llamadas a herramientas permite conectarlo a entornos de agentes que invocan APIs o ejecutan comandos.
- Revision de seguridad de codigo: dado su ajuste en ciberseguridad, puede emplearse para analizar fragmentos en busca de patrones vulnerables y proponer correcciones, siempre con revision humana.
- Formacion y laboratorios de seguridad: generacion de ejercicios y entornos de practica controlados, ejecutados exclusivamente sobre sistemas propios o con permiso escrito.
- Automatizacion de tareas de desarrollo en Rust: la model card ilustra la generacion de un vigilante de ficheros sin condiciones de carrera, lo que encaja en tareas de sistemas y concurrencia.
- Prototipado rapido de scripts de automatizacion: gracias a su ventana de contexto amplia, puede procesar documentacion extensa o trazas de error completas para producir scripts de utilidad.
- Despliegue en entornos con GPU de gama alta: al ser MoE con 3B activos, ofrece latencia de decodificacion relativamente baja por token frente a un denso de 30B, adecuado para servicios interactivos en hardware con suficiente VRAM.

## Benchmarks y rendimiento

Los unicos datos publicados son los del harness propio del autor (`eval_securecoder.py`), ejecutado el 2026-10-04:

| Modelo | Python valido (15 prompts) | Tool calls: parseo / nombre / esquema (80 prompts) |
|---|---:|---:|
| Base `unsloth/Qwen3-Coder-30B-A3B-Instruct` | 93,3% | 100% / 100% / 100% |
| `securecoder-30b-pro-v2` | 0,0% | 100% / 100% / 100% |
| **v3 (este modelo)** | **100%** | **100% / 100% / 100%** |

Advertencias del propio autor: la prueba de codigo es pequena (15 prompts) y solo verifica que la salida parsea y compila, no que sea correcta. La seccion de conocimiento en seguridad del harness no se ejecuto (0 preguntas), por lo que no se reclama ninguna puntuacion en seguridad. No hay resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: en torno a 57 GB solo para pesos, mas overhead de activaciones y cache KV; se recomienda un minimo practico de 64-80 GB.
- GPU recomendadas: A100 80 GB, H100 80 GB, o configuraciones multi-GPU. En consumer GPU no cabe en bfloat16.
- Cuantizacion: el autor menciona un futuro GGUF Q4_K_M, que reduciria la huella a unos 18-20 GB y podria caber en una RTX 4090 (24 GB) o en una RTX 3090, pero dicho GGUF aun no esta publicado.
- Opciones de despliegue: transformers con `device_map="auto"` (metodo documentado por el autor); vLLM, llama.cpp, Ollama o TGI no estan confirmados en la informacion disponible, aunque la arquitectura qwen3_moe es compatible con vLLM en principio.
- Latencia y throughput: no disponibles. Al activar solo ~3B parametros por token, la decodificacion deberia ser mas rapida que un denso de 30B en el mismo hardware, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| SecureCoder 30B Pro v3 | 30B totales / ~3B activos | 262.144 | Apache-2.0 | Ajuste en seguridad y codigo; evaluacion propia muy limitada |
| Qwen3-Coder-30B-A3B-Instruct (base) | 30B totales / ~3B activos | 262.144 | Apache-2.0 | Modelo base de Unsloth; 93,3% en Python valido en el harness del autor |
| Qwen3-Coder-30B-A3B (original de Qwen) | 30B totales / ~3B activos | 262.144 | Apache-2.0 | Referencia upstream de la que deriva la version de Unsloth |

No se dispone de datos comparativos de rendimiento frente a alternativas de otros fabricantes en la informacion proporcionada; las unicas cifras disponibles son las del harness interno del autor.

## Limitaciones y advertencias

- Genera codigo de seguridad ofensiva funcional: debe usarse solo contra sistemas propios o con permiso escrito de pruebas; la responsabilidad de uso recae en el usuario.
- Hereda los sesgos del modelo base Qwen3-Coder; no se realizo red-teaming de seguridad independiente.
- La inferencia MoE sigue siendo intensiva en memoria aunque solo se activen ~3B parametros por token.
- El comportamiento fuera de la mezcla de entrenamiento no esta verificado.
- La evaluacion es muy limitada: 15 prompts de codigo que solo comprueban parseo y compilacion, y 80 de tool calling; sin puntuacion de conocimiento en seguridad.
- No hay informacion sobre idiomas soportados ni sobre cuantizaciones disponibles en el repositorio.
- Licencia Apache-2.0: permite uso comercial, pero conviene revisar las condiciones del modelo base y de los datos de entrenamiento no documentados.
- Riesgo de alucinacion inherente a los modelos de lenguaje, especialmente en afirmaciones sobre vulnerabilidades o APIs concretas; requiere validacion humana en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Taimwe/securecoder-30b-pro-v3-merged
- Modelo base (Unsloth): https://huggingface.co/unsloth/Qwen3-Coder-30B-A3B-Instruct
- Adaptador LoRA v3: https://huggingface.co/Taimwe/securecoder-30b-pro-v3
- Scripts de entrenamiento, fusion y cuantizacion: https://huggingface.co/Taimwe/securecoder-scripts
- Harness de evaluacion: https://huggingface.co/Taimwe/securecoder-scripts/blob/main/eval_securecoder.py
- Informe de evaluacion del base: https://huggingface.co/Taimwe/securecoder-eval-base
- Informe de evaluacion de v2: https://huggingface.co/Taimwe/securecoder-eval-v2
- Informe de evaluacion de v3: https://huggingface.co/Taimwe/securecoder-eval-v3

# OpenInline/Qwen2.5-Coder-1.5B-Go-FIM-GGUF

## Resumen

OpenInline Go FIM 1.5B GGUF es la distribucion cuantizada en formato GGUF de un modelo especializado en autocompletado de codigo Go mediante la tecnica fill-in-the-middle (FIM). Lo desarrolla OpenInline, un proyecto centrado en completado inline local para editores, y parte del modelo base Qwen2.5-Coder-1.5B de Alibaba, sobre el que se ha aplicado un ajuste fino con adaptadores LoRA ya fusionados en los pesos. El modelo predice una insercion corta de codigo Go a partir del texto que rodea al cursor, usando los tokens especiales de FIM del tokenizador de Qwen.

La version actual es la v0.4.0 y se distribuye en dos ficheros: Q4_K_M (986,0 MB) y Q8_0 (1,65 GB). El repositorio completo ocupa 10,5 GB e incluye los checksums SHA256. El modelo tiene 1.543.714.304 parametros y licencia Apache 2.0, lo que permite uso comercial sin restricciones adicionales.

Su relevancia practica radica en que permite ejecutar autocompletado de codigo Go de forma totalmente local con llama.cpp y el servidor llama-server, integrándose con la extension de VS Code de OpenInline sin depender de servicios en la nube ni suscripciones. La evaluacion publicada por el autor compara la v0.4.0 con la v0.3.0 sobre 600 prompts por build con decodificacion greedy y limite de 128 tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivada de Qwen2.5-Coder-1.5B) con adaptador LoRA fusionado |
| Parametros totales | 1.543.714.304 (aproximadamente 1.5B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q4_K_M (986,0 MB) y Q8_0 (1,65 GB) |
| Idiomas soportados | No disponible (orientado a codigo Go; prompts en ingles en los ejemplos) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); el modelo base BF16 y los adaptadores LoRA se distribuyen en repos separados |

## Arquitectura y entrenamiento

El modelo es una derivacion de Qwen2.5-Coder-1.5B, un transformer decoder-only denso de aproximadamente 1.5B de parametros. Sobre esa base se ha entrenado un adaptador LoRA especifico para Go y fill-in-the-middle, que en esta distribucion GGUF ya viene fusionado en los pesos. La tarea FIM se implementa con los tokens especiales del tokenizador de Qwen: `<|fim_prefix|>`, `<|fim_suffix|>` y `<|fim_middle|>`, de modo que el modelo recibe el codigo anterior y posterior al cursor y genera el fragmento intermedio.

Los datasets declarados en la model card son `OpenInline/OpenInline-FIM` y `sumpterc/go-fix-sft`. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion detallada del dataset ni si se aplicaron tecnicas de RLHF o DPO. El autor mantiene una linea paralela de 7B en la version v0.3.0 y publica variantes adicionales del modelo 1.5B en BF16, LoRA, MLX-8bit y MLX-4bit.

## Capacidades

- Generacion de codigo Go en modo fill-in-the-middle: inserta fragmentos cortos a partir del contexto previo y posterior al cursor.
- Soporte de los tokens especiales FIM de Qwen (`fim_prefix`, `fim_suffix`, `fim_middle`).
- Inferencia local con llama.cpp y llama-server, con plantilla de conversacion `qwen`.
- Integracion con la extension de VS Code OpenInline para completado inline mediante el endpoint `/v1`.
- Compatible con endpoints de tipo OpenAI (`endpoints_compatible`).
- Capacidad conversacional declarada en los metadatos (`conversational`), aunque el uso principal documentado es el completado FIM.
- No se documentan capacidades de vision, audio, tool calling ni agentes multi-paso.

## Casos de uso

- Autocompletado inline en VS Code: el modelo se conecta al servidor llama-server local y ofrece sugerencias de codigo Go que el usuario acepta con Tab. Al ejecutarse en local, las peticiones no salen de la maquina y no requieren suscripcion.
- Edicion asistida en funciones Go existentes: dado un bloque de codigo con un hueco, el modelo propone la insercion (por ejemplo, completar `return a + b` a partir de `return a +`), util para rellenar expresiones, condiciones y llamadas.
- Relleno de huecos en refactorizaciones: el modelo puede sugerir reemplazos de expresiones en funciones ya correctas; el autor advierte que conviene revisar las sugerencias porque puede repetir expresiones o insertar codigo en sentencias correctas.
- Servidores de completado en entornos aislados: con llama-server y el endpoint `/v1` se puede desplegar un servicio de autocompletado Go sin conexion a Internet, adecuado para entornos con requisitos de privacidad.
- Integracion en pipelines de edicion automatizada: los ficheros GGUF son consumibles por llama.cpp, por lo que pueden usarse en scripts de generacion o revision de fragmentos Go con decodificacion greedy y limite de tokens.
- Evaluacion comparativa de cuantizaciones: el autor publica checks sobre 600 prompts por build (507 huecos soportados), lo que permite comparar Q8_0 y Q4_K_M antes de elegir un fichero para produccion.
- Prototipado en portatiles con poca memoria: la variante Q4_K_M de 986,0 MB permite ejecutar el modelo en equipos consumer con llama.cpp sin GPU dedicada de gran capacidad.

## Benchmarks y rendimiento

El autor publica checks propios sobre 600 prompts por build, con decodificacion greedy y limite de 128 tokens, comparando v0.3.0 y v0.4.0. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

**Q8_0**

| Check | v0.3.0 | v0.4.0 | Cambio |
|---|---:|---:|---:|
| Inserciones exactas | 223 / 507 | 227 / 507 | +4 |
| Identificadores | 73 / 96 | 73 / 96 | 0 |
| Hechos soportados | 23 / 144 | 26 / 144 | +3 |
| Errores de parseo (menos es mejor) | 3 / 244 | 3 / 244 | 0 |

**Q4_K_M**

| Check | v0.3.0 | v0.4.0 | Cambio |
|---|---:|---:|---:|
| Inserciones exactas | 217 / 507 | 219 / 507 | +2 |
| Identificadores | 70 / 96 | 69 / 96 | -1 |
| Hechos soportados | 17 / 144 | 24 / 144 | +7 |
| Errores de parseo (menos es mejor) | 3 / 243 | 6 / 244 | — |

Datos adicionales del autor: el modelo base Q4_K_M sin adaptar acerto 199 de los 507 huecos soportados y produjo 39 errores de parseo en 244 comprobaciones. En un prompt de OpenID Connect, Q8_0 anadio `SkipClientIDCheck: true` y Q4_K_M introdujo una URL de emisor ausente en el prompt.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1 GB para Q4_K_M y 1,7 GB para Q8_0, mas el overhead del runtime de llama.cpp.
- GPU recomendadas: no se especifican en la informacion disponible; por tamano, cualquier GPU consumer con 2-4 GB de VRAM libre es suficiente, y tambien es viable en CPU.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer moderna (por ejemplo, series RTX 30/40) y en portatiles con memoria unificada.
- Opciones de despliegue: llama.cpp (llama-completion y llama-server), endpoint `/v1` compatible con OpenAI y la extension de VS Code OpenInline. No se documentan despliegues con vLLM, TGI ni Ollama.
- Latencia y throughput: no disponibles. El autor solo indica que las pruebas se hicieron con decodificacion greedy y limite de 128 tokens en llama.cpp.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OpenInline Go FIM 1.5B GGUF (v0.4.0) | 1,54B | No disponible | FIM para Go sobre Qwen2.5-Coder-1.5B | Apache 2.0 | GGUF Q4_K_M y Q8_0 en Hugging Face |
| OpenInline Go FIM 1.5B BF16 | 1,54B | No disponible | Mismo modelo sin cuantizar | Apache 2.0 | BF16 en Hugging Face |
| OpenInline Go FIM 7B (v0.3.0) | No disponible | No disponible | Linea 7B del mismo proyecto | Apache 2.0 | Coleccion en Hugging Face |
| Qwen2.5-Coder-1.5B base | Aproximadamente 1,5B | No disponible en esta ficha | Modelo general de codigo | Apache 2.0 | Hugging Face |

El autor compara el modelo adaptado con el base Q4_K_M sin adaptar: 219 frente a 199 inserciones exactas sobre 507 huecos y 6 frente a 39 errores de parseo en 244 comprobaciones. No hay comparativas publicadas frente a otros modelos FIM de terceros en la informacion disponible.

## Limitaciones y advertencias

- Riesgo de alucinacion en codigo: el autor advierte que la variante MLX 8-bit ofrecio texto en los 432 casos en que faltaba informacion requerida, y que el modelo puede repetir expresiones o insertar codigo en sentencias ya correctas.
- Cuantizacion: Q4_K_M puede afectar a la eleccion de identificadores y literales; en la v0.4.0 los errores de parseo subieron de 3 a 6 frente a la v0.3.0. El autor recomienda Q8_0 cuando la memoria lo permita.
- Riesgo en configuraciones de seguridad: en un prompt de OpenID Connect, Q8_0 anadio `SkipClientIDCheck: true` y Q4_K_M invento una URL de emisor. Hay que revisar ajustes de autenticacion antes de aceptar inserciones.
- Ambito limitado: el modelo esta especializado en Go y en inserciones cortas; no se documentan capacidades generales de razonamiento, matematicas, vision ni tool calling.
- Longitud de contexto e idiomas soportados no disponibles en la informacion proporcionada.
- Uso comercial: la licencia Apache 2.0 lo permite, pero el autor no ofrece garantias sobre la correccion de las sugerencias; la verificacion de nombres y condiciones contra el codigo circundante es responsabilidad del usuario.
- El modelo 7B del proyecto permanece en la version v0.3.0, por lo que la v0.4.0 solo existe para la linea 1.5B.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/OpenInline/Qwen2.5-Coder-1.5B-Go-FIM-GGUF
- Checksums SHA256: https://huggingface.co/OpenInline/Qwen2.5-Coder-1.5B-Go-FIM-GGUF/blob/main/SHA256SUMS
- Version anterior v0.3.0: https://huggingface.co/OpenInline/Qwen2.5-Coder-1.5B-Go-FIM-GGUF/tree/v0.3.0
- Adaptador LoRA: https://huggingface.co/OpenInline/Qwen2.5-Coder-1.5B-Go-FIM-LoRA
- Modelo BF16: https://huggingface.co/OpenInline/Qwen2.5-Coder-1.5B-Go-FIM-BF16
- Variante MLX 8-bit: https://huggingface.co/OpenInline/Qwen2.5-Coder-1.5B-Go-FIM-MLX-8bit
- Variante MLX 4-bit: https://huggingface.co/OpenInline/Qwen2.5-Coder-1.5B-Go-FIM-MLX-4bit
- Coleccion Go FIM 7B: https://huggingface.co/collections/OpenInline/openinline-go-fim-7b-6b1dde33d5c4f52b0228a924
- Repositorio LoRA v0.4.0: https://huggingface.co/OpenInline/Qwen2.5-Coder-1.5B-Go-FIM-LoRA/tree/v0.4.0
- Documentacion: https://docs.openinline.dev/
- Guia de llama.cpp: https://docs.openinline.dev/providers/llama-cpp/
- Guia de inicio: https://docs.openinline.dev/getting-started/
- GitHub: https://github.com/OpenInline/OpenInline
- Metodologia OQS: https://github.com/OpenInline/training/blob/773b9c1f09379879b29e418204706fb2be6daf05/docs/evaluation/oqs.md
- Extension VS Code: https://marketplace.visualstudio.com/items?itemName=nick-rose-gh.openinline

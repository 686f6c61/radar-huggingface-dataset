# ZygAI/ZygAI-Creative-7B-ov-int4

## Resumen

ZygAI-Creative-7B-ov-int4 es una distribucion del modelo Qwen2.5-7B-Instruct de Alibaba Cloud, convertido a formato OpenVINO IR con cuantizacion INT4 simetrica y empaquetado para ejecucion local en CPU e iGPU de Intel. Lo publica ZygAI en colaboracion con Manikineko.nl y ZygHosting. El objetivo declarado es ofrecer escritura creativa de ficcion en equipos de consumo con 16 GB de RAM y sin GPU dedicada, un escenario donde un modelo de 7B en bf16 no cabria.

La particularidad del paquete es que los pesos no han sido reentrenados ni ajustados: el comportamiento "creativo" proviene de un system prompt de oficio literario incrustado en la plantilla de chat del repositorio (tokenizer_config.json y los ficheros de tokenizer/detokenizer de OpenVINO). El autor lo explicita en la model card para no sugerir un fine-tuning que no existe. La cuantizacion la realiza el equipo de OpenVINO de Intel sobre el modelo base.

Es relevante para desarrolladores que quieran desplegar un modelo conversacional de 7B con licencia Apache-2.0 en portatiles Intel sin conexion a la nube, asumiendo un rendimiento modesto (del orden de 6 tok/s en CPU) y una calidad de prosa correcta pero no especializada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2), pesos en OpenVINO IR |
| Parametros totales | 7B (aproximado, heredado de Qwen2.5-7B-Instruct; no se detalla en la model card) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada de Qwen2.5-7B-Instruct) |
| Tipos de cuantizacion | INT4 simetrica, group size 128 (unica variante publicada en este repo) |
| Idiomas soportados | Ingles (mejor rendimiento); comprende otros idiomas, lituano "serviceable but ungrammatical at times" |
| Licencia | Apache-2.0 |
| Formato de pesos | OpenVINO IR (modelo de ~4.5 GB en el repo) |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen2.5-7B-Instruct, un transformer decoder-only de la familia Qwen2.5 entrenado por el equipo de Qwen (Alibaba Cloud), con alineamiento por instrucciones del que no se detallan en esta ficha los datos exactos de entrenamiento ni las tecnicas de RLHF/DPO empleadas. La conversion a OpenVINO IR con cuantizacion INT4 simetrica y group size 128 la realiza el equipo de OpenVINO de Intel y se publica como `OpenVINO/Qwen2.5-7B-Instruct-int4-ov`.

ZygAI no aplica entrenamiento adicional: los pesos son identicos a la build cuantizada de Intel. Lo unico que modifica el autor es el system prompt por defecto incrustado en `tokenizer_config.json`, `openvino_tokenizer.xml` y `openvino_detokenizer.xml`, con reglas de oficio literario (un protagonista, un deseo claro, un punto de giro, coherencia de nombres y edades, mostrar en lugar de explicar, reparto de 2-3 personajes, cierre en imagen concreta). El autor indica que su despliegue propio anade ademas un relato de ejemplo como turno few-shot, que no se incluye en el repositorio.

## Capacidades

- Generacion de texto conversacional y narrativo en ingles, orientada a ficcion breve y relatos cortos.
- Escritura creativa guiada por system prompt: planificacion implicita, consistencia de personajes y arco narrativo.
- Comprension de otros idiomas distinta del ingles, con calidad irregular (lituano calificado como "serviceable but ungrammatical at times").
- Generacion con sampling configurable (temperature, top_p, repetition_penalty, max_new_tokens) mediante `openvino_genai.GenerationConfig`.
- Uso de system prompt propio: si se pasa un mensaje `system`, se sustituye el prompt creativo por defecto.
- Ejecucion en CPU o iGPU de Intel mediante `LLMPipeline`.
- Soporte de tool calling, function calling, agentes, vision, audio o modo thinking: no disponible en la informacion proporcionada (no se documenta en la model card).

## Casos de uso

- Escritura de ficcion flash en local: generar relatos de menos de 250 palabras con el prompt por defecto, adecuado porque el system prompt incrustado ya impone estructura (protagonista, deseo, giro, cierre concreto) sin configuracion adicional.
- Asistencia a escritores en portatiles sin GPU: redactar borradores y variaciones de escenas en un Intel Core i5-1235U con unos 8 GB de RAM ocupados, sin depender de servicios en la nube.
- Prototipado de aplicaciones narrativas offline: integrar `ov_genai.LLMPipeline` en herramientas de escritura o generadores de prompts que deban funcionar sin conexion.
- Generacion de contenido de ficcion para demos y pruebas: producir textos de relleno coherentes en pipelines de desarrollo donde no se requiere calidad editorial pero si coherencia basica.
- Experimentacion con cuantizacion INT4: usar el paquete como referencia para medir el impacto de la cuantizacion OpenVINO en calidad de prosa frente al modelo bf16 original.
- Educacion y talleres de escritura: ejercicios guiados donde el modelo propone aperturas, giros o cierres sobre una premisa dada, con la ventaja de ejecutarse en hardware de aula.
- Evaluacion comparativa de prompts: banco de pruebas para medir como distintos system prompts afectan a la coherencia y a la repeticion de cliches en un 7B cuantizado.

## Benchmarks y rendimiento

La model card incluye una evaluacion informal sobre cinco prompts en ingles (pareja casada 50 anos, relato sobre el amor, apertura de farero, limpieza del taller de un padre, hermanos distanciados en un funeral), con temperature 0.8, top-p 0.92, repetition penalty 1.08 y ejecucion en CPU.

| Modelo | tok/s | Tiempo medio por relato | Palabras medias | Repeticion de 3-gramas | Cliches por relato |
|---|---|---|---|---|---|
| ZygAI-Creative-7B (prompted) | 6,1 | 50 s | 248 | 0,5 % | 0,2 |
| ZygAI-Creative-1.5B-v2 (LoRA fine-tuned) | 24,1 | 12 s | 249 | 0,4 % | 0,2 |

El autor advierte que estas metricas automaticas no miden calidad: en lectura manual, el 7B es mas coherente (personajes consistentes, arco claro, cierre concreto), mientras que el 1.5B ajustado con LoRA produce prosa sensorial mas vivida pero pierde la trama. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada: unos 8 GB de RAM en CPU para el modelo INT4 de ~4,5 GB mas overhead de ejecucion.
- Hardware de referencia del autor: Intel Core i5-1235U, con ~6 tok/s en CPU y ~5 tok/s en su iGPU.
- GPU dedicadas: no se documentan requisitos ni rendimiento en A100, H100 o RTX 4090; el paquete esta pensado para CPU/iGPU Intel.
- Cabe en equipos de consumo: si, en portatiles Intel con 16 GB de RAM; no se documenta compatibilidad con GPU NVIDIA.
- Opciones de despliegue: `openvino-genai` (`pip install openvino-genai`) con `LLMPipeline` sobre "CPU" o "GPU"; descarga via `huggingface-cli download`.
- Latencia y throughput: ~50 s por relato de ~248 palabras en el hardware de referencia; ~6 tok/s en CPU y ~5 tok/s en iGPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ZygAI-Creative-7B-ov-int4 | 7B | no disponible | ~6 tok/s en CPU; 50 s/relato | Apache-2.0 | Hugging Face, formato OpenVINO INT4 |
| ZygAI-Creative-1.5B-v2-ov-int4 | 1,5B | no disponible | ~24 tok/s en CPU; 12 s/relato | no disponible en la informacion | Hugging Face, formato OpenVINO INT4 |
| Qwen2.5-7B-Instruct (base) | 7B | no disponible en la informacion | no disponible | Apache-2.0 | Hugging Face, safetensors/bf16 |
| OpenVINO/Qwen2.5-7B-Instruct-int4-ov | 7B | no disponible | no disponible | Apache-2.0 | Hugging Face, OpenVINO INT4 |

La diferencia practica frente al base y a la build de Intel es el system prompt creativo incrustado y el empaquetado para `openvino-genai`; los pesos y la cuantizacion son los mismos que en la build de Intel.

## Limitaciones y advertencias

- No es un modelo especializado: pese al prompt, la prosa puede recurrir a imagenes de stock ("silver wedding rings", "memories and dreams").
- Riesgo de alucinacion: el autor lo desaconseja para usos factuales o de seguridad critica.
- La evaluacion se basa en cinco prompts, una muestra muy pequena; los resultados variaran.
- La cuantizacion a INT4 degrada la calidad respecto al modelo bf16 original.
- Idioma: optimizado para ingles; otros idiomas, incluido el lituano, presentan errores gramaticales.
- El comportamiento creativo depende del system prompt incrustado; si se sustituye por uno propio, el modelo se comporta como Qwen2.5-7B-Instruct estandar.
- El ejemplo few-shot usado en el despliegue del autor no esta incluido en el repositorio, por lo que los resultados pueden diferir de los reportados.
- Licencia Apache-2.0 permite uso comercial, pero se heredan las limitaciones del modelo base Qwen2.5-7B-Instruct.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ZygAI/ZygAI-Creative-7B-ov-int4
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
- Build INT4 de OpenVINO: https://huggingface.co/OpenVINO/Qwen2.5-7B-Instruct-int4-ov
- Modelo hermano 1.5B: https://huggingface.co/ZygAI/ZygAI-Creative-1.5B-v2-ov-int4
- ZygAI: https://zygai.app
- Manikineko.nl: https://manikineko.nl
- ZygHosting: https://zyghosting.online

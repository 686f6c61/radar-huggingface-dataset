# Xylolabs/Phi-4-reasoning-plus-MLX-8bit

## Resumen

Phi-4-reasoning-plus-MLX-8bit es una cuantizacion en 8 bits del modelo microsoft/Phi-4-reasoning-plus, empaquetada en formato MLX por Xylolabs para su ejecucion en Apple Silicon. El modelo original es un modelo de razonamiento de la familia Phi-4 de Microsoft, disenado para tareas que requieren cadenas de razonamiento largas, como matematicas, codigo y problemas de logica multi-paso; esta version cuantizada reduce el peso del checkpoint de BF16 a 15,58 GB con 8-bit affine y grupo 64, manteniendo los parametros de normalizacion, escalas y sesgos en BF16.

El paquete se publica con licencia MIT y esta pensado para su uso con la libreria ml-explore/mlx-lm, de modo que desarrolladores e investigadores pueden ejecutar el modelo en equipos con memoria unificada de 24 a 256 GB sin necesidad de GPU dedicada. La relevancia practica radica en que ofrece un checkpoint casi sin perdida frente a BF16 (KL media de 0,000669 y 98,35 % de acuerdo top-1 en WikiText-2) y compatible con contextos de hasta 32K en configuraciones de 36 GB o superiores, lo que facilita prototipado y despliegue local en macOS.

La ficha cubre la cuantizacion MLX 8-bit y su relacion con el modelo base; los datos no disponibles en la informacion proporcionada se indican como tales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Phi-3, segun tag `phi3` del repositorio); arquitectura concreta del modelo base no disponible en esta ficha |
| Parametros totales | No disponible (el recuento de parametros del repositorio no esta verificado) |
| Parametros activos | No disponible (no se indica si es MoE) |
| Longitud de contexto | Hasta 32K en equipos de 36 GB o mas; 8K en 24 GB |
| Tipos de cuantizacion | 8-bit affine con grupo 64; normas, escalas y sesgos en BF16 |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | MLX (safetensors), libreria `mlx` |

## Arquitectura y entrenamiento

El checkpoint deriva de microsoft/Phi-4-reasoning-plus (revision `69baf852`) y conserva la arquitectura del modelo base, un transformer de la familia Phi-3 segun los tags del repositorio. Xylolabs aplica una cuantizacion de 8 bits en formato affine con tamano de grupo 64 y mantiene las normas, escalas y sesgos en BF16 para preservar la precision numerica en las operaciones sensibles. El resultado ocupa 15,58 GB en disco frente al checkpoint BF16 de referencia y esta disenado para la libreria MLX de Apple, ejecutable con `mlx_lm`.

No se proporcionan en la informacion disponible datos sobre el numero de tokens de entrenamiento del modelo base, la composicion de su dataset ni detalles de su pipeline de RLHF o DPO. Tampoco se documenta el metodo de cuantizacion mas alla de que se ha usado calibracion contra una referencia BF16 evaluada en WikiText-2 y prosa reservada.

## Capacidades

- Generacion de texto conversacional y de proposito general, segun `pipeline_tag: text-generation`.
- Razonamiento multi-paso orientado a matematicas, logica y problemas complejos, herencia de Phi-4-reasoning-plus.
- Generacion y analisis de codigo, presumiblemente, por el linaje del modelo base (no confirmado en la informacion disponible).
- Compatible con el ecosistema MLX y `mlx_lm.generate` para inferencia local en Apple Silicon.
- No se documentan en la informacion proporcionada el soporte de tool calling, agentes, capacidades multimodales, audio, vision ni modo thinking explicito.
- Los idiomas soportados no estan especificados.

## Casos de uso

- Ejecucion local en macOS para prototipado de razonamiento: usar `mlx_lm.generate` en un MacBook Pro o Mac mini con 24 GB de memoria unificada permite probar el modelo con prompts de hasta 8K de contexto sin GPU dedicada.
- Asistencia matematica y resolucion de problemas paso a paso: el modelo base esta especializado en cadenas de razonamiento, por lo que puede emplearse en tutorizacion o verificacion de demostraciones con contexto de 32K cuando se dispone de 36 GB o mas.
- Analisis de documentos largos: con 32K de contexto disponible en configuraciones de 48 GB a 256 GB, permite resumir, extraer informacion o responder preguntas sobre informes extensos en local.
- Desarrollo en entornos con requisitos de privacidad: al no requerir servicios en la nube ni GPU, este checkpoint es adecuado para prototipos offline con datos sensibles en equipos Apple.
- Experimentacion académica con cuantizacion: los datos de KL div y acuerdo top-1 frente a BF16 publicados permiten reproducir estudios sobre el impacto de la cuantizacion 4-bit frente a 8-bit en modelos de razonamiento.
- Comparacion de despliegues cuantizados: el checkpoint se ofrece junto con la variante MLX 4-bit de 8,57 GB para evaluar el compromiso entre memoria y fidelidad (0,019655 de KL en 4-bit frente a 0,000669 en 8-bit en WikiText-2).
- Integracion en pipelines de generacion con `mlx-lm`: llamable desde Python con la libreria MLX, se puede usar como componente de demos y aplicaciones locales de chat.

## Benchmarks y rendimiento

Datos publicados por el autor en la model card (divergencia KL media y acuerdo top-1 frente a la referencia BF16):

| Cuantizacion | Tamano | WikiText-2 KL | WikiText-2 top-1 | Held-out KL | Held-out top-1 |
|---|---:|---:|---:|---:|---:|
| Xylolabs MLX 8-bit | 15,58 GB | 0,000669 | 98,35 % | 0,000452 | 98,73 % |
| Xylolabs MLX 4-bit (OBS) | 8,57 GB | 0,0196557 | 93,26 % | 0,0112677 | 95,0 % |

No se han publicado resultados de benchmarks estandar de tareas (MMLU, HumanEval, GSM8K u otros) en la informacion proporcionada.

## Requisitos de hardware

- Produto de 15,58 GB en disco; requiere ejecucion en Apple Silicon mediante MLX.
- MacBook Pro o Mac mini con 24 GB de memoria unificada: cabe la cuantizacion 8-bit con contexto de hasta 8K.
- MacBook Pro con 36 GB, MacBook Pro/Mac mini con 48 GB, MacBook Pro/Mac Studio con 64 GB, Mac Studio con 128 GB y Mac Studio Ultra con 256 GB: contexto de hasta 32K.
- No se documenta compatibilidad con GPUs NVIDIA o AMD; el despliegue esta orientado a MLX en macOS.
- Opciones de despliegue indicadas: `mlx_lm.generate --model Xylolabs/Phi-4-reasoning-plus-MLX-8bit --prompt "Hello"` y la libreria ml-explore/mlx-lm. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- No se proporcionan datos de latencia ni throughput.

## Comparativa con modelos similares

| Modelo | Cuantizacion | Tamano | KL WikiText-2 | Top-1 WikiText-2 | Licencia |
|---|---|---:|---:|---:|---|
| Xylolabs MLX 8-bit (este checkpoint) | 8-bit affine | 15,58 GB | 0,000669 | 98,35 % | MIT |
| Xylolabs MLX 4-bit (OBS) | 4-bit OBS | 8,57 GB | 0,0196557 | 93,26 % | MIT |
| microsoft/Phi-4-reasoning-plus (BF16, referencia) | BF16 | No disponible | 0,0 | 100 % (referencia) | No disponible en la informacion proporcionada |

No se dispone en la informacion proporcionada de comparativas con otros modelos de razonamiento de tamano similar (por ejemplo, Qwen o Llama cuantizados) ni de benchmarks de tareas para el modelo base.

## Limitaciones y advertencias

- Es una cuantizacion: aunque la perdida medida es baja, la salida puede diferir del modelo BF16 en tareas largas o de alta precision numerica.
- Riesgo de alucinacion presente, como en cualquier modelo generativo; los datos no incluyen evaluaciones de seguridad ni de robustez.
- El contexto maximo recomendado depende de la memoria unificada: 8K en 24 GB y 32K en 36 GB o mas.
- Solo esta empaquetado para MLX en Apple Silicon; no se documenta soporte para GPUs NVIDIA, CUDA ni otros backends.
- Los idiomas soportados no estan especificados en la informacion disponible.
- El recuento de parametros del repositorio no esta verificado; no se debe inferir tamano de pesos ni VRAM a partir de el.
- La licencia MIT del paquete no garantiza condiciones equivalentes para el modelo base microsoft/Phi-4-reasoning-plus, cuyos terminos no aparecen referenciados en la informacion proporcionada; conviene revisar la licencia del modelo base antes de uso comercial en produccion.
- Uso en produccion: la variante esta orientada a prototipos y despliegues locales; no hay datos publicados de throughput, latencia ni fiabilidad en cargas concurrentes.

## Enlaces

- Checkpoint en Hugging Face: https://huggingface.co/Xylolabs/Phi-4-reasoning-plus-MLX-8bit
- Modelo base: https://huggingface.co/microsoft/Phi-4-reasoning-plus
- Variante MLX 4-bit del mismo autor: https://huggingface.co/Xylolabs/Phi-4-reasoning-plus-MLX-4bit
- Guia de ejecucion de Model Zoo: https://modelzoo.xylolabs.com/m/phi-4-reasoning-plus-mlx-8bit/
- Libreria ml-explore/mlx-lm: https://github.com/ml-explore/mlx-lm
- Repositorio del autor (assets): https://github.com/XylolabsInc/tensix-bfp-gptq
- BENCHMARKS.md (referenciado en la model card): https://huggingface.co/Xylolabs/Phi-4-reasoning-plus-MLX-8bit/blob/main/BENCHMARKS.md

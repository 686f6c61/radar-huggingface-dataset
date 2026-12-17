# ridloabelian/nusacode-qwen3-8b-mlx-4bit

## Resumen

NusaCode-8B v1.0 (MLX 4-bit) es una version cuantizada para Apple Silicon de NusaCode-8B, un modelo de lenguaje orientado a generacion de codigo para el sector publico indonesio (GovTech, CoreTax, QRIS/BI-SNAP, FHIR y UU-PDP). Lo desarrolla el usuario de Hugging Face ridloabelian y se obtiene fusionando el modelo base Qwen/Qwen3-8B con el adaptador PEFT LoRA ridloabelian/nusacode-qwen3-8b-lora, y convirtiendo el resultado a MLX 4-bit mediante `mlx_lm.convert`.

La ficha corresponde a la variante cuantizada en formato MLX affine safetensors de 4 bits (`q-bits=4`, `q-group-size=64`), pensada para ejecutarse en Macs con Apple Silicon usando la libreria `mlx-lm`. El modelo hereda la arquitectura Qwen3-8B y la licencia Apache-2.0 del modelo base, y esta especializado en tareas de programacion y dominio regulatorio indonesio, con soporte de indonesio (id) e ingles (en).

Su relevancia radica en ofrecer una opcion local y ligera (aproximadamente 6 GB de memoria unificada minima) para desarrolladores que necesitan asistencia de codigo en un contexto normativo muy especifico (CoreTax, QRIS/BI-SNAP, FHIR, UU-PDP) sin depender de servicios en la nube.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen/Qwen3-8B) |
| Parametros totales | No disponible (no verificado; no inferir del recuento) |
| Parametros activos | No disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | MLX 4-bit affine (`q-bits=4`, `q-group-size=64`); existe variante GGUF Q4_K_M en otro repo |
| Idiomas soportados | Indonesio (id), ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | MLX safetensors (4-bit) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-8B, un transformer de 8.000 millones de parametros (segun la nomenclatura del modelo base) con licencia Apache-2.0. Sobre ese modelo se aplico un adaptador PEFT LoRA (ridloabelian/nusacode-qwen3-8b-lora) especializado en codigo para el dominio del sector publico indonesio, y posteriormente se fusiono con `merge_and_unload` para obtener un modelo unico. La version aqui descrita se genero convirtiendo ese modelo fusionado a MLX 4-bit con `mlx_lm.convert`.

La informacion disponible no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO. El autor referencia un dataset de evaluacion propio (ridloabelian/nusacode-bench) y una prueba de humo de inferencia (`mlx_smoke_test.txt`) junto con sumas de verificacion (`checksums.sha256`), pero no se publican detalles del proceso de entrenamiento en la model card.

## Capacidades

- Generacion de texto y codigo en indonesio e ingles.
- Asistencia de programacion especializada en dominios regulatorios indonesios: CoreTax, QRIS/BI-SNAP, FHIR y UU-PDP.
- Generacion de funciones y validaciones concretas (por ejemplo, validacion de NPWP de 16 digitos segun el estandar CoreTax, segun el ejemplo de la model card).
- Conversacion multi-turno (pipeline `text-generation`, tag `conversational`).
- Ejecucion local en Apple Silicon mediante `mlx-lm` (`mlx_lm.generate` y `mlx_lm.chat`).
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento extendido en la informacion disponible.

## Casos de uso

- Asistencia de programacion para GovTech indonesio: el modelo puede generar y revisar codigo relacionado con CoreTax, QRIS/BI-SNAP y validaciones de identificadores fiscales (como NPWP de 16 digitos), gracias a su ajuste LoRA sobre ese dominio.
- Generacion de codigo de integracion sanitaria: util para producir fragmentos de codigo y esquemas relacionados con FHIR en proyectos de interoperabilidad de salud, un dominio incluido en el ajuste.
- Cumplimiento de proteccion de datos (UU-PDP): apoyo en la redaccion de codigo y comprobaciones orientadas al cumplimiento de la normativa indonesia de proteccion de datos personales.
- Desarrollo local en Mac sin conexion: al ejecutarse con `mlx-lm` en Apple Silicon con unos 6 GB de memoria unificada minima, permite autocompletado y generacion de codigo en equipos Mac de 16 GB o mas sin depender de la nube.
- Prototipado y educacion: util para desarrolladores indonesios que quieren experimentar con un LLM de codigo local en su idioma nativo y en su marco regulatorio.
- Evaluacion comparativa en investigacion: el modelo se apoya en el dataset nusacode-bench, lo que facilita reproducir evaluaciones de codigo en dominio indonesio.
- Chat conversacional tecnico: mediante `mlx_lm.chat` se puede usar como asistente de consulta sobre APIs y normativa del ecosistema indonesio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor menciona el dataset ridloabelian/nusacode-bench y una prueba de humo (`mlx_smoke_test.txt`), pero no se incluyen cifras de MMLU, HumanEval, GSM8K ni metricas equivalentes.

## Requisitos de hardware

- Memoria minima: aproximadamente 6 GB de memoria unificada segun la model card; se recomienda un Mac con 16 GB o mas para contextos largos.
- Plataforma: Apple Silicon exclusivamente (formato MLX); no es ejecutable directamente en GPU NVIDIA con este repo.
- GPU consumer: no aplica en el sentido tradicional; el modelo esta pensado para Macs con chip Apple Silicon (M1, M2, M3, M4 y variantes).
- Despliegue: `mlx-lm` (`mlx_lm.generate`, `mlx_lm.chat`). Para otros entornos existe una variante GGUF Q4_K_M en ridloabelian/nusacode-qwen3-8b-gguf, compatible con Ollama y llama.cpp.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| NusaCode-8B MLX 4-bit (este) | No disponible (base Qwen3-8B) | No disponible | Apache-2.0 | MLX safetensors 4-bit | Ajuste LoRA para dominio GovTech indonesio |
| Qwen/Qwen3-8B | 8B (segun nombre) | No disponible | Apache-2.0 | Safetensors | Modelo base generalista, sin ajuste indonesio |
| NusaCode-8B GGUF Q4_K_M | No disponible | No disponible | Apache-2.0 | GGUF | Misma familia, para Ollama/llama.cpp |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo esta especializado en un dominio muy concreto (GovTech indonesio); su rendimiento fuera de ese ambito puede ser inferior al de Qwen3-8B sin ajustar.
- No se han publicado benchmarks que permitan verificar la calidad del ajuste ni compararlo con alternativas.
- Riesgo de alucinacion en codigo y en referencias normativas (CoreTax, QRIS/BI-SNAP, FHIR, UU-PDP); conviene validar la salida en produccion.
- Soporte linguistico limitado a indonesio e ingles; no se documentan otros idiomas.
- La cuantizacion 4-bit puede degradar la precision respecto al modelo fusionado en precision completa.
- La licencia Apache-2.0 permite uso comercial, pero el usuario debe cumplir tambien las condiciones del modelo base Qwen3-8B.
- El repo tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado y actualizado el mismo dia (2026-12-17), por lo que se trata de una publicacion muy reciente y sin validacion comunitaria.
- El recuento de parametros no esta verificado; no debe inferirse el tamano de pesos ni la VRAM a partir de el.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ridloabelian/nusacode-qwen3-8b-mlx-4bit
- Adaptador LoRA: https://huggingface.co/ridloabelian/nusacode-qwen3-8b-lora
- Variante GGUF: https://huggingface.co/ridloabelian/nusacode-qwen3-8b-gguf
- Dataset de benchmark: https://huggingface.co/datasets/ridloabelian/nusacode-bench
- Playground: https://huggingface.co/spaces/ridloabelian/nusacode-playground
- Coleccion NusaStack: https://huggingface.co/collections/ridloabelian/nusastack-sovereign-indonesian-ai-ecosystem-6b1a3696a86cd3f073295032
- Coleccion Local LLM & Edge Quantization: https://huggingface.co/collections/ridloabelian/local-llm-and-edge-quantization-6b122280f52a0da39242f84c
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B

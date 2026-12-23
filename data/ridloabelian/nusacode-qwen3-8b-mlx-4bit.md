# ridloabelian/nusacode-qwen3-8b-mlx-4bit

## Resumen

NusaCode-8B v1.0 (MLX 4-bit) es una cuantizacion en formato MLX de 4 bits del modelo NusaCode-8B v1.0, un modelo de lenguaje especializado en codigo para el dominio GovTech indonesio (CoreTax, QRIS/BI-SNAP, FHIR y UU-PDP). Lo desarrolla el autor independiente ridloabelian como parte del ecosistema NusaStack, y se obtiene fusionando el modelo base Qwen/Qwen3-8B con el adaptador PEFT LoRA ridloabelian/nusacode-qwen3-8b-lora mediante `merge_and_unload`, para despues convertirlo con `mlx_lm.convert` a safetensors afines de 4 bits (`q-bits=4`, `q-group-size=64`).

El modelo resuelve la necesidad de ejecutar un LLM de codigo especializado en administracion publica indonesia sobre hardware Apple Silicon con memoria unificada limitada, reduciendo el requisito a aproximadamente 6 GB de memoria unificada. Su relevancia actual radica en que permite inferencia local en Mac sin GPU dedicada, con soporte para los idiomas indonesio e ingles, y forma parte de un ecosistema mas amplio que incluye adaptador LoRA, version GGUF para Ollama, un dataset de benchmark y un Space interactivo.

Al estar construido sobre Qwen3-8B, hereda la arquitectura y las capacidades del modelo base, aunque la model card no detalla las especificaciones tecnicas del modelo original ni datos de entrenamiento del adaptador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (heredada de Qwen/Qwen3-8B; detalles no disponibles en la informacion proporcionada) |
| Parametros totales | No disponible (el recuento de parametros del repo no esta verificado) |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | MLX 4-bit affine (`q-bits=4`, `q-group-size=64`) |
| Idiomas soportados | Indonesio (id), ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors MLX 4-bit (afine); existe tambien version GGUF Q4_K_M en otro repo |

## Arquitectura y entrenamiento

La arquitectura subyacente corresponde a Qwen/Qwen3-8B, un transformer de 8B parametros bajo licencia Apache-2.0. Sobre ese modelo base se aplico un adaptador PEFT LoRA (ridloabelian/nusacode-qwen3-8b-lora) orientado a codigo GovTech indonesio, que posteriormente se fusiono con `merge_and_unload` y se convirtio a MLX 4-bit mediante `mlx_lm.convert`. La model card no proporciona informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO.

El proceso de cuantizacion emplea cuantizacion afin de 4 bits con tamano de grupo 64, lo que reduce el peso del repositorio a 4,6 GB. El autor incluye verificacion de integridad mediante `checksums.sha256` y una prueba de humo de inferencia en `mlx_smoke_test.txt`. No se describen innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal en la informacion disponible.

## Capacidades

- Generacion de texto y codigo en indonesio e ingles, con especializacion declarada en dominios GovTech: CoreTax, QRIS/BI-SNAP, FHIR y UU-PDP.
- Generacion de codigo en Python y otros lenguajes (el ejemplo de la model card muestra validacion de formato NPWP de 16 digitos para CoreTax).
- Conversacion multi-turno mediante el modo chat de `mlx_lm.chat`.
- Inferencia local en Apple Silicon con MLX.
- Capacidades heredadas de Qwen3-8B (razonamiento, matematicas, tool calling, modo thinking con etiquetas think): no confirmadas explicitamente en la model card, por lo que deben verificarse en la practica.
- Capacidades multilingues limitadas a indonesio e ingles segun los metadatos.

## Casos de uso

- Validacion de documentos fiscales indonesios: generar y revisar funciones que validen formatos como NPWP de 16 digitos segun el estandar CoreTax, aprovechando la especializacion del adaptador en ese dominio.
- Integracion de pagos QRIS/BI-SNAP: asistir en la generacion de codigo de integracion con la API de pagos estandar indonesia, un dominio cubierto por el entrenamiento del adaptador.
- Desarrollo de software sanitario con FHIR: producir recursos y validaciones FHIR para sistemas de salud, dado que el modelo declara especializacion en ese estandar.
- Cumplimiento de la ley de proteccion de datos (UU-PDP): redactar y revisar codigo de gestion de consentimiento y tratamiento de datos personales conforme a la normativa indonesia.
- Asistencia de codigo en local para desarrolladores en Mac: ejecutar el modelo con `mlx_lm` en un Mac de 16 GB o mas para autocompletado y generacion de codigo sin enviar datos a la nube, relevante en entornos GovTech con requisitos de soberania de datos.
- Prototipado rapido de servicios publicos digitales: usar el modelo como asistente conversacional en un Space o en local para generar borradores de funciones y documentacion tecnica en indonesio.
- Evaluacion comparativa en el benchmark NusaCode: emplear el modelo junto al dataset ridloabelian/nusacode-bench para medir rendimiento en tareas de codigo indonesio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona el dataset ridloabelian/nusacode-bench y el informe tecnico arXiv:2612.31735 (NusaBench 1.0), pero no incluye cifras de rendimiento del modelo.

## Requisitos de hardware

- Memoria unificada minima: aproximadamente 6 GB (segun la model card).
- Recomendacion del autor: Mac con 16 GB o mas para contextos largos.
- Hardware objetivo: Apple Silicon (MLX); no esta pensado para GPU NVIDIA directamente en este formato.
- Tamano del repositorio: 4,6 GB.
- Despliegue: `mlx-lm` (`mlx_lm.generate`, `mlx_lm.chat`); para otros entornos existe la version GGUF Q4_K_M en ridloabelian/nusacode-qwen3-8b-gguf, compatible con Ollama.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| NusaCode-8B MLX 4-bit | No disponible (base 8B) | No disponible | MLX 4-bit safetensors | Apache-2.0 | Especializado en GovTech indonesio, solo Apple Silicon |
| NusaCode-8B GGUF Q4_K_M | No disponible (base 8B) | No disponible | GGUF | Apache-2.0 | Misma especializacion, compatible con Ollama y llama.cpp |
| Qwen/Qwen3-8B | 8B | No disponible | Safetensors | Apache-2.0 | Modelo base generalista, sin especializacion indonesia |
| NusaCode-8B LoRA (adaptador) | Adaptador PEFT | No disponible | PEFT LoRA | Apache-2.0 | Requiere cargar sobre Qwen3-8B; no cuantizado |

## Limitaciones y advertencias

- El recuento de parametros del repositorio no esta verificado; no se deben inferir tamanos de pesos ni VRAM a partir de el.
- La model card no documenta sesgos conocidos, riesgo de alucinacion ni datos de entrenamiento; se recomienda evaluacion propia antes de uso en produccion.
- Cobertura linguistica limitada a indonesio e ingles; el rendimiento en castellano no esta garantizado.
- La cuantizacion a 4 bits puede degradar la precision respecto al modelo fusionado en precision completa, especialmente en tareas de razonamiento y codigo complejo.
- El formato MLX limita el despliegue a Apple Silicon; para otros entornos hay que usar la version GGUF.
- Aunque la licencia es Apache-2.0, el modelo base Qwen3-8B y el adaptador deben cumplir sus propias condiciones; verificar antes de uso comercial.
- El modelo esta especializado en dominios GovTech indonesios; fuera de ese ambito su ventaja frente a Qwen3-8B generico no esta demostrada.
- No hay resultados de benchmarks publicados que respalden las afirmaciones de especializacion.

## Enlaces

- Hugging Face: https://huggingface.co/ridloabelian/nusacode-qwen3-8b-mlx-4bit
- Adaptador LoRA: https://huggingface.co/ridloabelian/nusacode-qwen3-8b-lora
- Version GGUF: https://huggingface.co/ridloabelian/nusacode-qwen3-8b-gguf
- Dataset de benchmark: https://huggingface.co/datasets/ridloabelian/nusacode-bench
- Space interactivo: https://huggingface.co/spaces/ridloabelian/nusacode-playground
- Coleccion NusaStack: https://huggingface.co/collections/ridloabelian/nusastack-sovereign-indonesian-ai-ecosystem-6b1a3696a86cd3f073295032
- Coleccion Local LLM & Edge Quantization: https://huggingface.co/collections/ridloabelian/local-llm-and-edge-quantization-6b122280f52a0da39242f84c
- Informe tecnico: https://arxiv.org/abs/2612.31735
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B

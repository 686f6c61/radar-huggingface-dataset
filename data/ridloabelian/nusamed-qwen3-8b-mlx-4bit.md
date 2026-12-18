# ridloabelian/nusamed-qwen3-8b-mlx-4bit

## Resumen

NusaMed-8B v1.0 (MLX 4-bit) es una version cuantizada en 4 bits para Apple Silicon del modelo NusaMed-8B v1.0, un LLM especializado en triaje de urgencias de atencion primaria en Indonesia, gestion de BPJS FKTP (seguro sanitario publico) y calculo de dosis. Lo desarrolla el autor independiente ridloabelian dentro del ecosistema NusaStack, orientado a IA soberana indonesia. El modelo se obtiene fusionando el base Qwen/Qwen3-8B (Apache-2.0) con el adaptador PEFT LoRA ridloabelian/nusamed-qwen3-8b-lora mediante `merge_and_unload`, y convirtiendo el resultado a formato MLX 4-bit con `mlx_lm.convert` (q-bits=4, q-group-size=64).

El problema que resuelve es la necesidad de un asistente clinico local y privado para entornos sanitarios indonesios, ejecutable en hardware de consumo Apple Silicon sin depender de APIs en la nube. Su relevancia actual radica en la combinacion de un modelo base moderno de 8B con una especializacion sanitaria en indonesio, empaquetado para inferencia local con requisitos de memoria reducidos (~6 GB de memoria unificada minima). El repo ocupa 4,6 GB y declara soporte para indonesio (id) e ingles (en).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (base Qwen3-8B), cuantizacion MLX affine 4-bit |
| Parametros totales | No disponible (el recuento de parametros del repo no esta verificado; no se infiere del tamano de pesos) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | MLX 4-bit affine (q-bits=4, q-group-size=64); existe variante GGUF Q4_K_M en otro repo |
| Idiomas soportados | Indonesio (id), ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors MLX (4-bit), libreria `mlx` |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-8B, un transformer denso de 8B parametros con licencia Apache-2.0. Sobre el se aplico un adaptador PEFT LoRA (ridloabelian/nusamed-qwen3-8b-lora) entrenado para tareas clinicas de atencion primaria en indonesio; el adaptador se fusiono con el base mediante `merge_and_unload` y el modelo resultante se convirtio a MLX 4-bit con `mlx_lm.convert` usando q-bits=4 y q-group-size=64. La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO.

La innovacion destacable es el empaquetado para Apple Silicon: cuantizacion affine de 4 bits con grupo de 64 que reduce el peso a 4,6 GB y permite inferencia local con ~6 GB de memoria unificada. El autor incluye verificacion de integridad (checksums.sha256) y una prueba de humo de inferencia (mlx_smoke_test.txt). Existe un dataset de evaluacion asociado, ridloabelian/nusamed-bench, aunque no se publican resultados numericos en la informacion disponible.

## Capacidades

- Generacion de texto conversacional en indonesio e ingles, con especializacion en dominio sanitario.
- Razonamiento clinico orientado a triaje de urgencias (IGD) en atencion primaria (FKTP).
- Soporte para consultas sobre BPJS FKTP (seguro sanitario publico indonesio).
- Calculo y recomendacion de dosis (dosing) segun la model card.
- Generacion de texto autoregresiva estandar de un modelo Qwen3-8B; no se documentan capacidades de tool calling, function calling, agentes ni vision en la informacion proporcionada.
- Capacidades multilingues limitadas a indonesio e ingles segun los metadatos.
- No se documenta modo de razonamiento explicito (etiquetas think) ni capacidades de audio.

## Casos de uso

- Triaje de urgencias en atencion primaria: el modelo responde a consultas sobre signos de alarma (red flags), como dolor toracico agudo, indicando cuando derivar a un nivel superior; es adecuado por su especializacion en IGD FKTP y su ejecucion local sin exponer datos de pacientes.
- Asistencia en consulta de atencion primaria: genera borradores de orientacion clinica en indonesio para medicos de familia, aprovechando el ajuste LoRA sobre terminologia local.
- Calculo de dosis: apoya la estimacion de dosis en entornos con recursos limitados; debe usarse como apoyo con supervision profesional.
- Informacion sobre BPJS FKTP: responde preguntas sobre cobertura y procedimientos del seguro sanitario publico indonesio en conversaciones multi-turno.
- Despliegue en puesto clinico con Mac: al requerir ~6 GB de memoria unificada, puede ejecutarse en un Mac de 16 GB sin conexion, lo que facilita el cumplimiento de privacidad de datos sanitarios.
- Prototipado y evaluacion de IA sanitaria local: sirve como base para investigadores que quieran medir el rendimiento en el dataset nusamed-bench y comparar con el modelo base Qwen3-8B.
- Educacion y formacion sanitaria en indonesio: generacion de explicaciones y material formativo en lengua indonesia con un modelo ligero ejecutable en portatil.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor referencia el dataset ridloabelian/nusamed-bench, pero no se incluyen metricas numericas en la model card ni en los metadatos proporcionados.

## Requisitos de hardware

- Memoria minima: ~6 GB de memoria unificada en Apple Silicon (segun la model card).
- Recomendacion del autor: Mac con 16 GB o mas para contextos largos.
- GPU recomendadas: Apple Silicon (M-series) con soporte MLX; no aplica a GPU NVIDIA en este formato (existe variante GGUF para llama.cpp/Ollama).
- Cabe en GPU de consumo: si, en equipos Apple Silicon con al menos 8-16 GB de memoria unificada; no se documenta soporte CUDA para este repo MLX.
- Opciones de despliegue: `mlx-lm` (`mlx_lm.generate`, `mlx_lm.chat`); para otros entornos, la variante GGUF Q4_K_M en ridloabelian/nusamed-qwen3-8b-gguf (Ollama/llama.cpp).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| NusaMed-8B MLX 4-bit | No disponible (base 8B) | No disponible | MLX 4-bit safetensors | Apache-2.0 | Especializado en sanidad indonesia, Apple Silicon |
| Qwen3-8B (base) | 8B | No disponible | Safetensors | Apache-2.0 | Modelo generalista sin ajuste sanitario |
| NusaMed-8B GGUF Q4_K_M | No disponible (base 8B) | No disponible | GGUF | Apache-2.0 | Misma especializacion, para llama.cpp/Ollama |

No se dispone de datos de rendimiento comparativo en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo de dominio sanitario: cualquier salida clinica requiere supervision de profesionales cualificados; no debe usarse como diagnostico autonomo.
- Riesgo de alucinacion inherente a un LLM de 8B, especialmente en dosis y recomendaciones clinicas.
- Cobertura linguistica limitada a indonesio e ingles; no se garantiza calidad en otros idiomas.
- Longitud de contexto no documentada en la informacion disponible.
- Cuantizacion 4-bit: puede degradar precision respecto al modelo fusionado en precision completa, algo critico en tareas clinicas.
- Repo con 0 descargas y 0 likes en el momento de la consulta; ecosistema poco validado por la comunidad.
- Licencia Apache-2.0 permite uso comercial, pero la responsabilidad clinica y regulatoria recae en el desplegador.
- El recuento de parametros del repo no esta verificado; no se debe inferir tamano de pesos ni VRAM a partir de el.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ridloabelian/nusamed-qwen3-8b-mlx-4bit
- Adaptador LoRA: https://huggingface.co/ridloabelian/nusamed-qwen3-8b-lora
- Variante GGUF: https://huggingface.co/ridloabelian/nusamed-qwen3-8b-gguf
- Dataset de benchmark: https://huggingface.co/datasets/ridloabelian/nusamed-bench
- Space de playground: https://huggingface.co/spaces/ridloabelian/nusamed-playground
- Coleccion NusaStack: https://huggingface.co/collections/ridloabelian/nusastack-sovereign-indonesian-ai-ecosystem-6b1a3696a86cd3f073295032
- Coleccion Local LLM & Edge Quantization: https://huggingface.co/collections/ridloabelian/local-llm-and-edge-quantization-6b122280f52a0da39242f84c
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B

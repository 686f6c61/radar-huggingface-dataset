# ridloabelian/nusaagri-qwen3-8b-mlx-4bit

## Resumen

NusaAgri-8B v1.0 (MLX 4-bit) es la version cuantizada para Apple Silicon del modelo NusaAgri-8B v1.0, un LLM especializado en agronomia indonesia (gestion integrada de plagas, acuicultura y meteorologia maritima del BMKG). Lo desarrolla el usuario ridloabelian como parte del ecosistema NusaStack, orientado a IA soberana indonesia. El modelo se obtiene fusionando el adaptador PEFT LoRA `ridloabelian/nusaagri-qwen3-8b-lora` sobre el modelo base `Qwen/Qwen3-8B` mediante `merge_and_unload`, y posteriormente cuantizando con `mlx_lm.convert` a 4 bits con grupo de cuantizacion de 64.

La relevancia de esta variante concreta es su formato: pesos MLX 4-bit en safetensors, pensados para ejecutarse en chips Apple Silicon con memoria unificada, con un minimo declarado de unos 6 GB de memoria y recomendacion de Mac con 16 GB o mas para contextos largos. El repositorio ocupa 4,6 GB y la licencia es Apache-2.0, heredada del modelo base Qwen3-8B. El modelo esta orientado a generacion de texto conversacional en indonesio e ingles, con dominio tecnico especifico en agricultura y asuntos maritimos indonesios.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen/Qwen3-8B; detalles internos no disponibles en la informacion proporcionada) |
| Parametros totales | No disponible (el recuento de parametros del repo no esta verificado; no se infiere a partir del tamano de pesos) |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | MLX 4-bit affine safetensors, `q-bits=4`, `q-group-size=64` |
| Idiomas soportados | Indonesio (id), ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors (MLX 4-bit) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen/Qwen3-8B, un transformer de la familia Qwen3, sobre el que se aplico un ajuste fino con LoRA (adaptador PEFT `ridloabelian/nusaagri-qwen3-8b-lora`) y posteriormente se fusiono con `merge_and_unload`. El resultado se convirtio al formato MLX 4-bit mediante `mlx_lm.convert` con cuantizacion affine de 4 bits y tamano de grupo 64. No se dispone en la informacion proporcionada de datos sobre el numero de tokens de entrenamiento, la composicion del dataset de ajuste ni si se emplearon tecnicas de RLHF o DPO.

El autor referencia un dataset de evaluacion propio, `ridloabelian/nusaagri-bench`, y publica artefactos de verificacion en el repositorio: un test de humo de inferencia (`mlx_smoke_test.txt`) y sumas de verificacion (`checksums.sha256`). La especializacion declarada cubre agronomia indonesia (PHT/IPM, es decir, gestion integrada de plagas), acuicultura y meteorologia maritima del BMKG.

## Capacidades

- Generacion de texto conversacional en indonesio e ingles.
- Conocimiento especializado en agronomia indonesia: gestion integrada de plagas (PHT/IPM), cultivos (se menciona explicitamente el control del saltahojas marron en arrozales), acuicultura y meteorologia maritima del BMKG.
- Razonamiento tecnico y respuesta a preguntas de dominio en los ambitos anteriores.
- Ejecucion local en Apple Silicon mediante la libreria `mlx-lm` (comandos `mlx_lm.generate` y `mlx_lm.chat`).
- No se documenta en la informacion proporcionada soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento explicito (etiquetas think).

## Casos de uso

- Asistencia tecnica agronomica en campo: un agricultor o extensionista consulta en indonesio sobre control integrado de plagas en arroz, y el modelo responde con recomendaciones de PHT/IPM gracias a su ajuste especifico sobre datos del dominio.
- Soporte a acuicultura: consultas sobre practicas de cultivo acuicola en indonesio, aprovechando el ajuste del modelo en este ambito.
- Informacion meteorologica maritima: interpretacion de avisos y datos del BMKG para navegacion o actividades pesqueras, en indonesio.
- Despliegue local en portatiles Mac: inferencia offline en equipos Apple Silicon con 16 GB o mas de memoria unificada, util en zonas rurales o con conectividad limitada donde no es viable depender de APIs en la nube.
- Chatbot de extension agraria: conversaciones multi-turno con `mlx_lm.chat` para atender consultas recurrentes de productores, con la ventaja de que los datos no salen del dispositivo.
- Evaluacion y desarrollo de ecosistemas de IA soberana: uso como base para experimentos sobre el dataset `nusaagri-bench` y para comparar el rendimiento de la cuantizacion MLX 4-bit frente a la variante GGUF Q4_K_M del mismo modelo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Memoria minima declarada por el autor: aproximadamente 6 GB de memoria unificada; se recomienda un Mac con 16 GB o mas para contextos largos.
- Plataforma objetivo: Apple Silicon (chips M de Apple) con la libreria MLX; no es un formato pensado para GPUs NVIDIA.
- No cabe en GPUs consumer NVIDIA en este formato (MLX es especifico de Apple Silicon); para esas plataformas el autor publica una variante GGUF Q4_K_M (`ridloabelian/nusaagri-qwen3-8b-gguf`).
- Opciones de despliegue: `mlx-lm` (`mlx_lm.generate`, `mlx_lm.chat`); para la variante GGUF, Ollama segun indica el autor.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| NusaAgri-8B MLX 4-bit (este modelo) | No disponible (base Qwen3-8B) | No disponible | MLX 4-bit safetensors | Apache-2.0 | Especializado en agronomia y meteorologia maritima indonesia; solo Apple Silicon |
| Qwen/Qwen3-8B | 8B (segun nombre del modelo base) | No disponible en la informacion proporcionada | Safetensors (formato original) | Apache-2.0 | Modelo base generalista; sin especializacion en dominio indonesio |
| NusaAgri-8B GGUF Q4_K_M | No disponible | No disponible | GGUF Q4_K_M | Apache-2.0 | Misma especializacion, orientado a Ollama y GPUs/CPU |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo especializado en un dominio concreto (agronomia, acuicultura y meteorologia maritima indonesia); su utilidad fuera de ese ambito no esta documentada y puede ser inferior a la del modelo base generalista.
- Riesgo de alucinacion en recomendaciones tecnicas agricolas o maritimas: no se documenta ningun mecanismo de verificacion ni datos de evaluacion que cuantifiquen la fiabilidad.
- Cobertura linguistica limitada a indonesio e ingles; no se declara soporte de otros idiomas, incluido el castellano.
- La cuantizacion a 4 bits con grupo de 64 introduce perdida de precision respecto al modelo fusionado en precision completa; no se publican metricas de esa degradacion.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero deben respetarse las condiciones de atribucion y aviso de la licencia; el modelo deriva de Qwen/Qwen3-8B y de un adaptador LoRA del mismo autor.
- El recuento de parametros del repositorio no esta verificado y no debe inferirse del tamano de pesos (4,6 GB) para estimar requisitos de memoria.
- Formato MLX exclusivo de Apple Silicon: no es desplegable directamente en infraestructura NVIDIA o en servidores x86 sin recurrir a otras variantes del modelo.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia publica de uso en produccion ni de validacion independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ridloabelian/nusaagri-qwen3-8b-mlx-4bit
- Adaptador PEFT LoRA: https://huggingface.co/ridloabelian/nusaagri-qwen3-8b-lora
- Variante GGUF + Ollama (Q4_K_M): https://huggingface.co/ridloabelian/nusaagri-qwen3-8b-gguf
- Dataset de benchmark: https://huggingface.co/datasets/ridloabelian/nusaagri-bench
- Space de playground interactivo: https://huggingface.co/spaces/ridloabelian/nusaagri-playground
- Coleccion NusaStack: https://huggingface.co/collections/ridloabelian/nusastack-sovereign-indonesian-ai-ecosystem-6b1a3696a86cd3f073295032
- Coleccion Local LLM & Edge Quantization: https://huggingface.co/collections/ridloabelian/local-llm-and-edge-quantization-6b122280f52a0da39242f84c
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B

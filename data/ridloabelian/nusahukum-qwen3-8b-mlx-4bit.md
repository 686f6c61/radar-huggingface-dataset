# ridloabelian/nusahukum-qwen3-8b-mlx-4bit

## Resumen

NusaHukum-8B v1.0 (MLX 4-bit) es una cuantizacion en formato MLX de 4 bits del modelo NusaHukum-8B, un LLM especializado en derecho estatutario indonesio y en la deteccion de "fake pasal" (referencias legales inventadas). Lo desarrolla el usuario ridloabelian dentro del ecosistema NusaStack y se obtiene fusionando el modelo base Qwen/Qwen3-8B (licencia Apache-2.0) con el adaptador PEFT LoRA ridloabelian/nusahukum-qwen3-8b-lora, y convirtiendo el resultado con `mlx_lm.convert`.

El modelo esta pensado para ejecutarse en Apple Silicon mediante la libreria `mlx-lm`, con cuantizacion afina de 4 bits y grupo de 64 (`q-bits=4, q-group-size=64`). El repositorio ocupa 4,6 GB y el autor indica un minimo de unos 6 GB de memoria unificada, recomendando Mac con 16 GB o mas para contextos largos. Su relevancia radica en ser una alternativa local y soberana para consultas legales en indonesio, un nicho poco cubierto por los modelos generalistas.

El modelo soporta indonesio (id) e ingles (en), tiene pipeline de generacion de texto y se distribuye bajo licencia Apache-2.0. No se han publicado datos de benchmarks ni de entrenamiento en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3-8B); detalles internos no disponibles |
| Parametros totales | No disponible (el recuento del repo no esta verificado) |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | MLX 4-bit afina, `q-bits=4`, `q-group-size=64` |
| Idiomas soportados | Indonesio (id), ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors MLX 4-bit (formato nativo de Apple MLX) |

## Arquitectura y entrenamiento

El modelo es una cuantizacion MLX de 4 bits de NusaHukum-8B v1.0, que a su vez resulta de la fusion (`merge_and_unload`) de Qwen/Qwen3-8B con el adaptador LoRA `ridloabelian/nusahukum-qwen3-8b-lora`. La arquitectura subyacente es la de Qwen3-8B (transformer denso), aunque la model card no detalla capas, dimensiones ni mecanismos de atencion concretos.

No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. El adaptador LoRA se asocia al dataset `ridloabelian/nusahukum-bench`, orientado a evaluacion legal, pero no se documenta el proceso de ajuste. La innovacion destacable es la cuantizacion MLX 4-bit con grupo de 64, optimizada para memoria unificada de Apple Silicon.

## Capacidades

- Generacion de texto conversacional en indonesio e ingles.
- Razonamiento y respuesta sobre derecho estatutario indonesio (NusaHukum).
- Deteccion de "fake pasal": identificacion de referencias legales inventadas o incorrectas.
- Soporte de conversaciones multi-turno (pipeline `conversational`).
- Ejecucion local en Apple Silicon mediante `mlx-lm`.
- No se documentan capacidades de vision, audio, tool calling ni modo de razonamiento explicito (etiquetas think) en la informacion disponible.

## Casos de uso

- Consulta legal en indonesio: el modelo responde preguntas sobre normativa (por ejemplo, obligaciones de notificacion de violaciones de datos personales segun la UU PDP No. 27 de 2022) en local, sin depender de APIs externas.
- Verificacion de citas legales: integrado en un pipeline de revision documental para marcar "pasal" inexistentes o mal referenciados en borradores contractuales.
- Asistencia a estudiantes de derecho: generacion de explicaciones y resumenes de articulos en indonesio con ejecucion en portatiles Apple.
- Prototipado de chatbots legales internos: despliegue con `mlx_lm.chat` para pruebas rapidas de conversacion multi-turno.
- Generacion de borradores de correspondencia legal: redaccion de textos administrativos en indonesio con terminologia juridica.
- Evaluacion comparativa en investigacion: uso del dataset `nusahukum-bench` para medir la fiabilidad legal de modelos locales frente a generalistas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Memoria minima estimada por el autor: ~6 GB de memoria unificada.
- Recomendacion del autor: Mac con 16 GB o mas para contextos largos.
- Tamano del repositorio: 4,6 GB.
- Compatibilidad: exclusivamente Apple Silicon (MLX); no es ejecutable directamente en CUDA.
- Despliegue: `mlx-lm` (`mlx_lm.generate`, `mlx_lm.chat`). Existe una variante GGUF + Ollama (`Q4_K_M`) en `ridloabelian/nusahukum-qwen3-8b-gguf` para otros entornos.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| NusaHukum-8B MLX 4-bit | No disponible (base Qwen3-8B) | No disponible | Apache-2.0 | Hugging Face (MLX) |
| Qwen/Qwen3-8B | 8B (segun nombre) | No disponible | Apache-2.0 | Hugging Face |
| NusaHukum-8B GGUF Q4_K_M | No disponible | No disponible | Apache-2.0 | Hugging Face (GGUF/Ollama) |

No se dispone de datos de rendimiento comparativo en la informacion proporcionada.

## Limitaciones y advertencias

- No hay benchmarks publicados que validen la calidad legal del modelo.
- Riesgo de alucinacion en referencias normativas; la propia especializacion en "fake pasal" sugiere que el problema es relevante y debe verificarse contra fuentes oficiales.
- Cobertura linguistica limitada a indonesio e ingles.
- Longitud de contexto no documentada.
- Ejecucion restringida a Apple Silicon en este formato; para otros entornos debe usarse la variante GGUF.
- Licencia Apache-2.0 permite uso comercial, pero sin garantias legales sobre la exactitud del contenido juridico generado.
- El recuento de parametros del repositorio no esta verificado; no debe inferirse VRAM a partir de el.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ridloabelian/nusahukum-qwen3-8b-mlx-4bit
- Adaptador LoRA: https://huggingface.co/ridloabelian/nusahukum-qwen3-8b-lora
- Variante GGUF + Ollama: https://huggingface.co/ridloabelian/nusahukum-qwen3-8b-gguf
- Dataset de benchmark: https://huggingface.co/datasets/ridloabelian/nusahukum-bench
- Space de playground: https://huggingface.co/spaces/ridloabelian/nusahukum-playground
- Coleccion NusaStack: https://huggingface.co/collections/ridloabelian/nusastack-sovereign-indonesian-ai-ecosystem-6b1a3696a86cd3f073295032
- Coleccion Local LLM & Edge Quantization: https://huggingface.co/collections/ridloabelian/local-llm-and-edge-quantization-6b122280f52a0da39242f84c
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B

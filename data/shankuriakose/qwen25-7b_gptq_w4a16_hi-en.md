# shankuriakose/qwen25-7b_gptq_w4a16_hi-en

## Resumen

`qwen25-7b_gptq_w4a16_hi-en` es una cuantización de solo pesos en formato GPTQ W4A16 (pesos en 4 bits, activaciones en 16 bits) del modelo `Qwen/Qwen2.5-7B-Instruct`, publicada por el usuario `shankuriakose`. El objetivo declarado es servir como una celda de una rejilla de investigación que estudia si la cuantización afecta de forma distinta a entradas con cambio de código hindi-inglés frente a hindi monolingüe. La calibración se realizó con texto general de dominio en proporción 50/50 hindi-inglés.

Se trata de un artefacto de investigación, no de un modelo ajustado ni evaluado para uso en producción. El repositorio ocupa 5,6 GB y se distribuye en formato `safetensors` bajo licencia Apache 2.0, compatible con `transformers` y `text-generation-inference`. No se han publicado métricas de evaluación ni datos de idiomas en los metadatos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen2, derivado de Qwen2.5-7B-Instruct) |
| Parametros totales | No disponible (el recuento de parametros no esta verificado; no se infiere del tamano de pesos) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada del modelo base, no declarada aqui) |
| Tipos de cuantizacion | GPTQ W4A16 (pesos 4 bits, activaciones 16 bits); solo pesos |
| Idiomas soportados | No disponible en metadatos; calibrado en hindi e ingles (50/50) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (compressed-tensors) |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen2.5-7B-Instruct`, un transformer denso de la familia Qwen2. No se ha reentrenado: se ha aplicado una cuantización de solo pesos mediante `llm-compressor` (version 0.14.0.1) con el modificador `GPTQModifier` y el esquema W4A16. Las capas objetivo son las lineales (`Linear`), excluyendo `lm_head`. La calibración empleó 512 muestras de hasta 2048 tokens cada una, procedentes de texto general de dominio en hindi e inglés en proporcion 50/50, con el modelo cargado en `torch.bfloat16`.

No se documentan datos de entrenamiento adicionales, ni procesos de RLHF o DPO propios, ni innovaciones tecnicas mas alla de la propia cuantizacion. Las versiones de librerias declaradas son Python 3.10.22, `compressed-tensors` 0.19.0, `transformers` 5.17.0, `torch` 2.13.0, `datasets` 5.2.0 y `accelerate` 1.15.0.

## Capacidades

- Generacion de texto en hindi, ingles y entradas con cambio de codigo hindi-ingles (objetivo de calibracion).
- Conversacion multi-turno y formato instruct, heredados de Qwen2.5-7B-Instruct.
- Razonamiento, codigo y matematicas: capacidades del modelo base, no reevaluadas tras la cuantizacion.
- Soporte de tool calling y function calling: heredado del modelo base, no verificado en esta version cuantizada.
- Capacidades de agente y razonamiento multi-paso: heredadas del modelo base, no verificadas.
- Capacidades multilingues: no documentadas en esta ficha; solo se declara calibracion en hindi e ingles.
- Modo thinking, vision o audio: no disponibles en esta version.

## Casos de uso

- Investigacion sobre cuantizacion y cambio de codigo: usar el modelo como celda de control en experimentos que comparen el rendimiento en hindi-ingles frente a hindi monolingue tras aplicar GPTQ W4A16, tal como plantea el autor.
- Evaluacion de degradacion por cuantizacion: medir la diferencia de calidad entre esta version y el modelo base en tareas de generacion en hindi e ingles para cuantificar el impacto de la cuantizacion de 4 bits.
- Prototipado de asistentes conversacionales bilingues hindi-ingles: aprovechar el formato instruct y la calibracion bilingue para pruebas de concepto de chat en entornos de investigacion, sin garantias de produccion.
- Despliegue con vLLM en entornos de laboratorio: el modelo declara compatibilidad con vLLM (`LLM(model="<repo id>")`) y con `text-generation-inference`, lo que facilita su integracion en pipelines de evaluacion automatizada.
- Generacion de texto en ingles como caso base: emplear el modelo en tareas generales de generacion en ingles para comparar su comportamiento con el modelo base sin cuantizar.
- Estudio de latencia y memoria: servir el modelo en GPU de gama media para medir el ahorro de memoria y latencia que aporta W4A16 frente al modelo en bfloat16, con fines de benchmarking interno.
- Referencia para recetas de cuantizacion: reutilizar la configuracion de calibracion (512 muestras, 2048 tokens, 50/50 hindi-ingles) como plantilla para cuantizar otros modelos con `llm-compressor`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma verificada. El repositorio ocupa 5,6 GB en disco; no se infiere la VRAM a partir de ese dato.
- GPU recomendadas: no disponibles en la informacion proporcionada.
- Compatibilidad con GPU de consumo: no confirmada; el formato W4A16 reduce el peso en memoria respecto a bfloat16, pero no se declara soporte en GPU concretas.
- Opciones de despliegue: vLLM (mencionado en la model card) y `text-generation-inference` (etiqueta `text-generation-inference` y `endpoints_compatible`); `transformers` como libreria base. No se mencionan llama.cpp, Ollama ni TGI con detalle adicional.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `shankuriakose/qwen25-7b_gptq_w4a16_hi-en` | No disponible (base Qwen2.5-7B) | No disponible | GPTQ W4A16 | Apache 2.0 | Hugging Face |
| `Qwen/Qwen2.5-7B-Instruct` (modelo base) | 7B (familia Qwen2.5) | No disponible en esta ficha | Sin cuantizar (bfloat16) | Apache 2.0 | Hugging Face |
| Otras cuantizaciones GPTQ W4A16 de Qwen2.5-7B-Instruct | 7B (familia Qwen2.5) | No disponible | GPTQ W4A16 | Apache 2.0 | Hugging Face (comunidad) |

No se dispone de datos de rendimiento comparativos en la informacion proporcionada; la unica diferencia documentada frente al modelo base es la calibracion bilingue hindi-ingles y la cuantizacion W4A16.

## Limitaciones y advertencias

- Es un artefacto de investigacion: el autor indica explicitamente que no esta ajustado ni evaluado para uso en produccion.
- No se han publicado benchmarks ni evaluaciones de calidad tras la cuantizacion; el impacto de W4A16 en hindi-ingles frente a hindi monolingue es precisamente lo que se investiga.
- Riesgo de alucinacion: inherente al modelo base y no cuantificado en esta version.
- Sesgos conocidos: no documentados en la informacion proporcionada.
- Limitaciones de contexto o idioma: no se declara longitud de contexto ni lista de idiomas soportados en los metadatos; la calibracion se limita a hindi e ingles.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero al ser un artefacto de investigacion sin evaluacion, su uso en produccion no esta respaldado por el autor.
- El recuento de parametros no esta verificado y no debe inferirse del tamano del repositorio.
- Solo se ha calibrado con 512 muestras de hasta 2048 tokens, lo que puede limitar la representatividad de la calibracion para dominios especializados.

## Enlaces

- Hugging Face: https://huggingface.co/shankuriakose/qwen25-7b_gptq_w4a16_hi-en
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct

# shankuriakose/llama31-8b_awq_w8a16_en

## Resumen

`llama31-8b_awq_w8a16_en` es una version cuantizada del modelo `meta-llama/Llama-3.1-8B-Instruct` de Meta, generada mediante cuantizacion AWQ de solo pesos en esquema W8A16 (pesos en 8 bits, activaciones en 16 bits). El autor, `shankuriakose`, la publica como artefacto de investigacion para estudiar si la cuantizacion afecta de forma distinta a entradas con code-switching hindi-ingles que a hindi monolingue. La calibracion se realizo exclusivamente con texto en ingles de dominio general.

El modelo hereda la arquitectura y capacidades del Llama 3.1 8B Instruct original, pero no ha sido ajustado ni evaluado para uso en produccion. El repositorio ocupa 9,2 GB y se distribuye en formato `safetensors` con metadatos de `compressed-tensors` y `llm-compressor`, compatible con `transformers` y vLLM. Su relevancia es metodologica: sirve como celda de control en una rejilla experimental sobre el impacto de la cuantizacion en escenarios multilingues.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Llama 3.1 8B Instruct) |
| Parametros totales | 8B (heredados del modelo base; recuento no verificado) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base soporta 128K tokens) |
| Tipos de cuantizacion | AWQ W8A16 (pesos 8 bits, activaciones 16 bits) |
| Idiomas soportados | no disponible (calibrado solo con texto en ingles) |
| Licencia | llama3.1 (Llama 3.1 Community License) |
| Formato de pesos | safetensors (compressed-tensors) |

## Arquitectura y entrenamiento

El modelo parte de `meta-llama/Llama-3.1-8B-Instruct`, un transformer decoder-only de 8.000 millones de parametros. Sobre ese checkpoint se aplico una cuantizacion AWQ de solo pesos con `llm-compressor` (version 0.14.0.1) y el modificador `AWQModifier`, en esquema W8A16. Las capas objetivo fueron las lineales (`Linear`), excluyendo `lm_head`. La calibracion utilizo 512 muestras de hasta 2048 tokens cada una, restringidas a texto en ingles de dominio general, cargadas en `torch.bfloat16`.

No se realizo entrenamiento adicional, RLHF ni DPO en esta version: se trata de un proceso de compresion post-entrenamiento. El interes tecnico reside en la condicion de calibracion monolingue en ingles, que permite comparar el comportamiento del modelo cuantizado frente a entradas code-switched hindi-ingles y hindi monolingue en un marco experimental controlado.

## Capacidades

- Generacion de texto y conversacion multi-turno (heredadas del modelo base Instruct).
- Razonamiento, matematicas y generacion de codigo (capacidades del Llama 3.1 8B Instruct original).
- Soporte de tool calling y function calling (heredado del modelo base).
- Capacidades multilingues del modelo base, aunque la calibracion se limito a ingles.
- Uso como artefacto de investigacion para evaluar efectos de cuantizacion en code-switching hindi-ingles.
- Compatibilidad con `transformers` y despliegue en vLLM.

## Casos de uso

- Investigacion sobre cuantizacion multilingue: comparar el rendimiento de este checkpoint (calibrado en ingles) frente a variantes calibradas en hindi o en datos code-switched, midiendo degradacion en tareas de comprension y generacion.
- Estudio de code-switching hindi-ingles: evaluar si la cuantizacion W8A16 introduce sesgos diferenciales en entradas mezcladas frente a monolingues, usando este modelo como celda de control en ingles.
- Reproducibilidad experimental: servir como referencia reproducible de una receta AWQ concreta (llm-compressor 0.14.0.1, 512 muestras, 2048 tokens) para validar pipelines de cuantizacion.
- Despliegue en vLLM para pruebas de latencia y memoria: medir el ahorro de VRAM de W8A16 frente al modelo base en bfloat16 en entornos de evaluacion.
- Generacion de texto en ingles en entornos de laboratorio: aprovechar las capacidades Instruct del modelo base para tareas de chat y resumen en ingles dentro de experimentos controlados.
- Base para experimentos de calibracion: reutilizar la receta y comparar con calibraciones en otros idiomas o dominios para estudiar sensibilidad de AWQ a la distribucion de calibracion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 9,2 GB; con pesos en 8 bits y activaciones en 16 bits, la huella de pesos ronda los 8-9 GB, mas overhead de activaciones y cache KV. No se proporcionan cifras oficiales.
- GPU recomendadas: no disponible en la informacion proporcionada. Por tamano, cabria en GPUs con 16-24 GB de VRAM (por ejemplo, RTX 4090 o A10G), aunque no hay datos verificados.
- Cabe en consumer GPU: previsiblemente si en GPUs de 24 GB, sujeto a verificacion empirica.
- Opciones de despliegue: vLLM (documentado en la model card), `transformers` con `compressed-tensors`. No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `shankuriakose/llama31-8b_awq_w8a16_en` | 8B | no disponible | AWQ W8A16 | llama3.1 | Hugging Face |
| `meta-llama/Llama-3.1-8B-Instruct` | 8B | 128K | bfloat16 original | llama3.1 | Hugging Face |
| Otras variantes AWQ de Llama 3.1 8B | 8B | 128K | AWQ W4A16 / W8A16 | llama3.1 | Hugging Face (varias) |

No se dispone de datos de rendimiento comparativo en la informacion proporcionada.

## Limitaciones y advertencias

- Artefacto de investigacion: el autor indica explicitamente que no esta ajustado ni evaluado para uso en produccion.
- Calibracion solo en ingles: el comportamiento en hindi, code-switching u otros idiomas puede degradarse de forma no medida.
- Sin benchmarks publicados: no hay evidencia cuantitativa de la perdida de calidad frente al modelo base.
- Riesgo de alucinacion: heredado del Llama 3.1 8B Instruct, sin evaluacion especifica tras la cuantizacion.
- Restricciones de licencia: sujeta a la Llama 3.1 Community License, con condiciones de uso comercial y atribucion.
- Recuento de parametros no verificado y ausencia de datos de contexto en la ficha del repositorio.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: sin validacion comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/shankuriakose/llama31-8b_awq_w8a16_en
- Modelo base: https://huggingface.co/meta-llama/Llama-3.1-8B-Instruct

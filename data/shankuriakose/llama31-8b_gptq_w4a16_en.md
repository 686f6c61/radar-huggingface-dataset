# shankuriakose/llama31-8b_gptq_w4a16_en

## Resumen

`llama31-8b_gptq_w4a16_en` es una cuantizacion weight-only GPTQ en esquema W4A16 (pesos en 4 bits, activaciones en 16 bits) del modelo `meta-llama/Llama-3.1-8B-Instruct` de Meta, publicada por el usuario `shankuriakose`. El proceso se realizo con `llm-compressor` (oneshot) usando `GPTQModifier` y calibracion sobre texto en ingles de dominio general (512 muestras de hasta 2048 tokens), dejando `lm_head` fuera de la cuantizacion.

El interes del artefacto es de investigacion: forma parte de una rejilla experimental que estudia si la cuantizacion afecta de manera distinta a entradas con code-switching hindi-ingles frente a hindi monolingue. El propio autor lo declara explicitamente como un artefacto de investigacion no ajustado ni evaluado para uso en produccion, y las etiquetas del repositorio incluyen `hindi` y `code-switching` pese a que la calibracion fue solo en ingles.

El modelo base, Llama 3.1 8B Instruct, es un transformer decoder-only denso de 8.000 millones de parametros con 128.000 tokens de contexto y licencia Llama 3.1 Community License. La cuantizacion reduce el peso del repositorio a 5,7 GB, lo que facilita su despliegue en GPUs de consumo, a costa de la degradacion tipica de una cuantizacion de 4 bits.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (heredada de Llama 3.1 8B Instruct) |
| Parametros totales | 8B (modelo base); cuantizados a 4 bits en los modulos lineales |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 128.000 tokens (modelo base) |
| Tipos de cuantizacion | GPTQ W4A16 (pesos 4 bits, activaciones 16 bits), weight-only |
| Idiomas soportados | No disponible (calibracion solo en ingles; etiquetas del repo mencionan hindi y code-switching) |
| Licencia | Llama 3.1 Community License |
| Formato de pesos | safetensors con `compressed-tensors` (compatible con transformers y vLLM) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Llama 3.1 8B Instruct: un transformer decoder-only denso con atencion de tipo GQA, RoPE y contexto extendido a 128.000 tokens. No hay cambios arquitectonicos respecto al modelo base; el repositorio solo contiene los pesos cuantizados.

El proceso de cuantizacion emplea `llm-compressor` 0.14.0.1 con `GPTQModifier` en esquema W4A16, aplicado a todos los modulos `Linear` excepto `lm_head`. La calibracion se realizo con 512 muestras de hasta 2048 tokens de texto en ingles de dominio general, cargando el modelo en `torch.bfloat16`. Las versiones de referencia documentadas son Python 3.10.22, `compressed-tensors` 0.19.0, `transformers` 5.17.0, `torch` 2.13.0, `datasets` 5.2.0 y `accelerate` 1.15.0. No se documento ningun ajuste posterior (RLHF, DPO ni fine-tuning) especifico para este artefacto.

## Capacidades

- Generacion de texto en ingles y otros idiomas heredados del modelo base Llama 3.1 8B Instruct.
- Razonamiento y generacion de codigo, matematicas y respuestas conversacionales multi-turno, en la medida en que el modelo base las soporte.
- Soporte de tool calling y function calling heredado de Llama 3.1 Instruct.
- Capacidad de agentes y razonamiento multi-paso (multi-step reasoning) heredada del modelo base.
- Contexto largo de hasta 128.000 tokens.
- No dispone de vision, audio ni modo de razonamiento explicito (thinking mode).
- Las etiquetas del repositorio mencionan hindi y code-switching, pero no hay evaluacion publicada que confirme el rendimiento en esos escenarios tras la cuantizacion.

## Casos de uso

- Investigacion sobre cuantizacion y multilingue: el artefacto esta disenado para comparar el impacto de GPTQ W4A16 en entradas hindi-ingles frente a hindi monolingue, integrandose en la rejilla experimental del autor junto a otras celdas de calibracion.
- Despliegue en GPU de consumo: al ocupar 5,7 GB en disco, puede servirse con vLLM o `transformers` en GPUs como RTX 4090 o RTX 3090 para prototipos y pruebas locales.
- Generacion de texto conversacional en ingles: uso directo como modelo instructivo para asistencia y chat en entornos de investigacion donde el rendimiento exacto del modelo base no sea critico.
- Evaluacion comparativa de cuantizaciones: servir como punto de referencia (calibracion en ingles) frente a variantes calibradas en hindi o en datos mixtos dentro del mismo estudio.
- Pruebas de pipelines de inferencia con `compressed-tensors`: validar la carga de pesos W4A16 en `transformers` 5.x y vLLM antes de adoptar el esquema en modelos propios.
- Generacion de codigo en entornos de prototipado: aprovechando las capacidades del modelo base, siempre que se acepte la degradacion introducida por la cuantizacion de 4 bits.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 5,7 GB solo para pesos en W4A16, mas overhead de activaciones y cache KV; en la practica se recomienda al menos 8-10 GB para contextos moderados y bastante mas para contextos cercanos a 128.000 tokens.
- GPU recomendadas: A100 40/80 GB, H100, L40S para produccion o contextos largos; RTX 4090, RTX 3090 o RTX A6000 para desarrollo.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas de VRAM para contextos cortos y con cuantizacion W4A16; para contextos largos se necesita mas memoria por la cache KV.
- Opciones de despliegue: vLLM (documentado en la model card), `transformers` con `compressed-tensors`, y potencialmente TGI por la compatibilidad declarada con `text-generation-inference` y `endpoints_compatible`.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `shankuriakose/llama31-8b_gptq_w4a16_en` | 8B (4 bits) | 128.000 | GPTQ W4A16 | Llama 3.1 Community | Hugging Face (0 descargas) |
| `meta-llama/Llama-3.1-8B-Instruct` | 8B (bf16) | 128.000 | Ninguna | Llama 3.1 Community | Hugging Face (oficial) |
| Otras cuantizaciones GPTQ/AWQ de Llama 3.1 8B | 8B (4 bits) | 128.000 | GPTQ/AWQ W4A16 | Llama 3.1 Community | Hugging Face (comunidad) |

No se dispone de datos de rendimiento comparativos publicados para este artefacto concreto.

## Limitaciones y advertencias

- Artefacto de investigacion: el autor indica explicitamente que no esta ajustado ni evaluado para uso en produccion.
- Calibracion solo en ingles: el rendimiento en hindi y en entradas con code-switching hindi-ingles no esta verificado y puede degradarse de forma distinta a la observada en ingles.
- Riesgo de alucinacion: heredado del modelo base Llama 3.1 8B Instruct, sin mitigaciones adicionales.
- Degradacion por cuantizacion: W4A16 introduce perdida de precision en pesos que puede afectar a tareas sensibles como matematicas o codigo.
- Licencia Llama 3.1 Community License: impone restricciones de uso comercial y requiere cumplir sus terminos, incluida la atribucion "Built with Llama".
- Sin evaluacion publicada: no hay benchmarks, descargas ni validacion de la comunidad que respalden su calidad.
- Contexto largo: aunque el modelo base soporta 128.000 tokens, el uso practico de contextos muy largos requiere VRAM adicional para la cache KV.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/shankuriakose/llama31-8b_gptq_w4a16_en
- Modelo base: https://huggingface.co/meta-llama/Llama-3.1-8B-Instruct
- Licencia Llama 3.1: incluida en el repositorio como `LICENSE`

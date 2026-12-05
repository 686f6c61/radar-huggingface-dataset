# tayaee/gamblerinsight-1-qwen2.5-14b-qlora-final

## Resumen

GamblerInsight Smoke (`gamblerinsight-1-qwen2.5-14b-qlora-final`) es un punto de control experimental de la plataforma GamblerInsight, entrenado por el usuario de Hugging Face `tayaee` a partir de `Qwen/Qwen2.5-14B-Instruct`. Se trata de un modelo de generación de texto orientado a razonamiento financiero multi-paso y a la llamada de herramientas (tool calling), con dos herramientas financieras integradas: consulta de precios OHLCV y consulta de indicadores técnicos (RSI, MACD, BBANDS, SMA, EMA, ATR, OBV, MFI, divergencia y `priced_in_score`).

El modelo fue entrenado con QLoRA/LoRA en BF16 sobre la plataforma DGX Spark GB10, con solo 15 pasos de optimización sobre 10 trayectorias de conversación (`sft_ohgunyoung_v1.jsonl`). Su propósito declarado es la verificación del pipeline completo de entrenamiento, fusión del adaptador, despliegue en Hugging Face Hub y servicio con vLLM; no está pensado para uso en producción ni para decisiones de trading reales. Con 14.77 mil millones de parámetros y licencia Apache-2.0, es relevante como ejemplo de referencia de cómo montar un agente financiero con tool calling sobre un modelo base abierto, aunque su escasísimo entrenamiento limita drásticamente su calidad de salida.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder (familia Qwen2.5), fine-tuned con LoRA |
| Parametros totales | 14.770.033.664 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (la de Qwen2.5-14B-Instruct es 128K, pero no se declara en la ficha) |
| Tipos de cuantizacion | BF16/FP16 (LoRA entrenado en BF16, adaptador fusionado en pesos completos) |
| Idiomas soportados | Ingles (en), coreano (ko) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (endpoint_compatible, compatible con text-generation-inference) |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen2.5-14B-Instruct`, un transformer decoder denso de 14.77 mil millones de parametros. El ajuste se realizo mediante LoRA con PEFT en BF16 (`lora_bf16`), con hiperparametros `r=8`, `alpha=16` y `dropout=0.05`, y una tasa de aprendizaje de 0.0002 con batch size 2. El entrenamiento fue minimo: `max_steps=15` sobre 10 trayectorias del dataset `sft_ohgunyoung_v1.jsonl`, con una perdida final de 1.0739 (media de 1.6624). Tras el entrenamiento, el adaptador se fusiono en un checkpoint estandar de safetensors para su despliegue directo con vLLM.

El formato de entrenamiento consiste en trayectorias de tool calling en dos turnos: el usuario solicita un analisis financiero con un ticker, el asistente emite una o varias llamadas a `lookup_stock_price` o `lookup_technical_indicators`, se recibe la observacion de la herramienta, y en el segundo turno el asistente genera razonamiento estructurado dentro de etiquetas think, un bloque de previsión maquina-legible en `<forecast_json>...</forecast_json>` y un informe final legible. No se declara RLHF ni DPO; el entrenamiento es exclusivamente SFT sintetico a muy pequeña escala.

## Capacidades

- Generacion de texto conversacional heredada de Qwen2.5-14B-Instruct (ingles y coreano).
- Tool calling con formato Hermes: emite llamadas JSON a `lookup_stock_price` (snapshot OHLCV: ticker, close, open, high, low, volume, timestamp) y `lookup_technical_indicators` (RSI, MACD, BBANDS, SMA, EMA, ATR, OBV, MFI, divergence, priced_in_score).
- Razonamiento financiero multi-turno en dos pasos: llamada a herramientas, observacion, y sintesis posterior.
- Salida estructurada: razonamiento en etiquetas think, bloque de previsión en `<forecast_json>` e informe final en lenguaje natural.
- Compatibilidad con la API de chat estilo OpenAI (endpoint `/v1/chat/completions`) con `tool_choice="auto"`.

## Casos de uso

- Verificacion de pipelines de entrenamiento y despliegue: es el uso previsto por el autor; sirve para validar el flujo completo LoRA → merge → Hub → vLLM con tool calling antes de entrenar versiones serias.
- Prototipado de agentes financieros: permite probar rapidamente un agente que consulta precios e indicadores tecnicos y sintetiza un analisis, integrandose con vLLM y el SDK de OpenAI.
- Pruebas de tool calling con parser Hermes: util como banco de pruebas para configurar `--enable-auto-tool-choice --tool-call-parser hermes` en vLLM y depurar formatos de llamada.
- Desarrollo de formatos de salida estructurada: el bloque `<forecast_json>` es un ejemplo de como forzar salidas maquina-legibles combinadas con razonamiento en etiquetas think.
- Demostraciones educativas sobre razonamiento financiero multi-hop: se puede usar para explicar en tutoriales como un LLM encadena consultas de datos y sintesis de indicadores.
- Pruebas de inferencia local con Transformers: el modelo carga con `AutoModelForCausalLM` y `apply_chat_template` para experimentacion sin servidor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica metrica de entrenamiento declarada es la perdida: final 1.0739, media 1.6624. Dado el entrenamiento de solo 15 pasos sobre 10 trayectorias, no debe esperarse rendimiento competitivo en tareas financieras o generales.

## Requisitos de hardware

- VRAM estimada para inferencia: unos 30 GB en BF16/FP16 para los 14.77 mil millones de parametros (sin cuantizacion adicional publicada en el repo).
- GPU recomendadas: A100 40 GB, A100 80 GB, H100 o RTX A6000 para servir en BF16; en consumer, una RTX 4090 (24 GB) requeriria cuantizacion no publicada en este repo.
- No cabe de forma nativa en GPUs consumer de 24 GB sin cuantizar; el repo pesa 59.2 GB en safetensors.
- Despliegue: vLLM (recomendado por el autor, con parser de herramientas Hermes), Transformers local, y en principle cualquier runtime compatible con safetensors Qwen2.5 (llama.cpp mediante conversion GGUF no incluida en el repo, TGI).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Base | Contexto | Licencia | Enfoque |
|---|---|---|---|---|---|
| gamblerinsight-1-qwen2.5-14b-qlora-final | 14.77 B | Qwen2.5-14B-Instruct | no disponible | Apache-2.0 | Agente financiero con tool calling (smoke test) |
| Qwen/Qwen2.5-14B-Instruct | 14.77 B | Qwen2.5 | 128K | Apache-2.0 | Chat generalista multilingue |
| Qwen/Qwen2.5-14B-Instruct-1M | 14.77 B | Qwen2.5 | 1M | Apache-2.0 | Chat generalista con contexto extenso |

Frente a su modelo base, este checkpoint solo aporta el formato de trayectorias financieras con dos herramientas especificas; dado el entrenamiento minimo (15 pasos, 10 muestras), en tareas generales rinde igual o peor que Qwen2.5-14B-Instruct.

## Limitaciones y advertencias

- Entrenamiento minimo: solo 15 pasos sobre 10 trayectorias; las salidas pueden ser incompletas, inconsistentes o alucinadas, segun declara el propio autor.
- No apto para trading real: el uso previsto es verificacion de pipeline; queda fuera del alcance la gestion de carteras, decisiones de trading y asesoramiento financiero regulado.
- Riesgo de alucinacion alto, agravado por la diminuta escala del fine-tuning.
- Datos obsoletos: las observaciones de herramientas usadas en el entrenamiento son snapshots y pueden estar desfasadas en inferencia.
- Idioma: declarado para ingles y coreano; no hay soporte declarado para castellano ni otros idiomas.
- No se han publicado evaluaciones de seguridad, sesgos o robustez; el modelo hereda los sesgos de Qwen2.5-14B-Instruct y del dataset sintetico no publicado en detalle.
- La salida `<forecast_json>` no debe interpretarse como recomendacion de compra, venta o mantenimiento de valores; el autor incluye un disclaimer explicito al respecto.
- Longitud de contexto no declarada en la model card.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tayaee/gamblerinsight-1-qwen2.5-14b-qlora-final
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-14B-Instruct

# tayaee/gamblerinsight-1-qwen2.5-7b-qlora-final

## Resumen

GamblerInsight Smoke (`gamblerinsight-1-qwen2.5-7b-qlora-final`) es un checkpoint de prueba de humo (smoke test) desarrollado por el usuario tayaee, afinado a partir de `Qwen/Qwen2.5-7B-Instruct`. No se trata de un modelo de produccion, sino de una validacion de extremo a extremo de un pipeline de entrenamiento, fusion de adaptadores y despliegue en Hugging Face Hub para servido con vLLM. El objetivo declarado es verificar la cadena completa: trayectorias de tool calling de dos turnos, merge del adaptador LoRA en un checkpoint safetensors estandar y publicacion en el Hub.

El modelo esta orientado a razonamiento financiero multi-salto y a la invocacion de dos herramientas concretas: `lookup_stock_price` (snapshot OHLCV de un ticker) y `lookup_technical_indicators` (RSI, MACD, BBANDS, SMA, EMA, ATR, OBV, MFI, divergencia y un `priced_in_score`). Sobre la base Qwen2.5-7B-Instruct, hereda una arquitectura transformer densa con 7.635.801.600 parametros totales y una ventana de contexto de 32.768 tokens (la nativa de Qwen2.5-7B).

Su relevancia es acotada y de caracter ingenieril: sirve como referencia de como estructurar un agente financiero con etiquetas think y un bloque `forecast_json` legible por maquina, pero su entrenamiento es deliberadamente minimo (15 pasos sobre 10 trayectorias), por lo que no debe emplearse en produccion ni en decisiones de inversion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen2), decoder-only, con RoPE, GQA y SwiGLU |
| Parametros totales | 7.635.801.600 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 32.768 tokens (heredado de Qwen2.5-7B-Instruct) |
| Tipos de cuantizacion | No especificados por el autor; al ser un checkpoint safetensors en BF16/FP16, admite cuantizacion estandar (GGUF, AWQ, GPTQ) mediante herramientas externas |
| Idiomas soportados | Ingles (en), coreano (ko) |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors (adaptador LoRA fusionado en el checkpoint base) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen2.5-7B-Instruct: un transformer decoder-only denso con atencion de consultas agrupadas (GQA), embeddings rotatorios (RoPE) y capas feed-forward SwiGLU. El afinamiento se realizo mediante LoRA con PEFT en precision BF16/FP16 (`lora_bf16`), con rango `r=8`, `alpha=16` y `dropout=0.05`. La optimizacion fue minima: `max_steps=15`, `learning_rate=0.0002` y `batch_size=2`, con una perdida final de 1.4549 (media 1.8078). El adaptador resultante se fusiono en el checkpoint base para producir un artefacto safetensors estandar servible directamente.

Los datos de entrenamiento consisten en `sft_ohgunyoung_v1.jsonl`, un conjunto de solo 10 trayectorias con formato de tool calling de dos turnos: el primer turno del usuario solicita un analisis financiero con un ticker; el asistente emite una o varias llamadas a herramientas seguidas de una observacion; el segundo turno del asistente produce un razonamiento envuelto en etiquetas think, un bloque `forecast_json` legible por maquina y un informe final en lenguaje natural. No se documenta uso de RLHF ni DPO. El entrenamiento se ejecuto en una plataforma DGX Spark GB10.

## Capacidades

- Generacion de texto conversacional en ingles y coreano, heredada de Qwen2.5-7B-Instruct.
- Tool calling estructurado con dos funciones financieras: `lookup_stock_price` y `lookup_technical_indicators`.
- Razonamiento financiero multi-salto con trayectorias de dos turnos (solicitud, llamada a herramienta, observacion y sintesis).
- Emision de un bloque `forecast_json` con la prediccion en formato maquina-legible.
- Modo de razonamiento explicito mediante etiquetas think, seguido de un informe legible.
- Integracion con vLLM mediante `--enable-auto-tool-choice` y parser `hermes`.
- Compatibilidad con el SDK de OpenAI a traves de endpoint compatible (`/v1/chat/completions`).
- No se documentan capacidades de vision, audio ni agentes multi-paso mas alla del bucle de dos turnos.

## Casos de uso

- Validacion de pipelines de entrenamiento: sirve para comprobar que el ciclo LoRA, merge, subida al Hub y servido con vLLM funciona de extremo a extremo antes de entrenar un modelo real.
- Pruebas de integracion de tool calling: permite verificar que un cliente OpenAI-compatible recibe correctamente llamadas a `lookup_stock_price` y `lookup_technical_indicators` con argumentos JSON bien formados.
- Desarrollo de agentes financieros: como referencia de estructura de prompt (etiquetas think mas `forecast_json`) para disenar el contrato de salida de un agente propio.
- Test de parsers y validadores: util para comprobar que un parser de tool calls o un validador de esquemas JSON tolera salidas de un modelo afinado de forma minima.
- Benchmark de infraestructura: permite medir latencia y throughput de vLLM con un modelo de 7.600 millones de parametros en un hardware concreto (por ejemplo, DGX Spark GB10) antes de escalar.
- Educacion y demostracion: ejemplo didactico de como se documenta un checkpoint de smoke test con sus hiperparametros, datos y limitaciones.
- Pruebas de regresion en CI: como modelo ligero y rapido de cargar, puede usarse en tests automatizados que verifiquen el contrato de la API sin coste elevado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16/FP16: aproximadamente 15,3 GB solo para pesos, mas overhead de activaciones y cache KV; se recomienda un minimo de 18-20 GB.
- En cuantizacion de 8 bits: alrededor de 8 GB de VRAM; en 4 bits, alrededor de 5 GB (estimaciones estandar para un modelo de 7.600 millones de parametros, no verificadas por el autor).
- GPU recomendadas: A100 (40/80 GB), H100, L40S o RTX 4090 (24 GB) para BF16; RTX 3090, RTX 4080 o superiores para cuantizaciones de 8 y 4 bits.
- Cabe en GPU de consumo: si, en RTX 4090 (24 GB) en BF16 y en GPUs de 8-12 GB con cuantizacion.
- Opciones de despliegue: vLLM (recomendado por el autor, con `--enable-auto-tool-choice --tool-call-parser hermes`), Transformers con `device_map="auto"`, y potencialmente llama.cpp u Ollama tras conversion a GGUF (no documentado por el autor).
- Latencia y throughput: no disponibles; el autor no publica mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gamblerinsight-1-qwen2.5-7b-qlora-final | 7.635.801.600 | 32.768 | Finanzas y tool calling (smoke test) | Apache-2.0 | Hugging Face (0 descargas) |
| Qwen/Qwen2.5-7B-Instruct | 7.615.616.512 | 32.768 | Instrucciones generales | Apache-2.0 | Hugging Face (ampliamente usado) |
| Qwen/Qwen2.5-7B | 7.615.616.512 | 32.768 | Base general | Apache-2.0 | Hugging Face |
| Mistral-7B-Instruct-v0.3 | 7.248.171.008 | 32.768 | Instrucciones generales | Apache-2.0 | Hugging Face |

El modelo aqui descrito es esencialmente Qwen2.5-7B-Instruct con un adaptador LoRA minimo, por lo que su rendimiento general debe ser practicamente identico al del base, salvo en el formato especifico de tool calling financiero para el que fue afinado. No se dispone de datos de benchmarks propios que permitan una comparacion cuantitativa.

## Limitaciones y advertencias

- Entrenado solo 15 pasos sobre 10 trayectorias: las salidas pueden ser incompletas, inconsistentes o alucinadas.
- No apto para produccion ni para decisiones de trading, gestion de carteras o asesoramiento financiero regulado.
- Las observaciones de herramientas en el entrenamiento son snapshots y pueden estar desactualizadas en el momento de la inferencia.
- Riesgo elevado de alucinacion en cifras financieras y en la interpretacion de indicadores tecnicos.
- Sesgos heredados del modelo base Qwen2.5-7B-Instruct y de los datos de entrenamiento originales.
- Soporte limitado a ingles y coreano; el castellano no esta declarado.
- El bucle de agente esta disenado para dos turnos; no se garantiza un razonamiento multi-paso mas largo.
- Licencia Apache-2.0 permite uso comercial, pero el autor desaconseja explicitamente su uso en produccion.
- El modelo no constituye asesoramiento financiero; cualquier salida debe contrastarse con un profesional licenciado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tayaee/gamblerinsight-1-qwen2.5-7b-qlora-final
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
- Repositorio de Qwen2.5: https://github.com/QwenLM/Qwen2.5
- vLLM (servido y tool calling): https://github.com/vllm-project/vllm
- PEFT (LoRA): https://github.com/huggingface/peft
- Transformers: https://github.com/huggingface/transformers

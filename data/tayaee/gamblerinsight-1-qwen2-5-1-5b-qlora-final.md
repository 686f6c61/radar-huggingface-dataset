# tayaee/gamblerinsight-1-qwen2.5-1.5b-qlora-final

## Resumen

GamblerInsight Smoke (`gamblerinsight-1-qwen2.5-1.5b-qlora-final`) es un checkpoint de prueba de humo (smoke test) desarrollado por el usuario tayaee, afinado a partir de `Qwen/Qwen2.5-1.5B-Instruct` mediante LoRA en precision BF16/FP16 con PEFT. Su proposito declarado no es el uso en produccion, sino validar de extremo a extremo un pipeline de entrenamiento, fusion de adaptadores en un checkpoint safetensors estandar y despliegue en Hugging Face Hub para servicio con vLLM. El modelo esta orientado al razonamiento financiero multi-salto y al uso de herramientas (tool calling) sobre dos funciones de FinTools: consulta de precios OHLCV y consulta de indicadores tecnicos.

El modelo conserva la arquitectura transformer decoder-only de Qwen2.5-1.5B, con 1.777.088.000 parametros totales y una ventana de contexto que hereda del modelo base (32.768 tokens en Qwen2.5-1.5B-Instruct, aunque el autor no la explicita en la model card). Se distribuye bajo licencia Apache-2.0 y soporta ingles y coreano. Su relevancia es limitada: se trata de un artefacto de validacion de ingenieria con 324 descargas y ningun "like", entrenado durante solo 15 pasos sobre 10 trayectorias, por lo que sus salidas deben tratarse como demostrativas y no fidedignas.

La publicacion es util para quienes quieran reproducir el formato de trayectorias de dos turnos con tool calling, bloques de pronostico en JSON y razonamiento envuelto en etiquetas think, o para evaluar la integracion con vLLM usando el parser `hermes`. No obstante, el propio autor advierte que no debe emplearse para decisiones de trading, gestion de carteras ni asesoramiento financiero regulado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2), afinado con LoRA (PEFT) |
| Parametros totales | 1.777.088.000 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la model card (heredada del base Qwen2.5-1.5B-Instruct) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; el autor no documenta variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | en, ko |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen2.5-1.5B-Instruct`, un transformer decoder-only denso de la familia Qwen2.5, y se afina mediante LoRA en BF16/FP16 con PEFT, con hiperparametros `r=8`, `alpha=16`, `dropout=0.05`, `learning_rate=0.0002`, `batch_size=2` y `max_steps=15`. El entrenamiento se ejecuto en la plataforma DGX Spark GB10 y el adaptador se fusiono posteriormente en un checkpoint safetensors estandar. La perdida final registrada es 1.7991, con una media de 2.0899.

Los datos de entrenamiento consisten en un unico fichero `sft_ohgunyoung_v1.jsonl` con 10 trayectorias de tool calling de dos turnos: en el primer turno el usuario solicita un analisis financiero con un ticker; el asistente emite una o mas llamadas a `lookup_stock_price` y/o `lookup_technical_indicators`, seguidas de una observacion de herramienta; en el segundo turno el asistente produce razonamiento envuelto en etiquetas think, un bloque `forecast_json` legible por maquina y un informe final legible por humanos. No se documenta uso de RLHF ni DPO, ni innovaciones tecnicas adicionales mas alla del formato de trayectoria y la integracion con el parser `hermes` de vLLM.

## Capacidades

- Generacion de texto conversacional en ingles y coreano, heredada del modelo base.
- Razonamiento financiero multi-salto orientado a analisis de tickers.
- Tool calling sobre dos funciones: `lookup_stock_price` (OHLCV) y `lookup_technical_indicators` (RSI, MACD, BBANDS, SMA, EMA, ATR, OBV, MFI, divergencia y `priced_in_score`).
- Emision de llamadas a herramienta en formato JSON compatible con la API de OpenAI (`id`, `type`, `function.name`, `function.arguments`).
- Razonamiento estructurado con etiquetas think y bloque de pronostico `forecast_json` legible por maquina.
- Soporte de trayectorias de dos turnos con observaciones de herramienta intermedias.
- Integracion con vLLM mediante `--enable-auto-tool-choice` y `--tool-call-parser hermes`.
- Capacidades generales de Qwen2.5-1.5B-Instruct (generacion, codigo basico, matematicas elementales) potencialmente degradadas por el ajuste minimo.

## Casos de uso

- Validacion de pipelines de tool calling: sirve para comprobar de extremo a extremo que un servidor vLLM con parser `hermes` recibe, parsea y ejecuta llamadas a funciones financieras antes de invertir en un modelo mayor.
- Pruebas de integracion con SDK compatible con OpenAI: permite verificar clientes que usan `tools` y `tool_choice="auto"` contra un endpoint local sin coste de inferencia elevado.
- Desarrollo de esquemas de salida estructurada: el bloque `forecast_json` y las etiquetas think permiten probar parsers de razonamiento y extraccion de pronosticos en pipelines de datos.
- Banco de pruebas de razonamiento financiero multi-salto: util para comparar formatos de trayectoria (llamada, observacion, razonamiento, informe) antes de reentrenar con datos reales.
- Demostracion de fusion de adaptadores LoRA: el checkpoint sirve como referencia de como fusionar un adaptador PEFT en safetensors y publicarlo en el Hub.
- Evaluacion de latencia en hardware consumer: con 1.777 millones de parametros cabe en GPUs de gama media y permite medir throughput de vLLM en entornos de desarrollo.
- Pruebas de regresion de agentes: util para verificar que un orquestador de agentes maneja correctamente respuestas con multiples llamadas a herramienta y observaciones intermedias.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16/FP16: aproximadamente 3,6 GB solo para pesos, mas cache KV y overhead; en la practica unos 5-6 GB.
- VRAM estimada en cuantizacion de 8 bits: alrededor de 2 GB para pesos; en 4 bits, en torno a 1 GB (aunque el autor no publica variantes cuantizadas).
- GPU recomendadas para servicio: NVIDIA A100, H100 o L40S para produccion; tambien funciona en RTX 4090, RTX 3090 y tarjetas con 8 GB o mas.
- Cabe en GPU consumer: si, en RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4080 y RTX 4090, entre otras.
- Opciones de despliegue: vLLM (recomendado por el autor con `--enable-auto-tool-choice --tool-call-parser hermes`), Transformers con `device_map="auto"`, y TGI por compatibilidad de tags; llama.cpp u Ollama requeririan conversion a GGUF no publicada.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tool calling | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gamblerinsight-1-qwen2.5-1.5b-qlora-final | 1,777 M | no disponible (heredado del base) | Si (FinTools, parser hermes) | Apache-2.0 | Hugging Face |
| Qwen/Qwen2.5-1.5B-Instruct | 1,54 B | 32.768 tokens (segun model card del base) | Si (generico) | Apache-2.0 | Hugging Face |
| Qwen/Qwen2.5-3B-Instruct | 3,09 B | 32.768 tokens (segun model card del base) | Si (generico) | Apache-2.0 (Qwen license en algunas variantes) | Hugging Face |
| meta-llama/Llama-3.2-1B-Instruct | 1,24 B | 128.000 tokens | Si (generico) | Llama 3.2 Community License | Hugging Face |

La comparativa se limita a modelos de tamano similar; no se dispone de benchmarks del modelo evaluado para comparar rendimiento numerico.

## Limitaciones y advertencias

- Entrenado solo 15 pasos sobre 10 trayectorias: las salidas pueden ser incompletas, inconsistentes o alucinadas.
- No apto para produccion ni para decisiones de trading, gestion de carteras o asesoramiento financiero regulado.
- Las observaciones de herramientas en entrenamiento son instantaneas y pueden estar obsoletas en inferencia.
- Sesgos conocidos: no documentados por el autor; hereda los sesgos del modelo base Qwen2.5-1.5B-Instruct.
- Riesgo de alucinacion elevado en cifras financieras, tickers y pronosticos.
- Cobertura limitada de idiomas: solo ingles y coreano declarados; el castellano no esta soportado oficialmente.
- Licencia Apache-2.0 permite uso comercial, pero el autor desaconseja explicitamente el uso en produccion financiera.
- El bloque `forecast_json` no debe interpretarse como recomendacion de compra, venta o mantenimiento de valores.
- No se publican variantes cuantizadas ni benchmarks, lo que dificulta evaluar su calidad relativa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tayaee/gamblerinsight-1-qwen2.5-1.5b-qlora-final
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Documentacion de vLLM sobre tool calling: https://docs.vllm.ai/en/latest/features/tool_calling.html
- Documentacion de PEFT: https://huggingface.co/docs/peft/index
- Documentacion de Transformers: https://huggingface.co/docs/transformers/index

# tayaee/gamblerinsight-1-qwen2.5-7b-qlora-final

## Resumen

GamblerInsight Smoke (`gamblerinsight-1-qwen2.5-7b-qlora-final`) es un checkpoint de prueba de humo (smoke test) desarrollado por el usuario tayaee, afinado a partir de `Qwen/Qwen2.5-7B-Instruct`. Su proposito no es el uso en produccion, sino validar de extremo a extremo un pipeline de entrenamiento y despliegue: generacion de trayectorias de tool calling a dos turnos, fusion del adaptador LoRA en un checkpoint safetensors estandar y publicacion en Hugging Face Hub para servirlo con vLLM. El modelo esta orientado a razonamiento financiero multi-salto y a la invocacion de herramientas financieras predefinidas.

La relevancia de esta ficha es acotada: se trata de un artefacto de ingenieria con 15 pasos de entrenamiento sobre 10 trayectorias, no de un modelo listo para produccion. Resulta util como referencia para quienes disenen pipelines de QLoRA/LoRA sobre Qwen2.5 y quieran ver el formato de trayectorias de tool calling con bloques estructurados de pronostico.

Arquitectonicamente hereda el transformer decoder-only de Qwen2.5-7B-Instruct, con 7.615.616.512 parametros totales y licencia Apache-2.0. Los idiomas declarados son ingles y coreano, y el pipeline es text-generation con soporte de tool calling mediante parser Hermes en vLLM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen2.5-7B-Instruct) |
| Parametros totales | 7.615.616.512 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del modelo base Qwen2.5-7B-Instruct) |
| Tipos de cuantizacion | no disponible (el repo publica safetensors en BF16/FP16; no se documentan GGUF ni AWQ) |
| Idiomas soportados | en, ko |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-7B-Instruct, un transformer decoder-only denso de 7.6 mil millones de parametros. Sobre el se aplico un ajuste fino con LoRA en BF16/FP16 mediante PEFT (variante `lora_bf16`), con hiperparametros `r=8`, `alpha=16`, `dropout=0.05`, `learning_rate=0.0002`, `batch_size=2` y `max_steps=15`. El entrenamiento se realizo en una plataforma DGX Spark GB10 y el adaptador se fusiono posteriormente en un checkpoint safetensors estandar para su servicio con vLLM. La perdida final registrada fue de 1.4549 (media 1.8078).

Los datos de entrenamiento consisten en un unico fichero, `sft_ohgunyoung_v1.jsonl`, con 10 trayectorias de tool calling a dos turnos. El formato es: peticion del usuario con un ticker, respuesta del asistente con una o varias llamadas a herramientas (`lookup_stock_price`, `lookup_technical_indicators`) seguidas de la observacion de la herramienta, y un segundo turno del asistente con razonamiento envuelto en etiquetas think, un bloque de pronostico legible por maquina en etiquetas forecast_json y un informe final en lenguaje natural. No se documenta RLHF ni DPO; el ajuste es puramente supervisado y de muy corta duracion.

## Capacidades

- Generacion de texto conversacional en ingles y coreano, heredada del modelo base.
- Tool calling con dos funciones financieras: `lookup_stock_price` (OHLCV de un ticker) y `lookup_technical_indicators` (RSI, MACD, BBANDS, SMA, EMA, ATR, OBV, MFI, divergence, priced_in_score).
- Razonamiento multi-salto a dos turnos: llamada a herramienta, observacion y sintesis final.
- Emision de bloques estructurados: etiquetas think para razonamiento y etiquetas forecast_json para pronostico legible por maquina.
- Integracion con vLLM mediante `--enable-auto-tool-choice` y `--tool-call-parser hermes`.
- Compatibilidad con el SDK de OpenAI a traves de endpoint `/v1` compatible.
- No se documentan capacidades de vision, audio ni modo thinking extendido mas alla de las etiquetas think del formato de entrenamiento.

## Casos de uso

- Validacion de pipelines de fine-tuning: sirve como artefacto de referencia para comprobar que un flujo QLoRA/LoRA, fusion de adaptador y publicacion en Hub funciona de extremo a extremo antes de escalar a un entrenamiento real.
- Pruebas de integracion de tool calling en vLLM: permite verificar la configuracion del parser Hermes y el auto tool choice con funciones financieras simuladas.
- Desarrollo de agentes financieros de prototipo: util para disenar el contrato de herramientas (esquema JSON de `lookup_stock_price` y `lookup_technical_indicators`) antes de conectar datos reales.
- Pruebas de formato estructurado: valida la generacion de bloques think y forecast_json para pipelines que necesiten extraer pronosticos parseables.
- Banco de pruebas de evaluacion de agentes: sirve para comprobar harness de evaluacion de trayectorias multi-turno con observaciones de herramientas.
- Demostraciones tecnicas internas: adecuado para ensenar el flujo de razonamiento con herramientas en un entorno controlado, nunca para asesoramiento financiero real.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16/FP16: en torno a 15-16 GB solo para pesos, mas overhead de KV cache y activaciones; se recomienda al menos 24 GB para contexto moderado.
- VRAM estimada en cuantizacion de 8 bits: aproximadamente 8-9 GB de pesos; en 4 bits, en torno a 4-5 GB, aunque no se publican artefactos GGUF ni AWQ en el repo.
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 4090 para servicio con vLLM; el modelo base Qwen2.5-7B es manejable en GPUs de consumo de 24 GB en precision reducida.
- Cabe en GPU de consumo: si, en tarjetas con 24 GB o mas (RTX 3090, RTX 4090) usando cuantizacion o precision reducida; en 16 GB requiere cuantizacion agresiva.
- Opciones de despliegue: vLLM (documentado por el autor con `--enable-auto-tool-choice` y `--tool-call-parser hermes`), Transformers local con `device_map="auto"`, y servidores compatibles con OpenAI. No se documenta llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| gamblerinsight-1-qwen2.5-7b-qlora-final | 7.615.616.512 | no disponible | en, ko | Apache-2.0 | Fine-tune de 15 pasos sobre 10 trayectorias; smoke test |
| Qwen/Qwen2.5-7B-Instruct | ~7.6 B | 32.768 tokens (segun model card del base) | multilingue | Apache-2.0 | Modelo base; tool calling y contexto largo documentados |
| Qwen2.5-7B (base) | ~7.6 B | 32.768 tokens (segun model card del base) | multilingue | Apache-2.0 | Version pre-entrenada sin instrucciones |

La comparativa se limita al modelo base porque no se dispone de datos de benchmarks del fine-tune que permitan contrastarlo con otros modelos financieros de tamano similar.

## Limitaciones y advertencias

- Entrenado unicamente durante 15 pasos sobre 10 trayectorias: las salidas pueden ser incompletas, inconsistentes o alucinadas con alta probabilidad.
- No apto para produccion ni para decisiones de trading, gestion de carteras o asesoramiento financiero regulado; el propio autor lo declara fuera de alcance.
- Las observaciones de herramientas usadas en entrenamiento son instantaneas y pueden estar desactualizadas en inferencia.
- Riesgo elevado de alucinacion en cifras financieras, indicadores y pronosticos.
- Sesgos conocidos: no documentados por el autor; hereda los del modelo base Qwen2.5-7B-Instruct.
- Cobertura linguistica limitada a ingles y coreano; el castellano no esta declarado.
- No se documentan artefactos cuantizados (GGUF, AWQ, GPTQ) en el repositorio.
- El modelo no constituye asesoramiento financiero y su salida no debe interpretarse como recomendacion de compra, venta o mantenimiento de valores.

## Enlaces

- Hugging Face: https://huggingface.co/tayaee/gamblerinsight-1-qwen2.5-7b-qlora-final
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
- No se han encontrado papers, blogs, repositorios adicionales ni demos en la informacion proporcionada.

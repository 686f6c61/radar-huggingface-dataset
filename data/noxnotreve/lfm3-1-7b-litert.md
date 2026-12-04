# NoxNotreve/LFM3-1.7B-LiteRT

## Resumen

LFM3-1.7B-LiteRT es una conversion del modelo de texto LiquidAI/LFM3-1.7B al formato LiteRT-LM, realizada por el usuario NoxNotreve con las herramientas litert-torch (commit f61d0b7) y litert-lm-builder 0.18.1. El objetivo es ejecutar un modelo de 1.730 millones de parametros directamente en dispositivos moviles y de borde (edge), sin necesidad de servidores ni aceleradores dedicados, empaquetando los pesos en archivos `.litertlm` optimizados para GPU y CPU de telefonos.

El modelo base, desarrollado por Liquid AI, es un transformer hibrido de 24 capas que combina 13 convoluciones cortas con compuerta, 5 capas de atencion de ventana deslizante y 6 capas de atencion global. Cuenta con un vocabulario de 128.000 tokens, soporta 16 idiomas y, por defecto, genera un bloque de razonamiento (etiquetas think) antes de responder. Esta pensado para agentes locales y aplicaciones especializadas, no para programacion agentica ni razonamiento multi-paso complejo.

La relevancia de esta version radica en su empaquetado para movil: los cuatro archivos `.litertlm` ocupan entre 1,44 GB y 1,80 GB, incluyen firmas de prefill desde 1 hasta 1.024 tokens y permiten elegir entre cuantizacion mixta int4 (mas rapida en GPU) o int8 (mas fiel al modelo original). En una GPU Galaxy S26 el archivo mixto int4 alcanza 32,42 tokens/s tras un prefill de 1.024 tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido: 24 capas (13 convoluciones cortas con compuerta, 5 atencion de ventana deslizante, 6 atencion global) |
| Parametros totales | 1,73 mil millones |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | KV cache de 2.048 o 4.096 tokens segun archivo; vocabulario de 128.000 tokens |
| Tipos de cuantizacion | Mixta int4 (MLP gate/up en int4 blockwise de 32 pesos, resto int8 por canal) e int8 por canal |
| Idiomas soportados | 16: en, ar, zh, fr, de, it, ja, ko, pt, es, vi, th, id, hi, ru, pl |
| Licencia | lfm1.0 (other) |
| Formato de pesos | `.litertlm` (LiteRT-LM, basado en TFLite) |

## Arquitectura y entrenamiento

El modelo base LFM3-1.7B emplea una arquitectura hibrida que alterna convoluciones cortas con compuerta (13 capas) con atencion de ventana deslizante (5 capas) y atencion global (6 capas). Esta combinacion reduce el coste computacional del mecanismo de atencion clasico manteniendo capacidad de modelado de contexto. El vocabulario de 128.000 tokens y la cobertura de 16 idiomas indican un entrenamiento multilingue amplio. No se dispone de informacion sobre el numero exacto de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en la informacion proporcionada.

La conversion a LiteRT-LM preserva el `tokenizer.json` del repositorio original byte a byte, la plantilla de chat, un canal de pensamiento (etiquetas think) y un sampler con top-k 50 a temperatura 0.1 (configuracion General de la model card original, sin su penalizacion de repeticion). Cada archivo incluye firmas de prefill de 1.024, 256, 64, 16, 4 y 1 tokens. Ningun archivo declara tipo de activacion, por lo que en GPU LiteRT-LM los ejecuta con activaciones fp16. La cuantizacion mixta int4 aplica bloques de 32 pesos en las proyecciones gate y up del MLP, mientras que atencion, convoluciones cortas, proyeccion down del MLP y la tabla compartida de embedding/salida quedan en int8 por canal.

## Capacidades

- Generacion de texto conversacional multi-turno en 16 idiomas.
- Modo de razonamiento con etiquetas think: por defecto piensa antes de responder; se puede desactivar con `--thinking false` o `ThinkingConfig(enable_thinking=False)`.
- Soporte de tool calling / function calling: el modelo escribe las llamadas en formato XML y la aplicacion las interpreta y devuelve el resultado como mensaje `tool`.
- Capacidad de agentes locales y aplicaciones especializadas, segun la model card del modelo base.
- Razonamiento basico y respuesta a preguntas; la model card original no lo recomienda para programacion agentica ni razonamiento multi-paso complejo.
- Ejecucion on-device en GPU y CPU de telefonos (Galaxy S26, Pixel 8a) y en GPU de Mac (ruta Metal del runtime LiteRT).
- No se mencionan capacidades de vision, audio ni otras modalidades en la informacion disponible.

## Casos de uso

- Asistentes conversacionales on-device: el modelo puede gestionar dialogos multi-turno directamente en el telefono con una KV cache de 2.048 o 4.096 tokens, sin enviar datos a la nube, lo que resulta adecuado para aplicaciones de privacidad sensible.
- Agentes locales con tool calling: integrado en una app movil, el modelo emite llamadas XML a funciones (por ejemplo, consultar el tiempo o el calendario) que la aplicacion ejecuta y devuelve como mensajes `tool`, habilitando automatizaciones sin conexion.
- Traduccion y asistencia multilingue: con 16 idiomas soportados (incluido el espanol), sirve para funciones de traduccion rapida o reescritura de texto en aplicaciones de productividad movil.
- Respuesta a preguntas con razonamiento visible: el canal de pensamiento permite mostrar al usuario el razonamiento intermedio antes de la respuesta, util en aplicaciones educativas o de soporte tecnico guiado.
- Procesamiento de texto en el borde para IoT y wearables: el archivo mixto int4 de 1,44 GB cabe en dispositivos con recursos limitados y decodifica a mas de 30 tokens/s en GPU movil de gama alta.
- Prototipado rapido de funciones de IA en apps Android: la CLI de LiteRT-LM y la API de Python permiten probar el modelo con `--backend gpu` o `--backend cpu` antes de integrarlo en produccion.
- Filtrado y clasificacion de texto local: tareas de resumen corto o clasificacion de mensajes en el dispositivo, aprovechando la baja latencia y la ausencia de coste de servidor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Los datos de rendimiento medidos por el autor de la conversion son los siguientes:

| Metrica | Valor |
|---|---|
| Decodificacion en GPU Galaxy S26 (mixta int4, cache 2.048, prefill 1.024) | 32,42 tokens/s (media de dos ejecuciones, 2026-10-29) |
| Decodificacion en GPU Galaxy S26 (int8, cache 2.048) | 28,86 tokens/s |
| Decodificacion en GPU Pixel 8a (mixta int4, cache 4.096) | 15,13 tokens/s |
| Decodificacion en GPU Pixel 8a (mixta int4, cache 2.048) | 12,77 tokens/s |
| Decodificacion en CPU Galaxy S26 (mixta int4) | 35,53 tokens/s |
| Decodificacion en CPU Galaxy S26 (int8, cache 2.048) | 31,06 tokens/s |
| Coincidencia de token top con el modelo fuente en fp32 (GPU Mac, int8) | 95,7 % de 2.682 posiciones |
| Coincidencia de token top con el modelo fuente en fp32 (GPU Mac, mixta int4) | 79,9 % de 2.682 posiciones |
| Coincidencia de token top en CPU Mac (int8) | 88,7 % |
| Coincidencia de token top en CPU Mac (mixta int4) | 77,9 % |

## Requisitos de hardware

- VRAM/RAM: los archivos ocupan 1,44 GB (mixta int4) y 1,80 GB (int8); el consumo en ejecucion anade la KV cache de 2.048 o 4.096 tokens y las activaciones fp16 en GPU.
- GPU recomendadas: GPU integradas de moviles de gama alta (Galaxy S26, Pixel 8a) y GPU de Mac mediante la ruta Metal del runtime LiteRT. No se mencionan requisitos para A100, H100 ni RTX 4090, ya que el objetivo es el despliegue en el borde.
- Cabe en consumer GPU: si, en el sentido de que cabe en cualquier dispositivo con al menos 2 GB de memoria libre; no esta pensado para GPU de escritorio dedicadas.
- Opciones de despliegue: CLI `litert-lm` 0.18.1 (`uvx --from litert-lm==0.18.1 litert-lm run ... --backend gpu|cpu`), API de Python `litert_lm` 0.18.1 y descarga via `huggingface_hub`. No se mencionan vLLM, llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput: 32,42 tokens/s en GPU Galaxy S26 y 35,53 tokens/s en CPU Galaxy S26 con mixta int4; 15,13 tokens/s en GPU Pixel 8a con cache de 4.096. Para pensamiento largo se recomienda el archivo de 4.096 tokens de cache.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LFM3-1.7B-LiteRT (esta ficha) | 1,73 B | KV cache 2.048 / 4.096 | `.litertlm` | lfm1.0 | Hugging Face (8 descargas) |
| LiquidAI/LFM3-1.7B (base) | 1,73 B | No disponible | safetensors y otros | lfm1.0 | Hugging Face |
| LiquidAI/LFM3-1.7B-GGUF | 1,73 B | No disponible | GGUF | lfm1.0 | Hugging Face |
| LiquidAI/LFM3-1.7B-MLX-4bit | 1,73 B | No disponible | MLX | lfm1.0 | Hugging Face |
| LiquidAI/LFM3-1.7B-ONNX | 1,73 B | No disponible | ONNX | lfm1.0 | Hugging Face |

No se dispone de datos de benchmarks comparativos con modelos de otros fabricantes en la informacion proporcionada.

## Limitaciones y advertencias

- La model card del modelo base no recomienda su uso para programacion agentica ni razonamiento multi-paso complejo.
- La cuantizacion mixta int4 reduce la fidelidad al modelo original: solo el 79,9 % de coincidencia de token top en GPU Mac frente al 95,7 % del int8; en CPU la coincidencia baja al 77,9 %.
- Los archivos int8 en CPU mostraron peor calidad en las pruebas del autor (fallaron la rima en las preguntas de control) y menor coincidencia con el modelo fuente que en GPU.
- La ventana de contexto efectiva esta limitada por la KV cache del archivo elegido (2.048 o 4.096 tokens), muy inferior a los 128.000 tokens del vocabulario o a contextos de modelos de servidor.
- Riesgo de alucinacion inherente a modelos de este tamano; no se documentan evaluaciones de sesgo en la informacion disponible.
- La licencia lfm1.0 es de tipo "other": es necesario revisar el archivo LICENSE del repositorio antes de un uso comercial.
- El modelo es una conversion de terceros (NoxNotreve), no oficial de Liquid AI; la estabilidad y el soporte dependen del autor de la conversion.
- Requiere LiteRT-LM 0.18.1 y un Engine por conversacion, segun las limitaciones indicadas en la model card.
- Solo se documentan capacidades de texto; no hay soporte de vision ni audio.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/NoxNotreve/LFM3-1.7B-LiteRT
- Modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B
- Licencia: https://huggingface.co/litert-community/LFM3-1.7B-LiteRT/blob/main/LICENSE
- GGUF: https://huggingface.co/LiquidAI/LFM3-1.7B-GGUF
- MLX 4-bit: https://huggingface.co/LiquidAI/LFM3-1.7B-MLX-4bit
- ONNX: https://huggingface.co/LiquidAI/LFM3-1.7B-ONNX
- FP8: https://huggingface.co/LiquidAI/LFM3-1.7B-FP8
- NVFP4: https://huggingface.co/LiquidAI/LFM3-1.7B-NVFP4

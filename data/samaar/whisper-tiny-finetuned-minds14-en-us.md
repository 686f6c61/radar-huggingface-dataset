# samaar/whisper-tiny-finetuned-minds14-en-us

## Resumen

`samaar/whisper-tiny-finetuned-minds14-en-us` es un ajuste fino de `openai/whisper-tiny`, el modelo de reconocimiento automatico del habla (ASR) de OpenAI, especializado en el subconjunto en ingles estadounidense del dataset `PolyAI/minds14` (grabaciones de consultas bancarias reales en dominio "minds"). Lo publica el usuario `samaar` en Hugging Face bajo licencia Apache 2.0 y con el formato estandar de `transformers`.

El modelo resuelve la transcripcion de audio en ingles en un dominio muy acotado (interacciones telefonicas con servicios financieros), donde un Whisper tiny generico suele degradarse por vocabulario especifico, ruido de canal telefonico y acentos. Con 37,76 millones de parametros y un peso de repositorio de 0,2 GB, es un modelo extremadamente ligero pensado para prototipado, experimentacion academica o despliegue en entornos con recursos muy limitados.

Su relevancia es principalmente practica y de bajo coste: demuestra el flujo completo de fine-tuning con `Trainer` sobre Whisper tiny y ofrece un punto de partida reproducible (hiperparametros y curva de entrenamiento publicados) para tareas ASR de dominio especifico. No es un modelo de proposito general ni compite con Whisper large en calidad de transcripcion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper (transformer encoder-decoder, seq2seq de speech a texto) |
| Parametros totales | 37.760.640 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio de 30 s propia de Whisper; no se explicita en la model card) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan cuantizaciones del autor) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

La arquitectura es la de Whisper tiny: un transformer encoder-decoder con encoder de audio que procesa espectrogramas Mel y decoder autoregresivo que genera tokens de texto, con tokens especiales de idioma y tarea. El modelo base `openai/whisper-tiny` se entreno originalmente con datos masivos de audio etiquetado multilingue; este ajuste parte de esos pesos y los especializa en el subconjunto en ingles de `PolyAI/minds14`.

El entrenamiento se realizo con el `Trainer` de `transformers` (tag `generated_from_trainer`) durante 500 pasos, con `learning_rate` 1e-05, `train_batch_size` y `eval_batch_size` de 16, semilla 42, optimizador AdamW fused (betas 0.9/0.999, epsilon 1e-08), scheduler `constant_with_warmup` con 50 pasos de calentamiento y precision mixta nativa (AMP). La model card no documenta composicion del dataset, numero de tokens de audio, ni si hubo RLHF/DPO (no aplica en un ajuste ASR supervisado). Tampoco se describen innovaciones tecnicas adicionales (decodificacion especulativa, atencion lineal, etc.).

## Capacidades

- Reconocimiento automatico del habla en ingles (transcripcion de audio a texto).
- Especializacion en audio de dominio bancario/telefonico del dataset `PolyAI/minds14` (subconjunto en-US).
- Inferencia con el pipeline `automatic-speech-recognition` de `transformers`.
- Compatible con endpoints de Hugging Face (tag `endpoints_compatible`).
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso, vision, audio de entrada adicional ni modo thinking.
- Capacidades multilingues: no (solo ingles).

## Casos de uso

- Prototipado de transcripcion de llamadas bancarias: el modelo puede transcribir grabaciones de atencion al cliente en ingles estadounidense del dominio `minds14`, aprovechando el ajuste especifico sobre vocabulario financiero y ruido telefonico.
- Investigacion academica y reproduccion de experimentos: sirve como linea base reproducible (hiperparametros y curva de entrenamiento publicados) para comparar tecnicas de fine-tuning ASR sobre Whisper tiny.
- Clasificacion o enrutado de llamadas en un pipeline: la transcripcion generada puede alimentar un clasificador de intenciones (por ejemplo, consultas de saldo, transferencias, tarjetas) en un sistema de atencion automatizada.
- Extraccion de informacion de audio de bajo coste: en entornos con CPU o GPU muy limitadas, el modelo permite obtener texto de grabaciones cortas para indexacion o busqueda.
- Pruebas de concepto en dispositivos edge: con 37,76 millones de parametros y 0,2 GB de pesos, es viable ejecutarlo en portatiles o dispositivos con poca memoria para demos de ASR en ingles.
- Generacion de subtitulos o notas para audio interno de dominio financiero: util en grabaciones de formacion o soporte donde el vocabulario es acotado y el ingles es la lengua principal.
- Evaluacion de calidad de datos ASR: puede usarse como referencia para medir el impacto de tecnicas de aumento de datos o normalizacion en un corpus especifico.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados, `verified: false`):

| Tarea | Dataset | Metrica | Valor |
|---|---|---|---|
| Automatic Speech Recognition | PolyAI/minds14 | WER | 0,2904 (29,04 %) |

Datos adicionales de la evaluacion reportados por el autor:

| Metrica | Valor |
|---|---|
| Loss (evaluacion) | 0,6860 |
| WER Ortho | 0,2844 |
| Model Preparation Time | 0,0062 |

Evolucion del entrenamiento (segun la model card):

| Training Loss | Epoch | Step | Validation Loss | WER Ortho | WER |
|---|---|---|---|---|---|
| 0,2616 | 3,5714 | 100 | 0,5066 | 0,3017 | 0,3070 |
| 0,0274 | 7,1429 | 200 | 0,5946 | 0,3023 | 0,3052 |
| 0,0020 | 10,7143 | 300 | 0,6351 | 0,3029 | 0,3081 |
| 0,0009 | 14,2857 | 400 | 0,6672 | 0,2887 | 0,2946 |
| 0,0006 | 17,8571 | 500 | 0,6860 | 0,2844 | 0,2904 |

No se han publicado en la informacion disponible resultados de benchmarks frente a otros modelos (MMLU, HumanEval, GSM8K u otros no aplican a una tarea ASR).

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; con 37,76 millones de parametros en safetensors el modelo ocupa del orden de decenas de MB en fp32/fp16, por lo que cabe holgadamente en cualquier GPU consumer (menos de 1 GB de VRAM en la practica; no se documenta una cifra oficial).
- GPU recomendadas: cualquier GPU consumer moderna (por ejemplo, RTX 3060, RTX 4090) o incluso CPU para audio corto; no requiere A100 ni H100.
- Cabe en GPU consumer: si, en practicamente todas, y tambien en CPU.
- Opciones de despliegue: `transformers` (pipeline `automatic-speech-recognition`), endpoints de Hugging Face (tag `endpoints_compatible`); no se documentan conversiones a GGUF ni despliegues con vLLM, TGI, llama.cpp u Ollama.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de datos de rendimiento de modelos comparables en la informacion proporcionada. A modo estructural, los modelos de la misma familia y categoria serian:

| Modelo | Parametros | Contexto | WER en minds14 en-US | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| samaar/whisper-tiny-finetuned-minds14-en-us | 37,76 M | no disponible | 0,2904 (autor, no verificado) | apache-2.0 | Hugging Face |
| openai/whisper-tiny (base) | 37,76 M | no disponible | no disponible | apache-2.0 | Hugging Face |
| openai/whisper-small | no disponible en la informacion | no disponible | no disponible | apache-2.0 | Hugging Face |
| openai/whisper-base | no disponible en la informacion | no disponible | no disponible | apache-2.0 | Hugging Face |

No se han encontrado en la informacion disponible resultados comparativos publicados entre estos modelos sobre el subconjunto en-US de `PolyAI/minds14`.

## Limitaciones y advertencias

- Dominio muy restringido: el ajuste se hizo sobre `PolyAI/minds14` en ingles estadounidense; el rendimiento fuera de ese dominio (otras lenguas, otros acentos, audio no telefonico) no esta documentado y previsiblemente sera peor.
- Solo ingles: no soporta otros idiomas.
- WER elevado: 29,04 % en el conjunto de evaluacion declarado por el autor (no verificado), lo que limita su uso en produccion sin revision humana.
- La model card indica explicitamente "More information needed" en descripcion, usos previstos, limitaciones y datos de entrenamiento; la documentacion es insuficiente para evaluar sesgos o robustez.
- Riesgo de alucinacion en ASR: como todo Whisper, puede generar transcripciones plausibles pero incorrectas en audio ruidoso o silencioso; no se documenta mitigacion.
- Overfitting aparente: la training loss cae hasta 0,0006 mientras la validation loss sube de 0,5066 a 0,6860 entre los pasos 100 y 500, aunque el WER mejora ligeramente; conviene validar en datos propios.
- Licencia Apache 2.0: permite uso comercial con atribucion y sin garantias; no se documentan restricciones adicionales del autor.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, sin evidencia de uso o validacion por terceros.
- No se documentan cuantizaciones ni formatos alternativos (GGUF, ONNX) para despliegue fuera de `transformers`.

## Enlaces

- Hugging Face: https://huggingface.co/samaar/whisper-tiny-finetuned-minds14-en-us
- Modelo base: https://huggingface.co/openai/whisper-tiny
- Dataset: https://huggingface.co/datasets/PolyAI/minds14
- Repositorio de Whisper (OpenAI): https://github.com/openai/whisper

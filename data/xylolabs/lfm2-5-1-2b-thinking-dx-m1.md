# Xylolabs/LFM2.5-1.2B-Thinking-DX-M1

## Resumen

LFM2.5-1.2B-Thinking-DX-M1 es un paquete de cuantizacion INT8 en formato DXNN v9 del modelo LiquidAI/LFM2.5-1.2B-Thinking, preparado por Xylolabs para ejecutarse sobre aceleradores NPU DEEPX DX-M1 mediante el runtime dx-open-runtime. No es un modelo nuevo: reproduce el comportamiento del checkpoint original de LiquidAI (revision `fa4681e33c27`) adaptado a un backend de inferencia neuronal de bajo consumo.

El paquete ocupa 3,0 GB en el repositorio y esta pensado para despliegue en el borde (edge NPU), con un consumo de memoria NPU medido de 1,10 GiB en contexto 512. Incluye grafos de prompt y decodificacion, tokenizador y metadatos de compilacion, y se usa a traves de la libreria `dxrt` y de la herramienta de linea de comandos `dx_open_llm`.

Su relevancia práctica es que permite ejecutar un modelo de razonamiento de ~1,2B parametros en hardware NPU DEEPX con latencias del orden de cientos de milisegundos al primer token y ~27 tok/s en decodificacion, sin GPU dedicada. La licencia heredada es la lfm1.0 del modelo base, con cambios de empaquetado documentados por Xylolabs.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base LFM2.5-1.2B-Thinking) |
| Parametros totales | ~1,2B (segun denominacion del modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | 512 tokens en los benchmarks publicados (ventana del modelo base: no disponible) |
| Tipos de cuantizacion | INT8 (DXNN v9) |
| Idiomas soportados | no disponible |
| Licencia | lfm1.0 (`license: other`, `license_name: lfm1.0`) |
| Formato de pesos | DXNN v9 (pack de grafos para DEEPX DX-M1) con tokenizer.json; no safetensors/GGUF |

## Arquitectura y entrenamiento

El modelo subyacente es LiquidAI/LFM2.5-1.2B-Thinking, un modelo tipo transformer de aproximadamente 1,2B parametros orientado a razonamiento (la variante "Thinking" emplea etiquetas think en su formato de chat). Xylolabs no reentrena ni afina el modelo: solo realiza la conversion y cuantizacion a INT8 con exportacion a DXNN v9 para la NPU DX-M1 de DEEPX.

El paquete incluye grafos de prompt (`--graphs model/graphs`) y un pack (`model/pack`) con el tokenizador y los grafos compilados para las anchuras de prompt soportadas (hasta 32 filas, segun el changelog del 27 de diciembre de 2026). La inferencia se realiza con `dx_open_llm` sobre `dx-open-runtime` v0.7.2. No se disponen de datos sobre el numero de tokens de entrenamiento, composicion del dataset ni proceso de alineacion (RLHF/DPO) del modelo base en la informacion proporcionada.

## Capacidades

- Generacion de texto autoregresiva con modo de razonamiento (etiquetas think en el formato del modelo base).
- Razonamiento multi-paso y respuesta a preguntas: el benchmark publicado reporta 22/33 respuestas correctas en su conjunto de evaluacion.
- Uso conversacional mediante plantilla de chat (el usuario debe aplicar la plantilla antes de codificar el prompt).
- Inferencia en NPU de bajo consumo (DEEPX DX-M1) con runtime ligero.
- Soporte de contexto evaluado de 512 tokens (limite maximo del modelo base no disponible en la informacion).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes, vision, audio o capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Razonamiento en dispositivos de borde (edge): desplegar un modelo de ~1,2B en una NPU DX-M1 con 1,10 GiB de memoria NPU, adecuado para cajas industriales o dispositivos empotrados sin GPU.
- Asistente local de baja latencia: con primer token de ~319 ms a contexto 512 y 27,72 tok/s de decodificacion, es viable como asistente interactivo en escenarios donde la privacidad exige no enviar datos a la nube.
- Clasificacion y resumen de texto corto: el contexto de 512 tokens permite tareas de analisis de fragmentos cortos (tickets, mensajes, notas) con buena calidad frente al modelo original (KL de 0,02003 en WikiText-2).
- Evaluacion de cadenas de razonamiento en hardware especializado: util para validar pipelines de think antes de moverlos a produccion en NPU.
- Prototipado con agentes de codigo: el quickstart esta disenado para que un agente de codigo instale runtime, descargue el pack y ejecute inferencia con un prompt de una linea.
- Educacion e investigacion sobre cuantizacion INT8 en NPU: el paquete publica metricas de fidelidad (KL y top-1 frente al modelo base) que permiten estudiar el impacto de la cuantizacion por capa.

## Benchmarks y rendimiento

Datos publicados para DX-M1 con contexto 512, 128 tokens de prompt y 128 tokens de salida codiciosos (medianas de cuatro ejecuciones por anchura, 27 de diciembre de 2026):

| Metrica | Valor |
| --- | ---: |
| Primer token | 319,4 ms (424,9 ms con 16 filas) |
| Decodificacion | 27,72 tok/s (36,07 ms/token) |
| Memoria NPU | 1,10 GiB |
| WikiText-2 KL / top-1 | 0,02003 / 92,66% |
| Chat KL / top-1 | 0,02484 / 96,42% |
| Respuestas correctas | 22/33 |

DEEPX v0.4.3 alpha reporta 187 ms al primer token en su PC. No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estandar del modelo base en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM de NPU: 1,10 GiB medidos en DX-M1 para contexto 512.
- Hardware objetivo: NPU DEEPX DX-M1 con controlador `dxm1-open`. No esta pensado para GPU NVIDIA/AMD.
- Host: Ubuntu 26.04 x86-64 con AVX2/FMA, `curl` y `uv` (v0.14.0) segun el quickstart.
- No cabe en GPU de consumo en este formato: los pesos estan compilados como grafos DXNN, no como pesos generales.
- Opciones de despliegue: `dx-open-runtime` v0.7.2 y CLI `dx_open_llm`; no soporta vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 319,4 ms al primer token y 27,72 tok/s en decodificacion en DX-M1 (contexto 512, 128+128 tokens).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LFM2.5-1.2B-Thinking-DX-M1 (este) | ~1,2B | 512 en benchmarks | DXNN v9 INT8 | lfm1.0 | HF, solo NPU DX-M1 |
| LiquidAI/LFM2.5-1.2B-Thinking | ~1,2B | no disponible | pesos originales | lfm1.0 | HF, GPU/CPU |
| Otros modelos ~1B cuantizados | ~1B | no disponible | GGUF/safetensors | variable | no disponible |

No se dispone de comparativas de rendimiento con modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Es un paquete de cuantizacion, no un modelo nuevo: hereda las limitaciones del base LFM2.5-1.2B-Thinking y cualquier regresion por INT8 (fidelidad top-1 de 92,66% en WikiText-2 y 96,42% en chat).
- Dependencia fuerte del runtime propietario `dx-open-runtime` y del hardware DEEPX DX-M1; no es portable a otras plataformas.
- Ventana de contexto evaluada de solo 512 tokens; el contexto maximo del modelo base no se documenta.
- Idiomas soportados no disponibles en la informacion; no se garantiza buen rendimiento en castellano.
- Licencia lfm1.0 con `license: other`: revisar LICENSE y NOTICE antes de uso comercial. Xylolabs documenta cambios de empaquetado.
- Proyecto comunitario independiente: no afiliado ni respaldado por DEEPX Co., Ltd.; DX-M1 y DEEPX son marcas de DEEPX.
- Riesgo de alucinacion propio de un modelo de 1,2B en tareas de razonamiento; verificar respuestas en produccion.
- Repositorio muy reciente (creado el 14 de diciembre de 2026) con 0 descargas y 0 likes: ecosistema y soporte limitados.
- El changelog indica que los grafos de prompt pasaron a 32 filas el 27 de diciembre de 2026; descargar de nuevo si se tenia una version anterior.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/LFM2.5-1.2B-Thinking-DX-M1
- Modelo base: https://huggingface.co/LiquidAI/LFM2.5-1.2B-Thinking
- Guia de ejecucion: https://modelzoo.xylolabs.com/m/lfm2.5-1.2b-thinking-deepx/
- Suite dx-open: https://github.com/XylolabsInc/dx-open-suite
- Runtime dx-open: https://github.com/XylolabsInc/dx-open-runtime
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq

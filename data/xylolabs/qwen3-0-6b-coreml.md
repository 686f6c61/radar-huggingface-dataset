# Xylolabs/Qwen3-0.6B-CoreML

## Resumen

Qwen3-0.6B-CoreML es una conversion a Core ML del modelo Qwen/Qwen3-0.6B de Alibaba, publicada por Xylolabs para ejecutarse en el Apple Neural Engine (ANE) de los chips de Apple silicon. El paquete incluye pesos cuantizados a 8 bits (947 MB) y una ventana maxima de 2.048 tokens compartida entre prompt y respuesta, con el objetivo de ofrecer generacion de texto local en Mac sin GPU dedicada ni servidores en la nube.

La relevancia de esta ficha radica en que demuestra que un transformer de 0,6.000 millones de parametros puede ejecutarse en la NPU integrada de un Mac mini con M4 a 29 tokens por segundo y con un tiempo hasta el primer token de 79 ms para un prompt de 25 tokens. Ademas, la model card reporta una divergencia KL de 0,0008 frente al modelo original en FP32 sobre WikiText-2 y un 98,2 % de coincidencia en el token mas probable, lo que indica perdida de calidad muy baja tras la cuantizacion.

El modelo se distribuye bajo licencia Apache-2.0, igual que el original, e incluye una variante de contexto reducido (1.024 tokens) para escenarios donde prima la latencia sobre la longitud de contexto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3), convertido a Core ML para Apple Neural Engine |
| Parametros totales | 0,6 mil millones (modelo base Qwen/Qwen3-0.6B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 2.048 tokens (prompt + respuesta combinados); variante ctx1024: 1.024 tokens |
| Tipos de cuantizacion | 8 bits en pesos (947 MB) |
| Idiomas soportados | no disponible (la model card menciona evaluacion en WikiText-2 en ingles y Wikipedia en coreano) |
| Licencia | Apache-2.0 |
| Formato de pesos | Core ML (paquete `.mlpackage`/`.mlmodelc` para ANE); libreria `coreml` |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen3-0.6B, un transformer decoder-only con atencion completa y sin mezcla de expertos. Xylolabs no ha reentrenado el modelo: ha realizado una conversion y cuantizacion a 8 bits para Core ML, optimizada para ejecutarse en el Apple Neural Engine a traves de su herramienta xyloNPU. No se detallan en la model card el numero de tokens de entrenamiento ni la composicion del dataset del modelo original, ni si hubo fases de RLHF o DPO, mas alla de indicar que el modelo base es Qwen/Qwen3-0.6B.

La innovacion destacable es de despliegue: el runtime xyloNPU expone un servidor compatible con la API de chat de OpenAI en `http://127.0.0.1:8000/v1` y ejecuta la inferencia en la NPU en lugar de la CPU o la GPU. La seleccion de token es siempre codiciosa (greedy decoding) y el modelo responde sin el paso de razonamiento (thinking), lo que reduce la latencia a costa de eliminar cualquier capacidad de razonamiento extendido.

## Capacidades

- Generacion de texto en modo conversacional (pipeline `text-generation`).
- Respuestas de un solo turno o multi-turno limitadas a 2.048 tokens de contexto total.
- Inferencia totalmente local en Apple silicon, sin conexion a red ni dependencia de servicios en la nube.
- Servidor local con interfaz OpenAI-compatible mediante `xylo-npu serve`.
- Decodificacion codiciosa determinista (sin thinking).
- Soporte de descarga y ejecucion mediante CLI (`xylo-npu fetch`, `xylo-npu run`).
- No consta soporte de tool calling, agentes multi-paso, razonamiento extendido, vision, audio ni codigo en la informacion disponible.

## Casos de uso

- Asistentes locales en macOS: integracion de un chatbot de baja latencia (29 tokens/s, 79 ms hasta el primer token) en aplicaciones de escritorio nativas sin enviar datos fuera del dispositivo.
- Clasificacion y etiquetado de texto corto: el contexto de 2.048 tokens es suficiente para resumir, clasificar o extraer campos de documentos breves con un coste de memoria de 947 MB.
- Autocompletado en editores: la variante de 1.024 tokens (46 ms hasta el primer token, 43 tokens/s) es adecuada para sugerencias inline en herramientas de escritura.
- Pruebas de concepto de IA en el borde: escenarios donde no hay GPU disponible pero si un Mac con chip M-series y se quiere validar un workflow de generacion sin coste de API.
- Servidor local de juguete o de desarrollo: `xylo-npu serve` expone `/v1` compatible con OpenAI para probar clientes y SDKs sin claves ni cuotas.
- Prototipado de pipelines de agentes con LLM local: aunque el modelo no tiene tool calling verificado, puede usarse como generador de texto en un loop de orquestacion propia donde el agente gestiona las herramientas.
- Educacion y demos sin conectividad: ejecutar un modelo de 0,6B en un ordenador de aula sin red ni cuentas de terceros.

## Benchmarks y rendimiento

Datos de fidelidad respecto al modelo original en FP32, medidos en Neural Engine (KP: divergencia KL, menor es mejor):

| Texto | KL frente al original | Mismo token mas probable |
|---|---:|---:|
| WikiText-2 | 0,0008 | 98,2 % |
| Wikipedia en coreano | 0,0011 | 98,5 % |

Rendimiento medido en un Mac mini con M4:

| Metrica | Qwen3-0.6B-CoreML (2.048) | Variante ctx1024 (1.024) |
|---|---:|---:|
| Tiempo hasta el primer token (prompt de 25 tokens) | 79 ms | 46 ms |
| Tiempo hasta el primer token (prompt de 199 tokens) | 227 ms | 142 ms |
| Velocidad de respuesta | 29 tokens/s | 43 tokens/s |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- Apple silicon con macOS 15 o posterior (probado en Mac mini con M4).
- Memoria: el paquete de pesos ocupa 0,9 GB en disco (947 MB en 8 bits); la model card no detalla el consumo de memoria en tiempo de ejecucion.
- Aceleracion: Apple Neural Engine, mediante Rust 1.100 o posterior y xyloNPU v0.3.0 o posterior.
- No esta diseñado para GPU CUDA; es exclusivo de Apple silicon.
- Tiempo de arranque: cerca de 1 minuto la primera vez (preparacion del modelo para la ANE) y unos 2 segundos en arranques posteriores.
- Opciones de despliegue: `xylo-npu fetch`, `xylo-npu run` y `xylo-npu serve` (API compatible OpenAI en `127.0.0.1:8000/v1`). No consta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 79 ms / 227 ms hasta el primer token; 29 tokens/s (variante de 2.048) y 43 tokens/s (variante de 1.024).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Xylolabs/Qwen3-0.6B-CoreML | 0,6B | 2.048 | Core ML (8 bits) | Apache-2.0 | Exclusivo Apple silicon / ANE; greedy sin thinking |
| Xylolabs/Qwen3-0.6B-ctx1024-CoreML | 0,6B | 1.024 | Core ML (8 bits) | Apache-2.0 | Misma calidad, menor latencia (46 ms TTFAT, 43 tok/s) |
| Qwen/Qwen3-0.6B | 0,6B | No detallado en la informacion disponible | Safetensors (original) | Apache-2.0 | Modelo base del que deriva la conversion; soporta thinking |

## Limitaciones y advertencias

- **Contexto muy corto y compartido**: 2.048 tokens entre prompt y respuesta (1.024 en la variante reducida); prompts largos consumen casi toda la ventana.
- **Sin thinking mode**: el runtime xyloNPU responde siempre sin el paso de razonamiento del Qwen3 original, lo que elimina la ganancia de precision en tareas complejas que aporta esa fase.
- **Decodificacion determinista**: siempre se elige el token mas probable; no hay muesteo, temperatura ni top-p, lo que limita la variedad de respuestas.
- **Calidad del base**: con 0,6B de parametros el riesgo de alucinacion y de errores en matemáticas o codigo es alto; no se han publicado benchmarks que lo acoten.
- **Restriccion de plataforma**: solo Apple silicon con macOS 15+; no funciona en Linux, Windows ni GPU NVIDIA.
- **Idiomas no especificados**: la model card no declara la lista de idiomas soportados; las evaluaciones cubren ingles y coreano.
- **Licencia Apache-2.0**: permite uso comercial, pero el paquete incluye un archivo NOTICE que debe consultarse para respetar los avisos de atribucion.
- **Tiempo de arranque inicial**: cerca de 60 segundos en la primera ejecucion del modelo por la preparacion para la ANE.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Qwen3-0.6B-CoreML
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B
- Variante de contexto 1.024: https://huggingface.co/Xylolabs/Qwen3-0.6B-ctx1024-CoreML
- Repositorio xyloNPU: https://github.com/XylolabsInc/xyloNPU
- Repositorio de cuantizacion/convertidos: https://github.com/XylolabsInc/tensix-bfp-gptq
- Documentacion de uv: https://docs.astral.sh/uv/

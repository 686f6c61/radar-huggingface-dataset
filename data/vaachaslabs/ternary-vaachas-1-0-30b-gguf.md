# VaachasLabs/Ternary-Vaachas-1.0-30B-GGUF

## Resumen

Ternary Vaachas 1.0 30B es un modelo de lenguaje conversacional de 27,9 mil millones de parametros cuyos pesos de atencion y MLP se almacenan en un formato ternario comprimido propietario, desarrollado por VaachasLabs sobre el modelo base Muse Glimmer 1.5 30B de Meta. El objetivo es reducir la huella de memoria de un modelo de 30B desde unos 56 GB en BF16 hasta 13,1 GB, de modo que la inferencia de texto quepa en una unica GPU de consumo de 16 GB y la multimodal en una de 24 GB.

El modelo hereda del donante capacidades de razonamiento encadenado, llamadas a herramientas nativas y vision, esta ultima con la torre visual mantenida en BF16 completo. Su arquitectura admite un contexto de hasta 1 millon de tokens segun la model card, aunque el modo por defecto del runtime entrega 16k en GPU. Se distribuye unicamente en formato GGUF, pero con un layout ternario propietario que no pueden cargar llama.cpp, Ollama, LM Studio ni otros runners GGUF genericos: requiere el runtime propio `vaachas-runtime`.

Es relevante ahora porque propone una alternativa de despliegue local de un modelo agentico de 30B con tool calling y vision en hardware de consumo, con evaluaciones apareadas frente al donante BF16 que muestran una retencion cercana al 98 % en la suite de generacion y paridad en GSM8K (96,0 % frente a 96,5 %). La contrapartida principal es la dependencia de un runtime cerrado y una licencia de pesos propia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con pesos de atencion y MLP en formato ternario comprimido propietario; torre de vision en BF16 (detalle de bloques no disponible) |
| Parametros totales | 27.854.794.240 (metadatos del Hub; la model card indica 27,9B de lenguaje + 1,9B de vision) |
| Parametros activos | No aplica (no es un modelo MoE segun la informacion disponible) |
| Longitud de contexto | Hasta 1M de tokens segun la arquitectura; 16k por defecto en el runtime sobre GPU |
| Tipos de cuantizacion | Ternaria propietaria para pesos de atencion y MLP; BF16 para la torre de vision |
| Idiomas soportados | No disponible |
| Licencia | vaachas-open-weights-license (`other`) |
| Formato de pesos | GGUF con layout ternario comprimido propietario, legible solo por `vaachas-runtime` |

## Arquitectura y entrenamiento

El modelo es una cuantizacion ternaria del donante Muse Glimmer 1.5 30B, disenado por Meta para trabajo agentico y de programacion. Los pesos de todas las capas de atencion y MLP se convierten a un formato ternario comprimido propietario, mientras que la torre de vision se conserva en BF16 sin comprimir. No se detalla en la informacion disponible el esquema exacto de cuantizacion (group size, escalas, metodo de calibracion) ni el proceso de entrenamiento del donante: no hay datos sobre numero de tokens, composicion del dataset, RLHF o DPO.

El runtime incluye dos innovaciones de decodificacion: decodificacion especulativa con cache de n-gramas (`--spec ngram`), que segun el autor ofrece alrededor de 1,4x de aceleracion realista en GPU sin memoria adicional, y especulacion con modelo borrador DFlash (`--spec dflash`), medida en 2,3x de decodificacion de flujo unico frente a decodificacion densa, aunque con validacion de calidad pendiente y variabilidad entre ejecuciones incluso a temperatura 0. El modelo soporta etiquetas think para modos de esfuerzo bajos, altos y extra altos, con cadenas de razonamiento coherentes de mas de 1500 tokens.

## Capacidades

- Generacion de texto conversacional multi-turno.
- Razonamiento encadenado con etiquetas think y niveles de esfuerzo configurables (low, high, xhigh).
- Llamadas a herramientas nativas (tool calling) validadas de extremo a extremo en un canal nativo de herramientas.
- Flujos agenticos y razonamiento multi-paso, con cadenas de mas de 1500 tokens.
- Vision en modo `--mm`: entrada de imagenes mediante proyector visual de 3,85 GB; validada en CUDA para OCR, conteo y lectura de graficos; la cobertura completa de benchmarks de vision esta pendiente.
- Generacion de codigo y tareas de programacion (heredadas del donante agentico y de codigo).
- Matematicas y razonamiento numerico (GSM8K en el runtime de despliegue).
- API compatible con OpenAI y interfaz de chat web en `http://127.0.0.1:8080`.
- Capacidades multilingues: no disponible.

## Casos de uso

- Atencion al cliente automatizada: el modelo gestiona conversaciones multi-turno con llamadas a herramientas para consultar sistemas internos, apoyandose en un contexto operativo de 16k por defecto ampliable segun la arquitectura.
- Agentes de programacion en local: ejecucion de tareas de codigo con tool calling y razonamiento encadenado en una unica GPU de 16 GB, por ejemplo integrandolo en un asistente de terminal o un pipeline de revision de codigo.
- Automatizacion de agentes con multiples pasos: orquestacion de tareas que requieren planificacion, uso de herramientas y reflexion intermedia, con la decodificacion especulativa `--spec ngram` para trabajo repetitivo.
- Procesamiento de documentos con OCR y lectura de graficos: con `--mm` y 24 GB de VRAM, el modelo extrae texto, cuenta elementos y lee graficos de imagenes controladas, algo util en digitalizacion documental y analisis de informes.
- Asistente de razonamiento matematico: resolucion de problemas aritmeticos y de varios pasos con 96,0 % en GSM8K en el runtime, adecuado para tutoria o comprobacion de calculos.
- Despliegue on-device en estaciones de trabajo sin GPU de datacenter: el runtime auto-detecta GPU NVIDIA de 15+ GB o cae a la ruta CPU validada en Linux, permitiendo servir un modelo de 30B en equipos de desarrollo.
- Prototipado con API compatible OpenAI: cualquier cliente existente puede apuntar a `http://127.0.0.1:8080` para pruebas de prompts, evaluaciones o demos sin adaptar el codigo.

## Benchmarks y rendimiento

Las cifras publicadas son comparaciones apareadas de este modelo frente al donante Muse Glimmer 1.5 en BF16, ejecutadas con el mismo harness. El autor indica que no mezcla numeros publicos de competidores por usar harnesses y presupuestos de generacion distintos.

| Benchmark | Metrica | Ternary Vaachas 30B (13,1 GB) | Muse Glimmer 1.5 BF16 |
|---|---|---:|---:|
| GSM8K | Exactitud | 96,0 % | 96,5 % |
| BFCL-v3-like (canal nativo de herramientas) | Simples (n=100, xhigh) | 79/100 | 77/100 |
| BFCL-v3-like (canal nativo de herramientas) | Multiples (n=100, xhigh) | 65/100 | 63/100 |
| Suite amplia de generacion (5 tareas, multiple choice) | Retencion media de puntuacion | ~98 % (delta medio -1,5 puntos) | Referencia |

El autor advierte que las pequenas diferencias positivas en BFCL estan dentro del ruido de una muestra pequena y no deben interpretarse como mejora por compresion. No se han publicado resultados de benchmarks independientes en la informacion disponible; la cobertura completa de benchmarks de vision esta pendiente.

## Requisitos de hardware

- Inferencia de texto: 13,1 GB de pesos; el runtime detecta GPU NVIDIA con 15+ GB de VRAM y la usa por defecto; la model card afirma que el modelo cabe en una tarjeta de consumo de 16 GB.
- Multimodal: anade 3,85 GB de proyector visual; requiere 24 GB de VRAM para caber junto con el modelo.
- Especulacion DFlash: validada en NVIDIA CUDA con 20+ GB de VRAM.
- GPU recomendadas: NVIDIA de consumo de 16 GB para texto y de 24 GB para vision (modelos concretos no disponibles); AMD e Intel GPU no estan soportadas todavia, solo la ruta CPU validada en Linux.
- Apple Silicon: runtime Metal precompilado disponible, con macOS 15+, marcado como experimental; el autor indica que nada se ha validado en hardware M1-M4 fisico.
- Sistemas operativos: Linux, macOS Apple Silicon y Windows a traves de WSL2.
- Opciones de despliegue: exclusivamente `vaachas-runtime` mediante `vaachas-quickstart.sh` o `.ps1`; no es compatible con vLLM, llama.cpp, Ollama, LM Studio ni TGI.
- Aceleracion: `--spec ngram` con ~1,4x de aceleracion realista en GPU y neutra en CPU; `--spec dflash` con 2,3x de decodificacion de flujo unico frente a densa en CUDA.
- Latencia y throughput absolutos: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Ternary Vaachas 1.0 30B (este) | 27,9B (13,1 GB en ternario) | 1M de arquitectura, 16k por defecto | vaachas-open-weights-license | GGUF propietario, solo runtime Vaachas |
| Muse Glimmer 1.5 30B (donante BF16) | 30B | No disponible | No disponible | No disponible en la informacion proporcionada |
| Builds oficiales NVFP4/INT4 del donante | 30B | No disponible | No disponible | Dirigidos a runtimes de proveedor (Blackwell NVFP4, INT4 de Apple/proveedor); el autor descarta compararlos por pertenecer a otro mercado |

No se dispone de datos suficientes para comparar rendimiento con otros modelos ternarios o de 30B de la misma categoria; no disponible.

## Limitaciones y advertencias

- Los pesos usan un layout ternario propietario: llama.cpp, Ollama, LM Studio y runners GGUF genericos no pueden cargarlos. El snippet autogenerado de Hugging Face (`llama serve -hf ...`) no funciona con este repositorio.
- Dependencia de un runtime y una licencia de pesos propios (`vaachas-open-weights-license`); no se detallan en la informacion disponible las condiciones para uso comercial, asi que debe revisarse el archivo `LICENSE.md` antes de desplegar en produccion.
- La especulacion DFlash tiene validacion de calidad pendiente y puede producir diferencias entre ejecuciones incluso con temperatura 0; `--spec ngram` puede alterar la fraseologia de las salidas de una ejecucion a otra.
- Vision validada solo en CUDA y en pruebas controladas (OCR, conteo, lectura de graficos); falta cobertura completa de benchmarks de vision y la ruta Apple Silicon esta menos probada.
- No hay soporte para AMD ni Intel GPU; en esos casos solo existe la ruta CPU en Linux.
- Las mejoras en BFCL (79/100 y 65/100 frente a 77/100 y 63/100) proceden de una muestra de n=100 y el propio autor las considera dentro del ruido estadistico.
- Idiomas soportados no disponibles: no consta si el modelo cubre espanol u otras lenguas con calidad suficiente.
- Riesgo de alucinacion no evaluado en la informacion disponible; sesgos conocidos no documentados.
- El repo ocupa 19,9 GB y la primera ejecucion descarga 13,1 GB de modelo (mas 3,85 GB si se activa `--mm`).

## Enlaces

- Hugging Face: https://huggingface.co/VaachasLabs/Ternary-Vaachas-1.0-30B-GGUF
- Runtime Vaachas: https://huggingface.co/VaachasLabs/vaachas-runtime
- Script de inicio rapido (bash): https://huggingface.co/VaachasLabs/vaachas-runtime/resolve/main/vaachas-quickstart.sh
- Script de inicio rapido (PowerShell): https://huggingface.co/VaachasLabs/vaachas-runtime/resolve/main/vaachas-quickstart.ps1
- Licencia: archivo `LICENSE.md` en el repositorio del modelo
- Modelo base: meta-models/Muse-Glimmer-1.5-30B (referencia del Hub; no se proporciona URL directa)

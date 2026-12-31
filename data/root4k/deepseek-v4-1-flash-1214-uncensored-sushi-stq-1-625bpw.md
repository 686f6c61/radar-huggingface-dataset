# root4k/DeepSeek-V4.1-Flash-1214-Uncensored-Sushi-STQ-1.625bpw

## Resumen

Esta ficha cubre `root4k/DeepSeek-V4.1-Flash-1214-Uncensored-Sushi-STQ-1.625bpw`, una cuantizacion de 1.625 bits por peso (bpw) del modelo `OpenUncensored/DeepSeek-V4.1-Flash-1214-Uncensored`, publicada por el usuario root4k. Se trata de una variante "uncensored" (sin los filtros de rechazo habituales) de un supuesto DeepSeek V4.1 Flash, empaquetada en el formato propietario STQ (Sushi) para ejecutarse en Apple Silicon con Metal, concretamente en un Mac Studio de 128 GiB de memoria unificada.

El modelo es de tipo mixture-of-experts (MoE) y multimodal (pipeline `image-text-to-text`), orientado a inferencia local de muy bajo consumo de memoria gracias a la cuantizacion extrema de 1.625 bpw. La model card documenta el flujo completo de despliegue con el runtime `sushi` (de enetx) y `llama-swap`, exponiendo una API compatible con OpenAI en `http://127.0.0.1:1234/v1`, con una ventana de contexto configurada de 1.048.576 tokens.

Su relevancia radica en demostrar que un MoE multimodal de gran tamano puede servirse en hardware de consumo profesional (Mac Studio) mediante cuantizacion agresiva y un runtime especializado en Metal. No obstante, la informacion tecnica disponible es muy escasa: no se publican parametros, datos de entrenamiento ni benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) multimodal (image-text-to-text); detalles internos no disponibles |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 1.048.576 tokens (configuracion de referencia en la model card) |
| Tipos de cuantizacion | STQ a 1.625 bpw (formato propietario de Sushi); no se detallan otras variantes |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | STQ (runtime Sushi, Apple Silicon / Metal); no se indica disponibilidad en safetensors ni GGUF |

## Arquitectura y entrenamiento

La informacion disponible solo indica que el modelo base es un mixture-of-experts con capacidades de vision (`mixture-of-experts`, `vision`, `image-text-to-text`). No se especifica el numero de expertos, la dimension del modelo, la atencion utilizada ni si incorpora innovaciones como atencion lineal o decodificacion especulativa. La model card menciona el flag `--mtp` en la configuracion de `sushi`, lo que sugiere soporte de prediccion multi-token (multi-token prediction), aunque no se detalla su funcionamiento.

Respecto al entrenamiento, no hay datos sobre tokens de entrenamiento, composicion del dataset, ni si se aplicaron tecnicas de alineacion como RLHF o DPO. El calificativo "Uncensored" indica que el modelo base de `OpenUncensored` fue modificado para eliminar mecanismos de rechazo, pero no se documenta el metodo (abliteracion, fine-tuning sin filtros u otro). La cuantizacion a 1.625 bpw es una innovacion de compresion extrema que reduce drasticamente el espacio de memoria a costa de una perdida de precision no cuantificada en la informacion proporcionada.

## Capacidades

- Generacion de texto y razonamiento: capacidades inferidas por su naturaleza de modelo de lenguaje, aunque no se documentan resultados concretos.
- Vision / image-text-to-text: el pipeline declarado es `image-text-to-text`, por lo que acepta imagenes como entrada junto a texto.
- Soporte multimodal: entrada de imagenes y texto; no se indica soporte de audio.
- Tool calling / function calling: no disponible en la informacion.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible (idiomas no declarados).
- Modo "uncensored": el modelo base esta orientado a producir respuestas sin los filtros de rechazo habituales.
- Contexto largo: configurado para hasta 1.048.576 tokens en el ejemplo de despliegue.

## Casos de uso

- Inferencia local en Mac Studio: el caso de uso principal documentado es servir el modelo en un Mac Studio de 128 GiB con `sushi` y `llama-swap`, aprovechando la cuantizacion de 1.625 bpw para caber en memoria unificada y exponiendo una API OpenAI-compatible.
- Procesamiento de documentos extensos con vision: gracias a la ventana de 1.048.576 tokens y la entrada de imagenes, puede analizar libros, informes o conjuntos de capturas en una sola pasada.
- Asistente de codigo en entorno local aislado: al ejecutarse en `127.0.0.1`, permite integrar un asistente de programacion sin enviar datos a la nube, util en entornos con requisitos de confidencialidad.
- Analisis de imagenes y texto combinados: por su pipeline `image-text-to-text`, puede describir, resumir o extraer informacion de imagenes acompanadas de instrucciones textuales.
- Investigacion sobre cuantizacion extrema: sirve como banco de pruebas para evaluar la degradacion de calidad de un MoE multimodal a 1.625 bpw frente a versiones de mayor precision.
- Generacion de contenido sin restricciones tematicas: el caracter "uncensored" lo hace adecuado para investigacion sobre seguridad, red-teaming o generacion creativa sin filtros, siempre bajo responsabilidad del operador.
- Servicio multiusuario en red local: la configuracion de `llama-swap` con `concurrencyLimit: 4` y `--max-concurrent 4` permite atender varias peticiones simultaneas en una LAN de confianza.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada: el despliegue de referencia requiere un Mac con 128 GiB de memoria unificada; la model card fija un limite de memoria cableada de Metal de 125.000 MiB (122,07 GiB) y un presupuesto de memoria de 121,3 GB (`--memory-budget-gb 121.3`).
- GPU recomendadas: Apple Silicon de gama alta con 128 GiB (Mac Studio). No se documenta soporte para GPU NVIDIA/AMD ni para CUDA.
- Cabe en GPU de consumo: no se indica; el unico hardware validado en la model card es un Mac Studio de 128 GiB.
- Opciones de despliegue: runtime `sushi` (compilado con Zig 0.17.1 y Xcode con Metal) y `llama-swap` como proxy. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Almacenamiento: se recomienda un SSD rapido con 400 GB libres; cache de prefijos en disco de 32 GB (`--prefix-cache-disk 32GB`).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones de parametros que permitan una comparativa cuantitativa fiable con alternativas. Como referencia cualitativa:

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| root4k/DeepSeek-V4.1-Flash-1214-Uncensored-Sushi-STQ-1.625bpw | no disponible (MoE) | 1.048.576 tokens (config. de referencia) | MIT | Hugging Face, solo formato STQ para Apple Silicon |
| OpenUncensored/DeepSeek-V4.1-Flash-1214-Uncensored (base) | no disponible | no disponible | no disponible | Hugging Face (modelo base) |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; al ser una variante "uncensored", es previsible que reproduzca sesgos y contenido sensible sin filtros.
- Riesgo de alucinacion: no evaluado; la cuantizacion extrema a 1.625 bpw puede incrementar la degradacion de calidad y los errores factuales, pero no hay mediciones publicadas.
- Limitaciones de contexto o idioma: no se declaran idiomas soportados; el contexto de 1.048.576 tokens es una configuracion del runtime, no un dato verificado de la arquitectura.
- Restricciones de licencia: licencia MIT, que permite uso comercial, pero el modelo base y sus datos de origen no estan documentados, por lo que conviene revisar la licencia del modelo base antes de un uso productivo.
- Caveat de produccion: el despliegue depende de un runtime no estandar (`sushi`) y de un formato propietario (STQ); no hay soporte conocido en ecosistemas como vLLM, llama.cpp u Ollama. La configuracion de memoria cableada de Metal requiere reiniciar tras cada arranque y deja poco margen para macOS.
- La model card recomienda exponer `0.0.0.0` solo en una LAN de confianza y usar `127.0.0.1` para acceso local.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que no ha sido validado por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/root4k/DeepSeek-V4.1-Flash-1214-Uncensored-Sushi-STQ-1.625bpw
- Modelo base: https://huggingface.co/OpenUncensored/DeepSeek-V4.1-Flash-1214-Uncensored
- Runtime Sushi: https://codeberg.org/enetx/sushi
- llama-swap: https://github.com/mostlygeek/llama-swap

# SharkQuant/Muse-Glimmer-1.5-30B-Abliterated-EXL3-5.0bpw

## Resumen

Muse-Glimmer-1.5-30B-Abliterated-EXL3-5.0bpw es una cuantizacion EXL3 de 5.0 bits por peso (bpw) del modelo Muse-Glimmer-1.5-30B-Uncensored, publicado por SharkQuant. Se trata de un modelo multimodal de tipo image-text-to-text derivado de los pesos BF16 originales de Meta (Muse-Glimmer-1.5-30B), a los que se aplico la edicion "OpenUncensored" para reducir rechazos, y que despues fue cuantizado con ExLlamaV3 para ejecucion eficiente en GPU.

El checkpoint ocupa 20,89 GB repartidos en cinco shards de pesos (19,46 GiB) y esta pensado para servirse con ExLlamaV3 1.7.4 o superior, con soporte opcional de decodificacion especulativa mediante un drafter DFlash-2 de 1,88 GB. La relevancia practica es que permite ejecutar un modelo de 30B con vision y contexto largo en una unica GPU profesional (por ejemplo, RTX PRO 6000) con una huella de memoria notablemente inferior a la de los pesos BF16.

La edicion aplicada modifica 104 tensores en 52 capas del modelo de lenguaje (proyecciones de salida de atencion y down del MLP), sin entrenamiento adicional. La licencia declarada es Apache 2.0, aunque el autor remite tambien a la politica de uso de Meta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text); el model card no detalla variantes adicionales |
| Parametros totales | 10.446.330.240 (metadatos del Hub; el nombre comercial indica 30B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible; las pruebas del autor cubren entradas de hasta 9.370 tokens |
| Tipos de cuantizacion | EXL3 a 5.0 bpw en los pesos del modelo de lenguaje; 6 bits en la cabeza de salida y el codificador de vision |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (con politica de uso de Meta incluida en el repo) |
| Formato de pesos | safetensors (formato EXL3 de ExLlamaV3), cinco shards |

## Arquitectura y entrenamiento

El modelo es una adaptacion de Muse-Glimmer-1.5-30B de Meta. La edicion "abliterated" se aplico sobre una copia separada de los pesos BF16 originales y consistio en una edicion direccional de 104 tensores distribuidos en 52 capas del modelo de lenguaje, concretamente en las proyecciones de salida de atencion y en las proyecciones down del MLP. El autor indica que verifico el resto de tensores antes de la cuantizacion y que no se realizo ningun entrenamiento adicional.

La cuantizacion se hizo con ExLlamaV3: los pesos del modelo de lenguaje se llevaron a un objetivo de 5.0 bpw, mientras que la cabeza de salida y el codificador de vision se cuantizaron a 6 bits. La calibracion empleo 128 secuencias de 2.048 tokens, el codebook `mul1` y escalas de salida automaticas. El pipeline incluye vision (image-text-to-text) y soporte de decodificacion especulativa mediante un drafter DFlash-2 opcional; en las pruebas del autor con 7 tokens de borrador se aceptaron 1.382 tokens de borrador y se obtuvo una velocidad relativa de 2,47x frente a la ejecucion sin drafter.

## Capacidades

- Generacion de texto conversacional y multimodal: el tag de pipeline es image-text-to-text y el codificador de vision se conserva cuantizado a 6 bits.
- Razonamiento y salida estructurada: las pruebas del autor incluyen prompts de razonamiento y de salida estructurada.
- Llamadas a herramientas simuladas: se probaron tool calls simulados, aunque no se ha evaluado la ejecucion real de herramientas.
- Recuerdo sobre contextos largos: se verificaron prompts de hasta 9.370 tokens de entrada.
- Decodificacion especulativa: compatible con el drafter DFlash-2 de SharkQuant para acelerar la generacion.
- Reduccion de rechazos: la edicion direccional busca disminuir las negativas del modelo, con el caveat de que puede alterar el comportamiento de seguridad.
- Capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Asistentes conversacionales autoalojados: el modelo puede gestionar dialogos multi-turno con prompts largos (probados hasta 9.370 tokens) y servirse en una unica GPU profesional gracias a los 20,89 GB del checkpoint cuantizado.
- Procesamiento de documentos con imagen y texto: al ser image-text-to-text, sirve para extraer y resumir informacion de capturas, formularios o paginas escaneadas combinadas con instrucciones textuales.
- Generacion de salida estructurada en pipelines: las pruebas del autor cubren salida estructurada, por lo que encaja en extraccion de campos JSON o clasificacion con formato fijo.
- Aceleracion de inferencia en produccion: con el drafter DFlash-2 y 7 tokens de borrador se midio una mejora de 2,47x (11,51 s frente a 28,47 s para 1.773 tokens de salida), util en servicios con latencia sensible.
- Experimentacion en investigacion sobre seguridad y alineacion: al ser una variante "abliterated" con edicion direccional documentada, permite estudiar el efecto de editar proyecciones concretas sobre las tasas de rechazo.
- Evaluacion de cuantizacion EXL3: el repo incluye sumas SHA256 y procedencia, lo que facilita reproducir la receta de cuantizacion (128 secuencias de 2.048 tokens, codebook `mul1`) y comparar con el checkpoint base sin editar.
- Prototipado de agentes con herramientas simuladas: los prompts de tool calls simulados del autor sirven como punto de partida para validar flujos de agente antes de conectar herramientas reales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El autor solo reporta una prueba propia de 15 prompts con decodificacion greedy en una RTX PRO 6000 Blackwell Server Edition:

| Configuracion | Tokens de salida | Tiempo total | Velocidad relativa |
|---|---:|---:|---:|
| Solo objetivo | 1.773 | 28,47 s | 1,00x |
| DFlash-2 con 7 tokens de borrador | 1.773 | 11,51 s | 2,47x |

Ambas configuraciones superaron los 15 checks; se aceptaron 1.382 tokens de borrador y el texto generado coincidio en los 15 pares. Los tiempos incluyen procesamiento de prompt y generacion, excluyen la carga del modelo y corresponden a una sola ejecucion por configuracion.

## Requisitos de hardware

- VRAM estimada: 20,89 GB de pesos (19,46 GiB) mas memoria adicional para cache KV, activaciones y, en su caso, el drafter DFlash-2 de 1,88 GB. El autor recomienda reservar margen extra sobre los pesos.
- GPU recomendadas: el autor valido en una RTX PRO 6000 Blackwell Server Edition; por tamano de memoria, encaja en GPU profesionales con 32 GB o mas (por ejemplo, RTX 6000 Ada, A6000, L40S, A100 40 GB, H100).
- GPU de consumo: no cabe en tarjetas de 16 GB ni en la mayoria de 24 GB una vez anadidos cache y activaciones; no se proporcionan datos de ejecucion en consumer GPU.
- Despliegue: ExLlamaV3 1.7.4 (build CUDA de PyTorch) con soporte de Muse Glimmer y DFlash-2; descarga via CLI de Hugging Face y verificacion con `sha256sum -c SHA256SUMS`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 1.773 tokens en 28,47 s en modo solo objetivo y en 11,51 s con DFlash-2 (7 tokens de borrador) sobre RTX PRO 6000, incluyendo procesamiento de prompt.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-Abliterated-EXL3-5.0bpw | 10.446.330.240 (metadatos Hub) | no disponible (probado hasta 9.370 tokens) | 2,47x con drafter DFlash-2 en prueba propia de 15 prompts | Apache 2.0 | Hugging Face, libreria exllamav3 |
| SharkQuant/Muse-Glimmer-1.5-30B-EXL3-5.0bpw | mismo modelo base sin edicion | no disponible | misma receta de cuantizacion, sin edicion direccional | Apache 2.0 | Hugging Face |
| OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored | modelo base de la cuantizacion | no disponible | no disponible | no disponible | Hugging Face |
| Meta Muse-Glimmer-1.5-30B (BF16) | pesos originales sin cuantizar | no disponible | no disponible | politica de uso de Meta | Hugging Face |

No se dispone de datos de benchmarks que permitan comparar el rendimiento frente a alternativas de otros autores.

## Limitaciones y advertencias

- La edicion direccional puede cambiar el comportamiento de seguridad y producir respuestas daninas o inexactas; el autor lo advierte explicitamente.
- La comparacion entre base y RC1 no pudo demostrar reduccion de rechazos: ambos respondieron los 12 prompts inocuos de la prueba.
- No se ha evaluado la inferencia con vision, la ejecucion real de herramientas ni agentes de larga duracion; el autor recomienda probar con las herramientas desconectadas antes de desplegar.
- El rendimiento reportado proviene de una unica ejecucion por configuracion sobre 15 prompts, por lo que no es estadisticamente representativo.
- La longitud de contexto oficial no esta documentada; solo se verificaron entradas de hasta 9.370 tokens.
- Los idiomas soportados no estan declarados en la informacion disponible.
- La licencia es Apache 2.0, pero el repo incluye la politica de uso de Meta, que puede imponer restricciones adicionales al uso comercial.
- La discrepancia entre el nombre comercial (30B) y los parametros de los metadatos del Hub (10.446.330.240) debe tenerse en cuenta al planificar recursos.
- El modelo esta pensado para ExLlamaV3; no se documenta compatibilidad con otros motores de inferencia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SharkQuant/Muse-Glimmer-1.5-30B-Abliterated-EXL3-5.0bpw
- Checkpoint EXL3 base sin edicion: https://huggingface.co/SharkQuant/Muse-Glimmer-1.5-30B-EXL3-5.0bpw
- Drafter DFlash-2 EXL3: https://huggingface.co/SharkQuant/Muse-Glimmer-1.5-30B-assistant-EXL3-5.0bpw
- Modelo base sin cuantizar: https://huggingface.co/OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored
- Pesos BF16 originales de Meta: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Repositorio ExLlamaV3 (commit referenciado): https://github.com/turboderp-org/exllamav3/tree/01194eba7a506a160ec9e05c8e172f2361a0b519
- Procedencia de la cuantizacion: ./PROVENANCE.json (en el repo del modelo)
- Aviso de cambios: ./NOTICE.md (en el repo del modelo)
- Licencia Apache 2.0: ./LICENSE (en el repo del modelo)
- Politica de uso de Meta: ./USAGE_POLICY.md (en el repo del modelo)

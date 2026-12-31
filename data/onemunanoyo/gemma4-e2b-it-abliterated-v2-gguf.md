# onemunanoyo/gemma4-E2B-it-Abliterated-V2-GGUF

## Resumen

`gemma4-E2B-it-Abliterated-V2-GGUF` es una version cuantizada en formato GGUF del modelo Google Gemma 4 E2B-it, publicada por el usuario independiente onemunanoyo. Se trata de un modelo multimodal (image-text-to-text y text-generation) de 4.628.569.635 parametros, derivado del modelo base `google/gemma-4-E2B-it`, al que se ha aplicado una tecnica de "abliteration" (eliminacion selectiva de direcciones de rechazo en los pesos) orientada a reducir las negativas del modelo, especialmente cuando el modo thinking esta habilitado.

Es relevante porque ofrece una alternativa local y ejecutable en `llama.cpp` con soporte de imagen mediante un proyector de vision separado, bajo licencia Apache-2.0 y con cuantizaciones que van desde BF16 (9,27 GB) hasta Q4_K_M (3,42 GB). La version V2 corrige el comportamiento del modelo anterior (`gemma4-E2B-Abliterated-GGUF`), con significativamente menos rechazos cuando el razonamiento esta activado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (texto e imagen), derivada de Gemma 4 E2B; detalles internos no disponibles |
| Parametros totales | 4.628.569.635 |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | BF16, Q8_0, Q6_K, Q4_K_M (GGUF) |
| Idiomas soportados | Ingles (en), japones (ja) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (mas ficheros auxiliares config.json, generation_config.json, processor_config.json, tokenizer.json, tokenizer_config.json) |

## Arquitectura y entrenamiento

El modelo es una modificacion por abliteration del checkpoint `google/gemma-4-E2B-it`. La model card indica que se han editado tensores para reducir la tasa de rechazos, pero **no registra los detalles de la edicion** ("Edit details: Not recorded in the source card"). No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF/DPO en el modelo base.

La arquitectura subyacente corresponde a Gemma 4 en su variante E2B, con capacidad multimodal de entrada (texto e imagen). La parte de vision se distribuye como un fichero separado `mmproj-gemma4-E2B-it-Abliterated-V2-BF16.gguf` (0,99 GB), necesario solo si se van a procesar imagenes. El modelo soporta un modo "thinking" controlable: en la API compatible con OpenAI se desactiva mediante `chat_template_kwargs.enable_thinking = false`. La model card menciona etiquetas think como parte del formato de razonamiento.

## Capacidades

- Generacion de texto conversacional en ingles y japones.
- Entrada multimodal de imagen y texto (`image-text-to-text`) mediante el proyector `mmproj`.
- Modo de razonamiento (thinking) activable o desactivable; la V2 reduce los rechazos cuando este modo esta activo.
- Comportamiento "abliterated": menor tasa de negativas ante peticiones que el modelo base rechazaria.
- Compatibilidad con endpoints OpenAI (`endpoints_compatible` en los metadatos del Hub).
- No se documenta soporte explicito de tool calling, function calling ni uso como agente multi-paso en la informacion disponible.

## Casos de uso

- **Asistente conversacional local en ingles o japones**: el modelo puede desplegarse via `llama.cpp` (`llama-cli` o `llama-server`) para mantener dialogos multi-turno con la plantilla de chat del modelo base, con la ventaja de no requerir conexion a servicios externos.
- **Analisis de imagenes con descripcion textual**: cargando el fichero `mmproj` junto al GGUF principal, se pueden enviar imagenes y obtener descripciones o respuestas contextualizadas, util para prototipos de OCR asistido o clasificacion visual ligera.
- **Despliegue en hardware de consumo**: la cuantizacion Q4_K_M (3,42 GB) permite ejecutar el modelo en GPUs consumer de gama media o incluso en CPU con suficiente RAM, lo que facilita experimentacion sin infraestructura dedicada.
- **Investigacion sobre abliteration**: el modelo sirve como caso de estudio para evaluar el efecto de la edicion de tensores sobre la tasa de rechazos, comparando con el modelo base `google/gemma-4-E2B-it` y la version previa `gemma4-E2B-Abliterated-GGUF`.
- **Generacion de texto con razonamiento controlado**: activando o desactivando el modo thinking segun la tarea, se puede usar para tareas que requieren cadena de pensamiento o, por el contrario, respuestas directas de baja latencia.
- **Integracion en pipelines compatibles con OpenAI**: gracias a `llama-server` y la compatibilidad con endpoints OpenAI, el modelo puede conectarse a frameworks existentes que esperen una API de chat completions, como clientes de desarrollo o herramientas de evaluacion.

## Benchmarks y rendimiento

La model card remite a un fichero `EVALUATION.md` con tablas completas, pero los resultados numericos no estan incluidos en la informacion proporcionada. Por tanto:

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- **VRAM estimada (solo pesos, sin overhead de contexto)**:
  - BF16: ~9,27 GB.
  - Q8_0: ~4,95 GB.
  - Q6_K: ~3,83 GB.
  - Q4_K_M: ~3,42 GB.
  - Sumar ~0,99 GB adicionales si se usa el proyector de vision (`mmproj`).
- **GPU recomendadas**: no especificadas por el autor. Por tamano, Q4_K_M y Q6_K caben en GPUs consumer con 6-8 GB de VRAM (por ejemplo, RTX 3060, RTX 4060, RTX 4070); Q8_0 y BF16 requieren 8-12 GB o mas (RTX 4080, RTX 4090, A100, H100).
- **Consumer GPU**: si, al menos en cuantizaciones Q4_K_M y Q6_K.
- **Opciones de despliegue**: `llama.cpp` (`llama-cli` y `llama-server`), build 11560 o superior con soporte de Gemma 4. No se documentan otras opciones (vLLM, Ollama, TGI) en la informacion disponible.
- **Latencia y throughput**: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| `onemunanoyo/gemma4-E2B-it-Abliterated-V2-GGUF` | 4.628.569.635 | No disponible | Apache-2.0 | GGUF | Version abliterated V2 con soporte de imagen via mmproj |
| `onemunanoyo/gemma4-E2B-Abliterated-GGUF` | No disponible | No disponible | Apache-2.0 (segun modelo base) | GGUF | Version previa; la V2 reduce rechazos con thinking activo |
| `google/gemma-4-E2B-it` | No disponible en la informacion | No disponible | No disponible en la informacion | No disponible | Modelo base oficial sin abliteration |

## Limitaciones y advertencias

- **Abliteration sin documentar**: los tensores editados y el metodo exacto no estan registrados, lo que dificulta evaluar el impacto en la calidad general o en sesgos.
- **Riesgo de alucinacion**: al reducir los rechazos, el modelo puede aceptar y responder a peticiones que el modelo base declinaria, aumentando el riesgo de contenido incorrecto o inapropiado.
- **Idiomas limitados**: solo se declaran ingles y japones; el rendimiento en castellano no esta garantizado ni evaluado.
- **Contexto no especificado**: la longitud de contexto no se indica en la informacion disponible, lo que impide planificar tareas de contexto largo.
- **Licencia**: Apache-2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base `google/gemma-4-E2B-it` por si impone restricciones adicionales.
- **Dependencia de build especifico**: requiere una version de `llama.cpp` con soporte de Gemma 4 (build 11560 en la evaluacion del autor); versiones anteriores pueden no cargar el modelo correctamente.
- **Soporte de vision condicionado**: sin el fichero `mmproj` el modelo solo procesa texto.
- **Tamano del repo**: 22,5 GB en total, lo que implica descargar varios ficheros si se quieren comparar cuantizaciones.

## Enlaces

- Hugging Face: https://huggingface.co/onemunanoyo/gemma4-E2B-it-Abliterated-V2-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it
- Version previa: https://huggingface.co/onemunanoyo/gemma4-E2B-Abliterated-GGUF
- Fichero de uso: https://huggingface.co/onemunanoyo/gemma4-E2B-it-Abliterated-V2-GGUF/blob/main/USAGE.md
- Evaluacion: https://huggingface.co/onemunanoyo/gemma4-E2B-it-Abliterated-V2-GGUF/blob/main/EVALUATION.md
- Checksums: https://huggingface.co/onemunanoyo/gemma4-E2B-it-Abliterated-V2-GGUF/blob/main/SHA256SUMS
- Manifiesto: https://huggingface.co/onemunanoyo/gemma4-E2B-it-Abliterated-V2-GGUF/blob/main/MANIFEST.json
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0

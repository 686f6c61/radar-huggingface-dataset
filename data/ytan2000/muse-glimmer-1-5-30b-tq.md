# YTan2000/Muse-Glimmer-1.5-30B-TQ

## Resumen

Muse-Glimmer-1.5-30B-TQ es una coleccion de cuantizaciones GGUF del modelo multimodal Muse-Glimmer-1.5-30B, publicado por el usuario YTan2000 sobre los pesos base de meta-models. El paquete combina cuantizaciones de texto en formato TurboQuant (TQT v2), un proyector de vision de 50 capas en BF16 y borradores de decodificacion especulativa DFlash2, todo orientado al runtime tqLLM 3.5.0 o superior. El modelo base es un modelo de imagen-texto a texto de 30.000 millones de parametros con soporte de contexto largo.

La relevancia de esta ficha es practica: permite ejecutar un modelo multimodal de 30B en GPU de consumo de 12 a 24 GB gracias a cuantizaciones de entre 3,39 y 4,34 bits por peso, con decodificacion especulativa para reducir latencia. La licencia es Apache-2.0, sujeta a los terminos del modelo base.

Advertencia importante: los pesos se subieron antes del lanzamiento de tqLLM 3.5.0 y el autor indica que las tablas de benchmarks, velocidades y documentacion de release estan pendientes de confirmacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (texto + proyector de vision ViT de 50 capas); detalles internos no disponibles |
| Parametros totales | 30B (modelo base); metadatos del Hub indican 2.772.159.744 parametros en pesos |
| Parametros activos | no disponible |
| Longitud de contexto | 65.536 tokens en el ejemplo de arranque (`--context 65536`) |
| Tipos de cuantizacion | TQT4 (~4,34 bpw), TQT3-Mix (~3,60 bpw), TQT3-3090 (~3,44 bpw), TQT3 (~3,39 bpw); proyector vision BF16; borradores Q8_0 y Q4_0 |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache-2.0, sujeta a los terminos del modelo base |
| Formato de pesos | GGUF (libreria `gguf`) |

Ficheros incluidos:

| Fichero | Rol | Tamano (GB) | Notas |
|---|---|---:|---|
| `Muse-Glimmer-1.5-30B-TQT4.gguf` | Modelo de texto (~4,34 bpw) | 15,12 | Recomendado para GPU de 24 GB y para DFlash2 |
| `Muse-Glimmer-1.5-30B-TQT3-Mix.gguf` | Modelo de texto (~3,60 bpw) | 12,52 | Mezcla equilibrada TQT3/TQT4 |
| `Muse-Glimmer-1.5-30B-TQT3-3090.gguf` | Modelo de texto (~3,44 bpw) | 11,97 | Cabe en presupuesto de pesos de 12 GB |
| `Muse-Glimmer-1.5-30B-TQT3.gguf` | Modelo de texto (~3,39 bpw) | 11,80 | Cuantizacion TQT3 mas pequena |
| `Muse-Glimmer-1.5-30B-mmproj-BF16.gguf` | ViT de 50 capas + proyector | 3,85 | Codificador de vision (`--mmproj`) |
| `Muse-Glimmer-1.5-30B-assistant-Q8_0.gguf` | Borrador DFlash2 (Q8_0) | 2,95 | Borrador especulativo recomendado (`-md`) |
| `Muse-Glimmer-1.5-30B-assistant-Q4_0.gguf` | Borrador DFlash2 (Q4_0) | 1,56 | Borrador especulativo compacto (`-md`) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base mas alla de que es un modelo multimodal de tipo image-text-to-text con un codificador de vision ViT de 50 capas y proyector asociado. El paquete TQ no modifica la arquitectura: solo aplica cuantizacion de pesos en formato TurboQuant TQT v2 y anade componentes auxiliares.

Los componentes tecnicos destacables de esta distribucion son tres. Primero, la cuantizacion TQT v2, que permite comprimir el modelo de texto de 30B a ficheros de entre 11,80 y 15,12 GB segun el nivel de bits por peso. Segundo, el proyector multimodal `--mmproj` en BF16, que habilita la entrada de imagenes. Tercero, los borradores DFlash2 con `block_size=16` para decodificacion especulativa, que se cargan con la opcion `-md` y permiten al runtime proponer tokens candidatos para acelerar la generacion. No se han publicado datos sobre tokens de entrenamiento, composicion del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto en ingles con ventana de contexto de 65.536 tokens.
- Comprension de imagenes y texto (pipeline image-text-to-text) mediante el proyector de vision ViT de 50 capas.
- Razonamiento de contexto largo, segun la etiqueta `long-context` del repositorio.
- Decodificacion especulativa mediante borradores DFlash2 (`block_size=16`), orientada a reducir la latencia de generacion.
- Soporte de cuantizacion de cache KV (`-ctk q8_0 -ctv q8_0` en el ejemplo de arranque).
- No hay informacion disponible sobre tool calling, function calling, modo de razonamiento explicito ni capacidades de audio.

## Casos de uso

- Analisis de documentos con imagenes: el modelo puede recibir capturas, diagramas o paginas escaneadas junto con texto y responder preguntas sobre ellos, aprovechando el proyector de vision y el contexto de 65.536 tokens para documentos extensos.
- Asistentes de soporte tecnico con historial largo: la ventana de contexto permite mantener conversaciones multi-turno con mucho historial acumulado sin truncar, y la decodificacion especulativa reduce la latencia percibida.
- Procesamiento de informes visuales en lote: con el fichero TQT3-3090 (11,97 GB) se puede desplegar en una GPU de 12 GB para clasificar o resumir imagenes y texto en pipelines internos.
- Generacion asistida sobre capturas de pantalla: el modelo puede describir interfaces, extraer texto de imagenes y responder preguntas sobre el contenido visual en herramientas de documentacion o QA.
- Despliegue en estaciones de trabajo con GPU de 24 GB: el fichero TQT4 (15,12 GB) mas el proyector BF16 (3,85 GB) y un borrador Q4_0 (1,56 GB) suman unos 20,5 GB de pesos, lo que permite ejecutar el modelo completo con vision y especulacion en una sola tarjeta.
- Evaluacion de cuantizaciones: el paquete ofrece cuatro niveles TQT y dos borradores, lo que permite comparar calidad y velocidad en un mismo entorno tqLLM antes de fijar una configuracion de produccion.
- Investigacion sobre decodificacion especulativa: los borradores DFlash2 con `block_size=16` permiten medir el impacto de la especulacion en throughput y aceptacion de tokens sobre un modelo multimodal de 30B.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explicitamente que las tablas verificadas de calidad, KV de contexto largo (`bf16` / `q8_0` / `q4_0`), multi-GPU y throughput en NVIDIA CUDA y Apple Silicon Metal/MLX estan pendientes de confirmacion con el lanzamiento de tqLLM 3.5.0.

## Requisitos de hardware

- VRAM estimada para inferencia (solo pesos de texto): entre 11,80 GB (TQT3) y 15,12 GB (TQT4).
- Con vision: anadir 3,85 GB del proyector BF16.
- Con decodificacion especulativa: anadir 1,56 GB (borrador Q4_0) o 2,95 GB (borrador Q8_0).
- Configuracion completa recomendada (TQT4 + mmproj + borrador Q8_0): unos 21,9 GB de pesos, mas cache KV.
- GPU de 12 GB: viable con TQT3-3090 o TQT3 en modo solo texto; con vision y borrador el presupuesto se supera.
- GPU de 24 GB: configuracion recomendada por el autor para TQT4 con calidad y DFlash2.
- GPU de datacenter (A100, H100): soportadas segun el autor, aunque las tablas de rendimiento multi-GPU estan pendientes de confirmacion.
- Apple Silicon: el autor menciona soporte Metal/MLX, sin cifras publicadas.
- Opciones de despliegue: tqLLM 3.5.0 o superior mediante `tqserve`; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; el autor remite a la auditoria de tqLLM 3.5.0.

Ejemplo de arranque documentado:

```bash
tqserve \
  --model Muse-Glimmer-1.5-30B-TQT4.gguf \
  -md Muse-Glimmer-1.5-30B-assistant-Q8_0.gguf \
  --mmproj Muse-Glimmer-1.5-30B-mmproj-BF16.gguf \
  --context 65536 -ctk q8_0 -ctv q8_0 \
  --host 0.0.0.0 --port 8080
```

## Comparativa con modelos similares

No se dispone de datos de rendimiento del modelo base ni de las cuantizaciones, por lo que no es posible una comparativa cuantitativa. A nivel de formato y despliegue, la comparativa estructural es la siguiente:

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-TQ (TQT4) | 30B | 65.536 | GGUF TQT | Apache-2.0 | Multimodal, requiere tqLLM 3.5.0+ |
| Muse-Glimmer-1.5-30B (base) | 30B | no disponible | safetensors (presumible) | Apache-2.0 | Modelo original de meta-models |
| Muse-Glimmer-1.5-30B-assistant | no disponible | no disponible | no disponible | Apache-2.0 | Borrador DFlash2 para especulacion |

No se identifican en la informacion proporcionada modelos alternativos comparables de otros autores.

## Limitaciones y advertencias

- Los pesos se publicaron antes del lanzamiento de tqLLM 3.5.0; el autor advierte de que benchmarks, velocidades y documentacion de release estan pendientes de confirmacion. No se recomienda su uso en produccion sin validacion propia.
- Solo soporta ingles (`en`); no hay informacion sobre otros idiomas.
- Requiere el runtime tqLLM 3.5.0 o superior; no se documenta compatibilidad con llama.cpp, Ollama, vLLM ni otros motores GGUF.
- El modelo base es de meta-models y la licencia Apache-2.0 esta sujeta a los terminos y politica de uso de ese modelo base; conviene revisar dichos terminos antes de uso comercial.
- No hay datos publicados sobre sesgos, tasa de alucinacion ni comportamiento en contexto largo mas alla de la etiqueta `long-context`.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin historial de validacion por la comunidad.
- El tamano del repo (59,8 GB) incluye todos los ficheros; descargar solo los necesarios para la configuracion elegida.
- La cuantizacion TQT3 a ~3,39 bpw implica una perdida de calidad frente a TQT4 no cuantificada en la informacion disponible.
- La decodificacion especulativa anade VRAM y requiere cargar un borrador adicional; su beneficio real de velocidad no esta medido en la documentacion disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/YTan2000/Muse-Glimmer-1.5-30B-TQ
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Modelo asistente (borrador): https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-assistant
- Runtime tqLLM: https://github.com/turbo-tan/tqllm

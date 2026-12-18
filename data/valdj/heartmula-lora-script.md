# valdj/Heartmula-LORA-Script

## Resumen

Heartmula-LORA-Script es un repositorio de scripts publicado por el usuario valdj en Hugging Face, no un modelo con pesos. Contiene un script de entrenamiento LoRA de un solo archivo para ajustar el modelo base HeartMuLa-oss-3B (generacion de musica a partir de texto) sobre un dataset musical propio, junto con una aplicacion Gradio para comparar en modo A/B el modelo base frente al adaptador LoRA entrenado, usando la misma semilla y las mismas etiquetas y letra.

El proyecto es no oficial y no esta afiliado a los autores de HeartMuLa. Se distribuye bajo licencia Apache-2.0 para los scripts; los pesos del modelo base y la libreria `heartlib` tienen sus propias licencias. El interes practico esta en que documenta una receta concreta de fine-tuning LoRA sobre un modelo de generacion musical de 3B parametros con cuantizacion en 8 codebooks, incluyendo cacheo de texto y de tokens de audio para reducir el uso de VRAM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (adaptador LoRA sobre el modelo base HeartMuLa-oss-3B; el README no detalla la arquitectura del backbone) |
| Parametros totales | No disponible (el modelo base se denomina HeartMuLa-oss-3B, 3B segun el nombre; el adaptador LoRA usa r=16, alpha=32) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible (MAX_SEQ_LENGTH por defecto 512, que cubre prefijo de texto + frames de audio; MAX_TEXT_LEN 3024) |
| Tipos de cuantizacion | No disponible (el entrenamiento usa bf16 para los pesos base; los pesos LoRA se mantienen en fp32) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 (scripts); modelo base y `heartlib` con licencias propias |
| Formato de pesos | No contiene pesos; el adaptador se guarda como `lora_adapter.pt` (diccionario de `torch.save` con `state` y `metadata`) |

## Arquitectura y entrenamiento

El repositorio no describe la arquitectura interna del modelo base HeartMuLa-oss-3B. Lo que si detalla es el procedimiento de fine-tuning: se entrenan tokens de audio pre-tokenizados con 8 codebooks (forma `[T, 8]` o `[8, T]`), de modo que el codec no se carga durante el entrenamiento y la VRAM queda libre para el modelo. Las etiquetas y la letra se tokenizan una vez en archivos `.npy` (`TEXT_CACHE`) y se anteponen a la secuencia de audio como prefijo de condicionamiento; la cache se construye automaticamente en la primera ejecucion.

El LoRA se aplica a `q_proj`, `v_proj` y `output_proj` tanto en el backbone como en el decoder, con r=16 y alpha=32 por defecto, y los pesos LoRA se mantienen en fp32. Las capas `codebook0_head`, `audio_head` y `projection` se entrenan junto con el LoRA a una tasa de aprendizaje menor (LR_LORA 5e-4, LR_HEAD 5e-5). Los pesos base se ejecutan en bf16 y la perdida es la suma de entropia cruzada sobre el codebook 0 y sobre los codebooks 1 a 7. El adaptador se guarda en `lora_adapter.pt` tras cada epoca y al pulsar Ctrl+C, con copia de seguridad y reanudacion automatica si ya existe uno.

## Capacidades

- Generacion de musica a partir de texto (pipeline `text-to-audio`), condicionada por etiquetas y letra.
- Fine-tuning LoRA sobre datos musicales propios mediante un script de un solo archivo.
- Cacheo de texto (etiquetas y letra) y de tokens de audio para reducir el uso de memoria durante el entrenamiento.
- Entrenamiento con gradient checkpointing opcional para entornos con VRAM limitada.
- Reanudacion de entrenamiento con guardado incremental del adaptador.
- Inferencia y comparacion A/B base frente a LoRA en una interfaz Gradio, con la misma semilla.
- Control de la escala del adaptador LoRA (0.0 a 1.5).
- Modo "strict recall" con muestreo casi greedy (cfg 1.0, temperatura 0.15, top-k 5) para reproducir los datos de entrenamiento; con el desactivado, cfg 1.5, temperatura 1.0 y top-k 50.
- No incluye tool calling, agentes, vision, audio de entrada ni capacidades multilingues documentadas.

## Casos de uso

- Creacion de un adaptador de estilo musical propio: entrenar el LoRA sobre un catalogo de pistas con etiquetas y letra para que el modelo base genere musica con el estilo del dataset, usando el cacheo de texto para no repetir la tokenizacion en cada epoca.
- Prototipado rapido de generacion de musica en local: con BATCH_SIZE 1 y gradient checkpointing opcional, se puede ajustar el modelo en una unica GPU NVIDIA con soporte bf16 y comparar resultados en la interfaz Gradio.
- Evaluacion A/B de adaptadores: la aplicacion Gradio genera una pista con el modelo base y otra con el LoRA usando la misma semilla, lo que permite medir de forma controlada el efecto del fine-tuning.
- Ajuste fino de un modelo de generacion musical para un genero concreto: el script permite entrenar sobre pistas etiquetadas (por ejemplo, "pop, female vocal, upbeat") y evaluar el grado de fidelidad con el modo strict recall.
- Integracion en un flujo de trabajo de investigacion sobre generacion de audio: el formato de adaptador `lora_adapter.pt` con `state` y `metadata` permite inspeccionar los pesos LoRA y las capas objetivo.
- Generacion de pistas con letra y etiquetas como prefijo de condicionamiento: el script antepone la letra y las etiquetas tokenizadas a la secuencia de audio, lo que permite controlar el contenido vocal y el estilo de la pista generada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- GPU NVIDIA con CUDA y soporte bf16 (requisito explicito del README).
- VRAM estimada: no disponible. El README no indica cifras; recomienda activar `USE_GRADIENT_CHECKPOINTING` si se agota la VRAM.
- Entrenamiento en una sola GPU, con BATCH_SIZE 1 por defecto y MAX_SEQ_LENGTH 512.
- Modelo base de 3B parametros en bf16, mas los pesos LoRA en fp32 y las capas de cabeza entrenables; el codec no se carga durante el entrenamiento.
- Despliegue: no se documentan opciones como vLLM, llama.cpp, Ollama o TGI; la inferencia se realiza con la aplicacion Gradio incluida (`gradio_heartmula_bf16.py`) en `http://127.0.0.1:7861`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de generacion musical ni datos de rendimiento de alternativas.

## Limitaciones y advertencias

- El repositorio contiene solo scripts, no pesos del modelo; es necesario descargar HeartMuLa-oss-3B, HeartCodec-oss, `tokenizer.json` y `gen_config.json`, ademas de `heartlib`.
- Las rutas estan codificadas en estilo Windows y deben editarse antes de ejecutar (`CANDIDATES`, `DATASET_PATH`, `TAGS_DIR`, `LYRICS_DIR`, `TEXT_CACHE_DIR`, `BACKUP_DIR`).
- Entrenamiento en una sola GPU y con batch size 1 por defecto.
- No se incluyen datos de entrenamiento; solo debe usarse musica sobre la que se tengan derechos.
- Con datasets pequenos y muchas epocas (EPOCHS por defecto 50), el modelo tiende a memorizar las pistas de entrenamiento.
- El adaptador se carga con `weights_only=False`, por lo que solo deben cargarse adaptadores de fuentes de confianza.
- Proyecto no oficial, no afiliado a los autores de HeartMuLa; las licencias del modelo base y de `heartlib` deben verificarse por separado.
- No hay informacion sobre sesgos, riesgo de alucinacion, idiomas soportados ni calidad de la generacion musical.
- No se documentan capacidades de tool calling, agentes ni multimodalidad.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/valdj/Heartmula-LORA-Script
- Modelo base: https://huggingface.co/HeartMuLa/HeartMuLa-oss-3B
- Codigo fuente de HeartMuLa (`heartlib`): https://github.com/HeartMuLa

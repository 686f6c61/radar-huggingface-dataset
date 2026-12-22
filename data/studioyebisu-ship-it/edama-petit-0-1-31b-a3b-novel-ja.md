# StudioYebisu-ship-it/edama-petit-0.1-31b-a3b-novel-ja

## Resumen
`edama-petit-0.1-31b-a3b-novel-ja` es un ajuste fino LoRA, fusionado en BF16, del modelo base `third-intelligence/edama-petit-0.1-31b-a3b`, orientado a la escritura de novela en japones. Lo publica el usuario `StudioYebisu-ship-it` bajo licencia Apache 2.0 y esta pensado para generacion de texto creativo en japones (`ja`) y, de forma secundaria, en ingles (`en`).

El modelo base es un hibrido de 52 capas que combina Mamba-2, atencion y un MoE de 128 expertos, con 31,2 B de parametros totales y 3,2 B activos por token, implementado con `NemotronHForCausalLM`. El ajuste se realizo con LoRA (`r=64`, `alpha=128`, 93 modulos, 45,4 M de parametros entrenados, un 0,145 % del total) sobre secuencias de hasta 3072 tokens, y la fusion se hizo en FP32 con volcado a BF16.

Su relevancia practica radica en que mejora de forma medible el comportamiento del modelo base en tareas de narrativa japonesa: segun la model card, la longitud media del texto generado pasa de 616,7 a 1288,0 caracteres (2,09x), el razonamiento interno (etiquetas think) pasa de estar en ingles a redactarse integramente en japones, y desaparecen artefactos como caracteres chinos simplificados o fugas de texto en ingles. El repositorio distribuye ademas el adaptador LoRA independiente y codigo de inferencia de bajo consumo de VRAM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida Mamba-2 + atencion + MoE de 128 expertos, 52 capas (`NemotronHForCausalLM`) |
| Parametros totales | 31,2 B (31.269.676.480) |
| Parametros activos | 3,2 B |
| Longitud de contexto | 8192 tokens en la configuracion de despliegue indicada (`--max-model-len 8192`); entrenamiento LoRA con `max_seq_len=3072` |
| Tipos de cuantizacion | BF16 (este repo); GGUF `Q8_0` en repositorio hermano; versiones ternarias, MXFP4 y W4A8 en repositorios de la familia roleplay |
| Idiomas soportados | Japones (`ja`) e ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16, 12 shards, `58,34 GiB`) + adaptador PEFT LoRA (`adapters/edama-novel-ja-lora/`) |

## Arquitectura y entrenamiento
El modelo hereda la arquitectura del base: un transformer hibrido de 52 capas que intercala Mamba-2, atencion y capas MoE con 128 expertos, con 31,2 B de parametros totales y 3,2 B activos. Esa combinacion reduce el coste de inferencia frente a un denso equivalente y mantiene capacidad de modelado de secuencias largas gracias al componente de espacio de estados.

El ajuste fino se realizo con LoRA (`r=64`, `alpha=128`, `dropout=0.05`, `max_seq_len=3072`) sobre los modulos `in_proj`, `q_proj`, `k_proj`, `v_proj`, `o_proj`, `up_proj` y `down_proj`, alcanzando 93 modulos y 45.436.928 parametros entrenables (0,145 % del total). La perdida de validacion baja de 2,8721 (perplejidad 17,67) en el paso 0 a 1,2984 (perplejidad 3,66) en el paso 200, que es el mejor checkpoint. La fusion se hizo en FP32 con volcado a BF16: 12 shards, 93/93 tensores modificados, `unmatched_keys=0`, delta de Frobenius medio 1,0697 y maximo 2,4460. La diferencia de logits entre el adaptador PEFT y el modelo fusionado es de 0,069687 de media y 3,398438 de maximo en tres sondas. No se detalla la composicion del dataset de ajuste ni si hubo RLHF o DPO.

## Capacidades
- Generacion de texto narrativo largo en japones: novela pura, fantasia, fantasia oscura, misterio juvenil, novela historica y steampunk.
- Modo de razonamiento con etiquetas think, que en este ajuste se redacta en japones de forma consistente (100 % en las pruebas de la model card).
- Escritura multi-turno con continuidad argumental, aunque con caveats de repeticion en turnos largos.
- Generacion en ingles como idioma secundario.
- Capacidad conversacional y formato de chat mediante `chat_template.jinja`.
- Inferencia con `transformers` (`experts_implementation="grouped_mm"`, `attn_implementation="sdpa"`) y con vLLM.
- No se documentan capacidades de vision, audio, tool calling ni uso de agentes en la informacion disponible.

## Casos de uso
- Generacion de novelas por capitulos en japones: el modelo produce textos de unos 1288 caracteres de media por turno, frente a 616,7 del base, lo que reduce el numero de iteraciones necesarias para completar escenas.
- Continuacion de manuscritos con continuidad de personajes: el ajuste mantiene el registro narrativo en japones y evita fugas al ingles en turnos sucesivos, aunque conviene usar `repetition_penalty` en continuaciones largas.
- Escritura de ficcion por generos concretos: la model card valida seis generos distintos (novela pura, fantasia, fantasia oscura, misterio, historica, steampunk) con el mismo prompt y semilla, lo que permite usarlo como generador de borradores por genero.
- Prototipado de asistente editorial: con 8192 tokens de contexto en vLLM puede recibir sinopsis, fichas de personaje y capitulos previos para generar propuestas de trama.
- Generacion de dialogos y escenas de rol narrativo en japones: el modelo base ya esta orientado a conversacion y el ajuste refuerza el estilo literario.
- Investigacion sobre ajuste LoRA de arquitecturas hibridas Mamba-2 + MoE: el repositorio incluye el adaptador PEFT, `training_metrics.json`, `merge_manifest.json` y comparativas de logits antes y despues de la fusion, utiles para reproducir el proceso.
- Despliegue en entornos con VRAM limitada mediante el kit incluido: `kit/src/edama_ft/*.py` aporta codigo de inferencia INT4 para MoE pensado para GPUs de 16 GB o mas.

## Benchmarks y rendimiento
La model card no publica benchmarks estandar (MMLU, HumanEval, GSM8K). Aporta una comparativa de generacion real entre el modelo base y el ajustado, con BF16 en una sola GPU, misma semilla y `temperature=0.7, top_p=0.95, top_k=20`, sobre seis generos:

| Metrica | Base | novel-ja |
|---|---:|---:|
| Longitud media del texto (caracteres) | 616,7 | 1288,0 (2,09x) |
| Proporcion de japones en etiquetas think | 0,0 (notas en ingles) | 1,0 (100 % japones) |
| Finalizacion correcta de frase (/6) | 6 | 4 |
| Diversidad media de bigramas | 0,8042 | 0,5743 |
| Caracteres corruptos / fugas de herramienta | 0 / 0 | 0 / 0 |
| Velocidad media de generacion (tok/s) | 13,31 | 10,53 |

En validacion, la perplejidad pasa de 17,67 (paso 0) a 3,66 (paso 200).

## Requisitos de hardware
- VRAM para BF16: el checkpoint completo ocupa 58,34 GiB en 12 shards, por lo que requiere del orden de 60-64 GB de VRAM para cargar pesos mas cache KV; encaja en A100 80 GB, H100 80 GB o dos GPUs de 40 GB con reparto.
- GGUF `Q8_0`: 30,92 GiB (8,51 bpw) en el repositorio hermano `edama-petit-0.1-31b-a3b-novel-ja-gguf`, apto para GPUs de 40 GB o para Colab con llama.cpp.
- Cuantizaciones de la familia roleplay (no aplicables directamente a este ajuste): ternaria `TQ2_0` de 9,55 GiB, `MXFP4_MOE` de 16,39 GiB, `Q4_0` de 16,55 GiB y PyTorch `W4A8` de 17,97 GiB con soporte declarado en T4 de 15 GiB.
- El kit incluido (`kit/`) aporta inferencia INT4 para MoE para entornos de 16 GB o mas de VRAM.
- No cabe en GPUs de consumo de 24 GB en BF16; con cuantizaciones de 4 bits o inferiores de la familia si seria viable en RTX 4090 o similares.
- Despliegue: vLLM (`vllm serve ... --dtype bfloat16 --max-model-len 8192`), `transformers` con `device_map`, llama.cpp para GGUF y Google Colab con los notebooks enlazados.
- Rendimiento observado en la comparativa: 10,53 tok/s en BF16 en una sola GPU (frente a 13,31 tok/s del base en las mismas condiciones). No se publican cifras de throughput por lote.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `edama-petit-0.1-31b-a3b-novel-ja` | 31,2 B totales / 3,2 B activos | 8192 en despliegue | Novela japonesa | Apache 2.0 | HF, GGUF Q8_0, kit de inferencia |
| `third-intelligence/edama-petit-0.1-31b-a3b` (base) | 31,2 B / 3,2 B activos | no disponible | Proposito general, japones e ingles | no disponible en la informacion | HF |
| `edama-petit-0.1-31b-a3b-roleplay-character-lora-kit-ja` | 31,2 B / 3,2 B activos | no disponible | Rol y personajes | Apache 2.0 (segun la familia) | HF, BF16 + kit |
| `edama-petit-0.1-31b-a3b-roleplay-ja-gguf` | 31,2 B / 3,2 B activos | no disponible | Rol, cuantizado | Apache 2.0 (segun la familia) | HF, GGUF en 4 variantes |

Frente al base, el ajuste gana en longitud de texto (2,09x), coherencia idiomatica del razonamiento y eliminacion de artefactos, pero pierde diversidad de bigramas (0,5743 frente a 0,8042) y velocidad (10,53 frente a 13,31 tok/s). Frente a los repositorios de la familia roleplay, este es el unico orientado a novela y el unico con GGUF `Q8_0` como cuantizacion recomendada para escritura.

## Limitaciones y advertencias
- Dos de seis generaciones de la comparativa no terminaron la frase de forma completa (corte cerca del limite de longitud del turno) y en el segundo turno de una serie de dos se produjo repeticion del texto del primer turno.
- La diversidad de bigramas cae respecto al base, lo que sugiere menor variedad lexica en textos largos.
- No se documentan sesgos concretos, pero el modelo esta entrenado solo en japones e ingles y su uso fuera de esos idiomas no esta garantizado.
- Riesgo de alucinacion no evaluado en la informacion disponible; al ser un modelo de ficcion, no debe usarse como fuente factual.
- La ventana de entrenamiento del LoRA es de 3072 tokens; el despliegue con 8192 depende de la configuracion de vLLM y no hay evaluacion publicada a esa longitud.
- El recuento de parametros aparece marcado como no verificado en la ficha de Hugging Face.
- Licencia Apache 2.0: permite uso comercial con atribucion y sin restricciones copyleft, pero conviene revisar la licencia del modelo base `third-intelligence/edama-petit-0.1-31b-a3b`, no disponible en la informacion proporcionada.
- El repositorio tiene 0 descargas y 1 like en el momento de la consulta, por lo que no hay validacion independiente de la comunidad.
- Para continuaciones largas se recomienda combinar `repetition_penalty` con ajuste de prompt, segun la propia model card.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/StudioYebisu-ship-it/edama-petit-0.1-31b-a3b-novel-ja
- Modelo base: https://huggingface.co/third-intelligence/edama-petit-0.1-31b-a3b
- GGUF `Q8_0` de novela: https://huggingface.co/StudioYebisu-ship-it/edama-petit-0.1-31b-a3b-novel-ja-gguf
- Notebook Colab del GGUF: https://colab.research.google.com/huggingface/StudioYebisu-ship-it/edama-petit-0.1-31b-a3b-novel-ja-gguf/blob/main/colab/edama_quantized_colab_ja.ipynb
- Repositorio roleplay con kit: https://huggingface.co/StudioYebisu-ship-it/edama-petit-0.1-31b-a3b-roleplay-character-lora-kit-ja
- Notebook Colab de comparativa base vs ajuste: https://colab.research.google.com/huggingface/StudioYebisu-ship-it/edama-petit-0.1-31b-a3b-roleplay-character-lora-kit-ja/blob/main/kit/colab/edama_base_vs_ft_showcase.ipynb
- GGUF de roleplay: https://huggingface.co/StudioYebisu-ship-it/edama-petit-0.1-31b-a3b-roleplay-ja-gguf
- Version PyTorch W4A8 de roleplay: https://huggingface.co/StudioYebisu-ship-it/edama-petit-0.1-31b-a3b-roleplay-ja-w4a8
- Version ternaria de roleplay: https://huggingface.co/StudioYebisu-ship-it/edama-petit-0.1-31b-a3b-roleplay-ja-ternary

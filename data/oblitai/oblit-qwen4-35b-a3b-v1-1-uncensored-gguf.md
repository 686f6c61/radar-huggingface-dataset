# oblitai/Oblit-Qwen4-35B-A3B-v1.1-Uncensored-GGUF

## Resumen

Oblit-Qwen4-35B-A3B-v1.1-Uncensored-GGUF es una cuantización GGUF de la familia Qwen4-35B-A3B (modelo base de Qwen) realizada por el usuario oblitai, con las capas de rechazo (refusals) eliminadas. Se trata de un modelo de mezcla de expertos (MoE) multimodal que acepta imagen y texto y genera texto, orientado a ejecución local con llama.cpp, Ollama y LM Studio. El repositorio ofrece 7 cuantizaciones de 3 a 8 bits, junto con el proyector multimodal (`mmproj`) y la cabecera MTP de aceleración por decodificación especulativa.

El problema que resuelve es disponer de una versión "abliterada" del modelo base para casos de uso donde las negativas del modelo original resultan restrictivas, manteniendo la arquitectura MoE y el soporte de imágenes. La versión v1.1 incorpora los pesos actualizados el 8 de diciembre de 2026 y un conjunto de artefactos empaquetados (mmproj BF16 y MTP en Q8_0/BF16) que permiten ejecutar inferencia multimodal y especulativa con llama.cpp a partir de la versión b13602.

Su relevancia actual radica en la combinación de tres factores: ejecución en GPU de consumo (a partir de 16 GB de VRAM con descarga parcial de expertos), soporte multimodal nativo en formato GGUF y una licencia Apache-2.0 heredada del modelo base. El repo acumula 32.047 descargas y 280,3 GB de tamaño total.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) multimodal, con cabecera MTP para decodificación especulativa; detalles internos (número de capas, tipo de atención, dimensiones) no disponibles |
| Parametros totales | 55.518.065.792 (metadatos del Hub); el nombre comercial indica 35B-A3B |
| Parametros activos | 3B (según la denominación A3B; no confirmado en la información proporcionada) |
| Longitud de contexto | No disponible en la model card; los ejemplos de ejecución usan `-c 32768` |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M, IQ4_XS, Q3_K_M, IQ3_XXS (7 tamaños, de 3 a 8 bits); mmproj en BF16; MTP en Q8_0 y BF16 |
| Idiomas soportados | Inglés (en) y chino (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp, Ollama, LM Studio); pesos completos BF16 safetensors en el repositorio oblitai/Oblit-35B-A3B-v1.1 |

## Arquitectura y entrenamiento

La información disponible confirma que el modelo es una variante MoE con capacidad multimodal (pipeline `image-text-to-text`), derivada de Qwen/Qwen4-35B-A3B mediante cuantización (relación `quantized`). El autor etiqueta el proceso como "abliterated", "decensored" y "heretic", lo que indica una modificación de los pesos orientada a eliminar los patrones de negativa del modelo original; el procedimiento exacto no está documentado en la información proporcionada. No se detallan el número de tokens de entrenamiento, la composición del dataset ni si se aplicó RLHF o DPO adicional.

Del material disponible se deduce que la arquitectura incluye dos componentes auxiliares empaquetados junto a los pesos principales: un proyector multimodal (`mmproj-Oblit-Qwen4-35B-A3B-v1.1-Uncensored-BF16.gguf`, 0,9 GB) y una cabecera MTP (`mtp-Oblit-Qwen4-35B-A3B-v1.1-Uncensored-Q8_0.gguf`, 2,0 GB, y versión BF16 de 3,8 GB) orientada a decodificación especulativa. El autor indica que el proceso de abliteración no afectó a ninguno de los dos artefactos. También se menciona que Qwen4 dispone de una "tabla de palabras" de unos 20.000 millones de números que llama.cpp lee desde disco, de modo que no ocupa VRAM, aunque sí penaliza con un disco lento.

## Capacidades

- Generación de texto y razonamiento conversacional (etiqueta `reasoning`).
- Comprensión multimodal imagen-texto (pipeline `image-text-to-text`, mediante el proyector `mmproj` BF16).
- Capacidad de "modo thinking" presumiblemente vinculada a la etiqueta `reasoning`; no se detalla en la información proporcionada.
- Decodificación especulativa mediante la cabecera MTP proporcionada por Qwen.
- Ejecución con llama.cpp (b13602), Ollama y LM Studio.
- Compatibilidad con clientes tipo OpenAI a través del servicio `api.oblit.ai` (modelo `oblit-35b`), según la model card.
- Idiomas: inglés y chino.
- No se documenta soporte de tool calling, function calling ni uso agéntico en la información disponible.

## Casos de uso

- **Asistente multimodal local en escritorio**: el modelo acepta imágenes y texto mediante el archivo `mmproj`; en una GPU de 24 GB con IQ4_XS (19,5 GB en tarjeta) cabe holgadamente y permite describir capturas, leer documentos escaneados o responder preguntas sobre diagramas sin salir del equipo.
- **Generación de texto sin filtros en entornos de investigación**: para estudios de sesgos, red teaming o evaluación de alineamiento, la versión abliterada permite observar el comportamiento del modelo base cuando se eliminan las negativas, comparando contra Qwen4-35B-A3B original.
- **Despliegue local con Ollama**: `ollama run hf.co/oblitai/Oblit-Qwen4-35B-A3B-v1.1-U...` permite levantar el modelo con un solo comando, útil para prototipado rápido y pruebas ad hoc de aplicaciones conversacionales.
- **Servidor de chat con llama-server**: `llama-server -m ... --mmproj ... -c 32768` publica una página web en `http://localhost:8080`; adecuado para entornos internos de una PYME que necesiten un asistente multimodal sin depender de API de terceros.
- **Aceleración por decodificación especulativa en producción local**: la inclusión de la cabecera MTP Q8_0 (2,0 GB) permite, con llama.cpp b13602, predecir varios tokens por paso y aumentar el throughput en tareas de generación larga (resúmenes, redacción técnica).
- **Hosting de inferencia con pago en SOL**: la model card describe un modo "host" para ofrecer el modelo a terceros en tarjetas NVIDIA de 16 GB o más, retribuido en criptomoneda; útil para operadores que quieren monetizar capacidad de cómputo sobrante.
- **Uso vía API compatible con OpenAI**: el endpoint `https://api.oblit.ai/v1` (clave gratuita de 50 peticiones/día, luego 0,08 USD/Mtok entrada y 0,40 USD/Mtok salida) permite integrar el modelo en aplicaciones sin gestionar hardware.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

Los únicos datos de rendimiento medidos que aparecen en la model card son de velocidad de generación, no de calidad:

| Escenario | Configuración | Tokens/segundo |
|---|---|---|
| RTX 5080, 16 GB, ~23 GB de memoria libre | IQ4_XS con `--moe-cache-fit -lm mmap` | 117 a 140 (preguntas variadas); 163 a 166 (pregunta repetida) |
| Servidor Xeon E5-2680 v4 x2 (2016), PCIe 3.0, RTX 5070 Ti, 23 GB libres | IQ4_XS con flags | 49 a 105 (20 preguntas distintas; mínimo 59) |
| Mismo servidor con 14 GB libres | IQ4_XS | 12 a 82 (mediana 52) |

Nota del autor: con `IQ4_XS` y las banderas indicadas, la calidad percibida fue equivalente a `Q4_K_M` con 2 GB más de margen para contexto.

## Requisitos de hardware

- **VRAM según cuantización (columna "on the card", sin la tabla de palabras de Qwen4)**:
  - Q8_0: 37,6 GB (archive 59,4 GB) — requiere GPU de 48 GB.
  - Q6_K: 29,2 GB (archive 51,0 GB) — GPU de 32 GB.
  - Q5_K_M: 25,4 GB (archive 40,8 GB) — GPU de 32 GB.
  - Q4_K_M: 21,9 GB (archive 36,0 GB) — GPU de 24 GB.
  - IQ4_XS: 19,5 GB (archive 31,0 GB) — GPU de 24 GB, recomendado por el autor.
  - Q3_K_M: 17,5 GB (archive 29,0 GB) — GPU de 20 GB.
  - IQ3_XXS: 14,4 GB (archive 25,9 GB) — GPU de 16 GB, advertido como "claramente más débil".
- **Overhead adicional**: 1,3 GB para 32.000 tokens de contexto y un usuario; +1,1 GB si se usa la parte de imagen (`mmproj`).
- **GPUs recomendadas**: 48 GB para Q8_0 (A100 80GB, H100, RTX 6000 Ada); 24 GB para Q4_K_M/IQ4_XS (RTX 4090, RTX 3090, L4/L40S según disponibilidad); 16 GB para IQ3_XXS (RTX 5080, RTX 4080, RTX 4060 Ti 16GB). En tarjetas de 16 GB con ~23 GB de RAM libre, usar `--moe-cache-fit -lm mmap`; llama.cpp descarga expertos a memoria del sistema y sigue funcionando, con la penalización de rendimiento mostrada en la tabla anterior.
- **Opciones de despliegue**: llama.cpp (b13602 o versión compatible con Qwen4), `llama-server`, Ollama (`ollama run hf.co/...`), LM Studio. No hay indicación de soporte vLLM/TGI en la model card.
- **Disco**: conviene SSD/NVMe rápido; la tabla de palabras (~20.000 millones de entradas) se lee desde disco durante la inferencia.
- No se documenta latencia de primer token ni throughput en cuanto a tokens/s prefill en la información disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Oblit-Qwen4-35B-A3B-v1.1-Uncensored-GGUF | 55,5 B totales (A3B activos según nombre) | No disponible (ejemplo con 32k) | Solo velocidad: 117–166 tok/s en RTX 5080 con IQ4_XS | Apache-2.0 | Hugging Face, llama.cpp, Ollama |
| Qwen/Qwen4-35B-A3B (base) | 35B/A3B (según nombre) | No disponible | No disponible | Apache-2.0 | Hugging Face |
| oblitai/Oblit-35B-A3B-v1.1 (pesos BF16 safetensors, drafter incluido) | Igual que base | No disponible | No disponible | Apache-2.0 | Hugging Face |
| oblitai/Oblit-Qwen4-35B-A3B-v1.1-Uncensored-Basalt (NVFP4 para RTX 50) | Igual que base | No disponible | No disponible | Apache-2.0 | Hugging Face |

No se dispone en la información proporcionada de otros modelos comparables de la misma categoría con datos numéricos para contrastar.

## Limitaciones y advertencias

- **Filtro ausente**: la model card indica explícitamente que los archivos locales no tienen filtro de contenido, mientras que el servicio alojado `api.oblit.ai` aplica un filtro de frases sobre contenido sexual con menores. En despliegues propios es responsabilidad del operador implementar moderación.
- **Naturaleza "abliterada"**: eliminar las negativas puede degradar la utilidad del modelo en tareas que dependen de la calibración de rechazo (cooperación con moderación, cumplimiento de políticas). En producción conviene validar comportamiento en casos límite.
- **Contexto efectivo**: el repositorio sugiere `-c 32768` en los ejemplos, pero la longitud máxima nativa del modelo base no está documentada en la información proporcionada.
- **Idiomas**: solo inglés y chino; no hay evidencia de rendimiento en castellano.
- **Riesgo de alucinación**: no se han publicado benchmarks de exactitud (MMLU, HumanEval, GSM8K, etc.); no es posible cuantificar la tasa de alucinación.
- **Requisitos de disco**: la tabla de palabras de Qwen4 (~20.000 millones de números) se lee desde disco durante la inferencia; con discos lentos el rendimiento cae notablemente.
- **Memoria host**: sin `-lm mmap`, los expertos no cargados en GPU ocupan ~17 GB de RAM de forma permanente; el autor advierte de OOM con 18 GB libres.
- **Cuantizaciones bajas**: IQ3_XXS está etiquetado como "claramente más débil"; no se recomienda para tareas sensibles a calidad.
- **Licencia**: Apache-2.0, permisiva para uso comercial. No obstante, el modelo base pertenece a Qwen; conviene revisar la licencia de Qwen/Qwen4-35B-A3B enlazada en la model card.
- **Versión de llama.cpp**: requiere una build compatible con Qwen4 (probada con b13602); versiones anteriores pueden no cargar el modelo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/oblitai/Oblit-Qwen4-35B-A3B-v1.1-Uncensored-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Pesos completos BF16 safetensors (drafter incluido): https://huggingface.co/oblitai/Oblit-35B-A3B-v1.1
- Versión NVFP4 para RTX 50 ("Basalt"): https://huggingface.co/oblitai/Oblit-Qwen4-35B-A3B-v1.1-Uncensored-Basalt
- Chat en navegador: https://oblit.ai/chat y https://huggingface.co/spaces/oblitai/uncensored-chat
- API compatible con OpenAI: https://api.oblit.ai/v1 (clave gratuita en https://oblit.ai/api)
- Hosting con pago en SOL: https://oblit.ai/host
- Mediciones de VRAM (16 GB y 24 GB) con IQ4_XS: https://oblit.ai/qwen4-35b-vram
- Mediciones de `--moe-cache-fit`: https://oblit.ai/moe-cache-fit
- Repositorio llama.cpp: https://github.com/ggml-org/llama.cpp
- Ollama: https://ollama.com
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/main/LICENSE

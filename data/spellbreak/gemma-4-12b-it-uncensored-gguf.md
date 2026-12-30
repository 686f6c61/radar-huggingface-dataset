# spellbreak/gemma-4-12B-it-uncensored-GGUF

## Resumen

`spellbreak/gemma-4-12B-it-uncensored-GGUF` es un repositorio de cuantizaciones GGUF del modelo `spellbreak/gemma-4-12B-it-uncensored`, un fine-tune "sin censura" (uncensored) de `google/gemma-4-12B-it` realizado mediante una edición de solo atención (attention-only) sobre 184 proyecciones de atención. Lo publica el usuario spellbreak y está pensado para su uso con llama.cpp, Ollama y LM Studio, incluyendo un proyector multimodal (`mmproj-BF16.gguf`) para visión y audio.

El modelo base es Gemma 4 12B en su variante instruct y viene etiquetado como *any-to-any* y multimodal, con un LoRA F16 independiente y varias cuantizaciones calibradas con matriz de importancia (imatrix). La propuesta es ofrecer una versión con las salvaguardas reducidas manteniendo el comportamiento del modelo original en el resto de tareas, preservando las proyecciones de atención editadas en `Q8_0` para que la cuantización de bajo bit no degrade la edición.

Es relevante ahora porque combina tres tendencias activas: modelos Gemma 4 de 12B con contexto multimodal nativo, el ecosistema GGUF/llama.cpp para despliegue local, y la técnica de calibración imatrix para mantener calidad en cuantizaciones de 4 y 3 bits. Con más de 20.000 descargas desde su creación el 16 de diciembre de 2026, hay demanda real de variantes locales sin restricciones de contenido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer "attention-only" (edición de 184 proyecciones de atención sobre `google/gemma-4-12B-it`); la arquitectura exacta del modelo base no se detalla en la información disponible |
| Parametros totales | 12B (según el nombre del modelo; recuento sin verificar por la plataforma) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M, IQ4_XS, Q3_K_M, IQ3_M |
| Idiomas soportados | inglés (etiquetado `en` en la model card y en los tags) |
| Licencia | Apache 2.0, sujeta a la Gemma 4 License de Google |
| Formato de pesos | GGUF (llama.cpp); también BF16, FP8 y NVFP4 en repos separados |

Tamaños de los archivos principales en GGUF:

| Archivo | Tamano | Descripcion |
|---|---:|---|
| `gemma-4-12B-it-uncensored-Q8_0.gguf` | 11,80 GiB | Cuantización de 8 bits casi sin pérdida |
| `gemma-4-12B-it-uncensored-Q6_K.gguf` | 9,66 GiB | 6 bits con imatrix |
| `gemma-4-12B-it-uncensored-Q5_K_M.gguf` | 8,78 GiB | 5 bits con imatrix |
| `gemma-4-12B-it-uncensored-Q4_K_M.gguf` | 7,96 GiB | 4 bits con imatrix (probado con `llama-server`) |
| `gemma-4-12B-it-uncensored-IQ4_XS.gguf` | 7,37 GiB | 4 bits compacta con imatrix |
| `gemma-4-12B-it-uncensored-Q3_K_M.gguf` | 6,94 GiB | 3 bits con imatrix (probado con `llama-server`) |
| `gemma-4-12B-it-uncensored-IQ3_M.gguf` | 6,61 GiB | 3 bits compacta con imatrix (probado con `llama-server`) |
| `mmproj-BF16.gguf` | 167 MiB | Proyector multimodal de visión y audio |
| `gemma-4-12B-it-uncensored-lora-F16.gguf` | 81 MiB | Adaptador LoRA F16 independiente |
| `gemma-4-12B-it-uncensored-imatrix.gguf` | 14 MiB | Matriz de importancia de calibración |

El tamaño total del repositorio es de 112,9 GB.

## Arquitectura y entrenamiento

El modelo es un fine-tune del базе `google/gemma-4-12B-it` (revisión `43c9d014b231474fa7212dbb48a762566c2b255d`) en el que se han editado 184 proyecciones de atención para reducir las salvaguardas de contenido, según describe la model card en el repositorio del autor. La edición es "attention-only", lo que sugiere que las capas MLP y el resto de la red permanecen idénticas al modelo original. Los detalles del entrenamiento (tokens, número de pasos, datos) no están disponibles en la información proporcionada.

Todas las cuantizaciones por debajo de 8 bits (`Q6_K`, `Q5_K_M`, `Q4_K_M`, `IQ4_XS`, `Q3_K_M`, `IQ3_M`) han sido calibradas con una matriz de importancia (imatrix) construida con un formato de chat (`eaddario/imatrix-calibration`) y compiladas con `--protect-edited`, que fuerza las 184 proyecciones de atención editadas a `Q8_0`. Esta protección busca que la cuantización de bajo bit no destruya la característica de "sin censura" introducida por el fine-tune.

Se proporciona además un proyector multimodal BF16 para visión y audio, lo que alinea con la etiqueta `any-to-any` del repositorio (compatible con el pipeline multimodal del modelo base). El modelo permítete etiquetas think de razonamiento, según los tags, aunque no hay ejemplos de su uso en la información disponible.

## Capacidades

- Generación de texto conversacional en inglés con encuadre de chat.
- Capacidades multimodales (visión y audio) si se sirve con el proyector `mmproj-BF16.gguf`.
- Razonamiento (modo thinking mediante etiquetas think, presente en los tags).
- Edición "uncensored": no aplica las salvaguardas habituales del modelo Gemma 4 en las proyecciones de atención editadas.
- Compatibilidad con `llama.cpp` (`llama-server`), Ollama y LM Studio mediante GGUF.
- Integración con el LoRA F16 independiente si se necesita aplicar la edición sobre el modelo base.
- Etiquetado como `endpoints_compatible`, apto para despliegues que consumen endpoints compatibles.

## Casos de uso

- **Despliegue local en portátil o estación de trabajo**: el modelo cabe en 8-12 GiB de VRAM con cuantizaciones `Q4_K_M` o `Q5_K_M`, por lo que puede ejecutarse en GPUs de consumo como RTX 4060 Ti/4070/4080/4090 con `llama.cpp` u Ollama. Útil para prototipado sin conexión.
- **Generación de contenido sin filtros**: aplicaciones creativas, de escritura o de análisis de contenido sensible donde las salvaguardas estándar de Gemma 4 rechazarían la petición. Es el propósito declarado del fine-tune.
- **Asistentes multimodales con entrada de imagen y audio**: con el `mmproj-BF16.gguf` se habilitan entradas de imagen y audio en la misma tubería de `llama.cpp`, útil para transcripción o descripción de contenido.
- **Investigación sobre salvaguardas y alineamiento**: el repositorio incluye el LoRA F16 y la imatrix, lo que permite estudiar cómo la edición de 184 proyecciones afecta al comportamiento del modelo y comparar con el Gemma 4 base en los benchmarks del repositorio BF16.
- **Fine-tuning posterior sobre GGUF/LoRA**: al ofrecer el adaptador LoRA en F16 independiente, se puede aplicar la edición sobre el modelo original o combinarla con adaptadores propios mediante `llama.cpp`.
- **Pipelines de CI/CD de despliegue local**: las cuantizaciones `Q4_K_M`, `Q3_K_M` e `IQ3_M` han sido probadas con `llama-server`, por lo que sirven como base para pruebas automatizadas de generación en infraestructura sin GPU de data center.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card remite al repositorio BF16 (`spellbreak/gemma-4-12B-it-uncensored`) para benchmarks completos, pero no se han incluido en la información proporcionada.

## Requisitos de hardware

- **VRAM estimada para inferencia**: depende de la cuantización. Los archivos GGUF van de 6,61 GiB (`IQ3_M`) a 11,80 GiB (`Q8_0`). Añadir el proyector `mmproj-BF16.gguf` (167 MiB) si se usa multimodal. Hay que sumar el buffer de contexto KV cache según la longitud de contexto configurada.
- **Opciones de cuantización recomendadas para consumo**: `Q4_K_M` (7,96 GiB) o `IQ4_XS` (7,37 GiB) caben en GPUs consumer con 8-10 GiB de VRAM (RTX 4060 Ti, RTX 3070 Ti, RTX 4070). Para GPUs de 12 GiB o más (RTX 3060 12 GB, RTX 4070 Ti, RTX 4080), `Q5_K_M` o `Q6_K` son viables.
- **GPU recomendadas para mayor precisión**: `Q8_0` (11,80 GiB) requiere al menos 16 GiB de VRAM (RTX 4080, RTX 4090, A5000). Para despliegue en servidor, A100, H100, L40S o RTX 4090 son adecuadas.
- **Opciones de despliegue**: `llama.cpp` (`llama-server`), Ollama, LM Studio. Para BF16/FP8/NVFP4 se dispone de repos separados destinados a vLLM en GPUs Ada/Hopper/Blackwell.
- **Latencia y throughput**: no disponibles en la información proporcionada.
- **Consejo de arranque de la model card**: usar `-fit on` para que `llama-server` ajuste el mayor contexto posible a la VRAM disponible, con muestreo `temperature=1.0`, `top_p=0.95`, `top_k=64`.

## Comparativa con modelos similares

No se dispone de datos de benchmarks en la información proporcionada para comparar numéricamente con alternativas. En cuanto a disponibilidad y formato:

| Modelo | Parametros | Contexto | Licencia | Formatos | Notas |
|---|---|---|---|---|---|
| `spellbreak/gemma-4-12B-it-uncensored-GGUF` | 12B | no disponible | Apache 2.0 (sujeta a Gemma 4 License) | GGUF | This repo, uncensored |
| `spellbreak/gemma-4-12B-it-uncensored` | 12B | no disponible | Apache 2.0 (sujeta a Gemma 4 License) | BF16 + PEFT LoRA | Fuente del fine-tune, benchmarks completos |
| `spellbreak/gemma-4-12B-it-uncensored-FP8` | 12B | no disponible | Apache 2.0 (sujeta a Gemma 4 License) | FP8 | Para vLLM en Ada/Hopper/Blackwell |
| `spellbreak/gemma-4-12B-it-uncensored-NVFP4` | 12B | no disponible | Apache 2.0 (sujeta a Gemma 4 License) | NVFP4 | Para vLLM en GPUs Blackwell |
| `google/gemma-4-12B-it` | 12B | no disponible | Gemma 4 License | BF16 (y GGUF de terceros) | Modelo base con salvaguardas |

## Limitaciones y advertencias

- **Riesgo de contenido**: el propósito del modelo es eliminar las salvaguardas de Gemma 4, por lo que puede generar contenido que el modelo base rechazaría. Esto implica riesgos legales y de seguridad según el contexto de uso.
- **Licencia**: aunque el repositorio declara Apache 2.0, la licencia remite a la Gemma 4 License de Google (`https://ai.google.dev/gemma/docs/gemma_4_license`), que debe revisarse antes de uso comercial. Las restricciones de uso aceptable de Gemma 4 pueden seguir aplicando.
- **Idioma**: solo se etiqueta inglés (`en`); el rendimiento en castellano u otros idiomas no está documentado.
- **Longitud de contexto**: no está documentada en la información disponible; hay que consultar la model card del repositorio BF16 para confirmar el máximo.
- **Recuento de parámetros sin verificar**: la plataforma advierte de que el recuento de parámetros es "sin verificar" y que no se debe inferir tamaño de pesos ni VRAM a partir de él. Los tamaños de archivo GGUF indicados sí son datos objetivos.
- **Sesgos**: no se han documentado sesgos específicos del fine-tune; el modelo base gemma-4-12B-it tiene los sesgos propios de su dataset de entrenamiento (no disponible aquí).
- **Alucinaciones**: al ser un modelo de 12B de propósito general, presenta riesgo de alucinación; no se han publicado métricas de fiabilidad.
- **Calidad de cuantizaciones bajas**: aunque las proyecciones de atención editadas se preservan a `Q8_0`, la cuantización de 3 bits (`Q3_K_M`, `IQ3_M`) degrada el resto de pesos; para uso crítico, preferir `Q4_K_M` o superior.
- **Cobertura multimodal**: el proyector `mmproj-BF16.gguf` está separado del GGUF principal; hay que cargarlo explícitamente (`--mmproj`) para visión y audio.
- **No se han publicado benchmarks** en el repositorio GGUF; para validar calidad hay que recurrir al repo BF16 o ejecutar evaluaciones propias.

## Enlaces

- [Repositorio en Hugging Face: spellbreak/gemma-4-12B-it-uncensored-GGUF](https://huggingface.co/spellbreak/gemma-4-12B-it-uncensored-GGUF)
- [Modelo base: google/gemma-4-12B-it](https://huggingface.co/google/gemma-4-12B-it)
- [Repositorio BF16 del fine-tune: spellbreak/gemma-4-12B-it-uncensored](https://huggingface.co/spellbreak/gemma-4-12B-it-uncensored)
- [Repositorio FP8](https://huggingface.co/spellbreak/gemma-4-12B-it-uncensored-FP8)
- [Repositorio NVFP4](https://huggingface.co/spellbreak/gemma-4-12B-it-uncensored-NVFP4)
- [Gemma 4 License](https://ai.google.dev/gemma/docs/gemma_4_license)
- [Dataset de calibración imatrix: eaddario/imatrix-calibration](https://huggingface.co/eaddario/imatrix-calibration)
- [llama.cpp](https://github.com/ggml-org/llama.cpp)
- [Ollama](https://ollama.com/)
- [LM Studio](https://lmstudio.ai/)

Nota: las búsquedas web devuelven resultados sobre el videojuego "Spellbreak" (Proletariat), sin relación con este modelo. El identificador `spellbreak` en Hugging Face corresponde a un usuario distinto del estudio del juego.

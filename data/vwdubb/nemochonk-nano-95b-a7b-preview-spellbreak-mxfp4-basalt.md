# vwdubb/NemoChonk-Nano-95B-A7B-Preview-Spellbreak-MXFP4-Basalt

## Resumen

NemoChonk-Nano-95B-A7B-Preview-Spellbreak-MXFP4-Basalt es un empaquetado en formato `.basalt` del modelo `spellbreak/NemoChonk-Nano-95B-A7B-Preview-uncensored`, un fine-tune de tipo attention-only sobre el modelo base `mistralai/NemoChonk-Nano-95B-A7B-Preview`. El autor del paquete es el usuario de Hugging Face `vwdubb`, que ha utilizado el conversor oficial de Basalt (engine v0.10.0) para generar un archivo único de 59,2 GB con los pesos cuantizados en MXFP4 y las tensiones densas en MXFP8/BF16/F32, verificado byte a byte contra el checkpoint original.

Se trata de un modelo de arquitectura MoE (mixture of experts) con 95.000 millones de parámetros totales y 7.000 millones activos, heredado de la arquitectura `mistral5` de Mistral AI. Incluye un codificador de visión Pixtral, borradores MTP (multi-token prediction) para decodificación especulativa y soporte de contexto extenso. El fine-tune de Spellbreak actualiza únicamente 160 proyecciones de atención en 40 capas, dejando intactos los 60.701 tensores restantes (expertos MXFP4, expertos compartidos, routers, encoder de visión, embeddings y normas).

El modelo resulta relevante para desarrolladores que necesitan un MoE grande con parámetros activos reducidos (7B), capacidades multimodales (visión) y un contexto declarado de hasta 1.048.576 tokens, empaquetado en un formato unificado (`.basalt`) que simplifica el despliegue con el motor Basalt. Su etiqueta "uncensored" indica que el fine-tune ha relajado las restricciones de rechazo típicas del modelo base, orientándose a usos de investigación y generación sin filtros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mistral 5 (transformer MoE con atención únicamente; encoder de visión Pixtral; borradores MTP) |
| Parametros totales | 95.000 millones (95B) |
| Parametros activos | 7.000 millones (A7B) |
| Longitud de contexto | Hasta 1.048.576 tokens (según model card) |
| Tipos de cuantizacion | MXFP4 (expertos enrutados), MXFP8/BF16/F32 (tensores densos); caché KV en FP8 nativo o INT8 |
| Idiomas soportados | No disponible |
| Licencia | Mistral 5 Ecosystem Open-Weight License (heredada del modelo base) |
| Formato de pesos | `.basalt` (formato propietario del motor Basalt, engine ≥ 0.10.0) |
| Tamaño del archivo | 59.214.119.854 bytes (59,2 GB) |
| SHA-256 | `9001913c41514ccbe030245560745762d7d21fdbef4e028475b6b59acc85f631` |
| Modelo base | `spellbreak/NemoChonk-Nano-95B-A7B-Preview-uncensored` (fine-tune sobre `mistralai/NemoChonk-Nano-95B-A7B-Preview`) |
| Librería | basalt |
| Descargas | 12.086 |
| Likes | 1 |

## Arquitectura y entrenamiento

La arquitectura subyacente es `mistral5`, un transformer MoE con 40 capas de atención, 512 expertos enrutados por capa MoE, expertos compartidos y routers. El modelo incluye un encoder de visión Pixtral que permite entrada multimodal (imágenes) y borradores MTP integrados en la propia release para decodificación especulativa sin necesidad de drafter externo.

El fine-tune de Spellbreak es de tipo attention-only: solo se actualizaron las 160 proyecciones de atención (`wq`, `wk`, `wv`, `wo` en 40 capas). El resto de los 60.701 tensores son idénticos bit a bit al modelo upstream. No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicó RLHF o DPO. El paquete Basalt se generó con `convert.py` (engine v0.10.0) y se verificó con `--verify`: todas las secciones SHA-256 coinciden, 1.048 tensores gguf comparados byte a byte y 49.627.004.928 bytes de expertos replicados del release original.

## Capacidades

- Generación de texto en modo conversacional con contexto declarado de hasta 1.048.576 tokens.
- Razonamiento configurable mediante esfuerzos `low`, `high` y `max` (etiquetas think gestionadas por el motor).
- Entrada multimodal de imágenes mediante el encoder de visión Pixtral (`--vision dynamic`).
- Decodificación especulativa con borradores MTP integrados en el propio paquete.
- Modo "uncensored": fine-tune que relaja los rechazos del modelo base (orientado a investigación y generación sin filtros).
- Parámetros de muestreo recomendados: temperatura 1,0, top_p 1,0, min_p 0,005.
- Soporte de tool calling, agentes y multi-step reasoning: no disponible en la información proporcionada.

## Casos de uso

- Investigación sobre modelos "uncensored": el modelo permite estudiar el comportamiento de un MoE de 95B con restricciones de rechazo relajadas sin partir del modelo base completo, útil para análisis de alineación y evaluación de sesgos.
- Análisis de documentos extensos: el contexto declarado de hasta 1.048.576 tokens permite procesar libros, contratos o bases de código completas en una sola pasada, con cuantización MXFP4 que reduce la huella de memoria de los expertos.
- Procesamiento multimodal de capturas y diagramas: el encoder Pixtral integrado permite pasar imágenes junto a texto para descripción, extracción de información o preguntas sobre documentos visuales.
- Despliegue experimental con Basalt: el formato `.basalt` unifica pesos, tokenizer, layout de expertos y metadatos en un solo archivo, simplificando el arranque con `basalt serve --model` en una GPU o en modo `--gpu-mode split`.
- Generación de texto con decodificación especulativa: los borradores MTP incluidos en el paquete permiten reducir la latencia en generación autoregresiva sin configurar un drafter separado.
- Evaluación comparativa de cuantizaciones: al mantener los expertos MXFP4 bit a bit frente al release, sirve como referencia para medir el impacto de cuantizar las tensiones densas en MXFP8/BF16/F32.
- Prototipado de asistentes conversacionales de contexto largo: los modos de esfuerzo de razonamiento (`low`/`high`/`max`) permiten ajustar el coste computacional según la tarea.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo pesa 59,2 GB (46,2 GiB de expertos MXFP4 + 8,9 GiB de tensores densos gguf); se requiere una GPU con al menos ~60 GB de VRAM para cargar el modelo completo en una sola tarjeta, más memoria para la caché KV (FP8 nativo o INT8).
- GPU recomendadas: H100 (80 GB) o A100 (80 GB) para carga en una sola tarjeta; GPUs de 40-48 GB podrían funcionar con `--gpu-mode split` repartiendo capas entre varias tarjetas (no se especifica el mínimo exacto).
- Cabe en GPU consumer: no de forma completa; el tamaño del archivo (59,2 GB) supera la VRAM de RTX 4090 (24 GB) y RTX 3090 (24 GB). No se indica soporte para descarga parcial a CPU.
- Opciones de despliegue: motor Basalt ≥ 0.10.0 (`basalt serve --model ...`, con opciones `--gpu-mode split`, `--vision dynamic` y `--kv-cache fp8|int8`). No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Activos | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-Preview-Spellbreak-MXFP4-Basalt | 95B | 7B | 1.048.576 | Mistral 5 Ecosystem Open-Weight | `.basalt` (MXFP4 + MXFP8/BF16/F32) | Hugging Face, 12.086 descargas |
| spellbreak/NemoChonk-Nano-95B-A7B-Preview-uncensored | 95B | 7B | No disponible | Mistral 5 Ecosystem Open-Weight (heredada) | Checkpoint nativo Mistral | Hugging Face |
| mistralai/NemoChonk-Nano-95B-A7B-Preview | 95B | 7B | No disponible | Mistral 5 Ecosystem Open-Weight | Checkpoint nativo Mistral | Hugging Face |

No se dispone de datos de rendimiento (benchmarks) para comparar el comportamiento empírico entre estas variantes.

## Limitaciones y advertencias

- Licencia "Mistral 5 Ecosystem Open-Weight License": restringe usos comerciales según los términos del archivo `LICENSE.md` incluido; es necesario revisar las condiciones antes de producción.
- El fine-tune "uncensored" relaja los filtros de rechazo del modelo base; puede generar contenido sensible, ofensivo o inapropiado y no es apto para aplicaciones orientadas al público sin salvaguardas adicionales.
- Riesgo de alucinación inherente a modelos de lenguaje de este tamaño y a la cuantización MXFP4 de los expertos; no se han publicado evaluaciones de fidelidad.
- Idiomas soportados no declarados: no se puede asumir cobertura multilingüe más allá de lo que herede el modelo base.
- Contexto de 1.048.576 tokens declarado, pero no se han publicado mediciones de degradación de calidad en contextos largos.
- Formato `.basalt` propietario: requiere el motor Basalt ≥ 0.10.0 y no es directamente compatible con herramientas estándar (vLLM, llama.cpp, Ollama, TGI).
- No afiliado a Spellbreak ni a Mistral AI.
- El paquete solo actualiza 160 proyecciones de atención respecto al base de Spellbreak; las mejoras del fine-tune pueden ser limitadas fuera de tareas de atención/conversación.
- Verificación de integridad disponible (SHA-256 del archivo y verificación byte a byte de secciones), pero no se han publicado pruebas de calidad de salida.

## Enlaces

- Hugging Face: https://huggingface.co/vwdubb/NemoChonk-Nano-95B-A7B-Preview-Spellbreak-MXFP4-Basalt
- Modelo base (Spellbreak): https://huggingface.co/spellbreak/NemoChonk-Nano-95B-A7B-Preview-uncensored
- Modelo upstream (Mistral AI): https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Repositorio del motor Basalt: https://github.com/jesdga95/basalt
- Licencia: LICENSE.md incluido en el repositorio de Hugging Face

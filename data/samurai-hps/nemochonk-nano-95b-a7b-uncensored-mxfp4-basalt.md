# samurai-hps/NemoChonk-Nano-95B-A7B-Uncensored-MXFP4-Basalt

## Resumen

NemoChonk-Nano-95B-A7B-Uncensored-MXFP4-Basalt es un paquete de pesos cuantizados en formato nativo Basalt del checkpoint OpenUncensored/NemoChonk-Nano-95B-A7B-Uncensored, una variante de Mistral 5 Nano Preview (95,2B parámetros totales, 6,7B activos) a la que se han eliminado los mecanismos de rechazo mediante ablación direccional. Lo publica el usuario samurai-hps y está pensado para ejecutarse en una única GPU NVIDIA Blackwell, manteniendo los expertos enrutados en RAM del sistema.

El modelo es un transformer de mezcla de expertos (MoE) con capacidad de predicción multi-token (MTP) y una torre de visión Pixtral de 30 capas incluida en el paquete, aunque la entrada de imagen no está habilitada ni probada en esta conversión. La conversión parte directamente de los safetensors consolidados, sin pasar por GGUF: los expertos enrutados conservan sus valores MXFP4 originales (nibbles E2M1 y escalas E8M0) sin recuantizar, las proyecciones se almacenan en MXFP8 y los routers, proyecciones latentes, embeddings y la torre de visión permanecen en BF16.

Su relevancia es experimental: requiere una rama en borrador de Basalt (PR #3023, arquitectura `mistral5`) que no está fusionada ni publicada, y el paquete no carga en el fork `nemochonk`, en lectores GGUF ni en Transformers. Está orientado a pruebas de inferencia con contexto largo (hasta 262.144 tokens) y decodificación especulativa sobre hardware Blackwell.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Mistral 5 Nano Preview) con MTP y torre de visión Pixtral |
| Parametros totales | 95,2B |
| Parametros activos | 6,7B |
| Longitud de contexto | 262.144 tokens (configurado en el ejemplo de servidor) |
| Tipos de cuantizacion | MXFP4 (expertos enrutados), MXFP8 (proyecciones), BF16 (routers, embeddings, visión), F32 (norms, convoluciones, sesgos de router) |
| Idiomas soportados | no disponible |
| Licencia | mistral-5-ecosystem-open-weight-license |
| Formato de pesos | Basalt nativo (`.basalt`, 55,15 GiB); no compatible con GGUF ni safetensors estándar |

## Arquitectura y entrenamiento

El checkpoint base es Mistral 5 Nano Preview, un modelo MoE de 95,2B parámetros totales con 6,7B activos por token. Sobre él se aplicó ablación direccional para eliminar los rechazos (variante "uncensored/abliterated"). El paquete Basalt conserva los expertos enrutados en MXFP4 bit-exactos (46,2 GiB en blobs up-and-down), convierte las proyecciones a MXFP8 con un único redondeo desde BF16 e incluye el bloque MTP del release (`nextn_predict_layers = 1`, profundidad 3) para decodificación especulativa con `--spec 4` (ancla más tres borradores). El tokenizador es Tekken v15 con plantilla de chat, esfuerzo de razonamiento y herramientas del formato Mistral v15.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO en el checkpoint original. La innovación técnica destacable de este paquete es la integración de decodificación especulativa MTP y el soporte de KV en FP8 o INT8 dentro del motor Basalt, junto con la colocación híbrida de expertos (parte en VRAM, el resto en RAM fijada).

## Capacidades

- Generación de texto y razonamiento con niveles de esfuerzo configurables (`low`, `high`, `max`).
- Decodificación especulativa mediante MTP con hasta tres borradores por paso.
- Soporte de herramientas y formato de chat Mistral v15 (tools y reasoning effort).
- Compatibilidad con API OpenAI y Anthropic en el servidor Basalt (`/v1/chat/completions`, `/v1/messages`, `/v1/responses`).
- Contexto largo de hasta 262.144 tokens con KV en FP8 o INT8.
- Capacidad de visión presente en el paquete (torre Pixtral de 30 capas) pero no habilitada ni probada.
- Multilingüismo: no disponible (no se documentan idiomas soportados).
- Modo "uncensored": respuestas sin rechazos por ablación direccional.

## Casos de uso

- Resumen de documentos largos: con 262.144 tokens de contexto y KV en FP8, el modelo puede procesar informes extensos; en las pruebas del autor, un prompt de 16.161 tokens se prellenó a 7.183 tok/s y generó 591 tokens a 95,6 tok/s.
- Generación de código en pipelines locales: la prueba de una función Python para los primeros n primos obtuvo 136,1 tok/s con un 93% de borradores MTP aceptados, adecuado para asistentes de código en estación de trabajo.
- Asistentes conversacionales sin filtros: la variante uncensored permite desplegar chatbots con menos rechazos en dominios creativos o de investigación donde los filtros estándar resultan restrictivos.
- Evaluación de decodificación especulativa: el paquete sirve como banco de pruebas para medir la tasa de aceptación MTP en distintas cargas (78% en aritmética, 65% en texto multilingüe, 57% en resumen largo).
- Inferencia en una sola GPU de consumo: con 266 de 512 expertos por capa en una RTX 5090 y el resto en RAM fijada, permite ejecutar un MoE de 95B en hardware de escritorio.
- Servidor compatible con OpenAI/Anthropic: integración directa en aplicaciones existentes mediante los endpoints `/v1/chat/completions`, `/v1/messages` y `/v1/responses`.
- Investigación sobre ablación direccional: comparar el comportamiento del checkpoint uncensored frente al original en tareas de seguridad y alineación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la información disponible. El autor sí publica mediciones de inferencia en una RTX 5090 (32 GB, 575 W, PCIe 5.0 x16) con Ryzen 7 9800X3D, 96 GB de RAM, Windows 11, contexto de 262.144 tokens, KV FP8, MTP `--spec 4`, temperatura 0 y esfuerzo `low`:

| Petición | Tokens de prompt | Prefill (tok/s) | Tokens de salida | Decode (tok/s) | Borradores MTP aceptados |
|---|---:|---:|---:|---:|---:|
| Aritmética (17 × 23, "391") | 29 | — | 21 | 33,0 | 14/18 (78%) |
| Tres frases en portugués sobre MoE | 40 | — | 220 | 110,1 | 106/163 (65%) |
| Función Python, primeros n primos | 32 | — | 711 | 136,1 | 140/151 (93%) |
| Resumen de documento de 16K tokens | 16.161 | 7.183 | 591 | 95,6 | 301/524 (57%) |

Cada fila es una única petición sin repeticiones ni línea base emparejada. Una ejecución anterior con 131.072 tokens de contexto dio 121–159 tok/s (dato truncado en la model card).

## Requisitos de hardware

- VRAM: el paquete ocupa 55,15 GiB en disco; en ejecución, el autor colocó 266 de 512 expertos por capa en una GPU de 32 GB, con los 512 expertos con hogar en RAM fijada (unos 47,7 GiB).
- GPU recomendadas: NVIDIA Blackwell (RTX 50 series, SM 120); el autor probó en una RTX 5090 de 32 GB.
- GPU de consumo: sí, en RTX 5090 con 32 GB de VRAM y al menos 96 GB de RAM del sistema.
- Despliegue: motor Basalt (rama PR #3023, revisión `d2028fcb`), compilado con CMake/Ninja y CUDA 13.0; servidor integrado compatible con OpenAI y Anthropic. No es compatible con vLLM, llama.cpp, Ollama, TGI, GGUF ni Transformers.
- Latencia y throughput: decode entre 33 y 136 tok/s según la carga; prefill de 7.183 tok/s en un prompt de 16K tokens (ver tabla de benchmarks).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato / disponibilidad |
|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-Uncensored-MXFP4-Basalt | 95,2B totales / 6,7B activos | 262.144 | mistral-5-ecosystem-open-weight-license | Basalt nativo; requiere PR #3023 |
| OpenUncensored/NemoChonk-Nano-95B-A7B-Uncensored | 95,2B totales / 6,7B activos | no disponible | no disponible | Safetensors (checkpoint base) |
| Mistral 5 Nano Preview | 95,2B totales / 6,7B activos | no disponible | mistral-5-ecosystem-open-weight-license | Original del ecosistema Mistral |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Experimental: la arquitectura `mistral5` solo existe en el PR #3023 de Basalt, sin fusionar ni publicar; una revisión posterior puede cambiar el formato del paquete y exigir reconversión.
- El paquete no carga en el fork `nemochonk`, en lectores GGUF ni en Transformers.
- La ablación direccional elimina rechazos, lo que aumenta el riesgo de contenido dañino o inapropiado en producción; requiere filtros externos si se despliega de cara al público.
- La torre de visión está incluida pero la entrada de imagen no está habilitada ni probada (paridad de visión pendiente en PR #3023).
- Riesgo de alucinación no evaluado; no hay benchmarks publicados.
- Idiomas soportados no documentados; solo hay evidencia anecdótica de portugués e inglés.
- La licencia `mistral-5-ecosystem-open-weight-license` impone restricciones de uso comercial que deben revisarse en `LICENSE.md` antes de desplegar.
- El rendimiento medido corresponde a una única configuración (RTX 5090, Windows 11, CUDA 13.0) y a peticiones únicas sin repeticiones; no hay línea base emparejada.
- El contexto máximo de 262.144 tokens depende de KV en FP8 o INT8 y de suficiente RAM del sistema para los expertos.

## Enlaces

- Hugging Face: https://huggingface.co/samurai-hps/NemoChonk-Nano-95B-A7B-Uncensored-MXFP4-Basalt
- Checkpoint base: https://huggingface.co/OpenUncensored/NemoChonk-Nano-95B-A7B-Uncensored
- Revisión del checkpoint base: https://huggingface.co/OpenUncensored/NemoChonk-Nano-95B-A7B-Uncensored/tree/ebe02149e9b716be26b00563031bbeed35c69ba2
- Repositorio Basalt: https://github.com/jesdga95/basalt
- PR #3023 (soporte Mistral 5 Nano): https://github.com/jesdga95/basalt/pull/3023
- PR #3049 (detección de visión en servidor): https://github.com/jesdga95/basalt/pull/3049
- Commit de conversión: https://github.com/jesdga95/basalt/commit/d2028fcb863f09a668ece90dad193a2fd0f1f2c4

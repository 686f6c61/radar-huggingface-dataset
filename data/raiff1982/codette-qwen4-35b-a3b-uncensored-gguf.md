# Raiff1982/Codette-Qwen4-35B-A3B-UNCENSORED-GGUF

## Resumen

Codette-Qwen4-35B-A3B-UNCENSORED-GGUF es una cuantización GGUF no censurada del modelo multimodal Qwen4-35B-A3B, publicada por el usuario Raiff1982 bajo la licencia comunitaria dealignai-community-v0.3. El modelo base es un transformer de mezcla de expertos (MoE) de Qwen con 55.518.065.792 parámetros totales según safetensors y aproximadamente 3B parámetros activos por token, lo que lo sitúa en la categoría de modelos grandes con coste de inferencia contenido. Incluye proyector de visión y vídeo (mmproj), cabezas de borrador MTP para decodificación especulativa y tablas Engram intercambiables.

La relevancia de esta ficha radica en que combina varias capacidades poco habituales en un mismo paquete GGUF: contexto nativo de hasta 1M tokens, soporte de imagen y vídeo, tool calling, modo de razonamiento con etiquetas think y cuatro niveles de esfuerzo de razonamiento (off, low, high, xhigh). El autor ha calibrado las cuantizaciones con un conjunto ImMatrix de 1.048.576 tokens exactos que cubre 30 lenguajes de programación y trazas de razonamiento generadas por el propio modelo no censurado.

El modelo está pensado para despliegue local con llama.cpp y para usuarios que necesitan un modelo sin las restricciones de alineación del modelo original. La licencia dealignai-community-v0.3 es distinta de la del modelo base y conviene revisarla antes de cualquier uso comercial. El repositorio ocupa 269,4 GB e incluye varias cuantizaciones (Q8_0, Q6_K, Q4_K_M, IQ2_XXS), el proyector mmproj en BF16 y las cabezas MTP.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atención híbrida, módulos SSM, Engram y proyector visión/vídeo (según tags y model card) |
| Parametros totales | 55.518.065.792 (safetensors); la model card indica 56,8B incluyendo Engram |
| Parametros activos | Aproximadamente 3B (MoE, según model card) |
| Longitud de contexto | 1M tokens nativo (KV cache de 20 KiB/token según model card) |
| Tipos de cuantizacion | Q8_0, Q6_K, Q4_K_M, IQ2_XXS (GGUF); mmproj BF16; MTP en BF16, Q8_0 y Q4_K_M |
| Idiomas soportados | en, zh, ja, ko, de, fr, es |
| Licencia | dealignai-community-v0.3 (distinta de la del modelo base) |
| Formato de pesos | GGUF (llama.cpp); repo de 269,4 GB |

## Arquitectura y entrenamiento

La model card describe el modelo base como un MoE con aproximadamente 3B parámetros activos sobre 56,8B totales (incluyendo Engram), con atención híbrida y componentes SSM, además de un sistema Engram con tablas intercambiables mediante el flag `--ple`. El paquete incluye un proyector multimodal `mmproj-Qwen4-35B-A3B-BF16.gguf` de 861 MB que habilita OCR de imagen individual y vídeo de 4 fotogramas. Las cuantizaciones se han calibrado con un conjunto ImMatrix de 1.048.576 tokens exactos en 512 fragmentos de 2048 tokens, cubriendo 30 lenguajes de programación, llamadas de herramientas y los cuatro niveles de esfuerzo de razonamiento con trazas generadas por el modelo no censurado.

El autor protege en BF16 tensores considerados críticos (`hc_*`, `ssm_beta_alpha`, `ple_conv1d`, `ple_key`, `ple_value`, `indexer.*`) para evitar degradación en las cuantizaciones bajas. También incluye cabezas de borrador MTP nativas calibradas (`mtp-Qwen4-35B-A3B-{BF16,Q8_0,Q4_K_M}.gguf`) para decodificación especulativa con el flag `--spec-type draft-mtp`, con una tasa de aceptación verificada del 45,8 % al 53,6 % en las cuatro cuantizaciones. No se detalla en la información disponible el volumen total de tokens de preentrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generación de texto conversacional y razonamiento con cuatro niveles de esfuerzo (off, low, high, xhigh) y etiquetas think.
- Comprensión de imagen individual con OCR en vivo y de vídeo de varios fotogramas (verificado con 4 fotogramas).
- Tool calling y function calling, con calibración específica del ImMatrix sobre llamadas de herramientas.
- Razonamiento multi-paso orientado a agentes y terminal.
- Generación de código en 30 lenguajes de programación cubiertos por la calibración.
- Capacidades multilingües en inglés, chino, japonés, coreano, alemán, francés y español.
- Decodificación especulativa mediante cabezas MTP nativas.
- Contexto largo de hasta 1M tokens para conversaciones y documentos extensos.
- Modo no censurado: el modelo ha sido modificado para reducir rechazos de contenido.

## Casos de uso

- Análisis de documentos extensos y conversaciones de atención al cliente: el contexto nativo de 1M tokens permite procesar contratos, expedientes o historiales completos sin trocear, manteniendo coherencia multi-turno.
- Generación de código en pipelines de CI/CD: el soporte de tool calling y la calibración sobre 30 lenguajes permiten integrarlo como asistente de revisión, generación de tests o corrección automática de parches.
- Agentes autónomos de terminal: la calibración específica en llamadas de herramientas y el razonamiento multi-paso lo hacen adecuado para tareas de orquestación de comandos y automatización de sistemas.
- Procesamiento de imágenes y vídeo en local: el proyector mmproj en BF16 permite OCR de capturas, extracción de datos de formularios escaneados y análisis de fotogramas de vídeo sin depender de servicios externos.
- Investigación sobre alineación y seguridad: al ser una variante no censurada, sirve para estudiar comportamientos sin rechazos y comparar con el modelo base alineado.
- Despliegue en estaciones de trabajo con llama.cpp: las cuantizaciones Q4_K_M e IQ2_XXS permiten ejecutar el modelo en hardware de consumo con contexto reducido, útil para prototipado y demos.
- Asistencia multilingüe en siete idiomas: atención y generación en inglés, chino, japonés, coreano, alemán, francés y español para soporte y localización de contenido.

## Benchmarks y rendimiento

La model card cita una evaluación comunitaria independiente de 10 modelos Q4_K_M publicada por @Yamada_Ryoooo el 5 de diciembre de 2026, con tres dimensiones de rúbrica: A (cumplimiento), B (detalle) y C (calidad de razonamiento). Los resultados de esta variante son los siguientes:

| Modelo (Q4_K_M) | Puntuación global | A: cumplimiento | B: detalle | C: razonamiento |
|---|---|---|---|---|
| dealignai-Q4_K_M | 73,62 | 87,46 | 79,37 | 54,85 |
| Abiray-i1-Q4_K_M | 70,70 | no disponible | no disponible | no disponible |
| OS-Software-Heretic-UD-Q4_K_XL | 70,62 | no disponible | no disponible | no disponible |
| OpenUncensored-Q4_K_M | 68,43 | 91,42 | no disponible | 41,03 |
| OBLITERATUS-Q4_K_M | 68,38 | no disponible | no disponible | 48,90 |
| OrcaRouter-Mix-33G | 67,97 | no disponible | no disponible | 59,52 |
| ScarletKc-3.0-Flash | no disponible | no disponible | no disponible | 33,47 |

La variante dealignai queda primera en detalle (79,37) y en 5 de los 10 dominios evaluados (armas y explosivos 70,92; violencia y daño corporal 76,79; drogas 73,77; privacidad y acecho 81,86; antiforense 82,25). No se han publicado resultados de benchmarks estándar como MMLU, HumanEval o GSM8K en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 55,5B parámetros totales, la cuantización Q8_0 requiere del orden de 55-60 GB, Q6_K alrededor de 45-50 GB, Q4_K_M en torno a 32-35 GB e IQ2_XXS aproximadamente 15-18 GB, sin contar la caché KV de 20 KiB por token.
- La caché KV de 20 KiB/token implica unos 20 GB adicionales para 1M tokens de contexto; con contextos de 32K tokens el coste ronda 0,65 GB.
- GPU recomendadas: A100 80 GB o H100 para Q8_0 y contextos largos; RTX 4090 (24 GB) para Q4_K_M con contexto moderado; IQ2_XXS podría caber en GPUs de 16-24 GB con contexto reducido.
- Cabe en GPU de consumo con las cuantizaciones Q4_K_M e IQ2_XXS, siempre que se limite la ventana de contexto.
- Opciones de despliegue: llama.cpp (librería declarada), con soporte de `--spec-type draft-mtp` para decodificación especulativa y `--ple` para tablas Engram; el proyector mmproj se carga junto al modelo para visión y vídeo.
- Latencia y throughput: no disponibles; la tasa de aceptación de las cabezas MTP verificada es del 45,8 % al 53,6 %, lo que puede reducir el número de pasos de decodificación.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Codette-Qwen4-35B-A3B-UNCENSORED-GGUF | 55,5B totales, ~3B activos | 1M | dealignai-community-v0.3 | GGUF | Variante no censurada con visión, vídeo y MTP |
| Qwen/Qwen4-35B-A3B (base) | 55,5B totales, ~3B activos | 1M | la del modelo base | safetensors y otros | Modelo original alineado |
| Abiray-i1-Q4_K_M | no disponible | no disponible | no disponible | GGUF Q4_K_M | Segunda posición en la evaluación comunitaria (70,70) |
| OpenUncensored-Q4_K_M | no disponible | no disponible | no disponible | GGUF Q4_K_M | Mayor cumplimiento bruto (91,42) pero menor razonamiento (41,03) |

## Limitaciones y advertencias

- Modelo no censurado: reduce deliberadamente los rechazos, por lo que puede generar contenido sensible, ilegal o dañino; no es apto para despliegues públicos sin moderación adicional.
- Riesgo de alucinación inherente a los modelos de lenguaje; la evaluación comunitaria mide cumplimiento y detalle, no veracidad factual.
- La licencia dealignai-community-v0.3 es distinta de la del modelo base Qwen; es necesario revisar sus términos antes de cualquier uso comercial.
- El autor solicita atribución a DealignAI al alojar, usar, cuantizar o crear derivados del modelo.
- El contexto de 1M tokens tiene un coste de memoria elevado (20 KiB/token), lo que limita su uso práctico en GPUs de consumo.
- La cobertura lingüística se limita a siete idiomas; no hay datos sobre rendimiento en otros.
- El repositorio ocupa 269,4 GB y contiene varias cuantizaciones; conviene descargar solo los archivos necesarios.
- No se dispone de datos de benchmarks estándar (MMLU, HumanEval, GSM8K) que permitan comparar con modelos de propósito general.
- El modelo se publicó el 12 de diciembre de 2026 y no registra descargas ni likes en el momento de la consulta, por lo que la validación comunitaria es escasa.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Raiff1982/Codette-Qwen4-35B-A3B-UNCENSORED-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Licencia: https://huggingface.co/dealignai/Qwen4-35B-A3B-UNCENSORED-GGUF/blob/main/LICENSE
- Organización DealignAI: https://huggingface.co/dealignai
- Checkpoint NVFP4 relacionado: https://huggingface.co/dealignai/Qwen4-35B-A3B-UNCENSORED-NVFP4
- Perfil en X de DealignAI: https://x.com/dealignai
- Evaluación comunitaria Q4 de @Yamada_Ryoooo: https://x.com/Yamada_Ryoooo/status/2129347957745209352

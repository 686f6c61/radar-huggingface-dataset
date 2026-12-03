# veoaris/qwen3.5-4b-gguf

## Resumen

Qwen3.5-4B es un modelo de lenguaje de 4.205.751.296 parámetros desarrollado por Alibaba Cloud (equipo Qwen). Esta ficha describe la conversión a formato GGUF publicada por Veoaris bajo el identificador `veoaris/qwen3.5-4b-gguf`, una cuantización Q4_K_M de 3.129.409.888 bytes (aproximadamente 2,9 GiB) pensada para inferencia local con llama.cpp. El modelo resuelve el problema de ejecutar un LLM de tamaño medio en hardware de consumo sin enviar datos a servicios externos: el autor lo emplea en producción para responder preguntas sobre documentos y generar resúmenes íntegramente en el dispositivo.

La relevancia de esta publicación es doble. Por un lado, ofrece una receta de cuantización reproducible (versión concreta de llama.cpp, hash SHA-256 del archivo y asignación selectiva de precisión por tensor) que otros desarrolladores pueden auditar. Por otro, mantiene la licencia Apache 2.0 del modelo original, lo que permite uso comercial sin restricciones adicionales. El repositorio declara la etiqueta `endpoints_compatible`, lo que indica compatibilidad con la API de endpoints de Hugging Face.

No se dispone de información sobre la longitud de contexto, la composición del dataset de entrenamiento ni los resultados de benchmarks en la documentación proporcionada. Los parámetros totales sí constan en los metadatos del repositorio de safetensors del modelo base.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer con capas recurrentes (SSM) según los tensores `ssm_beta`, `ssm_alpha`, `ssm_out` citados en la model card; detalles completos no disponibles |
| Parámetros totales | 4.205.751.296 |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | Q4_K_M (4 bits, con atención y capas recurrentes en q8_0 y vocabulario en 4 bits) |
| Idiomas soportados | multilingüe (sin listado de idiomas concretos) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (`Qwen3.5-4B-Q4_K_M.gguf`) |

## Arquitectura y entrenamiento

La model card de la conversión identifica tensores propios de una arquitectura híbrida: además de los tensores de atención (`attn_q`, `attn_k`, `attn_v`, `attn_output`, `attn_gate`), la receta de cuantización menciona `ssm_beta`, `ssm_alpha` y `ssm_out`, lo que apunta a capas de espacio de estados (SSM) combinadas con atención. También se cita la existencia de pesos NextN, que la conversión descarta explícitamente con la opción `--no-mtp`; esto sugiere que el modelo original incorpora cabezas de predicción multi-token, una técnica de decodificación especulativa. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron fases de RLHF o DPO.

El proceso de conversión es reproducible y está documentado con precisión: se realizó con llama.cpp build `b12791` (commit `46ba8b7`), primero `convert_hf_to_gguf.py --outtype f16` y después `llama-quantize` con Q4_K_M, forzando q8_0 en los tensores de atención y en los parámetros SSM (`ssm_beta`, `ssm_alpha`, `ssm_out`) para preservar precisión en las capas más sensibles, y dejando el vocabulario en 4 bits. El archivo resultante tiene SHA-256 `6ba79a562d7ed1a3fa67c2205a73142d12da48b5ea579fdf9d44a324acddeb84`.

## Capacidades

- Generación de texto conversacional, según la etiqueta `conversational` del repositorio.
- Respuesta a preguntas sobre documentos (document QA), uso declarado por el autor en producción.
- Generación de resúmenes de texto.
- Soporte multilingüe, aunque sin listado explícito de idiomas.
- Inferencia totalmente local sin salida de datos del dispositivo.
- Compatibilidad con endpoints de Hugging Face (etiqueta `endpoints_compatible`).
- Soporte de tool calling: no disponible en la información proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la información proporcionada.
- Modo thinking, visión o audio: no disponible en la información proporcionada.

## Casos de uso

- Asistente de documentación interna: el modelo puede indexarse junto a una base vectorial y responder preguntas sobre manuales y políticas de empresa sin que los documentos abandonen la máquina, gracias a su ejecución local en GGUF.
- Resumen de actas y correos: con 4B parámetros y cuantización Q4_K_M, cabe en un portátil con GPU de consumo y permite resumir lotes de documentos por la noche sin coste de API.
- Procesamiento de datos sensibles en sectores regulados (sanidad, legal, banca): al no requerir conexión, evita transferencias de datos personales a terceros, un requisito habitual en RGPD.
- Prototipado rápido de aplicaciones conversacionales: la compatibilidad con llama.cpp y con endpoints de Hugging Face permite levantar un servidor local en minutos y migrar después a una instancia mayor del mismo modelo.
- Generación de texto multilingüe en aplicaciones de escritorio: útil para herramientas de escritura o traducción asistida que deban funcionar sin conexión.
- Filtrado y clasificación de texto en pipelines de datos: el modelo puede etiquetar o resumir registros en local antes de enviar solo los resultados agregados a un sistema central.
- Educación y experimentación: sirve como banco de pruebas para estudiar el efecto de la cuantización selectiva (q8_0 en atención y SSM) frente a una cuantización uniforme.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo GGUF ocupa 3.129.409.888 bytes (unos 2,9 GiB); con overhead de contexto y caché KV, se recomienda reservar entre 4 y 6 GB de VRAM según la longitud de contexto configurada.
- GPU recomendadas: cualquier GPU con 6 GB o más de VRAM; para uso en CPU, un procesador moderno con al menos 8 GB de RAM es suficiente para el archivo, aunque el throughput será menor.
- Cabe en GPU de consumo: sí, en tarjetas como RTX 3060 (12 GB), RTX 4060 Ti (8/16 GB), RTX 4070 (12 GB) o superiores; también en equipos Apple Silicon con memoria unificada.
- Opciones de despliegue: llama.cpp (formato nativo del archivo), Ollama (importando el GGUF), servidores compatibles con la API de llama.cpp y endpoints de Hugging Face.
- Latencia y throughput estimados: no disponibles; dependerán del hardware y de la longitud de contexto.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| veoaris/qwen3.5-4b-gguf (esta ficha) | 4,2B | no disponible | GGUF Q4_K_M | Apache 2.0 | Hugging Face |
| Qwen/Qwen3.5-4B (modelo base) | 4,2B | no disponible | safetensors | Apache 2.0 | Hugging Face |
| Otras cuantizaciones GGUF del mismo modelo base | 4,2B | no disponible | GGUF | Apache 2.0 | no disponible en la información proporcionada |

No se dispone de datos de benchmarks ni de especificaciones de contexto para establecer una comparación de rendimiento con alternativas de la misma categoría.

## Limitaciones y advertencias

- La cuantización a 4 bits introduce pérdida de precisión respecto al modelo original en safetensors; el autor mitiga parte del efecto forzando q8_0 en atención y capas SSM, pero no se han publicado evaluaciones cuantitativas de esa pérdida.
- Los pesos NextN se han eliminado (`--no-mtp`), por lo que esta conversión no puede aprovechar la decodificación especulativa multi-token del modelo original.
- No se documentan sesgos conocidos, pero al ser un modelo entrenado por un tercero (Alibaba) hereda los sesgos de su dataset, no disponible en esta ficha.
- Riesgo de alucinación inherente a los LLM de 4B parámetros; en tareas de document QA conviene anclar las respuestas a fragmentos recuperados y verificar citas.
- No se especifican los idiomas cubiertos ni la calidad relativa por idioma; la etiqueta «multilingual» es genérica.
- Licencia Apache 2.0: permite uso comercial y modificaciones, pero exige conservar el aviso de licencia y no ofrece garantías; el autor de la conversión no añade restricciones adicionales.
- El repositorio tiene un volumen de descargas bajo (295) y ninguna valoración, por lo que la validación comunitaria es escasa; conviene verificar el SHA-256 antes de desplegar.
- Para producción con alta concurrencia, un modelo de 4B cuantizado puede quedarse corto en calidad frente a modelos mayores; úsese como componente de pipelines con verificación posterior.

## Enlaces

- Repositorio GGUF: https://huggingface.co/veoaris/qwen3.5-4b-gguf
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Sitio del autor de la conversión: https://veoaris.com
- llama.cpp (herramienta de conversión y cuantización): https://github.com/ggml-org/llama.cpp

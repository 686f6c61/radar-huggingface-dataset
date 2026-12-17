# pearsonkyle/lfm3-omni-2b-translator-iq4-xs-gguf

## Resumen
Esta ficha describe una cuantización GGUF experimental del modelo multimodal LiquidAI/LFM3-Omni-2B, publicada por el usuario pearsonkyle bajo el identificador `pearsonkyle/lfm3-omni-2b-translator-iq4-xs-gguf`. Se trata de una conversión a IQ4_XS con matriz de importancia (imatrix) generada mediante la herramienta Quant-Tuner, orientada a inferencia local con llama.cpp en equipos con recursos limitados. El modelo base pertenece a la familia LFM3-Omni de LiquidAI, con aproximadamente 1.728 millones de parámetros almacenados según los metadatos del Hub.

El paquete incluye dos ficheros: el decodificador cuantizado (`LFM3-Omni-2B-IQ4_XS.gguf`, 1003,8 MB) y el proyector multimodal (`mmproj-LFM3-Omni-2B-IQ4_XS.gguf`, 255,8 MB), lo que permite procesar texto, imagen y audio con llama-server. El autor lo presenta como una "prueba de campo" para una aplicación de traducción y práctica de mandarín, con soporte de tool calling mediante MCP (Model Context Protocol).

Su relevancia radica en que demuestra un flujo completo de cuantización multimodal de bajo coste (1,26 GB combinados) y ofrece resultados de evaluación reproducibles sobre llamadas a herramientas (21/24 casos superados) y sobre transcripción de audio en mandarín. Es un caso útil para desarrolladores que quieran desplegar modelos omni en local sin GPU de gama alta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base LFM3-Omni-2B de LiquidAI; arquitectura exacta no detallada en la información proporcionada) |
| Parametros totales | 1.728.801.600 (metadatos del Hub) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 8192 tokens (valor usado en el comando de ejemplo con `-c 8192`; el máximo del modelo base no se especifica) |
| Tipos de cuantizacion | IQ4_XS (decodificador y proyector); el modelo base también se distribuye en F16 |
| Idiomas soportados | en, zh (inglés y chino; los casos de evaluación incluyen cantonés) |
| Licencia | lfm-open-license-1.0 (LFM Open License v1.0, con condiciones de uso comercial en la sección 5) |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento
El modelo base es LiquidAI/LFM3-Omni-2B, un modelo multimodal de la familia LFM3 de LiquidAI que combina un decodificador de lenguaje con un proyector multimodal para imagen y audio. La información proporcionada no detalla la arquitectura interna del transformer ni los datos de entrenamiento del modelo base (número de tokens, composición del dataset, uso de RLHF o DPO), por lo que esos datos deben consultarse en la model card oficial de LiquidAI.

La cuantización IQ4_XS se generó con Quant-Tuner, que muestreó una mezcla bilingüe de los datasets LLMTK (`pearsonkyle/llmtk-sft-corpus-v2`) y OPUS-100 (`Helsinki-NLP/opus-100`). La matriz de importancia (imatrix) se construyó con un piloto de 128 × 1.024 tokens de esa muestra. El proyector multimodal se convirtió por separado con una conversión solo de pesos (weight-only). El autor indica explícitamente que no hay fine-tuning adicional sobre el modelo upstream: es una cuantización pura del modelo original. Se publican manifiestos JSON y sumas SHA-256 para verificar la procedencia.

## Capacidades
- Generación de texto conversacional en inglés y chino (incluye práctica de mandarín y ejemplos en cantonés en la evaluación).
- Procesamiento multimodal: imagen y audio mediante el proyector `mmproj` (el decodificador solo sirve para texto; para imagen y audio hay que cargar el proyector).
- Tool calling y function calling mediante MCP (Model Context Protocol), con esquemas de herramientas evaluados en el conjunto de pruebas del autor.
- Razonamiento multi-paso y uso de agentes: el autor menciona "first actions" y contratos de herramientas, aunque no se detalla el soporte completo de agentes autónomos.
- Modo "thinking" desactivable: la evaluación se realizó con thinking off (etiquetas think desactivadas) y límite de 160 tokens de respuesta.
- Traducción y transcripción de audio en mandarín (el paquete se presenta como "Free Live Translator").
- Conversacional multi-turno (tag `conversational`).
- No se documentan capacidades de visión avanzada, matemáticas o generación de código más allá de lo que herede el modelo base.

## Casos de uso
- Traducción en vivo inglés-chino en local: el paquete está diseñado para una aplicación de traducción que combina decodificador y proyector; con 1,26 GB de descarga y llama-server en `127.0.0.1:8080/v1`, se puede desplegar en un portátil sin GPU dedicada.
- Práctica de mandarín con corrección de pronunciación: el proyector de audio permite transcribir grabaciones del alumno y compararlas con guiones de curso; el autor reporta 15/18 líneas completas coincidentes con IQ4_XS frente a 14/18 con F16 en una muestra de 18 grabaciones.
- Asistente conversacional con tool calling vía MCP: los 21/24 casos superados en el conjunto de evaluación sintético (incluyendo inglés, mandarín y cantonés) lo hacen adecuado para prototipos de agentes que invocan herramientas locales.
- Transcripción y etiquetado de imágenes en dispositivos de borde: el proyector IQ4_XS mantiene 6/6 aciertos en palabras clave de imagen y 6/6 en palabras clave de grabaciones de mandarín respecto a F16, lo que permite clasificación visual y de audio en Raspberry Pi o mini-PC.
- Chat de bajo consumo en entornos sin conexión: al ser un GGUF de ~1 GB, se puede integrar en aplicaciones de escritorio o móviles que requieran privacidad total y no puedan enviar datos a la nube.
- Evaluación comparativa de cuantizaciones: el repositorio incluye casos, contrato de herramientas y resultados (`eval/cases.json`, `eval/contract.json`, `eval/results.json`) que sirven como banco de pruebas reproducible para medir el impacto de IQ4_XS frente a F16 en tareas multimodales.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. El autor sí publica evaluaciones propias de su aplicación:

| Prueba | F16 (referencia) | IQ4_XS |
|---|---|---|
| Acciones MCP (24 casos sintéticos, temp 0, thinking off, límite 160 tokens) | no disponible | 21/24 superados (fallos: sentence-en, next-en, note-en) |
| Palabras clave de imagen (6 casos) | 6/6 | 6/6 |
| Palabras clave de grabaciones de mandarín (6 casos) | 6/6 | 6/6 |
| Líneas completas de mandarín frente a guiones (18 grabaciones) | 14/18 | 15/18 |

El propio autor advierte que la muestra de 18 grabaciones es demasiado pequeña para establecer una ventaja general de calidad, y que estas comprobaciones pueden pasar por alto errores de transcripción, nombres incorrectos, errores de pronunciación y pérdida de detalle visual fino.

## Requisitos de hardware
- VRAM estimada para inferencia: aproximadamente 1,3 GB para los pesos combinados (decodificador 1003,8 MB + proyector 255,8 MB) más memoria de trabajo para el contexto de 8192 tokens y la caché KV; el autor indica que los tamaños de descarga excluyen memoria de trabajo, sobrecarga del navegador y modelos de voz.
- GPU recomendadas: no se especifican; por el tamaño, cualquier GPU con 4 GB o más de VRAM es suficiente, y también funciona en CPU.
- Cabe en GPU de consumo: sí, en tarjetas como RTX 3060, RTX 4060, RTX 4090 o incluso iGPU con memoria unificada; también en CPU con llama.cpp.
- Opciones de despliegue: llama.cpp (llama-server), con el comando de ejemplo `llama-server -m LFM3-Omni-2B-IQ4_XS.gguf --mmproj mmproj-LFM3-Omni-2B-IQ4_XS.gguf --jinja -c 8192 -np 1 --host 127.0.0.1`. Compatible con endpoints estilo OpenAI (`/v1`). No se documenta compatibilidad con vLLM, Ollama o TGI.
- Latencia y throughput: no disponibles; el autor no publica mediciones de tokens por segundo ni latencia.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Multimodal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| pearsonkyle/lfm3-omni-2b-translator-iq4-xs-gguf (esta ficha) | ~1,73 B (IQ4_XS) | 8192 (configurado) | Texto, imagen, audio (con mmproj) | LFM Open License v1.0 | GGUF en Hugging Face |
| LiquidAI/LFM3-Omni-2B (base, F16) | ~1,73 B | no disponible | Texto, imagen, audio | LFM Open License v1.0 | Pesos originales en Hugging Face |
| LiquidAI/LFM3-Omni-2B-GGUF (upstream GGUF) | ~1,73 B | no disponible | Texto, imagen, audio | LFM Open License v1.0 | GGUF oficial en Hugging Face |

No se dispone de datos de benchmarks comparativos con otros modelos omni de tamaño similar (por ejemplo, Qwen2-VL-2B o Gemma 3n) en la información proporcionada, por lo que la comparativa se limita a las variantes del mismo modelo base.

## Limitaciones y advertencias
- Es una cuantización experimental sin fine-tuning: no debe esperarse mejor calidad que el modelo base F16, y el autor advierte de posibles errores de transcripción, nombres incorrectos, errores de pronunciación y pérdida de detalle visual fino.
- La evaluación de calidad se basa en muestras pequeñas (6 casos de imagen, 6 de audio, 18 grabaciones de mandarín) y en casos sintéticos; no constituye una validación estadísticamente robusta.
- Los 24 casos MCP son sintéticos y no se ejecutaron acciones reales de herramientas; el soporte de tool calling en producción debe validarse con esquemas propios.
- Idiomas limitados a inglés y chino (con ejemplos en cantonés); no se garantiza un rendimiento adecuado en castellano ni en otras lenguas.
- La licencia LFM Open License v1.0 incluye condiciones específicas de uso comercial en su sección 5; es necesario revisarlas antes de un despliegue comercial.
- El contexto de 8192 tokens es el valor usado en el ejemplo, no necesariamente el máximo del modelo base; para contextos mayores hay que consultar la model card de LiquidAI.
- Los tamaños de descarga excluyen memoria de trabajo, sobrecarga del navegador y modelos de voz; la reproducción de voz en la aplicación usa un modelo separado no incluido en este repositorio.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado en diciembre de 2026; se trata de un artefacto muy reciente y poco validado por la comunidad.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/pearsonkyle/lfm3-omni-2b-translator-iq4-xs-gguf
- Modelo base: https://huggingface.co/LiquidAI/LFM3-Omni-2B
- GGUF oficial del modelo base: https://huggingface.co/LiquidAI/LFM3-Omni-2B-GGUF
- Aplicación Free Live Translator: https://pearsonkyle.github.io/free-live-translator/me/ai
- Chat con Mo: https://pearsonkyle.github.io/free-live-translator/talk/free
- Código fuente de la aplicación: https://github.com/pearsonkyle/free-live-translator
- Herramienta Quant-Tuner: https://github.com/pearsonkyle/Quant-Tuner
- Dataset LLMTK SFT corpus v2: https://huggingface.co/datasets/pearsonkyle/llmtk-sft-corpus-v2
- Dataset OPUS-100: https://huggingface.co/datasets/Helsinki-NLP/opus-100

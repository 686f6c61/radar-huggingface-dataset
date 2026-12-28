# suwannews/CODA-GGUF

## Resumen

CODA Sphinx (GGUF) es la versión cuantizada en formato GGUF de Sphinx, el modelo de chat en coreano del proyecto CODA (Clever Office Desking Assistant), publicado por el usuario suwannews. Se trata de un modelo muy pequeño, de 8,86 millones de parámetros, entrenado desde cero con el motor propio en C++ del proyecto y empaquetado en un único archivo GGUF de 17,5 MB en precisión F16 para ejecutarse localmente con Ollama o LM Studio.

El modelo emplea una arquitectura transformer decoder al estilo GPT-2 (embeddings posicionales aprendidos, pre-LayerNorm y activación GELU con tanh), con 6 capas, dimensión de modelo 192, 6 cabezas de atención y una FFN de 768. Su ventana de contexto es de solo 256 tokens y su tokenizador es un BPE de SentencePiece con 16.000 piezas entrenado sobre noticias en coreano.

Su relevancia es acotada pero clara: demuestra que un modelo conversacional de menos de 10 millones de parámetros puede ejecutarse en CPU sin GPU y con un solo hilo, integrándose en flujos de chat ligeros en coreano. Es el mismo modelo que responde como "Sphinx" en trycoda.kr, aunque en ese servicio va acompañado de recuperación de evidencia, saludos fijos y comprobación de respuestas que no están incluidas en este repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder estilo GPT-2 (embeddings posicionales aprendidos, pre-LayerNorm, tanh GELU) |
| Parametros totales | 8,86 M (8.961.024 según metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 256 tokens |
| Tipos de cuantizacion | F16 (17,5 MB); no se listan otras cuantizaciones en la información disponible |
| Idiomas soportados | Coreano (ko) |
| Licencia | LGPL-2.1 |
| Formato de pesos | GGUF |

Detalles adicionales de arquitectura: 6 capas, d_model 192, 6 cabezas de atención, FFN 768. Tokenizador SentencePiece BPE de 16.000 piezas entrenado sobre noticias en coreano, más 256 tokens de byte `<0xXX>` añadidos para compatibilidad con llama.cpp. Formato de chat: `<s>사용자: {question} CODA: {answer}</s>`.

## Arquitectura y entrenamiento

Sphinx es un transformer decoder al estilo GPT-2 exportado al tipo `gpt2` de llama.cpp. Usa embeddings posicionales aprendidos, normalización pre-LayerNorm y activación tanh GELU, con 6 capas, dimensión 192, 6 cabezas y FFN de 768. No incorpora mecanismos de atención lineal, decodificación especulativa ni arquitecturas híbridas MoE/SSM.

El entrenamiento se realizó desde cero con el motor en C++ propio de CODA, sobre pares de conversación estilo chit-chat en coreano y frases del corpus de CODA; no se dispone de datos sobre número total de tokens de entrenamiento, composición exacta del dataset ni si hubo fases de RLHF o DPO. Como innovación destacable únicamente cabe señalar el proceso de conversión desde el formato propietario `.coda` al GGUF mediante `coda_cpp/tools/export_gguf.py`, con verificación frente a una referencia en NumPy, y la incorporación de 256 tokens de byte porque el tokenizador original carecía de respaldo para caracteres fuera del vocabulario (saltos de línea, emojis, Hanja poco frecuentes). Los turnos se unen con espacios, no con saltos de línea, porque así se normalizaron los datos de entrenamiento.

## Capacidades

- Generación de texto conversacional en coreano, orientada a chit-chat.
- Conversación multi-turno dentro de un máximo de 256 tokens; las conversaciones más largas se recortan por delante.
- Plantilla de chat incluida en el propio archivo GGUF y en el `Modelfile`, con parámetros de muestreo preconfigurados (temperatura 0,8, top-k 40, top-p 0,95, penalización de repetición 1,15 sobre los últimos 64 tokens, máximo 96 tokens nuevos).
- Ejecución en CPU sin GPU, con un solo hilo configurado en Ollama (`num_thread 1`).
- Compatibilidad con los endpoints de la API de Ollama (`/api/chat`) y de LM Studio (API compatible con OpenAI en `/v1/chat/completions`).
- No soporta tool calling ni function calling.
- No soporta agente ni razonamiento multi-paso.
- No soporta system prompt: el modelo no se entrenó con él y LM Studio lo antepone al primer mensaje.
- No dispone de visión, audio, modo de pensamiento ni búsqueda de evidencias.

## Casos de uso

- Chat ligero autónomo en coreano sobre equipos sin GPU: el modelo cabe en 17,5 MB y corre en CPU con un hilo, por lo que es adecuado para demos, prototipos o entornos de escritorio con recursos limitados.
- Integración en aplicaciones de escritorio u oficina en coreano como respuesta rápida de saludos y respuestas breves, ejecutando Ollama localmente sin conectividad externa.
- Pruebas de referencia del motor CODA: sirve para validar la conversión `.coda` a GGUF frente al checkpoint original comparando salidas greedy y recuentos de tokens de prompt.
- Evaluación educativa de modelos diminutos: su tamaño permite inspeccionar pesos, plantillas y tokenizador en un entorno docente o de investigación sobre scaling extremo.
- Sustitución didáctica de modelos grandes en pipelines de pruebas automatizadas, donde se necesita una generación rápida y determinista con 256 tokens de contexto.
- Componente de conversación en un asistente de oficina local más amplio en el que la recuperación de evidencia, los saludos fijos y la comprobación de respuestas aporten el contexto que el modelo no puede generar por sí mismo, tal como hace el servicio trycoda.kr.
- Despliegue en LM Studio mediante `lms get suwannews/CODA-GGUF` y carga con ventana de 256 para experimentar con la API compatible con OpenAI en local.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La model card indica que las salidas greedy y los recuentos de tokens de prompt en Ollama y LM Studio coinciden con una referencia en NumPy de los pesos originales, pero no se aportan métricas de calidad (MMLU, HumanEval, GSM8K u otras).

## Requisitos de hardware

- VRAM estimada: menos de 1 GB en F16 (el archivo ocupa 17,5 MB), con margen para la caché KV de 256 tokens; ejecuta aun sin GPU.
- GPU recomendadas: no se especifican; cualquier GPU consumer (RTX 4090, RTX 3060, integradas) o incluso CPU es suficiente.
- Cabe en cualquier GPU consumer y también en CPU; Ollama se configura con un solo hilo CPU porque repartir la carga entre hilos lo hace más lento.
- Opciones de despliegue: Ollama (`ollama run hf.co/suwannews/CODA-GGUF`) y LM Studio (`lms get suwannews/CODA-GGUF`, `lms load coda-sphinx --context-length 256`), ambos sobre llama.cpp.
- Latencia y throughput estimados: no disponible; solo se indica que con un hilo CPU la ejecución es más rápida que con varios.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idioma principal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CODA Sphinx (GGUF) | 8,86 M | 256 tokens | Coreano | LGPL-2.1 | GGUF en Hugging Face (Ollama, LM Studio) |
| GPT-2 small | 124 M | 1.024 tokens | Ingles | MIT | Pesos originales y GGUF en múltiples repositorios |
| Gemma 2 2B | 2.600 M | 8.192 tokens | Multilingue | Términos propios de Google | Pesos y GGUF disponibles en Hugging Face |
| Llama 3.2 1B | 1.200 M | 131.072 tokens | Multilingue | Licencia comunitaria de Llama | Pesos y GGUF disponibles en Hugging Face |

CODA Sphinx es un orden de magnitud menor que cualquiera de estos modelos comparables y su ventana de contexto es de 256 tokens frente a los miles o cientos de miles de los modelos ligeros modernos. Su ventaja es el tamaño (17,5 MB) y la ejecución en CPU con un solo hilo; su desventaja, la ausencia de capacidades generales, tool calling y multilingüismo. No se han publicado comparativas de calidad frente a estas alternativas.

## Limitaciones y advertencias

- Contiene solo el modelo: sin la recuperación de evidencia, los saludos fijos, la tabla de pares pregunta-respuesta entrenada y la comprobación de respuestas que usa trycoda.kr, las respuestas son cortas y pueden ser genéricas o fuera de tema (la model card pone como ejemplo "잠이 안 와요" respondido con "잘 하세요.").
- No conoce hechos y no debe usarse como fuente de información; las respuestas basadas en evidencias en CODA provienen del motor de recuperación, no del modelo.
- Solo coreano; no hay evidencia de soporte de otros idiomas.
- No admite system prompt; LM Studio lo antepone al primer mensaje y puede degradar la salida.
- Contexto de 256 tokens: las conversaciones más largas se recortan por delante.
- Riesgo de alucinación y de respuestas fuera de tema por el tamaño del modelo y la falta de entrenamiento instructivo extensivo; no obstante, el modelo no está orientado a responder preguntas factuales.
- Licencia LGPL-2.1: permite uso comercial, pero impone obligaciones de apertura sobre el código derivado que enlaza con la biblioteca según los términos de la licencia; conviene revisar las implicaciones antes de redistribuir en producto cerrado.
- Los tokens de byte `<0xXX>` añadidos se muestran como token desconocido y prácticamente nunca se generan.
- Obligación de etiquetado: CODA etiqueta las salidas como generadas por IA según la Framework Act on the Development of Artificial Intelligence and the Establishment of a Foundation for Trust; si se muestra la salida a terceros, debe mantenerse esa etiqueta (ver ETHICS.md).
- Repositorio con 0 descargas y 0 likes en el momento de la información, creado y actualizado el 2026-12-28, con tamaño de repo reportado de 0,0 GB; el archivo F16 listado ocupa 17,5 MB.

## Enlaces

- Hugging Face: https://huggingface.co/suwannews/CODA-GGUF
- Modelo base CODA en Hugging Face: https://huggingface.co/suwannews/CODA
- Repositorio del motor CODA en GitHub: https://github.com/tongjookim/CODA
- Documento de ética: https://huggingface.co/suwannews/CODA/blob/main/ETHICS.md
- Demostración en producción: https://trycoda.kr
- Ollama: https://ollama.com
- LM Studio: https://lmstudio.ai

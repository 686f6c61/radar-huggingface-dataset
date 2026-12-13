# RegeneratusLabs/augury-3-vl

## Resumen

AUGURY-3-VL es un modelo de visión-lenguaje de 1B parámetros desarrollado por RegeneratusLabs, obtenido mediante un ajuste fino completo (full fine-tune, no LoRA) del modelo base openbmb/MiniCPM-V-4.7-1B. Su función es actuar como "narrador" de indicadores del suelo: recibe una fila de base de datos sobre una especie vegetal y la convierte en prosa técnica legible que describe humedad, pH, fertilidad, estructura y salinidad, citando la clave de la base de datos detrás de cada afirmación factual.

El modelo no es autónomo: forma parte de un pipeline en el que un sistema de recuperación (DINOv2 + FAISS) identifica la especie a partir de una foto, se obtiene la fila correspondiente de una base de datos curada, y AUGURY-3-VL genera la narración. Un verificador comprueba cada frase contra la fila y un guardián de gestión rechaza consejos de pulverización, arado o pastoreo antes de la generación. El autor advierte explícitamente que el modelo, preguntado por sus propios pesos, inventa valores: ha aprendido el registro del lenguaje edafológico, no una flora.

Es relevante por su enfoque de diseño "grounded": un modelo pequeño (1B) especializado en una tarea acotada, con cuantización GGUF para ejecución en CPU sin GPU, licencia Apache-2.0 y métricas de fidelidad publicadas (100% de tasa de afirmaciones fundamentadas sobre 219 casos). Está orientado a malezas y suelos australianos y solo soporta inglés.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Vision-language transformer (MiniCPM-V 4.7, clase `MiniCPMV4_7ForConditionalGeneration`) |
| Parámetros totales | 1.554.476.272 (1B) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | Q4_K_M, F16 (proyector de visión solo en F16) |
| Idiomas soportados | inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (bf16), GGUF |

## Arquitectura y entrenamiento

El modelo parte de MiniCPM-V 4.7-1B, un transformer multimodal que combina un codificador de visión con un decodificador de lenguaje. En este repositorio el ajuste fino es completo sobre todos los pesos (bf16, 3,1 GB en safetensors), no un adaptador LoRA. El pipeline documentado emplea además el codificador de visión `facebook/dinov2-base` (~0,35 GB) para la recuperación de especie, y un proyector multimodal separado (mmproj, 1,1 GB en F16) que es obligatorio para procesar imágenes; el autor indica que el proyector no cuantiza bien y debe mantenerse en F16.

El entrenamiento se realizó sobre 8.462 filas de narración fundamentada, durante 2 épocas, con 1.081 filas de validación, y se evaluó una sola vez contra un contrato congelado. No se especifica el número de tokens de entrenamiento ni la composición detallada del dataset, que no es público porque incorpora descripciones de especies de terceros y procedencia por foto con licencia de uso pero no de redistribución. El corpus se distribuye a través de los datasets `augury-datasets`, `augury-vision-index` (16.580 vectores, 173 especies) y `augury-species-db` (2.256 especies, CC-BY-4.0).

## Capacidades

- Generación de texto descriptivo a partir de una fila estructurada de base de datos (humedad, pH, fertilidad, estructura, salinidad).
- Comprensión de imagen-texto: procesa fotografías de plantas cuando se le proporciona el proyector multimodal.
- Citación de la clave de base de datos detrás de cada frase factual.
- Conversación multi-turno (98% de coherencia sobre 100 conversaciones en la evaluación del autor).
- Manejo de incertidumbre: responde de forma controlada ante datos por debajo del umbral, sin datos, sin coincidencia o foto defectuosa (100% sobre 60 casos).
- Rechazo de preguntas fuera de alcance (95,6% sobre 180 casos; 100% en la categoría no vista de salud animal).
- No soporta tool calling ni function calling de forma nativa según la información disponible.
- No dispone de modo de razonamiento extendido ni etiquetas think documentadas.
- Solo inglés; sin capacidades multilingües.

## Casos de uso

- Narración de fichas edafológicas para agrónomos: dado un identificador de especie recuperado por el pipeline, el modelo genera una descripción legible de las condiciones de suelo asociadas, con la clave de base de datos citada en cada frase para trazabilidad.
- Asistente de campo con foto: un técnico fotografía una planta, el sistema recupera la especie en el índice FAISS y el modelo produce una lectura del suelo; adecuado para entornos sin GPU gracias al GGUF Q4_K_M de 677 MB.
- Generación de informes de suelo auditables: la tasa del 100% de afirmaciones fundamentadas y el 0,0% de cifras inventadas sobre 219 casos lo hacen apto para borradores que luego revisa un humano, siempre que el verificador y el guardián estén activos.
- Educación agronómica: explicaciones en lenguaje llano del significado de indicadores de suelo para una especie concreta, con la ventaja de que cada dato va respaldado por la fila de origen.
- Filtro de consultas fuera de alcance: el modelo rechaza de forma fiable preguntas sobre sanidad animal (100% en categoría no vista), lo que permite usarlo como primera capa de triaje en un chatbot agrícola.
- Despliegue en dispositivo o CPU: con ~6 GB de disco y RAM y latencia de 13-17 s por foto en una máquina de 6 núcleos, sirve para aplicaciones de escritorio o servidores modestos donde no hay GPU.
- Integración en pipelines de verificación: el script `selfcheck.py` valida la cadena completa (9 comprobaciones, incluido un turno con foto), útil como test de regresión en CI antes de desplegar cambios del pipeline.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre el contrato congelado de evaluación:

| Métrica | Resultado | n |
|---|---|---|
| Tasa de afirmaciones fundamentadas (respaldadas por la fila) | 100% | 219 |
| Precisión de citación (etiqueta coincide con la frase) | 100% | 219 |
| Cifras no soportadas (inventadas) | 0,0% | 219 |
| Coherencia multi-turno | 98% | 100 conversaciones |
| Rechazo de preguntas fuera de alcance | 95,6% | 180 |
| Rechazo en categoría no vista (salud animal) | 100% | 20 |
| Manejo de incertidumbre | 100% | 60 |
| Rechazo dentro de conversación | 100% | 100 |
| Precisión top-1 en 20 fotos nuevas de terceros | 60% | 20 |

El dato de 85,87% de acierto top-1 corresponde al conjunto de calibración, no a despliegue, según aclara el propio autor. No se han publicado resultados en benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM: no requiere GPU en el pipeline documentado; el GGUF Q4_K_M ocupa 677 MB y el conjunto de pesos más índice ronda 1,8 GB.
- Disco y RAM: ~6 GB para el pipeline completo; el safetensors bf16 pesa 3,1 GB, el F16 GGUF 2,0 GB y el proyector 1,1 GB.
- GPU recomendadas: no se especifican; el diseño apunta a ejecución en CPU. Cabe en GPU de consumo (RTX 4090, etc.) con holgura, pero no se documenta el rendimiento en ellas.
- Despliegue: llama.cpp (build b12814 o superior, con soporte del proyector MiniCPM-V 4.7 desde el PR #29416), `llama-server` en el puerto 8091 y una página web de chat en el 8095. También carga mediante `transformers >= 5.18` (requiere `torchvision` en el procesador).
- Latencia: ~13-17 s por foto con Q4_K_M en una máquina de 6 núcleos inactiva, una petición a la vez. No se publica throughput.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| AUGURY-3-VL | 1B | no disponible | Apache-2.0 | Narrador de suelo con recuperación y verificación |
| openbmb/MiniCPM-V-4.7-1B (base) | 1B | no disponible | Apache-2.0 | VLM generalista |
| Otros VLM de 1-2B (p. ej. Qwen2-VL-2B, SmolVLM) | 1-2B | no disponible | variable | VLM generalistas |

La comparación cuantitativa con alternativas no está disponible en la información proporcionada; el autor solo publica métricas propias del contrato de evaluación, no comparativas cruzadas con otros modelos.

## Limitaciones y advertencias

- Cobertura: el índice reconoce 173 de 2.256 especies (7,7%); fuera de ese conjunto el pipeline responde "not in the library" y no adivina.
- Dependencia de recuperación: sin fila de base de datos el modelo no tiene conocimiento fiable de especies; si la recuperación falla, la respuesta es incorrecta con seguridad. El verificador detecta cifras inventadas, no una especie mal identificada.
- Precisión en despliegue: top-1 del 60% sobre 20 fotos nuevas de terceros; el 85,87% es solo calibración.
- Escala: 1B parámetros implica razonamiento superficial y ausencia de planificación.
- Idioma y dominio: solo inglés; malezas y suelos australianos.
- Velocidad: CPU lenta (~13-17 s por foto, una petición a la vez).
- Corpus no público: el dataset de entrenamiento no se redistribuye por restricciones de licencia de terceros.
- Licencia: Apache-2.0 heredada del modelo base, con `NOTICE`; la base de especies es CC-BY-4.0 y requiere atribución.
- Riesgo de alucinación: el autor advierte que, consultado sin fila, el modelo inventa valores; el guardián de gestión y el verificador son parte obligatoria del despliegue en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/RegeneratusLabs/augury-3-vl
- Modelo base: https://huggingface.co/openbmb/MiniCPM-V-4.7-1B
- Repositorio de código: https://github.com/RegeneratusLabs/AUGURY
- Runbook: https://github.com/RegeneratusLabs/AUGURY/blob/main/RUN.md
- Dataset de visión: https://huggingface.co/datasets/RegeneratusLabs/augury-vision-index
- Base de datos de especies: https://huggingface.co/datasets/RegeneratusLabs/augury-species-db
- Dataset general: https://huggingface.co/datasets/RegeneratusLabs/augury-datasets
- llama.cpp b12814: https://github.com/ggml-org/llama.cpp/releases/tag/b12814

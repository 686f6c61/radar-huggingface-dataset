# TreyPrograms/Oscar-Pro-v1-GGUF

## Resumen

Oscar Pro v1 (GGUF) es un fine-tune de tipo LoRA sobre el modelo base openbmb/MiniCPM5-2B (2.000 millones de parametros, Apache 2.0), desarrollado por TreyPrograms y distribuido en formato GGUF para su uso con llama.cpp. Forma parte de la familia Oscar v1, compuesta por Oscar Flash v1, Oscar Thinking v1, Oscar Pro v1 y Oscar Plus v1, donde Pro se posiciona como el nivel de razonamiento y codigo reforzado dentro de la gama.

El modelo resuelve el problema de disponer de un asistente conversacional pequeno y cuantizado, con formato de chat ChatML y bloques de razonamiento prellenados mediante etiquetas think, ejecutable en hardware modesto con llama.cpp. Su diferenciacion principal es el entrenamiento con 502 filas de datos propios que cubren codigo (92), hechos (50), general (20), identidad (56), multimodal (84) y razonamiento (200), con 5 epocas y un entrenador propio en PyTorch puro sobre Google Colab.

La relevancia actual radica en su caracter de ejemplo de fine-tune ligero de bajo coste (LoRA r=16) sobre un modelo de 2B, publicado con licencia Apache 2.0 y con un abanico amplio de cuantizaciones desde F32 hasta Q1_0. Es importante senalar que, pese a las referencias a "multimodal" en la model card, el propio autor aclara que es un modelo de texto que no ve imagenes directamente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de openbmb/MiniCPM5-2B) |
| Parametros totales | 2B (segun model card; tamano de pesos sin verificar) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (el ejemplo de uso emplea -c 2048) |
| Tipos de cuantizacion | F32, F16, BF16, Q8_0, Q6_K, Q5_0, Q4_K_M, Q4_K_S, Q4_0, Q3_K_L, Q3_K_M, Q3_K_S, Q2_0, Q1_0 |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura transformer decoder-only del base openbmb/MiniCPM5-2B. Sobre ese base se aplico un ajuste LoRA con rango r=16, entrenado durante 5 epocas con un entrenador en PyTorch puro (sin transformers ni peft) ejecutado en Google Colab. El conjunto de datos de ajuste consta de 502 filas repartidas en seis categorias: codigo (92), hechos (50), general (20), identidad (56), multimodal (84) y razonamiento (200).

El formato de chat es ChatML, con bloques de razonamiento prellenados mediante etiquetas think. El autor declara un "proceso multimodal" orientado a razonar sobre imagenes, tablas, diagramas y capturas descritas textualmente (observar, inferir, responder), pero precisa que el modelo es de texto y no percibe imagenes directamente. No se han publicado datos sobre el numero de tokens de entrenamiento del base, la composicion del dataset original ni si hubo etapas de RLHF o DPO.

## Capacidades

- Generacion de texto conversacional en formato ChatML.
- Razonamiento en modo explicito mediante bloques prellenados con etiquetas think.
- Generacion y asistencia de codigo (categoria de codigo presente en el dataset de ajuste).
- Razonamiento sobre descripciones textuales de imagenes, tablas, diagramas y capturas de pantalla (observar, inferir, responder); sin vision directa.
- Respuestas sobre hechos y conocimiento general.
- Identidad de modelo definida (el autor afirma que cada variante de la familia Oscar conoce su nivel y su creador).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible explicitamente; el bloque de razonamiento think es el unico mecanismo documentado.
- Capacidades multilingues: no disponibles.

## Casos de uso

- Asistente conversacional local en portatil o equipo de sobremesa: con cuantizaciones Q4_K_M o Q6_K puede ejecutarse mediante llama-cli o llama.cpp en CPU o GPU consumer, ofreciendo respuestas en formato ChatML sin dependencia de la nube.
- Generacion asistida de codigo en prototipos: el ajuste incluye 92 filas de codigo, por lo que puede emplearse como autocompletado o explicacion de fragmentos en entornos de desarrollo locales con portapapeles o CLI.
- Analisis de tablas y diagramas descritos textualmente: si el pipeline externo transcribe la imagen o el diagrama a texto, el modelo puede inferir y responder preguntas sobre ese contenido, segun el proceso multimodal declarado.
- Base para experimentos de fine-tuning academico: su naturaleza LoRA r=16 con entrenador PyTorch puro lo convierte en una referencia reproducible para investigadores que quieran replicar ajustes de bajo coste sobre modelos de 2B.
- Pruebas de cuantizacion y evaluacion de degradacion: el repositorio incluye 14 cuantizaciones (desde F32 hasta Q1_0), util para medir perdida de calidad frente a tamano en pipelines de despliegue.
- Identidad y caracterizacion de modelo en demos: las 56 filas de identidad permiten usar el modelo como ejemplo didactico de "modelo que sabe quien es" en talleres o demos de fine-tuning.
- Evaluacion de razonamiento guiado con etiquetas think: las 200 filas de razonamiento permiten probar el efecto de bloques de pensamiento prellenados en tareas de logica o matematicas basicas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no se han publicado cifras oficiales. Como referencia orientativa y sin que el autor las verifique, un modelo de 2B en Q6_K suele ocupar aproximadamente 2-2,5 GB de pesos, en Q4_K_M aproximadamente 1,5 GB y en F16 aproximadamente 4 GB; estas cifras son estimaciones genericas y no proceden del repositorio.
- GPU recomendadas: no especificadas por el autor. Con el orden de magnitud anterior, una RTX 3060 12 GB, RTX 4060 Ti 16 GB o RTX 4090 pueden ejecutarlo con holgura; tambien es viable en CPU con llama.cpp.
- Caben en GPU consumer: si, segun las estimaciones anteriores; el autor no confirma requisitos concretos.
- Opciones de despliegue: llama.cpp (llama-cli, documentado en la model card). vLLM, Ollama y TGI no se mencionan en la informacion disponible.
- Latencia y throughput: no disponibles. El ejemplo de la model card usa -c 2048 -t 4, lo que sugiere una ejecucion ligera, pero no se aportan metricas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Oscar Pro v1 (GGUF) | 2B (fine-tune) | No disponible | Sin benchmarks publicados | Apache 2.0 | Hugging Face, GGUF |
| openbmb/MiniCPM5-2B (modelo base) | 2B | No disponible | No disponible en esta ficha | Apache 2.0 | Hugging Face |
| Alternativas de 2B de la familia Oscar (Flash, Thinking, Plus) | 2B | No disponible | No disponible | Apache 2.0 | Hugging Face (segun model card) |

No hay datos suficientes en la informacion proporcionada para comparar rendimiento numerico frente a otros modelos de 2B como Qwen2.5-1.5B-Instruct, SmolLM2 o Llama 3.2 1B.

## Limitaciones y advertencias

- El modelo es de texto y no tiene vision directa; las referencias a "multimodal" se refieren a razonamiento sobre descripciones textuales de imagenes, tablas, diagramas o capturas.
- Tamano de pesos sin verificar por el recuento de parametros; el repositorio ocupa 36,6 GB, lo que refleja el con junto de cuantizaciones mas que un unico archivo.
- Entrenamiento con un dataset muy pequeno (502 filas) y 5 epocas: alto riesgo de sobreajuste a las categorias de identidad y razonamiento, y de alucinacion fuera de dominio.
- No se han publicado evaluaciones de sesgo, toxicidad ni capacidades multilingues; idiomas soportados no disponibles.
- Proceso multimodal no verificado por terceros; el autor lo describe como capacidad adquirida en el ajuste, pero no aporta pruebas.
- No se documenta soporte de tool calling, function calling ni razonamiento agentico multi-paso; no asumir estas capacidades en produccion.
- Recomendacion del autor: usar Q6_K como cuantizacion preferente; las de Q3 y menores "sufren degradacion de calidad" segun la model card.
- Licencia Apache 2.0: permite uso comercial y redistribucion, con atribucion al base openbmb/MiniCPM5-2B y respeto de las condiciones de Apache 2.0.
- La model card menciona etiquetas think prellenadas en el formato; su comportamiento exacto en llama.cpp con --jinja depende de la plantilla de chat incluida.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/TreyPrograms/Oscar-Pro-v1-GGUF
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-2B

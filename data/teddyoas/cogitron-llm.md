# teddyoas/Cogitron-LLM

## Resumen

Cogitron-LLM es un modelo de lenguaje de tipo GPT entrenado desde cero por el usuario teddyoas (con codigo asociado en el repositorio Njap-png/Cogitron-LLM). Se trata de un experimento de preentrenamiento propio que forma parte de un pipeline denominado "ingest, pretraining, RSI y crecimiento autonomo de arquitectura", segun la model card. El checkpoint publicado corresponde al paso 500 de entrenamiento y contiene 13.270.016 parametros.

La arquitectura es un transformer decoder-only de pequeno tamano: 2 capas, dimension de modelo de 128, 4 cabezas de atencion y una longitud de contexto de solo 64 tokens. El modelo se distribuye unicamente como checkpoint de PyTorch (`latest.pt`) acompanado de metadatos (`latest.json`, `latest.yaml`, `metrics.jsonl`) y, cuando existe, el tokenizador. No hay informacion sobre licencia, idiomas soportados ni pipeline de inferencia estandar.

Su relevancia es limitada fuera del ambito educativo o de investigacion experimental: por su tamano, contexto y ausencia de documentacion sobre datos de entrenamiento, no es un modelo apto para produccion, pero sirve como ejemplo reproducible de entrenamiento from-scratch y de gestion de checkpoints en PyTorch.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only estilo GPT (2 capas, 128 dim, 4 cabezas) |
| Parametros totales | 13.270.016 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 64 tokens |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | PyTorch (`latest.pt`), con metadatos en JSON/YAML |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura transformer decoder-only de tipo GPT con 2 capas, dimension oculta de 128, 4 cabezas de atencion y una ventana de contexto de 64 tokens, lo que da un total de 13.270.016 parametros. El checkpoint publicado corresponde al paso 500 de entrenamiento y reporta una perdida de validacion de 0,001587 y una perdida de entrenamiento de 0,004781, segun la model card.

El autor indica que el entrenamiento forma parte de un pipeline llamado Cogitron que incluye fases de ingesta, preentrenamiento, RSI y crecimiento autonomo de arquitectura. No se proporcionan datos sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de tecnicas de alineacion como RLHF o DPO, ni innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal. Tampoco se especifica el tokenizador utilizado mas alla de la mencion a una carpeta `tokenizer/` "cuando este presente".

## Capacidades

- Generacion de texto autoregresiva basica, limitada a secuencias de hasta 64 tokens.
- Entrenamiento from-scratch en PyTorch, cargable mediante `GPTModel` del paquete `cogitron`.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documenta capacidad multilingue; los idiomas soportados figuran como no disponibles.
- No se documentan capacidades especiales como modo thinking, vision o audio.
- El checkpoint incluye metadatos de entrenamiento (`metrics.jsonl`, `latest.yaml`) utiles para reproducibilidad experimental.

## Casos de uso

- Docencia y aprendizaje sobre entrenamiento from-scratch: el modelo y su codigo asociado permiten reproducir un pipeline completo de preentrenamiento en PyTorch con un coste computacional minimo, ideal para cursos o talleres.
- Experimentacion academica con arquitecturas GPT minimas: con 2 capas y 128 dimensiones, sirve para estudiar el efecto de hiperparametros, funciones de perdida o tecnicas de crecimiento de arquitectura sin requerir grandes recursos.
- Pruebas unitarias de infraestructura de checkpoints: los ficheros `latest.pt`, `latest.json` y `latest.yaml` permiten validar flujos de carga, serializacion y versionado de modelos en pipelines propios.
- Benchmarking de tokenizadores: la carpeta `tokenizer/` permite comparar tokenizadores sobre un modelo pequeno y rapidamente entrenable.
- Investigacion sobre "crecimiento autonomo de arquitectura": el pipeline Cogitron menciona fases de RSI y crecimiento estructural, por lo que el checkpoint puede servir como punto de partida para experimentos de expansion de capas o dimensiones.
- Prototipado de interfaces de inferencia: al ser un modelo de 13 millones de parametros, puede ejecutarse en CPU para probar APIs, wrappers o servidores de inferencia antes de escalar a modelos mayores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta perdidas de entrenamiento y validacion (train loss 0,004781; validation loss 0,001587) en el paso 500, sin comparacion con otros modelos ni metricas estandar como MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precision completa (13,27 M de parametros en float32 ocupan aproximadamente 53 MB de pesos; el repositorio completo ocupa 0,2 GB).
- GPU recomendadas: cualquier GPU consumer moderna es sobrada; tambien es viable en CPU.
- Cabe en GPU consumer: si, en practicamente cualquier GPU (GTX 1050, RTX 3060, RTX 4090, etc.) e incluso en Raspberry Pi.
- Opciones de despliegue: carga directa con PyTorch segun el ejemplo de la model card (`torch.load` + `GPTModel`). No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles; por el tamano y el contexto de 64 tokens, se espera una latencia muy baja en CPU y GPU, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Cogitron-LLM | 13,27 M | 64 | no disponible | Hugging Face (checkpoint PyTorch) | Entrenado from-scratch, 2 capas, 128 dim |
| GPT-2 small | 124 M | 1024 | MIT (segun OpenAI) | Hugging Face, multiples runtimes | Referencia clasica de GPT pequeno |
| GPT-Neo 125M | 125 M | 2048 | MIT | Hugging Face | Alternativa open source de EleutherAI |
| TinyStories-1M / 33M | 1-33 M | 512-1024 | variable | Hugging Face | Modelos educativos de escala similar |

Cogitron-LLM es aproximadamente un orden de magnitud menor que GPT-2 small y GPT-Neo 125M, con una ventana de contexto mucho mas corta (64 frente a 1024-2048 tokens). Su interes no es competitivo sino educativo y experimental.

## Limitaciones y advertencias

- Contexto muy limitado (64 tokens), insuficiente para la mayoria de tareas practicas de generacion o dialogo.
- Tamano de 13,27 M de parametros, muy por debajo de los modelos de uso general; la calidad del texto generado sera limitada.
- No se especifica la licencia, por lo que no se puede asumir uso comercial sin consultar al autor.
- No se documentan los datos de entrenamiento ni su procedencia, lo que impide evaluar sesgos, contaminacion o riesgos de memorizacion.
- Riesgo alto de alucinacion y de generar texto incoherente por la escala del modelo y la ausencia de alineacion documentada.
- No hay informacion sobre idiomas soportados; no se debe asumir buen rendimiento en castellano.
- El checkpoint esta en formato PyTorch (`latest.pt`) con `weights_only=False` en el ejemplo de carga, lo que implica precauciones de seguridad al deserializar ficheros pickle de origen no verificado.
- No se documenta compatibilidad con runtimes de inferencia estandar (vLLM, llama.cpp, Ollama), lo que complica su despliegue en produccion.
- El modelo parece ser un experimento en curso (paso 500), sin garantia de estabilidad ni de mantenimiento.

## Enlaces

- Hugging Face: https://huggingface.co/teddyoas/Cogitron-LLM
- Repositorio de codigo: https://github.com/Njap-png/Cogitron-LLM

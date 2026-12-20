# Squezilia/Senna-Bilge-9B-GGUF

## Resumen

Senna-Bilge-9B-GGUF es la coleccion de cuantizaciones GGUF oficiales del modelo Squezilia/Senna-Bilge-9B, un modelo de 9.031.693.312 parametros (aproximadamente 9,03 B) orientado al turco como idioma principal y con capacidades bilingues turco-ingles. El modelo base se construye sobre BILGEM-AI/Bilge-9B-base y se distribuye bajo la licencia propietaria bilge-community-1.0, con pesos en formato GGUF listos para llama.cpp, Ollama y cualquier runtime compatible.

La relevancia de esta publicacion reside en que ofrece el modelo en cuatro niveles de cuantizacion (Q4_K_M, Q5_K_M, Q6_K y Q8_0) que van de 5,15 GiB a 8,94 GiB, lo que permite ejecutarlo en GPU de consumo de 8 GB de VRAM o en equipos con 16 GB de RAM. Ademas, el modelo incorpora razonamiento hibrido activable y desactivable mediante etiquetas think, y soporte de tool calling, dos capacidades poco frecuentes en modelos centrados en turco.

El repositorio ocupa 29,0 GB en total y fue creado el 20 de diciembre de 2026. En el momento de la consulta registra 0 descargas y 0 likes, por lo que se trata de una publicacion reciente y sin traccion comunitaria medida.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3, segun los tags del repositorio) |
| Parametros totales | 9.031.693.312 (aproximadamente 9,03 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible en la model card; los ejemplos de despliegue usan 32.768 tokens en llama-server y 16.384 en Ollama |
| Tipos de cuantizacion | Q4_K_M (5,15 GiB), Q5_K_M (6,00 GiB), Q6_K (6,91 GiB), Q8_0 (8,94 GiB) |
| Idiomas soportados | Turco (tr) e ingles (en) |
| Licencia | bilge-community-1.0 (etiquetada como "other" en el Hub) |
| Formato de pesos | GGUF |
| Tokenizador | BPE de 144.000 tokens (segun la model card) |
| Modelo base | Squezilia/Senna-Bilge-9B (relacion: quantized) |
| Modelo fundacional | BILGEM-AI/Bilge-9B-base |
| Pipeline | text-generation |
| Tamano del repositorio | 29,0 GB |

## Arquitectura y entrenamiento

La model card identifica el modelo como perteneciente a la familia Qwen3 y lo describe como un modelo de razonamiento hibrido con modo de pensamiento conmutable (etiquetas think activables o desactivables) y soporte bilingue de tool calling. El tokenizador es un BPE de 144.000 entradas, un vocabulario considerablemente ampliado respecto a los tokenizadores habituales de modelos de 9 B, lo que la propia model card senala como causa de que un `repeat_penalty` superior a 1,0 degrade el formato de salida y la terminacion de las etiquetas think.

El entrenamiento se documenta de forma parcial: el repositorio enlaza conjuntos de datos publicos de SFT y RS-DPO (Squezilia/senna-bilge-sft-datasets) y checkpoints intermedios con scripts (Squezilia/senna-bilge-checkpoints), lo que indica un pipeline de ajuste supervisado seguido de optimizacion de preferencias mediante DPO con una variante denominada RS-DPO. No se especifica en la informacion disponible el numero de tokens de preentrenamiento, la composicion del dataset ni si hubo fases adicionales de RLHF. Tampoco se detallan innovaciones tecnicas concretas como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto conversacional en turco e ingles, con el turco como idioma prioritario.
- Razonamiento hibrido: modo de pensamiento activable o desactivable mediante etiquetas think, controlable en tiempo de inferencia.
- Tool calling y function calling en ambos idiomas.
- Razonamiento multi-paso orientado a flujos de agente, segun los tags del repositorio.
- Compatibilidad con la API OpenAI a traves de llama-server con `--jinja` y `--reasoning-format deepseek`.
- Ejecucion local en llama.cpp, Ollama y LM Studio.
- Capacidades de codigo y matematicas: no disponible (no se documentan de forma explicita en la model card).
- Vision y audio: no disponibles.

## Casos de uso

- Atencion al cliente en turco: el modelo puede mantener conversaciones multi-turno en turco con un contexto de 16.384 a 32.768 tokens segun la configuracion de despliegue, lo que cubre historiales de sesion largos en un idioma con poca cobertura en modelos abiertos.
- Asistentes locales con tool calling: al soportar function calling y exponerse mediante API compatible con OpenAI en llama-server, puede integrarse en agentes que consulten APIs internas o bases de datos sin salir del entorno local.
- Despliegue en estaciones de trabajo sin GPU dedicada: la cuantizacion Q4_K_M de 5,15 GiB cabe en 16 GB de RAM, lo que permite ejecutar el modelo en CPU en portatiles o servidores modestos.
- Razonamiento con coste controlado: el modo de pensamiento conmutable permite activar la cadena de razonamiento solo en consultas complejas y desactivarla en consultas simples para reducir latencia y tokens generados.
- Traduccion y asistencia bilingue turco-ingles: el modelo esta entrenado para ambos idiomas y puede emplearse en tareas de reescritura, resumen o generacion de documentacion tecnica entre los dos idiomas.
- Prototipado de agentes en investigacion: la publicacion de datasets SFT y RS-DPO junto con checkpoints permite reproducir y analizar el ajuste del modelo en entornos academicos.
- Generacion de codigo: no disponible como caso documentado; la model card no detalla rendimiento en programacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite al repositorio del modelo base en BF16 (Squezilia/Senna-Bilge-9B) para consultar los benchmarks completos, pero esos datos no forman parte de la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 5,15 GiB con Q4_K_M, 6,00 GiB con Q5_K_M, 6,91 GiB con Q6_K y 8,94 GiB con Q8_0, sin contar el espacio adicional para la cache KV.
- GPU de consumo: Q4_K_M cabe en GPU de 8 GB de VRAM; Q5_K_M y Q6_K requieren 8 GB o mas con margen ajustado; Q8_0 encaja en GPU de 12 GB o superiores.
- GPU de datacenter: no se documentan requisitos especificos para A100, H100 u otras; el modelo esta pensado para despliegue local en formato GGUF.
- RAM: la model card indica 16 GB de RAM para el perfil Q4_K_M.
- Opciones de despliegue: llama.cpp (llama-server con `--jinja` y `--reasoning-format deepseek`), Ollama (mediante Modelfile) y LM Studio.
- Parametros de muestreo recomendados: temperatura 0,6, top_p 0,95, top_k 20 y repeat_penalty 1,0.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| Senna-Bilge-9B-GGUF | 9,03 B | no disponible (ejemplos con 16k-32k) | tr, en | bilge-community-1.0 | GGUF |
| Qwen3-8B | no disponible en la informacion | no disponible | multilingue | no disponible | no disponible |
| Llama 3.1 8B | no disponible en la informacion | no disponible | multilingue | no disponible | no disponible |

La comparativa con alternativas concretas no esta respaldada por datos en la informacion proporcionada; los tags del repositorio situan el modelo en la familia Qwen3, pero no se ofrecen cifras comparativas de rendimiento, contexto ni licencia de los modelos de referencia. Cualquier comparacion numerica seria especulativa.

## Limitaciones y advertencias

- El `repeat_penalty` debe fijarse exactamente en 1,0; valores superiores como 1,1 degradan el formato de salida y la terminacion de las etiquetas think segun la propia model card.
- La licencia bilge-community-1.0 es propietaria y remite a https://bilge.gov.tr/license; las condiciones de uso comercial no estan detalladas en la informacion disponible y deben verificarse antes de cualquier despliegue en produccion.
- El soporte linguistico se limita a turco e ingles; no hay datos sobre rendimiento en castellano u otros idiomas.
- No se han publicado benchmarks en la informacion disponible, por lo que el rendimiento real frente a modelos comparables es desconocido.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, sin evidencia comunitaria de validacion.
- Riesgo de alucinacion y sesgos conocidos: no disponibles (no documentados).
- El modelo se distribuye unicamente en GGUF; no se incluyen pesos en safetensors en este repositorio, aunque la model card enlaza el repositorio del modelo base en BF16.

## Enlaces

- Repositorio GGUF: https://huggingface.co/Squezilia/Senna-Bilge-9B-GGUF
- Modelo base en BF16: https://huggingface.co/Squezilia/Senna-Bilge-9B
- Datasets SFT y RS-DPO: https://huggingface.co/datasets/Squezilia/senna-bilge-sft-datasets
- Checkpoints y scripts: https://huggingface.co/Squezilia/senna-bilge-checkpoints
- Licencia: https://bilge.gov.tr/license
- Modelo fundacional: BILGEM-AI/Bilge-9B-base (referenciado en la model card, sin URL directa en la informacion disponible)

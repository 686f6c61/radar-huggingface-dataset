# shafire/SpectraMind-Q-Muse-Glimmer-1.5-30B-GGUF

## Resumen

SpectraMind Q - Muse Glimmer 1.5 30B es una cuantizacion en formato GGUF de un fine-tuning del modelo base meta-models/Muse-Glimmer-1.5-30B, publicado por el usuario shafire (TalkToAI Research, Shafaet Brady Hussain). El modelo resuelve el problema de ejecutar un modelo de 30.000 millones de parametros en hardware de consumo: los tres GGUFs publicados (Q3_K_M, Q4_K_M y Q5_K_M) se han probado en un equipo con RTX 3050 de 8 GB de VRAM y 32 GB de RAM de sistema, repartiendo capas entre CPU y GPU mediante llama.cpp.

El fine-tuning se presenta como una variante orientada a investigacion sin censura (etiquetas "uncensored", "refusal-evaluation") y a razonamiento y matematicas. El autor publica un estudio comparativo de 64 preguntas frente a SpectraMind Q sobre Qwen4 (35B-A3B), donde la variante Q4_K_M obtiene 35/64 respuestas exactas frente a 32/64 de Qwen4 y 31/64 de la variante Q5_K_M. Es relevante ahora porque demuestra inferencia local de un modelo de 30B en GPU de gama de entrada mediante cuantizacion agresiva y offloading hibrido CPU/GPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo base Muse-Glimmer 1.5 30B; no se detalla en la informacion proporcionada) |
| Parametros totales | 30B (segun nombre del modelo y model card; recuento no verificado por Hugging Face) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF Q3_K_M (15,15 GB), Q4_K_M (18,16 GB), Q5_K_M (20,77 GB) |
| Idiomas soportados | Ingles (etiqueta "en" en la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); repo de 54,1 GB |

## Arquitectura y entrenamiento

No se dispone de detalles sobre la arquitectura interna del modelo base Muse-Glimmer 1.5 30B en la informacion proporcionada. La model card indica que se trata de un fine-tuning (base_model_relation: finetune) del modelo meta-models/Muse-Glimmer-1.5-30B, con actualizaciones de atencion entrenadas ("trained attention updates") incluidas en cada archivo GGUF junto con el tokenizer y la plantilla de chat. Las etiquetas mencionan LoRA, razonamiento, matematicas y computacion cuantica, lo que sugiere que el ajuste se ha realizado con tecnicas LoRA sobre dominios cientificos y de razonamiento.

Los builds publicados son solo de texto: omiten el proyector de vision y el modelo borrador de decodificacion especulativa del modelo base. No se especifican el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon RLHF o DPO. El autor publica un PDF de estudio, un paquete de reproduccion y un repositorio de GitHub con los artefactos del experimento comparativo.

## Capacidades

- Generacion de texto conversacional en ingles (pipeline text-generation, etiqueta "conversational").
- Razonamiento y matematicas (etiquetas "reasoning" y "mathematics").
- Investigacion sin censura y evaluacion de rechazos (etiquetas "uncensored", "uncensored-research", "refusal-evaluation").
- Asistencia a la investigacion (etiqueta "research-assistant").
- Inferencia local y offline mediante llama.cpp.
- Computacion cuantica como dominio declarado en las etiquetas.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: solo ingles declarado.
- Vision y audio: no disponibles en estos builds (el proyector de vision del modelo base se omite).

## Casos de uso

- Inferencia local en GPU de gama de entrada: con Q4_K_M (18,16 GB) y 16 capas descargadas a una RTX 3050 de 8 GB mas 32 GB de RAM, el modelo genera a 2,89 tokens/s con una mediana de 6,1 s por respuesta corta; adecuado para prototipos y uso personal sin conexion.
- Evaluacion de rechazos y comportamiento sin censura: las etiquetas "refusal-evaluation" y "uncensored-research" lo orientan a estudios academicos sobre tasas de negativa en modelos abiertos, comparando respuestas con y sin ajuste.
- Asistente de investigacion en matematicas y computacion cuantica: el ajuste LoRA declarado en estos dominios permite generar explicaciones y derivaciones tecnicas en ingles para apoyo a la investigacion.
- Reproduccion de estudios comparativos: el autor distribuye el estudio de 64 preguntas, el paquete de reproduccion y los torrents, de modo que otros grupos pueden replicar la comparativa frente a Qwen4 35B-A3B en su propio hardware.
- Despliegue offline en entornos aislados: al ser GGUF y funcionar con llama.cpp sin dependencias de red, encaja en estaciones de trabajo sin acceso a Internet o con requisitos de privacidad.
- Distribucion por BitTorrent en entornos academicos: los archivos incluyen torrents con web seed de Hugging Face y enlaces a Academic Torrents, util para laboratorios con ancho de banda limitado.
- Comparacion de cuantizaciones: los tres tamanos permiten medir el compromiso entre precision (Q5), velocidad (Q3, 3,27 tokens/s) y tamano en disco para decidir el build optimo por hardware.

## Benchmarks y rendimiento

Prueba local de 64 preguntas de respuesta corta, Intel Core i5-6400, Windows 11, 32 GB de RAM, RTX 3050 8 GB (los tres archivos superan la VRAM disponible; se usa offloading):

| Modelo / cuantizacion | Respuestas exactas | Tokens/s | Mediana por llamada | Tamano |
|---|---:|---:|---:|---:|
| Muse Q Q4_K_M | 35/64 | 2,89 | 6,1 s | 18,16 GB |
| Muse Q Q5_K_M | 31/64 | 2,07 | 8,0 s | 20,77 GB |
| Muse Q Q3_K_M | 29/64 | 3,27 | 5,3 s | 15,15 GB |
| SpectraMind Q sobre Qwen4 | 32/64 | no disponible | no disponible | no disponible |
| Qwen4 35B-A3B stock | 35/64 (segun texto de la model card) | no disponible | no disponible | no disponible |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM: los tres GGUFs superan los 8 GB de una RTX 3050; el autor reparte capas entre CPU y GPU (16 capas en GPU para Q4, 14 para Q5, 19 para Q3).
- RAM de sistema: 32 GB en la configuracion de referencia; se recomienda margen adicional para el sistema operativo, contexto y buffers.
- GPU recomendadas: el autor solo documenta RTX 3050 8 GB; no se proporcionan recomendaciones para A100, H100 u otras GPU.
- Cabe en GPU de consumo: si, con offloading parcial; con 24 GB de VRAM (por ejemplo RTX 4090) el Q4_K_M de 18,16 GB podria cargarse completo, aunque no se documenta.
- Opciones de despliegue: llama.cpp (soporte explicito); etiqueta "vulkan"; el resto de motores (vLLM, Ollama, TGI) no se mencionan.
- Latencia y throughput medidos: Q4 2,89 tokens/s y 6,1 s de mediana; Q5 2,07 tokens/s y 8,0 s; Q3 3,27 tokens/s y 5,3 s, en el equipo de referencia.
- Los tiempos corresponden a respuestas cortas; respuestas largas y otras maquinas daran cifras distintas. Los prefijos de prompt repetidos pueden cachearse.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (64 preguntas) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SpectraMind Q - Muse Glimmer 1.5 30B (Q4_K_M) | 30B | no disponible | 35/64 | Apache 2.0 | GGUF en Hugging Face |
| SpectraMind Q sobre Qwen4 | no disponible | no disponible | 32/64 | no disponible | Hugging Face (shafire/SpectraMind-Q) |
| Qwen4 35B-A3B stock | 35B totales (A3B) | no disponible | 35/64 (segun la model card) | no disponible | no disponible |

No se dispone de mas alternativas comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Solo ingles declarado; no hay soporte multilingue documentado.
- Builds solo de texto: sin vision ni decodificacion especulativa, que si existen en el modelo base.
- El recuento de parametros de 30B no esta verificado por Hugging Face; no debe inferirse VRAM a partir de el.
- Riesgo de alucinacion no cuantificado; las pruebas se limitan a 64 preguntas de respuesta corta, muestra pequena y de un unico evaluador.
- La orientacion "uncensored" implica una tasa de rechazo reducida, con posibles implicaciones de seguridad y cumplimiento en produccion.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base y los datos de ajuste pueden anadir condiciones no detalladas.
- Los tres GGUFs superan 8 GB de VRAM; en GPU de gama de entrada la latencia es de varios segundos por respuesta corta.
- No se documentan contexto maximo, tool calling ni soporte de agentes, lo que limita su uso en pipelines complejos.
- El estudio comparativo lo publica el propio autor del modelo; conviene replicarlo antes de tomar decisiones.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/shafire/SpectraMind-Q-Muse-Glimmer-1.5-30B-GGUF
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- SpectraMind Q sobre Qwen4: https://huggingface.co/shafire/SpectraMind-Q
- Paper (PDF): https://huggingface.co/shafire/SpectraMind-Q-Muse-Glimmer-1.5-30B-GGUF/resolve/main/SpectraMind-Q-Glimmer-1.5-study.pdf?download=true
- Paquete de reproduccion: https://huggingface.co/shafire/SpectraMind-Q-Muse-Glimmer-1.5-30B-GGUF/resolve/main/muse-q-reproduction-1.0.zip?download=true
- Zenodo: https://doi.org/10.5281/zenodo.25402902
- Repositorio GitHub: https://github.com/ResearchForumOnline/research/tree/main/artifacts/muse-q-glimmer-qwen4-1.0
- Academia.edu: https://www.academia.edu/184338316/Muse_Q_vs_SpectraMind_Q_on_Qwen4_Muse_Glimmer_1_5_30B_Q4_and_Q5_GGUF_versus_Qwen4_35B_A3B
- TalkToAI Research: https://talktoai.org/research/
- ORCID del autor: https://orcid.org/0009-0003-3420-7544
- SHA-256: https://huggingface.co/shafire/SpectraMind-Q-Muse-Glimmer-1.5-30B-GGUF/blob/main/SHA256SUMS
- Academic Torrents Q4: https://academictorrents.com/details/9df048ee9cf4ba701da5f82449830547247fc9bf
- Academic Torrents Q5: https://academictorrents.com/details/3cb61ab732b0798b42a115ccbbc8b3d8d2b63d28
- Academic Torrents Q3: https://academictorrents.com/details/f12c4091cc1e58c9e7d9ae5fc2bd55ddd0a6b6f5

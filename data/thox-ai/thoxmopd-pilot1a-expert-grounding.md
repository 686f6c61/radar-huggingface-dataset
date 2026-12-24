# Thox-ai/ThoxMOPD-Pilot1a-Expert-Grounding

## Resumen

ThoxMOPD-Pilot1a-Expert-Grounding es un modelo de lenguaje de 596 millones de parametros desarrollado por Thox-ai, obtenido tras un ajuste fino con GRPO (Group Relative Policy Optimization) sobre su predecesor ThoxMOPD-Pilot1a-MixSFT. La arquitectura declarada en los metadatos del Hub es del tipo Qwen3, y el modelo esta orientado a generacion de texto conversacional con enfasis en tareas de "grounding" (vinculacion de afirmaciones con fuentes o evidencia verificable).

Su relevancia radica en que forma parte de una linea experimental denominada Pilot 1a, en la que este checkpoint actua como "teacher" de dominio `grounding` dentro de una fusion posterior (Stage 5B). Con 596 M de parametros y un repositorio de 2,4 GB en safetensors, es un modelo pequeno, desplegable en hardware modesto y con licencia Apache 2.0, lo que facilita su evaluacion e integracion en pipelines de investigacion sobre razonamiento verificado.

La model card publica una unica medicion de evaluacion interna: D3 F1 de 0,4622 en dominios retenidos, frente a 0,436 del modelo ancestro MixSFT, y D4 verifier de 0,3858 en dominio cruzado. No se han publicado resultados en benchmarks estandar como MMLU o HumanEval.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only, familia Qwen3 (segun tag `qwen3` del Hub) |
| Parametros totales | 596.049.920 (~596 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos publicados en safetensors; el repo ocupa 2,4 GB, compatible con bfloat16/float32) |
| Idiomas soportados | No disponible (la model card no declara idiomas; el ejemplo de la card funciona en ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`model.safetensors`), cargable con `transformers` |
| Modelo base | Thox-ai/ThoxMOPD-Pilot1a-MixSFT |
| Metodo de ajuste | GRPO con TRL 1.18.0.dev0 |
| Version de transformers | 5.20.2 (entrenamiento); 5.27.1 en la prueba de carga |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Qwen3 de tipo decoder-only, con 596.049.920 parametros totales segun los metadatos del Hub. Ha sido ajustado sobre ThoxMOPD-Pilot1a-MixSFT mediante GRPO, el metodo de optimizacion por politica relativa a grupo introducido en DeepSeekMath (arXiv:2402.03300), usando la biblioteca TRL (version 1.18.0.dev0) y el ecosistema de Transformers 5.20.2, PyTorch 2.14.0 y Datasets 5.1.0.

La model card no detalla la composicion del dataset de entrenamiento, el numero de tokens utilizados ni la existencia de fases de RLHF o DPO adicionales. Si se documenta el proposito del checkpoint: servir como "teacher" de dominio `grounding` en la fase Stage 5B de una fusion de modelos de la serie Pilot 1a, donde el modelo fusionado obtuvo un D3 F1 de 0,4681 frente al 0,4622 de este modelo. Como verificacion minima de carga se registra una ejecucion en CPU x86 en float32 con transformers 5.27.1, con una unica respuesta codiciosa correcta a la pregunta sobre la capital de Francia; el propio autor aclara que se trata de un chequeo de carga y no de una evaluacion.

## Capacidades

- Generacion de texto conversacional en formato de chat (pipeline `text-generation` con lista de mensajes de rol `user`).
- Grounding o vinculacion de afirmaciones con evidencia, que es la tarea de dominio para la que fue entrenado y evaluado (D3 F1 0,4622).
- Razonamiento reforzado mediante GRPO, orientado a respuestas verificables en dominios de evaluacion D3 y D4.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no documentado explicitamente; el metodo de entrenamiento (GRPO) esta asociado a razonamiento, pero la model card no declara capacidades de agente.
- Capacidades multilingues: no disponibles; solo se documenta un ejemplo en ingles.
- Capacidades especiales (modo thinking, vision, audio): no disponibles.

## Casos de uso

- Verificacion de afirmaciones en documentos: el modelo puede recibir un texto y fragmentos de evidencia para etiquetar o justificar si las afirmaciones estan respaldadas, aprovechando su entrenamiento especifico en la tarea de grounding evaluada como D3.
- Filtrado de datos sinteticos en pipelines de investigacion: al ser un modelo de 596 M y Apache 2.0, puede ejecutarse como clasificador generativo de calidad o verificabilidad sobre grandes volumenes de pares pregunta-respuesta sin coste de API.
- Modelo "teacher" para destilacion o fusion: tal como se uso en Stage 5B de la serie Pilot 1a, puede emplearse para generar senales de evaluacion o respuestas de referencia que entrenen modelos mayores o fusionados.
- Prototipado de asistentes conversacionales ligeros: su tamano permite cargarlo en una unica GPU consumer para pruebas de dialogos de un solo turno o multi-turno corto, integrable con `transformers` y Text Generation Inference (el repo esta marcado como `text-generation-inference` y `endpoints_compatible`).
- Evaluacion comparativa de tecnicas RL: al documentarse la mejora frente al ancestro MixSFT (0,4622 frente a 0,436 en D3 F1), sirve como punto de referencia reproducible para investigar el impacto de GRPO a esta escala.
- Pruebas de carga y regresion en CI: la model card documenta una ejecucion en CPU x86 en float32 con transformers 5.27.1; el modelo puede usarse como caso de prueba de compatibilidad de versiones de transformers y safetensors en pipelines internos.

## Benchmarks y rendimiento

Los unicos datos publicados provienen de la evaluacion interna de la fase Pilot 1a Phase 5, con el mismo arnes de evaluacion que el resto de modelos del piloto:

| Benchmark interno | ThoxMOPD-Pilot1a-Expert-Grounding | ThoxMOPD-Pilot1a-MixSFT (ancestro) | Modelo fusionado Stage 5B |
|---|---|---|---|
| D3 F1 (dominio) | 0,4622 | 0,436 | 0,4681 |
| D4 verifier (dominio cruzado) | 0,3858 | No disponible | No disponible |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estandar en la informacion disponible. La model card indica explicitamente que la comprobacion en CPU descrita en el README es un chequeo de carga y no una evaluacion.

## Requisitos de hardware

- VRAM estimada para inferencia: con 596 M de parametros, aproximadamente 1,2 GB en float16/bfloat16 y alrededor de 2,4 GB en float32 (tamano del repo: 2,4 GB). En cuantizacion de 8 bits o 4 bits cabria por debajo de 1,5 GB y 1 GB respectivamente, aunque no se publican ficheros cuantizados.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para bfloat16 y comodidad operativa; tarjetas como RTX 3060/4060, RTX 4090, A10, L4, A100 o H100 sobran para esta escala. El modelo es desproporcionadamente pequeno para A100/H100, que solo se justificarian para ejecucion en lote masivo.
- Cabe en GPU consumer: si, en practicamente cualquier GPU moderna de 4 GB o mas; tambien funciona en CPU, como demuestra la prueba registrada en x86 cloud CPU en float32.
- Opciones de despliegue: `transformers` (probado), Text Generation Inference (marcado en las tags del Hub), endpoints compatibles del Hub, y presumiblemente llama.cpp u Ollama mediante conversion a GGUF, aunque no se ofrece GGUF en el repositorio.
- Latencia y throughput: no disponibles. La model card no publica mediciones de tok/s ni latencia; con 596 M de parametros en una GPU consumer cabe esperar velocidades propias de un modelo sub-1B, pero no hay datos confirmados.

## Comparativa con modelos similares

Dentro de la propia serie Pilot 1a de Thox-ai se dispone de comparacion directa; no hay datos publicados para comparar contra modelos externos de 500-700 M (por ejemplo, Qwen2.5-0.5B o Gemma-2-2B) en los mismos benchmarks.

| Modelo | Parametros | Contexto | Rendimiento D3 F1 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ThoxMOPD-Pilot1a-Expert-Grounding | 596 M | No disponible | 0,4622 | Apache 2.0 | Publico en Hugging Face |
| ThoxMOPD-Pilot1a-MixSFT (ancestro) | No disponible | No disponible | 0,436 | No disponible en la informacion | Publico en Hugging Face |
| Modelo fusionado Stage 5B | No disponible | No disponible | 0,4681 | No disponible en la informacion | No disponible en la informacion |

Nota: el numero de descargas registrado en el Hub es 54 y no tiene likes en el momento de redactar la ficha, lo que indica un modelo de publicacion muy reciente o de uso interno experimental.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; la model card no documenta analisis de sesgos, y un modelo de 596 M entrenado con GRPO sobre datos no descritos puede heredar sesgos del dataset del ancestro MixSFT.
- Riesgo de alucinacion: alto en general para modelos de este tamano; el entrenamiento en grounding reduce el riesgo en tareas de verificacion, pero la metrica D3 F1 de 0,4622 indica que mas de la mitad de las respuestas de dominio no alcanzan coincidencia F1 perfecta. El D4 verifier (0,3858) confirma degradacion en dominio cruzado.
- Limitaciones de contexto o idioma: no se publica longitud de contexto; solo hay evidencia de funcionamiento en ingles. No asuma soporte multilingue fiable.
- Restricciones de licencia: Apache 2.0 permite uso comercial, redistribucion y modificacion con atribucion; es necesario conservar el aviso de licencia y el fichero NOTICE si existe. Debe enviarse la citacion de GRPO (Shao et al., 2024) y de TRL (von Werra et al., 2020) por cortesia academica, aunque no es obligatorio por licencia de este modelo.
- Caveat de produccion: la evaluacion publicada es minima (dos metricas internas, un prompt de prueba en CPU) y no hay tests de seguridad, toxicidad ni robustez frente a prompt injection. El modelo no declara soporte de tool calling ni modo thinking; no debe asumirse ninguno.
- La model card contiene un aviso de autor sobre el contenido del README que aqui se resume; no se han podido contrastar los datos de evaluacion interna con un informe externo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Thox-ai/ThoxMOPD-Pilot1a-Expert-Grounding
- Modelo base: https://huggingface.co/Thox-ai/ThoxMOPD-Pilot1a-MixSFT
- Paper GRPO (DeepSeekMath): https://huggingface.co/papers/2402.03300
- Repositorio TRL: https://github.com/huggingface/trl
- arXiv DeepSeekMath: https://arxiv.org/abs/2402.03300

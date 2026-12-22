# Xianren8970/TinyStory-Qwen3-MoE-97M-E12-K2

## Resumen

TinyStory-Qwen3-MoE-97M-E12-K2 es un modelo de generacion de texto en ingles especializado en continuar historias cortas infantiles, desarrollado por el usuario Xianren8970 y publicado en Hugging Face. Se trata de un modelo de arquitectura Mixture-of-Experts (MoE) derivado por poda y destilacion de conocimiento de un modelo profesor mas grande, TinyStory-Qwen3-MoE-193M-E16-K8, entrenado desde cero sobre el dataset TinyStories.

El modelo cuenta con 97,17 millones de parametros totales, de los cuales 61,78 millones estan activos por token, distribuidos en 12 capas transformer con 12 expertos por capa de los que se seleccionan 2 por token. Su ventana de contexto es de 1.024 tokens y su vocabulario de 16.384 tokens. Es relevante como ejemplo de tecnicas de compresion de modelos MoE (poda estructurada de capas, cabezas de atencion y expertos combinada con destilacion) para obtener modelos pequenos y desplegables en hardware muy limitado.

El modelo esta pensado exclusivamente para generacion de historias infantiles en ingles y no debe emplearse como asistente generalista. Su publicacion incluye informacion detallada del proceso de poda, la configuracion de entrenamiento y los pesos en formato BF16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (Qwen3MoeForCausalLM) |
| Parametros totales | 97.169.408 |
| Parametros activos | 61.779.968 por token |
| Longitud de contexto | 1.024 tokens (incluye BOS, prompt y continuacion) |
| Tipos de cuantizacion | no disponible (pesos publicados en BF16) |
| Idiomas soportados | Ingles (en) |
| Licencia | no disponible |
| Formato de pesos | Safetensors (un unico archivo de 194,4 MB, BF16) |
| Capas | 12 |
| Cabezas de consulta / clave-valor | 8 / 4 |
| Expertos por capa / elegidos por token | 12 / 2 |
| Tamano oculto / dimension de cabeza | 1.024 / 128 |
| Tamano intermedio por experto | 96 |
| Vocabulario | 16.384 tokens (BPE byte-level, normalizacion NFC) |
| Tokens especiales | 0 = padding, 1 = BOS, 2 = EOS |
| Modelo base | Xianren8970/TinyStory-Qwen3-MoE-193M-E16-K8 |
| Dataset de entrenamiento | roneneldan/TinyStories |
| Libreria | transformers (requiere transformers==5.5.0) |

## Arquitectura y entrenamiento

El modelo es un transformer causal con bloques MoE de tipo Qwen3Moe. Cada una de las 12 capas contiene 12 expertos con tamano intermedio de 96 y un router que selecciona 2 expertos por token. Los pesos compartidos (embedding y matriz de salida atadas, mas proyecciones de atencion y router) suman 54.702.080 parametros, y los expertos seleccionados anaden 7.077.888 parametros por token. El modelo profesor original tenia 193.238.016 parametros totales, 16 capas, 16 expertos por capa con 8 activos por token y 155.489.280 parametros activos.

El proceso de construccion combino poda estructurada y destilacion de conocimiento. La poda se calibro con 32.768 tokens de entrenamiento y en cada ronda elimino la capa cuya supresion producia la menor entropia cruzada en calibracion, conservando cuatro grupos de atencion por capa (cada grupo con dos cabezas de consulta y un par clave-valor) y ajustando la proyeccion de salida mediante minimos cuadrados regularizados. El router y los 12 expertos retenidos por capa comparten el mismo mapeo de indices, documentado en un archivo `pruning_map.json` incluido en el repositorio. Tras la poda, el estudiante se entreno durante 1.600 pasos adicionales (104.857.600 tokens objetivo) sobre TinyStories con el profesor congelado, usando 4 GPU NVIDIA A40 con batch global de 8 secuencias por GPU, 2 pasos de acumulacion y bloques de 1.024 tokens. La funcion objetivo fue 0,6 x entropia cruzada de siguiente token + 0,4 x divergencia KL(profesor || estudiante) + 0,001 x perdida del router, con AdamW (betas 0,9/0,95, weight decay 0,1, limite de norma de gradiente 1,0) y dos fases de tasa de aprendizaje con calentamiento y decaimiento coseno.

El dataset TinyStories se filtro eliminando 6.601 registros de entrenamiento que coincidian exactamente con historias de validacion tras recortar espacios, quedando 2.112.888 historias de entrenamiento, cada una envuelta con BOS y EOS antes del empaquetado.

## Capacidades

- Generacion de texto en ingles orientada a continuar historias cortas infantiles con vocabulario y sintaxis simples.
- Generacion autoregresiva con muestreo configurable (temperatura, top-p, top-k, supresion de tokens especiales).
- Contexto corto de 1.024 tokens, suficiente para historias infantiles breves pero no para documentos largos.
- No dispone de tool calling ni function calling.
- No dispone de modo de razonamiento explicito ni etiquetas think.
- No dispone de capacidades multimodales (vision, audio) ni de agentes multi-paso.
- Capacidad multilingue limitada al ingles; el tokenizador hereda el vocabulario ingles del profesor.
- Ejecucion en CPU o GPU mediante PyTorch y transformers con implementacion de atencion SDPA y expertos en modo eager.

## Casos de uso

- Generacion de cuentos infantiles automatizados: el modelo puede continuar aperturas breves en ingles y producir historias coherentes de pocos cientos de tokens, adecuado para prototipos de aplicaciones educativas o de lectura infantil donde el contexto no supera 1.024 tokens.
- Investigacion sobre compresion de modelos MoE: sirve como caso de estudio reproducible de poda estructurada (capas, cabezas y expertos) combinada con destilacion, con mapa de poda y configuracion de entrenamiento publicados.
- Experimentos academicos de destilacion de conocimiento: la pareja profesor (193M, E16-K8) y estudiante (97M, E12-K2) permite medir el impacto de reducir expertos activos de 8 a 2 y capas de 16 a 12 sobre la perplejidad.
- Despliegue en hardware muy limitado: con 97M de parametros totales y 194,4 MB en BF16, el modelo cabe en CPU, Raspberry Pi o GPU de gama baja para demos de generacion de texto sin requisitos de infraestructura.
- Generacion de datos sinteticos simples: puede emplearse para producir corpus de historias infantiles en ingles para tareas auxiliares de entrenamiento o evaluacion de modelos mayores en dominio restringido.
- Educacion y divulgacion: ejemplo practico para explicar arquitecturas MoE, router de expertos y tecnicas de poda en cursos o talleres de aprendizaje automatico.
- Pruebas de inferencia con transformers: util para validar flujos de carga de modelos Qwen3MoeForCausalLM con pesos BF16 y tokenizador BPE byte-level en entornos de desarrollo.

## Benchmarks y rendimiento

La model card incluye una seccion de evaluacion que describe la metodologia (dos muestras disjuntas del split de validacion de TinyStories, una fija de 262.144 tokens evaluada cada 50 pasos y otra adicional de 524.288 tokens, ambas con bloques de 1.024 tokens y perplejidad definida como exponencial de la entropia cruzada media en nats), pero la tabla de resultados aparece truncada en la informacion disponible y no se muestran valores numericos de perplejidad ni comparaciones con otros modelos.

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,2 GB en BF16 para los pesos (194,4 MB), mas overhead de activaciones y cache KV; en FP32 seria aproximadamente 0,4 GB.
- GPU recomendadas: cualquier GPU con soporte BF16 (A40, A100, H100, RTX 4090, RTX 3090) o incluso GPUs de gama baja; tambien funciona en CPU.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer moderna e incluso en equipos sin GPU dedicada.
- Opciones de despliegue: transformers 5.5.0 con PyTorch (metodo documentado por el autor, con `attn_implementation="sdpa"` y `experts_implementation="eager"`); no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI, y el formato publicado es Safetensors, no GGUF.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.
- Entrenamiento: el autor uso 4 GPU NVIDIA A40 con precision mixta BF16 y parametros en FP32.

## Comparativa con modelos similares

| Modelo | Parametros totales | Parametros activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TinyStory-Qwen3-MoE-97M-E12-K2 | 97,17M | 61,78M | 1.024 | no disponible | Hugging Face (Xianren8970) |
| TinyStory-Qwen3-MoE-193M-E16-K8 (profesor) | 193,24M | 155,49M | 1.024 | no disponible | Hugging Face (Xianren8970) |
| Modelos TinyStories de referencia (GPT-Neo, GPT-2 small) | no disponible en la informacion | no disponible | no disponible | no disponible | no disponible |

La comparativa se limita al par profesor-estudiante publicado por el mismo autor, ya que no se dispone de datos verificados de otros modelos comparables en la informacion proporcionada. El estudiante reduce parametros totales un 49,7% y parametros activos un 60,3% respecto al profesor, manteniendo el mismo vocabulario, contexto y tokenizador.

## Limitaciones y advertencias

- Dominio muy restringido: entrenado exclusivamente con TinyStories, por lo que su calidad fuera de historias infantiles en ingles sera muy baja.
- Contexto de solo 1.024 tokens, que incluye BOS, prompt y continuacion; prompts largos dejan poco margen para generar.
- Solo ingles; no soporta otros idiomas.
- Licencia no disponible: no se puede confirmar si permite uso comercial, por lo que debe tratarse como uso restringido hasta que el autor la publique.
- Riesgo de alucinacion y de generar contenido incoherente fuera de la distribucion de TinyStories.
- Sesgos heredados del dataset TinyStories y del modelo profesor, no evaluados en la informacion disponible.
- Requiere transformers==5.5.0 y la clase Qwen3MoeForCausalLM; la compatibilidad con versiones anteriores no esta garantizada.
- El ejemplo de continuacion de la model card advierte de que el muestreo puede variar entre dispositivos y versiones de la libreria.
- No hay resultados de benchmarks estandar publicados, solo evaluacion de perplejidad sobre TinyStories (tabla truncada en la informacion disponible).
- El modelo no incluye herramientas de seguridad, filtros de contenido ni soporte para function calling.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xianren8970/TinyStory-Qwen3-MoE-97M-E12-K2
- Modelo profesor: https://huggingface.co/Xianren8970/TinyStory-Qwen3-MoE-193M-E16-K8
- Dataset TinyStories: https://huggingface.co/datasets/roneneldan/TinyStories
- Revision del dataset usada en entrenamiento: https://huggingface.co/datasets/roneneldan/TinyStories/tree/f54c09fd23315a6f9c86f9dc80f725de7d8f9c64
- Mapa de poda (incluido en el repositorio): ./pruning_map.json

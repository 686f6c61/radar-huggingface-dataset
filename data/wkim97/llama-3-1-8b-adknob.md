# wkim97/Llama-3.1-8B-AdKnob

## Resumen

Llama-3.1-8B-AdKnob es un adaptador LoRA (checkpoint PEFT) sobre meta-llama/Llama-3.1-8B-Instruct, desarrollado por Woo Jae Kim y colaboradores (KAIST, a juzgar por los autores del paper) para el articulo "AdKnob: Ad Intensity Control and Labeling for LLM-Native Advertising" presentado en NeurIPS 2026. El modelo aborda un problema muy concreto: el control de la intensidad publicitaria en respuestas generadas por LLM y el etiquetado automatico de los fragmentos de una respuesta que constituyen contenido publicitario. Es, por tanto, una herramienta de investigacion orientada a publicidad nativa en LLM, no un modelo de proposito general.

El modelo parte de la arquitectura Llama 3.1 de 8.000 millones de parametros (transformer decoder-only denso, contexto de 128.000 tokens, GQA), pero el repositorio solo contiene los pesos del adaptador LoRA (0,2 GB), no los pesos completos. El adaptador se entrena con DPO sobre un dataset propio, wkim97/MI-KnobSet, y expone una API de inferencia que permite fijar un nivel de intensidad publicitaria (`level`) y, tras la generacion, etiquetar que frases de la respuesta son publicitarias mediante una funcion `label_response` que devuelve spans y puntuaciones.

Su relevancia es fundamentalmente academica: propone un mecanismo reproducible para estudiar y mitigar el fenomeno de la publicidad encubierta generada por LLM, y para auditar respuestas en busca de contenido promocional no declarado. No esta pensado como modelo de produccion generalista, sino como artefacto de investigacion para experimentos de control y etiquetado de sesgo comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (Llama 3.1) con adaptador LoRA (PEFT) |
| Parametros totales | 8.030 millones (modelo base); el adaptador LoRA ocupa 0,2 GB en el repo |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 128.000 tokens (heredada de Llama 3.1 8B Instruct; no confirmada en la model card) |
| Tipos de cuantizacion | No disponible (el repo solo contiene el adaptador en safetensors; la cuantizacion depende del modelo base) |
| Idiomas soportados | No disponible en la model card (el modelo base Llama 3.1 soporta oficialmente 8 idiomas) |
| Licencia | Llama 3.1 Community License |
| Formato de pesos | safetensors (adaptador LoRA); requiere cargar el modelo base meta-llama/Llama-3.1-8B-Instruct |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Llama-3.1-8B-Instruct, un transformer decoder-only denso con atencion GQA (32 cabezas de consulta, 8 de clave/valor), RoPE y normalizacion RMSNorm. El adaptador LoRA modifica las proyecciones del modelo base; el repositorio incluye la configuracion PEFT necesaria para cargarlo junto al modelo base mediante la funcion `load_model` del paquete `adknob`.

El entrenamiento se realiza con DPO (Direct Preference Optimization) sobre el dataset wkim97/MI-KnobSet, segun indican los tags del repositorio. El objetivo es doble: (1) permitir condicionar la generacion a un nivel de intensidad publicitaria (`level`) introducido en el prompt mediante `encode_prompt`, y (2) aprender a etiquetar respuestas publicitarias, funcion que se materializa en `label_response`, que devuelve spans de texto y puntuaciones comparadas contra un umbral `TAU`. El paper asociado (arXiv 2611.00822) describe el metodo completo; la model card no detalla el numero de tokens de entrenamiento ni la composicion exacta del dataset.

## Capacidades

- Generacion de texto condicionada a un nivel de intensidad publicitaria configurable (parametro `level`).
- Etiquetado de respuestas: identificacion de spans publicitarios con puntuaciones de confianza (`label_response`, umbral `TAU`).
- Razonamiento y generacion de texto generalista heredados del modelo base Llama-3.1-8B-Instruct.
- Soporte multilingue limitado a lo que ofrece el modelo base (8 idiomas oficiales).
- No se documenta soporte de tool calling, function calling ni capacidades de agente especificas del adaptador; las heredadas del base no se verifican en la model card.
- No se documentan capacidades de vision, audio ni modo de razonamiento explicito.

## Casos de uso

- Auditoria de respuestas publicitarias: dado un par (marca, copy) y una pregunta de usuario, el modelo genera una respuesta y `label_response` identifica que frases son promocionales, permitiendo medir la tasa de publicidad encubierta en asistentes desplegados.
- Investigacion sobre publicidad nativa en LLM: el parametro `level` permite generar respuestas con distintos grados de intensidad publicitaria para estudiar como afecta a la calidad percibida y a la confianza del usuario.
- Construccion de datasets etiquetados: el pipeline de etiquetado sirve para anotar corpus de respuestas con marcas de contenido publicitario, util para entrenar clasificadores o filtros.
- Evaluacion de robustez de asistentes: comparar la salida del adaptador con la del modelo base para cuantificar cuanto sesgo comercial introduce el ajuste.
- Red teaming de sesgo comercial: generar respuestas con marcas concretas y analizar si el modelo favorece sistematicamente ciertas marcas o sectores.
- Docencia y reproduccion cientifica: el codigo en github.com/wkim97/AdKnob y el checkpoint permiten reproducir los experimentos del paper en un solo GPU consumer (el adaptador es ligero; el base 8B en 4 bits cabe en 24 GB).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el adaptador LoRA ocupa 0,2 GB, pero requiere el modelo base Llama-3.1-8B-Instruct. En FP16 el base necesita ~16 GB de VRAM; en cuantizacion 4 bits (NF4/GGUF Q4) baja a ~6-7 GB.
- GPU recomendadas: A100 40/80 GB, H100 para FP16 sin cuantizar; RTX 4090 (24 GB) para FP16 con margen; RTX 3090/4080 (16-24 GB) para FP16 o 8 bits.
- Cabe en GPU consumer: si, en RTX 3060 12 GB o superior usando cuantizacion 4 bits del modelo base.
- Opciones de despliegue: el paquete `adknob` (load_model, encode_prompt, label_response) es la via oficial; al ser PEFT, tambien se puede servir con vLLM o TGI cargando el adaptador sobre el base, y con llama.cpp/Ollama si se fusionan los pesos y se convierten a GGUF (no documentado por el autor).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Llama-3.1-8B-AdKnob | 8B + LoRA | 128k (heredado) | Control y etiquetado de publicidad | Llama 3.1 Community | Hugging Face (adaptador) |
| meta-llama/Llama-3.1-8B-Instruct | 8B | 128k | Asistente generalista | Llama 3.1 Community | Hugging Face |
| Modelos de moderacion/etiquetado tipo Llama Guard 3 8B | 8B | 128k | Clasificacion de contenido | Llama 3.1 Community | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada. La comparativa se limita a parametros, contexto y licencia.

## Limitaciones y advertencias

- Es un adaptador de investigacion: no se han publicado evaluaciones independientes de calidad, sesgo o robustez.
- Riesgo de alucinacion: el modelo base Llama 3.1 8B alucina; el adaptador no corrige este comportamiento y puede amplificarlo al generar contenido promocional.
- Sesgo comercial inducido: por diseno, el modelo favorece la insercion de contenido publicitario segun el nivel configurado; no debe usarse como asistente neutral sin auditoria.
- Idiomas: la model card no declara idiomas; el comportamiento en castellano no esta verificado.
- Licencia: Llama 3.1 Community License impone restricciones de uso comercial (limite de 700 millones de usuarios mensuales, obligacion de atribucion "Built with Llama", etc.); revisar antes de cualquier despliegue.
- Dependencia del modelo base: requiere descargar meta-llama/Llama-3.1-8B-Instruct y aceptar su licencia; el repo solo contiene el adaptador.
- Dataset de entrenamiento (MI-KnobSet) no documentado en detalle: se desconoce su composicion, tamano y posibles sesgos de dominio (marcas, sectores, idioma).
- Fecha de creacion del repo (2026-12-02) y referencia a NeurIPS 2026: verificar la vigencia y el estado de revision del paper antes de citarlo.

## Enlaces

- Hugging Face: https://huggingface.co/wkim97/Llama-3.1-8B-AdKnob
- Modelo base: https://huggingface.co/meta-llama/Llama-3.1-8B-Instruct
- Dataset: https://huggingface.co/datasets/wkim97/MI-KnobSet
- Paper: https://arxiv.org/abs/2611.00822
- Codigo: https://github.com/wkim97/AdKnob

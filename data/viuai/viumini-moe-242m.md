# ViuAI/ViuMini-MoE-242M

## Resumen

ViuMini-MoE-242M es un modelo de lenguaje de tipo transformer denso publicado por ViuAI bajo licencia Apache 2.0. Segun la informacion disponible, se trata de la version previa de la familia ViuMini, un modelo orientado a hindi, hinglish e ingles con arquitectura basada en el diseno de SmolLM y atención con Grouped-Query Attention (GQA). El repositorio tiene un tamano de 12,4 GB y la model card lo presenta como el antecesor del modelo denso de 360M que lo sustituye.

La model card del repositorio describe principalmente el modelo sucesor, ViuMini-Dense-360M, y menciona que el antiguo ViuMini-MoE-242M activaba aproximadamente 166M parametros por token, con unos 76M inactivos. No se detallan en la informacion proporcionada las especificaciones completas del modelo 242M original (numero de capas, dimension oculta, contexto o composicion exacta del dataset de entrenamiento), por lo que varios datos se indican como no disponibles.

El interes de este modelo radica en su caracter de modelo pequeno para despliegue en dispositivo (telefonos, portatiles y GPUs de consumo), con soporte nativo de hindi y hinglish, un nicho poco cubierto por los SLM occidentales. No obstante, al haber sido reemplazado por el modelo denso de 360M y contar con cero descargas en el momento de la consulta, debe considerarse principalmente como referencia historica o para experimentacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso con GQA (segun tags; la model card describe el sucesor denso de 32 capas) |
| Parametros totales | 242M (segun el identificador del modelo); no se detalla el desglose exacto |
| Parametros activos | No aplica (modelo denso; la model card indica que el modelo antiguo activaba ~166M por token) |
| Longitud de contexto | No disponible para el 242M (el sucesor soporta 2.048 tokens) |
| Tipos de cuantizacion | No disponible de forma explicita; se menciona cuantizacion de 4 bits para el sucesor |
| Idiomas soportados | Hindi (hi), ingles (en); hinglish segun los tags |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch (safetensors/bin segun el repositorio); no se confirma GGUF en la informacion disponible |

## Arquitectura y entrenamiento

Segun los tags del repositorio, el modelo es un transformer denso con Grouped-Query Attention y referencias a la familia Gemma 4 en el diseno de normalizacion. La model card disponible describe con detalle el modelo sucesor ViuMini-Dense-360M: 32 capas, dimension oculta de 960, 15 cabezas de consulta y 5 cabezas KV (GQA 3:1), feed-forward SwiGLU de 2.624, vocabulario de 48.000 tokens con embeddings atados, QK-Norm puro de estilo Gemma 4 y RoPE con theta de 500.000. Para el modelo 242M original no se proporcionan estos valores, por lo que se desconoce su profundidad, dimension y configuracion de atencion exacta.

En cuanto al entrenamiento, la model card del sucesor indica un dataset de 126.500 millones de tokens en 2.109 archivos Parquet, con corpus de hindi y devanagari (Ramayana, Mahabharata, Vedas, literatura y noticias), hinglish coloquial, razonamiento y codigo (DeepSeek-R1, Orca math, GSM8K, Python), gobernanza y derecho indio, y pares de traduccion AI4Bharat Samanantar. No se especifica si el modelo 242M se entreno con este mismo corpus ni si hubo fases de RLHF o DPO; la informacion disponible no lo confirma.

## Capacidades

- Generacion de texto en hindi, hinglish e ingles.
- Razonamiento basico y respuesta a preguntas, segun el enfoque del corpus de entrenamiento del sucesor.
- Generacion de codigo Python y resolucion de problemas matematicos (GSM8K, Orca math) segun la composicion del dataset descrito.
- Capacidad multilingue limitada a hindi, hinglish e ingles.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso: no confirmadas para este modelo.
- Vision, audio o modo de pensamiento explicito: no disponible.

## Casos de uso

- Asistente conversacional en hindi y hinglish: el modelo puede gestionar dialogos cotidianos y consultas en lengua vernacula india, un nicho con poca oferta en modelos pequenos, adecuado para chatbots de atencion al cliente en el mercado indio.
- Despliegue en dispositivo: con 242M parametros, es viable ejecutarlo en telefonos y portatiles de gama media, lo que permite asistentes sin conexion y con privacidad de datos.
- Traduccion hindi-ingles: el corpus de pares Samanantar sugiere utilidad para traduccion automatica de frases cortas en entornos con recursos limitados.
- Procesamiento de documentos legales y administrativos indios: el entrenamiento con la Constitucion, BNS/BNSS/BSA 2023 y circulares del RBI lo hace apto para resumen y busqueda en textos normativos.
- Generacion de codigo en entornos educativos: puede asistir en ejercicios de Python y algoritmos basicos, integrándose en herramientas de aprendizaje.
- Prototipado rapido de NLP en hindi: util como modelo base para fine-tuning en tareas especificas (clasificacion, extraccion de entidades) por su licencia permisiva y bajo coste de inferencia.
- Filtrado y moderacion de contenido en hinglish: puede clasificar y filtrar conversaciones coloquiales en redes sociales gracias a su entrenamiento con dialogos informales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 242M parametros, aproximadamente 0,5 GB en FP16 y en torno a 0,15-0,25 GB en cuantizacion de 4 bits (estimacion a partir del tamano, no confirmada por el autor).
- GPU recomendadas: cualquier GPU de consumo moderna (RTX 3060, RTX 4090) es sobradamente suficiente; tambien CPUs modernas y aceleradores moviles.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU con 2 GB o mas de VRAM, y en telefonos de gama media.
- Opciones de despliegue: PyTorch nativo; llama.cpp, Ollama, vLLM y LM Studio son compatibles con arquitecturas densas estandar, aunque no se confirma que existan pesos GGUF publicados.
- Latencia y throughput: no disponibles para este modelo; la model card del sucesor menciona mas de 100 tokens por segundo en dispositivos moviles con cuantizacion de 4 bits.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| ViuMini-MoE-242M | 242M | No disponible | hi, en, hinglish | Apache 2.0 | Modelo denso segun tags; reemplazado por ViuMini-Dense-360M |
| SmolLM-360M | 360M | 2.048 tokens (referencia del diseno) | Principalmente ingles | Apache 2.0 | Base arquitectonica citada por el autor |
| ViuMini-Dense-360M | 366,6M | 2.048 tokens | hi, en, hinglish | Apache 2.0 | Sucesor directo, 100% de parametros activos por token |

## Limitaciones y advertencias

- Modelo sustituido por el autor: la model card recomienda el denso de 360M, que supera al 242M en capacidad cognitiva por token segun sus propias afirmaciones.
- Cero descargas y un solo like en el momento de la consulta: senal de escasa validacion por parte de la comunidad; no hay evidencia independiente de calidad.
- Riesgo de alucinacion: al ser un modelo pequeno entrenado con un corpus muy especifico, es probable que invente hechos fuera de los dominios cubiertos.
- Sesgos: el corpus esta centrado en fuentes religiosas, literarias y normativas indias, lo que puede introducir sesgos culturales y de representacion.
- Limitacion de idioma: fuera de hindi, hinglish e ingles el rendimiento sera muy limitado o nulo.
- Contexto corto: el sucesor esta limitado a 2.048 tokens; el 242M probablemente tenga una ventana igual o menor, insuficiente para documentos largos.
- Licencia Apache 2.0: permite uso comercial sin restricciones adicionales, pero no hay garantias de calidad ni soporte del autor.
- Posible confusion documental: la model card del repositorio describe el modelo 360M, no el 242M, por lo que las especificaciones del 242M deben tratarse con cautela.

## Enlaces

- Hugging Face: https://huggingface.co/ViuAI/ViuMini-MoE-242M
- Dataset de preentrenamiento citado: ViuAI/viu-mini-raw-pretrain
- Repositorio del sucesor (referenciado en la model card): https://huggingface.co/ViuAI/ViuMini-Dense-360M

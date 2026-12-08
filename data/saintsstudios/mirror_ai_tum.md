# SaintsStudios/Mirror_AI_TUM

## Resumen

Mirror AI (English ↔ Tumbuka) es un modelo de traducción automática neuronal bidireccional desarrollado por SaintsStudios. Se trata de un Transformer Seq2Seq encoder-decoder de pequeno tamano (21,5 millones de parametros) disenado especificamente para la traduccion entre ingles (`en`) y tumbuka (`tum`), una lengua bantú hablada principalmente en Malawi, Zambia y Tanzania. El modelo aborda la escasez de recursos tecnologicos para lenguas de bajos recursos, ofreciendo una via de traduccion automatica alli donde los grandes modelos multilingues suelen tener un rendimiento deficiente.

La arquitectura emplea normalizacion Pre-LN, bloques feed-forward con SwiGLU y un vocabulario SentencePiece conjunto de 16.000 tokens. Con una dimension de modelo de 256 y 4 capas tanto en encoder como en decoder, el modelo esta optimizado para ser ligero y desplegable en hardware modesto, lo que resulta relevante para contextos con recursos computacionales limitados.

El modelo se distribuye bajo licencia Apache 2.0, lo que permite uso comercial sin restricciones significativas, y esta disponible en formato PyTorch (`model.pt`) y GGUF. Su enfoque en un par de idiomas concreto lo posiciona como una alternativa especializada frente a modelos multilingues genericos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Seq2Seq encoder-decoder con Pre-LN y SwiGLU |
| Parametros totales | 21.524.656 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (codificacion posicional sinusoidal con max_len=5000 en el codigo de ejemplo) |
| Tipos de cuantizacion | GGUF (disponible); cuantizaciones especificas no detalladas |
| Idiomas soportados | Ingles (`en`), tumbuka (`tum`) |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch (`model.pt`), GGUF, safetensors (segun metadatos del repo) |

## Arquitectura y entrenamiento

El modelo es un Transformer Seq2Seq clasico con encoder y decoder, cada uno con 4 capas. Utiliza normalizacion Pre-LN (LayerNorm aplicado antes de cada subcapa de atencion y feed-forward, antes de la conexion residual), lo que mejora el flujo de gradientes y la estabilidad del entrenamiento frente a la variante Post-LN. Los bloques feed-forward emplean SwiGLU en lugar de MLP con ReLU/GELU, con una dimension interna de 1.024 y una dimension de modelo de 256. La atencion tiene 8 cabezas de 32 dimensiones cada una. El dropout es de 0,1 y se aplica a auto-atencion, atencion cruzada y SwiGLU. La codificacion posicional es sinusoidal absoluta fija.

El vocabulario es un SentencePiece conjunto de 16.000 tokens (`sp_joint.model`). La direccion de traduccion se controla mediante tokens especiales antepuestos a la frase fuente: `<2en>` para tumbuka→ingles y `<2tum>` para ingles→tumbuka. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion exacta del dataset (mas alla de la referencia a `SaintsStudios/Tumbuka_Language`) ni sobre si se aplicaron tecnicas de RLHF o DPO. El modelo esta entrenado desde cero para esta tarea especifica, no es un fine-tuning de un modelo mayor.

## Capacidades

- Traduccion bidireccional ingles ↔ tumbuka mediante tokens de control de direccion.
- Generacion de texto Seq2Seq con decodificacion autoregresiva.
- Tokenizacion SentencePiece conjunta para ambos idiomas.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No dispone de modo thinking, vision ni audio.
- Capacidad multilingue limitada exclusivamente a los dos idiomas entrenados.
- No es un modelo de chat ni de instrucciones; su unica funcion es la traduccion.

## Casos de uso

- Traduccion de documentacion administrativa y sanitaria al tumbuka: el modelo puede traducir textos del ingles al tumbuka para servicios publicos en Malawi y Zambia, donde esta lengua es vehicular, reduciendo la barrera idiomatica en contextos de atencion al ciudadano.
- Localizacion de interfaces y contenido digital: integracion en pipelines de localizacion para traducir cadenas de texto de aplicaciones moviles y webs al tumbuka, aprovechando su naturaleza ligera para ejecucion en servidores modestos.
- Preservacion linguistica y corpus paralelos: uso del modelo para generar traducciones preliminares que luego revisores humanos corrigen, acelerando la creacion de corpus paralelos ingles-tumbuka para investigacion linguistica.
- Traduccion en entornos con conectividad limitada: al ser un modelo de 21,5 millones de parametros y disponible en GGUF, puede desplegarse en dispositivos de borde o portatiles sin GPU dedicada, util en zonas rurales con infraestructura limitada.
- Apoyo a la ensenanza de lenguas: generacion de traducciones de referencia para materiales educativos bilingues, con supervision docente posterior.
- Traduccion de comunicaciones comunitarias: boletines, avisos y mensajes de ONGs traducidos del ingles al tumbuka para difusion local, donde el volumen no justifica un servicio de traduccion profesional.
- Investigacion en traduccion de bajos recursos: servir como linea base o componente en experimentos de aumentacion de datos y comparacion de arquitecturas para lenguas bantúes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precision completa (21,5 millones de parametros en float32 ocupan aproximadamente 86 MB de pesos, mas overhead de activaciones y tokenizador). En la practica, el modelo cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: no requiere GPU dedicada; funciona en CPU. Cualquier GPU con al menos 2 GB de VRAM (GTX 1050, RTX 3050, etc.) es suficiente. Para lotes grandes, una RTX 4090 o A100 no aportan ventaja significativa dado el tamano.
- Cabe en GPU consumer: si, en practicamente todas las GPU modernas e incluso en Raspberry Pi y dispositivos moviles de gama alta.
- Opciones de despliegue: PyTorch nativo (codigo de ejemplo en la model card), llama.cpp/Ollama mediante el formato GGUF disponible, y despliegue custom con SentencePiece. No se menciona soporte nativo en vLLM ni TGI.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. Dado el tamano, se espera latencia de milisegundos por frase en CPU moderna y throughput alto en GPU, pero no hay cifras oficiales.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mirror AI (English ↔ Tumbuka) | 21,5 M | no disponible | en, tum | Apache 2.0 | Hugging Face (PyTorch, GGUF) |
| NLLB-200 (Meta) | 600 M – 54 B | 512 tokens | 200 idiomas (incluye tum) | CC-BY-NC 4.0 | Hugging Face |
| M2M-100 (Meta) | 418 M – 12 B | 1024 tokens | 100 idiomas | MIT | Hugging Face |
| Helsinki-NLP opus-mt-en-* | 70-300 M | 512 tokens | pares especificos | CC-BY 4.0 | Hugging Face |

Mirror AI se distingue por su especializacion y ligereza extrema, pero carece de datos publicados de calidad (BLEU, chrF) que permitan comparar su rendimiento real frente a NLLB-200 o M2M-100, que cubren el tumbuka entre sus idiomas. La licencia Apache 2.0 es mas permisiva que la CC-BY-NC de NLLB-200 para uso comercial. No se dispone de benchmarks que confirmen superioridad o paridad con estos modelos multilingues en el par en-tum.

## Limitaciones y advertencias

- No se han publicado metricas de calidad de traduccion (BLEU, chrF, COMET), por lo que se desconoce su rendimiento real frente a alternativas.
- Modelo de muy pequeno tamano (21,5 M de parametros): la calidad en frases largas, terminologia tecnica o estructuras complejas probablemente sea limitada en comparacion con modelos multilingues grandes.
- Riesgo de alucinacion y omision de contenido en traducciones, especialmente con entradas fuera de dominio.
- Entrenado exclusivamente para en↔tum; no generaliza a otros idiomas ni tareas.
- No es un modelo de instrucciones ni de chat: no debe usarse para generacion libre ni conversacion.
- La longitud de contexto efectiva no esta documentada; el codigo de ejemplo asume max_len=5000 posiciones, pero el rendimiento mas alla de frases cortas o parrafos no esta validado.
- Sesgos linguisticos posibles derivados del corpus de entrenamiento (registro, dialecto del tumbuka, dominio), no documentados.
- Aunque la licencia Apache 2.0 permite uso comercial, la ausencia de evaluacion publica desaconseja su uso en produccion sin validacion humana previa.
- El repo ocupa 3,8 GB, lo que sugiere la presencia de multiples artefactos (posiblemente GGUF y checkpoints), pero no se detalla su contenido exacto.

## Enlaces

- Hugging Face: https://huggingface.co/SaintsStudios/Mirror_AI_TUM
- Dataset: https://huggingface.co/datasets/SaintsStudios/Tumbuka_Language
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion disponible.

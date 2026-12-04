# veripazari/turkish-base-bert-punctuation-correction

## Resumen

`turkish-base-bert-punctuation-correction` es un modelo BERT base ajustado para la tarea de restauracion de puntuacion en texto turco. Lo desarrolla originalmente el grupo **ytu-ce-cosmos** (Universidad Tecnica de Yildiz) y esta version concreta la archiva y redistribuye el usuario `veripazari` en Hugging Face. El modelo resuelve el problema de anadir signos de puntuacion (punto, coma, punto y coma, dos puntos, apostrofo, etc.) a texto turco que carece de ellos, algo habitual en transcripciones ASR, mensajes informales o texto normalizado.

Se trata de un modelo de clasificacion de tokens (token-classification) construido sobre `ytu-ce-cosmos/turkish-base-bert-uncased`, con 110.033.673 parametros y pesos en safetensors. Forma parte de una familia de modelos turcos (junto con un modelo hermano de correccion de mayusculas) presentada en el articulo *Scaling BERT Models for Turkish Automatic Punctuation and Capitalization Correction* (ASYU 2024). Es relevante para pipelines de preprocesado de texto turco, especialmente en sistemas de reconocimiento de voz y normalizacion de texto donde la puntuacion se pierde.

La licencia es MIT, lo que permite uso comercial sin restricciones practicas. El tamano del repositorio es de 0,9 GB y el modelo esta etiquetado exclusivamente para el idioma turco (`tr`).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT base (transformer encoder) para clasificacion de tokens |
| Parametros totales | 110.033.673 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (tipico de BERT base: 512 tokens, no confirmado en la model card) |
| Tipos de cuantizacion | no disponible (pesos safetensors en fp32; cuantizacion no documentada) |
| Idiomas soportados | turco (tr) |
| Licencia | MIT |
| Formato de pesos | safetensors, TensorFlow (tf) |

## Arquitectura y entrenamiento

El modelo es un BERT base encoder-only adaptado mediante fine-tuning a una cabeza de clasificacion de tokens. Cada token recibe una etiqueta que corresponde a un signo de puntuacion (por ejemplo `'!'`, `'?'`, `'.'`, `','`, `'-'`, `':'`, `';'`, `"'"`) o a la clase `non` cuando no procede insertar puntuacion. El modelo base es `ytu-ce-cosmos/turkish-base-bert-uncased`, un BERT entrenado especificamente para turco y descrito en el articulo *Developing and Evaluating Tiny to Medium-Sized Turkish BERT Models* (arXiv:2307.14134).

El entrenamiento se enmarca en el trabajo *Scaling BERT Models for Turkish Automatic Punctuation and Capitalization Correction* (Saoud et al., ASYU 2024, IEEE). La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO (no procede en una tarea de etiquetado). El modelo se entrena y ejecuta con soporte de TensorFlow y PyTorch via `transformers`; el entrenamiento original conto con apoyo de Cloud TPU del programa TensorFlow Research Cloud (TFRC) de Google. La innovacion principal es el enfoque de dos etapas (puntuacion + mayusculas) con modelos BERT especializados que se combinan en un pipeline end-to-end.

## Capacidades

- Restauracion de puntuacion en texto turco sin signos: inserta punto, coma, punto y coma, dos puntos, apostrofo, guion, signos de interrogacion y exclamacion.
- Clasificacion de tokens a nivel de subword (maneja tokens `##` de WordPiece).
- Integracion en pipeline end-to-end junto con el modelo hermano de correccion de mayusculas (`turkish-base-bert-capitalization-correction`).
- Preprocesado de texto turco: normalizacion de caracteres (conversion de `I` a `ı`, minusculas, eliminacion de caracteres no alfanumericos).
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni comportamiento de agente.
- No soporta vision, audio ni modo de razonamiento explicito.
- Capacidad multilingue limitada exclusivamente al turco.

## Casos de uso

- **Post-procesado de transcripciones ASR en turco**: los sistemas de reconocimiento de voz suelen devolver texto sin puntuacion; este modelo anade los signos necesarios para hacer la transcripcion legible antes de almacenarla o mostrarla.
- **Normalizacion de texto de entrada en chatbots turcos**: antes de pasar el texto del usuario a un LLM o a un clasificador de intenciones, el modelo restaura la puntuacion para mejorar la segmentacion de frases y la calidad del analisis posterior.
- **Preprocesado para traduccion automatica turco-a-otro idioma**: la puntuacion correcta mejora la alineacion de frases y la calidad de los sistemas de traduccion basados en secuencias.
- **Limpieza de corpus turcos para entrenamiento**: corpus extraidos de redes sociales, foros o mensajes informales suelen carecer de puntuacion; el modelo permite normalizarlos antes de usarlos en el entrenamiento de modelos mayores.
- **Generacion de subtitulos**: en pipelines de subtitulado automatico en turco, el modelo anade puntuacion a los segmentos generados por ASR para cumplir estandares de accesibilidad.
- **Sistemas de dictado y toma de notas**: aplicaciones de dictado por voz en turco pueden usar el modelo para devolver texto puntuado al usuario en tiempo de ejecucion.
- **Enriquecimiento de documentos historicos o digitalizados**: textos turcos digitalizados sin puntuacion pueden procesarse para mejorar su legibilidad y su indexacion en motores de busqueda.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de precision, recall o F1 para la tarea de puntuacion, ni comparaciones cuantitativas con otros modelos. El articulo asociado (Saoud et al., ASYU 2024) podria contener dichas metricas, pero no se han proporcionado en la informacion disponible.

## Requisitos de hardware

- **VRAM estimada para inferencia**: con 110 millones de parametros en fp32, el modelo ocupa aproximadamente 440 MB de pesos; en fp16, unos 220 MB. La VRAM total necesaria para inferencia con batch pequeno es inferior a 1 GB.
- **GPU recomendadas**: cualquier GPU consumer moderna es suficiente. Una RTX 3060, RTX 4060 o superior ejecuta el modelo sin problemas. Para despliegues de alto throughput, una T4, A10G o A100 ofrecen margen sobrado.
- **Cabe en GPU consumer**: si, en practicamente cualquier GPU consumer con al menos 2 GB de VRAM, e incluso en CPU para inferencia por lotes.
- **Opciones de despliegue**: `transformers` (PyTorch y TensorFlow), pipeline `ner` de Hugging Face, ONNX Runtime, TensorFlow Serving. No se documenta soporte nativo para vLLM, llama.cpp u Ollama (orientados a modelos generativos, no a clasificacion de tokens).
- **Latencia y throughput estimados**: no disponibles en la informacion proporcionada. Por el tamano del modelo, se espera latencia de milisegundos por frase en GPU y decenas de milisegundos en CPU, pero no hay datos confirmados.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| veripazari/turkish-base-bert-punctuation-correction | 110 M | no disponible | Puntuacion turca | MIT | Hugging Face |
| ytu-ce-cosmos/turkish-base-bert-punctuation-correction (original) | 110 M | no disponible | Puntuacion turca | MIT | Hugging Face |
| ytu-ce-cosmos/turkish-base-bert-capitalization-correction | no disponible | no disponible | Mayusculas turcas | MIT | Hugging Face |
| BERT base multilingue (bert-base-multilingual-cased) | 178 M | 512 | Generico (no especifico de puntuacion) | Apache 2.0 | Hugging Face |

La comparativa se limita a la familia de modelos turcos de ytu-ce-cosmos y al BERT multilingue generico. No se dispone de datos de rendimiento comparativo entre ellos en la informacion proporcionada.

## Limitaciones y advertencias

- **Especifico de turco**: el modelo solo esta entrenado y evaluado para turco; no debe usarse con otros idiomas.
- **Riesgo de alucinacion de puntuacion**: al ser un clasificador de tokens, puede insertar puntuacion incorrecta en contextos ambiguos o en texto con estructuras atipicas (listas, abreviaturas, numeros).
- **Dependencia del preprocesado**: el pipeline de ejemplo requiere una funcion `preprocess` concreta (normalizacion de `I` a `ı`, minusculas, eliminacion de caracteres); usarlo sin ese preprocesado puede degradar los resultados.
- **Contexto limitado**: al ser BERT base, la ventana tipica es de 512 tokens; textos mas largos deben segmentarse. Este dato no se confirma explicitamente en la model card.
- **Sesgos**: no se documentan sesgos especificos, pero al entrenarse sobre corpus turcos puede reflejar sesgos de dominio (formal vs. informal, regiones, etc.).
- **Licencia MIT**: permite uso comercial y modificacion sin restricciones practicas, pero se recomienda conservar la atribucion al trabajo original (ytu-ce-cosmos) y citar los articulos asociados.
- **Version archivada por terceros**: esta copia la mantiene `veripazari`, no el autor original; para produccion conviene verificar que los pesos coinciden con el repositorio original de ytu-ce-cosmos.
- **Sin benchmarks publicados**: no hay metricas de calidad disponibles en la informacion proporcionada, por lo que la evaluacion en el dominio objetivo es responsabilidad del usuario.

## Enlaces

- Modelo en Hugging Face (esta version): https://huggingface.co/veripazari/turkish-base-bert-punctuation-correction
- Modelo original: https://huggingface.co/ytu-ce-cosmos/turkish-base-bert-punctuation-correction
- Modelo base: https://huggingface.co/ytu-ce-cosmos/turkish-base-bert-uncased
- Modelo hermano de mayusculas: https://huggingface.co/ytu-ce-cosmos/turkish-base-bert-capitalization-correction
- Articulo ASYU 2024 (Saoud et al.): *Scaling BERT Models for Turkish Automatic Punctuation and Capitalization Correction*
- Articulo arXiv:2307.14134 (Kesgin et al.): https://arxiv.org/abs/2307.14134
- Plataforma VeriPazari: https://veripazari.com.tr
- TensorFlow Research Cloud: https://sites.research.google/trc/about/

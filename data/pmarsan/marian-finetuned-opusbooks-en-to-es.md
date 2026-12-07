# pmarsan/marian-finetuned-opusbooks-en-to-es

## Resumen

marian-finetuned-opusbooks-en-to-es es un modelo de traduccion automatica ingles a castellano desarrollado por el usuario pmarsan. Se trata de un ajuste fino (fine-tuning) del modelo Helsinki-NLP/opus-mt-en-es, que a su vez es un modelo MarianMT entrenado por el grupo Language Technology Research Group de la Universidad de Helsinki dentro del proyecto OPUS. El objetivo del ajuste es especializar el modelo base en un dominio concreto, presumiblemente el corpus de libros paralelos OPUS Books, aunque la model card no documenta explicitamente el conjunto de datos de entrenamiento.

El modelo emplea una arquitectura transformer encoder-decoder de tipo Marian, con 77.484.009 parametros totales (aproximadamente 77,5 millones), lo que lo situa en la gama ligera de modelos de traduccion. Su tamano compacto permite desplegarlo en hardware modesto, incluidas GPU de consumo, con latencias bajas para tareas de traduccion por lotes o en tiempo real.

La relevancia de este modelo es acotada: se publico con una model card autogenerada por el Trainer de Hugging Face, sin documentacion adicional sobre el dataset, las limitaciones o los casos de uso previstos. Reporta un BLEU de 22,4986 y una perdida de evaluacion de 1,9241 sobre un conjunto de validacion no especificado. La licencia Apache 2.0 facilita su uso comercial, pero la ausencia de documentacion exige validacion propia antes de llevarlo a produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (MarianMT) |
| Parametros totales | 77.484.009 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors, compatible con cuantizacion a 8 y 4 bits mediante herramientas externas) |
| Idiomas soportados | ingles (origen) y castellano (destino) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un fine-tuning de Helsinki-NLP/opus-mt-en-es, que pertenece a la familia MarianMT: una arquitectura transformer encoder-decoder con atencion multi-cabeza estandar, disenada originalmente por Microsoft Research y adoptada por el proyecto OPUS de la Universidad de Helsinki para traduccion neuronal. MarianMT emplea un tokenizador SentencePiece con vocabulario compartido entre origen y destino, y en el caso de los modelos opus-mt se entrena sobre corpus paralelos del proyecto OPUS.

El ajuste fino se realizo con los siguientes hiperparametros segun la model card: learning rate de 2e-05, tamano de lote de entrenamiento de 32, tamano de lote de evaluacion de 64, semilla 42, optimizador AdamW con betas (0,9, 0,999) y epsilon 1e-08, scheduler lineal, 3 epocas y precision mixta nativa AMP. Se emplearon Transformers 5.24.0, PyTorch 2.14.1+cu130, Datasets 4.8.5 y Tokenizers 0.23.3. El dataset de entrenamiento no se especifica en la model card ("unknown dataset"), aunque el nombre del modelo sugiere el uso del corpus OPUS Books, una coleccion de textos literarios y de dominio publico alineados.

No se documenta el numero de tokens de entrenamiento, la composicion exacta del dataset, ni si se aplicaron tecnicas de RLHF o DPO. Tampoco se describe ninguna innovacion tecnica adicional: es un fine-tuning convencional de un modelo de traduccion preentrenado.

## Capacidades

- Traduccion de texto de ingles a castellano, tarea principal y unica documentada.
- Generacion de texto condicionada a la tarea de traduccion (pipeline text2text-generation).
- Manejo de frases y parrafos de longitud moderada, limitado por la ventana de contexto del modelo base (no documentada, tipicamente 512 tokens en MarianMT).
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidad multilingue limitada a la direccion en a es; no traduce desde o hacia otros idiomas.
- No se documentan modos especiales como thinking mode, vision ni audio.

## Casos de uso

- Traduccion de documentacion tecnica del ingles al castellano: el modelo puede procesar parrafos de manuales y guias, aunque su dominio de ajuste (libros) exige validacion sobre terminologia especializada.
- Localizacion de contenido editorial: traduccion de articulos, entradas de blog o capitulos de libros, aprovechando el ajuste sobre el corpus OPUS Books si este se confirma.
- Preprocesamiento de datasets multilingues: generacion de versiones en castellano de corpus en ingles para tareas de entrenamiento o evaluacion posteriores.
- Traduccion por lotes en pipelines de datos: su tamano de 77,5 millones de parametros permite procesar grandes volumenes de texto en GPU de consumo con throughput alto.
- Prototipado rapido de sistemas de traduccion: al ser un modelo ligero con licencia Apache 2.0, sirve como linea base antes de adoptar modelos mayores.
- Traduccion asistida en herramientas internas: integracion en editores o CMS para sugerencias de traduccion que un humano revisa despues, dado el BLEU moderado reportado.
- Investigacion en traduccion automatica: punto de partida para experimentos de fine-tuning adicional o comparativas de dominio.

## Benchmarks y rendimiento

La model card declara los siguientes resultados sobre un conjunto de evaluacion no especificado:

| Metrica | Valor |
|---|---|
| BLEU | 22,4986 |
| Loss (evaluacion) | 1,9241 |
| Tiempo de preparacion del modelo | 0,006 |

El model-index oficial no contiene resultados adicionales. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, WMT) en la informacion disponible, ni comparaciones con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 310 MB solo para pesos (77,5 M de parametros x 4 bytes), mas overhead de activaciones y tokenizador; en la practica, menos de 1 GB.
- VRAM estimada en fp16: aproximadamente 155 MB para pesos, con overhead total inferior a 1 GB.
- VRAM estimada en cuantizacion de 8 bits: aproximadamente 78 MB para pesos.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; funciona en GTX 1050 Ti, RTX 3060, RTX 4090, A100 o H100 sin problemas de capacidad.
- Cabe holgadamente en GPU de consumo, incluidas las integradas con soporte CUDA o incluso en CPU para volumenes moderados.
- Opciones de despliegue: transformers con pipeline de traduccion, vLLM (soporte limitado para encoder-decoder Marian), TGI, o exportacion a ONNX y CTranslate2 para inferencia optimizada. llama.cpp y Ollama no soportan arquitecturas encoder-decoder Marian de forma nativa.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; por el tamano del modelo, se espera un throughput alto en GPU moderna, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | BLEU reportado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| pmarsan/marian-finetuned-opusbooks-en-to-es | 77,5 M | no disponible | 22,4986 (eval. propia) | apache-2.0 | Hugging Face |
| Helsinki-NLP/opus-mt-en-es | ~77 M | no disponible | no disponible en esta ficha | apache-2.0 | Hugging Face |
| Helsinki-NLP/opus-mt-en-roa (multilingue romance) | ~77 M | no disponible | no disponible en esta ficha | apache-2.0 | Hugging Face |
| facebook/nllb-200-distilled-600M | 600 M | 1024 tokens | no disponible en esta ficha | cc-by-nc-4.0 | Hugging Face |

La comparativa se limita a la familia opus-mt por la ausencia de datos de benchmarks comparables. El modelo ajustado parte del mismo checkpoint base que Helsinki-NLP/opus-mt-en-es, por lo que las diferencias de rendimiento dependen exclusivamente del fine-tuning sobre el corpus de libros. NLLB-200-distilled-600M ofrece cobertura multilingue mucho mayor y contexto mas largo, pero con licencia no comercial y un tamano casi ocho veces superior.

## Limitaciones y advertencias

- La model card esta autogenerada y no documenta el dataset de entrenamiento, los casos de uso previstos ni las limitaciones; se desconoce el dominio exacto del ajuste fino.
- El BLEU de 22,4986 se calculo sobre un conjunto de evaluacion no especificado, por lo que no es directamente comparable con resultados de WMT u otros benchmarks estandar.
- Riesgo de alucinacion y de traducciones inexactas en terminologia especializada, nombres propios y expresiones idiomaticas, especialmente fuera del dominio literario.
- Sesgos desconocidos: al no documentarse la composicion del corpus de entrenamiento, no se pueden evaluar sesgos de genero, culturales o dialectales.
- Limitacion de contexto: MarianMT emplea tipicamente ventanas de 512 tokens; textos mas largos deben segmentarse, con riesgo de perder coherencia entre fragmentos.
- Solo traduce en la direccion ingles a castellano; no soporta otros pares de idiomas ni traduccion inversa.
- La licencia Apache 2.0 permite uso comercial, pero la ausencia de documentacion sobre el dataset de ajuste impide verificar la procedencia y los derechos de los datos de entrenamiento.
- El modelo tiene 0 descargas y 1 like en el momento de la consulta, lo que indica ausencia de validacion por parte de la comunidad.
- No se recomienda su uso en produccion sin una evaluacion propia sobre el dominio objetivo y una comparacion con el modelo base sin ajustar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/pmarsan/marian-finetuned-opusbooks-en-to-es
- Modelo base: https://huggingface.co/Helsinki-NLP/opus-mt-en-es
- Proyecto OPUS (corpus y modelos): https://opus.nlpl.eu/
- Repositorio MarianMT (Microsoft Research): https://github.com/marian-nmt/marian
- Documentacion de transformers para traduccion: https://huggingface.co/docs/transformers/tasks/translation

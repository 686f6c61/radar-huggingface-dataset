# veripazari/opus-mt-tc-big-tr-en

## Resumen

opus-mt-tc-big-tr-en es un modelo de traduccion automatica neuronal especializado en el par turco-ingles, desarrollado originalmente por Helsinki-NLP dentro del proyecto OPUS-MT. La version aqui descrita es un espejo publicado por veripazari (VeriPazari) que archiva el modelo original con documentacion traducida al turco. Se trata de un transformer de arquitectura "big" (la variante de mayor capacidad de la familia Marian) con 234,8 millones de parametros, entrenado sobre el corpus OPUS TCv20210807+bt.

El modelo resuelve una tarea concreta y acotada: traduccion unidireccional turco a ingles. No es un modelo generativo de proposito general ni soporta conversacion, razonamiento o codigo; es un motor de traduccion puro optimizado para producir salidas de alta calidad en un unico par de idiomas. Su relevancia practica radica en que ofrece un rendimiento solido en benchmarks estandar de traduccion (BLEU 37,6 en FLORES-101 devtest y 57,6 en Tatoeba) con un coste computacional muy bajo en comparacion con modelos multilingues de gran tamano.

La arquitectura es MarianMT, un encoder-decoder transformer con tokenizacion SentencePiece de 32k vocabulario por lado. El modelo se distribuye en formatos PyTorch, TensorFlow y safetensors bajo licencia CC-BY-4.0, lo que permite uso comercial con atribucion. Es una opcion adecuada para pipelines de traduccion de alto volumen donde la latencia y el coste por token importan mas que la flexibilidad multilingue.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (MarianMT, variante "big") |
| Parametros totales | 234.843.876 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de traduccion por segmentos) |
| Tipos de cuantizacion | no disponible (pesos en fp32; conversion a fp16/int8 posible via herramientas externas) |
| Idiomas soportados | turco (origen), ingles (destino) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | safetensors, PyTorch (bin), TensorFlow |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura MarianMT, un transformer encoder-decoder disenado especificamente para traduccion automatica neuronal. La variante "big" de Marian incrementa las dimensiones del modelo respecto a la configuracion base, con 234,8 millones de parametros totales. La tokenizacion utiliza SentencePiece con vocabularios independientes de 32k tokens para el lado fuente (turco) y el lado destino (ingles), lo que permite manejar la morfologia aglutinante del turco de forma razonable.

El entrenamiento se realizo sobre el corpus OPUS TCv20210807+bt, una compilacion de datos paralelos de OPUS con back-translation anadida, siguiendo el procedimiento OPUS-MT-train. La fecha de version del modelo original es 2022-03-17. No se dispone de informacion detallada sobre el numero exacto de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO; estos datos no estan disponibles en la informacion proporcionada. El modelo fue entrenado con el framework Marian NMT en C++ y posteriormente convertido a PyTorch para su uso con la libreria transformers.

## Capacidades

- Traduccion unidireccional de turco a ingles, unica tarea soportada.
- Traduccion por segmentos (frases o parrafos cortos), no de documentos largos con contexto extendido.
- Manejo de texto con morfologia aglutinante turca gracias al tokenizador SentencePiece.
- Inferencia por lotes (batch) mediante la API de transformers y pipeline.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No soporta vision, audio ni modo thinking.
- Capacidad multilingue limitada estrictamente al par tr-en.

## Casos de uso

- Traduccion de documentacion tecnica turca a ingles: el modelo puede procesar lotes de parrafos tecnicos y producir traducciones coherentes, adecuado por su BLEU de 37,6 en FLORES-101 sobre texto diverso.
- Localizacion de contenido web y marketing: traduccion de paginas y articulos del turco al ingles en pipelines automatizados, con coste por token muy bajo gracias a sus 234,8 M de parametros.
- Subtitulado y transcripcion: traduccion de subtitulos turcos a ingles segmento a segmento, donde la latencia baja del modelo es ventajosa.
- Atencion al cliente multilingue: traduccion de tickets y mensajes de soporte en turco al ingles para su procesamiento por equipos o sistemas angloparlantes.
- Investigacion en traduccion automatica: modelo de referencia ligero para experimentos de comparacion, fine-tuning o evaluacion de tecnicas de MT.
- Preprocesamiento de corpus: traduccion masiva de datasets turcos al ingles para alimentar otros modelos o para analisis de datos.
- Traduccion de correspondencia y documentos administrativos: uso en entornos donde se requiere procesamiento por lotes sin intervencion humana.

## Benchmarks y rendimiento

Resultados declarados por el autor del modelo (no verificados) para la tarea de traduccion turco-ingles:

| Dataset | Metrica | Valor |
|---|---|---|
| FLORES-101 devtest | BLEU | 37,6 |
| newsdev2016 | BLEU | 32,1 |
| Tatoeba test v2021-08-07 | BLEU | 57,6 |
| newstest2016 | BLEU | 29,3 |
| newstest2017 | BLEU | 29,7 |
| newstest2018 | BLEU | 30,7 |

No se han publicado en la informacion disponible resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros), ya que el modelo no soporta esas tareas.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 1 GB (234,8 M de parametros x 4 bytes) mas overhead de activaciones y tokenizador.
- VRAM estimada en fp16: aproximadamente 0,5 GB, con posible perdida minima de calidad.
- Cabe holgadamente en cualquier GPU consumer (GTX 1060 6 GB, RTX 3060, RTX 4090) e incluso en CPU para lotes pequenos.
- GPU recomendadas para alto throughput: A100, H100 o RTX 4090 para procesamiento por lotes a gran escala; para uso individual, cualquier GPU con 2 GB o mas es suficiente.
- Opciones de despliegue: transformers (PyTorch), pipeline de Hugging Face, Marian NMT nativo, conversion a ONNX o CTranslate2 para optimizacion, y servidores de inferencia como TGI o vLLM (aunque vLLM esta orientado a modelos generativos y su soporte para Marian es limitado).
- Latencia y throughput: no disponibles en la informacion proporcionada; por el tamano del modelo se espera latencia de milisegundos por segmento en GPU moderna y throughput alto en batch.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | BLEU tr-en (FLORES) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| opus-mt-tc-big-tr-en (este) | 234,8 M | no disponible | 37,6 | CC-BY-4.0 | Hugging Face |
| Helsinki-NLP/opus-mt-tc-big-tr-en (original) | 234,8 M | no disponible | 37,6 | CC-BY-4.0 | Hugging Face |
| NLLB-200 (600M) | 600 M | 512 tokens | no disponible en la informacion | CC-BY-NC-4.0 | Hugging Face |
| M2M-100 (418M) | 418 M | 1024 tokens | no disponible en la informacion | MIT | Hugging Face |

La comparativa con NLLB-200 y M2M-100 se ofrece como referencia de categoria (modelos multilingues de traduccion), pero no se dispone de sus resultados BLEU para el par tr-en en la informacion proporcionada. El modelo original de Helsinki-NLP es identico en pesos y rendimiento; la unica diferencia es la documentacion y el mantenimiento del repositorio.

## Limitaciones y advertencias

- Modelo unidireccional: solo traduce de turco a ingles; no soporta la direccion inversa ni otros pares de idiomas.
- No es un modelo generativo de proposito general: no responde preguntas, no razona, no genera codigo ni mantiene conversaciones.
- Riesgo de alucinacion en traduccion: puede inventar contenido en segmentos ambiguos, con jerga o con errores ortograficos, especialmente en textos muy alejados del dominio de entrenamiento.
- Limitacion de contexto: al ser un modelo de traduccion por segmentos, no mantiene coherencia entre frases de un mismo documento; la traduccion de documentos largos requiere segmentacion manual y puede perder cohesion.
- Sesgos: al entrenarse sobre corpus OPUS, puede heredar sesgos de genero, culturales y de dominio presentes en los datos paralelos; no se han publicado analisis de sesgo en la informacion disponible.
- Licencia CC-BY-4.0: permite uso comercial con atribucion; es necesario citar el modelo y a los autores originales (Helsinki-NLP) segun los articulos referenciados.
- El repositorio es un espejo de terceros (veripazari) con solo 61 descargas y 1 like; para produccion se recomienda usar el repositorio original de Helsinki-NLP para garantizar integridad y mantenimiento.
- No se dispone de informacion sobre la verificacion de los resultados de benchmarks (marcados como no verificados en el model-index).

## Enlaces

- Modelo en Hugging Face (espejo): https://huggingface.co/veripazari/opus-mt-tc-big-tr-en
- Modelo original: https://huggingface.co/Helsinki-NLP/opus-mt-tc-big-tr-en
- Proyecto OPUS-MT: https://github.com/Helsinki-NLP/Opus-MT
- Framework Marian NMT: https://marian-nmt.github.io/
- Corpus OPUS: https://opus.nlpl.eu/
- Procedimiento OPUS-MT-train: https://github.com/Helsinki-NLP/Opus-MT-train
- Tatoeba Challenge: https://github.com/Helsinki-NLP/Tatoeba-Challenge
- README del par tur-eng: https://github.com/Helsinki-NLP/Tatoeba-Challenge/tree/master/models/tur-eng/README.md
- Articulo OPUS-MT (EAMT 2020): https://aclanthology.org/2020.eamt-1.61/
- Articulo Tatoeba Translation Challenge (WMT 2020): https://aclanthology.org/2020.wmt-1.139/
- Modelo original (zip): https://object.pouta.csc.fi/Tatoeba-MT-models/tur-eng/opusTCv20210807+bt_transformer-big_2022-03-17.zip
- Plataforma VeriPazari: https://veripazari.com.tr

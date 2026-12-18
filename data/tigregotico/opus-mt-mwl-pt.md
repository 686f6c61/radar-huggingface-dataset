# TigreGotico/opus-mt-mwl-pt

## Resumen

`opus-mt-mwl-pt` es un modelo de traducción automática neuronal desarrollado por TigreGotico que traduce de mirandés (`mwl`) a portugués europeo (`pt`). Se trata de un ajuste fino de `Helsinki-NLP/opus-mt-itc-itc`, un modelo Marian de aproximadamente 62,9 millones de parámetros, por lo que hereda la arquitectura encoder-decoder transformer característica de la familia OPUS-MT de Helsinki-NLP.

El modelo resuelve un problema muy específico: la traducción entre una lengua minoritaria con recursos limitados (el mirandés, hablado en la zona de Miranda do Douro, Portugal) y el portugués estándar. Para ello se entrenó sobre pares nativos retro-traducidos con un modelo de Claude y pares alineados de Wikisource, complementados con casi un millón de pares sintéticos generados mediante un traductor basado en reglas.

Su relevancia radica en que cubre un par de lenguas prácticamente ausente en los sistemas de traducción comerciales, con una licencia permisiva (Apache-2.0) y una versión ONNX int8 de unos 104 MB pensable para ejecución en navegador mediante transformers.js. El modelo hermano `opus-mt-pt-mwl` cubre la dirección inversa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Marian (transformer encoder-decoder) |
| Parametros totales | 62.887.107 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int8 (ONNX, `dtype: "q8"`, ~104 MB); fp16 en entrenamiento |
| Idiomas soportados | mirandés (`mwl`) como origen, portugués europeo (`pt`) como destino |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, ONNX |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Marian estándar de Helsinki-NLP: un transformer encoder-decoder de unos 62,9 millones de parámetros, ajustado a partir del checkpoint multilingüe `Helsinki-NLP/opus-mt-itc-itc` (familia romance/itálica). La traducción se dirige mediante el token de prefijo `>>por<<` antepuesto al texto fuente.

El entrenamiento se realizó en dos fases. Primero, 2 épocas sobre 986.878 pares sintéticos generados con el traductor basado en reglas `pt2mirandese 0.3.5a2` a partir de `TigreGotico/portuguese_diacritized_text`. Después, hasta 10 épocas sobre pares nativos (56.589 pares retro-traducidos de mirandés nativo a portugués mediante `claude-haiku-5-5` y 5.006 pares alineados de Wikisource literario), con early stopping sobre un 2 % aleatorio de los pares nativos. Hiperparámetros: learning rate 5e-5, batch efectivo 32, fp16, beam 5 en inferencia. Se aplicó un filtro de solapamiento con los conjuntos de test (normalización Unicode NFC, case folding, n-gramas de 6 palabras) que eliminó 828 pares nativos, 535 de Wikisource y 27 sintéticos.

## Capacidades

- Traducción unidireccional de mirandés a portugués europeo, con token de prefijo `>>por<<`.
- Traducción de frases y textos cortos de blogs, textos de Sendim, Wikisource y relatos.
- Ejecución en navegador mediante ONNX int8 y transformers.js.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso.
- No dispone de modo de pensamiento ni capacidades de visión o audio.
- Capacidad multilingüe limitada estrictamente al par `mwl` → `pt`.

## Casos de uso

- Digitalización de patrimonio literario mirandés: traducción de textos de Wikisource y relatos locales al portugués para su publicación o catalogación, aprovechando que parte de los datos de entrenamiento proviene de ese corpus.
- Normalización de contenidos en portugués para administraciones locales: conversión de avisos, cartelería o documentación redactada en mirandés a portugués estándar para su difusión en canales oficiales.
- Subtitulado y traducción de material audiovisual de la región de Miranda do Douro: el modelo permite generar pistas en portugués a partir de transcripciones en mirandés con latencia baja por su tamaño reducido.
- Integración en aplicaciones web ligeras: la versión ONNX int8 (~104 MB) permite traducir en el navegador del usuario mediante transformers.js sin enviar datos a servidores externos.
- Investigación lingüística y creación de corpus paralelos: el modelo puede emplearse para generar borradores de traducción que luego se revisan manualmente, acelerando la anotación de nuevos pares mirandés-portugués.
- Herramientas de accesibilidad para hablantes de mirandés: traducción de consultas o formularios a portugués en puntos de atención al ciudadano, donde la dirección `mwl` → `pt` es la necesaria.
- Evaluación comparativa de modelos de bajo recurso: sirve como referencia reproducible para experimentos de ajuste fino sobre lenguas minoritarias con arquitecturas Marian.

## Benchmarks y rendimiento

Evaluación con chrF (sacrebleu, intervalos bootstrap al 95 % con 1.000 muestras) sobre conjuntos de test del dataset `mwl-text`:

| Test set | Pares | Origen | chrF |
|---|---:|---|---:|
| Sendim sentences | 86 | traducciones de un autor nativo | 77.8 [74.2, 81.8] |
| Sendim vocabulary | 254 | glosario del mismo curso | 61.9 [56.1, 67.7] |
| Tatoeba | 35 | humano | 69.1 [59.6, 84.5] |

La puntuación sobre la muestra de Wikisource (94.3 chrF) no se considera una evaluación justa, ya que otras líneas de las mismas obras aparecen en los datos de entrenamiento. La variante sin la etapa de preentrenamiento obtuvo 78.2, 58.1 y 66.7 chrF en los tres conjuntos respectivamente, lo que indica que el preentrenamiento sintético aporta 3,8 puntos en vocabulario y 2,4 en Tatoeba, sin mejora en Sendim sentences.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 (62,9 M de parámetros), aproximadamente 250-500 MB en fp16 y unos 104 MB en la versión ONNX int8.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; no se requiere A100 ni H100. Funciona en CPU con latencia aceptable para textos cortos.
- Cabe en cualquier GPU consumer (GTX 1050, RTX 3060, RTX 4090) e incluso en Raspberry Pi o dispositivos móviles en su variante ONNX int8.
- Opciones de despliegue: transformers (PyTorch), transformers.js (navegador, ONNX int8), y potencialmente llama.cpp u Ollama no están soportados por tratarse de un modelo Marian y no de un LLM.
- Latencia y throughput: no disponibles de forma explícita; por el tamaño del modelo se espera del orden de decenas de milisegundos por frase en GPU y de cientos en CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Direccion | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `TigreGotico/opus-mt-mwl-pt` | 62,9 M | mwl → pt | no disponible | Apache-2.0 | Hugging Face, ONNX int8 |
| `TigreGotico/opus-mt-pt-mwl` | ~62,9 M (mismo base) | pt → mwl | no disponible | Apache-2.0 | Hugging Face |
| `Helsinki-NLP/opus-mt-itc-itc` | ~64 M | multilingüe romance | no disponible | Apache-2.0 | Hugging Face |
| `Helsinki-NLP/opus-mt-ROMANCE` | ~74 M | multilingüe romance | no disponible | Apache-2.0 | Hugging Face |

No se dispone de datos de benchmarks comparativos entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Los conjuntos de test son pequeños; diferencias inferiores a unos 5 puntos chrF quedan dentro de los intervalos de confianza.
- El mirandés tiene variantes regionales (central, raiano, sendinés); el texto de entrenamiento sigue mayoritariamente la Convención Ortográfica de 1999, por lo que entradas con ortografía regional marcada pueden degradar la calidad.
- El lado portugués de la mayoría de pares de entrenamiento es generado por máquina (retro-traducción con Claude), mientras que las referencias de test son humanas, lo que puede introducir sesgos estilísticos.
- El filtro de solapamiento con test no comprobó los ficheros `wikimedia_test.tsv`, `wikimedia_dev.tsv` ni la totalidad de `convencao.tsv` del repositorio `pt2mirandese`; algunas filas de esos conjuntos aparecen en entrenamiento, por lo que sus puntuaciones no son estrictamente held-out.
- No se emplea texto de la Wikipedia en mirandés, descrito por un hablante nativo como traducción automática de baja calidad.
- Los datos de entrenamiento tienen licencias mixtas; aunque el modelo es Apache-2.0, conviene revisar la model card de `mwl-text` antes de usos comerciales.
- El modelo solo cubre la dirección mirandés → portugués europeo; para la dirección inversa debe usarse `opus-mt-pt-mwl`.
- Riesgo de alucinación en frases largas o fuera de dominio no cuantificado en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/TigreGotico/opus-mt-mwl-pt
- Modelo dirección inversa: https://huggingface.co/TigreGotico/opus-mt-pt-mwl
- Modelo base: https://huggingface.co/Helsinki-NLP/opus-mt-itc-itc
- Dataset de entrenamiento: https://huggingface.co/datasets/TigreGotico/mwl-text
- Repositorio del traductor basado en reglas: https://github.com/TigreGotico/pt2mirandese
- Documentación de transformers.js: https://huggingface.co/docs/transformers.js

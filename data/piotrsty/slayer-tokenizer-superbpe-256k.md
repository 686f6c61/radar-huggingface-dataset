# PiotrSty/slayer-tokenizer-superbpe-256k

## Resumen

Slayer Tokenizer SuperBPE-256k es un tokenizador de nivel de byte basado en SuperBPE, publicado por el usuario PiotrSty (bajo el proyecto Hipek). No es un modelo de lenguaje, sino el componente de tokenizacion que acompana a una familia de modelos; su pipeline_tag en Hugging Face figura como token-classification, aunque funcionalmente es un tokenizador. Resuelve el problema de la baja eficiencia de tokenizacion en polaco, idioma con morfologia rica y palabras largas, mediante un esquema de dos etapas que incorpora tokens multi-palabra.

La innovacion principal es el uso de SuperBPE: una primera etapa de BPE byte-level convencional (222 976 tokens) seguida de una segunda etapa que anade 32 768 tokens que abarcan secuencias de varias palabras separadas por espacios. El resultado es una fertilidad de 1,03 tokens por palabra en polaco y 0,91 en ingles, es decir, aproximadamente un token por palabra polaca, algo poco habitual en tokenizadores multilingues.

El vocabulario total es de 255 744 entradas, con normalizacion NFC, agrupacion de digitos de derecha a izquierda y round-trip del 100 %. Esta pensado para corpus PL/EN con presencia de codigo y JSON de agentes, y se distribuye bajo licencia Apache-2.0. Es relevante ahora porque demuestra que los tokenizadores con tokens multi-palabra pueden mejorar la compresion en idiomas morfologicamente complejos sin sacrificar el rendimiento downstream, siempre que el vocabulario sea suficientemente grande.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Tokenizador SuperBPE de dos etapas (BPE byte-level + tokens multi-palabra) |
| Parametros totales | no disponible (no es un modelo neuronal) |
| Parametros activos | no aplica |
| Longitud de contexto | no disponible (depende del modelo que lo use) |
| Tipos de cuantizacion | no aplica (tokenizador) |
| Idiomas soportados | polaco (pl), ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | no disponible (artefactos de tokenizador, cargable con AutoTokenizer) |

## Arquitectura y entrenamiento

El tokenizador sigue un esquema SuperBPE en dos etapas. La etapa 1 es un BPE byte-level clasico con byte-fallback y unk=None, normalizacion NFC y un patron regex tipo cl100k en el que los digitos se agrupan de derecha a izquierda; produce 222 976 tokens. La etapa 2 anade 32 768 tokens multi-palabra generados por SuperBPE, con longitud maxima de 32 y hasta 8 simbolos por token, lo que permite fusionar secuencias como "nie ma sprawy." en un unico token.

El corpus de entrenamiento tiene un presupuesto de 1600 millones de caracteres con la siguiente composicion: polaco 0,40, ingles 0,35, codigo 0,15 y JSON de agente 0,10. La normalizacion NFC garantiza round-trip del 100 % (lossless). No se menciona RLHF ni DPO, al no tratarse de un modelo generativo. La innovacion destacable es la combinacion de un vocabulario grande (256k) con tokens multi-palabra: segun el autor, SuperBPE solo aporta ventajas downstream con vocabularios grandes, mientras que en la version de 64k pierde rendimiento.

## Capacidades

- Tokenizacion byte-level con cobertura completa de bytes (byte-fallback, sin tokens desconocidos).
- Segmentacion con fertilidad de 1,03 tokens por palabra en polaco y 0,91 en ingles.
- Compresion multi-palabra: fusiona expresiones frecuentes en un solo token.
- Normalizacion NFC con round-trip del 100 % (lossless).
- Agrupacion de digitos de derecha a izquierda, adecuada para numeros y JSON.
- Cobertura de codigo y JSON de agente en el corpus (15 % y 10 % respectivamente).
- Soporte bilingue pl/en; no se declaran otros idiomas.
- No incluye tokens especiales: los marcadores de chat deben anadirse en el protocolo del modelo.

## Casos de uso

- Modelos de lenguaje para polaco: al reducir la fertilidad a ~1 token por palabra, se aprovecha mejor la ventana de contexto y se acortan las secuencias de entrenamiento e inferencia en corpus polacos.
- Traduccion pl-en: la cobertura equilibrada de ambos idiomas (0,40/0,35) y la baja fertilidad en los dos facilitan alinear secuencias y reducir coste computacional.
- Procesamiento de documentos administrativos o legales polacos: la morfologia rica y las expresiones fijas se comprimen con tokens multi-palabra, lo que baja el numero de tokens por documento.
- Pipelines de agentes con salida JSON: el 10 % de JSON de agente en el corpus y la agrupacion de digitos de derecha a izquierda favorecen la tokenizacion de estructuras y numeros.
- Preprocesado de corpus mixtos PL/EN con codigo: util como tokenizador base en proyectos de investigacion que necesiten un vocabulario unico para texto, codigo y datos estructurados.
- Analisis de eficiencia de tokenizacion: sirve como referencia para comparar fertilidad y BPB frente a tokenizadores multilingues convencionales en estudios de compresion.

## Benchmarks y rendimiento

Los datos proceden de una sonda tiny-LM de 4000 pasos sobre un conjunto held-out de 1341 muestras en polaco y 635 en ingles.

| Metrica | Valor |
|---|---|
| Fertilidad PL / EN | 1,03 / 0,91 |
| BPB PL / EN | 1,95 / 1,96 |
| Porcentaje NFD | 0,00 |
| Round-trip | 100 % |
| SI | 0,49 |
| Adv t/zn | 0,317 |
| Vocabulario | 255 744 |

No se han publicado comparaciones con otros tokenizadores en la informacion disponible.

## Requisitos de hardware

- VRAM para inferencia: no aplica; un tokenizador no requiere GPU y opera en CPU con consumo de memoria minimo (del orden de decenas de MB para el vocabulario).
- GPU recomendadas: no aplica al tokenizador; las necesidades dependen del modelo que lo utilice.
- Cabe en cualquier consumer GPU: si, al no requerir aceleracion.
- Despliegue: se carga con `AutoTokenizer` de Transformers; puede integrarse en pipelines con vLLM, TGI o llama.cpp siempre que el modelo asociado lo soporte.
- Latencia y throughput: no disponibles; dependen del modelo y del hardware de destino.

## Comparativa con modelos similares

| Tokenizador | Vocabulario | Idiomas | Enfoque | Licencia |
|---|---|---|---|---|
| Slayer SuperBPE-256k | 255 744 | pl, en | SuperBPE de dos etapas con tokens multi-palabra | Apache-2.0 |
| Slayer SuperBPE-64k (misma familia) | ~64k | pl, en | SuperBPE con vocabulario reducido | Apache-2.0 |
| Tokenizadores BPE multilingues convencionales | variable | multilingue | BPE byte-level de una etapa | variable |

Segun el autor, la version de 64k pierde rendimiento downstream frente a la de 256k, lo que indica que el beneficio de SuperBPE depende del tamano del vocabulario. No se dispone de comparaciones cuantitativas con tokenizadores de terceros en la informacion proporcionada.

## Limitaciones y advertencias

- Solo cubre polaco e ingles; no se declaran otros idiomas, por lo que su uso en lenguas adicionales degradara la fertilidad.
- El codigo se trata como un compromiso consciente (15 % del corpus): la compresion en codigo no es prioritaria frente a PL/EN.
- No incluye tokens especiales; hay que definir los marcadores de chat en el protocolo del modelo asociado.
- El rendimiento downstream de SuperBPE depende de un vocabulario grande; en tamanos reducidos puede perder eficacia.
- No es un modelo generativo: no produce texto ni razonamiento; cualquier evaluacion de calidad depende del modelo que lo emplee.
- Licencia Apache-2.0: permite uso comercial, pero conviene revisar las condiciones del modelo asociado.
- No se han publicado resultados de benchmarks frente a alternativas, por lo que la comparacion con otros tokenizadores queda pendiente.

## Enlaces

- Hugging Face: https://huggingface.co/PiotrSty/slayer-tokenizer-superbpe-256k

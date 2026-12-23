# WindyTranslate/translate-ja-vi

## Resumen

WindyTranslate/translate-ja-vi es un modelo de traduccion automatica neuronal japones-vietnamita (ja → vi) publicado por WindyTranslate (Windstorm Labs) dentro de su catalogo abierto de modelos. Se trata de un derivado de Helsinki-NLP/opus-mt-ja-vi, el modelo Marian de traduccion de Helsinki-NLP, sobre el que WindyTranslate ha aplicado una transformacion numerica documentada de los pesos en lugar de un reentrenamiento.

El modelo emplea la arquitectura Marian (transformer encoder-decoder para seq2seq) con 77.228.022 parametros y un unico sentido de traduccion. Su relevancia es limitada: no aporta mejoras de calidad demostradas frente al modelo base, y la evaluacion publicada es una puntuacion de cribado sobre 48 frases de FLORES-200 dev con chrF++ 28,17 y BLEU 10,02, dentro de la banda "Limited".

Es util principalmente como ejemplo de derivado con atribucion explicita y trazabilidad de cambios a nivel de tensor, y como opcion ligera (repo de 0,3 GB) para prototipos de traduccion ja-vi en entornos con pocos recursos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Marian (transformer encoder-decoder seq2seq) |
| Parametros totales | 77.228.022 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible en el repo; la model card menciona builds externos en CTranslate2 INT8 que no se incluyen |
| Idiomas soportados | japones (ja) y vietnamita (vi), unico sentido ja → vi |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (build de transformers) |

## Arquitectura y entrenamiento

El modelo es un Marian seq2seq basado en transformer, heredado de Helsinki-NLP/opus-mt-ja-vi. No se ha realizado ningun entrenamiento adicional: WindyTranslate aplica una transformacion numerica deliberada y reproducible sobre los pesos base, denominada `epsilon-noise-fog`, que modifica 72 de los 254 tensores con un delta absoluto maximo de 5,253e-07. La verificacion se hizo tensor a tensor contra el original el 2026-07-26.

No se dispone de informacion sobre el dataset de entrenamiento original (numero de tokens, composicion, uso de RLHF/DPO) ni sobre innovaciones tecnicas adicionales. La model card indica explicitamente que el cambio no es un run de entrenamiento.

## Capacidades

- Traduccion de texto de japones a vietnamita, unico sentido soportado.
- Generacion de texto condicionada a la entrada mediante `generate()` de transformers (pipeline `translation`).
- Compatible con los endpoints de Hugging Face (`endpoints_compatible`).
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso.
- No dispone de modo de pensamiento, vision, audio ni capacidades multimodales.
- No se documenta soporte multilingue mas alla del par ja-vi.

## Casos de uso

- Traduccion de fichas de producto y catalogos e-commerce de japon a vietnamita: el modelo procesa lotes de frases cortas con `batch_decode`, adecuado para descripciones y titulos donde la calidad "Limited" es aceptable con revision humana.
- Subtitulado o localizacion de contenido breve: traduccion de lineas de dialogo o subtitulos para prototipos, dado el bajo coste de despliegue (0,3 GB de pesos).
- Preprocesado en pipelines de analisis de opiniones: traducir resenas japonesas a vietnamita antes de aplicar un clasificador o modelo de sentimiento entrenado en vietnamita.
- Traduccion de documentacion tecnica interna en entornos con recursos limitados: el modelo cabe en CPU y en GPU consumer, por lo que sirve para traduccion por lotes no critica.
- Base para experimentos de investigacion sobre derivados de modelos: permite estudiar el efecto de perturbaciones minimas de pesos (epsilon-noise-fog) en la salida de traduccion comparando contra el modelo original.
- Integracion en aplicaciones web de traduccion sin codigo: la model card enlaza Windy Traveler, que expone el modelo en navegador con cuenta gratuita, util para demos y pruebas de usuario.

## Benchmarks y rendimiento

| Benchmark | chrF++ | BLEU | Banda |
|---|---:|---:|---|
| FLORES-200 dev, 48 frases (ja → vi) | 28,17 | 10,02 | Limited |

Medido el 2026-08-04. La propia model card aclara que es una puntuacion de cribado y no un resultado de publicacion. Bandas definidas por el autor: Excellent ≥60, Good 45-60, Usable 30-45, Limited 15-30, Not recommended <15 (chrF++).

No se han publicado resultados de benchmarks adicionales en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP32: aproximadamente 0,3 GB de pesos (77 M de parametros), mas overhead de activaciones; cabe en cualquier GPU con 1-2 GB de VRAM.
- GPU recomendadas: no requiere GPU dedicada; funciona en CPU. En GPU, cualquier modelo consumer (GTX 1650, RTX 3060, RTX 4090) es mas que suficiente; A100/H100 no aportan ventaja practica.
- Cabe en GPU consumer: si, en practicamente todas, incluidas integradas con memoria compartida.
- Opciones de despliegue: transformers (`AutoModelForSeq2SeqLM`), pipeline `translation` de Hugging Face y endpoints compatibles. La model card menciona builds en CTranslate2 INT8 como opciones externas no incluidas en el repositorio.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| WindyTranslate/translate-ja-vi | 77,2 M | no disponible | apache-2.0 | Hugging Face, 26 descargas | Derivado con pesos perturbados; chrF++ 28,17 en cribado |
| Helsinki-NLP/opus-mt-ja-vi | no disponible | no disponible | apache-2.0 | Hugging Face (modelo base) | Modelo original de Helsinki-NLP; sin evaluacion propia en esta ficha |
| Otros modelos de traduccion ja-vi | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparables en la informacion proporcionada |

## Limitaciones y advertencias

- Unico sentido de traduccion: ja → vi; no cubre vi → ja.
- Calidad limitada: chrF++ 28,17 y BLEU 10,02 en un cribado de 48 frases, dentro de la banda "Limited"; no apto para traduccion de produccion sin revision humana.
- La evaluacion es una puntuacion de cribado, no un resultado de publicacion; el tamano de muestra (48 frases) es insuficiente para conclusiones robustas.
- Los pesos han sido modificados respecto al original mediante una perturbacion numerica; la model card advierte que la calidad no es monotona con el tamano del modelo ni con el grado de ajuste.
- Riesgo de alucinacion y errores de fidelidad propios de modelos Marian pequenos, especialmente en frases largas o terminologia especializada.
- Sesgos conocidos: no documentados en la informacion disponible.
- Restricciones de licencia: apache-2.0 permite uso comercial con atribucion; la model card exige mantener el aviso de atribucion a Helsinki-NLP/opus-mt-ja-vi.
- No se incluyen builds en CTranslate2 INT8 en el repositorio, por lo que el despliegue optimizado requiere conversion propia.
- Longitud de contexto no documentada; el modelo trunca entradas segun la configuracion de Marian, a verificar antes de usarlo con textos largos.

## Enlaces

- Hugging Face: https://huggingface.co/WindyTranslate/translate-ja-vi
- Modelo base: https://huggingface.co/Helsinki-NLP/opus-mt-ja-vi
- Pagina del modelo en Windstorm Labs: https://windytranslate.com/models/translate-ja-vi
- Aplicacion web Windy Traveler: https://windytraveler.com

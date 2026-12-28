# StatsGary/opus-mt-en-cy-cardiff-university

## Resumen

`opus-mt-en-cy-cardiff-university` es un modelo de traduccion automatica ingles-galés (Cymraeg) desarrollado por StatsGary como parte de la serie de tutoriales hug-and-tune (cuaderno 15). Se trata de un ajuste fino del modelo Marian de Helsinki-NLP (`Helsinki-NLP/opus-mt-en-cy`) sobre 100.000 pares de frases procedentes de la memoria de traduccion ingles-galés de la Universidad de Cardiff, publicada por Techiaith (Bangor University).

El modelo esta pensado como borrador para traductores humanos, no como sustituto: advierte explicitamente de que deben revisarse nombres, cifras y terminologia antes de publicar. Su interes practico es que demuestra una mejora sustancial frente al modelo base en un dominio concreto: chrF pasa de 31,8 a 55,3 en el conjunto de test interno y de 29,2 a 42,0 en el dominio cruzado (Cadw).

Tecnicamente es un transformer encoder-decoder de tipo Marian con 72.043.131 parametros, licencia Apache 2.0, pesos en safetensors y un tamano de repositorio de 0,3 GB. Su publicacion es reciente (diciembre de 2026) y, por el momento, no registra descargas ni likes en el Hub.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Marian) |
| Parametros totales | 72.043.131 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible; entrenado con frases de 3 a 80 palabras |
| Tipos de cuantizacion | no disponible (pesos safetensors en fp16; compatible con cuantizacion via herramientas externas) |
| Idiomas soportados | ingles (en) y galés (cy) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un Marian de Helsinki-NLP (`Helsinki-NLP/opus-mt-en-cy`, Tiedemann y Thottingal, 2020), una arquitectura transformer encoder-decoder clásica para traduccion neuronal. El ajuste fino se realizo sobre 100.000 pares de frases de `techiaith/cardiff-university-tm-en-cy`, tras limpiar la memoria de traduccion (eliminacion de pares vacios, sin traducir, desalineados y duplicados) y dividirla por *template family* para evitar que frases casi identicas pasaran de train a test.

El entrenamiento consta de 2 epocas con AdamW, tasa de aprendizaje 5e-05 (5% de warm-up y decaimiento lineal), batch de 32, precision fp16 y una duracion de 15 minutos en una unica GPU T4. La generacion se realiza con busqueda por haz (beam search) de 4 haces. El test de dominio cruzado son frases de Cadw (servicio de patrimonio historico galés) procedentes del corpus bilingue del Gobierno de Gales, nunca usado en entrenamiento.

## Capacidades

- Traduccion automatica de ingles a galés a nivel de frase.
- Manejo de texto de estilo universitario y administrativo (dominio principal de la memoria de traduccion).
- Cierta transferencia a otros dominios del sector publico: en el conjunto Cadw mantiene chrF 42,0 frente a 29,2 del modelo base.
- Uso directo con la libreria `transformers` mediante `pipeline("translation")`.
- No dispone de tool calling, capacidades de agente, vision, audio ni modo de razonamiento.
- No es multilingue más allá de la pareja en-cy.

## Casos de uso

- Traduccion de contenido institucional universitario: el modelo se entrenó con memoria de traduccion de Cardiff, por lo que frases administrativas, descripciones de asignaturas y avisos de servicios universitarios son su escenario mas favorable.
- Borrador de traducciones de documentos del sector publico galés: en el dominio cruzado Cadw obtiene BLEU 16,5 y chrF 42,0, suficiente para producir un primer borrador que un traductor humano revise.
- Traduccion de interfaces y textos cortos de software al galés: al trabajar a nivel de frase, encaja con cadenas de menus, avisos y mensajes del sistema que despues se revisan manualmente.
- Apoyo a equipos de localizacion con revision humana obligatoria: su advertencia sobre nombres, cifras y terminologia define un flujo donde el modelo acelera pero no sustituye al traductor.
- Investigacion sobre ajuste fino de Marian en dominios pequeños: el repositorio incluye la receta completa (epocas, tasa, batch, hardware), replicable en una T4 en 15 minutos.
- Generacion de datos sinteticos de traduccion para entrenar modelos mayores: el modelo puede producir pares en-cy candidatos que se filtran con metricas y revision humana.
- Evaluacion comparativa de modelos de traduccion de bajo recurso: los datos BLEU y chrF con intervalos bootstrap permiten usarlo como linea base en estudios academicos.

## Benchmarks y rendimiento

| Test set | Sistema | BLEU (IC 95%) | chrF (IC 95%) | Numeros conservados |
|---|---|---|---|---|
| test (Cardiff University) | Copiar el ingles | 2,7 (2,3 a 3,2) | 18,0 (17,8 a 18,4) | 100,0% |
| test (Cardiff University) | opus-mt-en-cy antes del ajuste | 8,7 (8,2 a 9,2) | 31,8 (31,3 a 32,3) | 30,5% |
| test (Cardiff University) | opus-mt-en-cy ajustado | 27,8 (26,9 a 28,7) | 55,3 (54,6 a 55,9) | 68,5% |
| test (Cardiff University) | Referencia humana (solo numeros) | - | - | 95,1% |
| cross-domain (Cadw) | Copiar el ingles | 2,5 (2,0 a 3,1) | 18,3 (17,8 a 18,8) | 100,0% |
| cross-domain (Cadw) | opus-mt-en-cy antes del ajuste | 7,1 (6,4 a 7,7) | 29,2 (28,4 a 29,9) | 26,3% |
| cross-domain (Cadw) | opus-mt-en-cy ajustado | 16,5 (15,4 a 17,6) | 42,0 (40,9 a 43,0) | 56,1% |
| cross-domain (Cadw) | Referencia humana (solo numeros) | - | - | 85,4% |

Deltas de chrF frente al modelo base: +23,5 en dominio (IC 95% +22,8 a +24,2) y +12,7 en Cadw (IC 95% +11,9 a +13,5). Validacion en dominio: BLEU 27,0 y chrF 55,1. Las metricas se calcularon con una implementacion equivalente a los valores por defecto de `sacrebleu`, con intervalos bootstrap del 95% sobre frases.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: en torno a 150-300 MB de pesos (72 millones de parametros), mas el margen de activaciones del decoder, que depende de la longitud y del numero de haces.
- Cabe con holgura en GPU de consumo: RTX 4090, RTX 3090, RTX 4070, T4 e incluso GPUs con 4-8 GB. El propio autor lo ajusto en una unica T4.
- Tambien puede ejecutarse en CPU para traduccion por lotes de frases cortas, con latencia mayor.
- Opciones de despliegue: `transformers` (pipeline de traduccion), vLLM, TGI y `llama.cpp`/Ollama (si se convierte a GGUF, aunque la conversion no consta en la informacion disponible). El tag `endpoints_compatible` sugiere compatibilidad con Inference Endpoints de Hugging Face.
- Latencia y throughput no disponibles en la informacion proporcionada; el entrenamiento completo en T4 se cifra en 15 minutos, pero no se aportan cifras de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | BLEU en Cardiff (test) | chrF en Cardiff (test) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| StatsGary/opus-mt-en-cy-cardiff-university | 72.043.131 | nivel de frase (3-80 palabras) | 27,8 | 55,3 | Apache 2.0 | Hugging Face |
| Helsinki-NLP/opus-mt-en-cy | no disponible | nivel de frase | 8,7 | 31,8 | Apache 2.0 | Hugging Face |
| Copiar el ingles (linea base trivial) | n/a | n/a | 2,7 | 18,0 | n/a | n/a |

| Modelo | BLEU en Cadw | chrF en Cadw | Numeros conservados (Cadw) |
|---|---|---|---|
| StatsGary/opus-mt-en-cy-cardiff-university | 16,5 | 42,0 | 56,1% |
| Helsinki-NLP/opus-mt-en-cy | 7,1 | 29,2 | 26,3% |
| Copiar el ingles | 2,5 | 18,3 | 100,0% |

No se dispone de datos de otros modelos en-cy en la informacion proporcionada.

## Limitaciones y advertencias

- Dominio: rinde mejor en texto de estilo universitario; en el dominio cruzado (Cadw) la calidad cae de BLEU 27,8 a 16,5 y de chrF 55,3 a 42,0.
- Mutaciones y registro: la gramatica galpa (mutaciones iniciales, formas formales e informales de "tu") no siempre se acierta.
- Cifras y nombres: solo el 68,5% de las frases con numeros en test conservan todas las cifras (56,1% en Cadw), frente al 95,1% y 85,4% de las referencias humanas. Las propias referencias humanas modifican a veces numeros, algo que el modelo puede aprender.
- Nivel de frase: entrenado con frases de 3 a 80 palabras; los documentos largos deben dividirse en frases, con la perdida de coherencia que ello implica.
- Riesgo de alucinacion en terminologia especializada y nombres propios no presentes en la memoria de traduccion.
- Licencia Apache 2.0 para el modelo; los datos de entrenamiento (Cardiff University TM) son CC BY 4.0 y el corpus Cadw es Open Government Licence, por lo que conviene atribuir ambas fuentes en usos derivados.
- Uso en produccion: el autor lo describe como borrador para traductor humano, no como sustituto; no debe publicarse sin revision.
- Sin datos publicados sobre sesgo de genero o dialecto; el galés estandar es la unica variante representada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/StatsGary/opus-mt-en-cy-cardiff-university
- Modelo base: https://huggingface.co/Helsinki-NLP/opus-mt-en-cy
- Serie de tutoriales hug-and-tune: https://github.com/StatsGary/hug-and-tune
- Dataset de entrenamiento: `techiaith/cardiff-university-tm-en-cy` (Techiaith, Bangor University)
- Corpus bilingue del Gobierno de Gales (dominio cruzado): `techiaith/llyw-cymru-en-cy-ogl`, config `cadw`
- Referencia del modelo base: Tiedemann y Thottingal (2020), OPUS-MT

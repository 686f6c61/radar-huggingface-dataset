# owntoo/owntoo-k8-228m

## Resumen

`owntoo-k8-228m` es un modelo de traduccion automatica neuronal bidireccional ingles-aleman (EN ↔ DE) desarrollado de forma independiente por el usuario `owntoo`. Con 228,5 millones de parametros totales (191,6 millones en el backbone), ocupa aproximadamente 436 MB en BF16 y esta disenado para ejecutarse integramente en CPU sin GPU, con un consumo de memoria en tiempo de ejecucion de unos 1,15 GiB en BF16.

El modelo es la generacion `k8` y sucede a `owntoo-k7-101m`, duplicando el tamano de parametros y reduciendo a la mitad los errores graves de traduccion (outliers con COMET < 0,50, de 84 a 42). Se entreno con aproximadamente 13,45 millones de pares de frases EN ↔ DE y se evaluo sobre 10.118 lineas de referencia de 7 conjuntos de benchmarks estandar (WMT24, WMT23, WMT22 y NTREX-128).

Su relevancia radica en que, con un modelo de menos de 250 millones de parametros y ejecucion solo en CPU, alcanza el segundo puesto global en COMET (0,8454) y el primero en chrF++ (60,76) frente a modelos mucho mayores como `MADLAD-400-3B` (2,94B) o `facebook/wmt19` (543,7M), lo que lo convierte en una opcion atractiva para entornos con recursos limitados o sin GPU. Los pesos no estan disponibles para descarga en el momento de redactar esta ficha; solo existe una demo en vivo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo de traduccion neuronal secuencia a secuencia; detalles de la arquitectura no especificados) |
| Parametros totales | 228,5M (191,6M en el backbone) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (la model card menciona un modo directo de 300 tokens) |
| Tipos de cuantizacion | BF16 (~436 MB) y FP32 (~872 MB) |
| Idiomas soportados | Ingles y aleman (EN ↔ DE, bidireccional) |
| Licencia | No disponible |
| Formato de pesos | No disponible (los pesos no estan disponibles para descarga) |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna del modelo (tipo de transformer, mecanismo de atencion, tokenizador ni innovaciones tecnicas concretas). Se trata de un modelo de traduccion neuronal secuencia a secuencia con 228,5M de parametros totales, de los cuales 191,6M corresponden al backbone. El modelo es bidireccional: traduce tanto de ingles a aleman como de aleman a ingles.

El entrenamiento se realizo sobre aproximadamente 13,45 millones de pares de frases EN ↔ DE, con preparacion de datos y evaluacion locales, y se ejecuto en una unica GPU. No se especifican en la informacion disponible detalles sobre composicion del dataset, tecnicas de alineacion, destilacion, RLHF o DPO. La model card menciona dos modos de inferencia (modo rapido y modo calidad) y un modo directo de 300 tokens, pero no describe en que consisten tecnicamente.

## Capacidades

- Traduccion automatica bidireccional ingles-aleman (EN → DE y DE → EN).
- Ejecucion en CPU sin GPU, con un consumo de memoria de ~1,15 GiB en BF16 y ~1,65 GiB en FP32.
- Dos modos de inferencia: modo rapido y modo calidad, con distinta velocidad y fidelidad.
- Modo directo de 300 tokens para entradas mas largas.
- No se documentan capacidades de generacion de texto general, razonamiento, codigo, matematicas, vision, tool calling ni agentes.
- No se documenta soporte multilingue fuera del par ingles-aleman.

## Casos de uso

- Traduccion de documentacion tecnica en entornos sin GPU: el modelo puede traducir manuales, guias y articulos tecnicos EN ↔ DE ejecutandose en servidores CPU o portatiles, con ~1,15 GiB de RAM y latencias de 0,54-0,94 s por frase en BF16 con 2 nucleos.
- Traduccion en el borde o en dispositivos con recursos limitados: al no requerir GPU y ocupar ~436 MB en BF16, es adecuado para aplicaciones de escritorio, plugins de navegador o servicios embebidos que necesiten traduccion offline.
- Localizacion de contenido web y correos: con 13,45M de pares de entrenamiento y buen rendimiento en chrF++ (60,76), puede emplearse para traducir paginas, boletines o correspondencia EN ↔ DE en pipelines por lotes.
- Atencion al cliente bilingue EN/DE: el modelo puede integrarse en un flujo de traduccion en tiempo real para conversaciones de soporte entre angloparlantes y germanoparlantes, con la ventaja de no depender de APIs externas.
- Traduccion de subtitulos y transcripciones: el modo directo de 300 tokens permite procesar segmentos de texto mas largos, util para subtitulos o parrafos de transcripciones.
- Evaluacion comparativa y research: al publicar resultados detallados sobre 7 conjuntos de benchmarks y metricas COMET, chrF++ y BLEU, sirve como referencia para investigacion en traduccion de bajo coste computacional.
- Traduccion en entornos con requisitos de privacidad: al ejecutarse localmente sin envio de datos a la nube, es apto para textos sensibles que no pueden salir de la organizacion.

## Benchmarks y rendimiento

Los resultados se evaluaron sobre 10.118 lineas de 7 conjuntos estandar (WMT24, WMT23, WMT22 y NTREX-128), con 5.588 lineas EN → DE y 4.530 lineas DE → EN.

**COMET (wmt22-comet-da, mayor es mejor):**

| Modelo | Idiomas | Tamano | Global (7 sets) | EN → DE | DE → EN |
|---|---|---:|---:|---:|---:|
| MADLAD-400-3B | 400+ | 2,94B | 0,8475 | 0,8403 | 0,8572 |
| owntoo-k8-228m | 2 | 228,5M | 0,8454 | 0,8378 | 0,8555 |
| facebook/wmt19 | 2 | 543,7M | 0,8409 | 0,8313 | 0,8536 |
| owntoo-k7-101m | 2 | 100,7M | 0,8311 | 0,8234 | 0,8413 |
| NLLB-200-1.3B | 200 | 1,37B | 0,8265 | 0,8169 | 0,8394 |
| opus-mt-tc-big-gmw | Germanicas | ~215M | 0,8085 | 0,7895 | 0,8339 |
| opus-mt-tc-big-ende | Solo EN → DE | ~245M | 0,8029 | 0,8029 | - |
| Helsinki-NLP/opus-mt | 2 | 2×74M | 0,7981 | 0,7694 | 0,8363 |

**chrF++ (mayor es mejor):**

| Modelo | Global (7 sets) | EN → DE | DE → EN |
|---|---:|---:|---:|
| owntoo-k8-228m | 60,76 | 60,44 | 61,20 |
| MADLAD-400-3B | 60,70 | 60,56 | 60,88 |
| facebook/wmt19 | 60,27 | 58,97 | 62,01 |
| owntoo-k7-101m | 58,72 | 58,65 | 58,81 |
| NLLB-200-1.3B | 57,51 | 56,81 | 58,43 |
| Helsinki-NLP/opus-mt | 57,28 | 55,87 | 59,16 |
| opus-mt-tc-big-ende | 55,80 | 55,80 | - |

**Outliers graves (COMET < 0,50, menor es mejor):**

| Modelo | Total | Porcentaje | EN → DE | DE → EN | >= 0,80 |
|---|---:|---:|---:|---:|---:|
| owntoo-k8-228m | 42 | 0,42% | 34 | 8 | 78,9% |
| MADLAD-400-3B | 45 | 0,44% | 36 | 9 | 80,3% |
| facebook/wmt19 | 52 | 0,51% | 41 | 11 | 78,4% |
| owntoo-k7-101m | 84 | 0,83% | 70 | 14 | 73,2% |
| NLLB-200-1.3B | 102 | 1,01% | 78 | 24 | 74,5% |
| opus-mt-tc-big-gmw | 164 | 1,62% | 152 | 12 | 68,1% |
| opus-mt-tc-big-ende | 153 | 2,74% | 153 | - | 66,4% |
| Helsinki-NLP/opus-mt | 285 | 2,82% | 266 | 19 | 64,9% |

La model card tambien indica que, en el modo directo de 300 tokens, `owntoo-k8-228m` ocupa el primer puesto en outliers con 44 frente a los 45 de `MADLAD-400-3B` y los 53 de `facebook/wmt19`. No se publican resultados de BLEU en detalle en la informacion disponible, aunque la model card menciona una mejora de +2,52 BLEU frente a `k7`.

## Requisitos de hardware

- VRAM: no requiere GPU. En CPU consume ~1,15 GiB de RAM en BF16 y ~1,65 GiB en FP32.
- GPU recomendadas: no aplica; el modelo esta disenado para ejecucion en CPU. No se documenta soporte GPU.
- Cabe en cualquier equipo consumer: si, con ~1,15 GiB de RAM en BF16 y ~436 MB de almacenamiento para los pesos.
- Opciones de despliegue: no se especifican frameworks de inferencia (vLLM, llama.cpp, Ollama, TGI) en la informacion disponible. Existe una demo en vivo en Hugging Face Spaces.
- Latencia y throughput: con 2 nucleos fisicos de CPU (AMD Ryzen 7 9800X3D), frases tipicas de 15-20 palabras: ~0,54-0,94 s por frase en BF16 (~27-47 tok/s) y ~1,36-2,67 s en FP32 (~10-19 tok/s). En vCPU compartidas de nube puede ser algo mas lento.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | Contexto | COMET global | chrF++ global | Outliers (<0,50) | Licencia | Disponibilidad |
|---|---:|---|---|---:|---:|---:|---|---|
| owntoo-k8-228m | 228,5M | EN ↔ DE | No disponible | 0,8454 | 60,76 | 42 | No disponible | Solo demo (pesos no descargables) |
| facebook/wmt19 | 543,7M | EN ↔ DE | No disponible | 0,8409 | 60,27 | 52 | No disponible en la info | Disponible en Hugging Face |
| NLLB-200-1.3B | 1,37B | 200 | No disponible | 0,8265 | 57,51 | 102 | No disponible en la info | Disponible en Hugging Face |
| MADLAD-400-3B | 2,94B | 400+ | No disponible | 0,8475 | 60,70 | 45 | No disponible en la info | Disponible en Hugging Face |
| opus-mt-tc-big-gmw | ~215M | Germanicas | No disponible | 0,8085 | 57,51 (no consta en la tabla; 57,51 es NLLB) | 164 | No disponible en la info | Disponible en Hugging Face |

Nota: la fila de `opus-mt-tc-big-gmw` en chrF++ no aparece en la informacion proporcionada; el valor 57,51 corresponde a `NLLB-200-1.3B`. El modelo destaca por ofrecer rendimiento cercano a `MADLAD-400-3B` (13 veces mayor) con un modelo 13 veces menor y ejecucion solo en CPU.

## Limitaciones y advertencias

- Los pesos del modelo no estan disponibles para descarga en el momento de la publicacion; solo existe una demo en vivo, lo que limita su uso en produccion.
- La licencia no esta especificada, por lo que no se puede confirmar si el uso comercial esta permitido.
- Solo soporta el par de idiomas ingles-aleman; no es un modelo multilingue general.
- No se documentan sesgos conocidos, pero al entrenarse con 13,45M de pares EN ↔ DE puede heredar sesgos de dominio y estilo de esas fuentes.
- Riesgo de alucinacion y errores graves: aunque el modelo reduce los outliers a 42 (0,42%), siguen existiendo casos de mistraduccion, omision o fragmentos sin traducir.
- No se especifica la longitud de contexto maxima ni el comportamiento con entradas muy largas; el modo directo de 300 tokens sugiere un limite practico.
- No se documentan mecanismos de seguridad, filtrado de contenido ni evaluacion de robustez frente a entradas adversarias.
- El rendimiento se midio en un procesador concreto (Ryzen 7 9800X3D); en vCPU compartidas la latencia puede degradarse.
- No se especifican frameworks de despliegue estandar, lo que puede complicar la integracion en pipelines existentes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/owntoo/owntoo-k8-228m
- Demo en vivo (Space): https://huggingface.co/spaces/devo111/owntoo-translator
- Modelo predecesor `owntoo-k7-101m`: https://huggingface.co/owntoo/owntoo-k7-101m
- README en aleman: README_DE.md (referenciado en la model card, sin URL directa proporcionada)

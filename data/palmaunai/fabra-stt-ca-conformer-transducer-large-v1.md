# palmaunai/fabra-stt-ca-conformer-transducer-large-v1

## Resumen

FABRA STT v1 es un modelo de reconocimiento automático del habla (ASR) para catalán desarrollado por palmaunai. Se trata de un Conformer-Transducer (RNNT) de aproximadamente 120 millones de parámetros construido sobre NeMo, afinado a partir del modelo `projecte-aina/stt_ca-es_conformer_transducer_large` del proyecto AINA. Su nombre rinde homenaje a Pompeu Fabra, responsable de la normativa moderna del catalán.

El modelo resuelve la transcripción de audio en catalán con una huella reducida: cabe en CPU y es muy rápido en GPU (RTFx de 55,0 según la Arena del BSC). Su relevancia actual radica en que ocupa el primer puesto de 46 modelos en el Catalan ASR Arena del Barcelona Supercomputing Center, con un WER ponderado del 3,83 % frente al 3,89 % del modelo base, consultado el 28 de diciembre de 2026.

La mejora global respecto al modelo base es pequeña (0,06 puntos), pero se concentra en valenciano y balear (ValBal: 19,82 % frente a 21,97 %). En los acentos catalanes de Common Voice el modelo base de AINA sigue siendo ligeramente mejor (2,55 % frente a 2,62 %).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Conformer-Transducer (RNNT), NeMo |
| Parametros totales | ~120 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (clips de audio de hasta 30 s en el afinado) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | catalán (ca) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | `.nemo` (NeMo) |

## Arquitectura y entrenamiento

El modelo es un Conformer-Transducer (RNNT) implementado en NeMo, con la misma arquitectura y el mismo tokenizador que el modelo base `projecte-aina/stt_ca-es_conformer_transducer_large` (revisión `1443963569fb64b5f24b758a6106b9279f9d4aed`); solo cambian los pesos. La entrada es audio mono a 16 kHz y la salida es texto en minúsculas y sin puntuación, igual que en el modelo base.

El afinamiento empleó aproximadamente 53,5 horas de datos: Common Voice catalán (CC0) equilibrado por acento (central, balear, valenciano, noroccidental y septentrional) y FLEURS ca train (CC BY 4.0), con audio original y sin datos sintéticos. La receta fue AdamW con learning rate de 2e-5 y scheduler cosine, BatchNorm congelado, clips de hasta 30 s, entrenamiento en 2×T4 y media de los 5 últimos checkpoints. Como innovación técnica destacable, se aplicó una penalización del token *blank* (δ = 1,0) restando 1,0 al sesgo del *blank* en la capa final del *joint*: es un cambio de pesos, no de arquitectura, equivalente a una *blank penalty* en la decodificación, y reduce las eliminaciones.

## Capacidades

- Reconocimiento automático del habla en catalán (transcripción de audio mono a 16 kHz).
- Salida de texto en minúsculas y sin puntuación, coherente con el modelo base.
- Cobertura de acentos catalanes: central, balear, valenciano, noroccidental y septentrional, con equilibrio explícito en el afinamiento.
- Robustez ante silencio y ruido: según mediciones propias del autor, 0 palabras inventadas en silencio o ruido entre −50 y −30 dBFS.
- Velocidad de inferencia elevada: RTFx de 55,0 en la Arena del BSC (frente a 44,7 del modelo base).
- No se declaran capacidades de tool calling, agentes, visión, audio generativo ni modo de razonamiento.

## Casos de uso

- Transcripción de sesiones parlamentarias: el modelo está evaluado en Parlament Parla v3 (4,13 % WER) y en el Parlament de Catalunya en condiciones limpias y difíciles, lo que lo hace adecuado para actas y subtitulado de plenos con audio de sala.
- Subtitulado y transcripción de medios en catalán: con RTFx de 55,0 y ~120 M de parámetros, permite procesar horas de audio en GPU de forma económica y desplegar en CPU para volúmenes moderados.
- Atención al cliente en catalán: transcripción de llamadas y mensajes de voz en centros de contacto, con buen comportamiento en los distintos acentos catalanes gracias al equilibrio del afinamiento.
- Documentación administrativa en valenciano y balear: la mejora más clara del modelo se da en ValBal (19,82 % frente a 21,97 %) y en Corts Valencianes (5,99 %), lo que lo hace preferible para administraciones de esas variedades.
- Sistemas de accesibilidad: generación de subtítulos en directo o diferidos para contenidos en catalán, con un modelo lo bastante pequeño para ejecutarse en equipos sin GPU dedicada.
- Pipelines de transcripción de corpus de investigación: integrable en flujos con NeMo para procesar Common Voice o FLEURS ca y comparar contra el modelo base de AINA.
- Dictado y asistentes de voz locales: al caber en CPU, es viable en aplicaciones de escritorio o dispositivos con requisitos de privacidad que impidan enviar audio a la nube.

## Benchmarks y rendimiento

Resultados declarados por el autor en el Catalan ASR Arena (BSC), consultados el 28 de diciembre de 2026. WER en %, más bajo es mejor.

| Conjunto | AINA (base) | FABRA v1 |
|---|---|---|
| Mitjana ponderada | 3,89 | 3,83 |
| Parlament Parla v3 | 4,25 | 4,13 |
| Corts Valencianes | 6,07 | 5,99 |
| Common Voice, accents catalans | 2,55 | 2,62 |
| Google FLEURS ca (1) | 3,77 | 3,57 |
| ValBal (valencià i balear) | 21,97 | 19,82 |
| Velocidad (RTFx, más alto es mejor) | 44,7 | 55,0 |

(1) FABRA se afinó con FLEURS ca *train*. No vio ningún clip del test, pero sí el mismo tipo de datos, por lo que esta cifra puede estar favorecida.

Mediciones propias del autor durante el desarrollo (no oficiales, tomadas antes del resultado de la Arena con un reproductor de su metodología):

| Conjunto | AINA (base) | FABRA v1 | Cambio |
|---|---|---|---|
| Common Voice catalán, test por acentos | 2,59 | 2,29 | −12 % |
| FLEURS ca, test | 3,57 | 3,32 | −7 % |
| Parlament de Catalunya (dev, limpio) | 12,27 | 11,80 | −4 % |
| Parlament de Catalunya (dev, difícil) | 14,50 | 13,33 | −8 % |
| Corts Valencianes (dev, clips cortos) | 6,02 | 5,54 | −8 % |
| Palabras inventadas en silencio o ruido (−50 a −30 dBFS) | — | 0 | |

## Requisitos de hardware

- VRAM estimada: con ~120 M de parámetros, la inferencia en FP32 requiere del orden de 0,5 GB de pesos; no se han publicado cifras oficiales de VRAM.
- GPU recomendadas: el autor afinó con 2×T4; cualquier GPU con al menos unos pocos GB de VRAM es suficiente. Para alta concurrencia se recomienda A100, H100 o L4.
- GPU de consumo: cabe holgadamente en cualquier GPU de consumo moderna (RTX 3060, RTX 4090, etc.) e incluso funciona en CPU, según declara el autor.
- Opciones de despliegue: librería NeMo (`nemo.collections.asr`), cargando el fichero `.nemo` desde Hugging Face. No se mencionan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: RTFx de 55,0 medido en el Catalan ASR Arena; no se publican latencias absolutas ni throughput en otros formatos.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | WER ponderado (Arena BSC) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| FABRA STT v1 | ~120 M | no disponible | 3,83 | CC-BY-4.0 | Hugging Face (NeMo) |
| AINA `stt_ca-es_conformer_transducer_large` | no disponible | no disponible | 3,89 | no disponible en la información | Hugging Face |
| Otros modelos de la Arena BSC | no disponible | no disponible | por encima de 3,83 (FABRA es 1.º de 46) | no disponible | Catalan ASR Arena |

No se dispone de datos detallados de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Solo soporta catalán; no hay capacidades multilingües declaradas.
- La salida es texto en minúsculas y sin puntuación, lo que puede requerir postprocesado para producción.
- El modelo base de AINA obtiene mejor WER en los acentos catalanes de Common Voice (2,55 % frente a 2,62 %); si ese es el dominio principal, el modelo base puede ser preferible.
- El resultado en FLEURS ca puede estar favorecido porque el afinamiento usó FLEURS ca train (mismo tipo de datos, sin clips del test).
- Las mediciones de desarrollo del autor (no oficiales) mostraban mejoras en Common Voice que la Arena no ha confirmado.
- Se usaron otros clips de Common Voice de hablantes que también aparecen en el test (aunque no los clips del test), lo que introduce un posible sesgo de solapamiento de hablantes.
- El modelo tiene una penalización del token *blank* (δ = 1,0) en los pesos del *joint*; quien compare resultados o modifique el sesgo debe tenerlo en cuenta.
- Riesgo de alucinación: el autor reporta 0 palabras inventadas en silencio o ruido en sus pruebas, pero no hay evaluación independiente más allá de la Arena.
- La licencia CC-BY-4.0 permite uso comercial con atribución; conviene verificar las condiciones del modelo base AINA y de los datasets empleados (Common Voice CC0 y FLEURS CC BY 4.0).
- No se publican datos de sesgo, idiomas adicionales ni límites de contexto o duración de audio fuera de los clips de 30 s usados en el afinamiento.

## Enlaces

- Hugging Face: https://huggingface.co/palmaunai/fabra-stt-ca-conformer-transducer-large-v1
- Modelo base: https://huggingface.co/projecte-aina/stt_ca-es_conformer_transducer_large
- Catalan ASR Arena (BSC): https://huggingface.co/spaces/BSC-LT/CATALAN-ASR-ARENA

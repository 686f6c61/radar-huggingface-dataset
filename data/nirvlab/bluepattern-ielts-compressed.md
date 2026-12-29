# NIRVLab/bluepattern-ielts-compressed

## Resumen

BluePattern IELTS — Compressed Checkpoints es un conjunto de artefactos de evaluacion automatica de redacciones IELTS (Writing Task 2) y reconocimiento de voz para Speaking, desarrollado por NIRVLab y publicado bajo licencia Apache 2.0. No se trata de un unico modelo generativo, sino de una coleccion de checkpoints especializados: un modelo GBDT hibrido linguistico (joblib, 1,54 MB), un estudiante MiniLM-L6 destilado de un ensamblado profesor DeBERTa-v3-small + GBDT (FP32 e INT8 mixto) y un Whisper-tiny.en cuantizado a INT8 mixto para transcripcion.

El problema que resuelve es la puntuacion automatica y de bajo coste de ensayos IELTS: el checkpoint INT8 mixto de MiniLM-L6 alcanza un QWK de 0,6941 (MAE 0,8536) en el split de test, y combinado con el GBDT hibrido mejora a QWK 0,7182, con un tamano 9,68 veces menor que el modelo profesor. Todo el pipeline esta disenado para inferencia en CPU (P50 de 9,57 ms para el modelo GBDT), lo que lo hace viable en entornos educativos con presupuesto limitado.

La relevancia actual radica en su enfoque de compresion consciente de sensibilidad (mixed-precision INT8) verificada en hardware real y en un protocolo estricto de deduplicacion del dataset (`6,15 %` de ensayos duplicados eliminados) antes de separar train/val/test. Esta orientado a edtech vietnamita segun sus tags, aunque los idiomas soportados no estan declarados explicitamente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Multiples componentes: TF-IDF Ridge + HGBDT (joblib); MiniLM-L6-H384-uncased destilado (student); Whisper-tiny.en (ASR) |
| Parametros totales | no disponible (MiniLM-L6 base: no disponible en la informacion) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP32, INT8 mixto sensible a sensibilidad (sensitivity-aware mixed-precision) |
| Idiomas soportados | no disponible (tag `vietnamese-edtech` sugiere enfoque en vietnamita; Whisper-tiny.en orientado a ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | joblib, `.pt` (PyTorch) |
| Tamano del repo | 0,3 GB |

## Arquitectura y entrenamiento

El sistema combina cuatro artefactos independientes. El primero es un modelo hibrido linguistico (`writing_hybrid_linguistic_gbdt.joblib`): combina caracteristicas TF-IDF de palabra y caracter con un Ridge, 21 caracteristicas linguisticas especificas de IELTS y un HistGradientBoosting (HGBDT). El segundo es un estudiante MiniLM-L6-H384-uncased obtenido por destilacion de conocimiento (KD) de un ensamblado profesor formado por DeBERTa-v3-small y GBDT, cuyo rendimiento de referencia en test es QWK 0,7539. Este estudiante se publica en FP32 (86,69 MB) y en INT8 mixto (55,92 MB).

El checkpoint INT8 mixto emplea una cuantizacion consciente de la sensibilidad de cada capa, verificada en hardware real; el autor documenta explicitamente que una cuantizacion dinamica INT8 ingenua sobre DeBERTa-v3-base para NLI colapso en ANLI dev_r1 (F1 0,1710 frente a 0,7543 en FP16) y no se despliega. Para Speaking se incluye un Whisper-tiny.en con INT8 mixto. El protocolo de datos elimina `605` ensayos duplicados (`6,15 %`) y separa `train_sub = 7.296`, `val = 996`, `test = 487`, con el conjunto de test nunca utilizado para entrenamiento, ensamblado ni calibracion. No se indican datos sobre RLHF/DPO ni el numero total de tokens de entrenamiento.

## Capacidades

- Puntuacion automatica de ensayos IELTS Writing Task 2 (regresion de banda mediante QWK).
- Extraccion y uso de 21 caracteristicas linguisticas especificas de IELTS.
- Destilacion de conocimiento desde un ensamblado DeBERTa-v3-small + GBDT hacia un estudiante MiniLM-L6.
- Cuantizacion INT8 mixta consciente de sensibilidad para despliegue en CPU.
- Inferencia hibrida: combinacion del estudiante INT8 con el modelo GBDT para mejorar la puntuacion (QWK 0,7182).
- Reconocimiento de voz (speaking) con Whisper-tiny.en cuantizado a INT8 mixto (WER 8,67 %, RTF 0,1438).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Modo thinking: no disponible.
- Capacidades multilingues: no disponible (los tags sugieren enfoque vietnamita/ingles).

## Casos de uso

- Correccion masiva de ensayos IELTS en plataformas edtech: el modelo GBDT hibrido puntua en CPU con P50 de 9,57 ms por ensayo, permitiendo evaluar miles de redacciones en minutos sin GPU.
- Deteccion de patrones linguisticos especificos de IELTS: las 21 caracteristicas linguisticas permiten desglosar el feedback por criterios como cohesion, rango lexico o correccion gramatical.
- Despliegue en servidores de bajo coste: el checkpoint INT8 mixto de 55,92 MB es 9,68 veces menor que el profesor y permite ejecutar la puntuacion en CPU dentro de contenedores ligeros.
- Puntuacion hibrida de alta precision: combinando el estudiante INT8 con el GBDT se obtiene QWK 0,7182, util en calibraciones de examenes con requisitos de consistencia.
- Evaluacion de Speaking sobre grabaciones: Whisper-tiny.en INT8 (RTF 0,1438) transcribe respuestas de alumnos en tiempo practicamente real; el WER reportado de 8,67 % es sobre `librispeech_asr_dummy` (N=20).
- Prototipado academico y benchmarking de compresion: los checkpoints sirven como referencia reproducible de compresion INT8 sensible a sensibilidad comparada con FP32.

## Benchmarks y rendimiento

| Modelo / artefacto | Metrica | Valor | Notas |
|---|---|---|---|
| `writing_hybrid_linguistic_gbdt.joblib` | QWK / MAE | 0,6641 / 0,9230 | CPU P50 9,57 ms |
| `writing_student_minilm_l6_fp32.pt` | QWK / MAE | 0,6927 / 0,8579 | Destilado de ensamblado (profesor QWK 0,7539) |
| `writing_student_minilm_l6_int8_mixed.pt` | QWK / MAE | 0,6941 / 0,8536 | 9,68x menor que profesor; hibrido con GBDT: QWK 0,7182 |
| `speaking_whisper_tiny_en_int8_mixed.pt` | WER / RTF | 8,67 % / 0,1438 | `librispeech_asr_dummy` (N=20) |
| Referencia negativa: DeBERTa-v3-base NLI INT8 dinamico | F1 en ANLI dev_r1 | 0,1710 (FP16: 0,7543) | Colapso, no desplegado |

## Requisitos de hardware

- Inferencia en CPU: el modelo GBDT (1,54 MB) ejecuta con P50 de 9,57 ms; el estudiante MiniLM-L6 INT8 (55,92 MB) y Whisper-tiny.en INT8 (172,88 MB) estan disenados para CPU.
- VRAM estimada para inferencia: no disponible en la informacion (los checkpoints mas grandes son de 86,69 MB en FP32, lo que implica huella muy baja).
- GPU recomendadas: no disponibles; el autor enfatiza despliegue en CPU.
- Compatibilidad con GPU de consumo: si, cabe en cualquier GPU de consumo o incluso sin GPU (inferencia CPU).
- Opciones de despliegue: PyTorch (`.pt`), `joblib`/scikit-learn para el modelo GBDT; vLLM, llama.cpp, Ollama o TGI no se mencionan.
- Latencia y throughput: CPU P50 9,57 ms para el GBDT; RTF 0,1438 para Whisper-tiny.en (mayor velocidad que tiempo real).

## Comparativa con modelos similares

| Modelo / ruta | Tipo | Tamano | Metrica QWK (test) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BluePattern INT8 mixto + GBDT | Hibrido estudiante + GBDT | 57,5 MB (aprox.) | 0,7182 | Apache 2.0 | HF NIRVLab |
| BluePattern estudiante INT8 mixto | MiniLM-L6 destilado | 55,92 MB | 0,6941 | Apache 2.0 | HF NIRVLab |
| BluePattern estudiante FP32 | MiniLM-L6 destilado | 86,69 MB | 0,6927 | Apache 2.0 | HF NIRVLab |
| BluePattern GBDT hibrido | TF-IDF + HGBDT | 1,54 MB | 0,6641 | Apache 2.0 | HF NIRVLab |
| Profesor DeBERTa-v3-small + GBDT | Ensamblado | no disponible | 0,7539 | no disponible | no desplegado en el repo |
| Otros modelos de ensayo IELTS | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El autor advierte que una cuantizacion INT8 dinamica ingenua puede colapsar el modelo (F1 0,1710 en ANLI dev_r1 frente a 0,7543 en FP16); no debe sustituirse el esquema INT8 mixto por cuantizacion dinamica estandar.
- El WER de Whisper-tiny.en (8,67 %) se mide en `librispeech_asr_dummy` con solo N=20 muestras, por lo que no es representativo de calidad en produccion.
- La evaluacion correspondiente al split `test = 487` es pequena; la varianza de la metrica puede ser apreciable.
- Los idiomas explicitamente soportados no estan documentados; el tag `vietnamese-edtech` sugiere un sesgo hacia ese mercado, y Whisper-tiny.en esta orientado a ingles.
- No hay informacion sobre sesgos ni sobre riesgos de alucinacion; el modelo GBDT y los estudiantes MiniLM-L6 realizan regresion sobre caracteristicas, por lo que el riesgo principal es de imprecision en la banda asignada, no de alucinacion generativa.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribucion, siempre que se respeten los terminos de las dependencias (MiniLM-L6, Whisper-tiny.en).
- Descargas y likes en Hugging Face: 0 en ambos casos; no hay evidencia publica de adopcion ni de mantenimiento continuo.
- La inferencia hibrida QWK 0,7182 es el resultado reportado del autor, pero no se detalla la composicion exacta del ensamblado hibrido en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/NIRVLab/bluepattern-ielts-compressed
- Dataset de referencia: `chillies/IELTS-writing-task-2-evaluation` (mencionado, sin URL en la informacion)
- Arquitectura base estudiante: `nreimers/MiniLM-L6-H384-uncased` (mencionado, sin URL en la informacion)
- Repositorio, paper, blog o demo adicionales: no disponibles en la informacion.

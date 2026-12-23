# WindyTranslate/translate-windy-hplt-en-te

## Resumen

`translate-windy-hplt-en-te` es un modelo de traduccion automatica neuronal bilingue para el par ingles-telugu (en a te), desarrollado por Windstorm Labs a partir del modelo `HPLT/translate-en-te-v2.0-hplt_opus` del proyecto HPLT. Deriva de una arquitectura Marian (transformer encoder-decoder) y se distribuye en formato CTranslate2 cuantizado a INT8, optimizado para inferencia rapida en CPU.

El modelo se obtiene mediante un ajuste fino con LoRA sobre pares de frases paralelas, fusionado posteriormente en los pesos base y cuantizado a INT8. Su relevancia practica radica en que ofrece un artefacto ligero (aproximadamente 0,1 GB de repositorio) listo para desplegar en entornos sin GPU, con un rendimiento declarado de 37,33 spBLEU y 56,57 chrF en FLORES-200 devtest.

El modelo esta orientado a un unico par de idiomas y a la tarea de traduccion; no esta disenado para generacion de texto general, razonamiento ni otras capacidades de los modelos de lenguaje.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Marian (transformer encoder-decoder) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT8 (CTranslate2) |
| Idiomas soportados | Ingles (en) y telugu (te) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | CTranslate2 (`model.bin`) |

## Arquitectura y entrenamiento

El modelo parte de `HPLT/translate-en-te-v2.0-hplt_opus`, una traduccion automatica de arquitectura Marian (transformer encoder-decoder) publicada por el proyecto HPLT. Windstorm Labs realizo un ajuste fino con LoRA sobre el artefacto convertido a CTranslate2, con rango 8 y alpha 16, tasa de aprendizaje 2,5e-06, 50 pasos, semilla 42 y modulos objetivo `q_proj` y `v_proj`. El conjunto de entrenamiento fue `opus100_en-te`, con 2.000 pares de frases, y se modificaron 36 tensores.

Tras el ajuste fino, los pesos LoRA se fusionaron en los pesos base y el modelo se cuantizo a INT8. El autor publica los hashes SHA-256 del `model.bin` base y del artefacto final para verificar la procedencia. No se documenta el numero de tokens de entrenamiento del modelo base original ni si hubo etapas de RLHF o DPO, ya que se trata de un modelo de traduccion y no de un modelo generativo conversacional.

## Capacidades

- Traduccion automatica bilingue de ingles a telugu.
- Inferencia en CPU optimizada mediante cuantizacion INT8 con CTranslate2.
- Decodificacion con busqueda en haz (beam search; la evaluacion usa beam 4).
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No dispone de modo de pensamiento (thinking mode), vision ni audio.
- Cobertura multilingue limitada al par en-te.

## Casos de uso

- Traduccion de documentacion tecnica al telugu: el modelo puede traducir articulos y guias en ingles a telugu en entornos de servidor sin GPU, aprovechando su formato INT8 y su baja huella de memoria.
- Localizacion de interfaces y cadenas de software: integrable en pipelines de localizacion que procesan lotes de frases cortas en ingles y necesitan salida en telugu con baja latencia en CPU.
- Traduccion de contenido editorial y noticias: el modelo fue evaluado en FLORES-200, un corpus de noticias y prosa enciclopedica, por lo que es adecuado para textos informativos de registro formal.
- Servicio de traduccion en aplicaciones web: al ocupar aproximadamente 0,1 GB y ejecutarse en CPU con CTranslate2, puede desplegarse en contenedores ligeros o funciones serverless para traduccion bajo demanda.
- Procesamiento por lotes de corpus paralelos: util para generar datos de entrenamiento o evaluar sistemas multilingues traduciendo grandes volumenes de frases en ingles a telugu sin requerir aceleradores.
- Traduccion integrada en herramientas de accesibilidad: permite ofrecer contenido en telugu a usuarios de habla telugu dentro de plataformas que ya operan en ingles, con un coste de infraestructura minimo.

## Benchmarks y rendimiento

Evaluacion declarada en FLORES-200 devtest (200 frases, beam 4, CTranslate2 INT8 en CPU):

| Metrica | Valor |
|---|---:|
| spBLEU | 37,33 |
| chrF | 56,57 |

No se han publicado resultados comparativos con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en CPU; el repositorio ocupa aproximadamente 0,1 GB en disco con cuantizacion INT8.
- GPU recomendadas: no se especifican; el modelo esta optimizado para CPU con CTranslate2.
- Cabe en GPU de consumo: si, dado su tamano reducido, aunque el autor no documenta requisitos de GPU.
- Opciones de despliegue: CTranslate2 (libreria nativa del artefacto); no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles; la evaluacion se realizo en CPU con beam 4, pero no se publican tiempos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| translate-windy-hplt-en-te | no disponible | no disponible | 37,33 spBLEU / 56,57 chrF (FLORES-200 devtest) | CC-BY-4.0 | Hugging Face (CTranslate2 INT8) |
| HPLT/translate-en-te-v2.0-hplt_opus | no disponible | no disponible | no disponible | no disponible | Hugging Face |
| Otros modelos en-te | no disponible | no disponible | no disponible | no disponible | no disponible |

El unico comparable directo identificado es el modelo base del que deriva, `HPLT/translate-en-te-v2.0-hplt_opus`; no se dispone de metricas publicadas de ese modelo base en la informacion proporcionada para comparar el efecto del ajuste fino.

## Limitaciones y advertencias

- Modelo de un unico par de idiomas (en a te); no traduce en la direccion inversa ni otros pares.
- La evaluacion se limita a FLORES-200 (noticias y prosa enciclopedica) con 200 frases; no se realizo evaluacion humana.
- El ajuste fino uso solo 2.000 pares de frases de `opus100_en-te`, lo que puede limitar la cobertura de dominios especializados.
- Riesgo de alucinacion o traduccion incorrecta en terminologia tecnica, nombres propios y textos fuera del dominio de entrenamiento.
- La licencia CC-BY-4.0 exige atribucion; el autor indica que la atribucion a HPLT se mantiene y que el modelo fue modificado por Windstorm Labs.
- No se documentan sesgos conocidos ni limitaciones de contexto especificas.
- El modelo no es un modelo de lenguaje generativo: no debe usarse para tareas de razonamiento, codigo o conversacion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/WindyTranslate/translate-windy-hplt-en-te
- Modelo base: https://huggingface.co/HPLT/translate-en-te-v2.0-hplt_opus
- Catalogo de modelos de Windstorm Labs: https://windytranslate.com/models/translate-windy-hplt-en-te
- Aplicacion web Windy Traveler: https://windytraveler.com

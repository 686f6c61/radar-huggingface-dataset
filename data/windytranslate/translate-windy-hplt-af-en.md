# WindyTranslate/translate-windy-hplt-af-en

## Resumen

`translate-windy-hplt-af-en` es un modelo de traduccion automatica neuronal bilingue para el par afrikaans-ingles (af a en), publicado por WindyTranslate (Windstorm Labs) dentro de su catalogo abierto de modelos. Deriva del modelo Marian `HPLT/translate-af-en-v2.0-hplt_opus` del proyecto HPLT, sobre el que se aplico un ajuste fino con LoRA y una posterior conversion a CTranslate2 en cuantizacion INT8 para inferencia rapida en CPU.

El modelo resuelve una tarea concreta y acotada: traducir texto de afrikaans a ingles con un artefacto ligero (el repositorio ocupa aproximadamente 0,1 GB), lo que lo hace adecuado para despliegues en entornos sin GPU o con recursos muy limitados. Su relevancia practica radica en el formato de despliegue: al estar en CTranslate2 INT8, puede servirse con la libreria CTranslate2 en CPU con latencias bajas y sin dependencias de aceleradores hardware.

La ficha se basa exclusivamente en la informacion publicada en la model card y en los metadatos del repositorio de Hugging Face; los datos no disponibles se indican como tales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Marian (transformer encoder-decoder), convertido a CTranslate2 |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT8 (CTranslate2) |
| Idiomas soportados | afrikaans (af) a ingles (en); par unico |
| Licencia | CC-BY-4.0 |
| Formato de pesos | CTranslate2 (`model.bin`), cuantizado INT8 |

## Arquitectura y entrenamiento

El modelo es un Marian, es decir, un transformer encoder-decoder disenado especificamente para traduccion automatica, heredado de `HPLT/translate-af-en-v2.0-hplt_opus`. El procedimiento aplicado por Windstorm Labs consistio en convertir la release original de Marian, aplicar un ajuste fino con LoRA sobre datos paralelos del par af-en, fusionar los adaptadores en los pesos base y cuantizar finalmente a INT8 para CTranslate2.

Los hiperparametros del ajuste fino publicados son: rango 8 y alpha 16, tasa de aprendizaje 2,5e-06, 50 pasos, modulos objetivo `q_proj` y `v_proj`, semilla 42. Los datos de entrenamiento fueron `opus100_af-en` con 2.000 pares de frases, y se modificaron 36 tensores. La model card incluye hashes SHA-256 del `model.bin` base y del artefacto publicado, verificados tras la cuantizacion INT8. No se documenta el numero de tokens de entrenamiento del modelo original ni si hubo tecnicas de RLHF o DPO.

## Capacidades

- Traduccion automatica de texto de afrikaans a ingles, unica direccion soportada.
- Inferencia en CPU mediante CTranslate2 con pesos INT8, sin necesidad de GPU.
- Decodificacion por haz (beam search); la evaluacion publicada usa beam 4.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documenta capacidad multilingue mas alla del par af-en.
- No se documentan capacidades de vision, audio ni modo de razonamiento extendido.

## Casos de uso

- Traduccion de contenido editorial y noticias del afrikaans al ingles: el modelo esta evaluado en FLORES-200, un corpus de noticias y prosa enciclopedica, por lo que encaja en la traduccion de articulos y textos informativos con calidad medida en ese dominio.
- Localizacion de documentacion tecnica y productos para mercados de habla afrikaans: al ser un artefacto de 0,1 GB en INT8, puede integrarse en pipelines de localizacion que procesan lotes de cadenas en servidores CPU sin GPU.
- Traduccion en tiempo real en aplicaciones web o moviles: la inferencia CTranslate2 en CPU permite servir traducciones con baja latencia en entornos donde no hay acelerador, integrandose en APIs REST o servicios backend.
- Procesamiento por lotes de corpus paralelos: el modelo puede usarse para generar traducciones de referencia o ampliar datasets af-en en tareas de investigacion linguistica, dado su formato ligero y su licencia permisiva CC-BY-4.0.
- Traduccion de contenido de usuario en plataformas comunitarias: foros, comentarios y mensajes en afrikaans pueden traducirse a ingles para moderacion o analisis posterior, con la advertencia de que no hay evaluacion humana publicada.
- Servicio de traduccion de bajo coste en entornos edge: al no requerir GPU, puede desplegarse en contenedores pequenos o dispositivos con CPU, cubriendo necesidades de traduccion af-en en organizaciones con infraestructura limitada.

## Benchmarks y rendimiento

Evaluacion publicada en FLORES-200 devtest, 200 frases, beam 4, CTranslate2 INT8 en CPU:

| Metrica | Valor |
|---|---:|
| spBLEU | 52,39 |
| chrF | 70,3 |

No se han publicado resultados comparativos frente a otros modelos en la informacion disponible, ni evaluacion humana.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en el despliegue previsto; el modelo esta cuantizado a INT8 para ejecucion en CPU. El repositorio completo ocupa aproximadamente 0,1 GB.
- GPU recomendadas: no se especifican; el modelo esta pensado para CPU con CTranslate2.
- Cabe en GPU consumer: si, por su tamano reducido, aunque no es el escenario documentado.
- Opciones de despliegue: CTranslate2 (libreria nativa del formato publicado); no se documentan conversiones a GGUF, Ollama, vLLM ni TGI.
- Latencia y throughput estimados: no disponibles; la evaluacion se realizo en CPU con beam 4, pero no se publican tiempos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `WindyTranslate/translate-windy-hplt-af-en` | no disponible | no disponible | spBLEU 52,39 / chrF 70,3 en FLORES-200 devtest | CC-BY-4.0 | Hugging Face, CTranslate2 INT8 |
| `HPLT/translate-af-en-v2.0-hplt_opus` (modelo base) | no disponible | no disponible | no disponible en la informacion proporcionada | CC-BY-4.0 (segun atribucion de la model card) | Hugging Face |
| Otras alternativas af-en | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks de los modelos comparables en la informacion proporcionada, por lo que no es posible establecer una comparacion cuantitativa.

## Limitaciones y advertencias

- Par de idiomas unico: solo traduce de afrikaans a ingles; no soporta la direccion inversa ni otros idiomas.
- Evaluacion limitada: los resultados se basan en 200 frases de FLORES-200 (noticias y prosa enciclopedica) y no se realizo evaluacion humana, por lo que el rendimiento en otros dominios (conversacional, tecnico, juridico) es incierto.
- Riesgo de alucinacion y errores de traduccion en entradas fuera de dominio, especialmente con el ajuste fino sobre solo 2.000 pares de frases.
- Sesgos conocidos: no se documentan analisis de sesgos en la informacion disponible.
- Restricciones de licencia: CC-BY-4.0 permite uso comercial con atribucion obligatoria al proyecto HPLT y a Windstorm Labs; es necesario conservar la atribucion.
- Caveat de produccion: el modelo es un artefacto derivado con ajuste fino muy corto (50 pasos, 2.000 pares); conviene validar su calidad en el dominio concreto de despliegue antes de sustituir un sistema de traduccion en produccion.
- El repositorio tiene 2 descargas y 0 likes en el momento de la consulta, lo que indica una adopcion muy baja y poca validacion por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/WindyTranslate/translate-windy-hplt-af-en
- Modelo base: https://huggingface.co/HPLT/translate-af-en-v2.0-hplt_opus
- Catalogo de modelos de Windstorm Labs: https://windytranslate.com/models/translate-windy-hplt-af-en
- Aplicacion web Windy Traveler: https://windytraveler.com

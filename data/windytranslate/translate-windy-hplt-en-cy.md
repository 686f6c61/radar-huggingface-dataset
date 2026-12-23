# WindyTranslate/translate-windy-hplt-en-cy

## Resumen

translate-windy-hplt-en-cy es un modelo de traduccion automatica neuronal bilingue para el par ingles-galés (en to cy), desarrollado por Windstorm Labs (bajo el sello WindyTranslate) a partir del modelo HPLT/translate-en-cy-v2.0-hplt_opus. Es un modelo de arquitectura Marian convertido al formato CTranslate2 y cuantizado a INT8, disenado especificamente para inferencia rapida en CPU. El modelo se publica como parte del catalogo abierto de Windstorm Labs y se distribuye con licencia CC-BY-4.0.

El modelo resuelve la necesidad de traduccion ingles-galés de baja latencia en entornos sin GPU, un caso de uso frecuente en aplicaciones web, procesamiento por lotes y despliegues en servidores modestos. Con un tamano de repositorio de 0,1 GB, el modelo es extremadamente ligero y puede ejecutarse en practicamente cualquier maquina. Su relevancia actual radica en que ofrece una alternativa cuantizada y lista para produccion de un modelo de traduccion ya establecido, con una evaluacion publicada en FLORES-200 (spBLEU 51,29, chrF 67,74).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Marian (transformer encoder-decoder para traduccion) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT8 |
| Idiomas soportados | Ingles (en) y galés (cy) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | CTranslate2 (model.bin) |

## Arquitectura y entrenamiento

El modelo se basa en la arquitectura Marian, un transformer encoder-decoder disenado especificamente para traduccion automatica neuronal. El modelo original fue publicado por el proyecto HPLT como HPLT/translate-en-cy-v2.0-hplt_opus. Windstorm Labs realizo un fine-tuning con LoRA (rank 8, alpha 16, learning rate 2,5e-06, 50 pasos, seed 42) sobre los modulos q_proj y v_proj, utilizando 2.000 pares de frases del dataset opus100_en-cy. Tras el merge de los pesos LoRA en los pesos base, se modificaron 36 tensores y se convirtio el modelo a CTranslate2 con cuantizacion INT8.

La provenance del artefacto esta verificada mediante hashes SHA-256 tanto del modelo base como del modelo cuantizado. No se dispone de informacion sobre el numero total de tokens de entrenamiento del modelo original ni sobre la composicion completa del dataset de preentrenamiento. Tampoco se indica si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Traduccion automatica bilingue del ingles al galés (en to cy).
- Inferencia optimizada para CPU mediante CTranslate2 con cuantizacion INT8.
- Decodificacion con beam search (la evaluacion publicada usa beam 4).
- Modelo de un solo par de idiomas: no soporta otros pares ni direccion inversa (cy to en) segun la informacion disponible.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni vision.
- No se documenta modo de pensamiento ni capacidades multimodales.

## Casos de uso

- Traduccion de contenido web en servidores sin GPU: el modelo puede integrarse en un backend de CTranslate2 para traducir articulos, paginas de producto o documentacion del ingles al galés con baja latencia y sin requerir aceleracion por hardware.
- Procesamiento por lotes de corpus: al ser un modelo de 0,1 GB en INT8, permite traducir grandes volumenes de texto en paralelo en una CPU multinucleo, adecuado para pipelines de localizacion.
- Traduccion en tiempo real en aplicaciones de mensajeria: su ligereza permite desplegarlo en contenedores pequenos con respuesta subsegundo por frase, integrandose en chats o formularios.
- Localizacion de interfaces de usuario: traduccion de cadenas cortas de software (menus, botones, mensajes de error) del ingles al galés en entornos de CI/CD, donde el modelo puede ejecutarse como un paso mas del pipeline.
- Traduccion de documentacion tecnica y administrativa: para organismos o empresas que necesiten versiones en galés de manuales o avisos, el modelo ofrece una base automatica que luego puede revisarse humanamente.
- Servicio de traduccion integrado en aplicaciones de viaje o turismo: el modelo puede alimentar funciones de traduccion bajo demanda en aplicaciones web o moviles que sirvan contenido en galés, aprovechando su despliegue sencillo con CTranslate2.

## Benchmarks y rendimiento

Evaluacion publicada en FLORES-200 devtest (200 frases, beam 4, CTranslate2 INT8 en CPU):

| Metrica | Valor |
|---|---|
| spBLEU | 51,29 |
| chrF | 67,74 |

No se han publicado resultados comparativos con otros modelos en la informacion disponible. No se realizo evaluacion humana.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en el modo documentado (inferencia en CPU con CTranslate2 INT8); el modelo ocupa aproximadamente 0,1 GB en disco.
- GPU recomendadas: no se especifican; el modelo esta optimizado para CPU. Podria ejecutarse en GPU mediante CTranslate2, pero no hay datos de rendimiento GPU publicados.
- Cabe en cualquier GPU consumer y en practicamente cualquier CPU moderna, dado su tamano reducido.
- Opciones de despliegue: CTranslate2 (libreria principal), con soporte potencial en servidores Python; no se documenta compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponibles. La evaluacion se realizo en CPU con beam 4, pero no se publicaron tiempos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| translate-windy-hplt-en-cy | no disponible | no disponible | spBLEU 51,29 / chrF 67,74 (FLORES-200) | CC-BY-4.0 | Hugging Face (CTranslate2 INT8) |
| HPLT/translate-en-cy-v2.0-hplt_opus | no disponible | no disponible | no disponible | CC-BY-4.0 | Hugging Face (modelo base) |
| Otros modelos en-cy de Marian/Helsinki | no disponible | no disponible | no disponible | variable | Hugging Face |

No se dispone de datos suficientes para una comparativa cuantitativa con alternativas concretas. El modelo base HPLT es la referencia directa, pero no se publican sus metricas en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo de un solo par de idiomas (en to cy); no soporta traduccion inversa ni otros idiomas.
- La evaluacion se limita a FLORES-200 (prosa periodistica y enciclopedica); el rendimiento en dominios especializados (tecnico, legal, coloquial) no esta verificado.
- No se realizo evaluacion humana, por lo que la calidad percibida en produccion puede diferir de las metricas automaticas.
- Riesgo de alucinacion y errores en frases ambiguas o con terminologia especializada, comun en modelos de traduccion neuronal.
- La licencia CC-BY-4.0 exige atribucion al proyecto HPLT y a Windstorm Labs; es compatible con uso comercial siempre que se mantenga la atribucion.
- El fine-tuning se realizo con solo 2.000 pares de frases, lo que limita la magnitud de la mejora respecto al modelo base.
- No se documentan sesgos especificos, pero al ser un modelo entrenado con datos de opus100 y HPLT, puede heredar sesgos de esas fuentes.
- La cuantizacion INT8 puede introducir una ligera perdida de calidad frente al modelo en precision completa; no se publica la comparativa de metricas antes y despues de la cuantizacion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/WindyTranslate/translate-windy-hplt-en-cy
- Modelo base: https://huggingface.co/HPLT/translate-en-cy-v2.0-hplt_opus
- Catalogo de modelos de Windstorm Labs: https://windytranslate.com/models/translate-windy-hplt-en-cy
- Aplicacion web Windy Traveler: https://windytraveler.com

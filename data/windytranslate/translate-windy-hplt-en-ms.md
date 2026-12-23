# WindyTranslate/translate-windy-hplt-en-ms

## Resumen

`translate-windy-hplt-en-ms` es un modelo de traduccion automatica neuronal bilingue ingles-malayo (en a ms) publicado por WindyTranslate (Windstorm Labs) dentro de su catalogo Windstorm. Deriva del modelo base `HPLT/translate-en-ms-v2.0-hplt_opus` del proyecto HPLT, una arquitectura Marian entrenada originalmente con datos OPUS, y se distribuye convertido a CTranslate2 en cuantizacion INT8, con un peso de repositorio de aproximadamente 0,1 GB.

El modelo resuelve un caso de uso muy concreto: traduccion de texto en un unico par de idiomas con un artefacto ligero, facil de desplegar en CPU y con licencia CC-BY-4.0 que permite uso comercial con atribucion. Sobre los pesos base se aplico un ajuste fino LoRA deliberadamente minimo (rank 8, alpha 16, 50 pasos, 2000 pares de frases de opus100_en-ms) fusionado en los pesos, con un delta maximo absoluto de 3,993e-05 en 36 tensores.

Su relevancia practica radica en la recuperacion del modelo: una conversion previa a formato transformers corrompio los pesos y el modelo se dio por inservible; se recupero el 26 de julio de 2026 convirtiendo el `.npz` original de Marian con el conversor oficial. El resultado reporta 26,38 spBLEU y 55,5 chrF en FLORES-200 devtest (200 frases, beam 4, INT8 en CPU), frente a 25,39 spBLEU del upstream previo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder tipo Marian (modelo base HPLT) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT8 (artefacto CTranslate2 publicado) |
| Idiomas soportados | Ingles (en) y malayo (ms), unico par en a ms |
| Licencia | CC-BY-4.0 |
| Formato de pesos | CTranslate2 (`model.bin`); el base original en Marian `.npz` + `.spm` + `.vocab` |
| Tamano del repositorio | ~0,1 GB |
| Libreria | ctranslate2 |
| Pipeline | translation |
| Modelo base | HPLT/translate-en-ms-v2.0-hplt_opus |
| SHA-256 `model.bin` (este modelo) | 12a0a88c880dfd7cf6b3c685740806106931678c687f53b0e4456305debe33bb |
| SHA-256 `model.bin` (base) | 7291b87573345a69c6168e447ea0dba3bba0bfeeb537ce506403120fd3abfb9e |

## Arquitectura y entrenamiento

El modelo es un transformer encoder-decoder de traduccion neuronal de la familia Marian, heredado del proyecto HPLT (`translate-en-ms-v2.0-hplt_opus`), entrenado sobre corpus OPUS. Windstorm Labs no entreno el modelo base: partio de los pesos nativos de Marian y aplico un ajuste fino LoRA minimo denominado "windy hallmark", fusionado posteriormente en los pesos base.

Los hiperparametros del ajuste son: rank 8, alpha 16, learning rate 2,5e-06, 50 pasos, modulos objetivo `q_proj` y `v_proj`, semilla 42 (reproducible) y 2000 pares de frases de `opus100_en-ms`. El ajuste modifico 36 tensores con un delta maximo absoluto de 3,993e-05, es decir, un cambio de pesos muy pequeno respecto al modelo original. La conversion a CTranslate2 se realizo con el conversor oficial de Marian a partir del `.npz` original, y la verificacion de integridad (SHA-256) se hizo sobre el artefacto cuantizado descargable, no solo sobre los pesos internos. No se dispone de informacion sobre el numero de tokens de entrenamiento del modelo base ni sobre el uso de RLHF o DPO.

## Capacidades

- Traduccion automatica de texto en un unico par de idiomas: ingles a malayo.
- Generacion de traducciones con decodificacion por haz (la evaluacion publicada usa beam 4).
- Inferencia optimizada en CPU mediante CTranslate2 con cuantizacion INT8.
- Ejecucion sobre el artefacto cuantizado verificado por hash, reproducible respecto al base.
- No dispone de tool calling, function calling, modo de razonamiento, capacidades de agentes, vision, audio ni etiquetas think.
- No hay informacion sobre capacidad multilingue adicional fuera del par en-ms.

## Casos de uso

- Traduccion de documentacion tecnica de ingles a malayo: el modelo recibe texto plano en ingles y devuelve malayo con beam 4, adecuado para localizar manuales y guias en un pipeline por lotes ejecutado en CPU.
- Localizacion de sitios web y contenidos editoriales: integrable como microservicio de traduccion con CTranslate2, dado su tamano de ~0,1 GB y su cuantizacion INT8, que permiten desplegarlo en contenedores pequenos.
- Traduccion de titulares y textos de actualidad: el modelo fue evaluado en FLORES-200, que es prosa periodistica y enciclopedica, por lo que es el registro donde su rendimiento esta medido (26,38 spBLEU, 55,5 chrF).
- Procesamiento por lotes de corpus en-ms para investigacion: util como linea base reproducible (semilla 42, hashes publicados) en experimentos de traduccion automatica de bajo coste.
- Traduccion en el navegador o en aplicaciones de viaje: el autor ofrece el producto Windy Traveler para traducir sin codigo, escenario donde un modelo bilingue ligero en CPU es suficiente.
- Integracion en herramientas de escritorio o moviles con recursos limitados: al no requerir GPU y pesar ~0,1 GB, puede embeberse en aplicaciones locales que necesiten traducir ingles a malayo sin conexion.
- Filtrado o preprocesado de datos: traduccion rapida de grandes volumenes de texto en-ms en pipelines de datos donde no se requiere calidad humana.

## Benchmarks y rendimiento

Evaluacion publicada en FLORES-200 devtest, 200 frases, beam 4, CTranslate2 INT8 sobre CPU. Metricas: spBLEU (tokenizador `flores200`) y chrF (`word_order=0`).

| Modelo | spBLEU | chrF |
|---|---:|---:|
| translate-windy-hplt-en-ms | 26,38 | 55,5 |
| Upstream, pre-fog (HPLT base) | 25,39 | no disponible |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no aplica para el artefacto publicado, que esta pensado para CPU en INT8; el repositorio ocupa ~0,1 GB, por lo que la huella en memoria es del orden de cientos de MB.
- GPU recomendadas: no disponibles; el modelo no requiere GPU y la evaluacion se realizo en CPU.
- Cabe en cualquier GPU consumer (y en CPU) dado su tamano de ~0,1 GB, aunque no se especifican modelos concretos.
- Opciones de despliegue: CTranslate2 (libreria nativa del artefacto), con posibilidad de envoltorios sobre CTranslate2; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles; solo se indica que la evaluacion uso beam 4 en CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| translate-windy-hplt-en-ms | no disponible | no disponible | 26,38 spBLEU / 55,5 chrF (FLORES-200 devtest) | CC-BY-4.0 | Hugging Face, CTranslate2 INT8 |
| HPLT/translate-en-ms-v2.0-hplt_opus (base) | no disponible | no disponible | 25,39 spBLEU (pre-fog) | CC-BY-4.0 | Hugging Face, Marian `.npz` nativo, marcado `inference: false` |
| Otros modelos en-ms | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Un solo par de idiomas (en a ms); no traduce otras direcciones ni otros idiomas.
- FLORES-200 es prosa periodistica y enciclopedica; el rendimiento en registro conversacional no esta medido.
- No se realizo evaluacion humana.
- Riesgo de alucinacion y sesgos: no documentados en la informacion disponible, pero inherentes a un modelo de traduccion neuronal entrenado con OPUS.
- Licencia CC-BY-4.0: permite uso comercial y modificacion, pero exige atribucion al proyecto HPLT y a Windstorm Labs; el aviso de atribucion se incluye en la model card.
- El modelo base fue marcado `inference: false` por HPLT y una conversion previa a transformers corrompio los pesos; conviene usar el artefacto CTranslate2 publicado y verificar el SHA-256 de `model.bin`.
- El ajuste LoRA es minimo (delta maximo 3,993e-05), por lo que las mejoras respecto al base son marginales y no debe esperarse un cambio de comportamiento sustancial.
- No hay informacion sobre longitud maxima de secuencia, por lo que textos muy largos pueden requerir segmentacion previa.

## Enlaces

- Hugging Face: https://huggingface.co/WindyTranslate/translate-windy-hplt-en-ms
- Modelo base: https://huggingface.co/HPLT/translate-en-ms-v2.0-hplt_opus
- Ficha y puntuaciones del catalogo: https://windytranslate.com/models/translate-windy-hplt-en-ms
- Producto de traduccion sin codigo: https://windytraveler.com

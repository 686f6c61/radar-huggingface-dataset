# WindyTranslate/translate-windy-hplt-en-ur

## Resumen

translate-windy-hplt-en-ur es un modelo de traduccion automatica neuronal bilingue ingles-urdu publicado por WindyTranslate (Windstorm Labs) dentro de su catalogo abierto de modelos. Se trata de una conversion a formato CTranslate2 con cuantizacion INT8 de un modelo Marian del proyecto HPLT (`HPLT/translate-en-ur-v2.0-hplt_opus`), sobre el que se ha aplicado un ajuste fino LoRA minimo denominado "windy hallmark". El resultado es un artefacto de unos 0,1 GB, pensado para inferencia en CPU y entornos con recursos limitados.

Su relevancia radica en dos factores: por un lado, recupera un modelo que habia sido descartado tras una conversion defectuosa a formato transformers que corrompio los pesos; la conversion correcta desde los `.npz` originales con el conversor oficial de Marian restauro el comportamiento de traduccion. Por otro lado, ofrece una alternativa ligera y de licencia permisiva (CC-BY-4.0, con atribucion) para traduccion ingles-urdu en produccion, con metricas publicadas sobre FLORES-200 (spBLEU 28,3 y chrF 48,43).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder Marian (modelo de traduccion) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT8 (CTranslate2) |
| Idiomas soportados | ingles (en) y urdu (ur), unico par bilingue |
| Licencia | CC-BY-4.0 |
| Formato de pesos | CTranslate2 (`model.bin`), derivado de Marian `.npz` |

## Arquitectura y entrenamiento

El modelo base es un Marian de traduccion neuronal del proyecto HPLT, entrenado originalmente con datos Opus y distribuido en formato nativo Marian (`.npz`, `.spm` y `.vocab`). Sobre ese modelo se aplico un ajuste fino LoRA deliberadamente minimo: rango 8, alpha 16, tasa de aprendizaje 2,5e-06, 50 pasos, modulos objetivo `q_proj` y `v_proj`, semilla 42 (reproducible) y 2000 pares de frases de `opus100_en-ur`. El ajuste modifico 36 tensores con un delta absoluto maximo de peso de 4,035e-05, por lo que el efecto sobre los pesos es muy pequeno y el modelo resultante es practicamente equivalente al base.

La innovacion tecnica relevante no esta en el entrenamiento sino en el proceso de recuperacion y empaquetado: la conversion a CTranslate2 INT8 se verifico sobre el artefacto cuantizado descargable, con hashes SHA-256 publicados tanto para el `model.bin` base (`0d5b32e8...`) como para el resultante (`903ddfe3...`). No se dispone de informacion sobre el numero de tokens de entrenamiento del modelo base, la composicion completa del dataset ni el uso de RLHF o DPO.

## Capacidades

- Traduccion automatica bilingue en la direccion ingles a urdu (en to ur), unico par soportado.
- Generacion de texto traducido con decodificacion por haz (beam search); la evaluacion publicada usa beam 4.
- Inferencia eficiente en CPU gracias a la cuantizacion INT8 en CTranslate2.
- No dispone de soporte de tool calling ni function calling.
- No dispone de capacidades de agente ni de razonamiento multi-paso.
- No dispone de modo de razonamiento (etiquetas think) ni de capacidades de vision o audio.
- Capacidad multilingue limitada al par ingles-urdu; no se documentan otros idiomas.

## Casos de uso

- Traduccion de documentacion tecnica al urdu: el modelo puede integrarse en un pipeline de localizacion que reciba texto en ingles y genere urdu con decodificacion por haz, adecuado por su tamano reducido (0,1 GB) y su ejecucion en CPU.
- Traduccion de noticias y contenido enciclopedico: la evaluacion en FLORES-200 (noticias y prosa enciclopedica) indica que el modelo esta calibrado para este registro, por lo que es adecuado para portales de noticias o wikis que necesiten version en urdu.
- Servicio de traduccion en entornos sin GPU: al estar cuantizado en INT8 y en formato CTranslate2, puede desplegarse en servidores CPU o contenedores ligeros para APIs de traduccion de bajo coste.
- Traduccion por lotes en pipelines de datos: el modelo puede procesar grandes volumenes de frases en ingles a urdu en tareas de preprocesado o aumento de datos, con throughput razonable en CPU.
- Integracion en aplicaciones web de traduccion: el modelo puede servirse detras de una API REST que traduzca consultas de usuarios, dado su reducido tamano y su licencia permisiva para uso comercial con atribucion.
- Traduccion de soporte al cliente en ingles a urdu: para mensajes cortos y de registro formal, el modelo puede emplearse como primer paso de traduccion en sistemas de atencion al cliente, aunque el registro conversacional no esta evaluado.
- Prototipado e investigacion en traduccion automatica: util como punto de partida reproducible (semilla 42, hashes publicados) para experimentos de ajuste fino o comparacion de metricas en el par ingles-urdu.

## Benchmarks y rendimiento

Evaluacion publicada en FLORES-200 devtest, 200 frases, beam 4, CTranslate2 INT8 en CPU. Metricas: spBLEU (tokenizador `flores200`) y chrF (`word_order=0`).

| Modelo | spBLEU | chrF |
|---|---:|---:|
| translate-windy-hplt-en-ur | 28,3 | 48,43 |
| upstream, pre-fog | 26,44 | no disponible |

No se han publicado resultados adicionales de benchmarks (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en CPU; el artefacto ocupa aproximadamente 0,1 GB en disco en formato CTranslate2 INT8.
- GPU recomendadas: no se especifican; el modelo esta pensado para inferencia en CPU y puede ejecutarse en cualquier GPU con CTranslate2.
- Cabe en GPU consumer: si, dado su tamano reducido (0,1 GB), cabe en cualquier GPU consumer, aunque su uso principal es CPU.
- Opciones de despliegue: CTranslate2 (libreria nativa del modelo), con posibilidad de integracion en servidores de traduccion basados en CTranslate2; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles; la evaluacion se realizo en CPU con beam 4 sobre 200 frases, pero no se publican tiempos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| translate-windy-hplt-en-ur | no disponible | no disponible | spBLEU 28,3 / chrF 48,43 (FLORES-200) | CC-BY-4.0 | Hugging Face, CTranslate2 INT8 |
| HPLT/translate-en-ur-v2.0-hplt_opus (base) | no disponible | no disponible | spBLEU 26,44 (pre-fog) | CC-BY-4.0 | Hugging Face, formato Marian nativo |
| Otros modelos de traduccion en-ur | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Unico par de idiomas: solo traduce de ingles a urdu; no soporta la direccion inversa ni otros idiomas.
- Evaluacion limitada: FLORES-200 es prosa periodistica y enciclopedica, por lo que dice poco sobre registros conversacionales o informales.
- Sin evaluacion humana: no se realizo evaluacion humana de la calidad de las traducciones.
- Riesgo de alucinacion y errores de traduccion: como todo modelo neuronal de traduccion, puede producir traducciones fluidas pero incorrectas en terminos de contenido, especialmente en textos especializados.
- Sesgos conocidos: no se documentan sesgos especificos en la informacion disponible.
- Restricciones de licencia: CC-BY-4.0 permite uso comercial y modificacion, pero exige atribucion; el aviso de atribucion debe conservarse.
- Caveat de conversiones previas: una conversion anterior a formato transformers corrompio los pesos; debe utilizarse el artefacto CTranslate2 verificado con el hash SHA-256 publicado.
- Ajuste fino minimo: el delta maximo de pesos es de 4,035e-05, por lo que el modelo es practicamente identico al base de HPLT; no debe esperarse una mejora sustancial respecto al original.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/WindyTranslate/translate-windy-hplt-en-ur
- Modelo base: https://huggingface.co/HPLT/translate-en-ur-v2.0-hplt_opus
- Catalogo de modelos de Windstorm Labs: https://windytranslate.com/models/translate-windy-hplt-en-ur
- Aplicacion web Windy Traveler: https://windytraveler.com

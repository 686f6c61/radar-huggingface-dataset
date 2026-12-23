# WindyTranslate/translate-windy-hplt-en-kn

## Resumen

`translate-windy-hplt-en-kn` es un modelo de traduccion automatica neuronal bilingue ingles-kannada (en a kn) desarrollado por WindyTranslate (Windstorm Labs) como parte de su catalogo abierto de modelos. Se trata de una conversion a formato CTranslate2 con cuantizacion INT8 del modelo base `HPLT/translate-en-kn-v2.0-hplt_opus`, entrenado originalmente por el proyecto HPLT con arquitectura Marian y publicado bajo licencia CC-BY-4.0. El modelo ocupa apenas 0,1 GB en el repositorio, lo que lo hace apto para despliegues ligeros en CPU.

Sobre el modelo base se aplico un ajuste fino LoRA deliberadamente minimo (rango 8, alpha 16, 50 pasos, modulos `q_proj` y `v_proj`, semilla 42) entrenado con 2000 pares de frases del corpus `Helsinki-NLP/opus-100` en-kn. El delta maximo de pesos fue de 4,643e-05, por lo que el efecto practico del ajuste es marginal y el modelo es esencialmente el HPLT original en formato CTranslate2.

Su relevancia radica en dos aspectos: por un lado, ofrece una via de inferencia funcional para un modelo que HPLT publica en formato Marian nativo marcado como `inference: false` (una conversion previa a transformers corrompio los pesos, y este repositorio documenta la recuperacion desde el `.npz` original); por otro, su licencia CC-BY-4.0 permite uso comercial y modificacion con atribucion, algo relevante para pipelines de traduccion en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Marian (transformer encoder-decoder para traduccion neuronal) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT8 (CTranslate2) |
| Idiomas soportados | ingles (en) y kannada (kn), unico par bilingue |
| Licencia | CC-BY-4.0 |
| Formato de pesos | CTranslate2 (`model.bin`), 0,1 GB |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Marian, un transformer encoder-decoder disenado especificamente para traduccion automatica neuronal, heredado del proyecto HPLT. El modelo base `HPLT/translate-en-kn-v2.0-hplt_opus` fue entrenado por el proyecto HPLT; no se dispone en la informacion proporcionada de detalles sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

El ajuste realizado por WindyTranslate consiste en un LoRA minimo fusionado en los pesos base: rango 8, alpha 16, tasa de aprendizaje 2,5e-06, 50 pasos, modulos objetivo `q_proj` y `v_proj`, semilla 42 (reproducible), entrenado con 2000 pares de frases de `Helsinki-NLP/opus-100` en-kn. Se modificaron 36 tensores con un delta absoluto maximo de 4,643e-05. La conversion a CTranslate2 se realizo desde el `.npz` original con el conversor oficial de Marian, tras detectar que una conversion previa a formato transformers habia corrompido los pesos. El repositorio incluye hashes SHA-256 del `model.bin` base y del artefacto final para verificar la procedencia.

## Capacidades

- Traduccion automatica bilingue de ingles a kannada (en a kn), unico par soportado.
- Inferencia optimizada con CTranslate2 en cuantizacion INT8, orientada a CPU.
- Decodificacion con beam search (la evaluacion publicada usa beam 4).
- No dispone de soporte de tool calling ni function calling.
- No dispone de capacidades de agentes ni razonamiento multi-paso.
- No dispone de capacidades multimodales (vision, audio) ni modo de razonamiento extendido.
- Capacidad multilingue limitada al par en-kn; no se documentan otros idiomas.

## Casos de uso

- Traduccion de documentacion tecnica al kannada: el modelo puede traducir guias y manuales en ingles a kannada en pipelines por lotes usando CTranslate2 en CPU, con un coste de infraestructura minimo gracias a su tamano de 0,1 GB.
- Localizacion de contenido web: integrado en un servicio de traduccion que procese articulos o paginas en ingles hacia kannada, aprovechando la licencia CC-BY-4.0 para uso comercial con atribucion.
- Traduccion de noticias y prosa enciclopedica: es el dominio evaluado (FLORES-200), por lo que encaja en la traduccion de textos informativos y enciclopedicos con calidad medida de spBLEU 34,68.
- Servicio de traduccion en el navegador: el autor menciona Windy Traveler como aplicacion web gratuita que usa estos modelos, escenario valido para integrar el modelo en un backend ligero.
- Procesamiento de datos multilingues para investigacion: util para generar corpus paralelos en-kn o para estudios comparativos de traduccion neuronal de bajo coste.
- Despliegue en entornos con recursos limitados: al ejecutarse en CPU con INT8 y ocupar 0,1 GB, es adecuado para dispositivos edge o servidores sin GPU donde no sea viable un modelo mayor.

## Benchmarks y rendimiento

Evaluacion publicada en FLORES-200 devtest (200 frases, beam 4, CTranslate2 INT8 en CPU), con metricas spBLEU (tokenizador `flores200`) y chrF (`word_order=0`):

| Modelo | spBLEU | chrF |
|---|---:|---:|
| este modelo | 34,68 | 55,45 |
| upstream, pre-fog | 32,13 | no disponible |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, ya que el modelo es exclusivamente de traduccion.

## Requisitos de hardware

- VRAM estimada para inferencia: no requiere GPU; el artefacto INT8 ocupa 0,1 GB en disco y puede ejecutarse en CPU con un consumo de memoria del orden de cientos de MB.
- GPU recomendadas: no aplica; cualquier GPU con soporte CTranslate2 puede acelerar la inferencia, pero el modelo esta optimizado para CPU.
- Cabe en cualquier GPU consumer (y en CPU sin GPU) dado su tamano minimo.
- Opciones de despliegue: CTranslate2 (libreria nativa del modelo); no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo de lenguaje generativo sino un modelo de traduccion Marian.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| translate-windy-hplt-en-kn | no disponible | no disponible | spBLEU 34,68 / chrF 55,45 (FLORES-200) | CC-BY-4.0 | Hugging Face, CTranslate2 INT8 |
| HPLT/translate-en-kn-v2.0-hplt_opus | no disponible | no disponible | spBLEU 32,13 (upstream pre-fog) | CC-BY-4.0 | Hugging Face, Marian nativo (`.npz` + `.spm` + `.vocab`), marcado `inference: false` |
| Otros modelos en-kn de Marian/Helsinki-NLP | no disponible | no disponible | no disponible | no disponible | no disponible |

La unica alternativa directamente comparable documentada es el modelo base de HPLT, del que este deriva. No se dispone de datos de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Unico par de idiomas: solo traduce de ingles a kannada (en a kn); no soporta la direccion inversa ni otros idiomas.
- La evaluacion se realizo sobre FLORES-200, que es prosa periodistica y enciclopedica; no dice nada sobre registros conversacionales o coloquiales.
- No se realizo evaluacion humana, por lo que la calidad percibida en produccion puede diferir de las metricas automaticas.
- Riesgo de alucinacion y errores de traduccion inherente a los modelos Marian, especialmente en dominios no cubiertos por el entrenamiento.
- El ajuste LoRA aplicado es minimo (delta maximo 4,643e-05), por lo que las mejoras frente al modelo base son marginales y no debe esperarse un cambio cualitativo de comportamiento.
- La licencia CC-BY-4.0 permite uso comercial y modificacion, pero exige atribucion; el repositorio incluye el aviso de atribucion necesario.
- Windstorm Labs no entreno el modelo base; cualquier garantia de calidad recae sobre el proyecto HPLT.
- El modelo no es generativo en sentido amplio: no sirve para tareas de chat, razonamiento, codigo ni agentes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/WindyTranslate/translate-windy-hplt-en-kn
- Modelo base HPLT: https://huggingface.co/HPLT/translate-en-kn-v2.0-hplt_opus
- Catalogo de modelos de WindyTranslate: https://windytranslate.com/models/translate-windy-hplt-en-kn
- Aplicacion web Windy Traveler: https://windytraveler.com
- Corpus de entrenamiento del ajuste: https://huggingface.co/datasets/Helsinki-NLP/opus-100

# WindyTranslate/translate-windy-hplt-en-sk

## Resumen

translate-windy-hplt-en-sk es un modelo de traduccion automatica neuronal bilingue ingles-eslovaco publicado por WindyTranslate (Windstorm Labs) dentro de su catalogo abierto de modelos. Se trata de una conversion a CTranslate2 en formato INT8 del modelo Marian HPLT/translate-en-sk-v2.0-hplt_opus, al que se le aplico un ajuste fino LoRA minimo ("windy hallmark") fusionado sobre los pesos base. El modelo resuelve la tarea concreta de traducir texto de ingles a eslovaco con un artefacto ligero (0,1 GB) listo para inferencia en CPU.

Su relevancia practica radica en dos factores. Primero, el modelo base de HPLT se distribuia en formato Marian nativo (.npz, .spm, .vocab) y marcado como no apto para inferencia directa; una conversion previa a transformers corrompio los pesos, y el autor documenta la recuperacion realizada el 26 de julio de 2026 convirtiendo el .npz original con el conversor oficial de Marian. Segundo, el artefacto final esta cuantizado a INT8 y verificado mediante hash SHA-256 sobre el binario descargado, lo que facilita su despliegue reproducible en entornos sin GPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer seq2seq Marian (encoder-decoder) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT8 (CTranslate2) |
| Idiomas soportados | en (origen), sk (destino) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | CTranslate2 (model.bin) |

## Arquitectura y entrenamiento

El modelo es un Marian de tipo transformer encoder-decoder, la familia de modelos de traduccion neuronal desarrollada por la Universidad de Helsinki y usada habitualmente en el ecosistema HPLT. El modelo base HPLT/translate-en-sk-v2.0-hplt_opus fue entrenado por el proyecto HPLT; Windstorm Labs no entreno el modelo base y solo realizo la conversion y un ajuste fino posterior.

El ajuste fino ("windy hallmark") es un LoRA deliberadamente minimo fusionado sobre los pesos base: rango 8, alpha 16, tasa de aprendizaje 2.5e-06, 50 pasos, modulos objetivo q_proj y v_proj, semilla 42 (reproducible) y 2000 pares de frases de opus100_en-sk. El ajuste modifico 36 tensores con un delta absoluto maximo de peso de 5.573e-05, es decir, un cambio practicamente imperceptible en los pesos. La procedencia se documenta con hashes SHA-256 tanto del model.bin base como del artefacto final, verificados sobre el binario cuantizado que se descarga. El modelo se convirtio desde el .npz original con el conversor oficial de Marian tras un intento previo fallido de conversion a transformers que corrompio los pesos.

## Capacidades

- Traduccion automatica bilingue de ingles a eslovaco.
- Inferencia en CPU gracias a la cuantizacion INT8 de CTranslate2.
- Decodificacion con busqueda por haz (beam search); la evaluacion publicada usa beam 4.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No es multilingue: una unica direccion de traduccion (en a sk).
- No dispone de modo de razonamiento, vision ni audio.
- Tamano de artefacto muy reducido (0,1 GB), adecuado para despliegues con recursos limitados.

## Casos de uso

- Traduccion de documentacion tecnica: el modelo puede traducir manuales, guias y fichas de producto del ingles al eslovaco en un pipeline por lotes, ejecutandose en CPU sin necesidad de GPU.
- Localizacion de sitios web y aplicaciones: integrado como servicio de traduccion detras de una API, permite generar versiones en eslovaco de contenido editorial o de interfaz con un coste de infraestructura minimo.
- Traduccion de articulos periodisticos y enciclopedicos: el modelo se evaluo en FLORES-200, un dominio de prosa periodistica y enciclopedica, por lo que es adecuado para este tipo de contenido.
- Servicio de traduccion en navegador: el autor menciona Windy Traveler como interfaz web gratuita que usa sus modelos, lo que ilustra un caso de uso de traduccion interactiva para usuarios finales.
- Procesamiento de catalogos y fichas de producto en comercio electronico: traduccion masiva de descripciones de productos del ingles al eslovaco con un artefacto de 0,1 GB desplegable en contenedores ligeros.
- Traduccion de subtitulos o transcripciones: al ser un modelo seq2seq de frases, puede traducir segmentos cortos de subtitulos en un pipeline automatizado, aunque sin garantias de registro conversacional.
- Evaluacion comparativa de traduccion: util como referencia ligera en experimentos academicos sobre calidad de traduccion en el par en-sk gracias a sus metricas publicadas en FLORES-200.

## Benchmarks y rendimiento

Evaluacion publicada en FLORES-200 devtest, 200 frases, beam 4, CTranslate2 INT8 en CPU. Metricas: spBLEU (tokenizador flores200) y chrF (word_order=0).

| Modelo | spBLEU | chrF |
|---|---:|---:|
| this model (translate-windy-hplt-en-sk) | 34.29 | 55.4 |
| upstream, pre-fog (HPLT base) | 33.42 | no disponible |

## Requisitos de hardware

- VRAM estimada: no aplica; el modelo esta pensado para inferencia en CPU con CTranslate2 INT8. El tamano del repositorio es de 0,1 GB.
- GPU recomendadas: no disponibles; el autor evalua en CPU. Al ser un modelo Marian pequeno, cualquier GPU consumer podria ejecutarlo con CTranslate2, pero no se publican datos al respecto.
- Cabe en cualquier GPU consumer y en CPU sin requisitos especiales de memoria.
- Opciones de despliegue: CTranslate2 (libreria nativa del artefacto), con bindings para Python y servidores de inferencia compatibles con CTranslate2.
- Latencia y throughput estimados: no disponibles. La evaluacion usa 200 frases con beam 4 en CPU, pero no se publican tiempos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| translate-windy-hplt-en-sk | no disponible | no disponible | spBLEU 34.29, chrF 55.4 (FLORES-200 devtest, INT8) | CC-BY-4.0 | Hugging Face, CTranslate2 |
| HPLT/translate-en-sk-v2.0-hplt_opus (base) | no disponible | no disponible | spBLEU 33.42 (pre-fog) | CC-BY-4.0 | Hugging Face, formato Marian .npz |
| Otros modelos en-sk de Marian/Helsinki-NLP | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes en la informacion proporcionada para comparar con alternativas concretas mas alla del modelo base del que deriva.

## Limitaciones y advertencias

- Un solo par de idiomas: unicamente ingles a eslovaco.
- FLORES-200 es prosa periodistica y enciclopedica; el modelo no ofrece garantias sobre registro conversacional o lenguaje coloquial.
- No se realizo evaluacion humana; todas las metricas son automaticas.
- Riesgo de alucinacion y errores de traduccion inherente a los modelos Marian pequenos, especialmente en frases largas o dominio especializado.
- Sesgos conocidos: no disponibles; dependen de los datos de entrenamiento del modelo base HPLT, no documentados en la informacion proporcionada.
- La licencia CC-BY-4.0 permite uso comercial y modificacion, pero exige atribucion; el aviso del autor sirve como atribucion.
- El ajuste fino LoRA modifica 36 tensores con un delta maximo de 5.573e-05, por lo que las diferencias de calidad frente al modelo base son marginales.
- El modelo base HPLT no fue entrenado por Windstorm Labs; cualquier problema de calidad del entrenamiento original es ajeno al publicador del artefacto.
- La longitud de contexto no esta documentada; los modelos Marian suelen limitarse a segmentos de frase, lo que desaconseja su uso con entradas muy largas sin segmentacion previa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/WindyTranslate/translate-windy-hplt-en-sk
- Modelo base: https://huggingface.co/HPLT/translate-en-sk-v2.0-hplt_opus
- Catalogo y puntuaciones: https://windytranslate.com/models/translate-windy-hplt-en-sk
- Interfaz web Windy Traveler: https://windytraveler.com

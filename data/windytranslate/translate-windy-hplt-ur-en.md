# WindyTranslate/translate-windy-hplt-ur-en

## Resumen

`translate-windy-hplt-ur-en` es un modelo de traducción automática bilingüe urdú-inglés (ur→en) publicado por Windstorm Labs bajo el identificador `WindyTranslate`. Deriva del modelo de la familia Marian `HPLT/translate-ur-en-v2.0-hplt_opus` del proyecto HPLT, sobre el que se aplicó un ajuste fino con LoRA y posteriormente una cuantización a INT8 en formato CTranslate2 para inferencia rápida en CPU.

El modelo está pensado para un único par de idiomas y una única dirección (urdú a inglés), por lo que no es un modelo generativo de propósito general sino un traductor especializado. Su interés práctico reside en que el artefacto cuantizado ocupa aproximadamente 0,1 GB en el repositorio, lo que permite desplegarlo en máquinas sin GPU y con requisitos de memoria muy reducidos.

La ficha se basa en la información publicada en la model card y en los metadatos de Hugging Face. No hay información disponible sobre el número de parámetros, la longitud máxima de contexto ni los idiomas adicionales soportados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Marian (transformer encoder-decoder), convertido a CTranslate2 |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT8 (CTranslate2) |
| Idiomas soportados | urdu (ur) como origen, ingles (en) como destino |
| Licencia | CC-BY-4.0 |
| Formato de pesos | CTranslate2 (`model.bin`), con ficheros auxiliares del formato |

## Arquitectura y entrenamiento

El modelo base es un Marian, es decir, un transformer encoder-decoder de traducción neuronal desarrollado en el ecosistema HPLT y entrenado sobre corpus paralelos. Windstorm Labs partió de la release `HPLT/translate-ur-en-v2.0-hplt_opus`, la convirtió al formato CTranslate2, aplicó un ajuste fino con LoRA y fusionó los adaptadores en los pesos base antes de cuantizar a INT8.

Los hiperparámetros del ajuste fino publicados son: rango 8 y alpha 16, tasa de aprendizaje 2,5e-06, 50 pasos, módulos objetivo `q_proj` y `v_proj`, semilla 42. Los datos de entrenamiento fueron `opus100_ur-en` con 2.000 pares de frases, y se modificaron 36 tensores. La model card incluye hashes SHA-256 del `model.bin` base y del artefacto final para verificar la procedencia. No se documenta el número de tokens de entrenamiento del modelo original ni la composición completa del dataset de HPLT.

## Capacidades

- Traducción de texto de urdú a inglés, en una única dirección.
- Inferencia en CPU gracias a la cuantización INT8 en CTranslate2.
- Procesamiento por lotes mediante la API de CTranslate2 (traducción con beam search; la evaluación usó beam 4).
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni uso como agente.
- No dispone de modo de razonamiento ni etiquetas think.
- No tiene capacidades de visión, audio ni generación de código.
- No hay información sobre capacidades multilingües más allá del par ur→en.

## Casos de uso

- Traducción de contenido noticioso y enciclopédico de urdú a inglés: el modelo se evaluó sobre FLORES-200 devtest, un conjunto de prosa periodística y enciclopédica, por lo que es adecuado para este dominio concreto.
- Localización de documentación y textos institucionales: al ser un modelo pequeño y cuantizado, puede ejecutarse en servidores de bajo coste para traducir lotes de documentos en pipelines offline.
- Preprocesamiento para búsqueda y análisis: traducción de consultas o titulares en urdú a inglés antes de indexarlos en un motor de búsqueda o de aplicarles modelos de análisis entrenados solo en inglés.
- Moderación de contenido en plataformas con usuarios urduhablantes: traducción previa de comentarios a inglés para pasarlos por clasificadores de toxicidad disponibles en inglés.
- Traducción en entornos sin GPU: el formato CTranslate2 INT8 permite desplegar el modelo en contenedores CPU-only, con un artefacto de unos 0,1 GB, adecuado para dispositivos de borde o servidores modestos.
- Generación de subtítulos o traducción de titulares en tiempo casi real: el tamaño reducido del modelo y la inferencia en CPU facilitan latencias bajas en cargas por lotes pequeños.
- Integración en aplicaciones web de traducción: la model card menciona Windy Traveler como interfaz sin código, lo que indica que el modelo puede servir de backend para traducción interactiva.

## Benchmarks y rendimiento

Evaluación publicada en la model card sobre FLORES-200 devtest, 200 frases, beam 4, CTranslate2 INT8 en CPU:

| Metrica | Valor |
|---|---:|
| spBLEU | 31,16 |
| chrF | 55,97 |

No se han publicado resultados de benchmarks adicionales ni comparaciones con otros modelos en la información disponible. No se realizó evaluación humana.

## Requisitos de hardware

- VRAM estimada: no aplica para inferencia en CPU; el artefacto ocupa aproximadamente 0,1 GB en disco, por lo que la memoria RAM necesaria es del orden de unos cientos de MB.
- GPU recomendadas: no se especifican; el modelo está optimizado para CPU mediante CTranslate2 INT8.
- Cabe en cualquier GPU consumer, aunque su uso previsto es CPU.
- Opciones de despliegue: CTranslate2 (librería nativa, Python o C++). No hay información sobre soporte en vLLM, llama.cpp, Ollama o TGI, que no son formatos compatibles con este artefacto.
- Latencia y throughput: no disponibles. La evaluación se realizó con beam 4 en CPU, pero no se publican tiempos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| translate-windy-hplt-ur-en | no disponible | no disponible | spBLEU 31,16 / chrF 55,97 en FLORES-200 | CC-BY-4.0 | Hugging Face, CTranslate2 INT8 |
| HPLT/translate-ur-en-v2.0-hplt_opus | no disponible | no disponible | no disponible en esta ficha | CC-BY-4.0 (según atribución) | Hugging Face, Marian |
| Otros traductores ur→en de Marian/NLLB | no disponible | no disponible | no disponible | variable | no disponible |

No se dispone de datos suficientes en la información proporcionada para establecer una comparativa cuantitativa con alternativas concretas.

## Limitaciones y advertencias

- Modelo de un solo par de idiomas y una sola dirección: no traduce en→ur ni otros pares.
- El ajuste fino se realizó con solo 2.000 pares de frases y 50 pasos, por lo que la mejora sobre el modelo base puede ser limitada y específica del dominio de `opus100_ur-en`.
- La evaluación se hizo sobre 200 frases de FLORES-200 (prosa periodística y enciclopédica); el rendimiento en dominios como conversación informal, texto técnico o redes sociales no está medido.
- No se realizó evaluación humana, por lo que no hay valoración de fluidez o adecuación más allá de métricas automáticas.
- Riesgo de alucinación y errores de traducción propio de los modelos Marian pequeños, especialmente en frases largas o con terminología especializada.
- La licencia CC-BY-4.0 exige atribución al proyecto HPLT y a Windstorm Labs; es compatible con uso comercial siempre que se mantenga la atribución.
- No hay información sobre sesgos demográficos o culturales del modelo.
- Al ser un artefacto CTranslate2, no es directamente cargable con `transformers`; requiere la librería CTranslate2.

## Enlaces

- Hugging Face: https://huggingface.co/WindyTranslate/translate-windy-hplt-ur-en
- Modelo base: https://huggingface.co/HPLT/translate-ur-en-v2.0-hplt_opus
- Ficha del catálogo de Windstorm Labs: https://windytranslate.com/models/translate-windy-hplt-ur-en
- Aplicación Windy Traveler: https://windytraveler.com

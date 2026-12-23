# WindyTranslate/translate-war-fr

## Resumen
`translate-war-fr` es un modelo de traducción automática neuronal para el par de idiomas waray (war) a francés (fr), publicado por Windstorm Labs bajo el identificador `WindyTranslate/translate-war-fr`. Se trata de un fine-tune derivado del modelo base `Helsinki-NLP/opus-mt-war-fr` de la familia OPUS-MT, basado en la arquitectura Marian (transformer encoder-decoder seq2seq), al que se le aplicó un ajuste LoRA fusionado en los pesos originales mediante el método interno `windy-hallmark`.

El modelo resuelve la traducción unidireccional de textos en waray a francés y está pensado para su uso en pipelines de traducción automática con la librería `transformers` de Hugging Face. Su relevancia es limitada: el par waray-francés es de bajos recursos y el propio autor publica una puntuación de cribado (screening) en FLORES-200 dev que sitúa la calidad en la banda "Limited" (chrF++ 27,28), por lo que debe considerarse un modelo experimental o de nicho más que una solución de producción.

Con 74.948.250 parámetros totales y un peso de repositorio de 0,3 GB en formato safetensors, es un modelo compacto que puede ejecutarse en hardware muy modesto, incluso en CPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Marian (transformer encoder-decoder seq2seq) |
| Parametros totales | 74.948.250 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No incluidos en el repositorio (el autor menciona que existen builds CTranslate2 INT8 fuera de este repo) |
| Idiomas soportados | Waray (war) como origen, frances (fr) como destino |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento
El modelo sigue la arquitectura Marian, el estándar de la familia OPUS-MT de Helsinki-NLP: un transformer encoder-decoder con mecanismo de atención completo pensado para traducción automática neuronal. El modelo base `Helsinki-NLP/opus-mt-war-fr` fue entrenado originalmente por el grupo Language Technology de la Universidad de Helsinki sobre corpus paralelos de OPUS.

Windstorm Labs no entrenó el modelo original. Lo que hicieron fue un fine-tune mediante LoRA sobre datos de corpus paralelo, fusionado posteriormente en los pesos base con el método `windy-hallmark`. Según la model card, se modificaron 36 de los 254 tensores, con un delta absoluto máximo de peso de 7,197e-05, verificado tensor a tensor contra el original el 2026-07-26. Este delta extremadamente pequeño indica que el ajuste es muy conservador y que el modelo resultante es funcionalmente muy cercano al base de Helsinki-NLP. No se documentan detalles sobre el número de tokens de entrenamiento, composición del dataset, ni si hubo técnicas de RLHF o DPO.

## Capacidades
- Traducción automática unidireccional de waray a francés.
- Generación de texto seq2seq mediante `AutoModelForSeq2SeqLM` y `model.generate()`.
- Procesamiento por lotes (batch) con padding mediante el tokenizador de `transformers`.
- Compatible con el pipeline `translation` de Hugging Face.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No dispone de modo thinking, visión ni audio.
- Capacidad multilingüe limitada a un único par de idiomas (war → fr).

## Casos de uso
- Traducción de documentación comunitaria en waray al francés: el modelo permite convertir textos de organizaciones locales, ONG o administraciones que trabajen con comunidades de habla waray hacia el francés, aprovechando su tamaño reducido para ejecutarse en servidores modestos.
- Digitalización y acceso a contenido histórico: traducción de corpus etnográficos, literarios o periodísticos en waray a francés para facilitar su consulta por investigadores francófonos.
- Preprocesamiento en pipelines de investigación lingüística: generación de traducciones preliminares para anotación y evaluación de sistemas de traducción de lenguas de bajos recursos, dado que el modelo cabe en CPU y permite experimentación rápida.
- Prototipado de aplicaciones de traducción de bajo coste: integrable vía `transformers` en un servicio Flask o FastAPI para demos internas de traducción waray-francés sin requerir GPU.
- Enriquecimiento de datasets multilingües: uso como traductor auxiliar para generar pares sintéticos waray-francés en proyectos de aumento de datos, siempre con revisión humana dada la calidad limitada.
- Traducción de contenidos de viaje o atención a visitantes: el autor lo vincula a su producto Windy Traveler, por lo que encaja en escenarios de traducción de frases cortas de uso turístico o informativo, donde la baja calidad del modelo puede ser tolerable.

## Benchmarks y rendimiento

| Benchmark | chrF++ | BLEU | Banda |
|---|---:|---:|---|
| FLORES-200 dev, 48 frases (Waray → Frances) | 27,28 | 6,04 | Limited |

El autor clasifica la puntuación en la banda "Limited" (chrF++ entre 15 y 30), con la escala: Excellent ≥60, Good 45–60, Usable 30–45, Limited 15–30, Not recommended <15. Se trata de una puntuación de cribado sobre 48 frases, no de un resultado de publicación. No se han publicado resultados adicionales de benchmarks en la información disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: aproximadamente 0,3 GB en fp32 (74,9 M de parámetros), alrededor de 0,15 GB en fp16 y menos de 0,1 GB en cuantización INT8.
- GPU recomendadas: cualquier GPU consumer es suficiente; el modelo cabe holgadamente en tarjetas como RTX 3060, RTX 4090, e incluso en GPUs integradas o en CPU.
- Cabe en GPU consumer: sí, en cualquier GPU con al menos 1 GB de VRAM; también funciona en CPU con latencia aceptable para textos cortos.
- Opciones de despliegue: `transformers` (safetensors nativo), y potencialmente CTranslate2 INT8 (el autor menciona builds de este tipo fuera del repositorio), además de servidores tipo TGI o vLLM siempre que soporten modelos seq2seq Marian (vLLM no soporta Marian de forma nativa; TGI tiene soporte limitado).
- Latencia y throughput estimados: no disponibles en la información proporcionada. Por el tamaño del modelo, se espera latencia de decenas de milisegundos por frase en GPU y de cientos de milisegundos en CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| WindyTranslate/translate-war-fr | 74,9 M | No disponible | chrF++ 27,28 en FLORES-200 dev (48 frases) | Apache 2.0 | Hugging Face |
| Helsinki-NLP/opus-mt-war-fr | ~75 M (modelo base) | No disponible | No disponible en esta ficha | Apache 2.0 | Hugging Face |
| Otros modelos OPUS-MT (p. ej. opus-mt-war-en) | ~75 M | No disponible | No disponible en esta ficha | Apache 2.0 | Hugging Face |

El modelo es esencialmente una variante fina del OPUS-MT war-fr de Helsinki-NLP, con un delta de pesos muy pequeño, por lo que su rendimiento esperado es muy cercano al del base. No se dispone de datos comparativos adicionales en la información proporcionada.

## Limitaciones y advertencias
- Sesgos conocidos: no documentados en la información disponible; al derivar de OPUS-MT, hereda los sesgos de los corpus paralelos de OPUS.
- Riesgo de alucinación: presente en modelos seq2seq de traducción, especialmente en frases largas o fuera de dominio; la calidad "Limited" (chrF++ 27,28, BLEU 6,04) implica errores frecuentes de fidelidad y fluidez.
- Limitaciones de contexto o idioma: el modelo solo traduce waray a francés; no soporta la dirección inversa ni otros idiomas. La longitud de contexto no está documentada.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el autor exige atribución al modelo original de Helsinki-NLP, tal como indica la model card.
- Caveats para producción: la evaluación es una puntuación de cribado sobre 48 frases, no un resultado de publicación; la banda "Limited" sugiere que no es recomendable para producción sin revisión humana. El delta de pesos máximo (7,197e-05) es muy pequeño, por lo que el fine-tune apenas altera el comportamiento del base. El autor advierte que la calidad no es monótona con el tamaño del modelo ni con la cantidad de fine-tuning aplicada.

## Enlaces
- Hugging Face: https://huggingface.co/WindyTranslate/translate-war-fr
- Modelo base: https://huggingface.co/Helsinki-NLP/opus-mt-war-fr
- Catálogo del autor: https://windytranslate.com/models/translate-war-fr
- Producto del autor: https://windytraveler.com

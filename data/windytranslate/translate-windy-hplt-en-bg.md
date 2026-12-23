# WindyTranslate/translate-windy-hplt-en-bg

## Resumen

`translate-windy-hplt-en-bg` es un modelo de traducción automática neuronal bilingüe (inglés a búlgaro) publicado por WindyTranslate (Windstorm Labs) dentro de su catálogo abierto de modelos. Está derivado del modelo `HPLT/translate-en-bg-v2.0-hplt_opus` del proyecto HPLT, sobre el que se aplicó un ajuste fino con LoRA, se fusionaron los pesos resultantes en el modelo base y se cuantizó a INT8 en formato CTranslate2 para maximizar la velocidad de inferencia en CPU.

El modelo emplea una arquitectura Marian (transformer encoder-decoder para traducción) y está pensado para despliegues ligeros: el repositorio ocupa aproximadamente 0,1 GB, lo que permite ejecutarlo en hardware modesto sin GPU. Su relevancia radica en ofrecer una alternativa abierta y de bajo coste para traducción inglés-búlgaro en entornos donde no hay aceleración por hardware disponible, con una licencia permisiva CC-BY-4.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Marian (transformer encoder-decoder) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT8 (CTranslate2) |
| Idiomas soportados | ingles (en) y bulgaro (bg), direccion en a bg |
| Licencia | CC-BY-4.0 |
| Formato de pesos | CTranslate2 (`model.bin`) |

## Arquitectura y entrenamiento

El modelo parte de `HPLT/translate-en-bg-v2.0-hplt_opus`, una release Marian del proyecto HPLT entrenada para traducción inglés-búlgaro. Sobre ese modelo base se aplicó un ajuste fino con LoRA de rango 8 y alpha 16, con tasa de aprendizaje 2,5e-06 durante 50 pasos, semilla 42, y módulos objetivo `q_proj` y `v_proj`. Los adaptadores se fusionaron en los pesos base y posteriormente el modelo se convirtió y cuantizó a INT8 con CTranslate2. En total se modificaron 36 tensores.

Los datos de ajuste fino proceden de `opus100_en-bg`, con 2.000 pares de frases. Se documentan los hashes SHA-256 del `model.bin` base y del artefacto publicado, verificados tras la cuantización INT8. No se detalla el número de tokens de entrenamiento del modelo original ni la composición completa del corpus de HPLT.

## Capacidades

- Traducción automática bilingüe de inglés a búlgaro.
- Inferencia optimizada en CPU gracias a la cuantización INT8 en CTranslate2.
- Decodificación con búsqueda por haz (beam search), usada con beam 4 en la evaluación publicada.
- No dispone de soporte de tool calling, agentes, razonamiento multi-paso ni modo de pensamiento.
- No dispone de capacidades de visión, audio ni generación de código.
- Capacidad multilingüe limitada exclusivamente al par en-bg.

## Casos de uso

- Traducción de documentación técnica en inglés a búlgaro en servidores sin GPU: el modelo, de 0,1 GB en INT8, puede ejecutarse con CTranslate2 en CPU y procesar lotes de frases con latencia baja.
- Localización de interfaces y contenidos web: integrado en un pipeline de preprocesado y postprocesado, permite traducir cadenas de texto de forma masiva sin coste de infraestructura GPU.
- Traducción de noticias y textos enciclopédicos: la evaluación en FLORES-200 (dominio noticias y enciclopedia) muestra un rendimiento razonable (spBLEU 30,41), lo que lo hace adecuado para este tipo de contenido.
- Sistemas de atención al cliente con contenido en inglés dirigido a usuarios búlgaros: puede traducir respuestas o consultas en tiempo real en entornos de recursos limitados.
- Herramientas de escritorio o aplicaciones embebidas: su reducido tamaño permite incluirlo en aplicaciones locales que requieran traducción sin conexión.
- Generación de corpus paralelos para entrenamiento: puede usarse para traducir grandes volúmenes de texto en inglés y construir datos paralelos en búlgaro para otros fines.

## Benchmarks y rendimiento

Evaluación en FLORES-200 devtest (200 frases, beam 4, CTranslate2 INT8 en CPU):

| Metrica | Valor |
|---|---:|
| spBLEU | 30,41 |
| chrF | 48,51 |

No se han publicado comparaciones con otros modelos en la información disponible. No se realizó evaluación humana.

## Requisitos de hardware

- VRAM estimada: no aplica para inferencia en CPU; en GPU el modelo INT8 ocupa aproximadamente 0,1 GB, por lo que cabe en cualquier GPU con más de 1 GB de memoria.
- GPU recomendadas: no requiere GPU; puede ejecutarse en CPU. Cualquier GPU consumer (GTX 1050, RTX 3060, RTX 4090) es más que suficiente si se desea acelerar.
- Cabe en GPU consumer: sí, en cualquier GPU moderna, e incluso en CPU.
- Opciones de despliegue: CTranslate2 (nativo), con bindings en Python; compatible con servidores de traducción basados en CTranslate2. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. La cuantización INT8 y el tamaño reducido sugieren throughput alto en CPU, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| translate-windy-hplt-en-bg | no disponible | no disponible | spBLEU 30,41 (FLORES-200) | CC-BY-4.0 | Hugging Face (CTranslate2) |
| HPLT/translate-en-bg-v2.0-hplt_opus | no disponible | no disponible | no disponible en la informacion | CC-BY-4.0 | Hugging Face (Marian) |
| Helsinki-NLP/opus-mt-en-bg | no disponible | no disponible | no disponible en la informacion | CC-BY-4.0 | Hugging Face |

El modelo comparado más directo es su base HPLT, del que se diferencia por el ajuste fino LoRA y la cuantización INT8. No se dispone de datos de benchmarks de los modelos alternativos en la información proporcionada.

## Limitaciones y advertencias

- Solo cubre el par inglés-búlgaro en dirección en a bg; no traduce en sentido inverso ni otros idiomas.
- La evaluación se limita a FLORES-200 (noticias y prosa enciclopédica) con 200 frases; el rendimiento en otros dominios (técnico, coloquial, jurídico) no está verificado.
- No se realizó evaluación humana, por lo que la calidad percibida puede diferir de las métricas automáticas.
- El ajuste fino se hizo con solo 2.000 pares de frases, lo que limita la magnitud de la mejora respecto al modelo base.
- Riesgo de alucinación y errores en frases largas o ambiguas, inherente a los modelos Marian de tamaño reducido.
- La licencia CC-BY-4.0 exige atribución al proyecto HPLT y a Windstorm Labs; es apta para uso comercial con atribución.
- La cuantización INT8 puede introducir una ligera pérdida de calidad frente al modelo en precisión completa; no se documenta la magnitud de esa pérdida.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/WindyTranslate/translate-windy-hplt-en-bg
- Modelo base: https://huggingface.co/HPLT/translate-en-bg-v2.0-hplt_opus
- Ficha del modelo en WindyTranslate: https://windytranslate.com/models/translate-windy-hplt-en-bg
- Aplicación Windy Traveler: https://windytraveler.com

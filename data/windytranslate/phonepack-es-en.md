# WindyTranslate/phonepack-es-en

## Resumen

WindyTranslate/phonepack-es-en es un paquete de traducción automática neuronal español→inglés pensado para inferencia en dispositivo (on-device) y en modo offline. Lo publica WindyTranslate (Windstorm Labs) como derivado de su modelo WindyTranslate/translate-tc-big-cat_oci_spa-en, que a su vez parte del modelo OPUS-MT Helsinki-NLP/opus-mt-tc-big-cat_oci_spa-en desarrollado por el grupo de investigación en tecnología lingüística de la Universidad de Helsinki. El problema que resuelve es el de disponer de un traductor es→en ejecutable en local, sin GPU ni conexión a red, con un peso de descarga de 245,2 MB.

Técnicamente es una conversión a ONNX con cuantización a int8 del modelo original, con los embeddings compartidos almacenados una sola vez en `embed.bin`. El repositorio ocupa 0,2 GB e incluye un `pack.json` que describe ficheros con sus hashes sha256, regla de tokenización y parámetros de decodificación, además de `test_vectors.json` con 20 frases de devtest y sus token ids y salidas esperadas para validar ports. La model card reporta chrF++ 57,42 y spBLEU 34,25 en FLORES-200 devtest con beam 4.

Su relevancia es de nicho: no compite en rendimiento con los grandes modelos de traducción, sino que cubre el hueco de aplicaciones móviles o embebidas (de ahí "phone pack") que necesitan traducción es→en fiable sin salida a internet. La licencia CC-BY-4.0 permite uso comercial con atribución.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Red neuronal secuencial de traducción (familia OPUS-MT); detalles internos de la arquitectura no disponibles en la información proporcionada |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible (no es un MoE según la información disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | int8 (ONNX), con embeddings compartidos en `embed.bin` |
| Idiomas soportados | es, en (traducción de español a inglés) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | ONNX int8 |

## Arquitectura y entrenamiento

El modelo base pertenece a la familia OPUS-MT de Helsinki-NLP, en su variante multilingual-to-bilingual "tc-big", según el identificador Helsinki-NLP/opus-mt-tc-big-cat_oci_spa-en. La información disponible no detalla el número de capas, dimensión oculta, cabezas de atención ni la composición exacta del corpus de entrenamiento; tampoco se indica si hubo entrenamiento con datos de FLORES u otros conjuntos, ni fases de ajuste fino con RLHF o DPO.

Las modificaciones introducidas por Windstorm Labs se limitan, según la model card, a una conversión a ONNX y a una cuantización a int8, además de almacenar los embeddings compartidos una sola vez. No se reportan cambios en los pesos más allá de la cuantización ni en el proceso de entrenamiento. La decodificación recomendada en el paquete está documentada en `pack.json`; la evaluación reportada usa beam 4.

## Capacidades

- Traducción de texto español→inglés en modo offline y en dispositivo.
- Ejecución con runtime ONNX e int8, sin necesidad de GPU.
- Incluye `pack.json` con configuración completa (ficheros, sha256, tokenización y decodificación), lo que permite desplegar el paquete sin dependencias adicionales de la model card.
- Incluye `test_vectors.json` con 20 frases de devtest, token ids esperados y salidas, útil para verificar ports a nuevos runtimes.
- No se documentan capacidades de tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni modo de pensamiento.
- No es un modelo conversacional ni de chat: la tarea declarada es exclusivamente `translation`.

## Casos de uso

- Traducción offline en aplicaciones móviles: el paquete está pensado como "phone pack" con 245,2 MB y pesos int8 ONNX, por lo que puede embeberse en una app iOS o Android para traducir frases es→en sin conexión, por ejemplo en viajes con Windy Traveler en modo offline.
- Traducción de documentación y comunicados en entornos aislados: instalaciones sin acceso a internet (fábricas, hospitales, administraciones con red segregada) pueden ejecutar el modelo en CPU para traducir correos, notas técnicas y mensajes de usuario de servicio al cliente de forma consistente.
- Traductores de atención al cliente en kiosko o terminal: con latencia baja en CPU y sin costes de API, se pueden integrar en terminales de autoservicio para asistir a usuarios hispanohablantes que rellenan formularios o consultas en inglés.
- Validación de ports y regresiones: los `test_vectors.json` permiten comprobar que una implementación en C++, Rust o en un runtime móvil reproduce las salidas esperadas, lo que encaja en pipelines de QA de motores de traducción propios.
- Prototipado y evaluación local de filtrar/etiquetar contenido multilingüe: al ser es→en y ejecutarse sin internet, sirve para normalizar textos españoles a inglés antes de pasarlos a un sistema de búsqueda, indexación o análisis con modelos que solo trabajan bien en inglés.
- Traducción en dispositivos con recursos muy limitados: con int8 y 0,2 GB de repositorio, es una opción realista en Raspberry Pi o mini-PC industriales para interfaces de voz u OCR con salida en inglés.

## Benchmarks y rendimiento

Evaluación reportada en la model card sobre FLORES-200 devtest (1.012 frases), con beam 4:

| Conjunto | Métrica | Valor |
|---|---|---|
| FLORES-200 devtest | chrF++ | 57,42 |
| FLORES-200 devtest | spBLEU | 34,25 |
| FLORES-200 devtest | chrF++ referencia (CTranslate2 int8 del mismo modelo) | 57,69 |

No se han publicado resultados de benchmarks adicionales en la información disponible. La model card indica explícitamente que en traducción automática cualquier contenido sensible debe revisarse por una persona.

## Requisitos de hardware

- Tamaño total del paquete: 245,2 MB; el repositorio ocupa 0,2 GB, de modo que puede residir íntegramente en memoria de dispositivos de gama baja.
- Ejecución en CPU con runtime ONNX; al estar cuantizado a int8, no requiere GPU.
- Cabe en cualquier GPU de consumo (por ejemplo RTX 3060 en adelante) si se quiere acelerar, aunque no es necesario; no hay datos de VRAM específica porque la model card no la reporta.
- Despliegue: runtime ONNX (onnxruntime), posible integración en aplicaciones móviles mediante ONNX Runtime Mobile; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a este formato/tarea.
- Latencia y throughput estimados: no disponibles en la información proporcionada; la model card solo documenta la calidad (chrF++/spBLEU) y el tamaño del paquete.

## Comparativa con modelos similares

| Modelo | Tamaño/Formato | Idiomas | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| WindyTranslate/phonepack-es-en | 245,2 MB, ONNX int8 | es→en | no disponible | CC-BY-4.0 | chrF++ 57,42 en FLORES-200 devtest |
| WindyTranslate/translate-tc-big-cat_oci_spa-en | Modelo base, no disponible en detalle | es→en (multilingüe en origen) | no disponible | CC-BY-4.0 | chrF++ 57,69 en CTranslate2 int8 |
| Helsinki-NLP/opus-mt-tc-big-cat_oci_spa-en | Modelo OPUS-MT original | es→en (y otros idiomas del "tc-big") | no disponible | CC-BY-4.0 | Fuente del que derivan los anteriores |
| Otros traductores ONNX int8 es→en | no disponible | es→en | no disponible | no disponible | No se han identificado alternativas comparables en la información proporcionada |

La comparativa directa con traductores neuronales de mayor tamaño (NLLB, M2M-100, modelos LLM) no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Solo cubre la dirección es→en; no se detalla soporte en la dirección inversa ni visión, audio o diálogo.
- La propia model card advierte de que la traducción automática necesita revisión humana en cualquier contenido importante; no debe usarse sin supervisión en contextos médicos, legales o de seguridad críticos.
- Al estar cuantizado a int8, la calidad puede ser ligeramente inferior a la del modelo base en float: chrF++ 57,42 frente a 57,69 en CTranslate2 int8 del mismo modelo (diferencia pequeña, pero visible).
- No se documentan sesgos lingüísticos, culturales ni demográficos; al derivar de OPUS-MT se debe asumir el comportamiento general de un corpus mezclado de OPUS sin controles detallados.
- La licencia CC-BY-4.0 exige atribución a WindyTranslate, Windstorm Labs y Helsinki-NLP; el texto de atribución debe incluirse en el producto.
- El repositorio no tiene descargas ni likes registrados en la información proporcionada, lo que sugiere adopción nula o muy reciente; conviene verificar mantenimiento y compatibilidad con el runtime objetivo.
- No se especifica longitud máxima de entrada ni comportamiento con fragmentos muy largos; la ventana de contexto no está documentada.
- El paquete es una conversión no oficial del modelo base; los cambios respecto al original se limitan a ONNX e int8, según el autor, pero no hay auditoría independiente.

## Enlaces

- Hugging Face: https://huggingface.co/WindyTranslate/phonepack-es-en
- Modelo base: https://huggingface.co/WindyTranslate/translate-tc-big-cat_oci_spa-en
- Página del modelo base en WindyTranslate: https://windytranslate.com/models/translate-tc-big-cat_oci_spa-en
- Sitio del autor: https://windstormlabs.com
- Modelo OPUS-MT original: https://huggingface.co/Helsinki-NLP/opus-mt-tc-big-cat_oci_spa-en
- Licencia CC-BY-4.0: https://creativecommons.org/licenses/by/4.0/

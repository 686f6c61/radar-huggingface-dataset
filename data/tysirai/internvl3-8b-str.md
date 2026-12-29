# tysirai/InternVL3-8B-STR

## Resumen

InternVL3-8B-STR es una adaptación de la familia InternVL3, desarrollada por el usuario tysirai, especializada en reconocimiento de texto en escenas naturales (Scene Text Recognition, STR). El modelo parte de una base vision-language de 8.000 millones de parámetros y se publica como modelo alojado en Hugging Face con la librería propietaria "tysirai", orientado a la tarea image-to-text. Su propósito es resolver la lectura automática de texto en imágenes del mundo real: rótulos, carteles, matrículas y texto con distorsiones, orientaciones complejas o baja resolución.

La relevancia del modelo radica en que presenta resultados verificables en el benchmark STR-Leaderboard (versión 2026.6) con métricas declaradas por el autor en once conjuntos de datos estándar de la literatura de STR, incluyendo IIIT5K, SVT, IC03, IC13, IC15, SVTP, CUTE80, SVHN, COCO-Text-V2, TextZoom y los benchmarks del conjunto Union14M-L. La versión actual es la v2 y el repositorio fue creado el 4 de diciembre de 2026 y actualizado el 29 de diciembre de 2026, con 519 descargas acumuladas.

Al estar construido sobre InternVL3, combina un codificador visual con un modelo de lenguaje y un conector multimodal; sin embargo, la ficha del autor no detalla los parámetros activos, la longitud de contexto ni la composición exacta del entrenamiento, por lo que estos datos se indican como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language multimodal basada en InternVL3 (transformer con codificador visual y modelo de lenguaje) |
| Parametros totales | 8B (según el nombre del modelo; desglose no disponible) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | other (other-qwen-license); código Apache-2.0, pesos con licencia Qwen, datos de entrenamiento no divulgados |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo se presenta como una variante de InternVL3 de 8.000 millones de parámetros orientada a la tarea STR. InternVL3 es una arquitectura vision-language de tipo transformer que combina un codificador visual con un modelo de lenguaje de gran tamaño mediante un módulo de proyección multimodal. La model card no detalla el número de tokens de entrenamiento, la composición del corpus ni si se aplicaron etapas de ajuste con RLHF o DPO, y tampoco especifica si se emplearon técnicas como decodificación especulativa o attention lineal. Los datos de entrenamiento figuran como no divulgados ("undisclosed").

La especialización en STR se evidencia por el tag `str/recognition` y por la evaluación en los conjuntos de la familia STR-Leaderboard, lo que sugiere un ajuste fino sobre un modelo base InternVL3 con datos de reconocimiento de texto en escenas. No obstante, el autor no publica el detalle del protocolo de ajuste ni la proporción de datos sintéticos o reales utilizada.

## Capacidades

- Reconocimiento de texto en imágenes naturales (scene text recognition), con salida image-to-text.
- Lectura de texto en escenas con distorsión, rotación y variaciones de escala, según los benchmarks del conjunto Union14M-L (curvo, multi-orientado, artístico).
- Procesamiento de texto irregular e inclinado (evaluado en SVTP, CUTE80) y de texto con zoom o cambios de resolución (TextZoom).
- Capacidades generales heredadas del modelo base InternVL3 (razonamiento visual y generación de texto) no están documentadas en la información disponible.
- Soporte de tool calling / function calling: no disponible en la model card.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible; los idiomas soportados no se especifican.
- Modo de pensamiento, visión general o audio: no disponible como capacidad documentada aparte de la lectura de texto.

## Casos de uso

- Digitalización de matrículas en sistemas de acceso a aparcamientos: el modelo puede leer caracteres alfanuméricos en placas con rotación suave o desgaste, tarea para la que los benchmarks IC15 y SVTP muestran precisión razonable en texto irregular y girado.
- Extracción de rótulos en comercios y señalética urbana: resulta adecuado para aplicaciones de cartografía y accesibilidad donde se fotografían carteles en perspectiva; el benchmark CUTE80 (89,58 % de word accuracy) indica buen comportamiento en texto centrado e irregular.
- Reconocimiento de texto en documentos fotografíados con zoom variable: el rendimiento en TextZoom (83,5 % de word accuracy) lo hace apto para pipelines de digitalización de folletos y carteles donde la resolución del texto varía.
- Auditoría de cartelería y normativa en retail: se puede usar para verificar que los precios y etiquetas visibles en fotografías de estanterías coinciden con el etiquetado esperado, aprovechando la lectura de texto en escenas.
- Automatización en logística de etiquetas y códigos de texto: el modelo permite leer etiquetas impresas en paquetes o cajas con diferentes orientaciones, apoyándose en los resultados de Union14M-L multi-oriented y COCO-Text-V2.
- Procesamiento de texto en fotografías de baja calidad y escenas saturadas: el benchmark SVHN (29,92 % de word accuracy) advierte de un rendimiento bajo en este dominio, por lo que su uso en ese contexto debe considerarse limitado y no recomendado en producción sin validación adicional.
- Integración en pipelines de visión por computador con modelo alojado: al declararse como modelo "hosted", puede consumirse como servicio sin gestionar el despliegue local, algo útil para prototipos de STR.

## Benchmarks y rendimiento

Los datos siguientes proceden del model-index del autor (TysirAI STR board 2026.6, run 20c8393557e4a384) y están marcados como no verificados. Se reportan como word accuracy y 1 - NED.

| Dataset | Split | Word accuracy (%) | 1 - NED (%) |
|---|---|---|---|
| IIIT5K | test (v1) | 92,07 | 94,52 |
| SVT | test (v1) | 91,34 | 95,92 |
| IC03 | test (v1) | 90,09 | 92,95 |
| IC13 | test (v1) | 91,05 | 94,21 |
| IC15 | test (v1) | 77,56 | 88,67 |
| SVTP | test (v1) | 84,03 | 91,27 |
| CUTE80 | test (v1) | 89,58 | 92,78 |
| SVHN | test (v1) | 29,92 | 30,99 |
| COCO-Text-V2 | valid (v1) | 58,03 | 72,13 |
| TextZoom | test (v1) | 83,50 | 88,85 |
| Union14M-L curve | benchmark_curve | 83,26 | 94,18 |
| Union14M-L multi-oriented | benchmark_multi_oriented | 61,50 | 77,78 |
| Union14M-L artistic | benchmark_artistic | 69,11 | no disponible en el extracto |

No se han publicado resultados de benchmarks comparativos frente a modelos similares en la información disponible. Tampoco se han aportado métricas de tareas generales del backbone (MMLU, HumanEval, GSM8K), por lo que no deben suponerse.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card. Para un modelo de 8.000 millones de parámetros de tipo vision-language, las estimaciones orientativas en fp16 rondarían los 16-18 GB, aunque el autor no publica estos datos.
- GPU recomendadas: no disponible. No se especifican GPU validadas por el autor.
- Cabe en GPU consumer: no disponible; sin datos oficiales no puede confirmarse.
- Opciones de despliegue: la model card declara `library_name: tysirai` y el uso "hosted". No se documentan opciones como vLLM, llama.cpp, Ollama, TGI o transformers.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de información en la model card ni en la búsqueda web sobre modelos comparables con los que contrastar parámetros, contexto, rendimiento y licencia. Por robustez, se indica "no disponible" en lugar de inventar comparativas.

## Limitaciones y advertencias

- Rendimiento muy bajo en SVHN (29,92 % de word accuracy) y moderado en COCO-Text-V2 (58,03 %). No se recomienda su uso en lectura de texto numérico natural de vallas publicitarias ni en escenas muy saturadas sin validación previa.
- El benchmark multi-oriented de Union14M-L se sitúa en 61,5 %, lo que indica una degradación notable en texto con rotaciones arbitrarias; conviene preprocesar la orientación.
- Los resultados declarados en el model-index están marcados como no verificados (verified: false), por lo que no han sido reproducidos por terceros.
- Los idiomas soportados no están documentados; no se garantiza la lectura de alfabetos no latinos ni de texto multilingüe.
- La licencia de los pesos es "other-qwen-license" según el autor, con código Apache-2.0 y datos de entrenamiento no divulgados. Es imprescindible revisar los términos de la licencia Qwen antes de un uso comercial; la información disponible no detalla restricciones específicas.
- Riesgo de alucinación en generación de texto: como todo VLM, puede producir transcripciones plausibles pero incorrectas cuando la imagen es ambigua; en producción conviene validar con métricas de confianza o un segundo pase.
- No se documentan sesgos conocidos; no disponible.
- El repositorio declara tamaño 0,0 GB y confía en el despliegue "hosted", por lo que no hay pesos locales descargables según la información disponible.
- Posible deriva o desactualización del leaderboard con respecto a versiones del modelo (el autor indica version v2).

## Enlaces

- Hugging Face: https://huggingface.co/tysirai/InternVL3-8B-STR
- Datasets de resultados STR-Leaderboard: https://huggingface.co/datasets/tysirai/STR-Leaderboard-results/tree/2026.6
- Referencia de arquitectura InternVL3: https://arxiv.org/abs/2504.10479
- Datasets del benchmark (muestra referenciada en el model-index): tysirai/IIIT5K-STR, tysirai/SVT-STR, tysirai/IC03-STR, tysirai/IC13-STR, tysirai/IC15-STR, tysirai/SVTP-STR, tysirai/CUTE80-STR, tysirai/SVHN-STR, tysirai/COCO-Text-V2-STR, tysirai/TextZoom-STR y tysirai/Union14M-L-STR (disponibles bajo el namespace https://huggingface.co/datasets/tysirai).

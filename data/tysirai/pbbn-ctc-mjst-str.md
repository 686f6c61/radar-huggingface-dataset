# tysirai/PBBN-CTC-MJST-STR

## Resumen
PBBN-CTC-MJST-STR es un modelo de reconocimiento de texto en escena (scene text recognition, STR) publicado por el usuario tysirai en Hugging Face y distribuido como modelo alojado dentro de su propia librería `tysirai`. Resuelve el problema de transcribir cadenas de texto contenidas en imágenes (image-to-text) mediante un enfoque CTC, y esta especialización es precisamente su rasgo diferencial frente a los modelos multimodales generalistas.

El checkpoint tiene 2.140.773 parámetros, un tamaño muy reducido que lo sitúa en la categoría de modelos ligeros aptos para inferencia en CPU y GPU de gama baja. Según la model card, se ha entrenado sobre los conjuntos sintéticos `tysirai/MJSynth-STR` y `tysirai/SynthText-STR`. La licencia declarada es Apache-2.0 y el formato de pesos es safetensors.

Su relevancia actual reside en la combinación de tamaño mínimo, licencia permisiva y una batería de resultados publicada por el autor sobre once benchmarks estándar de STR (IIIT5K, SVT, IC03, IC13, IC15, SVTP, CUTE80, SVHN, COCO-Text-V2, TextZoom y Union14M-L). Es un candidato útil para pipelines de OCR de palabras aisladas donde el coste computacional importa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (la model card no describe la topología; el sufijo `CTC` indica decodificación Connectionist Temporal Classification) |
| Parametros totales | 2.140.773 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica / no disponible (modelo image-to-text, no autoregresivo de texto) |
| Tipos de cuantizacion | No disponible (solo se publica un checkpoint en safetensors) |
| Idiomas soportados | No disponibles |
| Licencia | Apache-2.0 (código y pesos); datos de entrenamiento con restricciones, ver más abajo |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento
La información pública no detalla la arquitectura interna más allá del nombre del modelo: `PBBN` (probablemente el bloque de backbone o de red neuronal empleado), `CTC` (cabecera de decodificación con Connectionist Temporal Classification) y `MJST-STR`, que apunta a los datasets de entrenamiento MJSynth y SynthText combinados con una tarea de STR. No se especifican capas, mecanismos de atención, resolución de entrada ni tamaño de vocabulario.

En cuanto a los datos, la model card declara entrenamiento sobre `MJSynth-STR` y `SynthText-STR`, ambos conjuntos sintéticos. No hay información sobre número de tokens, número de imágenes, épocas, ni sobre si se aplicó RLHF/DPO (poco habitual en tareas de reconocimiento, donde lo estándar es supervisión directa con CTC). La ficha de licencias de la model card advierte que la licencia de los datos de entrenamiento es `MJSynth: unknown` y `SynthText: VGG Terms of Access, dataset group 2 (research, no commercial use)`.

## Capacidades
- Reconocimiento de texto en escena a nivel de palabra: el modelo toma una imagen y devuelve una cadena de texto, según la pipeline `image-to-text`.
- Decodificación CTC, adecuada para secuencias de longitud variable sin alineamiento previo entre imagen y transcripción.
- Entrenamiento sobre texto sintético, lo que suele favorecer la generalización a tipografías variadas.
- No hay soporte documentado de tool calling, function calling, agentes, razonamiento multi-paso ni modo de razonamiento: es un modelo discriminativo de transcripción, no un LLM.
- Capacidades multilingües: no disponibles. Los benchmarks publicados (IIIT5K, SVT, IC03, IC13, IC15, SVTP, CUTE80, SVHN, COCO-Text-V2, TextZoom, Union14M-L) son mayoritariamente en inglés.
- No se declara soporte de visión general, audio ni otras modalidades más allá de la lectura de texto en imagen.

## Casos de uso
- Digitalización de etiquetas y matrículas: el modelo transcribe cadenas cortas de imágenes recortadas; con 2,1 M de parámetros puede ejecutarse en un bucle de alta frecuencia sobre lotes de crops sin saturar la GPU.
- Validación de documentos escaneados con campos de texto aislados: aplicable a la lectura de números de serie, códigos de barras legibles o campos de formularios donde el detector ya ha recortado la región de texto.
- Preprocesado de pipelines de OCR de dos etapas: un detector localiza cajas de texto y este modelo actúa como reconocedor por caja; su licencia Apache-2.0 en código y pesos facilita la integración en producto.
- Indexación de imágenes de archivo: catalogación automática de fotografías históricas o de prensa con rótulos, extrayendo el texto para búsqueda posterior.
- Verificación de cartelería y señalética en inspección industrial: comparar la transcripción obtenida con el texto esperado para detectar errores de impresión o etiquetas defectuosas.
- Extracción de texto en imágenes de baja resolución o con texto corto, como tarjetas de visita o tickets, donde un modelo ligero reduce coste frente a un VLM generalista.
- Filtrado previo en sistemas de moderación: detectar palabras clave impresas en imágenes antes de pasar a un modelo más pesado.

## Benchmarks y rendimiento
Resultados declarados por el autor en el `model-index` de la model card (fuente: TysirAI str board 2026.6, run `3cf05e289b1eac6f`). Ninguno de los resultados está marcado como verificado (`verified: false`).

| Dataset | Split | Word accuracy | 1 - NED |
|---|---|---|---|
| IIIT5K | test | 63,87 | 84,80 |
| SVT | test | 55,64 | 82,37 |
| IC03 | test | 70,90 | 84,77 |
| IC13 | test | 68,86 | 85,05 |
| IC15 | test | 34,04 | 66,52 |
| SVTP | test | 34,26 | 69,25 |
| CUTE80 | test | 33,68 | 64,33 |
| SVHN | test | 26,65 | 27,77 |
| COCO-Text-V2 | valid | 26,21 | 50,99 |
| TextZoom | test | 59,51 | 77,95 |
| Union14M-L (curve) | benchmark_curve | 0,74 | 18,10 |
| Union14M-L (multi-oriented) | benchmark_multi_oriented | 0,37 | 4,16 |

No se han publicado resultados comparativos frente a otros modelos en la información disponible. La model card menciona además los splits `artistic` y otros de Union14M-L, pero sus métricas no aparecen en el extracto disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: inferior a 1 GB con pesos en float32 (2,14 M de parámetros ocupan ~8,6 MB en fp32 y ~4,3 MB en fp16), más el coste de las activaciones de imagen, que no se detalla.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM; cabe holgadamente en RTX 3060, RTX 4090, A100 y H100, pero el modelo es demasiado pequeño para aprovechar dichas GPU.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer moderna e incluso en CPU; no se publican tiempos de inferencia.
- Opciones de despliegue: la librería propietaria `tysirai` es la vía declarada (`library_name: tysirai`, tag `hosted`). No hay confirmación de exportación a GGUF, ONNX, vLLM, TGI ni compatibilidad con llama.cpp o Ollama, dado que no es un modelo de lenguaje.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares
No disponible. La información proporcionada no incluye modelos comparables ni referencias a alternativas de la misma categoría en el espacio de STR.

## Limitaciones y advertencias
- Licencia de datos problemática para uso comercial: aunque código y pesos son Apache-2.0, el conjunto SynthText se rige por los VGG Terms of Access, grupo 2, con uso restringido a investigación y sin uso comercial. Conviene revisar la situación antes de desplegar el modelo en producto.
- La licencia de MJSynth figura como `unknown` en la propia model card, lo que añade incertidumbre sobre la trazabilidad de los datos de entrenamiento.
- Resultados de benchmarks no verificados: todos los valores del `model-index` aparecen con `verified: false` y proceden del tablero del propio autor.
- Caída acusada en escenas complejas: la word accuracy baja a 34,04 en IC15, 34,26 en SVTP y 33,68 en CUTE80, y a 0,74 y 0,37 en los benchmarks `curve` y `multi-oriented` de Union14M-L. El modelo está claramente orientado a texto horizontal y bien recortado.
- Rendimiento muy bajo en SVHN (26,65 de word accuracy, 27,77 de 1 - NED), lo que sugiere dificultades con texto numérico o de estilo de dígitos de farola.
- Riesgo de alucinación: en un modelo CTC de reconocimiento el riesgo se traduce en transcripciones plausibles pero incorrectas, especialmente en imágenes con poco contraste o texto borroso; no hay puntuaciones de confianza documentadas.
- Idiomas soportados no disponibles: no se puede asumir cobertura multilingüe; los benchmarks publicados son en inglés.
- Documentación mínima: se desconoce la arquitectura exacta, el preprocesado de imagen esperado (resolución, normalización, recorte) y el vocabulario de salida, lo que complica la reproducción.
- Dependencia de la librería `tysirai`: el modelo se declara `hosted` con dicha librería y no se documenta compatibilidad con `transformers`, lo que puede limitar la portabilidad.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/tysirai/PBBN-CTC-MJST-STR
- Tablero de resultados STR (fuente de los benchmarks): https://huggingface.co/datasets/tysirai/STR-Leaderboard-results/tree/2026.6
- Dataset de entrenamiento MJSynth-STR: https://huggingface.co/datasets/tysirai/MJSynth-STR
- Dataset de entrenamiento SynthText-STR: https://huggingface.co/datasets/tysirai/SynthText-STR
- Datasets de evaluación citados: https://huggingface.co/datasets/tysirai/IIIT5K-STR, https://huggingface.co/datasets/tysirai/SVT-STR, https://huggingface.co/datasets/tysirai/IC03-STR, https://huggingface.co/datasets/tysirai/IC13-STR, https://huggingface.co/datasets/tysirai/IC15-STR, https://huggingface.co/datasets/tysirai/SVTP-STR, https://huggingface.co/datasets/tysirai/CUTE80-STR, https://huggingface.co/datasets/tysirai/SVHN-STR, https://huggingface.co/datasets/tysirai/COCO-Text-V2-STR, https://huggingface.co/datasets/tysirai/TextZoom-STR, https://huggingface.co/datasets/tysirai/Union14M-L-STR

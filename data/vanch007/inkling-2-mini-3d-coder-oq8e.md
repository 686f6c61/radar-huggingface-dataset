# vanch007/Inkling-2-Mini-3D-Coder-oQ8e

## Resumen

Inkling-2-Mini-3D-Coder-oQ8e es una conversión cuantizada en formato MLX del modelo ccore/Inkling-2-Mini-3D-Coder, un modelo de lenguaje especializado en la generación de escenas 3D con Three.js y WebGL. Lo publica el usuario vanch007 en Hugging Face y está pensado específicamente para su ejecución en Apple Silicon mediante la librería MLX. El modelo base pertenece a la familia Inkling-2-Mini, con una arquitectura propietaria denominada `inkling2_loop` que combina capas transformer con un núcleo de capas recurrentes (looped) y mezcla de expertos (MoE).

El modelo cuenta con 26.070 millones de parámetros lógicos (26,07B) y un contexto no especificado en la información disponible. Su interés radica en que ofrece una cuantización mixta de precisión (denominada oQ8e) que reduce el peso almacenado a 16,285 GiB (17,486 GB) manteniendo 5,366 bits efectivos por peso, lo que permite ejecutar un modelo de 26B en un Mac con 128 GB de memoria unificada. Está afinado específicamente para producir código HTML/JavaScript de escenas 3D con Three.js, con un prompt de sistema recomendado que restringe el uso a la librería core.

La relevancia actual del modelo reside en su enfoque vertical: en lugar de ser un modelo generalista, está entrenado y evaluado para la generación de escenas WebGL de un solo archivo, con comparativas publicadas frente a otros modelos de la misma familia. La licencia Apache 2.0 facilita su uso comercial, aunque las limitaciones de ejecución (solo MLX en Apple Silicon) restringen su despliegue a ese ecosistema.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `inkling2_loop` (Inkling2LoopForConditionalGeneration), transformer con núcleo de capas recurrentes (looped core layers 6..18 x3 pasadas) y MoE |
| Parametros totales | 26.070.390.272 (26,07B) |
| Parametros activos | 8 expertos activos de 128 enrutados (no se especifica el total de parámetros activos) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | oQ8e (mixta): NVFP4 grupo 16, MXFP8 grupo 32, affine 8-bit grupo 64, FP32 y BF16 en componentes específicos |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (4 shards), librería MLX |

## Arquitectura y entrenamiento

La arquitectura `inkling2_loop` se describe como un transformer con 24 capas, de las cuales las capas 6 a 18 forman un núcleo recurrente que se ejecuta tres veces (looped core). Incorpora mezcla de expertos con 128 expertos enrutados y 8 activos, con un `hidden_size` de 2304 y un vocabulario de 201.024 tokens (200.058 sin padding). El modelo base es de tipo text-only, aunque la clase se denomine `ConditionalGeneration`; la conversión descarta explícitamente pesos de visión y MTP (multi-token prediction) externos. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO.

La innovación técnica destacable de esta conversión es el esquema de cuantización mixta oQ8e, que asigna distinta precisión según la capa: los expertos enrutados de las capas 0 a 19 usan NVFP4 (4,50 bits/peso), los de las capas 20 a 23 usan MXFP8 (8,25 bits/peso), y atención, embeddings y `lm_head` usan affine 8-bit (8,50 bits/peso), mientras routers, normas y controladores de bucle se mantienen en FP32. Además, el modelo soporta decodificación especulativa mediante el modelo auxiliar incoai/Inkling-2-Mini-DFlash2, que según las mediciones del autor duplica el throughput de decodificación en Apple Silicon.

## Capacidades

- Generación de código HTML/JavaScript para escenas 3D con Three.js y WebGL, incluyendo geometría, materiales, iluminación y controles de cámara implementados directamente.
- Generación de texto y conversación multi-turno (pipeline text-generation, tag conversational).
- Razonamiento con esfuerzo configurable (`reasoning_effort="high"` en las evaluaciones publicadas).
- Decodificación especulativa compatible con el modelo auxiliar DFlash2, que acelera la inferencia.
- Capacidad de producir escenas completas en un solo archivo con un prompt de sistema que restringe las importaciones a la librería core de Three.js.
- No se documentan capacidades de tool calling, function calling, agentes, visión, audio ni multilingüismo en la información disponible.

## Casos de uso

- Generación de escenas 3D para prototipado web: el modelo produce un archivo HTML autónomo con Three.js que se puede abrir directamente en el navegador, útil para demos rápidas de conceptos visuales como un panda voxel o un santuario con cerezos.
- Creación de contenido WebGL para portfolios y landing pages: permite generar escenas interactivas con cámara controlada por código propio, sin dependencias de addons, lo que simplifica el despliegue en producción.
- Herramienta de apoyo en educación gráfica: sirve para ilustrar conceptos de geometría 3D, materiales y luces generando ejemplos ejecutables a partir de una descripción textual.
- Generación de variantes de escenas para pruebas A/B: al poder ejecutarse localmente en un Mac con 128 GB, permite iterar sobre distintas descripciones y comparar resultados sin coste de API.
- Integración en flujos de trabajo de diseño generativo: el modelo puede producir borradores de escenas que un artista refine manualmente, aprovechando su riqueza visual en composiciones complejas (montañas, estanques, puentes).
- Evaluación de modelos de código 3D en investigación: su disponibilidad en MLX y su comparativa publicada frente a Unbound-v3 lo convierten en un punto de referencia para experimentos de generación de código gráfico en hardware Apple.
- Generación de código de visualización científica o técnica: escenas con geometría procedural que se pueden renderizar en el navegador para comunicar datos espaciales.

## Benchmarks y rendimiento

Los datos publicados por el autor son mediciones de inferencia y comparativas cualitativas, no benchmarks académicos estándar (MMLU, HumanEval, GSM8K). Se presentan a continuación.

| Metrica | Native MLX (oMLX 0.8.5.dev1) | Splash 1.7.3 + DFlash 2 |
|---|---|---|
| Decodificación Three.js HTML (tok/s) | 51,43 | 105,58 (2,05x) |
| Pico de memoria (GB) | 17,502 | 19,864 |
| Prompt processing 4K (tok/s) | 239,61 | 405,12 (1,69x) |
| Generación 4K (tok/s) | 14,05 | 31,61 (2,25x, hasta 39,90) |
| Prompt processing 16K (tok/s) | 194,94 | 419,63 (2,15x) |
| Generación 16K (tok/s) | 14,75 | 32,68 (2,22x, hasta 39,85) |

Comparativa de generación de escenas frente a Inkling-2-Mini-Unbound-v3-oQ8e-mtp (Splash 1.7.3 + DFlash 2, seed=67):

| Escena | Baseline Unbound-v3 | 3D-Coder oQ8e | Delta / Resultado |
|---|---|---|---|
| Panda rojo voxel | 26.884 tok (19.564 B) | 38.022 tok (49.350 B) | +41,4% total (+110,1% visible), PASS |
| Santuario sakura | 22.157 tok (20.816 B) | 33.091 tok (40.707 B) | +49,3% total (+64,7% visible), PASS |
| Pelícano en bicicleta | 27.642 tok (24.302 B) | 37.393 tok (46.317 B) | +35,3% total (+60,0% visible), fallo en 1-shot por error tipográfico de un espacio |

El autor advierte de una limitación térmica: bajo contención de escritorio con estado `Thermal: fair`, la codificación corta de 512 tokens (17,89 vs 20,59 tok/s, 17,1% de aceptación) y la concurrencia de 2 vías (15,01 vs 22,66 tok/s) rinden peor que MLX nativo.

## Requisitos de hardware

- Memoria: el repo ocupa 17,5 GB en disco y el pico de memoria medido es de 17,502 GB en MLX nativo y 19,864 GB con Splash + DFlash 2.
- Hardware de referencia: Apple Silicon con 128 GB de memoria unificada (las mediciones se realizaron en ese entorno).
- GPU: al ser una conversión MLX, está diseñada para Apple Silicon (M-series); no se documenta soporte para GPU NVIDIA ni AMD.
- Cabe en GPU de consumo: no aplica en el sentido tradicional; requiere un Mac con memoria unificada suficiente (el pico medido de ~20 GB sugiere que un Mac con 32 GB podría ejecutarlo, aunque no se verifica en la información disponible).
- Despliegue: oMLX 0.8.5.dev1 (MLX nativo) y Splash 1.7.3 con decodificación especulativa DFlash 2. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: ver tabla de benchmarks; la decodificación varía entre 14 y 105 tok/s según el motor y las condiciones térmicas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Inkling-2-Mini-3D-Coder-oQ8e | 26,07B (MoE, 8/128 activos) | no disponible | Three.js/WebGL | Apache 2.0 | MLX (Apple Silicon) |
| Inkling-2-Mini-Unbound-v3-oQ8e-mtp | no disponible | no disponible | Generalista (familia Inkling-2-Mini) | no disponible | MLX |
| thinkingmachines/Inkling-2-Mini | no disponible | no disponible | Base de la familia | no disponible | no disponible |

La comparativa publicada por el autor se limita a la familia Inkling-2-Mini. Frente a Unbound-v3, el 3D-Coder genera más tokens (+35,3% a +49,3%) pero logra mayor riqueza visual en 2 de 3 escenas y pasa 2 de 3 pruebas 1-shot, frente a 3 de 3 del baseline. No se dispone de comparación con modelos de otras familias.

## Limitaciones y advertencias

- El modelo es una conversión cuantizada: la cuantización mixta a 5,366 bits efectivos por peso puede degradar la calidad respecto al modelo base en F16.
- Solo funciona en el ecosistema MLX (Apple Silicon); no hay pesos GGUF ni safetensors estándar para otras plataformas en este repo.
- El modelo está especializado en Three.js y WebGL; su rendimiento en tareas generales de texto o código no está documentado y probablemente sea inferior al de modelos generalistas.
- Riesgo de errores sintácticos: en la evaluación 1-shot, una escena falló por un error tipográfico de un espacio en un identificador (`const brake lever` en lugar de `brakeLever`), lo que indica sensibilidad a errores de tokenización en código.
- Genera más tokens que el baseline en modo `reasoning_effort="high"`, lo que aumenta el coste computacional y la latencia.
- Bajo carga térmica y contención de escritorio, el rendimiento con decodificación especulativa puede ser inferior al de MLX nativo.
- No se documentan sesgos conocidos, idiomas soportados ni comportamiento multilingüe.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y los pesos derivados deben verificarse por si el autor original impone restricciones adicionales (no indicadas en la información disponible).
- El prompt de sistema recomendado restringe las importaciones a la librería core de Three.js; usos fuera de ese marco no están evaluados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/vanch007/Inkling-2-Mini-3D-Coder-oQ8e
- Modelo base: https://huggingface.co/ccore/Inkling-2-Mini-3D-Coder
- Modelo auxiliar de decodificación especulativa: https://huggingface.co/incoai/Inkling-2-Mini-DFlash2
- Modelo de comparación: https://huggingface.co/nokeepai/Inkling-2-Mini-Unbound-v3-oQ8e-mtp
- Modelo base original de la familia: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0

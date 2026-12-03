# NikaidouKori/vnbox-models

## Resumen

VNBox Unified Multi-Task Model (Q4) es un modelo compacto de clasificación de texto y etiquetado de tokens desarrollado por NikaidouKori para VNBox, un gestor nativo de novelas visuales para Windows escrito en Rust y GPUI. Sustituye a dos modelos ONNX INT8 previos (`name_extractor` y `save_finder`) por un único backbone compartido con dos cabezas ligeras, reduciendo el tamaño un 75% (de 74,64 MB a 18,24 MB) y eliminando la dependencia de `DirectML.dll`.

El modelo parte de `intfloat/multilingual-e5-small` (BERT de 12 capas, hidden 384) y lo adapta a dos tareas concretas: extracción de títulos de juegos a partir de nombres de archivo, carpetas y ejecutables desordenados, y ranking de directorios candidatos para localizar el directorio real de partidas guardadas. Con 27,28 millones de parámetros y cuantización de 4 bits, está pensado para ejecutarse en CPU de Windows con latencias de decenas de milisegundos.

Su relevancia radica en el enfoque de ingeniería: un único modelo multi-tarea, cuantizado a 4 bits, con vocabulario podado a 43.655 tokens (cubriendo kana japonés, ideogramas CJK y símbolos habituales de novelas visuales) y sin tokens `<unk>` en los conjuntos de evaluación. Es un ejemplo de destilación de tareas específicas sobre un encoder multilingüe pequeño para un dominio muy concreto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder BERT (12 capas, hidden 384), basado en intfloat/multilingual-e5-small, con dos cabezas: `token_classifier` Linear(384, 5) y `pooler` tanh(Linear(384, 384)) + `seq_classifier` Linear(384, 2) |
| Parametros totales | 27.279.239 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 160 tokens para extracción de títulos; 176 tokens para ranking de directorios de guardado |
| Tipos de cuantizacion | 4 bits (`MatMulNBits` / `GatherBlockQuantized` en ORT; `Q4_0` / `Q4_K` en GGUF) |
| Idiomas soportados | zh, ja, en |
| Licencia | Apache 2.0 |
| Formato de pesos | ORT (18,24 MB), GGUF v3 (15,15 MB), tokenizer.json (2,91 MB) |

## Arquitectura y entrenamiento

El modelo reutiliza el backbone de `intfloat/multilingual-e5-small`, un BERT de 12 capas con dimensión oculta 384, al que se le aplica una factorización SVD-128 de los embeddings de palabra: `Embedding(43.655, 128) → Linear(128, 384)`. El vocabulario se poda a 43.655 tokens, cubriendo kana japonés completo, ideogramas CJK unificados y símbolos comunes de novelas visuales, con cero tokens `<unk>` en los conjuntos de evaluación.

Sobre el backbone se añaden dos cabezas: `token_classifier` Linear(384, 5) para etiquetado de secuencias BIOES con decodificación Viterbi restringida (extracción de títulos), y un `pooler` con activación tanh seguido de `seq_classifier` Linear(384, 2) para el ranking cross-encoder de directorios de guardado. Los datos de entrenamiento provienen de VNDB (base de datos de novelas visuales) y del manifiesto de Ludusavi. No se especifica el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron técnicas de RLHF o DPO (no disponible). La conversión de GGUF a ORT es sin pérdida: el grafo `.ort` reproduce los pesos GGUF con error máximo de 2,9e-6 en `token_logits` y 4,8e-7 en `seq_logits` frente a una referencia en float64.

## Capacidades

- Extracción de títulos de juegos mediante etiquetado de secuencias BIOES con decodificación Viterbi restringida, a partir de nombres de archivo, carpetas y ejecutables desordenados.
- Ranking de directorios candidatos de partidas guardadas mediante cross-encoder que puntúa cada directorio contra los metadatos del juego.
- Clasificación de texto multilingüe en chino, japonés e inglés.
- Procesamiento de entradas de hasta 160 tokens (títulos) y 176 tokens (ranking de guardados).
- Inferencia en CPU de Windows sin dependencias externas (sin `DirectML.dll`).
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni modo thinking: es un modelo discriminativo de dos tareas, no generativo.

## Casos de uso

- Gestión de bibliotecas de novelas visuales: el modelo extrae el título limpio de un juego a partir de nombres de carpeta y ejecutables desordenados, integrándose en el gestor VNBox para catalogar automáticamente la biblioteca del usuario.
- Localización automática de partidas guardadas: el cross-encoder puntúa directorios candidatos contra los metadatos del juego para identificar el directorio real de guardado, útil en herramientas de backup o sincronización de saves.
- Herramientas de preservación y backup: pipelines que necesitan identificar y respaldar los directorios de guardado correctos de cada novela visual sin intervención manual.
- Sincronización entre dispositivos: al detectar el directorio de guardado correcto, se puede sincronizar solo esa carpeta entre máquinas, evitando copiar directorios irrelevantes.
- Preprocesamiento de datasets de novelas visuales: extracción y normalización de títulos para construir catálogos alineados con VNDB.
- Aplicaciones de escritorio ligeras: cualquier herramienta nativa de Windows que necesite clasificación de texto y etiquetado de secuencias con latencias de decenas de milisegundos en CPU, sin GPU ni DLLs externas.
- Filtrado y deduplicación de entradas: el etiquetado BIOES permite separar título de ruido (versión, idioma, grupo, extensión) en nombres de archivo de releases.

## Benchmarks y rendimiento

| Tarea | Métrica | Resultado |
|---|---|---|
| Extracción de títulos | Exact match (3.163 títulos no vistos) | 99,84% |
| Extracción de títulos | Suite de estrés | 25/25 |
| Ranking de guardados, metadatos scrapeados | Hit@1 / Hit@3 | 98,06% / 100% |
| Ranking de guardados, importación reciente | Hit@1 / Hit@3 | 93,61% / 97,22% |
| Latencia | 1 título / 31 candidatos de guardado | ~18–25 ms / ~0,43–0,56 s |

Los benchmarks se midieron en CPU de Windows. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible, ya que el modelo no está orientado a esas tareas.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica; el modelo está diseñado para ejecutarse en CPU. El fichero ORT ocupa 18,24 MB y el GGUF 15,15 MB, por lo que la memoria RAM necesaria es mínima (del orden de decenas de MB incluyendo tokenizador y runtime).
- GPU recomendadas: no requiere GPU. Funciona en CPU de Windows con ONNX Runtime 1.31.1 (build mínimo, enlazado estáticamente).
- Cabe en cualquier equipo consumer: el cuello de botella es la CPU, no la VRAM. No se especifican requisitos mínimos de CPU.
- Opciones de despliegue: ONNX Runtime (formato `.ort`), y GGUF v3 como pesos fuente convertibles a ORT mediante `model/vn_model/scripts/export_onnx.py`. No se menciona soporte para vLLM, llama.cpp u Ollama (el modelo es discriminativo, no generativo).
- Latencia y throughput: ~18–25 ms por título y ~0,43–0,56 s para 31 candidatos de guardado en CPU de Windows.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| VNBox Unified Multi-Task (Q4) | 27,28 M | 160 / 176 tokens | Etiquetado de secuencias + ranking | Apache 2.0 | Hugging Face (GGUF + ORT) |
| intfloat/multilingual-e5-small (base) | ~118 M | 512 tokens | Embeddings multilingües | MIT | Hugging Face |
| Modelos ONNX INT8 previos de VNBox (`name_extractor` + `save_finder`) | no disponible | no disponible | Extracción de títulos + búsqueda de saves | no disponible | Solo en el repositorio VNBox |

El modelo base `multilingual-e5-small` es un encoder multilingüe de propósito general (~118 M de parámetros) pensado para embeddings y recuperación, no para estas dos tareas específicas. Los dos modelos INT8 previos de VNBox ocupaban 74,64 MB en total y requerían `DirectML.dll`; el modelo unificado es un 75% más pequeño y no necesita DLL externa. No se dispone de comparativas con otros modelos especializados en extracción de títulos o ranking de directorios de guardado.

## Limitaciones y advertencias

- El modelo es discriminativo y de dos tareas: no genera texto, no razona y no admite tool calling ni agentes.
- Las longitudes de entrada están limitadas a 160 tokens (títulos) y 176 tokens (ranking), lo que restringe su uso a nombres y metadatos cortos.
- Los idiomas soportados son zh, ja y en; no se ha validado su comportamiento en castellano ni en otras lenguas.
- Está entrenado sobre corpus de VNDB y Ludusavi, por lo que su rendimiento fuera del dominio de novelas visuales y gestión de partidas guardadas no está garantizado.
- Riesgo de alucinación no aplica en sentido generativo, pero sí puede producir etiquetas o rankings incorrectos en entradas atípicas o muy ruidosas; las métricas reportadas son sobre conjuntos de evaluación del propio autor.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base `multilingual-e5-small` se distribuye bajo licencia MIT, que debe respetarse en la redistribución.
- No se han publicado datos sobre sesgos, composición exacta del dataset de entrenamiento ni número de tokens de entrenamiento.
- El despliegue está orientado a ONNX Runtime en Windows; no se documenta soporte para otros runtimes o plataformas.

## Enlaces

- Hugging Face: https://huggingface.co/NikaidouKori/vnbox-models
- Repositorio VNBox: https://github.com/NikaidouKori/VNBox
- Scripts de entrenamiento y exportación: https://github.com/NikaidouKori/VNBox/tree/master/model/vn_model
- Modelo base: https://huggingface.co/intfloat/multilingual-e5-small
- VNDB: https://vndb.org
- Ludusavi Manifest: https://github.com/mtkennerly/ludusavi-manifest

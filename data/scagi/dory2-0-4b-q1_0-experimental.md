# ScAGI/Dory2.0-4B-Q1_0-Experimental

## Resumen

Dory2.0-4B-Q1_0-Experimental es una cuantización extrema en formato GGUF (tipo Q1_0) del modelo NVIDIA-Nemotron-Labs-Dory2.0-4B, publicado por el usuario ScAGI el 27 de diciembre de 2026. El modelo base lo desarrolla NVIDIA y tiene 4.116.202.816 parámetros. Esta variante reduce el archivo a 593.149.664 bytes (unos 566 MiB) mediante cuantización Q1_0 aplicada a 468 tensores, conservando 306 tensores en FP32 sin modificar, lo que da una media efectiva de 1,1528 bits por parámetro.

El interés de esta publicación es fundamentalmente negativo y metodológico: el propio autor documenta que la cuantización **falla las tres pruebas básicas de comportamiento** (aritmética elemental, memoria conversacional y una instrucción de palabra exacta), obteniendo una puntuación combinada de 0/3 frente a 3/3 de un control Q4_K_M. El modelo pasa las comprobaciones estructurales del GGUF y de carga en CPU con `llama-server`, pero no está validado para chat general ni como sustituto del modelo original.

Se trata, por tanto, de un artefacto experimental útil para reproducir el experimento y estudiar los límites de la cuantización a 1 bit, no de un modelo desplegable en producción. Requiere además un runtime que implemente la arquitectura Dory y esta ruta de cuantización concreta (se usó un fork específico de llama.cpp), sin garantía de compatibilidad con llama.cpp estándar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Dory (modelo base NVIDIA-Nemotron-Labs-Dory2.0-4B); detalles internos no disponibles en la información proporcionada |
| Parametros totales | 4.116.202.816 |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No validada para esta cuantización; las pruebas se hicieron con contexto de 2.048 tokens |
| Tipos de cuantizacion | Q1_0 (468 tensores) con 306 tensores retenidos en FP32; 1,1528 bits por parámetro efectivos en el archivo completo |
| Idiomas soportados | Inglés (en) |
| Licencia | OpenMDW-1.1 (etiquetada como "other" en el Hub, con enlace a openmdw.ai/license/1-1/) |
| Formato de pesos | GGUF (llama.cpp) |
| Tamaño del archivo | 593.149.664 bytes (SHA-256: b03c508286efd5320f759b9445bffe39c381ac46f994d4285940a17cd83effc2) |
| Modelo base | nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-GGUF (revisión a08b6fd522cfca5b2a5d63cb075073da944125c9, archivo BF16 de 8.243.634.912 bytes) |
| Librería / runtime | llama.cpp (fork shan18/llama.cpp, rama nemotron-academia) |

## Arquitectura y entrenamiento

La información disponible no describe la arquitectura interna del modelo base más allá de su nombre comercial (Dory, de NVIDIA Nemotron Labs) y del hecho de que el runtime empleado implementa una "arquitectura Dory" específica con su propia ruta de cuantización. No se proporcionan datos sobre tipo de transformer, mecanismo de atención, número de capas, dimensión oculta ni si incorpora componentes recurrentes o híbridos. Tampoco hay información sobre el dataset de entrenamiento, número de tokens, composición, ni sobre si se aplicaron técnicas de alineamiento como RLHF o DPO.

Lo que sí está documentado es el proceso de cuantización: se partió del GGUF BF16 oficial de NVIDIA (8,24 GB) y se aplicó el cuantizador de llama.cpp con las opciones `--pure --max-buffer-size 128`, tipo de salida Q1_0 y dos hilos de CPU. Se cuantizaron 468 tensores a Q1_0 y se preservaron 306 tensores en FP32 sin cambios. Los valores de escala de cuantización (32.144.896 en total) se reportan como finitos y no negativos. No se realizó reentrenamiento ni recuperación de calidad, y el autor no reclama ninguna.

La validación se ejecutó en Windows con dos hilos de CPU, cero capas en GPU, dos bucles recurrentes, contexto de 2.048, semilla 42, temperatura 0 y un límite de 16 tokens por respuesta. Las tres pruebas de comportamiento (aritmética esperando "42", memoria conversacional esperando "apricot", instrucción de palabra exacta esperando "amber") fallaron las tres, agotando el límite de 16 tokens con salida repetitiva sin sentido. El control Q4_K_M pasó las tres.

## Capacidades

- Generación de texto: nominalmente sí (pipeline text-generation, etiqueta conversational), pero **no demostrada** en esta cuantización; las pruebas básicas fallan.
- Razonamiento y aritmética: falla la prueba básica de aritmética elemental (se esperaba 42).
- Memoria conversacional: falla la prueba de recordar una palabra previa ("apricot").
- Seguimiento de instrucciones exactas: falla la instrucción de emitir una palabra concreta ("amber").
- Tool calling / function calling: no disponible en la información proporcionada.
- Agentes y razonamiento multi-paso: no disponible; no validado.
- Multilingüe: solo inglés declarado; no hay evaluación de otros idiomas.
- Capacidades especiales (modo thinking, visión, audio): no disponible.
- Carga estructural y en CPU: verificada (GGUF válido, `llama-server` arranca y responde `/health`).

## Casos de uso

- Reproducción del experimento de cuantización: el caso de uso principal y explícito es inspeccionar o replicar este fallo de cuantización Q1_0, verificando hashes, inventario de tensores y resultados de las pruebas con el runtime fijado.
- Estudio de límites de compresión a ~1 bit por parámetro: sirve como evidencia empírica de que Q1_0 con 306 tensores en FP32 degrada gravemente el comportamiento en modelos de 4B, útil para investigar umbrales mínimos de bits por parámetro.
- Validación de pipelines de cuantización: el manifiesto de origen (`source_manifest.json`), el recibo de validación (`validation_receipt.json`) y las identidades SHA-256 permiten auditar herramientas de cuantización y comparar variantes (Q1_0 frente a Q4_K_M) en un entorno controlado.
- Pruebas de compatibilidad de runtimes: permite comprobar si un fork o implementación de llama.cpp soporta correctamente la arquitectura Dory y la ruta Q1_0, detectando si el runtime carga el archivo y responde sin errores estructurales.
- Docencia y formación sobre cuantización: ejemplo documentado de por qué la validez del archivo y la carga correcta no implican calidad de generación, con una tabla de resultados reproducible.
- Banco de pruebas de "sanity checks": las tres sondas sintéticas (aritmética, memoria, instrucción exacta) con límite de 16 tokens pueden reutilizarse como plantilla de verificación rápida antes de publicar cuantizaciones.
- No es adecuado para chat general, atención al cliente, generación de código, agentes ni ninguna aplicación en producción, según el propio autor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) para esta cuantización. Los únicos datos disponibles son las tres sondas sintéticas de comportamiento:

| Prueba | Resultado Q1_0 | Resultado control Q4_K_M |
|---|---|---|
| Estructura GGUF e inventario de tensores | Pass | Pass |
| Escalas de cuantización finitas y no negativas | Pass | Pass |
| 306 tensores FP32 sin cambios | Pass | Pass |
| Carga en CPU con `llama-server` y `/health` | Pass | Pass |
| Aritmética básica (esperado: 42) | Fail | Pass |
| Memoria conversacional (esperado: apricot) | Fail | Pass |
| Instrucción de palabra exacta (esperado: amber) | Fail | Pass |
| Puntuación combinada | 0/3 (índice 0) | 3/3 (índice 100) |

El autor advierte explícitamente de que este ordenamiento se basa solo en tres comprobaciones sintéticas y no constituye una clasificación de calidad general, inteligencia ni rendimiento. No se realizó evaluación amplia de calidad, ni inferencia en GPU, ni evaluación de contexto largo. No se presentan resultados del checkpoint BF16 como si fueran de Q1_0.

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo pesa unos 566 MiB (593.149.664 bytes), por lo que en teoría cabría en cualquier GPU con ~1 GB libre, aunque no se ha establecido la inferencia en GPU para esta variante.
- GPU recomendadas: no disponibles; la validación se hizo íntegramente en CPU con dos hilos y cero capas descargadas a GPU.
- Cabe en GPU de consumo: por tamaño de archivo sí (cualquier GPU moderna), pero la compatibilidad del runtime con la arquitectura Dory y la ruta Q1_0 no está garantizada en GPUs ni en motores estándar.
- Opciones de despliegue: `llama-server` del fork shan18/llama.cpp (rama nemotron-academia, revisión c7a2009584dce855eb7dece379010e89f1ceb521). No se implica compatibilidad con llama.cpp estándar, LM Studio ni otras interfaces. No se incluye binario de runtime en el repositorio.
- Latencia y throughput: no disponibles; el autor indica que las diferencias de tiempo y caché de tokens del recibo bruto no se usan para reclamar mejoras de velocidad.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Estado / notas |
|---|---|---|---|---|---|
| ScAGI/Dory2.0-4B-Q1_0-Experimental (este) | 4.116.202.816 | No validado (pruebas a 2.048) | GGUF Q1_0 + FP32 | OpenMDW-1.1 | Experimental; falla 3/3 sanity checks; ~566 MiB |
| nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-GGUF (BF16) | ~4,1B | No disponible | GGUF BF16 | OpenMDW-1.1 | Modelo base oficial; 8.243.634.912 bytes |
| Control Q4_K_M del mismo modelo base | ~4,1B | No disponible | GGUF Q4_K_M | OpenMDW-1.1 | Pasa 3/3 sanity checks; referencia de calidad en la validación |

No se dispone de datos comparativos con otros modelos de 4B de la misma categoría (contexto, benchmarks, licencia) en la información proporcionada.

## Limitaciones y advertencias

- La cuantización falla las tres pruebas básicas de comportamiento: salida repetitiva y sin sentido en aritmética, memoria conversacional e instrucción de palabra exacta. No debe usarse como modelo de chat general ni como sustituto del original.
- No hay recuperación de calidad ni reentrenamiento; el autor no reclama que la compresión preserve calidad.
- Los benchmarks, la validación de longitud de contexto y las capacidades del modelo original de NVIDIA no están establecidos para esta variante.
- No se ha evaluado la inferencia en GPU ni el contexto largo.
- Requiere un runtime que implemente la arquitectura Dory y la ruta Q1_0; la compatibilidad con llama.cpp estándar, LM Studio u otras interfaces no está garantizada.
- El conjunto de pruebas es de solo tres sondas sintéticas con límite de 16 tokens; no es un benchmark ni una estimación de precisión amplia.
- Solo inglés declarado; no hay evaluación multilingüe.
- Riesgo de alucinación y sesgos: no evaluados; dado el fallo de las pruebas básicas, el riesgo de salidas incoherentes es alto.
- Licencia OpenMDW-1.1 (etiquetada como "other" en el Hub): deben revisarse los términos en openmdw.ai/license/1-1/ antes de cualquier uso comercial.
- El archivo validado localmente tenía sufijo `.part`; la identidad de contenido se define por el tamaño en bytes y el SHA-256 indicados.
- No se incluye binario de runtime en el repositorio.

## Enlaces

- Hugging Face (este modelo): https://huggingface.co/ScAGI/Dory2.0-4B-Q1_0-Experimental
- Modelo base GGUF en el Hub: https://huggingface.co/nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-GGUF/tree/a08b6fd522cfca5b2a5d63cb075073da944125c9
- Modelo base BF16 (referencia upstream): https://huggingface.co/nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16/tree/d6a003a0790b0bf3b9b03a3b3f9e452b4b50d5be
- Fork de llama.cpp usado: https://github.com/shan18/llama.cpp/tree/c7a2009584dce855eb7dece379010e89f1ceb521
- Licencia OpenMDW-1.1: https://openmdw.ai/license/1-1/

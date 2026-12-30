# ProprietaryLegal/Volta-12X-AmPLIfy-Inkling-2-Small-NVFP4-12xV100-SXM2-PP3xTP4

## Resumen

Volta-12X-AmPLIfy-Inkling-2-Small-NVFP4-12xV100-SXM2-PP3xTP4 es un empaquetado de pesos y motor de inferencia publicado por el autor ProprietaryLegal (PLI Labs, Nick Mermiges) que permite ejecutar una cuantización NVFP4 del modelo Inkling 2 Small (base: btbtyler09/Inkling-2-Small-NVFP4) sobre doce tarjetas Tesla V100-SXM2 de 32 GB. El modelo subyacente es un transformer de arquitectura MoE (Mixture of Experts) con decodificación especulativa ("speculative-decoding" y "drafter" en la documentación).

El problema que resuelve es la incompatibilidad entre las cuantizaciones NVFP4 y las GPU Volta (SM70): el repo proporciona kernels CUDA específicos, un reparto de capas en paralelo (PP3 x TP4, tres grupos de cuatro V100 unidos por NVLink) y un formato de pesos propietario que no se puede abrir con Transformers estándar. Incluye además programas de conversión y calibración locales.

Es relevante ahora porque demuestra ejecución práctica de un MoE cuantizado a NVFP4 en hardware Volta descatalogado para IA moderna, con mediciones de rendimiento (más de 500 tokens/s en generación de código a ventana 1K) y contextos de hasta 252K tokens. La licencia declarada es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (transformer con mixture of experts) y decodificacion especulativa con drafter |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | hasta 252.000 tokens medidos en generacion; prompts probados hasta 420K tokens |
| Tipos de cuantizacion | NVFP4 en pesos de expertos; matrices densas calibradas en 8 y 9 bits |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | formato propietario del motor (packs denominados "pack" y "pack-89"), no compatible con Transformers; SHA256SUMS para verificacion |

## Arquitectura y entrenamiento

El componente principal es Inkling 2 Small en su variante cuantizada NVFP4 (base: btbtyler09/Inkling-2-Small-NVFP4), un modelo MoE con dos etapas de cuantizacion: NVFP4 para los expertos y matrices densas calibradas en 8 y 9 bits en el directorio `pack-89`, que incluye "cuatro pequeños shards de ranking". El empaquetado añade un drafter para decodificación especulativa y organiza los pesos en un layout específico para Volta (SM70) que leen los kernels CUDA del motor.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO. Sí se documenta un proceso de calibración local (los programas de conversión y calibración se distribuyen en el repo), y se advierte que una calibración distinta puede producir bytes diferentes a los publicados.

## Capacidades

- Generación de texto en varios dominios medidos: prosa, texto legal, código y razonamiento (columnas "Prose", "Law", "Code", "Reasoning").
- Modo de razonamiento activable por petición (en las pruebas se activó solo en la columna de razonamiento).
- Generación de código medida en varias tareas: clase Python con tests unitarios, esquema SQL con consultas, script Python y función Rust.
- Decodificación especulativa mediante drafter incluido (se documentan dos reparaciones al drafter entre el 26 y el 29 de diciembre de 2026).
- Procesamiento de contexto largo: prompts de lectura de hasta 420K tokens y generación con ventanas de 251.893 tokens.
- Soporte de conversaciones multi-turno de hasta cuatro chats concurrentes.
- No se documentan capacidades de visión (el autor indica explícitamente que omitió el procesamiento de imágenes), audio, tool calling ni function calling.

## Casos de uso

- Atención con contexto largo: el servidor del repo lee prompts de hasta 420K tokens, lo que permite alimentar contratos, expedientes o repositorios completos y hacer preguntas sobre ellos sin trocear el documento.
- Generación de código en repositorios grandes: con ventanas medidas de 251.893 tokens y velocidades de 290 tokens/s en código (T=1), el modelo puede resolver tareas como escribir una clase Python con sus tests unitarios o un esquema SQL con consultas en una sola pasada sobre el código existente.
- Redacción jurídica asistida: la columna "Law" mantiene entre 250 y 327 tokens/s incluso a 252K de contexto, adecuada para revisar cláusulas o redactar escritos largos con estilo consistente.
- Razonamiento en cadena: el modo de razonamiento a 1K de contexto alcanza 413,7 tokens/s (T=0) y 320,2 tokens/s (T=1) a 252K, útil para tareas analíticas multi-paso.
- Servidor de inferencia multiusuario: las pruebas con cuatro chats concurrentes de código (Python, SQL, Rust) validan el despliegue como servicio loopback con `scripts/bench.sh` y parada con `scripts/stop.sh`.
- Recuperación de hardware antiguo: el empaquetado permite reutilizar doce V100-SXM2 de 32 GB con NVLink para servir un MoE cuantizado, evitando la compra de GPU modernas cuando ya existe ese inventario.
- Calibración y cuantización propia: el repo distribuye conversión y calibración para adaptar los pesos NVFP4 a distintas configuraciones de memoria de las V100.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. El autor publica mediciones de velocidad del servidor (tokens de salida por segundo, media tras el primer fragmento, límite de 500 tokens por respuesta) del 26 de diciembre de 2026, sobre doce V100-SXM2 ejecutando tres grupos NVLink de cuatro tarjetas:

| Tokens de apertura | Temperatura | Prosa | Derecho | Código | Razonamiento |
|---|---|---|---|---|---|
| 1.024 | 0 | 277,2 | 327,0 | 509,9 | 413,7 |
| 1.024 | 1 | 274,9 | 327,0 | 488,6 | 387,1 |
| 61.440 | 0 | 267,6 | 296,6 | 332,1 | 360,8 |
| 61.440 | 1 | 256,7 | 282,6 | 302,7 | 346,5 |
| 127.642 | 0 | 256,2 | 277,0 | 383,0 | 370,2 |
| 127.642 | 1 | 242,4 | 281,1 | 313,8 | 347,9 |
| 251.893 | 0 | 232,9 | 271,4 | 289,6 | 321,1 |
| 251.893 | 1 | 218,1 | 250,5 | 290,5 | 320,2 |

## Requisitos de hardware

- Doce tarjetas Tesla V100-SXM2 de 32 GB, organizadas en tres grupos NVLink de cuatro tarjetas (PP3 x TP4). Los grupos entre sí se comunican por PCIe.
- CPU x86-64 con Linux; memoria de host disponible de al menos 130 GiB.
- Almacenamiento libre de aproximadamente 400 GB; el repo Hugging Face ocupa 354,0 GB (594 ficheros).
- No cabe en GPU de consumo: el tamaño de despliegue (más de 350 GB de pesos y doce tarjetas) es incompatible con RTX 4090, 3090 o similares, que además no son SM70.
- Opción de despliegue: únicamente el motor propio del repo (clonado desde GitHub, con `scripts/install.sh`, `scripts/bench.sh` y `scripts/stop.sh`). No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI.
- Configuración de pruebas: grupo de entrada a 185 W con memoria a 1.053 MHz; grupo intermedio a 185 W y 877 MHz; grupo de salida a 200 W y 1.053 MHz. Rendimiento: entre 218 y 510 tokens/s según dominio y contexto.
- Latencia: no disponible de forma desagregada; el autor mide la media tras el primer fragmento de la respuesta en streaming.

## Comparativa con modelos similares

No se dispone de modelos comparables documentados en la información proporcionada. La comparación natural sería con una cuantización estándar GGUF o con el modelo base btbtyler09/Inkling-2-Small-NVFP4 sin reparto para doce V100, pero no hay datos de rendimiento de esas variantes en la información disponible.

## Limitaciones y advertencias

- Los ficheros no se pueden abrir como un checkpoint ordinario de Transformers: requieren el motor del repo enlazado.
- No se incluye procesamiento de imágenes; las capacidades son solo de texto.
- Los pesos están en un layout específico para Volta (SM70) y solo se han probado en una máquina y con doce V100-SXM2; no hay pruebas en otras configuraciones.
- Una calibración local puede producir bytes distintos de los medidos, por lo que el rendimiento publicado no está garantizado tras recalibrar.
- El tipo de cuantización NVFP4 y el reparto PP3 x TP4 condicionan la precisión; no se han publicado evaluaciones de calidad (benchmarks de razonamiento o código) que permitan cuantificar la pérdida.
- Riesgo de alucinación: no documentado; al ser un modelo de solo texto sin benchmarks publicados, la fiabilidad en dominios legales o de código no está validada por mediciones independientes.
- Idiomas soportados no disponibles: no consta evaluación multilingüe; las pruebas publicadas solo cubren inglés, inferido del contenido de las tareas descritas.
- Restricciones de licencia: Apache 2.0 en el empaquetado; el autor no documenta restricciones adicionales, aunque la licencia del modelo base cuantizado no consta de forma independiente en la información disponible.
- El título del repo menciona explícitamente "AmPLIfy" y la página del autor la denomina "V100 Megaspeed Honeypot": conviene revisar el propósito del nombre antes de desplegarlo en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ProprietaryLegal/Volta-12X-AmPLIfy-Inkling-2-Small-NVFP4-12xV100-SXM2-PP3xTP4
- Checksum: https://huggingface.co/ProprietaryLegal/Volta-12X-AmPLIfy-Inkling-2-Small-NVFP4-12xV100-SXM2-PP3xTP4/blob/main/SHA256SUMS
- Repositorio del motor y servidor: https://github.com/ProprietaryLegal/V100-MegaSpeed-Honeypot-V-12-Inkling-2-Small-NVFP4-12x32GB-PP3xTP4
- Diseño de kernels CUDA: https://github.com/ProprietaryLegal/V100-MegaSpeed-Honeypot-V-12-Inkling-2-Small-NVFP4-12x32GB-PP3xTP4/blob/main/docs/design.md
- Requisitos de ejecución y orden de tarjetas: https://github.com/ProprietaryLegal/V100-MegaSpeed-Honeypot-V-12-Inkling-2-Small-NVFP4-12x32GB-PP3xTP4/blob/main/RUNNING.md
- Conversión y calibración: https://github.com/ProprietaryLegal/V100-MegaSpeed-Honeypot-V-12-Inkling-2-Small-NVFP4-12x32GB-PP3xTP4/blob/main/RUNNING.md#convert-from-the-original-checkpoint
- Herramienta de descarga: https://github.com/ProprietaryLegal/V100-MegaSpeed-Honeypot-V-12-Inkling-2-Small-NVFP4-12x32GB-PP3xTP4/blob/main/tools/model.py
- Web del autor (PLI Labs): https://proprietarylegal.com/labs.html
- Builds para V100: https://proprietarylegal.com/v100-builds.html
- Modelo base: btbtyler09/Inkling-2-Small-NVFP4 (sin URL directa en la información proporcionada)

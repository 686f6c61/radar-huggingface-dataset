# willyb23/Muse-Glimmer-1.5-30B-RTX-5090-vLLM

## Resumen

Muse Glimmer 1.5 30B RTX 5090 vLLM es una receta de despliegue publicada por el usuario willyb23, no un modelo de pesos originales: empaqueta un Dockerfile, dos parches y pruebas para ejecutar los pesos NVFP4 de Meta (Muse-Glimmer-1.5-30B-NVFP4) junto con su modelo borrador (Muse-Glimmer-1.5-30B-NVFP4-assistant) sobre una única GPU NVIDIA RTX 5090 de 32 GB con vLLM, orientada a agentes de programación.

El valor diferencial está en la decodificación especulativa con el borrador DFlash-2 de Meta, que en las mediciones del autor eleva la generación de código de 83 a 296-310 tokens por segundo en una sola petición, y permite servir hasta ocho peticiones simultáneas con un total de 675-692 tok/s. Además activa una ventana de contexto de 262.144 tokens gracias a una caché cuantizada en 4 bits (`nvfp4_swa_fp8`), frente a los 38K de contexto que el autor reporta con caché BF16 cuando la velocidad importa.

Es relevante para desarrolladores que necesitan desplegar un modelo multimodal de 30B con capacidades de agente (tool calling, JSON schema, cuatro niveles de esfuerzo de razonamiento) en hardware de consumo Blackwell, sin infraestructura de servidor. El repositorio no contiene una segunda copia de los pesos: solo la configuración y los parches para vLLM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (detalles no disponibles); cuantizacion NVFP4 de Meta; decodificacion especulativa con borrador DFlash-2 |
| Parametros totales | 30B (segun la denominacion del modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | 262.144 tokens (con caché cuantizada `nvfp4_swa_fp8`) |
| Tipos de cuantizacion | NVFP4 (pesos, publicados por Meta); caché KV en cuatro bits (`nvfp4_swa_fp8`) o BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Pesos NVFP4 del modelo base (formato de fichero no especificado en la informacion disponible); receta en Dockerfile para vLLM |

## Arquitectura y entrenamiento

No se proporciona informacion sobre la arquitectura interna del modelo base ni sobre el dataset o el proceso de entrenamiento (pre-entrenamiento, RLHF, DPO). La informacion disponible se refiere exclusivamente a la configuración de inferencia: el modelo base usa pesos NVFP4 cuantizados en cuatro bits publicados por Meta, y se acompaña de un modelo borrador específico (`Muse-Glimmer-1.5-30B-NVFP4-assistant`) que implementa la técnica DFlash-2 de decodificación especulativa, proponiendo hasta 15 tokens por paso con un valor configurable de `num_speculative_tokens` (el autor recomienda 11 por defecto y 8 para cargas con varias peticiones concurrentes).

La innovación técnica de esta receta reside en tres ajustes de inferencia: el uso del borrador con 11 tokens especulativos, la caché KV cuantizada a cuatro bits que habilita el contexto de 262K y reduce el consumo de memoria, y el tamaño mínimo de chunk de prompt (2.048 tokens), ya que el autor comprueba que chunks de 4.096 y 8.192 no mejoran el rendimiento de lectura (en torno a 8.000 tok/s) y sí consumen más memoria. El parche `patches/0002` corrige además un comportamiento de `response_format` con JSON schema que se ignoraba en la versión de vLLM usada.

## Capacidades

- Generación de texto con cuatro niveles de esfuerzo de razonamiento configurables (`reasoning_effort`: low, medium, high, xhigh), con modo de pensamiento activado por defecto mediante etiquetas think.
- Comprensión de imagen y texto (`image-text-to-text`).
- Tool calling y function calling.
- Salida estructurada con JSON schema (habilitada mediante parche sobre vLLM).
- Razonamiento de varios pasos orientado a agentes: lectura de un módulo, corrección y ejecución de pruebas en tareas de repositorio de 38K tokens con tres herramientas.
- Capacidad de agente en paralelo: hasta cuatro agentes simultáneos servidos sobre una sola GPU.
- Recuperación de información en contextos largos: el autor reporta 30 aciertos sobre 30 al buscar una línea en listas de 7K a 95K tokens.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Agentes de programación autónomos sobre repositorios medianos: con 262K tokens de contexto el modelo puede cargar un repositorio de 38K tokens junto con tres herramientas y completar ciclos de leer módulo, editar y ejecutar tests en 3,7-3,9 segundos por tarea, lo que lo hace viable para iteraciones rápidas dentro de un bucle de agente.
- Asistentes de código en IDE para desarrolladores individuales: la velocidad de 296-310 tok/s en generación de una sola petición reduce la latencia percibida en autocompletado y generación de funciones completas en un escritorio con GPU de consumo.
- Generación estructurada en pipelines de backend: con tool calling y JSON schema operativo, el modelo puede extraer datos de documentos con imágenes y devolver objetos JSON validados contra un esquema, integrándose como un nodo de un pipeline de ingesta.
- Análisis de documentos largos con información visual: la combinación de ventana de 262K tokens, cuantización de caché a cuatro bits y capacidad image-text-to-text permite procesar informes extensos con tablas o gráficos sin troceado agresivo.
- Servicio multiusuario de bajo coste: el autor mide 675-692 tok/s agregados con ocho peticiones simultáneas y 517-521 tok/s con cuatro, suficiente para un pequeño equipo de desarrolladores compartiendo una sola RTX 5090.
- Automatización de razonamiento con control de coste: los cuatro niveles de `reasoning_effort` permiten degradar tareas sencillas a esfuerzo bajo y reservar el alto para tareas de corrección complejas, ajustando el gasto de tokens por consulta.
- Búsqueda y recuperación en listas muy largas: la ventana extendida y los resultados reportados (30 de 30 aciertos en listas de hasta 95K tokens) son relevantes para tareas de extracción exacta en laboratorios y extracción de datos estructurados a gran escala.

## Benchmarks y rendimiento

Resultados reportados por el autor del repositorio el 2026-12-19 sobre una RTX 5090 con undervolting a 425 W (de serie 575 W), temperatura 0 en las pruebas de una petición y temperatura 1 en las de varias peticiones. Los resultados con borrador desactivado usan la misma imagen y el mismo modelo con caché BF16.

| Prueba | Sin borrador | Con esta receta |
|---|---|---|
| Escritura de código, una petición | 83 tok/s | 296-310 tok/s |
| Escritura de prosa, una petición | 83 tok/s | 164-167 tok/s |
| Cuatro peticiones simultáneas (total) | no disponible | 517-521 tok/s |
| Ocho peticiones simultáneas (total) | no disponible | 675-692 tok/s |
| GSM8K (500 preguntas) | 98,0 % | 97,6 % |
| MMLU-Pro (300 preguntas) | 82,3 % | 83,3 % |
| Búsqueda de una línea en listas de 7K-95K tokens (30 casos) | no disponible | 30 correctos |

El autor indica que las diferencias en los dos benchmarks están dentro del azar (p = 0,69 en ambos).

Rendimiento por longitud de entrada, comparando con las cifras publicadas por Meta (el autor advierte que los textos de prueba difieren y que su tarjeta está limitada a 425 W mientras Meta no declara su límite de consumo, por lo que debe leerse como orientación):

| Entrada | Meta escritura | Receta T=0 | Receta T=1 | Meta lectura | Receta lectura |
|---|---|---|---|---|---|
| 128 tokens | 259 tok/s | 243 | 193 | no disponible | no disponible |
| 8K | 246 tok/s | 262 | 198 | 11.600 tok/s | 8.600 |
| 32K | 227 tok/s | 276 | 188 | 10.000 tok/s | 7.700 |
| 128K | 162 tok/s | 199 | 179 | 6.800 tok/s | 5.400 |

Como agente de programación (38K tokens de repositorio en contexto, tres herramientas, esfuerzo de razonamiento alto):

| Metrica | Un agente | Cuatro agentes simultáneos |
|---|---|---|
| Segundos por tarea | 3,7-3,9 s | 4,9-5,2 s |
| Espera antes de cada paso | 0,14-0,15 s | 0,18-0,19 s |
| Velocidad de escritura por agente | 295-361 tok/s | 208-232 tok/s |

Las 60 tareas completadas pasaron, repartidas en tres arranques distintos.

## Requisitos de hardware

- VRAM: aproximadamente 28,4 GiB de los 32 GB de la RTX 5090 con la configuración por defecto (contexto, caché y borrador activados).
- GPU: la receta está pensada y medida para una única NVIDIA RTX 5090 (arquitectura Blackwell, soporte NVFP4). Otros modelos Blackwell no se han probado en la información disponible. GPUs sin soporte nativo de NVFP4 (Ampere, Ada, Hopper) no son compatibles con estos pesos sin conversión.
- No cabe una segunda copia del modelo ni un segundo modelo en la misma tarjeta; sí es compatible con mantener un escritorio gráfico en uso.
- Contenedor Docker con `--shm-size 8g`, volumen de caché persistente (`glimmer-cache`) y montaje de los pesos en solo lectura.
- Servidor vLLM expuesto en `127.0.0.1:8000`.
- Primer arranque: unos cinco minutos de compilación de kernels de GPU; arranques posteriores de uno a dos minutos gracias al volumen de caché.
- Consumo medido: 422 W de media bajo carga con undervolting a 425 W y temperatura sostenida igual o inferior a 58 °C.
- Muestreo recomendado por Meta: `temperature 1.0`, `top_p 0.95`, `top_k 64`.
- Decodificación especulativa: 11 tokens (`num_speculative_tokens`) es el valor equilibrado; con 15, 11 y 8 tokens el autor mide 293, 296 y 263 tok/s en una petición y 625, 675-692 y 773 tok/s agregados con ocho peticiones. Para servirmuchas peticiones simultáneas recomienda bajar a 8.
- No usa llama.cpp ni Ollama: la receta es exclusiva de vLLM.

## Comparativa con modelos similares

| Aspecto | Esta receta (vLLM) | Muse Glimmer 1.5-30B (pesos NVFP4 de Meta) | JMNI-Labs Flare |
|---|---|---|---|
| Que es | Dockerfile, dos parches y pruebas para vLLM | Pesos cuantizados y borrador del modelo base | Otro empaquetado de los mismos pesos, con carga especulativa propia |
| Servidor | vLLM | No es un servidor | No declarado en la información disponible |
| Escritura de código | 296-310 tok/s (una petición, T=0) | 259 tok/s a 128 tokens de entrada (promedio de Meta) | Mediana de 320,9 tok/s en su prueba de código |
| Lectura de 128K | 5.400 tok/s | 6.800 tok/s | 7.009 tok/s |
| Ventana disponible | 262.144 tokens | 262.144 tokens | Hasta 1,79M tokens según la información de su página |
| Licencia | Apache 2.0 | No especificada en la información disponible | No especificada en la información disponible |
| Soporte de tool calling y JSON schema | Habilitado, con parche `0002` | Depende del servidor | Depende del servidor |

El autor reconoce explícitamente que su receta no es la más rápida publicada y que suyo es el caso de quienes prefieren mantenerse en vLLM.

## Limitaciones y advertencias

- El repositorio no contiene una segunda copia de los pesos: es necesario descargar en revisiones concretas `meta-models/Muse-Glimmer-1.5-30B-NVFP4` (10be8b0abc62ea899ac715f7d9ad29517b203604) y `meta-models/Muse-Glimmer-1.5-30B-NVFP4-assistant` (29586efd3008f8df8f0c6fd573ec283e3cd85e43). Sin los pesos y el borrador la receta no funciona.
- Una versión de vLLM presenta un fallo por el cual `response_format` con JSON schema se ignoraba; solo queda resuelto aplicando `patches/0002`. Si se actualiza vLLM, los parches pueden dejar de aplicar.
- Las mediciones del autor usan una tarjeta con undervolting a 425 W; el rendimiento puede variar con otro límite de consumo, con otros drivers o con otra configuración térmica.
- Las cifras comparadas con Meta no son directamente equiparables: los textos de prueba difieren y Meta no publica el consumo de su configuración.
- El modelo siempre piensa antes de responder y activa etiquetas think por defecto; esto consume tokens adicionales y puede ser indeseado en aplicaciones de baja latencia.
- La cuantización NVFP4 implíca una pérdida de precisión frente a pesos de mayor rango: los benchmarks del autor (97,6 % en GSM8K y 83,3 % en MMLU-Pro) sugieren un impacto pequeño, pero no hay comparación frente a los pesos sin cuantizar en la información disponible.
- No hay datos sobre idiomas soportados, sesgos conocidos ni riesgo de alucinación específico.
- El uso de 28,4 GiB sobre 32 GB deja poco margen: cualquier aumento de la ventana de contexto, del número de peticiones concurrentes o del borrador puede provocar errores de memoria.
- La licencia declarada es Apache 2.0 para el repositorio; conviene verificar la licencia de los pesos originales y del modelo borrador antes de un uso comercial, ya que no se detalla en la información disponible.

## Enlaces

- [Repositorio en Hugging Face: willyb23/Muse-Glimmer-1.5-30B-RTX-5090-vLLM](https://huggingface.co/willyb23/Muse-Glimmer-1.5-30B-RTX-5090-vLLM)
- [Modelo base: meta-models/Muse-Glimmer-1.5-30B-NVFP4](https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-NVFP4)
- [Modelo borrador: meta-models/Muse-Glimmer-1.5-30B-NVFP4-assistant](https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-NVFP4-assistant)
- [Entrada de blog de Meta sobre Muse Glimmer 1.5](https://research.meta.ai/blog/muse-glimmer-1-5)
- [Paquete alternativo: JMNI-Labs/Muse-Glimmer-1.5-30B-FLARE](https://huggingface.co/JMNI-Labs/Muse-Glimmer-1.5-30B-FLARE)

# SuperLogic/Swift-Qwen4-35B-A3B-Dflash2-GGUF

## Resumen

Swift-Qwen4-35B-A3B-Dflash2-GGUF es un empaquetado de inferencia listo para motor del modelo Swift, un ajuste fino orientado a la eficiencia del razonamiento sobre Qwen4-35B-A3B. El modelo original lo desarrolla UkisAI; este repositorio lo publica SuperLogic y solo anade un layout de pesos compatible con el motor Strata/Flash2, una cabeza drafter DFlash2 y una configuracion de servidor predefinida. No se trata de un modelo nuevo, sino de una distribucion optimizada para ejecutar Swift en GPUs de consumo.

El modelo base es un transformer de tipo mezcla de expertos (MoE) con 35.037.607.040 parametros totales y un diseno A3B (aproximadamente 3.000 millones de parametros activos por token, segun la nomenclatura). Swift incorpora un modo de razonamiento eficiente que, segun la model card del autor original, reduce un 54,2 % los tokens de pensamiento en la mediana de Terminal-Bench 2.1 manteniendo o mejorando las puntuaciones del modelo base en codigo, matematicas y tareas agenticas.

La relevancia de esta release es practica: permite servir un modelo de 35B con contexto de hasta 262.144 tokens (300K en la configuracion del motor) en una GPU de portatil con 8 GB de VRAM, gracias a la cuantizacion GSQ-RCO IQ3_XXS, una cache de expertos por capas y decodificacion especulativa con drafter de sufijos. Las cifras de velocidad publicadas (unos 110 tok/s en chat y 200 tok/s en edicion de codigo) corresponden al sobre del motor Dflash2 del modelo base, no a un benchmark independiente de Swift.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos), derivado de Qwen4-35B-A3B |
| Parametros totales | 35.037.607.040 |
| Parametros activos | no disponible (el nombre A3B sugiere ~3B activos, sin confirmacion en la informacion proporcionada) |
| Longitud de contexto | 262.144 tokens configurados (300K segun la model card; longitud de entrenamiento de Swift: 262.144) |
| Tipos de cuantizacion | IQ3_XXS (GSQ-RCO) para los pesos del tronco; IQ4_NL para la tabla PLE / n-gram; q4_0 para la cabeza DFlash2 |
| Idiomas soportados | en, zh |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (layout trunk-40), packs propietarios del motor (.pack, .bin), mmproj-BF16.gguf para vision |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen4-35B-A3B, un transformer con arquitectura de mezcla de expertos de 35.000 millones de parametros totales. Swift es un ajuste fino de UkisAI sobre ese base, entrenado para un esfuerzo de razonamiento `xhigh` y optimizado para emitir menos tokens de pensamiento sin perder calidad. La model card original reporta mejoras de +7,0 puntos porcentuales en Terminal-Bench, +7,1 pp en LiveCodeBench y +1,3 pp en AIME 2026 respecto al base, con una reduccion del 54,2 % en tokens de razonamiento (mediana en Terminal-Bench 2.1).

Esta release no reentrena el modelo: empaqueta los pesos de Swift en el layout trunk-40 que lee el motor Strata/Flash2 y anade una cabeza drafter DFlash2 con decodificacion especulativa basada en sufijos (24-gram copy drafter), una cache de expertos por capas (perfil 40x256) y una cache K/V en fp16 con 4096 celdas residentes y ventana WIN 16. La cuantizacion GSQ-RCO IQ3_XXS procede de ISTA-DASLab. No se dispone de informacion sobre el volumen de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en Swift.

## Capacidades

- Generacion de texto conversacional y razonamiento multi-paso con etiquetas think y modo de razonamiento eficiente.
- Razonamiento de codigo y edicion de codigo con soporte de copia-pega (copy drafter de 24 gramos), optimizado para tareas de edicion sobre repositorios.
- Matematicas y resolucion de problemas (referencias a AIME 2026 en la model card).
- Tareas agenticas de terminal y uso de herramientas (Terminal-Bench 2.1 como referencia de evaluacion).
- Capacidades de vision mediante el proyector mmproj-BF16.gguf heredado del modelo base.
- Soporte multilingue limitado a ingles y chino.
- Servido mediante tres rutas de API compatibles: OpenAI chat, Anthropic messages y Responses.
- Contexto largo de hasta 262.144 tokens para conversaciones y documentos extensos.

## Casos de uso

- Edicion de codigo asistida en local: el drafter de sufijos y el modo copy permiten unos 200 tok/s en tareas de copia-pega de codigo, adecuado para refactorizaciones iterativas en un portatil con GPU de 8 GB.
- Agente de terminal autonomo: el modelo esta entrenado para esfuerzo `xhigh` y evaluado en Terminal-Bench 2.1; puede ejecutar bucles de razonamiento y accion sobre herramientas de linea de comandos con menor coste en tokens de pensamiento.
- Asistente de programacion con contexto de repositorio: la ventana de 262.144 tokens permite cargar varios ficheros y mantener coherencia en tareas de varios pasos.
- Atencion al cliente o asistencia tecnica multilingue (ingles y chino): conversaciones multi-turno con contexto largo y latencia de unos 110 tok/s en chat.
- Analisis de documentos extensos con vision: el proyector mmproj permite procesar imagenes junto a texto en flujos de extraccion o resumen.
- Despliegue en estaciones de trabajo con GPU de consumo: la configuracion de 8 GB de VRAM y 32 GB de RAM recomendados facilita prototipado y demos sin infraestructura de datacenter.
- Servicio de API local compatible con OpenAI/Anthropic: util para integrar el modelo en pipelines existentes mediante el servidor Strata en el puerto 18080.

## Benchmarks y rendimiento

La model card no publica una tabla de benchmarks propia de esta release; solo cita mejoras relativas de Swift frente a Qwen4-35B-A3B segun el autor original. No se han publicado resultados de benchmarks en la informacion disponible para esta build.

| Metrica | Valor reportado | Fuente |
|---|---|---|
| Terminal-Bench 2.1 | +7,0 pp vs. base | Model card original de Swift (citada) |
| LiveCodeBench | +7,1 pp vs. base | Model card original de Swift (citada) |
| AIME 2026 | +1,3 pp vs. base | Model card original de Swift (citada) |
| Tokens de pensamiento | -54,2 % (mediana, Terminal-Bench 2.1) | Model card original de Swift (citada) |
| Velocidad chat / prosa | ~110 tok/s | Sobre del motor Dflash2 base (RTX 4060 Laptop 8 GB) |
| Velocidad edicion de codigo | ~200 tok/s | Sobre del motor Dflash2 base (RTX 4060 Laptop 8 GB) |
| Contexto 300K | 247K tokens vivos, ~111 tok/s | Sobre del motor Dflash2 base (RTX 4060 Laptop 8 GB) |

## Requisitos de hardware

- VRAM: 8 GB o mas en GPU NVIDIA (probado en sm_89). La cache de expertos ocupa unos 3 GiB adicionales en el primer arranque.
- RAM: 32 GB recomendados (cache K/V, expertos y page cache).
- GPU recomendadas: RTX 4060 Laptop (8 GB) como referencia medida; cualquier NVIDIA con sm_89 o superior y 8 GB o mas. No se dispone de datos para A100, H100 u otras GPUs de datacenter.
- Cabe en GPU de consumo: si, en el rango de 8 GB de VRAM con el motor Strata/Flash2.
- Almacenamiento: aproximadamente 30 GB de disco.
- Sistema y runtime: Windows 10/11 o Linux, Python 3.12 o superior, motor Strata/Flash2 con binarios `strata.exe`, `strata-vision.exe` y DLLs CUDA.
- Opciones de despliegue: servidor Strata/Flash2 incluido con `llmserver-swift.json`; no se mencionan vLLM, llama.cpp, Ollama ni TGI para este layout.
- Latencia y throughput: ~110 tok/s en chat, ~200 tok/s en edicion de codigo y ~111 tok/s con 247K tokens de contexto vivo en RTX 4060 Laptop.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Swift-Qwen4-35B-A3B-Dflash2-GGUF (este) | 35,0B totales (MoE) | 262.144 | Apache-2.0 | GGUF + packs de motor Strata/Flash2 | Optimizado para 8 GB de VRAM con drafter DFlash2 |
| UkisAI/Swift-Qwen4-35B-A3B | 35,0B totales (MoE) | no disponible | Apache-2.0 | Pesos originales en Hugging Face | Modelo fuente sin empaquetado de motor |
| Qwen/Qwen4-35B-A3B | 35,0B totales (MoE) | no disponible | Apache-2.0 (segun la model card citada) | Pesos originales en Hugging Face | Base de Swift; sin optimizacion de tokens de razonamiento |
| ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF | 35,0B totales (MoE) | no disponible | no disponible | GGUF cuantizado GSQ-RCO | Origen del metodo de cuantizacion empleado |

## Limitaciones y advertencias

- Solo soporta ingles y chino; no hay soporte declarado de castellano ni de otros idiomas.
- El modelo puede alucinar, especialmente en tareas de codigo o matematicas fuera de distribucion; no se han publicado evaluaciones de fiabilidad independientes para esta build.
- Las cifras de velocidad y contexto proceden del sobre del motor Dflash2 del modelo base, no de un benchmark propio de Swift; el autor lo advierte explicitamente.
- Solo se han realizado pruebas de aplicacion (carga, servido de las tres rutas de API y respuestas correctas), no una evaluacion exhaustiva de calidad.
- Depende de un motor propietario (Strata/Flash2) y de un layout de pesos no estandar; no es compatible con vLLM, llama.cpp u Ollama sin conversion.
- El primer arranque tarda varios minutos en llenar la cache de expertos y consume unos 3 GiB de VRAM adicionales.
- Requiere GPU NVIDIA sm_89 o superior; no se ha validado en otras arquitecturas.
- La licencia Apache-2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen4-35B-A3B y de la cuantizacion GSQ-RCO antes de desplegar en produccion.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion de la comunidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/SuperLogic/Swift-Qwen4-35B-A3B-Dflash2-GGUF
- Modelo base de Swift: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B
- Modelo Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Cuantizacion GSQ-RCO de ISTA-DASLab: https://huggingface.co/ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF

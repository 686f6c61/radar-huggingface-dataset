# SuperLogic/Swift-Qwen4-35B-A3B-GSQ-RCO-Dflash2-GGUF

## Resumen

Swift-Qwen4-35B-A3B-GSQ-RCO-Dflash2-GGUF es una distribucion en formato GGUF preparada por SuperLogic sobre el modelo base UkisAI/Swift-Qwen4-35B-A3B, a su vez un ajuste fino derivado de Qwen4-35B-A3B orientado a razonamiento eficiente. El modelo pertenece a la familia Qwen4 y emplea una arquitectura de mezcla de expertos (MoE) con 35.037.607.040 parametros totales, de los cuales solo una fraccion se activa por token, lo que permite ejecutar el modelo en GPUs de consumo con tan solo 8 GB de VRAM.

El valor diferencial de esta publicacion no reside en los pesos, que proceden del modelo base, sino en el empaquetado: una disposicion de pesos en trunk-40, un cabezal de decodificacion especulativa DFlash2, un perfil de enrutado de expertos y una configuracion lista para el motor Flash2. Segun la model card, este motor alcanza 153,1 tok/s de media y 217,7 tok/s de pico a 3 segundos en una RTX 4060 Laptop de 8 GB, con una tasa de acierto de cache de expertos del 94,8%.

La relevancia actual estriba en que demuestra que un MoE de 35B puede servirse a velocidades interactivas en hardware portatil mediante decodificacion especulativa y cache por capas, y que el ajuste Swift reduce el numero de tokens de razonamiento en un 54,2% respecto al base manteniendo mejoras en benchmarks de codigo y agentes. La licencia es Apache 2.0 y el repo ocupa 27,7 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE), transformer (familia Qwen4), con cabezal de borrador DFlash2 y proyector de vision |
| Parametros totales | 35.037.607.040 |
| Parametros activos | No disponible |
| Longitud de contexto | 262.144 tokens configurados (tamano de entrenamiento segun la config; la model card cita 300K de contexto en el envelope de rendimiento) |
| Tipos de cuantizacion | IQ3_XXS (pesos del tronco), IQ4_NL (tabla PLE / n-gram), q4_0 (cabezal DFlash2), BF16 (proyector de vision) |
| Idiomas soportados | Ingles (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (layout trunk-40 y shards estandar) |

## Arquitectura y entrenamiento

El modelo es un transformer de mezcla de expertos de la familia Qwen4 con 35.037.607.040 parametros totales. Esta publicacion concreta redistribuye esos pesos en un layout denominado trunk-40, que el motor Flash2 lee de forma nativa, y anade un cabezal de borrador DFlash2 empaquetado como `dflash2-q4_0-sel4.pack`, un perfil de enrutado de expertos (`expert-profile-40x256.bin`) para la cache por capas y un proyector de vision BF16 sin cambios respecto al modelo base.

El ajuste Swift del modelo base fue entrenado para un esfuerzo de razonamiento `xhigh`. Segun la model card del original, emplea un 54,2% menos de tokens de razonamiento (mediana en Terminal-Bench 2.1) y obtiene mejoras de +7,0 puntos porcentuales en Terminal-Bench, +7,1 en LiveCodeBench y +1,3 en AIME 2026 respecto al modelo base. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO. La aceleracion proviene de decodificacion especulativa DFlash2 combinada con una cadena de lookup de 16 vias, una poda de fallos de baja ramificacion y un borrador por copia de 24 gramos.

## Capacidades

- Generacion de texto conversacional multiturno, pipeline `text-generation`.
- Razonamiento con modo thinking y esfuerzo configurable (`xhigh`), optimizado para un uso reducido de tokens de razonamiento.
- Codigo y edicion de codigo basada en copia-pega con borrador de 24 gramos, con velocidades de hasta ~300 tok/s segun la model card (envelope del modelo base Dflash2).
- Capacidad de vision mediante el proyector `mmproj-BF16.gguf`, heredado del modelo base.
- Matematicas y tareas de agentes, segun los benchmarks citados del modelo base (AIME 2026, Terminal-Bench 2.1, LiveCodeBench).
- Soporte multilingue limitado a ingles y chino.
- Compatibilidad con endpoint OpenAI y rutas Anthropic messages y Responses a traves del servidor del motor Flash2.
- Capacidades de tool calling, function calling y agentes multi-paso: no se documentan explicitamente en la informacion disponible, aunque los benchmarks agenticos del modelo base sugieren soporte.

## Casos de uso

- Edicion de codigo asistida en portatil: el borrador de copia de 24 gramos y DFlash2 permiten reescribir fragmentos de codigo ya vistos a ~200-300 tok/s en una GPU de 8 GB, adecuado para IDE local sin conexion a la nube.
- Servidor de chat autoalojado en hardware de consumo: con 262.144 tokens de contexto configurados y ~110 tok/s en una RTX 4060 Laptop, sirve conversaciones multi-turno en un portatil sin infraestructura adicional.
- Procesado de documentos extensos: la ventana de contexto de ~256K-300K permite resumir o consultar repositorios y documentos largos en una sola pasada, con 247K tokens activos medidos a ~111 tok/s.
- Agentes de automatizacion de terminal: las mejoras de +7,0 pp en Terminal-Bench del ajuste Swift lo hacen adecuado para tareas de linea de comandos y agentes de shell en entornos controlados.
- Investigacion en razonamiento eficiente: el modo de thinking reducido en un 54,2% de tokens permite experimentar con politicas de esfuerzo de razonamiento y comparar coste frente a calidad.
- Despliegue de API compatible con OpenAI/Anthropic: el servidor del motor Flash2 expone las tres rutas, lo que facilita integrar el modelo como backend local en aplicaciones existentes.
- Prototipado multimodal sobre portatil: el proyector de vision BF16 habilita consultas sobre imagenes junto con texto en el mismo entorno de 8 GB.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks numericos propios de esta publicacion en la informacion disponible. La model card cita, para el modelo base Swift, las siguientes mejoras relativas frente a Qwen4-35B-A3B (sin valores absolutos):

| Benchmark | Diferencia frente al base |
|---|---|
| Terminal-Bench 2.1 | +7,0 pp |
| LiveCodeBench | +7,1 pp |
| AIME 2026 | +1,3 pp |

Rendimiento medido del envelope de motor (RTX 4060 Laptop 8 GB, sm_89, configuracion base Dflash2):

| Escenario | Velocidad |
|---|---|
| Chat / prosa | ~110 tok/s |
| Edicion de codigo (copia-pega) | ~200 tok/s |
| Contexto 300K (247K tokens activos) | ~111 tok/s |
| Media de sesion (no-thinking) | 153,1 tok/s |
| Pico a 3 segundos | 217,7 tok/s |
| Acierto de cache de expertos | 94,8% |

## Requisitos de hardware

- VRAM estimada: ~8 GB para el layout cuantizado IQ3_XXS con tronco y cache de expertos; la model card lo presenta como objetivo de 8 GB de VRAM.
- GPU recomendadas: RTX 4060 Laptop 8 GB (medido), cualquier GPU consumer con 8 GB o mas y compute capability sm_89 o superior para el motor Flash2 con DLLs CUDA.
- En GPU consumer: si cabe; el caso medido es una RTX 4060 Laptop de 8 GB.
- Opciones de despliegue: motor Flash2 (github.com/zgsndzq/qwen4-35b-flash2, server.py con rutas OpenAI, Anthropic y Responses) para las velocidades anunciadas; los shards `standard/` son GGUF normal y funcionan en llama.cpp, Ollama, LM Studio, Unsloth, Strata o cualquier runtime compatible con Qwen4, pero a velocidad ordinaria.
- Latencia y throughput: ~110 tok/s en chat/prosa, ~200 tok/s en edicion de codigo y ~111 tok/s con 247K tokens activos, todos medidos en RTX 4060 Laptop 8 GB con la configuracion DFlash2.
- Nota: los shards `standard/` requieren el shard 1 del repositorio de UkisAI (`...-00001-of-00002.gguf`) para cargar en runtimes genericos; los ficheros raiz (`trunk40`, `packs/`, `dflash2/`, `expert-profile`) solo alimentan el motor Flash2 y no son intercambiables.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Swift-Qwen4-35B-A3B (UkisAI) | 35,0B totales (MoE) | No disponible | Base del ajuste: mejoras de +7,0 pp TB2.1, +7,1 pp LCB, +1,3 pp AIME 2026 | Apache 2.0 | Hugging Face |
| Qwen4-35B-A3B (base) | 35,0B totales (MoE) | No disponible | Referencia frente a la cual se mide Swift | No disponible | No disponible |
| Qwen4 Dflash2 release (SuperLogic) | 35,0B totales (MoE) | 300K | Envelope de velocidad identico (~110/~200 tok/s) | Apache 2.0 (segun esta ficha) | Hugging Face |

## Limitaciones y advertencias

- Las velocidades anunciadas (153,1 tok/s de media, 217,7 tok/s de pico, ~300 tok/s en ediciones de codigo) solo se alcanzan con el motor Flash2 y una configuracion concreta; en llama.cpp, Ollama u otro runtime generico se obtiene velocidad ordinaria.
- La model card admite explicitamente que solo se realizaron pruebas de aplicacion (carga, servicio de las tres rutas API y respuestas correctas) y que las cifras de rendimiento corresponden al envelope del modelo base Dflash2, no a un benchmark independiente de Swift.
- Los shards `standard/` requieren combinarse con el shard 1 del repositorio de UkisAI y no son intercambiables con los ficheros raiz del motor Flash2.
- Soporte de idiomas limitado a ingles y chino; el rendimiento en castellano no esta documentado.
- Riesgo de alucinacion inherente a los modelos de razonamiento de 35B; la reduccion de tokens de pensamiento puede afectar a tareas que requieren cadenas de razonamiento largas.
- Sesgos conocidos: no se documentan en la informacion disponible.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen4 y del ajuste UkisAI antes de desplegarlo en produccion.
- El perfil de expertos, el cabezal DFlash2, la tabla PLE y el proyector de vision son ficheros compartidos con el release Dflash2 del modelo base y no especificos de Swift; no deben asumirse optimizaciones adicionales para este ajuste.
- El motor Flash2 se distribuye como zip para Windows con DLLs CUDA; no se documenta soporte para Linux o macOS en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SuperLogic/Swift-Qwen4-35B-A3B-GSQ-RCO-Dflash2-GGUF
- Modelo base: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B
- Motor Flash2: https://github.com/zgsndzq/qwen4-35b-flash2
- Imagen de rendimiento citada: https://raw.githubusercontent.com/zgsndzq/qwen4-35b-flash2/main/docs/copydrafter/nonthink-153toks-peak218.png

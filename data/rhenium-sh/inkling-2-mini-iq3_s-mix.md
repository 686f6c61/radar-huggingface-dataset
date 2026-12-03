# rhenium-sh/Inkling-2-Mini-IQ3_S-mix

## Resumen

Inkling 2 Mini IQ3_S mix es una cuantización GGUF de 3 bits del modelo Inkling 2 Mini, desarrollado originalmente por Thinking Machines y publicado con licencia Apache 2.0. La cuantización la firma rhenium-sh, un autor independiente centrado en ingeniería inversa, y está pensada para su uso con llama.cpp. El modelo base cuenta con 26.070.385.152 parámetros totales (unos 26.000 millones) y una arquitectura MoE, ya que la model card distingue tensores de expertos (ffn_gate_up_exps, ffn_down_exps) frente al resto de tensores.

El problema que resuelve esta ficha es concreto: reducir el peso en disco y en memoria de un modelo de 26.000 millones de parámetros desde los 17,5 GB de una cuantización Q4_K_M hasta los 12,8 GB de este archivo, manteniendo una calidad equivalente en tareas de ingeniería inversa. Para ello se aplica una mezcla de tipos: los tensores de expertos de puerta y subida se cuantizan a IQ3_S, las proyecciones down de expertos se mantienen en IQ4_NL (4,5 bits) y el resto de tensores conservan los tipos del Q4_K_M original (Q4_K, Q6_K, F32). El resultado son 3,91 bits por peso de media.

Es relevante ahora porque permite ejecutar un modelo de 26B con contexto de hasta 48k tokens en una GPU de consumo de 16 GB, algo que la cuantización Q4_K_M no permite con esa misma holgura. La model card reporta 109 de 125 tareas de ingeniería inversa resueltas, frente a 107 del Q4_K_M de origen, sin diferencia estadísticamente significativa (McNemar p = 0,85).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mezcla de expertos) sobre transformer; arquitectura llama.cpp `inkling2_loop` |
| Parametros totales | 26.070.385.152 (26,07B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible en la model card (evaluado con 48k tokens por slot; 2 slots paralelos) |
| Tipos de cuantizacion | IQ3_S (expert gate/up), IQ4_NL (expert down), Q4_K, Q6_K y F32 (resto); 3,91 bits por peso de media |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |
| Tamano del archivo | 12,8 GB |
| Modelo base | thinkingmachines/Inkling-2-Mini (checkpoint oficial en NVFP4/MXFP8) |
| Requiere | Build de llama.cpp con arquitectura `inkling2_loop`; probado con b12686 (CUDA) |

## Arquitectura y entrenamiento

El modelo base Inkling 2 Mini es un transformer con mezcla de expertos (MoE), a juzgar por la presencia de tensores de expertos separados (ffn_gate_up_exps y ffn_down_exps) que la cuantización trata de forma diferenciada. No se dispone de información sobre el número de parámetros activos por token, el número de expertos, la composición del dataset de entrenamiento ni si se aplicaron fases de RLHF o DPO; la model card de esta cuantización no los detalla y el autor remite al modelo original.

La innovación técnica de esta ficha no está en el entrenamiento sino en el proceso de cuantización. Se parte del Q4_K_M de lmstudio-community, que a su vez se convirtió desde el checkpoint oficial (publicado en NVFP4/MXFP8, sin pesos en precisión completa). Por tanto es una recuantización: el redondeo a 3 bits se aplica sobre pesos ya redondeados. Solo se modifican los tensores de expertos; las proyecciones down se mantienen en IQ4_NL porque sus filas miden 1.152 pesos de ancho y los formatos GGUF de 2 y 3 bits requieren múltiplos de 256. Se usó una importance matrix calculada a partir de sesiones del propio modelo en tareas de ingeniería inversa con un decompilador, y el comando empleado fue `llama-quantize --allow-requantize --imatrix ... --tensor-type ffn_gate_up_exps=iq3_s --tensor-type ffn_down_exps=iq4_nl`.

## Capacidades

- Generación de texto conversacional: la etiqueta `conversational` del repo y el pipeline de chat indican uso como modelo de diálogo.
- Razonamiento multi-paso y uso como agente: la evaluación se realizó con un agente que maneja el decompilador Rhenium sobre tareas de ingeniería inversa, lo que demuestra capacidad de razonamiento encadenado con herramientas.
- Ingeniería inversa de binarios: resuelve crackmes (encontrar la entrada o serial aceptado por un binario) y retos PE con claves de 16 dígitos hexadecimales.
- Contexto largo: evaluado con 48k tokens por slot y dos slots paralelos, lo que implica manejo de ventanas de contexto amplias.
- Etiquetas think: el modelo base se etiqueta como `base_model:thinkingmachines/Inkling-2-Mini`, y la model card del autor no detalla un modo de razonamiento explícito más allá de las tareas agénticas evaluadas.
- Tool calling / function calling: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible.
- Visión o audio: no disponible.

## Casos de uso

- Ingeniería inversa asistida: el modelo puede pilotar un decompilador como Rhenium para localizar la lógica de validación de un binario y extraer el serial o la clave que acepta. Es el escenario en el que fue evaluado (109/125 tareas resueltas) y para el que se calculó la importance matrix.
- Análisis de malware en laboratorio aislado: con 48k tokens de contexto puede ingerir el pseudocódigo decompilado de funciones extensas y razonar sobre ellas sin perder el hilo entre llamadas a herramientas.
- Auditoría de binarios legacy: un agente que descompile, inspeccione cadenas y pruebe entradas de forma iterativa sobre ejecutables PE, aprovechando la ventana de contexto para mantener el estado de la sesión.
- Asistente de reversing en estación de trabajo con GPU de consumo: al ocupar 14,9 GiB con 48k de contexto en una RTX 4090, permite tener el modelo residente junto al resto de herramientas del analista.
- Automatización de retos CTF: resolución de crackmes con verificación por ejecución del binario, útil en pipelines de formación o evaluación de agentes.
- Despliegue en servidores con 16 GB de VRAM: dos slots paralelos de 48k con caché KV en f16 y flash attention, adecuado para dar servicio a un pequeño equipo de analistas.
- Prototipado de agentes de código sobre binarios: integración en pipelines donde el agente genera scripts de análisis, los ejecuta y corrige según la salida.

## Benchmarks y rendimiento

Evaluación del autor sobre 125 tareas de ingeniería inversa no vistas (110 crackmes y 15 ejecuciones de tres retos PE), con el mismo muestreo y semillas para todos los modelos, servidor con 2 slots paralelos de 48k de contexto:

| Modelo | Tareas resueltas | Perplejidad en transcripciones de agente retenidas |
|---|---|---|
| Q4_K_M (origen) | 107/125 (85,6%) | línea base |
| IQ3_S mix (este archivo) | 109/125 (87,2%) | +0,9% |

En comparación directa, 13 tareas las resolvió solo el Q4_K_M y 15 solo este archivo (McNemar p = 0,85), por lo que el autor concluye que no hay diferencia medible. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM medida en una RTX 4090 con un slot, caché KV en f16 y flash attention: 14,0 GiB a 32k de contexto, 14,9 GiB a 48k, 15,8 GiB a 64k y 17,6 GiB a 96k.
- Coste por token adicional de contexto: aproximadamente 57 KiB.
- En una tarjeta de 16 GB cuyo escritorio corre en otra GPU, caben 48k de contexto y el límite práctico ronda los 58k.
- GPU recomendadas: RTX 4090 (16 GB o más) para 48k; para 96k se necesitan al menos 18 GB, por ejemplo RTX 4090 de 24 GB, A100 o H100.
- Cabe en GPU de consumo: sí, en RTX 4090 y en tarjetas de 16 GB o más; no cabe en tarjetas de 12 GB con contexto largo.
- Opciones de despliegue: llama.cpp con build que soporte la arquitectura `inkling2_loop` (probado con b12686 en CUDA); no se indica compatibilidad con vLLM, TGI u Ollama en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Tamaño | Licencia | Rendimiento en la eval del autor |
|---|---|---|---|---|---|---|
| Inkling 2 Mini IQ3_S mix (este) | 26,07B | 48k evaluado | IQ3_S / IQ4_NL mixta | 12,8 GB | Apache 2.0 | 109/125 (87,2%) |
| Inkling 2 Mini Q4_K_M (lmstudio-community) | 26,07B | 48k evaluado | Q4_K_M | 17,5 GB | Apache 2.0 | 107/125 (85,6%) |
| Inkling 2 Mini (checkpoint oficial) | 26,07B | no disponible | NVFP4/MXFP8 | no disponible | Apache 2.0 | no disponible |

No se dispone de datos de otros modelos comparables de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Es una recuantización de una cuantización: el redondeo a 3 bits se aplica sobre pesos ya redondeados desde NVFP4/MXFP8, no existe checkpoint en precisión completa. La degradación acumulada no está cuantificada más allá de la perplejidad (+0,9%) y la evaluación de ingeniería inversa.
- La evaluación se limita a 125 tareas de ingeniería inversa con un agente concreto (decompilador Rhenium); no hay evidencia publicada sobre otros dominios como código general, matemáticas o conversación.
- Requiere un build específico de llama.cpp con la arquitectura `inkling2_loop`; las versiones estándar no cargarán el archivo.
- El límite práctico de contexto en tarjetas de 16 GB es de unas 58k tokens; por encima hay que recurrir a GPU con más VRAM o a cuantizar la caché KV.
- Riesgo de alucinación: no evaluado en la información disponible; en tareas de reversing la verificación por ejecución del binario mitiga el problema, pero en otros usos no hay red de seguridad.
- Sesgos conocidos: no disponibles.
- Idiomas soportados: no disponibles; no se garantiza un rendimiento adecuado en castellano.
- Licencia Apache 2.0, que permite uso comercial, pero conviene revisar el archivo LICENSE del repo y la licencia del modelo base por si el autor original añade restricciones adicionales.
- Para producción: el autor solo ha probado el archivo con CUDA en una RTX 4090; no hay datos de latencia, throughput ni estabilidad en otros backends.

## Enlaces

- Repositorio de esta cuantización: https://huggingface.co/rhenium-sh/Inkling-2-Mini-IQ3_S-mix
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Q4_K_M de origen: https://huggingface.co/lmstudio-community/Inkling-2-Mini-GGUF
- llama.cpp (build con soporte `inkling2_loop`, probado b12686): https://github.com/ggml-org/llama.cpp

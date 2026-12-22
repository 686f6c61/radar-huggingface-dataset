# netprojects/Muse-Glimmer-1.5-30B-DFlash2-MLX-4bit

## Resumen
Muse-Glimmer-1.5-30B-DFlash2-MLX-4bit es una cuantizacion en 4 bits para MLX del drafter DFlash2 de Meta, el modelo auxiliar asociado a Muse-Glimmer-1.5-30B-assistant. No es un modelo autonomo: funciona como companero de un modelo principal Muse Glimmer 1.5 30B en Macs con Apple Silicon, acelerando la generacion mediante decodificacion especulativa. El drafter propone los siguientes tokens y el modelo principal valida cada bloque en un solo paso, manteniendo intactas las respuestas del modelo principal.

El artefacto lo publica netprojects (Paris Michalas) y deriva de la revision `f8417c12` del drafter de precision completa de Meta. Las capas lineales se cuantizan a MLX 4-bit (afine, grupo 64) y el resto permanece en bfloat16. El repositorio ocupa 1,7 GB y la licencia es Apache 2.0, con la politica de uso de Meta como restriccion adicional.

Su relevancia practica es de rendimiento: en pruebas del autor con el build LayerFit 4-bit en un M5 Max y mlx-vlm, la velocidad media pasa de 32 a 57 tokens por segundo, con picos de 78 en edicion de codigo y 75 en matematicas, a cambio de unos 3,8 GB menos de memoria que el drafter original de 5,5 GB.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Drafter DFlash2 (modelo auxiliar de decodificacion especulativa) sobre base Qwen3 segun tags; detalles internos no disponibles |
| Parametros totales | No disponible (el recuento del repo es de 1,7 GB y no verificado) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible (heredada del modelo principal Muse Glimmer 1.5 30B) |
| Tipos de cuantizacion | MLX 4-bit afine, grupo 64 en capas lineales; resto en bfloat16 |
| Idiomas soportados | No disponibles (el autor reporta mayor ganancia en ingles que en otros idiomas) |
| Licencia | Apache 2.0, sujeta a la politica de uso de Meta |
| Formato de pesos | safetensors (formato MLX, libreria `mlx`) |

## Arquitectura y entrenamiento
El modelo es un drafter de decodificacion especulativa: genera propuestas de bloque que el modelo principal verifica en paralelo. En la practica, el modelo principal acepta en promedio 2,61 palabras por comprobacion con este drafter a tamano de bloque 5, frente a 2,63 del drafter de precision completa, y 2,75 frente a 2,81 a tamano de bloque 8. No se trata de un modelo entrenado desde cero, sino de una conversion cuantizada del drafter original de Meta, por lo que no hay datos publicados sobre corpus de entrenamiento, tokens vistos ni tecnicas de alineacion.

La innovacion tecnica es la cuantizacion selectiva: solo las capas lineales del drafter se pasan a 4 bits, lo que reduce el peso de 5,5 GB a 1,7 GB y el consumo de memoria en unos 3,8 GB, con una perdida minima de tasa de aceptacion. El autor indica que el archivo recargado es identico a lo guardado.

## Capacidades
- Generacion acelerada por decodificacion especulativa en combinacion con un modelo principal Muse Glimmer 1.5 30B en MLX.
- Mayor ganancia en tareas con texto predecible: codigo, edicion de codigo y matematicas; menor en prosa, resumen y otros idiomas.
- Compatibilidad con preguntas sobre imagenes y llamadas a herramientas del modelo principal, con respuestas identicas segun el autor.
- Integracion con `mlx-vlm` 0.8.6 o superior mediante `--draft-model` y `--draft-block-size`.
- Compatibilidad con el servidor OpenAI-style de `mlx-vlm` y con oMLX 0.8.7.
- No realiza generacion autonoma, razonamiento ni tool calling por si mismo; esas capacidades pertenecen al modelo principal.

## Casos de uso
- Asistente de codigo en local en un Mac Apple Silicon: se carga junto a un build MLX 4-bit de Muse Glimmer 1.5 30B y se usa con `mlx_vlm.generate` o como servidor OpenAI-style; la edicion de codigo pasa de 32 a 78 tokens por segundo en las pruebas del autor.
- Generacion de funciones y tests en pipelines de desarrollo: el drafter reduce el tiempo de respuesta en tareas de escritura de codigo (74 tokens por segundo frente a 32) sin alterar las respuestas del modelo principal.
- Resolucion de problemas matematicos en local: con 75 tokens por segundo frente a 32, es adecuado para sesiones interactivas donde la latencia percibida importa mas que el throughput agregado.
- Agentes de multiples pasos en estaciones de trabajo: los pasos de agente suben de 32 a 64 tokens por segundo, lo que reduce el tiempo total de ejecucion de cadenas de herramientas en un entorno de escritorio.
- Servicio de inferencia local con API compatible con OpenAI: `mlx_vlm.server` con `--draft-model` permite exponer el modelo principal acelerado a aplicaciones cliente sin cambios en el codigo.
- Edicion y depuracion de codigo en IDE: la depuracion pasa de 32 a 55 tokens por segundo, util para completar y corregir fragmentos en tiempo real.
- Uso con cuantizaciones de menor precision: combinado con builds LayerFit TCQ 2.5-bit, el pico de memoria con drafter es de 13,7 GB y la velocidad oscila entre 50 y 82 tokens por segundo segun la tarea.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K) en la informacion disponible. El autor publica mediciones de velocidad en un MacBook Pro con M5 Max (128 GB), una peticion a la vez, decodificacion greedy y respuestas de 300 a 500 tokens:

| Tarea (mlx-vlm, LayerFit 4-bit, bloque 5) | Sin drafter (tok/s) | Con drafter (tok/s) |
|---|---|---|
| Edicion de codigo | 32 | 78 |
| Matematicas | 32 | 75 |
| Escritura de codigo | 32 | 74 |
| Paso de agente | 32 | 64 |
| Prosa | 32 | 60 |
| JSON | 32 | 58 |
| Depuracion | 32 | 55 |
| Explicacion | 32 | 52 |
| Resumen | 32 | 49 |
| Griego | 32 | 34 |
| Media | 32 | 57 |

| Build (mlx-vlm, bloque 4) | Sin drafter | Con drafter | Memoria pico con drafter |
|---|---|---|---|
| LayerFit 4-bit | 32 | 51 a 72 | 20,0 GB |
| LayerFit TCQ 4-bit | 31 a 32 | 45 a 75 | 18,9 GB |
| LayerFit TCQ 2.5-bit | 38 a 39 | 50 a 82 | 13,7 GB |

| Build (oMLX 0.8.7) | Sin drafter | Con drafter (codigo, edicion, JSON, prosa, explicacion) |
|---|---|---|
| LayerFit 4-bit, bloque 5 | 32 | 82, 88, 65, 67, 55 |
| LayerFit TCQ 4-bit, bloque 4 | 32 | 69, 82, 69, 65, 53 |
| LayerFit TCQ 2.5-bit, bloque 4 | 38 | 79, 91, 71, 69, 61 |

## Requisitos de hardware
- VRAM o memoria unificada: el drafter ocupa 1,7 GB en disco y unos 3,8 GB menos que el drafter de precision completa; el pico total medido con drafter es de 20,0 GB (LayerFit 4-bit), 18,9 GB (TCQ 4-bit) y 13,7 GB (TCQ 2.5-bit).
- GPU: exclusivamente Apple Silicon (MLX); no se soportan GPU NVIDIA ni CPU convencional.
- En consumer GPU: no aplica; requiere un Mac con memoria unificada suficiente para el modelo principal mas el drafter.
- Despliegue: `mlx-vlm` 0.8.6 o superior, tanto en CLI (`mlx_vlm.generate`) como en servidor (`mlx_vlm.server`); tambien oMLX 0.8.7. Para builds LayerFit TCQ hace falta `--trust-remote-code`.
- Latencia y throughput: 57 tokens por segundo de media con LayerFit 4-bit en M5 Max; rango de 34 a 78 segun la tarea. Tamano de bloque recomendado: 5 (el 4 es similar y el 8 por defecto algo mas lento).
- No cabe en un uso independiente: siempre debe cargarse junto a un build MLX de Muse Glimmer 1.5 30B.

## Comparativa con modelos similares
| Modelo | Formato | Tamano | Memoria adicional | Aceptacion (bloque 5) | Velocidad (mlx-vlm) | Licencia |
|---|---|---|---|---|---|---|
| Este drafter (DFlash2 MLX 4-bit) | MLX 4-bit | 1,7 GB | Referencia | 2,61 palabras/check | 57 tok/s | Apache 2.0 |
| Drafter de precision completa de Meta | Original | 5,5 GB | Unos 3,8 GB mas | 2,63 palabras/check | 50 tok/s | Apache 2.0 |
| Sin drafter (solo modelo principal) | MLX | No aplica | 0 | No aplica | 32 tok/s | Segun el modelo principal |

## Limitaciones y advertencias
- No es un modelo autonomo: sin un modelo principal Muse Glimmer 1.5 30B en MLX no produce respuestas utiles.
- Solo funciona en Apple Silicon con MLX; no hay soporte para CUDA, ROCm ni CPU.
- La ganancia de velocidad depende del idioma y la tarea: en griego pasa de 32 a 34 tokens por segundo, frente a 78 en edicion de codigo.
- La tasa de aceptacion es ligeramente inferior a la del drafter de precision completa (2,61 frente a 2,63 a bloque 5; 2,75 frente a 2,81 a bloque 8).
- Licencia Apache 2.0 con la politica de uso de Meta como restriccion adicional; conviene revisarla antes de uso comercial.
- El repositorio tiene 1 descarga y 0 likes en el momento de la consulta; es un artefacto de terceros no afiliado a Meta, con validacion limitada por parte de la comunidad.
- Los datos de rendimiento proceden unicamente de las pruebas del autor en un M5 Max; no hay evaluaciones independientes.
- El recuento de parametros del repositorio no esta verificado y no debe usarse para inferir el tamano real ni la memoria necesaria.

## Enlaces
- Repositorio en Hugging Face: https://huggingface.co/netprojects/Muse-Glimmer-1.5-30B-DFlash2-MLX-4bit
- Modelo base (drafter de Meta): https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-assistant
- Build recomendado LayerFit 4-bit: https://huggingface.co/netprojects/Muse-Glimmer-1.5-30B-LayerFit-MLX-4bit
- Build LayerFit TCQ 4-bit: https://huggingface.co/netprojects/Muse-Glimmer-1.5-30B-LayerFit-TCQ-MLX-4bit
- Build LayerFit TCQ 2.5-bit: https://huggingface.co/netprojects/Muse-Glimmer-1.5-30B-LayerFit-TCQ-MLX-2.5bit
- Libreria mlx-vlm: https://github.com/Blaizzy/mlx-vlm
- Sitio del autor: https://netprojects.com
- Licencia: https://huggingface.co/netprojects/Muse-Glimmer-1.5-30B-DFlash2-MLX-4bit/blob/main/LICENSE
- Politica de uso de Meta: https://huggingface.co/netprojects/Muse-Glimmer-1.5-30B-DFlash2-MLX-4bit/blob/main/USAGE_POLICY.md

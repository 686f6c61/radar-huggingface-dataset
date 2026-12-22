# prodbysimo/Muse-Glimmer-1.5-30B-UD-Q5_K_XL-DFlash2-loom-r9700

## Resumen

Muse-Glimmer-1.5-30B-UD-Q5_K_XL-DFlash2-loom-r9700 es un paquete de despliegue para Loom (librería `hrx-loom`) que configura el modelo Muse-Glimmer-1.5-30B, cuantizado en UD-Q5_K_XL en formato GGUF, junto con un drafter DFlash Q4_K_M para decodificación especulativa. Lo publica el usuario prodbysimo y está orientado específicamente a la AMD Radeon AI PRO R9700 de 32 GB (arquitectura RDNA4, gfx1201), con caché KV en Q8 y una ventana de contexto de 131072 tokens.

El repositorio no contiene los pesos: es una configuración de servidor (`model.json`) que enlaza con los GGUF de `unsloth/Muse-Glimmer-1.5-30B-GGUF`. La relevancia de esta publicación es que documenta un pipeline de inferencia especulativa (DFlash, profundidad 7) funcionando en hardware AMD consumer/prosumer con métricas medidas en Windows 11, algo poco habitual en un ecosistema dominado por CUDA.

El propio autor marca el estado como WIP y advierte de que la calidad de salida no está verificada: a 32K y 128K el modelo repitió el fichero de entrada en lugar de seguir la instrucción. Los programas del paquete son MIT; los pesos tienen su propia licencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Muse-Glimmer-1.5-30B; el paquete es una configuración de inferencia con decodificación especulativa DFlash) |
| Parametros totales | 30B (según el nombre del modelo base; no detallado en la model card) |
| Parametros activos | no disponible |
| Longitud de contexto | 131072 tokens (configurado en el paquete) |
| Tipos de cuantizacion | UD-Q5_K_XL para el modelo principal; Q4_K_M para el drafter DFlash; caché KV en Q8 |
| Idiomas soportados | no disponible |
| Licencia | MIT (programas del paquete); los pesos tienen licencia propia |
| Formato de pesos | GGUF (no incluidos en el repositorio; descarga desde unsloth/Muse-Glimmer-1.5-30B-GGUF) |

## Arquitectura y entrenamiento

La model card no describe la arquitectura ni el entrenamiento del modelo base Muse-Glimmer-1.5-30B: solo indica que se trata de un modelo de generación de texto de 30B y remite a los GGUF de Unsloth. No hay información sobre número de tokens de entrenamiento, composición del dataset, ni si se aplicó RLHF o DPO.

La innovación técnica destacable de este paquete es la decodificación especulativa con un drafter DFlash cuantizado en Q4_K_M a profundidad 7, servido por `hrx-loom` 0.3.0 con pool de memoria elástico (`--pool_backing=elastic`) y un límite de 33 000 000 000 bytes. La configuración está pensada para una sola petición simultánea y para la GPU Radeon AI PRO R9700 de 32 GB, con caché KV en Q8 para soportar los 131072 tokens de contexto.

## Capacidades

- Generación de texto en formato GGUF, servida mediante la librería `hrx-loom` con pipeline `text-generation`.
- Decodificación especulativa mediante drafter DFlash, con tasas de aceptación medidas del 32-36 %.
- Contexto largo configurado hasta 131072 tokens (con caché KV en Q8).
- Soporte de tool calling, agentes, razonamiento, visión o multilingüismo: no disponible en la información proporcionada.
- Modo de pensamiento o capacidades especiales: no disponible.

## Casos de uso

- Inferencia local en GPU AMD RDNA4: el paquete está afinado para la Radeon AI PRO R9700 de 32 GB, de modo que un desarrollador con esa tarjeta puede levantar un servidor OpenAI-compatible en `127.0.0.1:8080` con un solo comando (`loom-serve --model=model.json ...`) sin tocar CUDA.
- Evaluación de decodificación especulativa en hardware AMD: las métricas publicadas (68,9 tok/s con prompt de 158 tokens, 56,7 tok/s a 32 399 tokens, 58,3 tok/s a 127 846 tokens) sirven como referencia para comparar el impacto de DFlash a distintas longitudes de contexto.
- Procesamiento de documentos largos en local: con 131072 tokens de contexto y caché KV en Q8, el modelo puede recibir ficheros extensos, aunque el autor advierte de que a 32K y 128K la calidad de seguimiento de instrucciones no está verificada.
- Prototipado de servidores de generación de texto con memoria elástica: el flag `--pool_backing=elastic` y el límite de 33 GB permiten experimentar con asignación dinámica de memoria en Windows 11.
- Integración en pipelines de CI o pruebas de regresión de inferencia: el paquete es reproducible (versión fijada de `hrx-loom==0.3.0`, configuración en `model.json`) y los programas son MIT, lo que facilita incluirlo en automatizaciones.
- Base para fine-tuning o cuantizaciones alternativas: al apuntar a los GGUF de Unsloth, quien necesite otra cuantización (Q4, Q6, Q8) puede reutilizar la misma configuración de Loom cambiando el fichero de pesos.

## Benchmarks y rendimiento

Métricas publicadas por el autor en Radeon AI PRO R9700, Windows 11, temperatura 0, una ejecución por caso:

| Prompt tokens | Decode | Primer token | Aceptación del drafter |
|---|---|---|---|
| 158 | 68,9 tok/s | 0,2 s | 36 % |
| 32 399 | 56,7 tok/s | 22,6 s | 32 % |
| 127 846 | 58,3 tok/s | 94,4 s | 35 % |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM: el paquete está configurado con `--memory_bytes=33000000000` (33 GB) para un modelo de 30B en Q5_K_XL, caché KV en Q8 y 131072 tokens de contexto, más el drafter DFlash Q4_K_M.
- GPU objetivo: AMD Radeon AI PRO R9700 de 32 GB (RDNA4, gfx1201). No hay datos de funcionamiento en otras GPU.
- GPU consumer: no cabe en tarjetas de 24 GB o menos con esta configuración de contexto y cuantización; no se documentan alternativas.
- Despliegue: `hrx-loom==0.3.0` vía `pip install`, con `loom-serve --model=model.json "--device=amdgpu://?completion_spin_ns=4294967295" --pool_backing=elastic --memory_bytes=33000000000 --listen=127.0.0.1:8080`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Throughput y latencia: 56,7-68,9 tok/s de decodificación; primer token entre 0,2 s (prompt corto) y 94,4 s (prompt de 127 846 tokens). Una petición simultánea.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B (este paquete, Q5_K_XL + DFlash) | 30B | 131072 | 56,7-68,9 tok/s en R9700; calidad no verificada | MIT (programas), pesos con licencia propia | GGUF vía Unsloth; configuración Loom en este repo |
| unsloth/Muse-Glimmer-1.5-30B-GGUF | 30B | no disponible | no disponible | no disponible | GGUF en Hugging Face |
| Otras alternativas de 30B | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Estado WIP: el autor indica explícitamente que la calidad de salida no está verificada.
- Fallo documentado de seguimiento de instrucciones: a 32K y 128K el modelo repitió el fichero de entrada en lugar de obedecer la instrucción.
- Los pesos no están incluidos en el repositorio; hay que descargarlos por separado de `unsloth/Muse-Glimmer-1.5-30B-GGUF`.
- Licencia: los programas son MIT, pero los pesos tienen su propia licencia, que no se detalla en la model card; hay que verificarla antes de uso comercial.
- Hardware muy específico: solo se documenta funcionamiento en Radeon AI PRO R9700 (RDNA4, gfx1201); no hay datos para CUDA ni para otras GPU AMD.
- Una sola petición simultánea: la configuración está pensada para un único request a la vez, lo que limita su uso en producción con concurrencia.
- Tasa de aceptación del drafter moderada (32-36 %), lo que reduce la ganancia efectiva de la decodificación especulativa.
- Idiomas soportados, sesgos y riesgo de alucinación: no disponible en la información proporcionada.
- Repositorio con 13 descargas y 0 likes; tamaño del repo 0,0 GB, coherente con que solo contiene configuración.

## Enlaces

- Repositorio del paquete: https://huggingface.co/prodbysimo/Muse-Glimmer-1.5-30B-UD-Q5_K_XL-DFlash2-loom-r9700
- Modelo base (GGUF): https://huggingface.co/unsloth/Muse-Glimmer-1.5-30B-GGUF
- Librería `hrx-loom`: no se proporciona enlace en la información disponible.

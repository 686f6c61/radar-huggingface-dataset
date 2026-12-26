# Xylolabs/gpt-oss-20b-Tenstorrent-Tensix-BFP4-Experts

## Resumen

Este repositorio contiene una cuantizacion post-entrenamiento del modelo openai/gpt-oss-20b, desarrollada por Xylolabs, empaquetada en los formatos propietarios bfloat4_b y bfloat8_b de Tenstorrent Tensix para su ejecucion en hardware Blackhole mediante tt-metal, ttnn y tt-forge. No es un modelo nuevo: reutiliza los pesos y la arquitectura del gpt-oss-20b de OpenAI (21B parametros totales, MoE con 3,6B activos) y los reempaca en dos carpetas, bfp4-packed y bfp8-packed, orientadas a inferencia en chips Tensix.

Su interes practico es que permite ejecutar un modelo de razonamiento de licencia Apache 2.0 sobre hardware Tenstorrent sin GPU NVIDIA, con requisitos de memoria muy contenidos: 13,246 GB la variante bfp4 y 22,802 GB la bfp8 (tamanos empaquetados). El repo incluye mediciones de rendimiento propias en TT-QuietBox 2 y un runner dedicado, tensix-runner.

Debe tenerse en cuenta que los pesos no son directamente cargables por transformers pese a declarar esa libreria en los metadatos: el flujo previsto es descargar la carpeta bfp*-packed y ejecutarla con tensix-runner, descomprimiendo a BF16 con la herramienta tensix-bfp-gptq cuando corresponda.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (heredada de openai/gpt-oss-20b); pesos empaquetados en block floating point Tensix |
| Parametros totales | 21B (modelo base; recuento no verificado en este repo) |
| Parametros activos | 3,6B (modelo base) |
| Longitud de contexto | 4096 posiciones (referido en la model card al explicar la metrica KL); el contexto maximo del modelo base no figura en la informacion disponible |
| Tipos de cuantizacion | bfloat4_b y bfloat8_b empaquetados; resto de capas en BF16; el modelo base se post-entreno con MXFP4 en los pesos MoE |
| Idiomas soportados | No disponible; la evaluacion KL cubre texto en ingles y coreano |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors empaquetados (carpetas bfp4-packed y bfp8-packed) |

Tabla de variantes del repo:

| Carpeta | Formatos | Tamano empaquetado (GB) | KL media |
|---|---|---:|---:|
| bfp4-packed/ | Expertos enrutados bfloat4_b; atencion y LM head bfloat8_b; resto BF16 | 13,246 | 0,0636 |
| bfp8-packed/ | Atencion, expertos enrutados y LM head bfloat8_b; resto BF16 | 22,802 | 0,0488 |

## Arquitectura y entrenamiento

La arquitectura es la del gpt-oss-20b de OpenAI: un transformer con mezcla de expertos (MoE) de 21B parametros totales y 3,6B activos, disenado para casos de baja latencia y uso local o especializado. El modelo base fue entrenado con el formato de respuesta harmony de OpenAI y, segun la model card del upstream, debe usarse con ese formato para funcionar correctamente. Los pesos MoE se cuantizaron con MXFP4 durante el post-entrenamiento, lo que permite ejecutar el modelo en unos 16 GB de memoria.

Sobre ese modelo, Xylolabs aplica una reempaquetacion y cuantizacion en block floating point especifica de Tensix: los expertos enrutados se almacenan en bfloat4_b o bfloat8_b, la atencion y la LM head en bfloat8_b, y el resto de capas permanece en BF16. El impacto de la cuantizacion se mide con divergencia KL frente al modelo sin cuantizar sobre 8.188 posiciones de texto plano en ingles y coreano, con valores de 0,0636 para bfp4 y 0,0488 para bfp8. La model card menciona paridad greedy 32/32 en Blackhole p300c y remite a BENCHMARKS.md para los PCC completos.

## Capacidades

- Generacion de texto con razonamiento configurable en tres niveles de esfuerzo (low, medium, high) heredados del modelo base.
- Cadena de pensamiento completa accesible al desarrollador, con etiquetas think que no estan pensadas para mostrarse al usuario final.
- Llamada a funciones y function calling nativo.
- Uso como agente: navegacion web, ejecucion de codigo Python y salidas estructuradas, segun la model card del upstream.
- Capacidad de fine-tuning sobre el modelo base.
- Idoneidad para despliegue comercial sin restricciones copyleft por licencia Apache 2.0.
- Ejecucion en hardware Tenstorrent Blackhole mediante tensix-runner y el Model Zoo de Xylolabs.

## Casos de uso

- Inferencia en hardware Tenstorrent: desplegar un modelo de razonamiento de 21B en TT-QuietBox 2 o en tarjetas Blackhole p300c sin GPU NVIDIA. El modelo encaja en memoria con la variante bfp4-packed (13,246 GB empaquetados) y alcanza 123,60 tokens/s de decodificacion a contexto vacio en un chip.
- Asistentes de programacion locales: aprovechar el function calling y la ejecucion de codigo Python del modelo base para agentes que reescriben codigo o ejecutan pruebas en entornos aislados.
- Procesamiento por lotes de analisis de texto con latencia controlada: con pp512 de 721,02 tokens/s en un chip y 1.146,40 en TP2, resulta viable para tareas de clasificacion, extraccion estructurada o resumen sobre documentos de hasta 4K posiciones.
- Prototipado de agentes criticos en seguridad: la cadena de pensamiento completa y la configuracion del esfuerzo de razonamiento permiten auditar como llega el modelo a una decision, algo util en tareas de compliance o revision de codigo antes de produccion.
- Desarrollo sobre hardware de bajo consumo: la variante bfp4 con 78,7 W medidos en un chip p300c permite despliegues en el borde siempre que el entorno acepte hardware Blackhole, con un coste de 0,569 J/token.
- Validacion de cuantizacion en pipelines propios: los datos de KL (8.188 posiciones en ingles y coreano) y los scripts de tensix-bfp-gptq sirven como referencia reproducible para equipos que hagan cuantizacion block floating point propia.

## Benchmarks y rendimiento

Mediciones de Xylolabs en Blackhole p300c (180 W TDP por chip, relojes de fabrica, batch 1, decodificacion trazada, MTP desactivado, ttnn 0.83.0, fuente de tensix-runner del 15 de diciembre de 2026):

| Carpeta | Chips | pp512 | tg128 d0 | d4096 | Sostenido | W | J/tok |
|---|---:|---:|---:|---:|---:|---:|---:|
| bfp4-packed/ | 1 | 721,02 | 123,60 | 119,00 | 138,46 | 78,7 | 0,569 |
| bfp8-packed/ | 1 | 686,97 | 91,05 | 90,63 | 86,61 | 70,5 | 0,814 |
| bfp4-packed/ | 2 (TP2) | 1.146,40 | 183,63 | 162,62 | 186,39 | 117,7 | 0,631 |
| bfp8-packed/ | 2 (TP2) | 1.050,40 | 147,56 | 137,43 | 155,79 | 132,4 | 0,850 |
| bfp4-packed/ | 4 (TP4) | 670,45 | 171,65 | 162,62 | 176,43 | 187,9 | 1,065 |
| bfp8-packed/ | 4 (TP4) | 996,60 | 180,24 | 164,77 | 177,84 | 197,8 | 1,112 |

Calidad de la cuantizacion: KL media de 0,0636 (bfp4) y 0,0488 (bfp8) sobre 8.188 posiciones de texto plano en ingles y coreano. Paridad greedy 32/32 frente al modelo de referencia en Blackhole p300c.

No hay en la informacion disponible resultados de benchmarks estandar del modelo base (MMLU, HumanEval, GSM8K) asociados a este repositorio.

## Requisitos de hardware

- Hardware objetivo: chips Tenstorrent Blackhole (mencionado p300c con 180 W TDP por chip); la ejecucion en Wormhole no se detalla en la model card.
- Memoria: los pesos empaquetados ocupan 13,246 GB (bfp4-packed) y 22,802 GB (bfp8-packed); el modelo base de OpenAI cabe en unos 16 GB de memoria segun su model card.
- Tamano del repo completo en Hugging Face: 34,2 GB, al contener ambas carpetas.
- Escalado: configuraciones verificadas con 1, 2 y 4 chips en paralelismo tensorial (TP2 y TP4). El escalado no es monotono: TP4 reduce el prefill de 1.146,40 a 670,45 tokens/s frente a TP2 en bfp4.
- Consumo medido: 78,7 W en bfp4 a un chip, hasta 197,8 W en bfp8 con cuatro chips.
- Despliegue: tensix-runner v0.2.0 o superior y tt-metal/ttnn 0.83.0; el modelo base gpt-oss-20b se post-entreno con MXFP4 para caber en 16 GB, pero esta variante requiere el formato empaquetado de Tensix, no una GPU NVIDIA.
- No se dispone de datos de ejecucion en tarjetas consumer (RTX serie 40/50) para esta variante concreta; el runner indicado es especifico de Tensix.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Hardware objetivo | Rendimiento |
|---|---|---|---|---|---|
| Xylolabs bfp4-packed (este repo) | 21B totales / 3,6B activos | 4K posiciones evaluadas | Apache 2.0 | Blackhole p300c | 123,60 tok/s tg128 en 1 chip; KL 0,0636 |
| Xylolabs bfp8-packed (este repo) | 21B totales / 3,6B activos | 4K posiciones evaluadas | Apache 2.0 | Blackhole p300c | 91,05 tok/s tg128 en 1 chip; KL 0,0488 |
| openai/gpt-oss-20b (modelo base) | 21B totales / 3,6B activos | No disponible en esta ficha | Apache 2.0 | GPU con ~16 GB de memoria | Sin cuantizacion Tensix; evals estandar no incluidas aqui |
| openai/gpt-oss-120b | 117B totales / 5,1B activos | No disponible en esta ficha | Apache 2.0 | Una GPU de 80 GB (H100, MI300X) | Mayor capacidad, mayor requisito de memoria |

No se dispone de comparativas con otros servidores de inferencia sobre Tenstorrent (por ejemplo, otras cuantizaciones para tt-metal) en la informacion proporcionada.

## Limitaciones y advertencias

- No sustituye al modelo base: es una reempaquetacion cuantizada de openai/gpt-oss-20b, con perdida de calidad medible (KL 0,0636 en bfp4 frente a 0,0488 en bfp8).
- La cuantizacion bfp4 degrada mas la salida que bfp8; para tareas sensibles a fidelidad conviene usar bfp8, a costa de un 72 % mas de memoria empaquetada.
- Los pesos estan atados al formato Tensix: no son cargables directamente en transformers ni en vLLM/llama.cpp sin la herramienta de descompresion a BF16 y el runner especifico. La libreria declarada en los metadatos, transformers, no implica compatibilidad directa.
- Requiere hardware Tenstorrent Blackhole; no hay GPU NVIDIA en el probado.
- El modelo base debe usarse con el formato harmony. Emplearlo con otros formatos de prompt puede producir errores, segun OpenAI.
- El modelo base expone cadena de razonamiento: no debe mostrarse al usuario final, y esa salida puede contener sesgos o informacion que no conviene filtrar al cliente.
- Riesgo de alucinacion no cuantificado en esta ficha; el modelo base no publica tasas de alucinacion en el material disponible.
- Cobertura idiomatica evaluada solo en ingles y coreano; no hay evidencia publicada sobre castellano ni otros idiomas en este repo.
- Limitacion de contexto: la evaluacion de rendimiento se hace con d4096; no se confirma contexto mayor.
- Licencia Apache 2.0 con las salvedades de la politica de uso upstream (USAGE_POLICY); se recomienda revisar LICENSE, USAGE_POLICY y NOTICE del repo.
- Advertencia de calidad del parseo: las etiquetas de schemas del modelo card usan tipografia con guion bajo y no se reproducen en esta ficha por convencion editorial.
- El autor declara ser un proyecto comunitario independiente, sin afiliacion ni patrocinio de Tenstorrent Inc.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Xylolabs/gpt-oss-20b-Tenstorrent-Tensix
- BFP4: https://huggingface.co/Xylolabs/gpt-oss-20b-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/openai/gpt-oss-20b
- gpt-oss-120b: https://huggingface.co/openai/gpt-oss-120b
- Model Zoo y guia de ejecucion: https://modelzoo.xylolabs.com/m/gpt-oss-20b-tenstorrent-tensix/
- Runner: https://github.com/XylolabsInc/tensix-runner
- Herramienta de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
- Repositorio de gpt-oss: https://github.com/openai/gpt-oss
- Formato harmony: https://github.com/openai/harmony
- Articulo gpt-oss (arXiv 2508.10925): https://arxiv.org/abs/2508.10925
- Blog de OpenAI: https://openai.com/index/introducing-gpt-oss/
- Guias de uso: https://cookbook.openai.com/topic/gpt-oss
- Sitio de prueba: https://gpt-oss.com

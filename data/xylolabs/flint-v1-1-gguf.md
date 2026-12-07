# Xylolabs/flint-v1.1-GGUF

## Resumen

Flint v1.1 GGUF es la distribución cuantizada del modelo base RecursiveSI/flint-v1.1, un modelo de lenguaje de tipo mixture-of-experts (MoE) desarrollado por Recursive para agentes de programación. El modelo cuenta con 39.785 millones de parámetros totales y aproximadamente 2.500 millones activos por token, lo que permite una inferencia relativamente económica pese a su tamaño total. Esta versión GGUF, publicada por Xylolabs, está pensada para su uso con llama.cpp y ofrece ocho niveles de cuantización, desde Q8_0 hasta Q2_K, además de una matriz de importancia (imatrix) para mejorar la calibración de las cuantizaciones de baja precisión.

El modelo está diseñado específicamente para tareas de agente sobre código: explorar repositorios, corregir errores, implementar funcionalidades y escribir tests. Soporta entrada y salida de texto, razonamiento y uso de herramientas multi-turno, con mejoras notables frente a la versión anterior en generalización entre distintos entornos de agente. La licencia Apache 2.0 facilita su adopción tanto en investigación como en producción comercial.

La relevancia de esta ficha radica en que ofrece una alternativa abierta y ejecutable localmente para flujos de trabajo de programación agéntica, con métricas de calidad de cuantización publicadas por el autor que permiten elegir el fichero adecuado según el hardware disponible. El contexto soportado en las configuraciones recomendadas es de 32.768 tokens.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-experts (MoE) transformer, base RecursiveSI/flint-v1.1 |
| Parametros totales | 39.785.287.456 (39,8 mil millones) |
| Parametros activos | Aproximadamente 2.500 millones por token |
| Longitud de contexto | 32.768 tokens en las configuraciones recomendadas |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M, Q4_K_S, IQ4_XS, Q3_K_M, Q2_K |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); el modelo base en safetensors BF16 |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos con 39,8 mil millones de parámetros totales y unos 2,5 mil millones activos por token, lo que reduce el coste computacional por token frente a un modelo denso del mismo tamaño. La información disponible no detalla el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO; estos datos deben considerarse no disponibles. El modelo está orientado al uso de herramientas y al razonamiento multi-paso, y la model card menciona que preserva la precisión bajo cuantización de 4 bits, lo que motivó la publicación de variantes cuantizadas para NVIDIA y Apple Silicon.

Esta distribución GGUF, preparada por Xylolabs, incluye una matriz de importancia (imatrix) que guía la cuantización de los tensores más sensibles. El autor advierte que el suelo de divergencia KL frente al BF16 de llama.cpp es alto porque pequeñas diferencias numéricas alteran el enrutamiento de algunos tokens hacia expertos distintos, un comportamiento característico de los modelos MoE. La model card recomienda llama.cpp v0.9.0 o superior y el uso de la plantilla Jinja (`--jinja`) para el formato de chat.

## Capacidades

- Generación de texto y razonamiento multi-paso orientado a tareas de programación.
- Uso de herramientas y function calling, con soporte de conversaciones multi-turno.
- Exploración de repositorios de código, localización y corrección de errores, implementación de funcionalidades y escritura de tests.
- Generalización entre distintos entornos de agente (harnesses), con reducción de errores en llamadas a herramientas según el autor.
- Capacidades de búsqueda amplia (WideSearch) y uso de servidores MCP.
- Modo de razonamiento explícito mediante etiquetas think, según la model card del modelo base.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Sin soporte de visión ni audio indicado en la información disponible.

## Casos de uso

- Corrección automática de errores en repositorios: el modelo puede recibir un informe de fallo y el contexto del código para localizar la causa y proponer un parche, aprovechando su entrenamiento específico en SWE-bench y su ventana de 32K tokens.
- Implementación de funcionalidades guiada por especificación: integrado en un agente que lee el repositorio, planifica los cambios y genera código y tests, adecuado por su soporte de tool calling y razonamiento multi-paso.
- Agente de CI/CD: conectado a pipelines que ejecutan tests y devuelven errores, el modelo puede iterar sobre las correcciones en varios turnos hasta que la suite pase.
- Asistente de revisión de código: análisis de diferencias y detección de regresiones en pull requests, con explicaciones razonadas y referencias a ficheros concretos.
- Automatización de tareas de mantenimiento: actualización de dependencias, migraciones de API y refactorizaciones repetitivas en las que el modelo consulta documentación mediante herramientas de búsqueda.
- Despliegue local en estaciones de trabajo: gracias a las cuantizaciones Q2_K y Q4_K_M, puede ejecutarse en GPUs de consumo como la RTX 4090 o la RTX 5090, lo que permite flujos de programación agéntica sin enviar código a servicios externos.
- Servicio de agente en servidor: con Q8_0 en una H100 o H200, se puede ofrecer un endpoint compatible con OpenAI para equipos de desarrollo internos.

## Benchmarks y rendimiento

Resultados publicados por el autor del modelo base (temperatura 1.0, top-p 0.95, top-k 20):

| Benchmark | Resultado |
|---|---|
| Terminal-Bench 2.1 | 64,5 % |
| SWE-bench Pro v2 | 91,5 % |
| SWE-bench Verified | 76,6 % |
| MCP-Atlas (filtrado) | 66,8 % |
| WideSearch | 66,6 % |
| IFEval | 96,2 % |

Calidad de las cuantizaciones GGUF frente a BF16 (divergencia KL y acuerdo top-1):

| Cuantizacion | Tamano | WikiText-2 KL | Top-1 | Chat KL | Top-1 | Held-out KL | Top-1 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Q2_K | 14,650 GB | 2,715807 | 45,20 % | 2,745751 | 49,03 % | 4,443271 | 25,90 % |
| Q3_K_M | 19,100 GB | 1,049115 | 68,20 % | 0,844621 | 75,93 % | 0,943493 | 70,16 % |
| IQ4_XS | 21,325 GB | 0,891303 | 69,93 % | 0,706253 | 76,29 % | 0,848865 | 70,01 % |
| Q4_K_S | 22,688 GB | 0,753238 | 74,93 % | 0,619480 | 79,66 % | 0,705433 | 76,00 % |
| Q4_K_M | 24,167 GB | 0,712905 | 75,63 % | 0,571636 | 80,91 % | 0,648530 | 77,75 % |
| Q5_K_M | 28,314 GB | 0,477939 | 81,15 % | 0,378760 | 85,23 % | 0,435723 | 83,23 % |
| Q6_K | 32,721 GB | 0,384132 | 83,73 % | 0,286282 | 87,09 % | 0,372698 | 85,42 % |
| Q8_0 | 42,350 GB | 0,267400 | 87,51 % | 0,212938 | 89,90 % | 0,280755 | 88,14 % |

## Requisitos de hardware

- VRAM estimada: desde unos 14,7 GB con Q2_K hasta unos 42,4 GB con Q8_0, a los que hay que sumar la memoria para el contexto (32K tokens) y el estado de la caché KV.
- RTX 4090 o RTX 3090 (24 GB): Q2_K con contexto de 32K.
- RTX 5090 (32 GB): Q4_K_M con contexto de 32K.
- RTX 6000 Ada o 2 x 24 GB (48 GB): Q6_K con contexto de 32K.
- H100 (80 GB), RTX PRO 6000 Blackwell (96 GB), DGX Spark (128 GB unificada), Mac Studio M5 Max (128 GB unificada), H200 (141 GB), B200 (192 GB), Mac Studio M5 Ultra (256 GB y 512 GB) y B300 (288 GB): Q8_0 con contexto de 32K.
- Cabe en GPUs de consumo: sí, con Q2_K en 24 GB y Q4_K_M en 32 GB; las cuantizaciones superiores requieren más memoria.
- Opciones de despliegue: llama.cpp (versión 0.9.0 o superior), con `llama-cli -hf Xylolabs/flint-v1.1-GGUF:Q4_K_M --jinja -ngl 99 -c 32768`; el modelo base dispone de kit de servicio SGLang. No se indica compatibilidad explícita con vLLM, Ollama o TGI en la información disponible.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la información proporcionada. El modelo base se posiciona como MoE de 39,8 mil millones de parámetros con unos 2,5 mil millones activos y licencia Apache 2.0; para una comparación rigurosa sería necesario contrastar con otros MoE de tamaño y propósito similares, pero no se han aportado cifras en esta búsqueda.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la información disponible; como modelo entrenado sobre datos web y de código, es previsible que herede sesgos de esas fuentes.
- Riesgo de alucinación: no se cuantifica en la model card; en tareas de código, las propuestas de parche deben validarse con tests antes de aplicarse.
- Contexto limitado a 32K tokens en las configuraciones recomendadas, lo que puede ser insuficiente para repositorios muy grandes sin troceado o recuperación.
- Idiomas soportados no documentados; el enfoque declarado es el código y el inglés técnico.
- La cuantización Q2_K muestra una degradación severa (25,90 % de acuerdo top-1 en held-out), por lo que no es recomendable para producción más allá de pruebas.
- El suelo de KL frente a BF16 es alto por el enrutamiento de expertos; conviene validar la cuantización elegida con evaluaciones propias.
- Licencia Apache 2.0: permite uso comercial, pero deben respetarse el fichero NOTICE y las condiciones de la licencia.
- Rendimiento de benchmarks reportado por el autor con ajustes concretos de muestreo y arneses; los resultados pueden variar en otros entornos.

## Enlaces

- Repositorio GGUF: https://huggingface.co/Xylolabs/flint-v1.1-GGUF
- Modelo base: https://huggingface.co/RecursiveSI/flint-v1.1
- Organización RecursiveSI: https://huggingface.co/RecursiveSI
- Motor local: https://github.com/recursive-oss/rec
- Documentación: https://docs.recursive.com/getting-started
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Release de llama.cpp v0.9.0: https://github.com/ggml-org/llama.cpp/releases/tag/v0.9.0
- Repositorio de herramientas de cuantización de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq

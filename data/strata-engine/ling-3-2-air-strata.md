# strata-engine/Ling-3.2-Air-Strata

## Resumen

Ling-3.2-Air-Strata es un empaquetado de cuantizacion del modelo Ling-3.2-Air de Ant Group (publicado bajo la organizacion inclusionAI), preparado por strata-engine para su uso con el motor de inferencia local Strata. Se trata de un modelo de lenguaje de arquitectura Mixture-of-Experts (MoE) con 124.000 millones de parametros totales y aproximadamente 5.500 millones de parametros activos por token, lo que permite ejecutarlo en hardware de consumo mediante una estrategia que mantiene las partes activas en la VRAM de la GPU y el resto en la memoria del sistema.

El modelo resuelve el problema de desplegar localmente modelos de gran escala sin depender de servicios en la nube ni de cuentas de usuario. Segun la model card, ha sido probado en tarjetas graficas desde 12 GB de VRAM y en equipos Mac, con una ventana de contexto por defecto de hasta 128K tokens, suficiente para documentos largos y conversaciones multi-turno extensas.

La relevancia actual radica en la combinacion de un modelo MoE de gran capacidad con un motor de inferencia optimizado para hardware modesto, alcanzando velocidades superiores a 100 tokens por segundo en una RTX 5090 y hasta 94,8 tokens por segundo en un MacBook con M5 Max. La licencia MIT facilita su adopcion tanto en entornos de investigacion como comerciales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE), transformer |
| Parametros totales | 124.000 millones (124B) |
| Parametros activos | aproximadamente 5.500 millones (5,5B) por token |
| Longitud de contexto | 128K tokens por defecto |
| Tipos de cuantizacion | Formato propietario Strata (SQ-96, segun el nombre del pack); no se detallan otros formatos |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | Formato propio de Strata (no safetensors ni GGUF estandar); incluye archivo opcional MTP de menos de 1 GB |

## Arquitectura y entrenamiento

El modelo base Ling-3.2-Air emplea una arquitectura Mixture-of-Experts, en la que cada token activa unicamente una fraccion reducida de los 124B parametros totales (alrededor de 5,5B). Esta dispersion permite que el coste computacional por token sea mucho menor que el de un modelo denso del mismo tamano, lo que hace viable su ejecucion en hardware de consumo cuando el motor de inferencia gestiona adecuadamente la memoria.

El empaquetado Strata anade un archivo opcional de decodificacion especulativa (MTP, multi-token prediction) de menos de 1 GB que acelera la generacion en tarjetas con suficiente VRAM; segun la model card, en GPUs NVIDIA con 24 GB o menos no aporta ganancia y el motor no lo utiliza. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en la informacion proporcionada.

## Capacidades

- Generacion de texto en modo conversacional y de continuacion de documentos largos.
- Razonamiento multi-paso y respuesta a preguntas complejas.
- Procesamiento de contextos extensos de hasta 128K tokens.
- Decodificacion especulativa mediante el archivo MTP opcional para acelerar la generacion.
- Ejecucion local sin conexion ni cuenta de usuario.
- Compatibilidad con el motor Strata para despliegue en GPU y Mac.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades multimodales (vision, audio): no disponible; la model card advierte que el modelo original podria leer imagenes y video, pero el pack se describe como solo texto y el pipeline es text-generation.
- Capacidades multilingues: no disponible.

## Casos de uso

- Asistencia conversacional local: el modelo puede mantener dialogos multi-turno con contexto largo gracias a su ventana de 128K tokens, sin enviar datos a servicios externos, lo que resulta adecuado para entornos con requisitos de privacidad.
- Analisis de documentos extensos: resumen y extraccion de informacion de contratos, informes o articulos de decenas de miles de tokens en una sola pasada, aprovechando la ventana de contexto completa.
- Desarrollo de software asistido: generacion y revision de codigo en un entorno local integrado en el editor mediante el endpoint compatible con la API de OpenAI que expone Strata en http://127.0.0.1:8080/v1.
- Prototipado e investigacion: experimentacion con un modelo MoE de 124B en una sola GPU de consumo o en un Mac, sin costes de API ni dependencia de infraestructura cloud.
- Procesamiento por lotes en estacion de trabajo: generacion de contenido, clasificacion o transformacion de textos a velocidades de 39 a 122 tokens por segundo segun el hardware, suficiente para tareas de volumen moderado.
- Educacion y demos: ejecucion de un modelo de gran escala en aulas o entornos de demostracion con equipos de 12 GB de VRAM o superiores, mostrando el funcionamiento interno de un MoE sin infraestructura dedicada.
- Automatizacion de flujos internos: integracion en scripts y pipelines locales que requieran generacion de texto con contexto largo y sin latencia de red.

## Benchmarks y rendimiento

La model card no publica resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros). Si se documentan mediciones de velocidad de inferencia con el motor Strata 0.2.25 sobre 11 maquinas:

| Hardware | Velocidad de generacion (tokens/s) | Velocidad de prompt (tokens/s) |
|---|---|---|
| RTX 5090 | 101 a 122 | 3.139 |
| Apple M5 Max | 75,9 a 94,8 | 1.028 |
| RTX 4090 | 58,4 | 2.505 |
| RTX 3090 | 57,9 | 1.212 |
| Radeon AI PRO R9700 | 45,2 a 57,1 | 1.092 |
| DGX Spark | 39,2 a 51,7 | 1.068 |
| RTX 5080 | 50,1 | 1.981 |
| RTX 5070 Ti | 49,0 | 1.726 |
| Strix Halo | 28,1 a 42,6 | no medido |
| RTX 5060 Ti | 40,2 | no medido |
| RTX 5070 | 39 | no medido |

En equipos con 64 GB de RAM (frente a los 128 GB o mas de los equipos de la tabla) la velocidad desciende a entre 6 y 21,8 tokens por segundo en las mismas pruebas.

No se han publicado resultados de benchmarks de calidad en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: probado en tarjetas desde 12 GB; el modelo completo ocupa 86,85 GB de descarga y el resto se mantiene en RAM del sistema.
- RAM del sistema: los equipos de referencia cuentan con 128 GB o mas; con 64 GB funciona pero con velocidades de 6 a 21,8 tokens por segundo.
- GPUs recomendadas: RTX 5090, RTX 4090, RTX 3090, RTX 5080, RTX 5070 Ti, RTX 5070, RTX 5060 Ti, Radeon AI PRO R9700, DGX Spark y Apple M5 Max.
- Cabe en GPU de consumo: si, desde 12 GB de VRAM combinados con memoria del sistema suficiente.
- Opciones de despliegue: motor Strata (aplicacion de escritorio para Windows, Linux y Mac, o instalacion por terminal); expone un endpoint compatible con la API de OpenAI en http://127.0.0.1:8080/v1. No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: segun la tabla anterior, de 39 a 122 tokens por segundo en generacion y de 1.028 a 3.139 tokens por segundo en procesamiento de prompt en los equipos de gama alta.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Ling-3.2-Air-Strata | 124B totales, 5,5B activos | 128K | MIT | Hugging Face, motor Strata |
| Qwen3.8-Flash (mencionado en el ecosistema Strata) | no disponible | no disponible | no disponible | motor Strata |
| Hy4-Flash (mencionado en el ecosistema Strata) | no disponible | no disponible | no disponible | motor Strata |

No se dispone de datos suficientes sobre modelos comparables de la misma categoria para establecer una comparacion cuantitativa de rendimiento. La informacion disponible solo confirma que el ecosistema Strata soporta otras familias de modelos MoE de gran escala, como Qwen3.8-Flash y Hy4-Flash, sin detallar sus especificaciones.

## Limitaciones y advertencias

- La model card incluye avisos de verificacion pendientes: no confirma si el pack procesa imagenes o video, aunque el pipeline declarado es text-generation.
- El requisito de version del motor (Strata 0.2.25 o superior) se infiere del nombre del archivo de datos; en la fecha de publicacion la ultima version publica era 0.2.24, sin la familia Ling en el repositorio.
- El significado exacto de "SQ-96" en el nombre del formato de cuantizacion no se documenta.
- No se especifican los idiomas soportados, lo que impide garantizar un rendimiento adecuado en castellano u otras lenguas.
- No hay datos publicados de benchmarks de calidad, por lo que no es posible evaluar su rendimiento frente a alternativas sin pruebas propias.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no se documentan medidas especificas de mitigacion.
- Sesgos conocidos: no disponible.
- El uso comercial esta permitido por la licencia MIT, pero se recomienda verificar las condiciones del modelo base inclusionAI/Ling-3.2-air.
- El rendimiento depende criticamente de la RAM del sistema y del slot PCIe de la GPU; con 64 GB de RAM la velocidad cae hasta 6 tokens por segundo.
- El archivo MTP opcional no aporta mejoras en GPUs NVIDIA de 24 GB o menos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/strata-engine/Ling-3.2-Air-Strata
- Modelo base: https://huggingface.co/inclusionAI/Ling-3.2-air
- Repositorio del motor Strata: https://github.com/Niko1221/Strata
- Releases de Strata: https://github.com/Niko1221/Strata/releases
- Sitio web de Strata: https://stratallm.org/
- Documentacion y acceso local: https://www.stratat.com/en

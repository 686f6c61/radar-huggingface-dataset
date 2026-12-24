# prithivMLmods/microsoft-Sico-GUI-4B-GGUF

## Resumen

Sico-GUI-4B es un agente multimodal de interfaz grafica para Android desarrollado por Microsoft (linea Sico), publicado el 4 de diciembre de 2026 y afinado a partir de Qwen/Qwen3.5-4B. Recibe la captura de pantalla actual del telefono, la tarea en lenguaje natural y los resumenes de pasos previos, y emite un bloque de razonamiento, un resumen de paso y una accion estructurada en XML (`<tool_call>`) con operaciones `click`, `type`, `scroll`, `navigate` y `answer`, normalizadas sobre una rejilla de coordenadas `[0, 1000]`.

El modelo tiene 4.326.350.848 parametros (aproximadamente 4B) y una ventana de contexto de 262.144 tokens, lo que permite mantener trazas de interaccion largas dentro de un unico prompt. Se entreno en siete rondas de co-evolucion datos-modelo; la ronda final uso 102.817 ejemplos (90.830 trayectorias de emulador y 11.987 ejemplos de capacidades UI del State Machine Graph) durante unas 3,4 jornadas en 8 GPU NVIDIA H20. En AndroidWorld (116 tareas, media de 3 ejecuciones) pasa del 37,4 % del modelo base al 54,3 % de tasa de exito.

Esta publicacion concreta, `prithivMLmods/microsoft-Sico-GUI-4B-GGUF`, es la conversion a GGUF con cuantizacion por importancia (imatrix) y soporte de prediccion multi-token (MTP) para decodificacion especulativa local sin modelo borrador. Es relevante porque permite ejecutar un agente GUI de 4B en hardware de consumo con llama.cpp y llama-cli, con licencia MIT, algo poco comun en el segmento de agentes de computer-use.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal vision-language con cabezas de prediccion multi-token (MTP) para decodificacion especulativa |
| Parametros totales | 4.326.350.848 (aprox. 4B) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | BF16, IQ4_NL, IQ4_XS, IQ3_M, IQ3_S, IQ3_XS, IQ3_XXS, IQ2_M, IQ2_S, IQ2_XS, IQ2_XXS, Q3_K_L, Q3_K_M, Q3_K_S, Q2_K (imatrix / importancia) |
| Idiomas soportados | Ingles (en) |
| Licencia | MIT |
| Formato de pesos | GGUF (cuantizado), con variantes MTP; el modelo base esta en Transformers |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B, un transformer multimodal con codificador de vision y proyector, y se afina mediante co-evolucion datos-modelo en siete iteraciones. El ajuste emplea LoRA de rango 16 (`alpha=32`) aplicado a todas las capas lineales del modelo de lenguaje, manteniendo congelados el codificador de vision y el proyector. El conjunto de la ronda final combina 90.830 trayectorias de emulador con 11.987 ejemplos de capacidades UI derivados de un State Machine Graph (SMG), acumulados en aproximadamente 3,4 dias sobre 8 tarjetas NVIDIA H20. No se indica en la informacion disponible si hubo fases de RLHF o DPO.

La innovacion destacada es el formato GGUF con MTP: en lugar de recurrir a un modelo borrador externo, se integran cabezas adicionales en la propia arquitectura que predicen varios tokens futuros por pasada, acelerando la inferencia local. El modelo razona explicitamente antes de actuar (bloque de razonamiento, resumen de paso y llamada de herramienta en XML) y normaliza las coordenadas de accion a una rejilla `[0, 1000]`, lo que desacopla las acciones de la resolucion concreta de pantalla. La distribucion incluye tambien el harness Sico-GUI de codigo abierto y una plantilla de prompt de sistema.

## Capacidades

- Generacion de acciones GUI estructuradas en XML (`<tool_call>`) con las operaciones `click`, `type`, `scroll`, `navigate` y `answer`.
- Razonamiento visible por pasos con resumen de cada accion ejecutada.
- Comprension de imagenes: interpreta la captura de pantalla actual como entrada principal.
- Tool calling / function calling mediante la llamada de herramienta en XML normalizada.
- Operacion como agente multi-paso, encadenando acciones con resumenes de pasos previos dentro de contexto largo.
- Control de aplicaciones Android sobre emulador y dispositivo real (categoria computer-use / mobile-agent).
- Ventana de contexto de 262.144 tokens para trazas extensas de interaccion.
- Decodificacion especulativa nativa mediante MTP en las variantes GGUF correspondientes.
- Idiomas: solo ingles en tareas y prompts.
- Modo de razonamiento explicito antes de la accion (sin etiquetas propietarias documentadas mas alla del bloque de razonamiento).

## Casos de uso

- Automatizacion de pruebas en CI/CD para aplicaciones Android: el agente ejecuta guiones de tareas en natural sobre emulador, genera trazas de razonamiento y resumen por paso que sirven como evidencia de regresion funcional.
- Agentes de soporte remoto para dispositivos moviles: dado un objetivo del usuario en ingles, el modelo navega ajustes, abre aplicaciones y completa tareas repetitivas con confirmacion por pasos.
- RPA de bajo coste en moviles: automatizacion de flujos internos (registro de gastos, extraccion de datos de pantallas, cambio de configuracion) sin modelos de vision en la nube.
- Investigacion en computer-use y agentes GUI: serve como baseline de 4B con harness y plantilla de prompt abiertos para comparar tecnicas de planificacion, memoria de pasos o recompensas.
- Prototipado offline en hardware de consumo: las cuantizaciones IQ4_XS/IQ4_NL (2,62-2,71 GB) permiten ejecutar el agente en portatiles o equipos sin GPU dedicada mediante llama.cpp, con utilidad para demos y pruebas de campo.
- Evaluacion de decodificacion especulativa: las variantes MTP permiten medir en local la ganancia de throughput frente a GGUF convencionales sin borrador.
- Generacion de datos sinteticos de trayectorias: el modelo puede anotar capturas y producir acciones etiquetadas en la rejilla `[0, 1000]` para entrenar o validar otros agentes.

## Benchmarks y rendimiento

| Benchmark | Modelo | Resultado |
|---|---|---|
| AndroidWorld (116 tareas, media de 3 ejecuciones) | Sico-GUI-0.8B | 29,0 % |
| AndroidWorld (116 tareas, media de 3 ejecuciones) | Sico-GUI-2B | 41,1 % |
| AndroidWorld (116 tareas, media de 3 ejecuciones) | Qwen3.5-4B (base) | 37,4 % |
| AndroidWorld (116 tareas, media de 3 ejecuciones) | Sico-GUI-4B | 54,3 % (+17,0 puntos sobre base) |
| AndroidWorld (116 tareas, media de 3 ejecuciones) | Sico-GUI-9B | 61,5 % |

No se han publicado resultados de benchmarks en la informacion disponible para MMLU, HumanEval, GSM8K ni otras tareas generales.

## Requisitos de hardware

- BF16 completo: 8,67 GB de pesos; requiere aproximadamente 10-12 GB de VRAM con margen para contexto y vision.
- IQ4_XS / IQ4_NL: 2,62-2,71 GB de pesos; caben en GPU de consumo desde 8 GB (RTX 3060 Ti, RTX 4060, RTX 4070) y en Apple Silicon con 8-16 GB unificados.
- IQ3_M: 2,26 GB; opcion para equipos con 6 GB de VRAM.
- IQ2_M / IQ2_XXS: 1,68-1,87 GB; solo para restricciones extremas de memoria, con perdida de calidad apreciable.
- GPU recomendadas para produccion: A100 80 GB, H100 o H20 para contexto completo de 262.144 tokens; en consumo, RTX 4090 o RTX 3090 permiten contextos largos con cuantizacion 4 bits.
- Despliegue: llama.cpp y llama-cli (formato GGUF, soporte MTP), vLLM 0.24.0 y Transformers para el modelo base; tambien text-generation-inference segun los tags del repositorio.
- Latencia y throughput: no disponibles en la informacion proporcionada; las variantes MTP estan pensadas para acelerar la inferencia local mediante decodificacion especulativa.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | AndroidWorld | Licencia | Formato disponible |
|---|---|---|---|---|---|
| Sico-GUI-4B (esta version GGUF) | 4,33B | 262.144 | 54,3 % | MIT | GGUF (BF16 a Q2_K), Transformers |
| Sico-GUI-2B | 2B (aprox.) | No disponible | 41,1 % | MIT | No disponible en la informacion |
| Sico-GUI-9B | 9B (aprox.) | No disponible | 61,5 % | MIT | No disponible en la informacion |
| Qwen3.5-4B (base) | 4B (aprox.) | No disponible | 37,4 % | No disponible en la informacion | Transformers |
| Otros agentes GUI abiertos | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Solo soporta ingles; las tareas en otros idiomas no estan cubiertas por el entrenamiento.
- Entrenado y evaluado unicamente sobre entorno Android (emulador y AndroidWorld); el rendimiento en escritorio, iOS u otras plataformas no esta documentado.
- Las cuantizaciones de 2 y 3 bits (IQ2_*, IQ3_*, Q2_K) presentan perdida de calidad apreciable que puede degradar la precision de las coordenadas `[0, 1000]` y la fiabilidad de las acciones.
- Riesgo de alucinacion en la identificacion de elementos de UI y en las trazas de razonamiento; se recomienda validar con el State Machine Graph del harness y no ejecutar acciones destructivas sin supervision.
- Los resultados de AndroidWorld corresponden a la media de 3 ejecuciones sobre 116 tareas; la varianza entre ejecuciones no se detalla.
- El repo pesa 88,6 GB por acumular muchas cuantizaciones; descargar solo el archivo necesario.
- Requiere el harness Sico-GUI y la plantilla de prompt de sistema para obtener el comportamiento documentado; con prompts genericos el formato XML puede no respetarse.
- Licencia MIT del modelo; los terminos del modelo base Qwen3.5-4B no quedan detallados en la informacion disponible y conviene revisarlos antes de un uso comercial intensivo.
- No hay datos publicados de sesgos, latencia en produccion ni coste por tarea.

## Enlaces

- Repositorio GGUF: https://huggingface.co/prithivMLmods/microsoft-Sico-GUI-4B-GGUF
- Modelo base: https://huggingface.co/microsoft/Sico-GUI-4B
- Archivo BF16: https://huggingface.co/prithivMLmods/microsoft-Sico-GUI-4B-GGUF/blob/main/microsoft-Sico-GUI-4B.BF16.gguf
- Archivo IQ4_XS (recomendado): https://huggingface.co/prithivMLmods/microsoft-Sico-GUI-4B-GGUF/blob/main/microsoft-Sico-GUI-4B.IQ4_XS.gguf
- Archivo IQ4_NL (recomendado): https://huggingface.co/prithivMLmods/microsoft-Sico-GUI-4B-GGUF/blob/main/microsoft-Sico-GUI-4B.IQ4_NL.gguf
- Modelo base en la familia: https://huggingface.co/Qwen/Qwen3.5-4B
- Paper, blog, repositorio del harness y demo: no disponibles en la informacion proporcionada.

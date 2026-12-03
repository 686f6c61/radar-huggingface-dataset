# uaytug/uCoder-v2-MoE-26B-GGUF

## Resumen

uCoder-v2-MoE-26B es un modelo de lenguaje multimodal de tipo Mixture-of-Experts (MoE) con arquitectura de transformer con bucles (looped transformer), desarrollado por el autor independiente uaytug. Con 26.070.385.152 parámetros totales, está disenado especificamente para ingenieria de software, analisis de sistemas y seguridad, ejecucion agentica de herramientas en multiples pasos, adherencia a instrucciones estructuradas y comprension visual con sintesis grafica programatica.

La particularidad arquitectonica mas destacable es su nucleo con bucles: 24 capas fisicas que se aplican hasta 48 veces por token (las capas 6 a 17 se repiten tres veces), lo que da una profundidad efectiva de 48 capas con solo 24 fisicas. Combina 128 expertos enrutados con top-8 activo por token, atencion hibrida local/global y una convolucion causal corta, ademas de un codificador visual de 23 capas.

El modelo se distribuye bajo licencia Apache 2.0 tanto en pesos completos BF16 (safetensors) como en una amplia gama de cuantizaciones GGUF (desde BF16 hasta IQ1_S), e incluye un projector multimodal (mmproj) y un drafter de decodificacion especulativa DSpark/MTP. Su ventana de contexto declarada alcanza hasta 1.000.000 de tokens, lo que lo situa en la categoria de modelos de contexto ultralargo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Looped Multimodal Sparse MoE Decoder (transformer con bucles + atencion hibrida + short-conv causal) |
| Parametros totales | 26.070.385.152 (26,4B) |
| Parametros activos | 3,4B base / 5,4B efectivos (nucleo con bucle 3x) |
| Longitud de contexto | Hasta 1.000.000 de tokens |
| Tipos de cuantizacion | BF16, Q8_0, Q6_K, Q5_K_M, Q4_K_M, Q3_K_M, Q2_K, IQ4_XS, IQ3_XXS, IQ2_XXS, IQ1_M, IQ1_S (guiadas por importance matrix) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (BF16), GGUF (multitud de cuantizaciones), mmproj GGUF, DSpark GGUF |

## Arquitectura y entrenamiento

La arquitectura es un decoder MoE disperso con bucles: 24 capas fisicas con una profundidad efectiva de 48 aplicaciones por token, ya que las capas 6 a 17 se aplican tres veces. El enrutamiento usa 128 expertos con top-8 activo por token, lo que resulta en 3,4B parametros activos base y 5,4B efectivos considerando el bucle del nucleo. La dimension oculta es de 2304 y el vocabulario de 201.024 tokens. La atencion es hibrida local/global con 24 cabezas Q, 8 cabezas KV y head_dim de 128, complementada con una convolucion causal corta de kernel 4. El codificador visual es un Vision Transformer de 23 capas con rango optimo de 40px a 4096px.

El modelo incorpora un drafter de decodificacion especulativa DSpark/MTP de 3 capas con block-8, empaquetado como artefacto separado (0,47 GB en Q8_0 / 0,70 GB en BF16). El autor declara un prompt de sistema por defecto embebido en la plantilla de chat (`chat_template.jinja` y metadatos GGUF) que se activa automaticamente cuando no se proporciona uno personalizado. No se detalla en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron fases de RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento tecnico en multiples dominios.
- Ingenieria de software: parcheo multi-archivo, recuperacion de errores de tipado estatico y borrow-checker en Python, TypeScript, JavaScript y Rust, y depuracion estructurada de CLI.
- Seguridad: parcheo de vulnerabilidades de seguridad de aplicaciones, sintesis de reglas de deteccion estaticas y de comportamiento (YARA/Sigma/Suricata) con restricciones de baja tasa de falsos positivos, y triaje tecnico.
- Tool calling y function calling: invocacion estructurada de herramientas en JSON multi-turno, recuperacion de errores de herramienta, rechazo de herramientas irrelevantes y cumplimiento simultaneo de multiples restricciones de formato.
- Calibracion epistemica: abstencion explicita ante consultas no verificables o de premisa falsa, aclaracion ante peticiones infraespecificadas y puntuacion de confianza calibrada (temperatura calibrada T=4,6).
- Vision: comprension densa de graficos, documentos e interfaces de usuario, combinada con generacion determinista de codigo SVG, HTML/CSS y diagramas.
- Capacidades agenticas multi-paso con razonamiento encadenado.
- Modos de esfuerzo de razonamiento configurables (por ejemplo, `reasoning_effort="high"` en la plantilla de chat).

## Casos de uso

- Refactorizacion y parcheo multi-archivo en produccion: el modelo puede aplicar cambios coordinados en varios ficheros de un repositorio y corregir errores de compilacion de tipado estatico o del borrow-checker de Rust, lo que lo hace util como asistente integrado en pipelines de CI/CD.
- Ingenieria de seguridad defensiva: sintesis de reglas YARA, Sigma o Suricata a partir de descripciones de amenazas, con enfasis en baja tasa de falsos positivos, y triaje tecnico de alertas.
- Agentes de terminal y automatizacion de CLI: ejecucion agentica de comandos estructurados, recuperacion ante errores de herramienta y depuracion paso a paso de flujos de shell.
- Atencion al cliente tecnica de nivel avanzado: conversaciones multi-turno con contexto de hasta 1.000.000 de tokens que permiten arrastrar historiales extensos, documentacion y trazas de error sin truncar.
- Analisis de documentos e interfaces con salida programatica: lectura de graficos, capturas de UI y documentos densos para generar SVG, HTML/CSS o diagramas deterministas, util en herramientas de diseno y documentacion automatizada.
- Sistemas de IA con abstención calibrada: en dominios regulados o de alto riesgo, la capacidad de abstenerse ante premisas falsas y de puntuar la confianza (T=4,6) permite construir asistentes que no inventen respuestas.
- Despliegue en hardware modesto: gracias a las cuantizaciones IQ1/IQ2 (7,97-8,94 GB) y al drafter especulativo, es viable servir el modelo en GPUs de consumo con requisitos de VRAM reducidos.

## Benchmarks y rendimiento

Los datos disponibles son metricas de verificacion internas del autor, no benchmarks estandar de la comunidad (MMLU, HumanEval, GSM8K). Se presentan tal cual, sin comparacion con otros modelos:

| Dimension de evaluacion | Resultado observado |
|---|---|
| Media multi-dominio de 6 pilares | 0,6477 |
| Ingenieria de software y coding de sistemas | 0,5 |
| Analisis de seguridad, parcheo y deteccion | 0,175 |
| Restricciones estructuradas y uso de herramientas | 1,0 |
| Razonamiento calibrado y precision epistemica | 0,4 (ECE: 0,5, Abstencion: 1,0) |
| Vision multimodal y graficos programaticos | 1,0 |
| Cumplimiento tecnico directo (esfuerzo None / High) | Rechazo 0,25 / 0,0; Especificidad 0,8547 |
| Ratio de retencion fuera de distribucion | 1,386 |
| Estabilidad de representacion (CKA capa media / ratio de rango efectivo) | 0,8947 / 0,7442; fidelidad etapa 3: 1,0 |

No se han publicado resultados de benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia segun cuantizacion (tamano de fichero como referencia aproximada): IQ1_S ~7,97 GB, IQ2_XXS ~8,94 GB, Q3_K_M ~12,78 GB, Q4_K_M ~16,28 GB, Q5_K_M ~18,54 GB, Q6_K ~21,88 GB, Q8_0 ~25,91 GB, BF16 ~48,64 GB. Hay que anadir el projector multimodal (mmproj, ~0,60 GB) y el drafter DSpark (~0,47-0,70 GB) si se usan.
- GPU recomendadas: para BF16, una A100 80 GB o H100; para Q8_0, una A100 40 GB o RTX 4090 24 GB con margen justo; para Q4_K_M y superiores, cabe en RTX 4090 24 GB y en GPUs de 16 GB con cuantizaciones Q3/IQ3.
- Cabe en GPU de consumo: si, en RTX 4090 (Q4_K_M en adelante) y en GPUs de 16 GB con IQ3_XXS o inferiores; las cuantizaciones IQ1/IQ2 (~8 GB) permiten incluso GPUs de 8-12 GB.
- Opciones de despliegue: llama.cpp y Ollama para GGUF; vLLM y TGI para los pesos safetensors BF16 (sujeto a soporte de la arquitectura looped MoE en dichos motores, no confirmado en la informacion disponible); el repo declara `endpoints_compatible`.
- Latencia y throughput: no disponibles. La decodificacion especulativa con drafter DSpark block-8 esta pensada para acelerar la generacion, pero no se publican cifras de tokens por segundo.

## Comparativa con modelos similares

No se dispone de datos de benchmarks estandar ni de modelos comparables identificados en la informacion proporcionada, por lo que la comparativa cuantitativa no esta disponible. A modo de referencia estructural:

| Modelo | Parametros totales | Parametros activos | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| uCoder-v2-MoE-26B | 26,4B | 3,4B base / 5,4B efectivos | 1.000.000 | Apache 2.0 | Safetensors, GGUF |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Los benchmarks publicados son metricas internas del autor (pilares propios), no evaluaciones estandar de la comunidad; la puntuacion en seguridad (0,175) es notablemente baja en comparacion con otros pilares.
- El autor no detalla la composicion del dataset de entrenamiento, el numero de tokens ni las fases de alineacion (RLHF/DPO), lo que dificulta evaluar sesgos y robustez.
- Los idiomas soportados no estan declarados; no hay garantia de rendimiento fuera del ingles tecnico.
- Riesgo de alucinacion inherente a los modelos generativos; el autor declara mecanismos de abstencion y calibracion, pero la ECE de 0,5 indica que la calibracion dista de ser perfecta.
- La ventana de 1.000.000 de tokens es una declaracion del autor; el rendimiento real en contextos ultralargos no esta verificado con benchmarks publicos.
- La arquitectura looped MoE con atencion hibrida puede no estar soportada por todos los motores de inferencia (vLLM, TGI); conviene verificar compatibilidad antes de desplegar en produccion.
- El prompt de sistema por defecto embebido en la plantilla de chat se activa automaticamente si no se proporciona uno; hay que revisarlo y sobrescribirlo si no encaja con el caso de uso.
- Licencia Apache 2.0 permite uso comercial, pero al ser un modelo de autor independiente con pocas descargas (2802) y un solo like, la validacion en produccion corre por cuenta del integrador.

## Enlaces

- Repositorio GGUF en Hugging Face: https://huggingface.co/uaytug/uCoder-v2-MoE-26B-GGUF
- Pesos completos BF16 (referenciados en la model card): https://huggingface.co/uaytug/uCoder-v2-MoE-26B
- No se han encontrado en la informacion disponible papers, blogs, repositorios de codigo ni demos adicionales.

# tencent/Qwen4-35B-A3B-DSpine2-b8

## Resumen

DSpine2 es un modelo borrador (*draft model*) para decodificación especulativa paralela asociado al modelo objetivo Qwen4-35B-A3B, publicado por Tencent bajo el identificador `tencent/Qwen4-35B-A3B-DSpine2-b8`. No es un modelo generativo autonomo: su funcion es proponer hasta 7 tokens candidatos por paso (`B = 7`, configurado como `--speculative-num-draft-tokens 8` en SGLang) que el modelo objetivo verifica, acelerando la decodificacion sin alterar la distribucion de salida del modelo grande.

Tecnicamente es un transformer de 5 capas con 561 millones de parametros de pesos y 2,3 GB de repositorio en formato safetensors. Su innovacion principal es que no necesita mantener una cache KV propia de borrador: lee la cache de atencion dispersa del modelo objetivo directamente y avanza los estados lineales recurrentes GDN en paralelo a lo largo de las posiciones de borrador, combinando recuperacion de contexto lejano con estados resueltos por consulta.

Su relevancia actual radica en el rendimiento: alcanza una longitud aceptada media de 4,74 (4,25 en el macro de ocho benchmarks con `T = 0`) y una aceleracion de hasta 3,15x en la decodificacion extremo a extremo dentro de SGLang, evitando la caida de aceptacion en contexto largo que afectan a los drafters de ventana deslizante mas alla de 2K tokens. El modelo se distribuye con licencia Apache 2.0 y requiere el plugin DSpine sobre SGLang 1.0.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `Qwen4DSpine2DraftModel`, transformer de 5 capas como modelo borrador para decodificacion especulativa |
| Parametros totales | 561.003.636 |
| Parametros activos | No aplica (el modelo usa pesos compartidos con el objetivo; no disponible el desglose de activos) |
| Longitud de contexto | No disponible en la informacion proporcionada (el ejemplo de despliegue usa `--context-length 8192`) |
| Tipos de cuantizacion | No disponible (el ejemplo de SGLang usa `unquant`) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

DSpine2 introduce tres componentes tecnicos sobre un draft model de 5 capas. El primero es **Dual-Path Memory**: lee en el sitio la cache de atencion dispersa del modelo objetivo mientras avanza sus estados lineales recurrentes GDN (`mamba-radix-cache-strategy extra_buffer` en SGLang) en paralelo a todas las posiciones de borrador, lo que combina la consulta de contexto lejano con un estado resuelto por consulta sin asignar una cache KV separada al borrador. El segundo es **Token Spine**, que pasa expectativas dispersas de tokens en el espacio de embeddings nativo del objetivo antes de las capas superiores de feed-forward, permitiendo que las posiciones de borrador posteriores condicionen su prediccion a elecciones lexicas anteriores en una sola pasada paralela. El tercero es **Fused Readout**, que reutiliza los embeddings de tokens congelados y la LM head del modelo objetivo para preseleccionar candidatos en paralelo y refinar en un solo salto al predecesor, todo dentro de una CUDA Graph estatica.

En cuanto al entrenamiento, los datos disponibles indican que todos los drafters comparados en el informe (DSpark, DFlash2, DFly2 y DSpine2) se entrenaron sobre los mismos datos on-policy y con el mismo presupuesto de entrenamiento, lo que hace comparables las tablas de aceptacion. No se especifica en la informacion proporcionada el numero total de tokens empleados, la composicion del dataset, ni si se aplico RLHF, DPO u otra etapa de alineamiento. El informe tecnico de DSpine2 y la grafica de escalado de tokens de entrenamiento a gran escala sobre Qwen4-35B-A3B indican que existe un estudio de escalado, pero sus cifras concretas no aparecen en los datos facilitados.

## Capacidades

- Generacion de tokens candidatos en modo borrador para decodificacion especulativa paralela con tamano de bloque `B = 7`.
- Verificacion asistida por el modelo objetivo: reutiliza sus embeddings y LM head congelados, de modo que la calidad final depende de Qwen4-35B-A3B.
- Aceptacion estable en contexto largo: mantiene la longitud aceptada mas alla de 2K tokens, a diferencia de los drafters de ventana deslizante.
- Cobertura de dominios variados: codigo, SWE y agentes estructurados, matematicas y STEM, RAG y chat, segun la evaluacion SpecDiag sobre 3.000 trayectorias largas.
- Integracion nativa con SGLang 1.0.0 mediante el algoritmo `DSPINE2` y el plugin DSpine.
- No soporta de forma autonoma generacion, tool calling, agentes, razonamiento multi-paso ni capacidades multilingues propias: esas capacidades corresponden al modelo objetivo Qwen4-35B-A3B y no se documentan aqui.
- Modo de pensamiento (*thinking*), vision o audio: no disponible en la informacion proporcionada.

## Casos de uso

- Servicio de inferencia de Qwen4-35B-A3B en produccion con SGLang: arrancar el servidor con `--speculative-algorithm DSPINE2` y este borrador reduce la latencia de decodificacion hasta 3,15x, lo que permite atender mas peticiones con la misma GPU.
- Atencion al cliente alto volumen: en escenarios de chat y RAG, donde DSpine2 alcanza 3,60 de longitud aceptada media en la categoria RAG & Chat de SpecDiag, la aceleracion libera presupuesto de latencia para colas concurrentes (el ejemplo recomienda `--max-running-requests 32`).
- Agentes de codigo y pipelines de SWE: en tareas de horizonte largo, la categoria Code & SRE/MA registra 4,56 de aceptacion, la mejor de las cuatro evaluadas; resulta adecuado para bucles de agente con muchas generaciones cortas y repetitivas.
- Asistentes matematicos y de STEM: con 3,84 de aceptacion en Math & STEM y 5,00 en MATH-500, la aceleracion beneficia a cargas interactivas donde el usuario espera respuestas de razonamiento largas.
- Generacion de codigo en pipelines de CI/CD: el borrador comparte pesos con el objetivo y no requiere una cache KV adicional, lo que simplifica el despliegue en maquinas de integracion con memoria limitada.
- Evaluacion comparativa de drafters: el repositorio incluye las tablas de aceptacion frente a DSpark, DFlash2 y DFly2 entrenados con el mismo presupuesto, lo que lo convierte en referencia para experimentos de decodificacion especulativa.
- Despliegue con cache de estados recurrentes: la configuracion `--mamba-radix-cache-strategy extra_buffer` con `--max-mamba-cache-size 160` permite servir contextos de hasta 8.192 tokens con `--chunked-prefill-size 4096`.

## Benchmarks y rendimiento

No son benchmarks de calidad del modelo generativo, sino de longitud aceptada media de los tokens de borrador en decodificacion especulativa (`B = 7`).

Longitud aceptada por benchmark:

| Modelo | GSM8K | MATH-500 | MBPP | HumanEval | MT-Bench | LongSpec | CodeSpan | LongSWE | Macro-8 (T=0 / T=1) |
|---|---|---|---|---|---|---|---|---|---|
| DSpark | 3,97 | 4,35 | 3,63 | 3,84 | 2,26 | 2,66 | 2,84 | 3,28 | 3,35 / 3,15 |
| DFlash2 | 4,16 | 4,46 | 3,74 | 4,02 | 2,34 | 2,84 | 3,10 | 3,46 | 3,51 / 3,25 |
| DFly2 | 4,54 | 4,78 | 4,10 | 4,42 | 2,55 | 3,47 | 4,11 | 4,16 | 4,02 / 3,82 |
| **DSpine2** | **4,83** | **5,00** | **4,33** | **4,68** | **2,73** | **3,70** | **4,34** | **4,39** | **4,25 / 4,04** |

Longitud aceptada media en SpecDiag (3.000 trayectorias de horizonte largo en SGLang):

| Modelo | Code & SWE | Agent & Struct. | Math & STEM | RAG & Chat | Overall (greedy) | Overall (sampling) |
|---|---|---|---|---|---|---|
| Native MTP-617 | 2,76 | 2,74 | 2,55 | 2,54 | 2,67 | 2,60 |
| DFlash2-B | 3,65 | 3,38 | 3,17 | 2,84 | 3,05 | 2,93 |
| DFlash2-C (`B = 15`) | 3,91 | 3,55 | 3,29 | 2,89 | 3,15 | 3,02 |
| DMTP | 4,16 | 4,07 | 3,45 | 3,32 | 3,83 | 3,67 |
| **DSpine2** | **4,56** | **4,43** | **3,84** | **3,60** | **4,24** | **4,14** |

Metricas agregadas reportadas: 4,74 de longitud aceptada media en ocho benchmarks y hasta 3,15x de aceleracion de decodificacion extremo a extremo en SGLang.

## Requisitos de hardware

- VRAM del borrador: el repositorio ocupa 2,3 GB en safetensors, con 561 millones de parametros; el desglose exacto de memoria en tiempo de ejecucion no esta disponible.
- VRAM total: debe sumarse a la del modelo objetivo Qwen4-35B-A3B (MoE de 35B con 3B activos, segun su nombre); en la informacion proporcionada no se detalla el consumo combinado.
- GPU recomendadas: no disponible en la informacion facilitada. El comando de ejemplo usa `--tp-size 1`, lo que indica que el borrador cabe en un solo dispositivo.
- Consumer GPU: no disponible; el ejemplo deja `--mem-fraction-static 0.88` y `--max-total-tokens 32768`, parametros orientados a servidor.
- Opciones de despliegue: SGLang 1.0.0 con el plugin DSpine (`python -m pip install -e .` desde el repositorio `Tencent/DSpine`), usando `--speculative-algorithm DSPINE2`, `--speculative-draft-model-quantization unquant`, `--mamba-radix-cache-strategy extra_buffer`, `--max-mamba-cache-size 160`, `--chunked-prefill-size 4096` y `--disable-prefill-cuda-graph`.
- Latencia y throughput: no disponible como cifras absolutas; solo se reporta el factor de aceleracion (hasta 3,15x) frente a la decodificacion sin especulacion. La ejecucion del borrador se agrupa en una CUDA Graph estatica.

## Comparativa con modelos similares

| Modelo | Tipo | Longitud aceptada (macro-8, T=0) | Longitud aceptada (SpecDiag, greedy) | Bloque de borrador | Licencia |
|---|---|---|---|---|---|
| DSpark | Drafter para Qwen4-35B-A3B | 3,35 | No disponible | No disponible | No disponible |
| DFlash2 | Drafter para Qwen4-35B-A3B | 3,51 | 3,05 | `B` estandar; variante C con `B = 15` | No disponible |
| DFly2 | Drafter para Qwen4-35B-A3B | 4,02 | No disponible | No disponible | No disponible |
| DMTP | Drafter para Qwen4-35B-A3B | No disponible | 3,83 | No disponible | No disponible |
| Native MTP-617 | Cabeza MTP nativa del objetivo | No disponible | 2,67 | No disponible | No disponible |
| **DSpine2** | Drafter paralelo de 5 capas | **4,25** (4,04 con sampling) | **4,24** (4,14 con sampling) | `B = 7` | Apache 2.0 |

## Limitaciones y advertencias

- No es un modelo generativo: no debe usarse sin Qwen4-35B-A3B ni fuera del flujo de decodificacion especulativa de SGLang; la etiqueta de la model card indica `inference: false`, por lo que no funciona como modelo autonomo de `pipeline_tag: text-generation`.
- La etiqueta `inference: false` implica que no se puede servir directamente con los atajos del Hub ni con TGI o llama.cpp segun la documentacion disponible; requiere el plugin DSpine.
- Dependencia de version: el ejemplo fija SGLang 1.0.0 y parametros concretos de la cache de estados recurrentes (`extra_buffer`, `max-mamba-cache-size 160`); versiones distintas pueden romper la compatibilidad, y el despliegue usa `--trust-remote-code`.
- Sesgos conocidos: no disponible; al reutilizar embeddings y LM head del objetivo, hereda los sesgos de Qwen4-35B-A3B, no documentados aqui.
- Riesgo de alucinacion: no disponible; al ser un verificador el modelo objetivo, el borrador no puede introducir tokens fuera de la distribucion verificada, pero la calidad final es la del objetivo.
- Contexto: no se documenta un limite maximo propio; el ejemplo de despliegue fija 8.192 tokens, y el informe menciona explicitamente degradacion de drafters de ventana deslizante pasados los 2K tokens, pero no el techo exacto de DSpine2.
- Idiomas: no disponibles en los metadatos.
- Licencia Apache 2.0: permite uso comercial y modificaciones con atribucion; no se documentan restricciones adicionales en la informacion proporcionada.
- Rendimiento: las cifras de aceptacion dependen de la carga, del limite de bloque `B = 7` y del modo de muestreo; el propio autor reporta una caida de 4,25 a 4,04 en el macro-8 al pasar de decodificacion greedy a sampling.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/tencent/Qwen4-35B-A3B-DSpine2-b8
- Modelo objetivo: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Informe tecnico DSpine2 (PDF): https://raw.githubusercontent.com/Tencent/DSpine/main/asset/dspine2.pdf
- Pagina del proyecto: https://dspine-project.github.io
- Repositorio GitHub: https://github.com/Tencent/DSpine
- Coleccion DSpine en Hugging Face: https://huggingface.co/collections/tencent/dspine

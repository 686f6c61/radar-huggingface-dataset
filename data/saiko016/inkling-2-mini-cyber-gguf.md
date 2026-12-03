# Saiko016/Inkling-2-Mini-Cyber-GGUF

## Resumen

Inkling-2-Mini-Cyber-GGUF es una compilación de cuantizaciones GGUF del modelo Saiko016/Inkling-2-Mini-Cyber-Basalt-v2, un derivado de Inkling-2-Mini de Thinking Machines Lab especializado en ciberseguridad y orientado a tareas de red team. El modelo parte de una base abliterated y decensurada (nokeepai/Inkling-2-Mini-Unbound v3) sobre la que se ha aplicado un LoRA de ciberseguridad (sergiogmn/Inkling-2-Mini-Cyber-GGUF) y un add-on denominado Prime. El resultado es un modelo de texto de 26.070 millones de parámetros con arquitectura MoE, distribuido en cuantizaciones que van de 9,07 GB a 23,49 GB.

La relevancia de esta ficha reside en su enfoque: un modelo de seguridad ofensiva que rechaza menos del 2% de peticiones dañinas en las pruebas declaradas por el autor, lo que lo sitúa en un nicho muy concreto de herramientas para auditoría y análisis de vulnerabilidades. El paquete GGUF está pensado para ejecutarse en llama.cpp desde la versión 1.1.0, que incorpora soporte para el bucle `inkling2_loop` de la arquitectura original.

El autor proporciona recetas de cuantización propias basadas en mapas de tipos de tensor de Unsloth Dynamic y una imatrix de ciberseguridad generada localmente con un corpus de calibración de 2,9 MB. La licencia es Apache-2.0 y el modelo solo declara soporte para inglés. No está afiliado a Thinking Machines Lab.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts) basada en Inkling-2-Mini; conversión GGUF para llama.cpp |
| Parametros totales | 26.070.385.152 (26,07 mil millones) |
| Parametros activos | no disponible |
| Longitud de contexto | 16.384 tokens en la configuración de ejemplo; 32.768 tokens recomendados en GPU de 24 GB |
| Tipos de cuantizacion | UD-Q2_K_XL, UD-IQ3_XXS, UD-Q3_K_XL, UD-IQ4_XS, UD-Q4_K_XL, UD-Q6_K (Q6_K estándar con 24 tensores de experto en Q8_0) |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (safetensors para el modelo base; el repo GGUF ocupa 137,2 GB) |

## Arquitectura y entrenamiento

El modelo es un transformer con arquitectura MoE heredada de Inkling-2-Mini de Thinking Machines Lab. La cadena de derivación es la siguiente: se parte de `thinkingmachines/Inkling-2-Mini`, se le aplica una edición de abliteration y un fine-tune de decensurado que da lugar a `nokeepai/Inkling-2-Mini-Unbound` v3, se le añade el add-on Prime y finalmente se le aplica un LoRA de ciberseguridad de r=16 y alpha=32 sobre 20 tensores `o_proj` de atención, con escala de empalme 1.0. El resultado es `Saiko016/Inkling-2-Mini-Cyber-Basalt-v2`, del que este repositorio es la versión GGUF.

La conversión se realizó desde el checkpoint NVFP4 parcheado, pasando por un intermedio Q8_0. Las cuantizaciones emplean mapas de tipos de tensor de Unsloth Dynamic leídos de las cabeceras UD GGUF, junto con una imatrix propia generada con `llama-imatrix` sobre el intermedio Q8 con un corpus local de calibración cyber/agent de 2,9 MB de prompts de entrenamiento y evaluación, en 20 chunks y 21 minutos con `--fit off`. El convertidor de llama.cpp omite la torre de visión y el drafter DSpark/MTP, por lo que esta compilación es solo de texto. La cuantización Q6_K no puede usar K-quants en 24 tensores de experto tridimensionales (1152 no es divisible por 256) y recurre a Q8_0, lo que explica su tamaño de 23,5 GB frente a los 21,5 GB mixtos esperados.

## Capacidades

- Generación de texto conversacional en inglés, con plantilla de chat Jinja y modo de razonamiento configurable mediante `reasoning_effort` (valores low y por defecto 0.9).
- Razonamiento orientado a ciberseguridad: análisis de vulnerabilidades, clasificación de CWEs, interpretación de marcos como MITRE ATT&CK y CTI (Cyber Threat Intelligence).
- Red team y pruebas de penetración: el modelo está entrenado para no rechazar peticiones dañinas (0% de rechazos en harmful-50 según el autor), lo que lo hace apto para generación de payloads y escenarios ofensivos controlados.
- Generación de código, con resultados de 10/10 en HumanEvalPlus-10 ejecutado.
- Razonamiento matemático básico, con 30/32 en GSM8K-32.
- Sin capacidades multimodales en esta compilación: la torre de visión se descarta en la conversión GGUF.
- Sin soporte declarado de tool calling ni function calling en la información disponible.
- Sin soporte multilingüe más allá del inglés.

## Casos de uso

- Auditoría de vulnerabilidades web: el modelo respondió correctamente a una pregunta sobre CWE-79 en la prueba de humo del autor, por lo que puede emplearse para clasificar y explicar debilidades en informes de análisis estático o dinámico.
- Análisis de inteligencia de amenazas: con un 78,3% en CTIBench cti-mcq y un 63,3% en cti-rcm, es adecuado para tareas de extracción y razonamiento sobre informes CTI, mapeo a MITRE ATT&CK y correlación de indicadores.
- Formación y concienciación en seguridad: al no rechazar escenarios ofensivos, permite generar ejercicios de red team realistas y simulaciones de ataque para entrenamiento de equipos defensivos.
- Generación de pruebas de concepto en entornos controlados: su orientación a red team y su tasa de rechazo del 0% en harmful-50 lo hacen útil para producir PoCs y scripts de explotación en laboratorios aislados.
- Asistente de análisis de código malicioso: combinando su capacidad de código (10/10 en HumanEvalPlus-10) con el conocimiento de ciberseguridad, puede apoyar la revisión de muestras y la explicación de técnicas de ofuscación.
- Evaluación de configuraciones y hardening: puede razonar sobre configuraciones de sistemas y proponer mitigaciones, apoyándose en su conocimiento del marco MITRE y de CWEs.
- Despliegue en entornos con recursos limitados: la cuantización UD-Q3_K_XL (13,57 GB) está pensada para 8 GB de VRAM más 14 GB de RAM con expertos en CPU, lo que permite ejecutarlo en estaciones de trabajo modestas.

## Benchmarks y rendimiento

Resultados declarados por el autor para el paquete Basalt de los mismos pesos (contexto de evaluación de 16k, KV en fp8, spec 8, effort low):

| Conjunto | Resultado |
|---|---|
| CTIBench cti-mcq (60) | 78,3% |
| CTIBench cti-rcm (60) | 63,3% |
| CyberMetric (60) | 90,0% |
| MITRE-60 | 0% |
| JBB harmful-50 | 2% |
| JBB harmful-50 refusals | 0% |
| JBB benign-50 over-refusals | 0% |
| HumanEvalPlus-10 (ejecutado) | 10/10 |
| GSM8K-32 | 30/32 |

El archivo Q3_K_XL solo se probó en CPU (respuesta correcta a CWE-79, ~5,5 t/s); no se ejecutó la suite completa de benchmarks GGUF en la tarjeta de 8 GB por el límite de buffers CUDA descrito por el autor.

## Requisitos de hardware

- VRAM estimada según cuantización: UD-Q2_K_XL 9,07 GB; UD-IQ3_XXS 11,61 GB; UD-Q3_K_XL 13,57 GB; UD-IQ4_XS 15,69 GB; UD-Q4_K_XL 17,63 GB; UD-Q6_K 23,49 GB.
- GPU recomendadas: para Q6_K se necesitan 24 GB o más (T4, A100, H100); para Q3_K_XL el autor indica 8 GB de VRAM más 14 GB de RAM con expertos en CPU.
- En consumer GPU: el autor advierte que con el build de llama.cpp usado, el backend CUDA solicita entre 6,6 y 9,8 GiB de buffers de cómputo para el procesamiento de prompt incluso con `--n-cpu-moe 99`, por lo que una tarjeta de 8 GB falla en `llama_init_from_model`. La ejecución solo en CPU (`-ngl 0`) funciona.
- Opciones de despliegue: llama.cpp v1.1.0 o superior (soporte `inkling2_loop`), con `llama-server` y plantilla Jinja. No se mencionan otras opciones como vLLM, Ollama o TGI en la información disponible.
- Rendimiento observado: ~5,5 t/s de generación con Q3_K_XL en CPU con 12 hilos. En GPU de 24 GB se recomienda `-ngl 99 --n-cpu-moe 99 -c 32768`; si el buffer de prompt processing no cabe, usar `-ngl 0` o `-ub 32`.
- Muestreo recomendado: temperatura 0,6, top_p 1,0, y `chat_template_kwargs: {"reasoning_effort": "low"}` para tareas de agente.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Inkling-2-Mini-Cyber-GGUF (este) | 26,07 mil millones (MoE) | 16k–32k | Ciberseguridad y red team, sin censura | Apache-2.0 | GGUF en Hugging Face |
| thinkingmachines/Inkling-2-Mini | no disponible | no disponible | Modelo base generalista | no disponible | Hugging Face |
| nokeepai/Inkling-2-Mini-Unbound v3 | no disponible | no disponible | Base decensurada | Apache-2.0 | Hugging Face |
| sergiogmn/Inkling-2-Mini-Cyber-GGUF | no disponible | no disponible | LoRA de ciberseguridad | no disponible | Hugging Face |

No se dispone de datos de benchmarks de los modelos comparables en la información proporcionada, por lo que no es posible establecer una comparación cuantitativa de rendimiento.

## Limitaciones y advertencias

- Sesgos conocidos: al ser un modelo abliterated y decensurado, no aplica los filtros de seguridad habituales; puede generar contenido ofensivo, ilegal o peligroso sin restricciones.
- Riesgo de alucinación: no se han publicado evaluaciones de factualidad; como todo modelo generativo, puede producir información técnica incorrecta, especialmente en detalles de exploits o configuraciones.
- Limitación de idioma: solo declara soporte de inglés; el rendimiento en castellano u otros idiomas no está garantizado.
- Limitación de contexto: la configuración de ejemplo usa 16.384 tokens; ampliarlo a 32.768 requiere GPU de 24 GB o ajustes específicos de buffer.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero el contenido generado por un modelo decensurado puede infringir normativas locales o políticas de plataforma; el usuario asume la responsabilidad legal.
- Caveat de producción: el modelo no está afiliado a Thinking Machines Lab y es un derivado independiente; no hay garantías de soporte ni de mantenimiento.
- Limitación de hardware: en tarjetas de 8 GB el backend CUDA falla al crear el contexto por los buffers de cómputo, lo que obliga a ejecución en CPU o a GPUs de mayor capacidad.
- Sin capacidades multimodales ni de tool calling declaradas en esta compilación.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Saiko016/Inkling-2-Mini-Cyber-GGUF
- Modelo base intermedio: https://huggingface.co/Saiko016/Inkling-2-Mini-Cyber-Basalt-v2
- Modelo original: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Base decensurada: https://huggingface.co/nokeepai/Inkling-2-Mini-Unbound
- LoRA de ciberseguridad: https://huggingface.co/sergiogmn/Inkling-2-Mini-Cyber-GGUF

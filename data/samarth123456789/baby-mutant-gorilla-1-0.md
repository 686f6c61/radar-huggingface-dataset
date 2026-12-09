# Samarth123456789/baby-mutant-gorilla-1.0

## Resumen

Baby-Mutant-Gorilla-1.0 es un modelo de lenguaje experimental publicado por el usuario Samarth123456789 en Hugging Face. Se trata de un ensamblaje de tipo Mixture-of-Experts (MoE) de cuatro expertos construido sobre el tronco denso de un supuesto Qwen3.8-27B, empaquetado como GGUF con arquitectura declarada `qwen35moe`. El modelo incorpora una innovacion poco habitual: un "bucle virtual" que reproduce las capas 24-39 dos veces con un residual amortiguado, anadiendo profundidad computacional sin incrementar el numero de parametros.

Con 95.348.678.144 parametros totales, el modelo declara aproximadamente 61.120 millones de parametros activos por token mediante enrutamiento top-2 sobre cuatro expertos enrutados, mas un experto compartido por capa. Se publican dos variantes de cuantizacion: Tier1-Flagship (78,24 GiB, 7,05 BPW) orientada a maxima precision y Tier2-STEM (47,48 GiB, 4,28 BPW) optimizada para velocidad en tarjetas de 48 GB.

El modelo es relevante como artefacto de investigacion sobre tecnicas de ensamblaje de expertos y reutilizacion de capas, pero el propio autor advierte que se trata de un experimento con suites de evaluacion muy reducidas (30 y 24 prompts) y que no debe interpretarse como un modelo de frontera. La licencia es "other" y el unico idioma declarado es el ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con bucle virtual (arquitectura GGUF `qwen35moe`), tronco denso de 64 capas |
| Parametros totales | 95.348.678.144 (95,35B) |
| Parametros activos | Aproximadamente 61,12B por token (top-2 routing); 68,45B enrutados en cuatro expertos, 17,11B en expertos compartidos, 9,78B en atencion/DeltaNet/embeddings |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF: Tier1 con Q6_K, Q8_0 y F32; Tier2 con IQ4_XS, IQ3_S, IQ3_XXS, Q6_K, Q8_0 y F32 |
| Idiomas soportados | Ingles (en) |
| Licencia | other |
| Formato de pesos | GGUF (dos ficheros: Tier1-Flagship y Tier2-STEM) |

## Arquitectura y entrenamiento

El modelo parte de un tronco denso normalizado a 64 capas de solo texto (atribuido a Qwen3.8-27B, con 26,90B parametros) y le anade cuatro expertos enrutados procedentes de BAAI/AREX-2, sabicap/sabi-noema y Qwen3.8-Queen-27B, mas el propio tronco. El ensamblaje usa tamano oculto 5120, `moe_intermediate_size` de 17408 y un experto compartido por capa. La innovacion central es el bucle virtual sobre las capas 24-39: se realizan dos pasadas sobre un bloque de 16 capas con peso residual amortiguado (`--loop-alpha 0.40`), una extrapolacion contrastiva LoopCD sobre el estado oculto (`--loopcd-omega 0.35`, `--loopcd-margin 0.25`) y una penalizacion de router (0.20) que impide que la segunda pasada reseleccione el experto top-1 de la primera. La primera pasada enruta top-1; un experimento con top-2 en la pasada 1 regreso en codigo (6/10 frente a 8/10) y fue descartado.

Los pesos fisicos siguen siendo 64 capas, pero los modulos de memoria asignan 80 ranuras logicas de KV/DeltaNet para que ambas pasadas no compartan estado recurrente. El bucle esta implementado como un parche C++ acotado (`bmg_rerouted_loop_fixed.patch`, 70 KB) restringido a los directorios `src/`, `ggml/`, `common/`, `include/` y `tools/`. No se detalla en la informacion disponible el volumen de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO; el proceso descrito es de ensamblaje y cuantizacion, no de entrenamiento desde cero. La calibracion de cuantizacion uso una imatrix de 80 fragmentos (aproximadamente 40K tokens; 46% codigo, 22% herramientas/JSON, 22% STEM, 10% prosa) con cobertura de 192/192 tensores de expertos.

## Capacidades

- Generacion de texto conversacional en ingles, con modo de razonamiento interno (etiquetas think) que consume tokens antes de la respuesta final.
- Razonamiento STEM: el autor reporta una mejora estable de +1 acierto sobre el tronco denso en la suite de 30 prompts (8/10 frente a 7/10).
- Generacion de codigo, incluyendo codigo con tests, aunque con variabilidad entre ejecuciones (±1-2 aciertos) y sensibilidad a la cuantizacion en la variante Tier2.
- Tool calling y function calling: paridad con el modelo base en las suites medidas, con fallos concentrados en diferencias estrictas de formato de argumentos.
- Razonamiento multi-paso (multi-hop STEM) evaluado en el slice duro de 24 prompts.
- Capacidades multilingues limitadas al ingles segun la model card.
- No se declaran capacidades de vision, audio ni otros modos.

## Casos de uso

- Experimentacion en investigacion sobre MoE y reutilizacion de capas: el modelo sirve como banco de pruebas para estudiar el efecto del bucle virtual y del enrutamiento top-2 sobre calidad y coste computacional, gracias a que el parche C++ y las recetas de cuantizacion estan documentados.
- Razonamiento STEM asistido en local: con la variante Tier2-STEM en una GPU de 48 GB se obtiene un modelo de 95B con velocidad 1,78 veces mayor que Tier1, adecuado para resolver problemas conceptuales de fisica, matematicas o ingenieria donde la latencia importa.
- Generacion de codigo con verificacion obligatoria: el modelo puede producir funciones y tests, pero el flujo de trabajo realista exige ejecutar tests unitarios en CI para filtrar los fallos de sintaxis que el autor reconoce en la variante Tier2.
- Prototipado de agentes con tool calling: al mantener paridad con el tronco denso en llamadas a herramientas, puede integrarse en pipelines de agentes para tareas de formato JSON y seleccion de funciones, aceptando que los errores de argumentos estrictos requeriran validacion posterior.
- Evaluacion comparativa de cuantizaciones GGUF: las dos recetas publicadas (7,05 BPW y 4,28 BPW) permiten medir en primera persona el impacto de la precision en un modelo MoE con bucle, un caso poco comun en la literatura abierta.
- Despliegue educativo y demos: con llama.cpp u otro runtime compatible con GGUF y el parche incluido, sirve para demostrar tecnicas de ensamblaje de expertos en cursos o talleres, siempre que se presente como artefacto de investigacion y no como producto.

## Benchmarks y rendimiento

Resultados propios del autor, deterministicos (temperatura 0, top_p 1, max-tokens 1280, timeout 600). Suite de 30 prompts (10 codigo / 10 herramientas / 10 STEM):

| Modelo | Codigo | Herramientas | STEM |
|---|---|---|---|
| Qwen3.8-27B denso (referencia, 26,9B) | 9/10 | 6/10 | 7/10 |
| Tier1-Flagship (95,4B), ejecucion 1 | 9/10 | 6/10 | 8/10 |
| Tier1-Flagship (95,4B), ejecucion 2 | 7/10 | 6/10 | 8/10 |
| Tier1-Flagship (95,4B), steerA | 7/10 | 6/10 | 8/10 |
| Tier2-STEM (95,4B), control | 8/10 | 6/10 | 7/10 |

Slice duro validado de 24 prompts (8 codigo verificados por ejecucion / 8 herramientas estrictas / 8 STEM multi-hop):

| Modelo | Codigo | Herramientas | STEM |
|---|---|---|---|
| Qwen3.8-27B denso (26,9B) | 4/8 | 5/8 | 7/8 |
| Tier1-Flagship (95,4B) | 4/8 | 5/8 | 7/8 |

El autor indica que los resultados en GPQA Diamond y LiveCodeBench no se midieron por coste (100-140 horas de GPU en una A40) y que cualquier tabla al respecto seria una hipotesis, no un dato. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: Tier1-Flagship ocupa 78,24 GiB en disco y no cabe completa en una GPU de 48 GB; el autor indica que 47 capas de expertos se descargan a RAM del host en ese escenario, con la penalizacion de velocidad correspondiente. Tier2-STEM ocupa 47,48 GiB y esta disenada para caber en una tarjeta de 48 GB.
- GPU recomendadas: el autor cita una A40 para sus pruebas. Para Tier1 completa se necesitan aceleradores con 80 GB o mas (A100 80GB, H100 80GB); para Tier2, tarjetas de 48 GB (A6000, L40S, RTX 6000 Ada). No se documentan pruebas en GPUs de consumo.
- GPU de consumo: no hay datos que confirmen que ninguna de las dos variantes quepa en GPUs consumer de 24 GB o menos; el tamano de los ficheros lo hace inviable sin offloading agresivo a RAM.
- Opciones de despliegue: llama.cpp con el parche C++ incluido (`bmg_rerouted_loop_fixed.patch`), dado que la arquitectura `qwen35moe` con bucle virtual no es estandar. No se mencionan vLLM, TGI ni Ollama como compatibles.
- Latencia y throughput: el autor afirma que Tier2-STEM es 1,78 veces mas rapida que Tier1 en su configuracion, sin cifras absolutas de tokens por segundo. No hay mas datos de rendimiento disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Baby-Mutant-Gorilla-1.0 | 95,35B | ~61,12B | no disponible | other | GGUF en Hugging Face |
| Qwen3.8-27B denso (tronco base) | 26,9B | 26,9B | no disponible | no disponible en la informacion | Referenciado por el autor |
| BAAI/AREX-2 (experto de origen) | no disponible | no disponible | no disponible | no disponible | Hugging Face |
| Qwen3.8-Queen-27B (experto de origen) | no disponible | no disponible | no disponible | no disponible | Hugging Face |

En las suites propias del autor, Baby-Mutant-Gorilla-1.0 Tier1 iguala o supera ligeramente al tronco denso en STEM (+1 en 30 prompts) y empata en el slice duro, pero no supera al base en codigo ni en herramientas. La comparacion con modelos de frontera de tamano similar no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Artefacto de investigacion: el autor describe el modelo como "research artifact" con suites de evaluacion de 30 y 24 prompts, sin resultados en benchmarks estandar, por lo que las afirmaciones de capacidad deben tratarse con cautela.
- Alucinacion: no se documentan medidas especificas de mitigacion; al ser un ensamblaje de expertos sin entrenamiento conjunto declarado, el riesgo de respuestas incoherentes o inventadas no esta cuantificado.
- Codigo no fiable sin tests: el autor advierte explicitamente que los resultados de codigo deben verificarse con tests unitarios; en Tier2 la cuantizacion a ~3 bpw puede romper la sintaxis.
- Truncamiento en razonamiento: con el limite de 1280 tokens, varias respuestas de codigo se cortaron dentro de las etiquetas think; se recomienda un limite de 1536-2048 tokens para codigo.
- Idioma: solo se declara soporte de ingles; no hay evaluacion multilingue.
- Licencia "other": no se especifican los terminos exactos, por lo que el uso comercial requiere contactar con el autor o revisar el repositorio antes de desplegar.
- Compatibilidad: requiere el parche C++ propietario sobre llama.cpp; no funciona con runtimes estandar sin el, lo que complica el despliegue en produccion y la actualizacion de dependencias.
- Identidad: los GGUF son "identity-clean" y el modelo puede no identificarse correctamente como Baby-Mutant-Gorilla sin el LoRA lateral opcional de 21 MB.
- Rendimiento en hardware limitado: Tier1 con 47 capas en RAM del host es lenta en tarjetas de 48 GB; no hay datos de latencia absoluta.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Samarth123456789/baby-mutant-gorilla-1.0
- Tronco base referenciado: https://huggingface.co/Qwen/Qwen3.8-27B (referencia citada por el autor, no verificada)
- Experto de origen: https://huggingface.co/BAAI/AREX-2 (referencia citada por el autor)
- Experto de origen: https://huggingface.co/sabicap/sabi-noema (referencia citada por el autor)
- Experto de origen: https://huggingface.co/Qwen/Qwen3.8-Queen-27B (referencia citada por el autor)

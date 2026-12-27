# verycoololiver/Muse-Glimmer-1.5-30B-Fable-5.1-Coder-Distill-LoRA-GGUF

## Resumen

Muse-Glimmer-1.5-30B-Fable-5.1-Coder-Distill-LoRA-GGUF es un adaptador LoRA en formato GGUF (F16, aproximadamente 200 MiB) publicado por el usuario verycoololiver, que se aplica sobre el modelo base meta-models/Muse-Glimmer-1.5-30B. Su objetivo es transferir al modelo base el estilo de razonamiento y resolucion de codigo destilado de trazas de "Claude Fable 5.1 Max", de forma que el modelo base genere respuestas mas cortas y precisas en tareas de programacion y depuracion.

El adaptador se distribuye como un fichero LoRA compatible con `llama.cpp` mediante la bandera `--lora`, lo que permite reutilizar una cuantizacion GGUF existente del modelo base (por ejemplo, INT4-Q4_K de 14,6 GB) anadiendo solo unos 200 MB. Es relevante ahora porque ofrece una via de bajo coste para especializar un modelo de 30B en codigo y razonamiento agentico sin volver a entrenar ni redistribuir pesos completos, y porque el autor reporta mejoras medibles en perdida de trazas y en pass@1 de EvalPlus frente al modelo base.

El repositorio incluye solo el adaptador; los pesos completos y las cuantizaciones mergeadas se ofrecen en repositorios separados del mismo autor. La licencia declarada es Apache-2.0 y el unico idioma indicado en la model card es el ingles ("en").

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre el modelo base transformer meta-models/Muse-Glimmer-1.5-30B (segun la model card, 832 tensores LoRA verificados) |
| Parametros totales | No disponible (el nombre del modelo indica 30B, pero el conteo no esta verificado en la informacion proporcionada) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible en la model card del adaptador; el ejemplo de arranque usa `-c 32768` sobre el modelo base |
| Tipos de cuantizacion | El adaptador se publica en F16 GGUF; el modelo base permite cuantizaciones GGUF (INT4-Q4_K en el ejemplo) y el autor enlaza Q4_K_M, IQ4_XS, IQ3_M, Q5_K_M, Q6_K y Q8_0 en el release mergeado |
| Idiomas soportados | Ingles ("en" segun la model card) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (LoRA F16 compatible con llama.cpp); tambien existe adaptador PEFT separado |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA de rango bajo aplicado sobre el backbone de texto de Muse-Glimmer-1.5-30B; la model card indica que el codificador de vision del modelo base no se modifica. El fichero GGUF contiene 832 tensores LoRA y, segun el autor, presenta un error absoluto maximo en F16 de 0.0 y ningun valor NaN o Inf al convertirse con `llama.cpp` (build `6e57182938`).

El entrenamiento se basa en destilacion a partir de dos conjuntos de datos: MoreThought/Fable-5.1-Max-Reasoning-Filtered-10000x (Apache-2.0) y DSFFGFG456/fable-5-coding-and-debugging-traces (CC-BY-4.0), filtrados para evitar solapamiento con los 540 prompts de HumanEval+ y MBPP+. La model card cita como hito el "v2 Step 84" y menciona "etiquetas think" para el razonamiento intermedio y una tasa de cierre de razonamiento (`to=self`) del 100 %. No se detalla el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se empleo RLHF o DPO.

## Capacidades

- Generacion de codigo y depuracion en ingles, orientada a trazas de razonamiento estilo "Claude Fable 5.1 Max".
- Razonamiento paso a paso con etiquetas think y cierre controlado del razonamiento (`to=self` reportado al 100 % en la evaluacion del autor).
- Trazas mas concisas: el autor reporta una reduccion media del 13,1 % de tokens en EvalPlus frente al modelo base.
- Soporte de flujos agenticos y multi-paso segun las etiquetas del repositorio ("agentic", "reasoning"), aunque no se detallan protocolos de tool calling concretos.
- Capacidades del modelo base (texto; el release mergeado incluye `mmproj` de vision, pero el adaptador LoRA solo toca el backbone de texto).
- Multilingue: no disponible (solo se declara ingles).

## Casos de uso

- Asistencia de programacion en local sobre llama.cpp: cargar una cuantizacion INT4-Q4_K de Muse-Glimmer-1.5-30B y aplicar el adaptador LoRA con `--lora` para obtener un asistente de codigo especializado sin descargar pesos completos adicionales.
- Autocompletado y generacion de funciones en editores integrados: el adaptador reduce la longitud media de las trazas en un 13,1 %, lo que ayuda a contener el coste en tokens de generacion en entornos interactivos.
- Depuracion guiada de codigo: el entrenamiento sobre trazas de depuracion (DSFFGFG456/fable-5-coding-and-debugging-traces) lo hace adecuado para diagnosticar errores a partir de fragmentos y mensajes de ejecucion.
- Pipelines de revision de codigo en CI: su formato GGUF y la integracion con `llama-server` facilitan desplegarlo como servicio HTTP interno para revisar parches en ingles.
- Experimentacion en investigacion sobre destilacion LoRA: el repositorio documenta metricas antes/despues (perdida de trazas de 0,6053 a 0,3619), util como punto de partida reproducible sobre un modelo base Apache-2.0.
- Despliegue con restricciones de almacenamiento: si ya se dispone de una cuantizacion del modelo base, el adaptador ocupa unos 200 MB, lo que simplifica la gestion de artefactos en entornos con ancho de banda limitado.
- Evaluacion comparativa de modelos de codigo: util para pruebas rapidas de HumanEval+ y MBPP+ con decodificacion greedy en un subconjunto de 48 tareas.

## Benchmarks y rendimiento

Resultados reportados por el autor (v2 Step 84, decodificacion greedy identica antes y despues):

| Metrica | Base Muse-Glimmer-1.5-30B | LoRA v2 Step 84 | Delta |
|---|---:|---:|---:|
| Perdida de trazas de codigo Fable 5.1 (64 filas retenidas) | 0,6053 | 0,3619 | -0,2434 (-40,2 %) |
| HumanEval+ pass@1 (subconjunto de 24 tareas) | 22/24 (91,7 %) | 22/24 (91,7 %) | -12,1 % tokens |
| MBPP+ pass@1 (subconjunto de 24 tareas) | 20/24 (83,3 %) | 21/24 (87,5 %) | +4,2 pp, -14,3 % tokens |
| EvalPlus combinado pass@1 (48 tareas) | 42/48 (87,5 %) | 43/48 (89,6 %) | +2,1 pp, -13,1 % tokens medios |
| Cierre de razonamiento `to=self` | 100,0 % | 100,0 % | sin cambio |

Estos resultados provienen de subconjuntos reducidos (24 y 48 tareas) y de evaluaciones del propio autor; no debe asumirse equivalencia con las cifras completas de HumanEval+ o MBPP+ a 164 y 974 tareas respectivamente.

## Requisitos de hardware

- VRAM: el adaptador F16 ocupa unos 200 MiB; la VRAM total depende de la cuantizacion del modelo base. Como referencia, el autor menciona una cuantizacion INT4-Q4_K de 14,6 GB para el base, lo que implica del orden de 16-18 GB de VRAM para inferencia completa en GPU.
- GPU recomendadas: no disponibles en la informacion proporcionada; por tamano, cabria esperar uso adecuado en H100, A100 o similares con 24 GB o mas, aunque no hay datos oficiales en la ficha.
- GPU de consumo: no se especifica; una RTX 4090 de 24 GB podria alojar el base en INT4-Q4_K segun el tamano citado, pero el dato no esta confirmado en la model card.
- Opciones de despliegue: `llama.cpp` (`llama-server` y `llama-cli`) con `--lora`; el autor enlaza tambien versiones mergeadas para Ollama y LM Studio.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de rendimiento de modelos comparables en la informacion proporcionada; solo se conocen dos artefactos relacionados del mismo autor. Se comparan a continuacion sus caracteristicas tecnicas:

| Modelo | Relacion con el base | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-Fable-5.1-Coder-Distill-LoRA-GGUF (este) | Adaptador LoRA | GGUF F16 (~200 MiB) | Apache-2.0 | Hugging Face |
| Muse-Glimmer-1.5-30B-Fable-5.1-Coder-Distill-LoRA | Adaptador PEFT | PEFT | Apache-2.0 | Hugging Face |
| Muse-Glimmer-1.5-30B-Fable-5.1-Coder-Distill-GGUF | Pesos mergeados y cuantizados | GGUF (Q4_K_M a Q8_0) + `mmproj` | Apache-2.0 | Hugging Face |
| meta-models/Muse-Glimmer-1.5-30B | Modelo base oficial | safetensors / GGUF | Apache-2.0 | Hugging Face |

Comparativa con otros modelos de codigo de tamano similar: no disponible.

## Limitaciones y advertencias

- Las metricas reportadas (HumanEval+ y MBPP+) se han medido sobre subconjuntos reducidos de 24 y 48 tareas, por lo que la varianza estadistica es alta y no equivalen a las del benchmark completo.
- El modelo esta pensado y declarado para ingles ("en"); su rendimiento en castellano u otros idiomas no esta documentado.
- Al ser un modelo de generacion de codigo, existe riesgo de alucinacion de APIs, sintaxis y dependencias; conviene validar la salida con pruebas automatizadas.
- El adaptador solo modifica el backbone de texto; la vision del modelo base no se mejora y solo esta disponible en el release mergeado con `mmproj`.
- Es imprescindible usar una build de `llama.cpp` compatible (la model card cita `6e57182938`) para aplicar el LoRA; versiones antiguas pueden fallar al cargar los 832 tensores.
- Aunque la licencia es Apache-2.0, los datos de entrenamiento se publican con licencias distintas (Apache-2.0 y CC-BY-4.0); en produccion conviene revisar la procedencia de las trazas destiladas y sus terminos de redistribucion.
- El autor es un contributor individual (verycoololiver) y no el propietario del modelo base; no hay garantia de mantenimiento ni de soporte.
- No se especifican sesgos conocidos, longitud de contexto efectiva del adaptador ni comportamiento en tareas fuera de codigo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/verycoololiver/Muse-Glimmer-1.5-30B-Fable-5.1-Coder-Distill-LoRA-GGUF
- Release mergeado GGUF: https://huggingface.co/verycoololiver/Muse-Glimmer-1.5-30B-Fable-5.1-Coder-Distill-GGUF
- Adaptador PEFT: https://huggingface.co/verycoololiver/Muse-Glimmer-1.5-30B-Fable-5.1-Coder-Distill-LoRA
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Modelo base GGUF: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-GGUF
- Dataset de razonamiento: https://huggingface.co/datasets/MoreThought/Fable-5.1-Max-Reasoning-Filtered-10000x
- Dataset de codigo y depuracion: https://huggingface.co/datasets/DSFFGFG456/fable-5-coding-and-debugging-traces
- Guia y cuantizaciones: https://obstudio.org/models/muse-glimmer-1.5-30b/
- Catalogo de modelos del autor/estudio: https://obstudio.org/models/

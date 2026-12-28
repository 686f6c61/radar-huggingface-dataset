# youshinh/syki-diagram

## Resumen

`youshinh/syki-diagram` es un ajuste fino de dominio completo de `Qwen/Qwen3.5-0.8B` (752 millones de pesos totales) especializado en convertir documentos en japones (informes tecnicos, especificaciones, postmortems, actas de reunion y documentos financieros) en diagramas Mermaid y tablas Markdown. En lugar de generar sintaxis Mermaid verbosa, el modelo emite una notacion intermedia ultracompacta denominada `syki-dsl v1`, que despues se compila de forma determinista con `syki_dsl_compiler.js` o `syki_dsl_compiler.py` a Mermaid y Markdown validos.

La relevancia practica esta en el binomio peso/rendimiento: con cuantizacion `Q4_K_M` ocupa 509,93 MiB y genera a unos 37,5 tok/s en CPU de 4 hilos, lo que permite ejecutar la tarea de forma 100 % local y sin llamadas a API en un portatil. El autor declara una tasa de exito del 100 % (88/88) en `mermaid.parse()` sobre el conjunto de evaluacion congelado.

Se distribuye bajo licencia Apache 2.0, con soporte declarado de japones e ingles, y esta pensado como componente de la herramienta `syki` del mismo autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido Gated DeltaNet de 24 capas (base Qwen3.5-0.8B, modo no-thinking) |
| Parametros totales | 752.393.024 (segun metadatos del Hub) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | `Q4_K_M` (5,57 BPW, 509,93 MiB) |
| Idiomas soportados | Japones (`ja`), ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (libreria `gguf`, compatible con `llama.cpp`) |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen3.5-0.8B`, un modelo hibrido de 24 capas con atencion Gated DeltaNet en modo no-thinking. Sobre esa base se realizo un ajuste fino de parametros completos en BF16, con la torre de vision congelada y funcion de perdida limitada a los tokens de completado (completion-only loss). El conjunto de entrenamiento consta de 475 informes japoneses curados, con 1.244 bloques repartidos entre las 9 clases de diagrama y tabla soportadas; el autor indica ausencia de fuga de 15-gramas entre entrenamiento y evaluacion, ausencia de cuasi-duplicados y verificacion de 987/987 salidas con `mermaid.parse()`.

La innovacion tecnica no esta tanto en la arquitectura como en la interfaz de salida: el modelo emite codigos de bloque (`@F` flowchart, `@S` sequenceDiagram, `@T` stateDiagram-v2, `@C` classDiagram, `@Q` quadrantChart, `@E` erDiagram, `@M` mindmap, `@G` gantt, `@B` tabla Markdown) con simbolos estructurales minimos, y un compilador determinista en JavaScript o Python cierra subgrafos, ramas `alt`/`else` y nodos de decision. Esto reduce el numero de tokens de salida entre 3 y 4 veces respecto a generar Mermaid directamente y traslada la validez sintactica al compilador. El reestilizado posterior (direccion del diagrama, tema de color, motor de maquetacion `dagre`/`elk`, tipo de curva) se hace en codigo sin volver a ejecutar el modelo.

## Capacidades

- Generacion de diagramas Mermaid de 8 tipos: `flowchart` (subgrafos de hasta 4 grupos, decisiones y aristas etiquetadas o punteadas), `sequenceDiagram` (flechas solidas y punteadas, ramas `alt`/`else` de hasta 3), `stateDiagram-v2`, `classDiagram`, `quadrantChart`, `erDiagram` con cardinalidades `1-N`, `1-1` y `N-M`, `mindmap` jerarquico por indentacion y `gantt` con secciones y tareas.
- Generacion de tablas Markdown comparativas y de resumen (`@B`).
- Extraccion estructurada a partir de documentos japoneses de tipo informe, especificacion, postmortem, actas y textos financieros o de negocio.
- Salida en `syki-dsl v1`, pensada para compilacion determinista, no para lectura humana directa.
- Ejecucion 100 % local y offline en CPU, sin dependencia de API en la nube.
- Soporte de japones e ingles segun la model card; la especializacion descrita es para documentos en japones.
- No se documenta soporte de tool calling, function calling, modo agente, vision operativa (torre congelada en el ajuste) ni modo thinking.

## Casos de uso

- Documentacion tecnica a partir de especificaciones: el modelo lee un documento de requisitos y emite diagramas de flujo y diagramas de estados que el compilador convierte en Mermaid valido, util para mantener la documentacion de arquitectura sincronizada con el texto fuente.
- Postmortems de incidentes: a partir de un informe de incidente se generan diagramas de secuencia con ramas `alt`/`else` y una linea temporal tipo `gantt` de acciones y plazos, todo en local, lo que evita sacar informacion sensible de la organizacion.
- Actas de reunion: extraccion de acuerdos, responsables y dependencias en tablas Markdown (`@B`) y mapas mentales (`@M`) sin enviar el contenido a servicios externos.
- Documentacion financiera y de negocio: matrices de cuadrantes (`@Q`) para priorizacion estrategica y tablas comparativas de cifras a partir de informes en japones, con coordenadas acotadas y etiquetas saneadas por el compilador.
- Modelado de datos: generacion de `erDiagram` con entidades, atributos y cardinalidades a partir de descripciones textuales, como primer borrador para revision por un equipo de datos.
- Integracion en pipelines de documentacion: el pequeno tamano (509,93 MiB) permite incluirlo en contenedores de CI para regenerar diagramas al cambiar los documentos fuente, sin GPU ni coste de API.
- Aplicaciones de escritorio o edicion de documentos en japonés: generacion de diagramas en cliente con CPU y 4 hilos, con capacidad de cambiar tema y direccion en tiempo de ejecucion sin nueva inferencia.

## Benchmarks y rendimiento

Conjunto de evaluacion congelado de 45 informes japoneses no vistos:

| Metrica | Iter 1 (BF16) | Iter 2 (BF16) | Iter 2 (`Q4_K_M`, 510 MiB) |
|---|---:|---:|---:|
| Compila al menos 1 diagrama o tabla | 44/45 (97,8 %) | 45/45 (100,0 %) | 45/45 (100,0 %) |
| Cumplimiento estricto sin avisos | 31/45 (68,9 %) | 39/45 (86,7 %) | 40/45 (88,9 %) |
| Tasa de exito real en `mermaid.parse()` | 53/53 (100,0 %) | 87/87 (100,0 %) | 88/88 (100,0 %) |
| Tablas Markdown (`@B`) emitidas | 26 | 18 | 17 |
| Cobertura de clases de referencia (9 clases) | 59,1 % (8/9) | 97,2 % (9/9) | 94,1 % (9/9) |

Rendimiento en CPU con `llama-completion -ngl 0 -t 4`:

| Documento de entrada | Evaluacion del prompt (4 hilos) | Generacion DSL (4 hilos) | Tiempo total |
|---|---|---|---|
| Informe japones de incidente/acciones de 993 caracteres (692 tokens de prompt → 437 tokens de DSL) | 2,86 s (241,91 tok/s) | 11,71 s (37,31 tok/s) | 14,95 s |
| Informe japones de negocio/sistema de 928 caracteres (653 tokens de prompt → 436 tokens de DSL) | 2,68 s (243,65 tok/s) | 11,58 s (37,66 tok/s) | 14,63 s |

No se publican resultados en benchmarks generales como MMLU, HumanEval o GSM8K en la informacion disponible.

## Requisitos de hardware

- VRAM: con `Q4_K_M` el archivo pesa 509,93 MiB; la inferencia puede ejecutarse completamente en CPU con `-ngl 0`, por lo que no requiere VRAM.
- GPU recomendadas: no se especifican; el escenario objetivo es CPU de escritorio y portatil. Cualquier GPU consumer con 2 GB o mas de VRAM puede alojar el modelo en `Q4_K_M`, aunque no se han publicado mediciones con aceleracion GPU.
- Cabe en GPU consumer y ejecucion integrada: si, el tamano de 0,51 GiB queda muy por debajo de cualquier GPU consumer actual.
- Opciones de despliegue: formato GGUF para `llama.cpp` (el autor usa `llama-completion` y `llama-server`); otros motores GGUF son compatibles de forma general, aunque no se han validado en la ficha.
- Latencia y throughput medidos: 37,31 a 37,66 tok/s de generacion y 241,91 a 243,65 tok/s de evaluacion de prompt con 4 hilos de CPU; unos 15 segundos para producir de 3 a 4 diagramas a partir de un informe japonés de unos 1.000 caracteres.
- Memoria del sistema: no se indica cifra concreta; por el tamano del modelo se espera del orden de 1 GB o menos en modo CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Formato |
|---|---|---|---|---|---|
| `youshinh/syki-diagram` | 752 M | No disponible | Diagramas Mermaid y tablas desde japones via DSL propia | Apache 2.0 | GGUF (`Q4_K_M`) |
| `Qwen/Qwen3.5-0.8B` (base) | 752 M | No disponible | Modelo generalista en el que se basa | Apache 2.0 | No disponible en la informacion |
| Otros modelos especializados en generacion de diagramas | No disponible | No disponible | No disponible | No disponible | No disponible |

La comparativa con alternativas de la misma categoria no puede completarse porque la informacion proporcionada no incluye otros modelos especializados en generacion de diagramas. No se dispone de datos de benchmarks comparativos frente a la base Qwen3.5-0.8B.

## Limitaciones y advertencias

- El modelo emite `syki-dsl v1`, no Mermaid ni Markdown directamente; su uso requiere el compilador `syki_dsl_compiler.js` o `syki_dsl_compiler.py`. Sin el, la salida no es consumible como diagrama.
- La especializacion documentada es para documentos en japones; el soporte de ingles existe en la configuracion, pero las metricas de evaluacion se refieren solo a informes japoneses.
- La tasa de cumplimiento estricto sin avisos del compilador es del 88,9 % en `Q4_K_M` (40/45), inferior al 100 % de compilacion: existen casos con avisos que requieren revision humana.
- La cobertura de las 9 clases de diagrama baja del 97,2 % en BF16 al 94,1 % tras la cuantizacion `Q4_K_M`.
- No hay datos sobre sesgos, riesgos de alucinacion en contenido de dominio factico (cifras financieras, nombres de sistemas) ni evaluaciones de robustez; por el tamano del modelo debe tratarse como generador de borradores verificables.
- La licencia Apache 2.0 permite uso comercial y modificacion con atribucion, pero el usuario debe asumir la verificacion de exactitud de los diagramas generados.
- No se documenta soporte de tool calling, agentes o vision operativa; no conviene usarlo en escenarios que exijan razonamiento multimodal o llamadas a herramientas.
- No hay informacion sobre la longitud de contexto real ni sobre degradacion en documentos largos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/youshinh/syki-diagram
- Pesos `Q4_K_M`: https://huggingface.co/youshinh/syki-diagram/resolve/main/syki-diagram-v2-qwen35-0.8b-Q4_K_M.gguf
- README en japones: https://huggingface.co/youshinh/syki-diagram/blob/main/README.ja.md
- Compilador `syki_dsl_compiler.js`: https://huggingface.co/youshinh/syki-diagram/blob/main/syki_dsl_compiler.js
- Repositorio del proyecto: https://github.com/youshinh/syki
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- Video de presentacion (EN): https://youtu.be/EKQ3n2gvK8s
- Video de presentacion (JA): https://youtu.be/Oflt-sd5Lps

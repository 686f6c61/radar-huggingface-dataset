# youshinh/syki-diagram

## Resumen
syki-diagram es un modelo de lenguaje especializado en la conversion de documentos en japones (informes, especificaciones, postmortems, actas de reunion y documentos financieros) en diagramas y tablas estructuradas. Lo desarrolla youshinh como parte del proyecto de codigo abierto syki, y se distribuye como un fine-tune de Qwen/Qwen3.5-0.8B publicado en formato GGUF cuantizado en Q4_K_M.

El modelo no genera Mermaid directamente, sino una notacion intermedia ultracompacta denominada syki-dsl v1, que un compilador determinista (syki_dsl_compiler.js / syki_dsl_compiler.py) transforma en diagramas Mermaid sintacticamente validos y tablas Markdown. Esta separacion entre generacion estructural y renderizado elimina los errores de sintaxis tipicos de los LLM al producir Mermaid y reduce el numero de tokens de salida en un factor de 3 a 4.

Su relevancia practica reside en el despliegue local: con 752 millones de parametros y solo 509,93 MiB en Q4_K_M, funciona en CPU sin GPU, de forma offline y con inferencia en torno a 37 tok/s sobre 4 hilos, lo que lo hace apto para entornos con requisitos de privacidad estrictos o hardware modesto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido Gated DeltaNet, 24 capas (base Qwen3.5-0.8B, modo no-thinking) |
| Parametros totales | 752.393.024 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (5,57 BPW); pesos base en BF16 |
| Idiomas soportados | japones (ja), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); fine-tune completo en BF16 |
| Tamano del repositorio | 0,5 GB |
| Archivo principal | syki-diagram-v2-qwen35-0.8b-Q4_K_M.gguf (509,93 MiB) |

## Arquitectura y entrenamiento
El modelo parte de Qwen3.5-0.8B, un transformer hibrido con 24 capas que combina capas de atencion con Gated DeltaNet, operando en modo no-thinking. Sobre esa base se realizo un fine-tune de parametros completos en BF16, con la torre de vision congelada y funcion de perdida restringida a los tokens de completado (completion-only loss), de modo que el modelo aprende exclusivamente a emitir la notacion DSL y no a reproducir la entrada.

El conjunto de entrenamiento consta de 475 informes japoneses curados, que producen 1.244 bloques repartidos entre los 9 tipos de salida soportados (8 tipos de diagrama Mermaid mas tablas Markdown). El autor reporta ausencia de fuga entre entrenamiento y evaluacion (0 solapamiento de 15-gramas, 0 casi-duplicados) y verificacion de 987 de 987 salidas mediante mermaid.parse(). La innovacion central es el diseno de syki-dsl v1: el modelo emite simbolos estructurales minimos que el compilador determinista expande a sintaxis Mermaid completa, con restablecimiento instantaneo de direccion, tema, motor de layout y curvatura de aristas sin volver a ejecutar el modelo.

## Capacidades
- Generacion de diagramas de flujo (flowchart) con subgrafos de hasta 4 grupos, nodos de decision y aristas etiquetadas o punteadas.
- Diagramas de secuencia con flechas solidas y punteadas y ramas alt/else de hasta 3 niveles.
- Diagramas de estado (stateDiagram-v2) con estados inicial y final.
- Diagramas de clases con campos, metodos y relaciones de herencia, composicion y dependencia.
- Diagramas entidad-relacion con cardinalidades 1-N, 1-1 y N-M.
- Cuadrantes estrategicos 2x2 con coordenadas acotadas y etiquetas saneadas.
- Mapas mentales jerarquicos por indentacion.
- Diagramas de Gantt con secciones, tareas secuenciales o con fechas y duraciones.
- Tablas Markdown de comparacion o resumen con formato de barras verticales.
- Salida estructurada determinista: el DSL emitido se compila a Mermaid con validacion sintactica garantizada.
- Procesamiento de documentos en japones e ingles.
- No dispone de tool calling, function calling, modo agente ni capacidades de vision en la inferencia publicada (la torre de vision quedo congelada durante el fine-tune).

## Casos de uso
- Documentacion tecnica automatizada: a partir de un informe de incidencia en japones, el modelo genera en una sola pasada diagramas de flujo y de secuencia que ilustran la causa raiz y la secuencia de acciones correctivas, con salida Mermaid lista para insertar en un README o wiki.
- Postmortems de produccion: convierte el texto de una revision post-incidente en un diagrama de estados del servicio y una tabla de acciones con responsables, manteniendo todo el procesamiento en local para no exponer datos internos.
- Actas de reunion: transforma notas de reunion en japones en un mapa mental jerarquico de temas y decisiones, mas una tabla de tareas pendientes, sin llamadas a API en la nube.
- Especificaciones funcionales: extrae entidades y relaciones de un documento de requisitos y emite un diagrama entidad-relacion y un diagrama de clases que sirven como punto de partida para el diseno de datos.
- Planificacion de proyectos: genera diagramas de Gantt con secciones y dependencias a partir de documentos de planificacion, utiles para revisiones internas o para alimentar herramientas que consuman Mermaid.
- Analisis estrategico: produce matrices de cuadrante 2x2 a partir de informes de negocio o financieros, por ejemplo para comparar lineas de producto segun dos ejes definidos en el documento.
- Herramientas de escritorio offline: al ejecutarse en CPU con llama.cpp y un binario de 510 MiB, puede integrarse en aplicaciones de escritorio o intranets aisladas donde no se permite salida a Internet.
- Generacion de documentacion bilingue: el soporte de japones e ingles permite procesar documentos en ambos idiomas y producir diagramas con etiquetas en el idioma de origen.

## Benchmarks y rendimiento
Evaluacion sobre un conjunto de validacion congelado de 45 informes japoneses no vistos:

| Metrica | Iter 1 (BF16) | Iter 2 (BF16) | Iter 2 (Q4_K_M, 510 MiB) |
|---|---|---|---|
| Al menos 1 diagrama o tabla generado | 44/45 (97,8%) | 45/45 (100,0%) | 45/45 (100,0%) |
| Cumplimiento estricto sin avisos | 31/45 (68,9%) | 39/45 (86,7%) | 40/45 (88,9%) |
| Tasa de exito en mermaid.parse() real | 53/53 (100,0%) | 87/87 (100,0%) | 88/88 (100,0%) |
| Tablas Markdown (@B) emitidas | 26 | 18 | 17 |
| Cobertura de tipos de referencia (9 tipos) | 59,1% (8/9) | 97,2% (9/9) | 94,1% (9/9) |

Rendimiento de inferencia en CPU con llama-completion -ngl 0 -t 4:

| Documento de entrada | Evaluacion de prompt | Generacion DSL | Tiempo total |
|---|---|---|---|
| Informe de incidencia en japones de 993 caracteres (692 tok a 437 tok DSL) | 2,86 s (241,91 tok/s) | 11,71 s (37,31 tok/s) | 14,95 s |
| Informe de negocio/sistema en japones de 928 caracteres (653 tok a 436 tok DSL) | 2,68 s (243,65 tok/s) | 11,58 s (37,66 tok/s) | 14,63 s |

No se han publicado resultados en benchmarks generales como MMLU, HumanEval o GSM8K en la informacion disponible.

## Requisitos de hardware
- VRAM: no requiere GPU; el archivo Q4_K_M ocupa 509,93 MiB y la inferencia de referencia se ejecuto con -ngl 0 (sin capas en GPU).
- GPU recomendadas: no aplica para el caso de uso previsto; cualquier GPU compatible con llama.cpp puede acelerar la inferencia, pero no se han publicado cifras.
- Cabe en cualquier CPU de consumo moderna; el benchmark usa 4 hilos y obtiene unos 37 tok/s de generacion.
- Opciones de despliegue: llama.cpp (llama-completion, llama-server), y cualquier runtime compatible con GGUF; el proyecto incluye compiladores del DSL en JavaScript y Python para el post-procesado.
- Latencia: aproximadamente 15 segundos para producir 3 o 4 diagramas a partir de un informe de unos 1.000 caracteres en 4 hilos de CPU.
- Throughput: 241,91 tok/s en evaluacion de prompt y 37,31 tok/s en generacion con 4 hilos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Formato |
|---|---|---|---|---|---|
| syki-diagram (este modelo) | 752 M | no disponible | Documento japones a diagramas Mermaid y tablas via DSL | Apache 2.0 | GGUF Q4_K_M |
| Qwen3.5-0.8B (base) | 800 M aprox. | no disponible | LLM generalista | Apache 2.0 | safetensors, GGUF |
| Modelos generalistas de 7B o superiores | 7.000 M o mas | variable | Generacion de Mermaid directa con errores frecuentes de sintaxis | variable | variable |

La comparacion con modelos mayores es cualitativa: un modelo generalista puede generar Mermaid directamente, pero sin la garantia de validacion sintactica del compilador DSL y con un coste de inferencia muy superior. No se dispone de datos de benchmarks comparativos directos con alternativas especializadas en generacion de diagramas.

## Limitaciones y advertencias
- El modelo esta especializado exclusivamente en la tarea documento-a-diagrama; no es adecuado como LLM generalista ni para conversacion abierta.
- El soporte linguistico se limita a japones e ingles; el rendimiento en castellano no esta documentado y probablemente sea deficiente.
- La calidad depende del compilador DSL: aunque la tasa de mermaid.parse() es del 100% en la validacion, un 11,1% de las salidas presento avisos en la comprobacion estricta.
- La cobertura de tipos de diagrama cae al 94,1% en Q4_K_M frente al 97,2% en BF16, por lo que la cuantizacion introduce una perdida menor de fidelidad estructural.
- Riesgo de alucinacion estructural: el modelo puede inventar nodos, relaciones o secciones que no aparecen en el documento de entrada; se recomienda revision humana en contextos criticos.
- No dispone de tool calling ni de capacidades de agente; el flujo de trabajo debe orquestarse externamente.
- La longitud de contexto no esta publicada; documentos muy largos pueden requerir troceado previo.
- Licencia Apache 2.0: permite uso comercial y modificacion con atribucion, sin restricciones adicionales conocidas.
- El modelo se creo y actualizo en diciembre de 2026 y cuenta con cero descargas en el momento de la consulta, por lo que su validacion por parte de la comunidad es practicamente inexistente.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/youshinh/syki-diagram
- Archivo GGUF principal: https://huggingface.co/youshinh/syki-diagram/resolve/main/syki-diagram-v2-qwen35-0.8b-Q4_K_M.gguf
- Repositorio del proyecto syki: https://github.com/youshinh/syki
- Modelo base Qwen3.5-0.8B: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Video de presentacion (ingles): https://youtu.be/EKQ3n2gvK8s
- Video de presentacion (japones): https://youtu.be/Oflt-sd5Lps
- README en japones: https://huggingface.co/youshinh/syki-diagram/blob/main/README.ja.md

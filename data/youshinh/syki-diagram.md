# youshinh/syki-diagram

## Resumen

syki-diagram (v3) es un modelo especializado en generación y edición de diagramas a partir de documentos en japonés, empaquetado como GGUF cuantizado en Q4_K_M (509,93 MiB). Lo desarrolla youshinh como fine-tune de Qwen/Qwen3.5-0.8B (Apache 2.0) y está pensado para ejecutarse de forma local y offline en CPU, integrado en la herramienta syki.

El modelo resuelve un problema concreto: convertir informes, especificaciones, postmortems o roadmaps en japonés en entre uno y cuatro diagramas o tablas en Mermaid, y permitir después editar esos diagramas de forma iterativa mediante instrucciones en lenguaje natural sin regenerarlos desde cero. Para ello genera un DSL propio (syki-dsl v1) con nueve tipos de diagrama/tabla (`@F`, `@S`, `@T`, `@C`, `@Q`, `@E`, `@M`, `@G`, `@B`), que se compila de forma determinista con `syki_dsl_compiler.js` o `syki_dsl_compiler.py`.

Es relevante porque demuestra que un modelo de 0,8B parámetros, cuantizado a unos 510 MiB, puede ofrecer generación y edición estructurada con tasa de compilación válida del 100 % frente a Mermaid v13 en los benchmarks declarados por el autor, con preservación de edición del 99,20 % y preservación de orden del 100,0 %. La edición selectiva de diagramas y el renderizado determinista en código lo convierten en una alternativa práctica a modelos generalistas mucho mayores para tareas de documentación técnica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (fine-tune de Qwen/Qwen3.5-0.8B); detalles internos no disponibles |
| Parametros totales | No disponible (el recuento de parámetros del repositorio está sin verificar; no se infiere a partir de él) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q4_K_M (GGUF, 509,93 MiB / 534.701.728 bytes) |
| Idiomas soportados | Japonés (ja), inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (compatible con llama.cpp); archivo recomendado: `syki-diagram-v3-qwen35-0.8b-Q4_K_M.gguf` |

Otros datos técnicos relevantes: SHA-256 del GGUF recomendado `43eb2e5df91e722ecc9bd6b82159aec9059dbad79a2005ce6fe6c6a8527ef6b7`; ajustes recomendados de inferencia: `temperature=0.0`, `--reasoning off --reasoning-budget 0`, `enable_thinking=False`.

## Arquitectura y entrenamiento

El modelo es un fine-tune de Qwen/Qwen3.5-0.8B (relación `base_model_relation: finetune`) cuantizado por el propio autor a Q4_K_M. La model card no detalla la arquitectura interna del modelo base ni los datos de entrenamiento (número de tokens, composición del dataset, uso de RLHF o DPO), por lo que esa información no está disponible.

La innovación técnica destacable no está en la arquitectura del modelo, sino en el pipeline que lo rodea: el modelo emite un DSL estructurado (syki-dsl v1) con nueve tipos de diagrama/tabla, y un compilador determinista en JavaScript (`syki_dsl_compiler.js`, UMD/CJS/browser, con parser en streaming) o Python (`syki_dsl_compiler.py`, paridad exacta y CLI) lo traduce a Mermaid v13 estricto. El autor declara una tasa de compilación válida del 100 % en los benchmarks de generación y edición, y una preservación de edición del 99,20 % con preservación de orden del 100,0 %. El reestilizado (dirección del flowchart, temas de color, motor de layout `dagre`/`elk`, curvatura de aristas) se hace en código, sin volver a ejecutar el modelo.

## Capacidades

- Generación de texto estructurado en japonés e inglés, orientada a un DSL específico (syki-dsl v1).
- Generación de nueve tipos de diagrama y tabla a partir de documentos en japonés: flowchart (`@F`), sequenceDiagram (`@S`), stateDiagram-v2 (`@T`), classDiagram (`@C`), quadrantChart (`@Q`), erDiagram (`@E`), mindmap (`@M`), gantt (`@G`) y tablas Markdown (`@B`).
- Generación de entre uno y cuatro diagramas o tablas por documento.
- Edición selectiva de diagramas existentes mediante instrucción en lenguaje natural, preservando nodos, aristas y orden no afectados (99,20 % de preservación declarada).
- Estructuras específicas por tipo: subgrafos (hasta 4, planos, autocerrados) y nodos de decisión en flowchart; ramas `alt`/`else` (hasta 3, autocerradas) y flechas sólidas/punteadas en secuencia; relaciones de herencia, composición y dependencia en clases; cardinalidades `1:N`, `1:1`, `N:M` en ER; secciones y tareas secuenciales o con fechas en gantt.
- Compilación determinista a Mermaid v13 con tasa de render estricto del 100 % declarada.
- Ejecución local y offline, compatible con CPU.
- No se declara soporte de tool calling, function calling, agentes, visión, audio ni modo thinking (de hecho, se recomienda desactivar el razonamiento).

## Casos de uso

- Documentación técnica interna: convertir informes de arquitectura o especificaciones en japonés en flowcharts y diagramas de secuencia Mermaid, y refinarlos después con instrucciones como "añade un paso de validación tras la autenticación", sin regenerar el diagrama completo.
- Postmortems de incidentes: generar diagramas de estado o secuencia del flujo de fallo a partir del texto del postmortem, y editarlos para reflejar la corrección propuesta manteniendo intactos los nodos existentes.
- Roadmaps y planificación: transformar descripciones de proyectos en diagramas de Gantt con secciones, tareas secuenciales y duraciones, ejecutando el modelo en local sin enviar información sensible a la nube.
- Modelado de datos y APIs: producir diagramas entidad-relación o diagramas de clases con cardinalidades y relaciones a partir de descripciones de esquemas, y ajustarlos iterativamente según cambios en las entidades.
- Análisis estratégico: generar matrices de cuadrante 2×2 a partir de comparativas de productos o decisiones técnicas, con etiquetas saneadas y coordenadas acotadas por el compilador.
- Organización de conocimiento: convertir notas o documentación jerárquica en mindmaps y tablas Markdown comparativas, con compilación determinista que garantiza que el resultado renderiza en Mermaid v13.
- Herramientas locales de escritorio o navegador: integración en el editor syki con inferencia 100 % offline en CPU, usando el compilador JavaScript sin dependencias para el parseo en streaming y el reestilizado instantáneo en cliente.
- Pipelines de documentación en CI: usar `syki_dsl_compiler.py` como CLI para validar y compilar los diagramas generados en un proceso automatizado, aprovechando la tasa de compilación válida declarada del 100 %.

## Benchmarks y rendimiento

Los únicos datos publicados en la información disponible son las métricas declaradas por el autor en la model card:

| Metrica | Resultado declarado |
|---|---|
| Compatibilidad Mermaid v13 (generacion y edicion) | 100 % |
| Preservacion en edicion | 99,20 % |
| Preservacion de orden en edicion | 100,0 % |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo Q4_K_M ocupa 509,93 MiB, por lo que la inferencia cabe holgadamente en menos de 1 GB de memoria, incluso en CPU.
- GPU recomendadas: no se especifican; el modelo está etiquetado como `cpu-friendly` y `local`, y está pensado para ejecutarse en CPU sin GPU.
- Cabe en cualquier GPU consumer (incluso integradas) y en CPU de propósito general; no se publican requisitos mínimos de CPU o RAM.
- Opciones de despliegue: llama.cpp (`llama-server`, `llama-cli`), con ajustes recomendados `temperature=0.0`, `--reasoning off --reasoning-budget 0`, `enable_thinking=False`. La librería declarada es `gguf`; no se mencionan otros motores (vLLM, TGI, Ollama).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| syki-diagram v3 (este modelo) | No disponible (base Qwen3.5-0.8B) | No disponible | Generacion y edicion de diagramas en japonés via DSL propio a Mermaid v13 | Apache 2.0 | GGUF Q4_K_M en Hugging Face |
| syki-diagram v2 (legacy) | No disponible (base Qwen3.5-0.8B) | No disponible | Solo generacion de diagramas (sin modo edicion) | Apache 2.0 | GGUF Q4_K_M en Hugging Face |
| Qwen/Qwen3.5-0.8B (modelo base) | No disponible | No disponible | Modelo generalista de texto | Apache 2.0 | Hugging Face |

No se dispone de datos de rendimiento comparativos entre estos modelos en la información proporcionada. Respecto a alternativas generalistas de mayor tamaño para generación de diagramas, no hay datos disponibles en la búsqueda.

## Limitaciones y advertencias

- Alcance restringido: el modelo está afinado específicamente para generar y editar syki-dsl v1 a partir de documentos en japonés; fuera de ese dominio (otros formatos de diagrama, otros idiomas, tareas generales) su utilidad no está documentada.
- Idiomas: solo japonés e inglés; el caso de uso principal descrito es japonés.
- Riesgo de alucinación: no se documenta; al ser un modelo de 0,8B, la fidelidad al contenido del documento fuente no está garantizada más allá de las métricas declaradas por el autor.
- Sesgos: no disponibles.
- Longitud de contexto: no disponible, lo que limita la planificación para documentos largos.
- Licencia: Apache 2.0, permisiva para uso comercial, pero el modelo base Qwen3.5-0.8B también es Apache 2.0 según la model card.
- Dependencia del compilador: la garantía de salida válida en Mermaid depende de usar los compiladores `syki_dsl_compiler.js`/`syki_dsl_compiler.py`; sin ellos, el DSL generado no es Mermaid directamente.
- Modo razonamiento: se recomienda desactivar el thinking (etiquetas think) y usar decodificación determinista (`temperature=0.0`); no se documenta el comportamiento con otras configuraciones.
- Las métricas declaradas (100 % Mermaid v13, 99,20 % de preservación) son del autor y no hay verificación independiente disponible.
- El recuento de parámetros del repositorio está sin verificar; no debe usarse para inferir tamaño de pesos ni VRAM.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/youshinh/syki-diagram
- Modelo base Qwen/Qwen3.5-0.8B: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Repositorio syki en GitHub: https://github.com/youshinh/syki
- Product film (EN): https://youtu.be/EKQ3n2gvK8s
- Vídeo de presentación (JA): https://youtu.be/Oflt-sd5Lps
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- GGUF recomendado: https://huggingface.co/youshinh/syki-diagram/resolve/main/syki-diagram-v3-qwen35-0.8b-Q4_K_M.gguf
- GGUF legacy v2: https://huggingface.co/youshinh/syki-diagram/resolve/main/syki-diagram-v2-qwen35-0.8b-Q4_K_M.gguf
- Checksums: https://huggingface.co/youshinh/syki-diagram/blob/main/SHA256SUMS.txt
- Compilador JS: https://huggingface.co/youshinh/syki-diagram/blob/main/syki_dsl_compiler.js
- Compilador Python: https://huggingface.co/youshinh/syki-diagram/blob/main/syki_dsl_compiler.py
- Especificación syki-dsl v1: https://huggingface.co/youshinh/syki-diagram/blob/main/SYKI_DSL_V1_SPEC.md

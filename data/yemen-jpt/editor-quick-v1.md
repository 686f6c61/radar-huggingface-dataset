# Yemen-JPT/Editor-Quick-v1

## Resumen

Editor-Quick-v1 es un modelo de generacion de texto publicado por Yemen-JPT, orientado a edicion periodistica y verificacion en redacciones, con enfasis en contenido en arabe e ingles. Se distribuye como un unico artefacto GGUF cuantizado en Q4_K_M, con metadatos del Hub que indican 7.518.069.290 parametros (7,52B) y una longitud de contexto declarada de 131.072 tokens. La model card lo presenta como una "edicion local compacta para edicion de noticias" dentro del ecosistema YemenJPT, dedicado a periodismo, OSINT y verificacion de fuentes.

El modelo declara como base a `tomvaillant/qwen3.5-9b-editor-flash`, pero el propio autor advierte de una inconsistencia: el repositorio base tiene nombre de Qwen mientras que el artefacto publicado reporta arquitectura Gemma 4. Esta discrepancia de procedencia es relevante para cualquiera que quiera reutilizar pesos, hacer fine-tuning o construir adaptadores, y debe verificarse antes de integrarlo en un flujo de produccion.

Su relevancia practica es acotada pero concreta: ocupa 5,4 GB en el repositorio, cabe en GPU de consumo con cuantizacion de 4 bits y esta pensado para despliegue local en entornos de redaccion con requisitos de privacidad, sin depender de API externas. La licencia Apache-2.0 permite uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Gemma 4 segun metadatos del artefacto (el base declarado es de nomenclatura Qwen; discrepancia no resuelta) |
| Parametros totales | 7.518.069.290 (7,52B) |
| Parametros activos | no disponible (no se declara que sea MoE) |
| Longitud de contexto | 131.072 tokens |
| Tipos de cuantizacion | GGUF Q4_K_M (unico formato publicado) |
| Idiomas soportados | arabe (ar) e ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF |
| Tamano del repositorio | 5,4 GB |
| Modelo base declarado | tomvaillant/qwen3.5-9b-editor-flash |
| Pipeline | text-generation |
| Libreria | gguf |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna ni el proceso de entrenamiento. Los metadatos del artefacto indican arquitectura Gemma 4 con 7,52B de parametros, mientras que el campo `base_model` apunta a un repositorio con nombre Qwen 3.5 9B y sufijo "editor-flash". El propio autor senala explicitamente que hay que verificar la compatibilidad del base y la procedencia antes de reutilizar pesos o adaptadores. No se publican datos sobre numero de tokens de entrenamiento, composicion del dataset, tecnicas de alineacion (RLHF, DPO) ni innovaciones tecnicas como decodificacion especulativa o atencion lineal.

El contexto declarado de 131.072 tokens es coherente con arquitecturas de tipo Gemma 4, pero no hay documentacion que confirme la ventana efectiva ni el metodo de extension de contexto empleado. Tampoco se indica si el modelo incorpora etiquetas think o modo de razonamiento explicito; la model card no lo menciona.

## Capacidades

- Generacion de texto en arabe e ingles, con foco declarado en edicion periodistica y redaccion de noticias.
- Tareas de verificacion y apoyo a investigacion OSINT, segun la descripcion del ecosistema YemenJPT.
- Conversacion multi-turno (tag `conversational` en el Hub).
- Compatibilidad con endpoints (tag `endpoints_compatible`), lo que permite servirlo mediante APIs compatibles con OpenAI.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso explicito.
- No se documenta vision, audio ni modo de razonamiento extendido.
- Capacidades multilingues limitadas a los dos idiomas declarados (ar, en).

## Casos de uso

- Edicion y correccion de textos periodisticos en arabe: el modelo puede reescribir, resumir y ajustar estilo de piezas informativas en redacciones araboparlantes, aprovechando su contexto de 131.072 tokens para trabajar con articulos largos o dossiers completos en una sola pasada.
- Verificacion de fuentes y apoyo OSINT: integrado en flujos de investigacion donde el periodista aporta transcripciones, notas o documentos y el modelo ayuda a estructurar hipotesis, resumir material y senalar inconsistencias, siempre con validacion humana posterior.
- Despliegue local en redaccion con requisitos de privacidad: al ser un GGUF Q4_K_M de 5,4 GB, puede ejecutarse en estaciones de trabajo sin conexion a servicios en la nube, lo que encaja con medios que manejan material sensible o fuentes confidenciales.
- Asistencia bilingue arabe-ingles: traduccion y adaptacion de piezas entre ambos idiomas, util en coberturas internacionales o en medios que publican en las dos lenguas.
- Generacion de titulares y sumarios: produccion rapida de titulares, entradillas y resumenes a partir de cuerpos de texto extensos, con la ventaja de procesar documentos largos sin troceado agresivo.
- Prototipado de herramientas editoriales: al servirse via endpoints compatibles, puede integrarse en pipelines internos de CMS o en cuadernos de investigacion para experimentar con tareas de redaccion asistida antes de invertir en modelos mayores.
- Clasificacion y etiquetado de contenido informativo: categorizacion de piezas por tema, tono o relevancia en flujos de curaduria, aprovechando el soporte de arabe e ingles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que las descripciones representan usos previstos y no rendimiento medido en pruebas estandar. No hay datos de MMLU, HumanEval, GSM8K ni evaluaciones en arabe.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 5-6 GB con la cuantizacion Q4_K_M publicada (5,34 GB de pesos), mas overhead de contexto KV; con 131.072 tokens de contexto completo el consumo de KV puede crecer de forma significativa y requerir 12-16 GB o mas segun la implementacion.
- GPU recomendadas: RTX 3060 12 GB, RTX 4070, RTX 4090 para uso local con contexto moderado; A100 o H100 si se necesita contexto completo y concurrencia.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas para contexto corto; 12 GB o mas para contextos largos.
- Opciones de despliegue: llama.cpp, Ollama (existe una release relacionada en ollama.com/YemenJPT/OSINT-Editor-GGUF), servidores compatibles con endpoints OpenAI; vLLM y TGI no estan confirmados para este artefacto GGUF concreto.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| Editor-Quick-v1 (Yemen-JPT) | 7,52B | 131.072 | ar, en | Apache-2.0 | GGUF Q4_K_M | Base declarado Qwen, artefacto Gemma 4; discrepancia sin resolver |
| Qwen 2.5 7B Instruct | 7,6B | 131.072 | multilingue (incluye ar) | Apache-2.0 | safetensors, GGUF | Referencia generalista con soporte arabe amplio |
| Gemma 2 9B Instruct | 9,2B | 8.192 | multilingue | Gemma Terms | safetensors, GGUF | Contexto mucho menor; licencia con restricciones de uso |
| Llama 3.1 8B Instruct | 8B | 131.072 | multilingue | Llama Community License | safetensors, GGUF | Buen rendimiento general; soporte arabe inferior a Qwen |

La comparativa se ofrece como referencia de categoria; no hay benchmarks publicados de Editor-Quick-v1 que permitan situarlo con rigor frente a estas alternativas.

## Limitaciones y advertencias

- Discrepancia de procedencia: la model card declara base Qwen 3.5 9B pero el artefacto reporta arquitectura Gemma 4. Verificar antes de reutilizar pesos, hacer fine-tuning o cargar adaptadores.
- Riesgo de alucinacion: en tareas de verificacion periodistica y OSINT, cualquier dato generado debe contrastarse con fuentes primarias; el autor lo advierte explicitamente.
- Sesgos conocidos: no documentados, pero al estar orientado a contenido yemení y araboparlante puede reflejar sesgos de su corpus de entrenamiento, no descrito.
- Cobertura linguistica limitada a arabe e ingles; no se declara soporte de castellano ni de otras lenguas.
- Unica cuantizacion publicada (Q4_K_M): no hay versiones en 8 bits, FP16 ni safetensors, lo que limita el ajuste fino directo y la evaluacion en precision completa.
- Sin benchmarks publicados: no hay evidencia cuantitativa de rendimiento frente a modelos de tamano similar.
- Contexto declarado de 131.072 tokens sin documentacion sobre la ventana efectiva ni el metodo de extension; el rendimiento en contextos muy largos no esta verificado.
- Uso comercial permitido por Apache-2.0, pero la licencia del modelo base declarado debe comprobarse por si impone condiciones adicionales.
- Modelo con traccion muy baja (216 descargas, 0 likes en el momento de la consulta): ecosistema de soporte y comunidad reducidos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Yemen-JPT/Editor-Quick-v1
- Archivos publicados: https://huggingface.co/Yemen-JPT/Editor-Quick-v1/tree/main
- Modelo base declarado: https://huggingface.co/tomvaillant/qwen3.5-9b-editor-flash
- Release relacionada en Ollama: https://ollama.com/YemenJPT/OSINT-Editor-GGUF
- Catalogo de modelos Yemen-JPT: https://huggingface.co/Yemen-JPT/models
- Datasets Yemen-JPT: https://huggingface.co/Yemen-JPT/datasets
- Repositorio GitHub YemenJPT: https://github.com/YemenJPT
- YemenJPT AI Skills: https://github.com/YemenJPT/YemenJPT-AI-Skills
- Perfil Ollama YemenJPT: https://ollama.com/YemenJPT
- Press House: https://ph-ye.org
- Web del proyecto: http://yemenjpt.raidan.pro
- RaidanPro: https://raidan.pro
- Contacto: yemenjpt@raidan.pro

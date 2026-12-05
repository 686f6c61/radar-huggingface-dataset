# nepetai/Ivis-N1.4-350M-GGUF

## Resumen

Ivis-N1.4-350M es un modelo de lenguaje ultracompacto de tipo edge, desarrollado por Nepetai AI Research (Al-Hasan Al-Mazhani, Yeda, Arabia Saudi) en colaboracion con Qissat Najah. Se distribuye como un fine-tune del modelo base ibm-granite/granite-4.0-h-350m de IBM, y esta especializado en dos dominios concretos: diseno web profesional (HTML5, Tailwind CSS, React, Node.js, SQL) y gestion de tiendas de comercio electronico mediante llamadas a herramientas en JSON estructurado con etiquetas tool_call.

El modelo se presenta como parte de la familia Ivis-N1.4, que combina arquitectura hibrida Mamba-2 con Transformer (GQA) y un MoE disperso, segun declara el autor. Con 340.332.224 parametros reales (354M segun la model card), una ventana de contexto declarada de 128K tokens y un unico archivo GGUF en cuantizacion Q8_0 de 349 MB, esta pensado para ejecutarse en CPUs convencionales y entornos de baja memoria.

Su relevancia actual es la de una vista previa experimental de borde: el propio autor lo califica como modelo de investigacion y pruebas de baja memoria, y recomienda las variantes mayores de la familia (1.5B, 3B, 7B-A1B) para tareas de produccion en arabe, web y tienda. Es, por tanto, un modelo de nicho para validacion de pipelines de agentes ligeros, no un candidato a despliegue productivo general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida Mamba-2 + Transformer (GQA) + MoE disperso (segun model card); derivada de ibm-granite/granite-4.0-h-350m |
| Parametros totales | 340.332.224 (dato real de safetensors); 354M segun la model card |
| Parametros activos | no disponible |
| Longitud de contexto | 128K tokens (declarada); ejemplo de llama.cpp con -c 8192 |
| Tipos de cuantizacion | Q8_0 (GGUF casi sin perdida) |
| Idiomas soportados | arabe (ar), ingles (en), frances (fr), espanol (es), aleman (de) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (unico archivo, 349 MB); repo de 0.4 GB |

## Arquitectura y entrenamiento

Segun la model card, Ivis-N1.4-350M emplea una arquitectura hibrida que combina capas Mamba-2 (modelo de espacio de estados) con capas Transformer con atencion GQA y un MoE disperso. El modelo base declarado es ibm-granite/granite-4.0-h-350m de IBM, sobre el que se ha aplicado un fine-tune orientado a diseno web y gestion de comercio electronico con salidas estructuradas de llamadas a herramientas. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset de fine-tune, ni si se aplicaron tecnicas de RLHF o DPO.

No hay datos publicados sobre innovaciones tecnicas adicionales (decodificacion especulativa, atencion lineal mas alla de Mamba-2, tecnicas de destilacion o poda). La unica peculiaridad operativa documentada es la compatibilidad con Ollama y llama.cpp, y la etiqueta endpoints_compatible, que sugiere compatibilidad con APIs de tipo OpenAI. El contexto de 128K declarado debe tratarse con cautela: el ejemplo de arranque con llama.cpp usa 8192 tokens, lo que sugiere que la ventana practica puede ser menor.

## Capacidades

- Generacion de texto conversacional en cinco idiomas: arabe, ingles, frances, espanol y aleman.
- Generacion de codigo de diseno web: HTML5, Tailwind CSS, React, Node.js y SQL.
- Llamadas a herramientas en JSON estructurado (etiquetas tool_call), orientadas a operaciones de tienda de comercio electronico.
- Flujos de agente simples y razonamiento de varios pasos, segun la etiqueta agent de la model card.
- Ejecucion en CPU y entornos de baja memoria gracias a su tamano y cuantizacion Q8_0.
- Compatibilidad con Ollama y llama.cpp (servidor HTTP incluido).
- No se documentan capacidades de vision, audio, modo thinking explicito ni function calling nativo fuera del formato JSON estructurado descrito.

## Casos de uso

- Prototipado de asistentes de tienda online: el modelo puede generar respuestas conversacionales y emitir llamadas a herramientas en JSON para consultar stock, precios o crear pedidos, lo que permite validar el diseno de un agente de e-commerce antes de invertir en modelos mayores.
- Generacion de plantillas de interfaz web: produce fragmentos de HTML5 y clases de Tailwind CSS a partir de descripciones, util para maquetacion rapida en entornos con recursos limitados.
- Pruebas de integracion de agentes en CI: al ser un GGUF de 349 MB, puede ejecutarse en runners de CI sin GPU y usarse para tests de contrato del formato tool_call y de los esquemas JSON.
- Asistente de codigo para React y Node.js en entornos de desarrollo con CPU: autocompletado y generacion de componentes o rutas de API en maquinas sin acelerador grafico.
- Demostraciones y evaluaciones de borde: su tamano permite desplegarlo en dispositivos de baja memoria o en contenedores ligeros para validar latencia y calidad antes de escalar a las variantes 1.5B, 3B o 7B-A1B de la familia.
- Traduccion y atencion al cliente multilingue ligera: cubre conversaciones basicas en arabe, ingles, frances, espanol y aleman, adecuado para prototipos de soporte en tiendas con clientela internacional.
- Generacion de consultas SQL para informes de tienda: puede redactar consultas a partir de lenguaje natural para paneles internos de bajo trafico.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el archivo Q8_0 ocupa 349 MB; la inferencia completa cabe en menos de 1 GB de memoria, incluida la cache de contexto.
- GPU recomendadas: no requiere GPU; funciona en CPU. Cualquier GPU consumer con 2 GB o mas de VRAM es suficiente (por ejemplo, GTX 1050, RTX 3050 o superiores).
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer moderna e incluso en iGPU con memoria unificada.
- Opciones de despliegue: Ollama (ollama run hf.co/nepetai/Ivis-N1.4-350M-GGUF), llama.cpp (llama-server), y cualquier runtime compatible con GGUF. La etiqueta endpoints_compatible sugiere integracion con APIs de tipo OpenAI.
- Latencia y throughput: no disponibles en la informacion proporcionada; la model card solo afirma alto rendimiento en CPU simples, sin cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Ivis-N1.4-350M | 340M | 128K declarado | Apache 2.0 | GGUF Q8_0 | Fine-tune de Granite 4.0 H 350M; especializado en web y e-commerce |
| ibm-granite/granite-4.0-h-350m | 350M | no disponible | Apache 2.0 | safetensors y otros | Modelo base de IBM; sin especializacion de dominio |
| Qwen2.5-0.5B | 500M | 32K | Apache 2.0 | safetensors, GGUF | Alternativa generalista compacta, sin fine-tune de e-commerce |
| SmolLM2-360M | 360M | 8K | Apache 2.0 | safetensors, GGUF | Modelo pequeno generalista de Hugging Face |

La comparativa se limita a parametros, contexto y licencia: no hay datos de benchmarks del modelo evaluado que permitan comparar rendimiento de forma rigurosa.

## Limitaciones y advertencias

- Modelo experimental: el propio autor lo califica como vista previa de borde para investigacion y pruebas de baja memoria, y desaconseja su uso en produccion para tareas de arabe, web o tienda.
- Riesgo elevado de alucinacion: con 340M parametros, la fidelidad factual y la coherencia en conversaciones largas son limitadas; el formato tool_call puede degradarse en cadenas de varios pasos.
- Contexto de 128K declarado no verificado: el ejemplo de llama.cpp usa 8192 tokens, y no hay evidencia publicada de rendimiento real a contextos largos.
- Sesgos: no se documentan evaluaciones de sesgo; el entrenamiento de IBM y el fine-tune del autor pueden introducir sesgos linguisticos y culturales no medidos.
- Idiomas: aunque declara cinco idiomas, el arabe y el ingles son los idiomas de referencia del autor; el rendimiento en espanol, frances y aleman no esta evaluado.
- Licencia Apache 2.0: permite uso comercial, pero al derivar de Granite 4.0 H 350M conviene revisar las condiciones del modelo base y la atribucion requerida.
- Sin garantias de soporte: el repositorio no tiene descargas ni likes en el momento de la ficha, y no hay documentacion de mantenimiento o versionado.
- Formato unico: solo se ofrece GGUF Q8_0; no hay safetensors ni otras cuantizaciones publicadas en el repositorio.

## Enlaces

- Hugging Face: https://huggingface.co/nepetai/Ivis-N1.4-350M-GGUF
- Modelo base: https://huggingface.co/ibm-granite/granite-4.0-h-350m
- GitHub del autor: https://github.com/HassanTech1
- LinkedIn del autor: https://www.linkedin.com/in/alhasan-almazhani-9a78b4245/
- Zenodo: https://zenodo.org/records/24629843

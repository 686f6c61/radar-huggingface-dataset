# NovaCorp/SCHOOL_DAYS.Gemma3-1B-iMatrix

## Resumen

SCHOOL_DAYS.Gemma3-1B-iMatrix es un modelo de generacion de texto derivado de la familia Gemma 3 de Google y publicado por el usuario NovaCorp en Hugging Face. Se distribuye exclusivamente como archivo GGUF cuantizado con el metodo iMatrix y esta orientado a la libreria llama.cpp, con el fin de ejecutar simulaciones sociales conversacionales: novela visual, ficcion interactiva y roleplay con tematica de drama psicologico y romance.

El modelo esta afinado (o al menos etiquetado) para el escenario "school-days", con soporte declarado de multiples finales y simulacion social. Los metadatos del Hub registran 999.885.952 parametros (cerca de 1B) y un tamano de repositorio de 3,8 GB, con idiomas declarados espanol e ingles. La licencia es la Gemma License, heredada del modelo base.

Su relevancia practica es limitada pero concreta: ocupa un nicho de modelos muy pequenos y desplegables en CPU para juegos de texto, prototipos de personajes y aplicaciones de ficcion interactiva con presupuesto de computo minimo. No hay evidencia de benchmarks publicados ni de evaluaciones cuantitativas en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivado de Gemma 3 (familia 1B); no se detallan mas especificaciones en la model card |
| Parametros totales | 999.885.952 (aproximadamente 1B, segun metadatos del Hub) |
| Parametros activos | no disponible (no es un modelo MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF cuantizado con iMatrix (nivel o niveles concretos no disponibles) |
| Idiomas soportados | Espanol (es) e ingles (en) |
| Licencia | Gemma (license:gemma) |
| Formato de pesos | GGUF (libreria llama.cpp); tamano del repositorio: 3,8 GB |

## Arquitectura y entrenamiento

La ficha publicada no detalla el proceso de entrenamiento. Por los metadatos y la nomenclatura del modelo, se trata de una variante de Gemma 3 de alrededor de 1.000 millones de parametros, es decir, un transformer de escala pequena. El autor no documenta el numero de tokens de entrenamiento, la composicion del dataset, ni si se empleo RLHF, DPO u otra tecnica de alineamiento, por lo que estos datos deben considerarse no disponibles.

El unico detalle tecnico diferencial documentado es la cuantizacion: el repo se publica en formato GGUF generado con el metodo iMatrix, una tecnica de cuantizacion de precision mixta que pondera las capas segun su importancia (tipicamente medida por la matriz de importancia de la activacion) para conservar mejor la calidad en modelos pequenos. El resto de decisiones de arquitectura, atencion o ventana de contexto no aparece en la model card ni en los metadatos.

## Capacidades

- Generacion de texto conversacional en espanol e ingles, orientada a turnos de dialogo.
- Simulacion social y ficcion interactiva: la model card declara soporte de "multiple-endings", lo que sugiere entrenamiento o prompting para ramificar narrativas.
- Roleplay y caracterizacion de personajes dentro del genero de drama psicologico y romance.
- Aparente soporte de formato de chat / generacion de conversaciones (etiqueta "conversational" y "endpoints_compatible").
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso estructurado ni modo "thinking".
- No se documenta capacidad de vision, audio ni multimodalidad, pese a que la familia Gemma 3 incluye variantes multimodales.
- Etiqueta "not-for-all-audiences": el autor advierte de contenido no apto para publico general en el dominio de entrenamiento.

## Casos de uso

- Novela visual o ficcion interactiva en solitario: el modelo actua como narrador y "motor" de dialogos con ramificaciones y finales multiples, ejecutandose localmente en CPU o en una GPU modesta por su tamano de 1B en GGUF.
- Prototipado rapido de personajes de roleplay: por su huella reducida, permite iterar rapidamente prompts de personalidad y escenas de drama escolar sin costes de API.
- Aplicacion de chat educativa o de simulacion social para experimentacion academica: sirve como banco de pruebas para estudiar comportamiento conversacional en espanol e ingles a bajo coste.
- Pruebas de cuantizacion e investigacion en llama.cpp: al publicarse con iMatrix, es un punto de partida experimental para medir el impacto de la cuantizacion en modelos de ~1B orientados a creatividad narrativa.
- Generacion de guiones y dialogos para proyectos indie de videojuegos narrativos: puede integrarse via llama.cpp en un motor de juego para generar respuestas de NPCs en escenas escolares.
- Evaluacion de seguridad y contenido en modelos de roleplay: su etiqueta "not-for-all-audiences" lo convierte en un caso interesante para analizar riesgos de contenido en modelos pequenos ajustados a tematicas sensibles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card y los metadatos del Hub no incluyen cifras de MMLU, HumanEval, GSM8K, ni evaluaciones especificas de calidad narrativa o de roleplay.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un modelo de ~1B en GGUF, cabe en rangos de aproximadamente 1-2 GB en cuantizaciones bajas (Q4) y en torno a 2-3 GB en cuantizaciones mas altas, aunque el tamano exacto de los archivos no se detalla (el repo completo ocupa 3,8 GB).
- GPU recomendadas: cualquier GPU consumer con 4 GB o mas de VRAM (GTX 1650, RTX 3050, RTX 4060; tambien integradas modernas). GPU de datacenter (A100, H100) no son necesarias ni aportarian ventajas significativas a esta escala.
- Cabe en consumer GPU: si, en practicamente cualquier GPU comercial reciente; tambien en CPU mediante llama.cpp.
- Opciones de despliegue: llama.cpp (libreria declarada), Ollama y otros frontales compatibles con GGUF; la etiqueta "endpoints_compatible" sugiere compatibilidad con endpoints estilo OpenAI servidos desde llama.cpp.
- Latencia y throughput estimados: no disponibles (no hay mediciones publicadas).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| SCHOOL_DAYS.Gemma3-1B-iMatrix | ~1B | no disponible | GGUF (iMatrix) | Gemma | Fine-tune de nicho en roleplay/novela visual, es/en |
| Gemma 3 1B (base) | ~1B | no disponible en esta ficha | safetensors, GGUF | Gemma | Modelo base de proposito general; su contexto y calidad son el techo de referencia, aunque no se documentan cifras aqui |
| Otros fine-tunes de ~1B para roleplay en GGUF | ~1B | no disponible | GGUF | variable | Categoria habitual en la comunidad; sin datos concretos para comparar en la informacion disponible |

No se han encontrado comparativas cuantitativas publicadas para este modelo. La busqueda web proporcionada no devolvio resultados relacionados con el modelo, solo un articulo sin relacion, por lo que no existe base para comparar rendimiento.

## Limitaciones y advertencias

- Riesgo de alucinacion elevado: con ~1B de parametros y sin evaluaciones publicadas, la coherencia en dialogos largos, la consistencia de personajes y el respeto a reglas narrativas pueden degradarse rapidamente.
- Contexto desconocido: no se documenta la longitud de contexto, lo que impide garantizar coherencia en conversaciones multi-turno extensas.
- Sesgos: los sesgos del modelo base Gemma 3 se ven amplificados por un ajuste de nicho, y no hay evaluaciones de sesgo ni de toxicidad.
- Contenido no apto: la etiqueta "not-for-all-audiences" advierte de que el fine-tune puede generar contenido sensible o inapropiado; se recomienda filtrado y moderacion en cualquier despliegue publico.
- Restricciones de licencia: la licencia Gemma impone condiciones de uso (termos prohibidos, requisitos de atribucion y obligaciones de redistribucion). Antes de usar comercialmente conviene revisar la version exacta de la Gemma Terms of Use aplicable.
- Trazabilidad limitada: el autor no detalla datos de entrenamiento, metodo de fine-tuning ni hyperparametros; el modelo no es reproducible a partir de la informacion publicada.
- Sin soporte structurado: no consta tool calling, modo razonamiento ni multimodalidad, por lo que no es adecuado para agentes ni pipelines de efectos.

## Enlaces

- Hugging Face: https://huggingface.co/NovaCorp/SCHOOL_DAYS.Gemma3-1B-iMatrix
- Repositorio multimedia asociado mencionado en la model card (archivo de audio): https://huggingface.co/NovaCorp/Multimedia/resolve/main/source/SchoolDays.ogg
- La busqueda web no devolvio enlaces relevantes adicionales (papers, blogs, repos o demos) relacionados con este modelo.
- Para informacion sobre la familia base: no disponible en la informacion proporcionada.

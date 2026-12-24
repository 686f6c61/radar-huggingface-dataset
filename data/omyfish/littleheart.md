# OMyFish/LittleHeart

## Resumen

LittleHeart es un modelo de lenguaje de pequeno tamano (en torno a 200 millones de parametros, segun la model card) desarrollado por el usuario OMyFish y publicado en Hugging Face. Su objetivo declarado es entrenar un modelo con una "personalidad" mas marcada utilizando corpus procedentes de la internet china: foros como Baidu Tieba, respuestas de Zhihu, notas de Xiaohongshu, comentarios de Bilibili, el dataset COIG-CQIA y el subconjunto ruozhiba. Es, por tanto, un experimento de ajuste de estilo y tono sobre datos conversacionales informales, mas que un modelo de proposito general orientado a razonamiento o codigo.

El repositorio ocupa 0,8 GB y se actualizo por ultima vez el 20 de diciembre de 2026. La model card no detalla la arquitectura, la longitud de contexto, los tipos de cuantizacion ni los idiomas soportados de forma explicita, y no se han publicado resultados de benchmarks. La relevancia de esta ficha es principalmente documental: permite evaluar si el modelo encaja en un experimento de generacion conversacional en chino antes de invertir tiempo en descargarlo o probarlo.

La construccion del modelo se inspira en el libro *Build a Large Language Model (From Scratch)* de Sebastian Raschka, lo que sugiere una arquitectura transformer decoder-only implementada desde cero con fines formativos. La licencia es "mitnc-1.0", referenciada a un repositorio externo de GitHub en lugar de a una licencia estandar de codigo abierto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (implied por la referencia a *Build a Large Language Model (From Scratch)*; no detallada en la model card) |
| Parametros totales | ~0,2 B (200 millones, aproximado segun la model card) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (los corpus de entrenamiento son en chino) |
| Licencia | mitnc-1.0 (license_name: mitnc-1.0, license_link en GitHub del proyecto the-shop) |
| Formato de pesos | no disponible (el repositorio ocupa 0,8 GB, compatible con pesos en safetensors o binarios, sin confirmar) |

## Arquitectura y entrenamiento

La model card indica que la construccion del modelo se basa en el enfoque de *Build a Large Language Model (From Scratch)* de Sebastian Raschka, lo que implica un transformer decoder-only implementado manualmente, con normalizacion tipo LayerNorm/RMSNorm, atencion causal y feed-forward, aunque los hiperparametros concretos (numero de capas, dimension de embeddings, cabezas de atencion) no se publican. El tamano aproximado de 200 millones de parametros situa al modelo en la categora de modelos pequenos, disenados para ejecutarse en hardware modesto.

El entrenamiento utiliza principalmente corpus conversacionales e informales en chino. Entre los datasets listados figuran COIG-CQIA (instrucciones de calidad), varias colecciones de Baidu Tieba (incluidas SunXiaochuan y KangYaBeiGuo), ruozhiba-raw, Tieba-SomeInterestin, notas de Xiaohongshu (rednote), dos conjuntos de comentarios de Bilibili (bilibili_comments_sharegpt y biliccomment) y respuestas destacadas de Zhihu (Zhihu-KOL). No se especifica el numero total de tokens, el numero de epocas, la mezcla exacta de proporciones, ni si hubo etapas de RLHF, DPO o instruccion supervisada. Tampoco se describe ninguna innovacion tecnica adicional como decodificacion especulativa, atencion lineal o tecnicas de eficiencia.

## Capacidades

- Generacion de texto conversacional en chino, con especial enfasis en estilos informales propios de foros, comentarios y respuestas de redes sociales.
- Ajuste de "personalidad" o tono, que es el objetivo declarado del proyecto (modelo "mas personal").
- No se documenta soporte de tool calling o function calling.
- No se documenta soporte para agentes ni razonamiento multi-paso.
- No se documenta capacidad multilingue mas alla del chino.
- No se documenta vision, audio, modo thinking ni otras capacidades especiales.

## Casos de uso

- Generacion de respuestas estilo foro chino: el modelo puede producir replicas con tono informal y jerga propia de Baidu Tieba o ruozhiba, ya que esos corpus formaron parte del entrenamiento, lo que lo hace util para prototipos de chatbots con estilo marcadamente coloquial.
- Simulacion de comentarios en redes sociales: para generar comentarios de Bilibili o notas de Xiaohongshu en tareas de aumento de datos o prototipado de productos editoriales.
- Investigacion sobre estilizacion por fine-tuning: al ser un modelo pequeno entrenado desde cero sobre corpus especificos, sirve como caso de estudio para entender como el corpus selecciona el tono del output.
- Experimentos docentes: al seguir la metodologia de *Build a Large Language Model (From Scratch)*, es un ejemplo practico para cursos de formacion en LLM sobre entrenamiento de modelos pequenos.
- Generacion de respuestas de estilo "KOL" en Zhihu: puede emplearse en demos que imiten el registro de respuestas extensas y argumentadas de la plataforma.
- Prototipado rapido en local: con alrededor de 200 millones de parametros y un repositorio de 0,8 GB, cabe en GPUs de consumo y permite iterar sin infraestructura en la nube, siempre que la tarea sea generacion conversacional en chino.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con ~0,2 B de parametros, en fp16 rondaria los 0,4-0,5 GB de pesos, y en cuantizacion int8/int4 seria inferior, aunque no se confirma el formato ni los tipos de cuantizacion soportados.
- GPU recomendadas: no disponible; al tratarse de un modelo de ~200 M de parametros cabe previsiblemente en cualquier GPU de consumo (RTX 3060, RTX 4090, etc.) e incluso en CPU, pero no hay datos oficiales.
- Cabe en consumer GPU: si, previsiblemente por tamano, aunque no esta confirmado en la model card.
- Opciones de despliegue: no disponible; no se publican instrucciones para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OMyFish/LittleHeart | ~0,2 B (aprox.) | no disponible | no disponible | mitnc-1.0 | Hugging Face, 0 descargas, 0 likes en el momento de la consulta |
| Modelos comparables de ~200 M en chino | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de informacion suficiente en la consulta para establecer una comparativa cuantitativa con alternativas concretas; se recomienda contrastar con modelos chinos de tamano similar publicados en Hugging Face antes de adoptar este.

## Limitaciones y advertencias

- Sesgos conocidos: el entrenamiento se basa en corpus de foros y redes sociales, por lo que es esperable que el modelo reproduzca sesgos, jerga ofensiva o contenidos de baja calidad presentes en esos datasets; no se documenta ningun filtrado.
- Riesgo de alucinacion: alto, propio de un modelo de ~200 M de parametros entrenado sobre datos conversacionales; no apto para tareas que requieran fiabilidad factual.
- Limitaciones de contexto o idioma: no se publica la longitud de contexto; el soporte de idiomas no esta declarado, aunque los datos son mayoritariamente en chino.
- Restricciones de licencia: la licencia "mitnc-1.0" se referencia a un repositorio de GitHub externo, por lo que conviene revisar sus terminos antes de un uso comercial; no es una licencia MIT estandar.
- Produccion: no hay benchmarks, no hay documentacion de cuantizacion, pipeline ni formato de pesos, y el repositorio no registra descargas ni likes, por lo que no se recomienda su uso en produccion sin una evaluacion propia.
- La model card esta redactada en chino y no traduce los detalles tecnicos a otros idiomas.

## Enlaces

- Hugging Face: https://huggingface.co/OMyFish/LittleHeart
- Licencia (referenciada en la model card): https://github.com/the-shop/mitnc/blob/main/LICENSE
- Proceso de construccion (articulo de Bilibili): https://www.bilibili.com/opus/1272318962683609113

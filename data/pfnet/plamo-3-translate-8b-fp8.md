# pfnet/plamo-3-translate-8b-FP8

## Resumen

PLaMo 3 Translate 8B FP8 es la variante cuantizada en FP8 del modelo de traduccion especializado PLaMo 3 Translate 8B, desarrollado por Preferred Networks (PFN). El modelo base se construyo a partir de PLaMo 3 NICT, un modelo preentrenado fruto de la investigacion conjunta entre PFN y el National Institute of Information and Communications Technology (NICT) de Japon, y posteriormente se entreno sobre decenas de miles de millones de tokens de datos centrados en traduccion. Esta version FP8 cuantiza pesos y activaciones a 8 bits, reduciendo el peso del repositorio a 9,4 GB frente a los aproximadamente 17 GB de la version BF16.

El modelo cubre traduccion entre 53 idiomas, incluidos espanol, catalogo, euskera y gallego dentro del conjunto de lenguas soportadas, y admite contexto adicional y glosarios para mejorar la coherencia terminologica. La longitud maxima durante el entrenamiento fue de 32.768 tokens combinando entrada y salida, lo que permite traducir pasajes largos en una sola pasada. No es un modelo de chat: no ha recibido ajuste por instrucciones y trata cualquier texto de entrada como material a traducir.

La relevancia actual radica en que ofrece calidad de traduccion de primer nivel en el par japones-ingles y en combinaciones multilingues, con un formato FP8 listo para servir en vLLM con el mismo comando de lanzamiento que la version BF16, lo que simplifica su despliegue en produccion con menor huella de memoria.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia PLaMo 3, codigo personalizado `plamo3`) |
| Parametros totales | 8.531.750.912 (8,53 mil millones) |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | 32.768 tokens (entrada + salida combinadas, maximo durante entrenamiento) |
| Tipos de cuantizacion | FP8 (pesos y activaciones); la familia incluye tambien BF16, W4A16, W4AFP8, NVFP4, GGUF y MLX-4bit en repositorios separados |
| Idiomas soportados | 53 idiomas: ar, az, be, bg, bn, ca, ceb, de, en, es, et, eu, fa, fr, gu, he, hi, hr, hu, hy, id, it, ja, jv, ka, kk, km, ko, lt, lv, ml, mr, ms, my, ne, nl, pa, pl, ru, si, sk, sl, sr, sw, ta, te, th, tl, ur, uz, vi, zh |
| Licencia | PLaMo Community License (licencia "other"; uso personal, educativo y no comercial gratuito sin registro) |
| Formato de pesos | safetensors (FP8), cargable con transformers y vLLM |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de 8,53 mil millones de parametros perteneciente a la familia PLaMo 3, con codigo personalizado registrado bajo la etiqueta `plamo3`. Se construyo en dos fases: primero un preentrenamiento general (PLaMo 3 NICT, desarrollado con NICT) y despues un entrenamiento adicional sobre decenas de miles de millones de tokens de datos orientados especificamente a traduccion. La model card no detalla la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO; el modelo esta explicitamente disenado solo para traduccion y no ha pasado por ajuste por instrucciones.

La innovacion principal de esta variante es la cuantizacion FP8 de pesos y activaciones, que reduce el tamano del repositorio a 9,4 GB y permite servir el modelo con vLLM usando el mismo comando que la version BF16. El modelo admite contexto circundante y glosarios como entradas auxiliares, y ofrece la opcion de estilo llano o cortes para la salida en japones. La ventana de entrenamiento de 32.768 tokens (entrada y salida combinadas) condiciona el troceado de textos largos.

## Capacidades

- Traduccion multilingue entre 53 idiomas, con evaluacion destacada en japones-ingles y en combinaciones japones y ingles con 14 lenguas adicionales.
- Traduccion bidireccional entre cualquiera de los pares cubiertos por el conjunto de idiomas soportados.
- Uso de contexto circundante para desambiguar y mantener coherencia en documentos largos.
- Soporte de glosarios para forzar terminologia especifica (util en dominios tecnicos, legales o de producto).
- Seleccion de estilo de salida en japones: llano o cortes.
- Traduccion de pasajes largos en una sola pasada dentro del limite de 32.768 tokens combinados.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: no es un modelo de instrucciones.
- No dispone de modo thinking, vision ni audio segun la informacion disponible.

## Casos de uso

- Traduccion de documentacion tecnica: el modelo procesa bloques de hasta 32.768 tokens combinados entrada-salida y admite glosarios, lo que permite fijar terminologia de API y mantener consistencia en manuales de producto.
- Localizacion de software y webs multilingues: con 53 idiomas y estilo configurable en japones, encaja en pipelines de localizacion que generan versiones en espanol, catalan, euskera, frances, aleman o japones desde un unico original.
- Traduccion de articulos y prensa con contexto: el soporte de contexto circundante ayuda a resolver pronombres y referencias en parrafos largos, reduciendo errores de coherencia.
- Atencion al cliente multilingue en modo traduccion: se puede usar como capa de traduccion de mensajes entrantes y salientes en un sistema mayor, no como agente conversacional, ya que no sigue instrucciones.
- Traduccion de subtitulos y transcripciones: la ventana de 32.768 tokens permite procesar transcripciones extensas por bloques, con glosarios para nombres propios y terminos recurrentes.
- Traduccion juridica o administrativa asistida: el uso de glosarios permite fijar terminologia contractual, aunque requiere revision humana por el riesgo de alucinacion en dominios especializados.
- Investigacion en traduccion automatica: sirve como referencia multilingue de 8B parametros en FP8 para comparativas de calidad y eficiencia en entornos academicos (uso gratuito bajo la licencia).

## Benchmarks y rendimiento

La model card presenta resultados en forma de figura (no de tabla numerica) y no publica cifras concretas en el texto. Los datos disponibles indican:

| Evaluacion | Metrica | Resultado |
|---|---|---|
| Japones-ingles | media de PFTB, SaaS y WMT24++ COMET-22 | no disponible (solo figura) |
| Japones con 14 idiomas | media de FLORES+ chrF++ en ambas direcciones | no disponible (solo figura) |
| Ingles con 14 idiomas | media de FLORES+ chrF++ en ambas direcciones | no disponible (solo figura) |

La model card afirma que incluso el modelo de 2B supera a los LLM especializados en traduccion comparados (TranslateGemma y HY-MT2) en todas las metricas de la figura, pero no se ofrecen los valores numericos. Los 14 idiomas evaluados en FLORES+ son: japones, ingles, arabe, indonesio, italiano, neerlandes, coreano, espanol, tailandes, chino simplificado y tradicional, aleman, frances, vietnamita y ruso.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio FP8 ocupa 9,4 GB, por lo que se necesita al menos ese espacio mas overhead de activaciones y cache KV; con contexto de 32.768 tokens la cache KV incrementa el consumo de forma notable.
- GPU recomendadas: H100, A100 y GPUs con soporte nativo de FP8 (familia Hopper y posteriores, asi como Ada Lovelace para FP8 en vLLM). El modelo esta pensado para servirse con vLLM.
- GPU de consumo: cabe en GPUs consumer con 16 GB o mas de VRAM si se usa FP8 o variantes W4A16/GGUF; para contextos largos conviene 24 GB o mas.
- Opciones de despliegue: vLLM (soporte explicito, mismo comando que BF16), transformers con el codigo personalizado `plamo3`; para hardware sin FP8 estan disponibles GGUF (llama.cpp/Ollama) y MLX-4bit en repositorios separados.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PLaMo 3 Translate 8B FP8 | 8,53B | 32.768 tokens (entrada+salida) | Traduccion especializada, 53 idiomas | PLaMo Community License | Hugging Face, vLLM |
| PLaMo 3 Translate 2B | no disponible | 32.768 tokens (entrada+salida) | Traduccion especializada | PLaMo Community License | Hugging Face |
| TranslateGemma | no disponible | no disponible | Traduccion especializada | no disponible | no disponible |
| HY-MT2 | no disponible | no disponible | Traduccion especializada | no disponible | no disponible |

La model card cita TranslateGemma y HY-MT2 como modelos de traduccion comparados en sus evaluaciones, pero no proporciona sus especificaciones. No se dispone de datos numericos de rendimiento comparativo en el texto.

## Limitaciones y advertencias

- No es un modelo de chat ni de instrucciones: cualquier texto de entrada se trata como material a traducir, incluso si contiene ordenes; no debe usarse para tareas distintas de la traduccion.
- Riesgo de alucinacion en dominios especializados (legal, medico, tecnico) y en idiomas de bajos recursos; se recomienda revision humana en produccion.
- Limite de 32.768 tokens combinando entrada y salida: los documentos mas largos deben trocearse, lo que puede romper la coherencia entre fragmentos.
- Sesgos no documentados en la informacion disponible; al ser un modelo entrenado mayoritariamente para pares con japones e ingles, la calidad puede ser desigual en pares que no incluyan estas lenguas.
- Licencia PLaMo Community License: el uso personal, educativo y no comercial es gratuito sin registro, pero el uso comercial esta sujeto a condiciones adicionales que deben consultarse en el enlace de licencia.
- La cuantizacion FP8 puede introducir una ligera perdida de calidad frente a BF16; no se publican metricas de esa degradacion en la informacion disponible.
- Requiere codigo personalizado (`plamo3`) para cargarse con transformers, lo que puede limitar la compatibilidad con herramientas que no lo soporten.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/pfnet/plamo-3-translate-8b-FP8
- Modelo base BF16: https://huggingface.co/pfnet/plamo-3-translate-8b
- Blog tecnico de PFN: https://www.preferred.jp/en/blog/tech/plamo-3-translate-weight-release
- Licencia PLaMo Community: https://plamo.preferredai.jp/info/plamo-community-license-en
- Variante 0.8B: https://huggingface.co/pfnet/plamo-3-translate-0.8b
- Variante 2B: https://huggingface.co/pfnet/plamo-3-translate-2b
- Variante 31B: https://huggingface.co/pfnet/plamo-3-translate-31b
- Variante GGUF 8B: https://huggingface.co/pfnet/plamo-3-translate-8b-GGUF
- Variante MLX-4bit 8B: https://huggingface.co/pfnet/plamo-3-translate-8b-MLX-4bit

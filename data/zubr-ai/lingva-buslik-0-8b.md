# Zubr-AI/lingva-buslik-0.8b

## Resumen

Lingva Buslik 0.8B es un modelo de traduccion automatica de 890 millones de parametros (aproximadamente 0,8B) desarrollado por Zubr-AI (tambien identificado en la model card como alekringtonnn-ai). Su proposito es la traduccion rapida y de calidad tanto de frases cortas como de documentos extensos en hardware modesto, incluyendo telefonos moviles. Se distribuye en formato GGUF cuantizado con un tamano de repositorio de 1,4 GB y se apoya en la arquitectura de la linea PLaMo (plamo3), de la que hereda datos y conocimiento mediante un pipeline de entrenamiento propio, no un fine-tune convencional.

La innovacion tecnica central es la generacion de tokens con vocabulario restringido (VCTG, Vocabulary-Constrained Token Generation), que limita la generacion a un diccionario apropiado para la tarea y evita la deriva estilistica. Sobre esa base se anade una jerarquia de grupos semanticos (grupo general, subgrupos y mini-grupos) que permite traducir documentos largos bloque a bloque, manteniendo coherencia terminologica y de tono entre secciones.

El modelo declara soporte para 56 idiomas, una ventana de contexto de 256K tokens segun la arquitectura plamo3, deteccion automatica de idioma y licencia Apache 2.0. Es relevante para despliegues donde modelos de traduccion de 8B o superiores no caben, y para pipelines que necesitan procesar documentos muy largos con recursos limitados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Linea plamo3 (transformer) con pipeline de entrenamiento propio y VCTG; detalles internos no disponibles |
| Parametros totales | 890.344.960 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 256K tokens (declarado en la model card, heredado de plamo3) |
| Tipos de cuantizacion | GGUF; la model card menciona 3 opciones de cuantizacion, pero la tabla de versiones aparece truncada y no se detallan los nombres |
| Idiomas soportados | 56 idiomas: ar, az, be, bg, bn, ca, ceb, de, en, es, et, eu, fa, fr, gu, he, hi, hr, hu, hy, id, it, ja, jv, ka, kk, km, ko, lt, lv, ml, mr, ms, my, ne, nl, pa, pl, ru, sk, sl, sr, sw, ta, te, th, tl, ur, uz, vi, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (libreria VCTG); pesos safetensors con 890.344.960 parametros segun metadatos |

## Arquitectura y entrenamiento

La model card describe el modelo como un desarrollo original construido sobre la linea arquitectonica plamo3, no como un fine-tune de pesos existentes. El autor afirma que se entreno con los datos y el conocimiento del modelo plamo3 mediante un pipeline propio, destilando esa capacidad de traduccion en un modelo compacto de 0,8B. No se especifican el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO.

La innovacion destacable es VCTG (Vocabulary-Constrained Token Generation): en lugar de muestrear libremente sobre todo el vocabulario, la generacion se restringe a un diccionario adecuado a la tarea, lo que segun el autor acelera la generacion, mantiene el registro estilistico y estabiliza el comportamiento en textos largos. Sobre esto se apoya la jerarquia de grupos semanticos: un grupo general con el tema global, subgrupos con temas mas concretos y mini-grupos que almacenan un numero fijo de palabras. Cada frase se traduce dentro del grupo al que pertenece, con su propio contexto local, y los grupos intercambian contexto entre si para preservar terminologia y tono a lo largo del documento.

## Capacidades

- Traduccion automatica entre 56 idiomas, incluyendo pares con espanol, ingles, ruso, belaruso, aleman, frances, japones, chino, arabe, hindi y vietnamita.
- Traduccion de frases cortas y de documentos extensos mediante el recorrido por grupos semanticos.
- Deteccion automatica de idioma: sin configuracion explicita, detecta entrada en japones o ingles y traduce al otro idioma.
- Parametros explicitos de control: `target_lang`, `source_lang`, `form` y `glossary`.
- Generacion con vocabulario restringido (VCTG) para consistencia estilistica.
- Capacidad conversacional segun los tags del repositorio.
- Soporte de glosarios para mantener terminologia especifica.
- No se documentan capacidades de tool calling, agentes, vision, audio ni modo de razonamiento explicito.

## Casos de uso

- Traduccion de documentacion tecnica larga: el modelo procesa el documento por grupos semanticos y mantiene la terminologia coherente entre secciones, gracias a la ventana de 256K tokens y al intercambio de contexto entre grupos.
- Localizacion de sitios web y aplicaciones: con 56 idiomas y parametros `target_lang`/`source_lang`, se puede integrar en un pipeline de localizacion que traduzca cadenas y paginas completas sin GPU dedicada.
- Traduccion en dispositivos moviles o embebidos: el tamano cuantizado de aproximadamente 0,4-0,5 GB por fichero permite ejecutarlo en telefonos y portatiles donde no caben modelos de 8B o superiores.
- Atencion al cliente multilingue: la deteccion automatica de idioma y la capacidad conversacional permiten traducir conversaciones multi-turno en tiempo real en un backend modesto.
- Traduccion de contratos o textos legales con glosario: el parametro `glossary` y la consistencia por mini-grupos ayudan a fijar terminos juridicos a lo largo del documento.
- Procesamiento por lotes de grandes volumenes de texto: la generacion restringida por VCTG reduce el coste por token y permite alto throughput en CPU o GPU de gama baja.
- Traduccion de subtitulos y contenido audiovisual: la velocidad de generacion y el tamano reducido facilitan el procesamiento de muchos segmentos cortos con baja latencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 0,4-0,5 GB por fichero GGUF cuantizado; en FP16 el modelo de 890M parametros rondaria 1,8 GB.
- Cabe en GPU de consumo: cualquier GPU con 2 GB o mas de VRAM; tambien en CPU y en telefonos moviles.
- GPU recomendadas: no se especifican; por tamano, RTX 3060, RTX 4060 o superiores son mas que suficientes. Para lotes grandes, A100 o H100 no son necesarias pero permitirian mayor paralelismo.
- Opciones de despliegue: llama.cpp, Ollama y otros runners compatibles con GGUF; la libreria declarada es VCTG. No se confirma soporte de vLLM ni TGI.
- Latencia y throughput: no disponibles; la model card afirma generacion rapida gracias a VCTG, sin cifras concretas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Lingva Buslik 0.8B | 890M | 256K (declarado) | Apache 2.0 | GGUF | Traduccion, VCTG, 56 idiomas |
| NLLB-200 distilled 600M | 600M | 512 tokens | CC-BY-NC 4.0 | safetensors | Traduccion, 200 idiomas, no comercial |
| M2M-100 418M | 418M | 1024 tokens | MIT | safetensors | Traduccion multilingue, sin VCTG |
| OPUS-MT (Helsinki-NLP) | variable (~75M por par) | 512 tokens | CC-BY 4.0 | safetensors | Modelos bilingues por par |

La comparativa se basa en caracteristicas publicas de modelos de traduccion de tamano similar; no hay datos de rendimiento de Lingva Buslik 0.8B para contrastar calidad. Destaca frente a NLLB por licencia Apache 2.0 (uso comercial sin restriccion) y por la ventana de contexto declarada, muy superior.

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos; al ser un modelo de traduccion entrenado sobre datos de plamo3, puede heredar sesgos de ese corpus.
- Riesgo de alucinacion y de traducciones infieles no cuantificado: no hay benchmarks publicados que permitan estimarlo.
- La ventana de 256K tokens es una afirmacion del autor heredada de plamo3; no se verifica de forma independiente.
- La lista de 56 idiomas incluye pares con espanol, pero no se detalla la calidad por par; los pares de bajos recursos pueden rendir peor.
- El repositorio tiene 0 descargas y 1 like en el momento de la consulta, lo que indica ausencia de validacion por la comunidad.
- La tabla de cuantizaciones de la model card aparece truncada; conviene verificar los ficheros GGUF disponibles antes de desplegar.
- La libreria VCTG es poco comun; el soporte en herramientas de terceros puede ser limitado.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias ni soporte.

## Enlaces

- Hugging Face: https://huggingface.co/Zubr-AI/lingva-buslik-0.8b
- Repositorio citado en la model card: alekringtonnn-ai/lingva-buslik-0.8b (no se proporciona URL directa)
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la informacion disponible.

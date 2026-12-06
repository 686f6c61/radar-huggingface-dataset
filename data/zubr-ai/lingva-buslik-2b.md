# Zubr-AI/lingva-buslik-2b

## Resumen

lingva-buslik-2b es un modelo de traducción automática compacto de aproximadamente 2.878 millones de parámetros (2,9B reales según los pesos en safetensors) desarrollado por Zubr-AI (también referenciado como alekringtonnn-ai). Su propósito es la traducción rápida y de calidad tanto de frases cortas como de documentos extensos en hardware modesto, incluyendo PC de consumo, portátiles y teléfonos, gracias a su reducido tamaño (~1,2-1,7 GB en formato cuantizado).

El modelo se distribuye en formato GGUF y emplea una tecnología propia denominada VCTG (Vocabulary-Constrained Token Generation), que restringe la generación a un diccionario acotado según la tarea en lugar de permitir la selección libre sobre todo el vocabulario. Sobre esa base construye una jerarquía de grupos semánticos (tema general, subgrupos y minigrupos de un número fijo de palabras) que permite traducir documentos largos bloque a bloque manteniendo coherencia terminológica y de registro.

Según la model card, la arquitectura y el conocimiento proceden de la línea PLaMo (plamo3), pero el modelo no es un fine-tune estándar: se describe como un entrenamiento propio y original que destila los datos y el conocimiento de plamo3 en un traductor compacto. Soporta 52 idiomas y se publica bajo licencia Apache 2.0, lo que lo hace relevante para despliegues de traducción multilingüe en producción con requisitos de hardware bajos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Linaje plamo3 (transformer), con pipeline de entrenamiento propio; no se detalla la arquitectura interna exacta |
| Parametros totales | 2.878.595.584 (~2,9B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF cuantizado (~1,2-1,7 GB); niveles concretos no disponibles |
| Idiomas soportados | 52 idiomas: ar, az, be, bg, bn, ca, ceb, de, en, es, et, eu, fa, fr, gu, he, hi, hr, hu, hy, id, it, ja, jv, ka, kk, km, ko, lt, lv, ml, mr, ms, my, ne, nl, pa, pl, ru, sk, sl, sr, sw, ta, te, th, tl, ur, uz, vi, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repositorio de 2,9 GB) |

## Arquitectura y entrenamiento

La model card sitúa el linaje arquitectónico en plamo3, pero insiste en que lingva-buslik-2b no es una copia de pesos ni un fine-tune convencional: se describe como un modelo original construido y entrenado desde cero con un pipeline propio, destilando los datos y el conocimiento del modelo plamo3 en un traductor compacto de 2B. No se especifican el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO.

La innovación técnica central es VCTG (Vocabulary-Constrained Token Generation), que limita la generación a un diccionario restringido adecuado a la tarea: en traducción, el modelo solo elige tokens que encajan con el significado y el estilo de la frase origen. Sobre VCTG se apoya una estructura de grupos semánticos jerárquicos (un grupo general con el tema del texto, subgrupos temáticos y minigrupos de un número fijo de palabras). Cada frase se traduce dentro de su propio minigrupo con su contexto local, y los grupos intercambian contexto entre sí para mantener la terminología coherente a lo largo del documento. Además, el sistema incluye un modelo auxiliar de 1.000 millones de parámetros que se activa cuando el texto cambia de grupo semántico, de modo que cada grupo lo traduce el modelo más adecuado a su diccionario mientras el 2B mantiene el flujo principal.

## Capacidades

- Traducción automática de frases cortas y de textos muy extensos en 52 idiomas, con salida estable en documentos largos.
- Generación de texto restringida por vocabulario (VCTG) para mantener el registro y el estilo de la frase origen.
- Traducción jerárquica por grupos semánticos con contexto compartido entre grupos, orientada a consistencia terminológica.
- Enrutamiento por grupo con un modelo auxiliar de 1B para los cambios de grupo semántico.
- Ejecución en hardware de consumo y dispositivos móviles gracias al formato GGUF cuantizado.
- Capacidad conversacional (etiqueta `conversational` en el repositorio).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Modo thinking, visión o audio: no disponible.

## Casos de uso

- Traducción de documentación técnica multilingüe: el modelo procesa manuales extensos grupo a grupo, manteniendo la terminología coherente entre secciones gracias al intercambio de contexto entre grupos semánticos.
- Localización de sitios web y aplicaciones: al caber en ~1,2-1,7 GB cuantizado, puede desplegarse en el mismo servidor de la aplicación o en un portátil para traducir cadenas de interfaz y contenidos sin depender de una API externa.
- Traducción en el dispositivo (móvil o PC de consumo): su tamaño reducido permite integrarlo en aplicaciones de escritorio o móviles para traducir textos sin conexión.
- Traducción de artículos y publicaciones largas: la estructura de grupos semánticos evita la deriva de estilo y terminología en textos de varias páginas.
- Atención al cliente multilingüe: con 52 idiomas soportados y capacidad conversacional, puede traducir conversaciones de soporte en tiempo real en infraestructura modesta.
- Procesamiento por lotes de corpus multilingües: la generación restringida por vocabulario (VCTG) reduce el espacio de búsqueda y acelera la traducción masiva en pipelines de datos.
- Traducción de contenido editorial con control de registro: el filtro de diccionario de VCTG ayuda a mantener el tono adecuado en textos de marketing o legales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial; por el tamaño del repositorio (2,9 GB) y los pesos cuantizados (~1,2-1,7 GB), la inferencia cuantizada debería caber en GPUs con 2-4 GB de VRAM, aunque no se confirma en la informacion disponible.
- GPU recomendadas: no disponible. Por tamaño, cualquier GPU de consumo moderna (RTX 3060, RTX 4060, RTX 4090) debería ser suficiente; no se especifican modelos concretos.
- Cabe en GPU de consumo: sí, según la model card el modelo funciona en PC normales, portátiles, servidores e incluso teléfonos.
- Opciones de despliegue: formato GGUF, por lo que es compatible con el ecosistema de llama.cpp y presumiblemente Ollama; el repositorio incluye la etiqueta `endpoints_compatible`. vLLM y TGI no se mencionan.
- Latencia y throughput: no disponible. La model card afirma generación rápida por la restricción de vocabulario de VCTG, pero sin cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| lingva-buslik-2b | ~2,9B | no disponible | 52 | Apache 2.0 | GGUF |
| NLLB-200 (Meta) | 600M-54B | 512 tokens (variantes estándar) | 200 | CC-BY-NC 4.0 | safetensors |
| M2M-100 (Meta) | 418M-12B | 1024 tokens | 100 | MIT | safetensors |
| Opus-MT (Helsinki-NLP) | 77M por par | 512 tokens | pares individuales | CC-BY 4.0 | safetensors |

La comparación con NLLB-200 y M2M-100 se basa en características generales de estos modelos de traducción ampliamente conocidos; no se dispone de datos de rendimiento comparativo de lingva-buslik-2b en la informacion proporcionada.

## Limitaciones y advertencias

- No se han publicado resultados de benchmarks, por lo que el rendimiento real frente a otros traductores no está verificado de forma independiente.
- El repositorio registra 0 descargas y 1 like en el momento de la consulta: es un modelo muy reciente y sin validación comunitaria.
- La model card está incompleta (termina en "Other Featu"), por lo que pueden faltar especificaciones y advertencias del autor.
- No se detallan sesgos conocidos, riesgo de alucinación ni limitaciones por idioma; al ser un modelo de traducción, existe riesgo de omisiones o invenciones en textos ambiguos, especialmente en idiomas con menos datos.
- La longitud de contexto no está especificada, lo que dificulta planificar su uso en documentos de gran tamaño sin pruebas previas.
- Aunque la licencia es Apache 2.0 (permite uso comercial), conviene revisar las condiciones de los datos de origen de plamo3 antes de un despliegue comercial, ya que la model card no detalla la procedencia del dataset de entrenamiento.
- El sistema depende de un modelo auxiliar de 1B para los cambios de grupo semántico; no se especifica si ese componente se distribuye junto con el modelo de 2B ni sus requisitos.

## Enlaces

- Hugging Face: https://huggingface.co/Zubr-AI/lingva-buslik-2b
- Repositorio citado en la model card: alekringtonnn-ai/lingva-buslik-2b (no se proporciona URL directa)
- Paper, blog, repositorio de código o demo: no disponible en la informacion proporcionada.

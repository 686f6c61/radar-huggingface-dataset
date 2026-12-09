# pfnet/plamo-3-translate-31b

## Resumen

PLaMo 3 Translate 31B es un modelo de lenguaje especializado en traduccion desarrollado por Preferred Networks (PFN). Se construye sobre PLaMo 3 NICT, un modelo preentrenado fruto de la investigacion conjunta entre PFN y el National Institute of Information and Communications Technology (NICT) de Japon, y se entrena adicionalmente con decenas de miles de millones de tokens de datos centrados en traduccion. El resultado es un modelo de 31.757 millones de parametros orientado exclusivamente a la traduccion automatica de alta calidad.

El modelo cubre 53 idiomas, con especial enfasis en la combinacion japones-ingles y en traducciones multilingues que incluyen japones e ingles como lenguas pivote. Admite contexto adicional y glosarios para mejorar la coherencia terminologica, y permite elegir entre estilo llano y estilo cortes para la salida en japones. La longitud maxima durante el entrenamiento fue de 32.768 tokens sumando entrada y salida, lo que permite traducir pasajes largos en una sola pasada.

Es relevante porque se distribuye con una licencia comunitaria que permite uso personal, academico y no comercial sin registro previo, y porque la familia incluye variantes de 0,8B, 2B, 8B y 31B con formatos cuantizados (FP8, W4A16, W4AFP8, NVFP4, GGUF y MLX), lo que facilita el despliegue tanto en servidores como en hardware de consumo. No es un modelo de chat: no ha sido ajustado por instrucciones y trata cualquier texto de entrada como material a traducir.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia PLaMo 3, codigo personalizado `plamo3`) |
| Parametros totales | 31.757.456.384 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 32.768 tokens (entrada + salida combinadas durante entrenamiento) |
| Tipos de cuantizacion | BF16, FP8, W4A16, W4AFP8, NVFP4, GGUF, MLX-4bit |
| Idiomas soportados | 53 idiomas (ar, az, be, bg, bn, ca, ceb, de, en, es, et, eu, fa, fr, gu, he, hi, hr, hu, hy, id, it, ja, jv, ka, kk, km, ko, lt, lv, ml, mr, ms, my, ne, nl, pa, pl, ru, si, sk, sl, sr, sw, ta, te, th, tl, ur, uz, vi, zh) |
| Licencia | PLaMo Community License |
| Formato de pesos | safetensors (BF16 y variantes cuantizadas); GGUF y MLX en repositorios separados |

## Arquitectura y entrenamiento

El modelo se basa en la arquitectura PLaMo 3, una familia de transformers de la que no se detallan en la informacion disponible aspectos como el numero de capas, la dimension oculta o el tipo de atencion. El punto de partida es PLaMo 3 NICT, un modelo preentrenado desarrollado conjuntamente por PFN y NICT. Sobre esa base, PFN realizo un entrenamiento adicional con decenas de miles de millones de tokens de datos especificos de traduccion, lo que convierte al modelo en un sistema dedicado a la tarea de traduccion y no en un modelo de proposito general.

La ventana de entrenamiento de 32.768 tokens combinando entrada y salida permite procesar documentos de cierta extension en una sola llamada, aunque el autor recomienda dividir los textos que superen ese limite. El modelo acepta contexto circundante y glosarios como parte de la entrada, lo que sugiere un formato de prompt estructurado para condicionar la traduccion. No se especifica en la informacion disponible si hubo fases de RLHF o DPO, ni la composicion exacta del dataset de traduccion. Tampoco se detalla si emplea tecnicas como decodificacion especulativa o atencion lineal.

## Capacidades

- Traduccion automatica entre 53 idiomas, con calidad destacada en japones-ingles y en combinaciones multilingues con japones o ingles como pivote.
- Traduccion condicionada por contexto: el modelo puede tener en cuenta el texto circundante para resolver ambiguedades.
- Uso de glosarios: permite imponer terminologia concreta en la salida.
- Control de estilo en japones: eleccion entre estilo llano y estilo cortes.
- Procesamiento de pasajes largos de hasta 32.768 tokens sumando entrada y salida.
- Traduccion bidireccional en los pares evaluados (japones o ingles frente a 14 idiomas adicionales).
- No soporta tool calling ni function calling: es un modelo dedicado exclusivamente a traduccion.
- No soporta razonamiento multi-paso ni comportamiento de agente.
- No ha sido ajustado por instrucciones: el texto de entrada se trata siempre como contenido a traducir, incluso si contiene ordenes.
- No dispone de capacidades de vision ni audio.

## Casos de uso

- Traduccion de documentacion tecnica: el modelo puede traducir manuales y guias de varios miles de tokens en una sola pasada gracias a su ventana de 32.768 tokens, manteniendo coherencia terminologica si se le pasa un glosario con los terminos clave del dominio.
- Localizacion de productos hacia el mercado japones: el control de estilo llano o cortes permite adaptar el registro de la interfaz o los textos de marketing al tono adecuado, algo relevante en japones donde el nivel de cortesia cambia segun el publico.
- Traduccion de articulos y contenido editorial multilingue: con 53 idiomas cubiertos, un medio puede traducir una misma pieza a varios mercados usando japones o ingles como pivote y revisar despues con editores nativos.
- Subtitulado y transcripcion de reuniones: al aceptar contexto adicional, se pueden traducir segmentos cortos pasando el dialogo previo como contexto para resolver pronombres y referencias, lo que mejora la cohesion en conversaciones multi-turno.
- Atencion al cliente internacional: se puede integrar como capa de traduccion en un sistema de soporte que ya gestione la conversacion; el modelo traduce los mensajes entre el cliente y el agente sin asumir el rol de chatbot, ya que no esta ajustado para dialogo.
- Traduccion de documentacion legal o contractual con glosario: la posibilidad de imponer terminologia concreta reduce la variabilidad en terminos juridicos sensibles y facilita la revision posterior por parte de traductores especializados.
- Procesamiento por lotes en pipelines de datos: las variantes cuantizadas (FP8, W4A16, GGUF, MLX) permiten desplegar el modelo en servidores con distintas capacidades de GPU o incluso en equipos Apple Silicon, lo que facilita la traduccion masiva de corpus.

## Benchmarks y rendimiento

La model card presenta resultados comparativos frente a TranslateGemma y HY-MT2, pero los valores numericos concretos no estan incluidos en la informacion proporcionada: solo se describe la figura y las metricas empleadas. No se han publicado resultados numericos de benchmarks en la informacion disponible.

| Evaluacion | Metricas | Idiomas evaluados | Resultado numerico |
|---|---|---|---|
| Japones-ingles | Media de PFTB, SaaS y WMT24++ COMET-22 | ja-en | no disponible (solo figura) |
| Japones frente a 14 idiomas | Media de FLORES+ chrF++ en ambas direcciones | ja + ar, en, id, it, nl, ko, es, th, zh (simplificado y tradicional), de, fr, vi, ru | no disponible (solo figura) |
| Ingles frente a 14 idiomas | Media de FLORES+ chrF++ en ambas direcciones | en + ar, ja, id, it, nl, ko, es, th, zh (simplificado y tradicional), de, fr, vi, ru | no disponible (solo figura) |

El autor afirma que incluso el modelo de 2B supera a los LLM especializados en traduccion comparados en todas las metricas de la figura, pero no se aportan cifras en el texto disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 63,5 GB solo para pesos, mas memoria para el contexto y las activaciones; requiere GPUs de 80 GB (A100, H100) o configuraciones multi-GPU.
- Variante FP8: reduce los pesos a unos 32 GB, lo que permite desplegar en una sola A100 40 GB o H100 40 GB con margen limitado para contexto.
- Variante W4A16 / W4AFP8: alrededor de 16-20 GB de pesos, viable en RTX 4090 (24 GB) y GPUs profesionales de 24-48 GB.
- Variante NVFP4: pensada para GPUs Blackwell con soporte de FP4; tamano de pesos en torno a 16 GB.
- Variante GGUF: permite ejecucion en CPU y GPU con llama.cpp u Ollama; los tamanos dependen del nivel de cuantizacion elegido.
- Variante MLX-4bit: orientada a Apple Silicon; tamano de pesos en torno a 16 GB, adecuado para equipos con memoria unificada de 24 GB o superior.
- Despliegue: transformers con codigo personalizado `plamo3`, ademas de formatos GGUF (llama.cpp, Ollama) y MLX. No se confirma soporte de vLLM o TGI en la informacion disponible.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formatos |
|---|---|---|---|---|---|
| PLaMo 3 Translate 31B | 31,7B | 32.768 (entrada + salida) | 53 | PLaMo Community License | safetensors, FP8, W4A16, W4AFP8, NVFP4, GGUF, MLX |
| PLaMo 3 Translate 8B | no disponible | 32.768 (entrada + salida) | 53 | PLaMo Community License | safetensors, FP8, W4A16, W4AFP8, NVFP4, GGUF, MLX |
| TranslateGemma | no disponible | no disponible | no disponible | no disponible | no disponible |
| HY-MT2 | no disponible | no disponible | no disponible | no disponible | no disponible |

La model card menciona TranslateGemma y HY-MT2 como modelos de traduccion comparados en sus evaluaciones, pero no se aportan en la informacion disponible sus parametros, contexto, licencia ni resultados numericos, por lo que la comparacion cuantitativa no puede completarse.

## Limitaciones y advertencias

- Modelo dedicado exclusivamente a traduccion: no ha sido ajustado por instrucciones, por lo que no debe usarse como chatbot ni para tareas de razonamiento general.
- El texto de entrada se trata siempre como contenido a traducir, incluso si contiene instrucciones; no se deben esperar respuestas a ordenes embebidas.
- Limite de 32.768 tokens combinando entrada y salida: los textos mas largos deben dividirse, lo que puede afectar a la coherencia en documentos muy extensos.
- Riesgo de alucinacion y de omisiones en pasajes ambiguos o con terminologia muy especializada; se recomienda revision humana en contextos legales, medicos o regulatorios.
- Sesgos linguisticos y culturales no documentados en la informacion disponible; la calidad puede variar entre los 53 idiomas y no se garantiza uniformidad.
- La licencia PLaMo Community License permite uso personal, academico y no comercial sin registro, pero el uso comercial esta sujeto a condiciones adicionales que deben consultarse en el enlace de la licencia.
- El modelo requiere codigo personalizado (`plamo3`) en transformers, lo que puede complicar la integracion en algunos entornos y exige versiones compatibles de la libreria.
- No se dispone de datos publicos sobre latencia, throughput ni comportamiento en produccion a gran escala en la informacion proporcionada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/pfnet/plamo-3-translate-31b
- README en japones: https://huggingface.co/pfnet/plamo-3-translate-31b/blob/main/README_ja.md
- Blog tecnico de PFN: https://www.preferred.jp/en/blog/tech/plamo-3-translate-weight-release
- Licencia PLaMo Community License: https://plamo.preferredai.jp/info/plamo-community-license-en
- Variante 0.8B: https://huggingface.co/pfnet/plamo-3-translate-0.8b
- Variante 2B: https://huggingface.co/pfnet/plamo-3-translate-2b
- Variante 8B: https://huggingface.co/pfnet/plamo-3-translate-8b
- Variante 31B FP8: https://huggingface.co/pfnet/plamo-3-translate-31b-FP8
- Variante 31B W4A16: https://huggingface.co/pfnet/plamo-3-translate-31b-W4A16
- Variante 31B W4AFP8: https://huggingface.co/pfnet/plamo-3-translate-31b-W4AFP8
- Variante 31B NVFP4: https://huggingface.co/pfnet/plamo-3-translate-31b-NVFP4
- Variante 31B GGUF: https://huggingface.co/pfnet/plamo-3-translate-31b-GGUF
- Variante 31B MLX-4bit: https://huggingface.co/pfnet/plamo-3-translate-31b-MLX-4bit

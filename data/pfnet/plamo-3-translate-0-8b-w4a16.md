# pfnet/plamo-3-translate-0.8b-W4A16

## Resumen

PLaMo 3 Translate 0.8B W4A16 es la variante cuantizada a INT4 (pesos) con activaciones en BF16 del modelo de traduccion PLaMo 3 Translate 0.8B, desarrollado por Preferred Networks (PFN). Se construye sobre PLaMo 3 NICT, un modelo preentrenado fruto de la investigacion conjunta entre PFN y el National Institute of Information and Communications Technology (NICT) de Japon, y se afina posteriormente sobre decenas de miles de millones de tokens de datos orientados a traduccion.

El modelo es un LLM especializado exclusivamente en traduccion, con 890 millones de parametros y soporte para 53 idiomas, incluyendo espanol, japones, ingles, chino, arabe, hindi y la mayoria de lenguas europeas. Su rasgo diferencial es que acepta contexto circundante y glosarios, y permite elegir entre estilo llano y estilo cortes para la salida en japones. La longitud maxima durante el entrenamiento fue de 32.768 tokens sumando entrada y salida, lo que permite traducir pasajes largos en una sola pasada.

Esta version W4A16 emplea el formato compressed-tensors para cuantizacion de pesos a INT4 manteniendo activaciones en BF16, lo que reduce el peso del repositorio a aproximadamente 1 GB y facilita el despliegue en vLLM con menor huella de memoria. Es relevante ahora porque ofrece calidad de traduccion de referencia en un tamano muy contenido, apto para GPUs de consumo y despliegues de alto rendimiento por coste.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (PLaMo 3), especializado en traduccion |
| Parametros totales | 890.344.960 (0,89 B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32.768 tokens (entrada + salida combinadas durante entrenamiento) |
| Tipos de cuantizacion | INT4 en pesos (W4A16), activaciones BF16; variantes adicionales BF16, FP8, W4AFP8, NVFP4, GGUF y MLX-4bit en repositorios separados |
| Idiomas soportados | 53 idiomas (ar, az, be, bg, bn, ca, ceb, de, en, es, et, eu, fa, fr, gu, he, hi, hr, hu, hy, id, it, ja, jv, ka, kk, km, ko, lt, lv, ml, mr, ms, my, ne, nl, pa, pl, ru, si, sk, sl, sr, sw, ta, te, th, tl, ur, uz, vi, zh) |
| Licencia | PLaMo Community License (uso personal, educativo y no comercial gratuito; uso comercial sujeto a condiciones) |
| Formato de pesos | safetensors con compressed-tensors (W4A16) |

## Arquitectura y entrenamiento

La arquitectura es un transformer decoder-only de tipo PLaMo 3, la familia propia de PFN. El modelo base PLaMo 3 NICT se desarrollo mediante investigacion conjunta entre PFN y NICT, y sobre el se aplico un afinado adicional con decenas de miles de millones de tokens de datos centrados en traduccion. No se especifica en la informacion disponible la composicion exacta del dataset, el numero exacto de tokens de preentrenamiento ni si se emplearon tecnicas de RLHF o DPO; dado que el modelo no esta ajustado para instrucciones ni dialogo, es previsible que el entrenamiento se haya orientado a tareas de traduccion supervisada.

La innovacion principal reside en el diseno de la tarea: el modelo acepta contexto circundante y glosarios como parte de la entrada, y en japones permite seleccionar entre registro llano y cortes. Esta version W4A16 cuantiza los pesos a INT4 manteniendo activaciones BF16, y la model card indica que debe lanzarse en vLLM con `--dtype bfloat16` para reproducir la configuracion de evaluacion. No se documentan mecanismos de decodificacion especulativa ni atencion lineal.

## Capacidades

- Traduccion entre 53 idiomas, incluyendo espanol, japones, ingles, chino simplificado y tradicional, arabe, coreano, hindi, tailandes, vietnamita y la mayoria de lenguas europeas.
- Traduccion bidireccional entre japones y 14 idiomas, y entre ingles y 14 idiomas, evaluada en FLORES+.
- Aprovechamiento de contexto circundante para desambiguar y mantener coherencia terminologica.
- Soporte de glosarios para imponer terminologia concreta.
- Control de estilo en japones: registro llano o cortes.
- Traduccion de pasajes largos en una sola pasada, hasta 32.768 tokens sumando entrada y salida.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso.
- No esta ajustado para instrucciones ni dialogo: el texto de entrada se trata siempre como texto a traducir, incluso si contiene ordenes.
- No dispone de capacidades de vision, audio ni modo thinking.

## Casos de uso

- Traduccion de documentacion tecnica multilingue: el modelo puede procesar secciones completas de manuales y articulos manteniendo coherencia terminologica gracias al soporte de glosarios y contexto largo.
- Localizacion de productos y sitios web: con 53 idiomas y control de estilo en japones, es adecuado para generar versiones localizadas de contenido de marketing y UI respetando el registro.
- Traduccion de articulos academicos y cientificos: la ventana de 32.768 tokens permite traducir papers completos por secciones sin perder referencias internas.
- Atencion al cliente multilingue en backoffice: traduccion de tickets y correos entrantes a un idioma comun para su clasificacion por equipos de soporte, con bajo coste por inferencia al ser un modelo de 0,89 B.
- Subtitulado y transcripcion de reuniones: traduccion de segmentos de transcripciones con contexto circundante para resolver pronombres y terminos ambiguos.
- Traduccion juridica o administrativa asistida: uso de glosarios para imponer terminologia obligatoria en contratos y formularios, con revision humana posterior.
- Procesamiento por lotes en pipelines de datos: al caber en GPUs de consumo y desplegarse en vLLM, permite traducir grandes volumenes de texto a coste reducido.

## Benchmarks y rendimiento

La model card incluye una figura comparativa con TranslateGemma y HY-MT2, pero no proporciona los valores numericos en texto. Los benchmarks reportados son:

- Calidad japones-ingle como media de PFTB, SaaS y WMT24++ COMET-22.
- Traduccion entre japones y 14 idiomas, y entre ingles y 14 idiomas, como media de FLORES+ chrF++ en ambas direcciones.
- Idiomas evaluados en FLORES+: japones, ingles, arabe, indonesio, italiano, neerlandes, coreano, espanol, tailandes, chino simplificado y tradicional, aleman, frances, vietnamita y ruso.

La model card afirma que incluso el modelo de 2B supera a los LLM especializados en traduccion comparados en todas las metricas de la figura. No se publican los valores numericos concretos de COMET-22 ni chrF++ en la informacion disponible, por lo que no se presenta tabla de cifras.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1 GB para los pesos en INT4, mas overhead de activaciones BF16 y cache KV; en la practica, menos de 3-4 GB para contextos moderados.
- GPU recomendadas: cualquier GPU con soporte BF16, incluidas RTX 4090, RTX 3090, A100, H100 y L40S. Para maximizar throughput, A100/H100 con vLLM.
- Cabe holgadamente en GPUs de consumo: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4090, e incluso GPUs con 6-8 GB para contextos cortos.
- Opciones de despliegue: vLLM (recomendado, con `--dtype bfloat16`), transformers con compressed-tensors. Existen variantes GGUF para llama.cpp/Ollama y MLX-4bit para Apple Silicon en repositorios separados.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formatos |
|---|---|---|---|---|---|
| PLaMo 3 Translate 0.8B W4A16 | 0,89 B | 32.768 (entrada + salida) | 53 | PLaMo Community License | safetensors W4A16, BF16, FP8, GGUF, MLX |
| PLaMo 3 Translate 2B | 2 B (aprox.) | 32.768 (entrada + salida) | 53 | PLaMo Community License | safetensors, FP8, W4A16, GGUF, MLX |
| TranslateGemma | no disponible | no disponible | no disponible | no disponible | no disponible |
| HY-MT2 | no disponible | no disponible | no disponible | no disponible | no disponible |

La model card menciona TranslateGemma y HY-MT2 como modelos de traduccion comparados, pero no aporta sus especificaciones tecnicas ni sus resultados numericos en texto. La comparativa cuantitativa completa esta en la figura del blog tecnico referenciado.

## Limitaciones y advertencias

- El modelo esta dedicado exclusivamente a traduccion y no ha sido ajustado para instrucciones ni dialogo; no debe usarse como chatbot ni para tareas generales.
- El texto de entrada se trata siempre como texto a traducir, incluso si contiene instrucciones; no obedece ordenes.
- La longitud maxima de 32.768 tokens cubre entrada y salida combinadas; los textos mas largos deben dividirse.
- No se documentan sesgos especificos, pero al ser un modelo entrenado con datos multilingues es previsible que herede sesgos culturales y de genero de dichos datos.
- Riesgo de alucinacion en terminos especializados o idiomas de bajos recursos; se recomienda el uso de glosarios y revision humana en dominios criticos.
- La licencia PLaMo Community License permite uso personal, educativo y no comercial gratuito, pero el uso comercial esta sujeto a condiciones adicionales que deben consultarse antes de desplegar en produccion.
- No soporta tool calling, agentes ni razonamiento multi-paso, lo que limita su integracion en pipelines agenticos.
- Al ser una cuantizacion INT4, puede haber una ligera perdida de calidad frente a la version BF16; debe validarse en el dominio concreto de uso.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/pfnet/plamo-3-translate-0.8b-W4A16
- Modelo base BF16: https://huggingface.co/pfnet/plamo-3-translate-0.8b
- Variante FP8: https://huggingface.co/pfnet/plamo-3-translate-0.8b-FP8
- Variante W4AFP8: https://huggingface.co/pfnet/plamo-3-translate-0.8b-W4AFP8
- Variante NVFP4: https://huggingface.co/pfnet/plamo-3-translate-0.8b-NVFP4
- Variante GGUF: https://huggingface.co/pfnet/plamo-3-translate-0.8b-GGUF
- Variante MLX-4bit: https://huggingface.co/pfnet/plamo-3-translate-0.8b-MLX-4bit
- Modelo 2B: https://huggingface.co/pfnet/plamo-3-translate-2b
- Modelo 8B: https://huggingface.co/pfnet/plamo-3-translate-8b
- Modelo 31B: https://huggingface.co/pfnet/plamo-3-translate-31b
- Blog tecnico: https://www.preferred.jp/en/blog/tech/plamo-3-translate-weight-release
- Licencia PLaMo Community License: https://plamo.preferredai.jp/info/plamo-community-license-en

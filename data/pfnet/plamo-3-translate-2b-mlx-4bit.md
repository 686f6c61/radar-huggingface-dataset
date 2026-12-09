# pfnet/plamo-3-translate-2b-MLX-4bit

## Resumen

PLaMo 3 Translate 2B MLX-4bit es la variante cuantizada a 4 bits para MLX del modelo de traduccion PLaMo 3 Translate 2B, desarrollado por Preferred Networks (PFN). El modelo base se construye sobre PLaMo 3 NICT, un modelo preentrenado fruto de la investigacion conjunta entre PFN y el National Institute of Information and Communications Technology (NICT) de Japon, y se entrena adicionalmente con decenas de miles de millones de tokens de datos orientados a traduccion.

El modelo esta especializado exclusivamente en traduccion entre 53 idiomas y no ha sido ajustado para dialogo conversacional ni para seguir instrucciones: cualquier texto de entrada se trata como material a traducir. Admite contexto adicional y glosarios, y permite elegir entre estilo llano y estilo cortes para la salida en japones. La longitud maxima durante el entrenamiento fue de 32.768 tokens sumando entrada y salida.

Esta variante MLX-4bit reduce los pesos a 4 bits para su uso en el framework MLX de Apple, lo que la hace adecuada para inferencia en hardware Apple Silicon. El repositorio ocupa 2,4 GB y el modelo cuenta con 914.481.664 parametros reales segun los safetensors. Se distribuye bajo la licencia PLaMo Community License, con uso personal, academico y no comercial gratuito sin registro previo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only especializado en traduccion (arquitectura base no detallada en la informacion disponible) |
| Parametros totales | 914.481.664 (segun safetensors) |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | 32.768 tokens (entrada + salida combinadas durante el entrenamiento) |
| Tipos de cuantizacion | 4 bits (MLX-4bit); el modelo base ofrece BF16, FP8, W4A16, W4AFP8, NVFP4, GGUF y MLX-4bit |
| Idiomas soportados | 53 idiomas: ar, az, be, bg, bn, ca, ceb, de, en, es, et, eu, fa, fr, gu, he, hi, hr, hu, hy, id, it, ja, jv, ka, kk, km, ko, lt, lv, ml, mr, ms, my, ne, nl, pa, pl, ru, si, sk, sl, sr, sw, ta, te, th, tl, ur, uz, vi, zh |
| Licencia | PLaMo Community License (uso no comercial gratuito; uso comercial sujeto a condiciones) |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

El modelo base PLaMo 3 Translate 2B parte de PLaMo 3 NICT, un modelo preentrenado desarrollado conjuntamente por PFN y NICT, y se entrena posteriormente con decenas de miles de millones de tokens de datos centrados en traduccion. La model card no detalla la arquitectura interna (tipo de atencion, capas, dimensiones ocultas ni si emplea innovaciones como atencion lineal o decodificacion especulativa). La longitud maxima de entrenamiento fue de 32.768 tokens para entrada y salida combinadas, lo que permite traducir pasajes largos en una sola pasada siempre que el total no supere ese limite.

El modelo esta especializado en traduccion y no ha recibido ajuste por instrucciones ni RLHF orientado a dialogo. El texto de entrada se interpreta siempre como material a traducir, incluso si contiene instrucciones, por lo que no esta disenado para seguirlas ni para realizar tareas distintas de la traduccion. Esta variante MLX-4bit aplica cuantizacion de pesos a 4 bits para el framework MLX, manteniendo el comportamiento del modelo base con menor huella de memoria.

## Capacidades

- Traduccion entre 53 idiomas, incluyendo pares como japones-ingles, japones-coreano, ingles-chino, espanol-aleman, entre otros.
- Traduccion bidireccional (evaluada en ambas direcciones entre japones o ingles y otros 14 idiomas).
- Uso de contexto circundante para mejorar la coherencia de la traduccion.
- Soporte de glosarios para forzar terminologia concreta.
- Seleccion de estilo de salida en japones: llano o cortes.
- Traduccion de pasajes largos en una sola pasada dentro del limite de 32.768 tokens combinados.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso.
- No esta disenado para dialogo conversacional ni para seguir instrucciones.
- Capacidades multilingues limitadas a traduccion; no se documentan otras tareas.

## Casos de uso

- Traduccion de documentacion tecnica: el modelo puede traducir manuales y guias entre cualquiera de los 53 idiomas soportados, aprovechando el contexto adicional para mantener coherencia terminologica en documentos largos dentro del limite de 32.768 tokens.
- Localizacion de productos con glosario: al admitir glosarios, es adecuado para mantener nombres de marca, terminos legales o terminologia de producto consistentes en traducciones de marketing y contratos.
- Traduccion de articulos periodisticos y contenido editorial: la ventana de contexto permite procesar articulos completos en una sola pasada, reduciendo la perdida de coherencia entre parrafos.
- Traduccion japones-ingles de alta calidad: el modelo rinde especialmente en este par, segun la model card, lo que lo hace util para empresas japonesas que publican contenido en ingles.
- Traduccion en aplicaciones macOS/iOS: al estar en formato MLX-4bit, puede integrarse en apps nativas de Apple Silicon para traduccion local sin conexion.
- Procesamiento por lotes de subtitulos y transcripciones: la traduccion de fragmentos cortos con contexto circundante encaja con flujos de subtitulado donde se necesita consistencia entre lineas.
- Traduccion de correo y comunicaciones internas multilingues: el estilo cortes en japones resulta util para comunicaciones formales de empresa.

## Benchmarks y rendimiento

La model card incluye una figura comparativa (no tabulada con numeros en el texto disponible) que indica que PLaMo 3 Translate supera a los LLM especializados en traduccion comparados en todas las metricas, incluso en la variante de 2B. Las metricas empleadas son:

| Evaluacion | Metrica |
|---|---|
| Japones-ingles | Media de PFTB, SaaS y WMT24++ COMET-22 |
| Japones y 14 idiomas | Media de FLORES+ chrF++ en ambas direcciones |
| Ingles y 14 idiomas | Media de FLORES+ chrF++ en ambas direcciones |

Los 15 idiomas evaluados en FLORES+ son: japones, ingles, arabe, indonesio, italiano, neerlandes, coreano, espanol, tailandes, chino (simplificado y tradicional), aleman, frances, vietnamita y ruso. No se han publicado los valores numericos concretos de los benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 2,4 GB en 4 bits; en la practica se requiere algo mas de memoria para el estado de inferencia y el contexto (no cuantificado en la informacion disponible).
- Hardware objetivo: Apple Silicon (M1, M2, M3, M4 y posteriores), dado que el formato es MLX.
- No esta pensado para GPU NVIDIA o AMD; para esas plataformas existen variantes FP8, W4A16, W4AFP8, NVFP4 y GGUF del modelo base.
- Cabe en equipos consumer con Apple Silicon con memoria unificada de 8 GB o superior, aunque el contexto largo de 32.768 tokens incrementa el uso de memoria.
- Despliegue mediante la libreria MLX y mlx-lm.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| PLaMo 3 Translate 2B MLX-4bit | 914 M | 32.768 | 53 | PLaMo Community License | MLX 4-bit |
| PLaMo 3 Translate 2B (BF16) | ~2B (nominal) | 32.768 | 53 | PLaMo Community License | safetensors BF16 |
| PLaMo 3 Translate 0.8B MLX-4bit | 0,8B (nominal) | 32.768 | 53 | PLaMo Community License | MLX 4-bit |
| PLaMo 3 Translate 8B MLX-4bit | 8B (nominal) | 32.768 | 53 | PLaMo Community License | MLX 4-bit |

La model card menciona comparaciones con TranslateGemma y HY-MT2 en la figura de benchmarks, pero no se proporcionan sus especificaciones numericas en la informacion disponible.

## Limitaciones y advertencias

- El modelo esta especializado exclusivamente en traduccion; no sigue instrucciones ni mantiene dialogos, aunque el texto de entrada contenga ordenes.
- No dispone de ajuste por instrucciones ni de capacidades de agente, tool calling o razonamiento multi-paso.
- El limite de 32.768 tokens es la suma de entrada y salida; los textos mas largos deben dividirse.
- Riesgo de alucinacion y de traducciones inexactas en idiomas de bajos recursos o dominios muy especializados; no se documentan sesgos especificos.
- La licencia PLaMo Community License permite uso personal, academico y no comercial sin registro, pero el uso comercial esta sujeto a condiciones que deben consultarse en el enlace de la licencia.
- Esta variante MLX-4bit solo es utilizable en el ecosistema MLX (Apple Silicon); para otros entornos hay que recurrir a las variantes BF16, FP8, W4A16, W4AFP8, NVFP4 o GGUF.
- La cuantizacion a 4 bits puede introducir una ligera degradacion de calidad frente al modelo BF16, aunque no se cuantifica en la informacion disponible.
- No se detallan en la model card los sesgos conocidos del modelo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/pfnet/plamo-3-translate-2b-MLX-4bit
- Modelo base: https://huggingface.co/pfnet/plamo-3-translate-2b
- Blog tecnico de PFN: https://www.preferred.jp/en/blog/tech/plamo-3-translate-weight-release
- Licencia PLaMo Community: https://plamo.preferredai.jp/info/plamo-community-license-en
- README en japones: https://huggingface.co/pfnet/plamo-3-translate-2b-MLX-4bit/blob/main/README_ja.md
- Repositorio MLX: https://github.com/ml-explore/mlx
- Variante 0.8B MLX-4bit: https://huggingface.co/pfnet/plamo-3-translate-0.8b-MLX-4bit
- Variante 8B MLX-4bit: https://huggingface.co/pfnet/plamo-3-translate-8b-MLX-4bit
- Variante 31B MLX-4bit: https://huggingface.co/pfnet/plamo-3-translate-31b-MLX-4bit

# pfnet/plamo-3-translate-31b-FP8

## Resumen
PLaMo 3 Translate 31B FP8 es la variante cuantizada en FP8 (pesos y activaciones) del modelo de traduccion PLaMo 3 Translate 31B, desarrollado por Preferred Networks (PFN). Se construye sobre PLaMo 3 NICT, un modelo preentrenado fruto de la investigacion conjunta de PFN y el National Institute of Information and Communications Technology (NICT) de Japon, y se ha entrenado adicionalmente con decenas de miles de millones de tokens de datos orientados a traduccion.

El modelo resuelve traduccion de alta calidad entre 53 idiomas, con especial enfasis en japones-ingles y en combinaciones multilingues. A diferencia de un LLM generico, esta especializado exclusivamente en traduccion: no ha recibido instruction tuning para dialogo ni para otras tareas, y cualquier instruccion presente en la entrada se trata como texto a traducir. Admite contexto adicional, glosarios y seleccion de estilo llano o cortes para la salida en japones.

La version FP8 mantiene la misma interfaz de despliegue que la BF16 (mismo comando de lanzamiento en vLLM) y reduce el peso del repositorio a 32,3 GB para 31.757.456.384 parametros. Es relevante para equipos que necesitan traduccion multilingue de calidad cercana al estado del arte con menor huella de memoria y mayor throughput que la version BF16, dentro de los terminos de la PLaMo Community License.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia PLaMo 3, codigo custom `plamo3`) |
| Parametros totales | 31.757.456.384 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 32.768 tokens (entrada + salida combinadas durante entrenamiento) |
| Tipos de cuantizacion | FP8 (pesos y activaciones); la familia ofrece tambien BF16, W4A16, W4AFP8, NVFP4, GGUF y MLX-4bit en repositorios separados |
| Idiomas soportados | 53 idiomas (ar, az, be, bg, bn, ca, ceb, de, en, es, et, eu, fa, fr, gu, he, hi, hr, hu, hy, id, it, ja, jv, ka, kk, km, ko, lt, lv, ml, mr, ms, my, ne, nl, pa, pl, ru, si, sk, sl, sr, sw, ta, te, th, tl, ur, uz, vi, zh) |
| Licencia | PLaMo Community License (uso personal, educativo y no comercial gratuito; uso comercial sujeto a condiciones) |
| Formato de pesos | safetensors (FP8), libreria transformers con `custom_code`, compatible con vLLM |
| Tamano del repositorio | 32,3 GB |

## Arquitectura y entrenamiento
El modelo es un transformer decoder-only de 31B parametros de la familia PLaMo 3, con implementacion propia (`plamo3`, tag `custom_code`) que requiere cargar codigo remoto o usar una version de transformers/vLLM que la soporte. La model card no detalla el numero de capas, dimensiones ocultas ni el mecanismo de atencion, por lo que esos datos figuran como no disponibles.

El entrenamiento parte de PLaMo 3 NICT, un modelo preentrenado desarrollado conjuntamente por PFN y NICT, y se continua con decenas de miles de millones de tokens de datos centrados en traduccion. La longitud maxima durante el entrenamiento fue de 32.768 tokens sumando entrada y salida. No se documenta en la informacion disponible si hubo RLHF, DPO u otras fases de alineacion, ni la composicion exacta del dataset. La variante FP8 cuantiza pesos y activaciones a 8 bits manteniendo el mismo procedimiento de inferencia que la BF16.

## Capacidades
- Traduccion entre 53 idiomas, con calidad destacada en japones-ingles y en combinaciones multilingues.
- Traduccion bidireccional: cualquiera de los idiomas soportados puede ser origen o destino.
- Uso de contexto circundante para desambiguar terminos y mantener coherencia en pasajes largos.
- Soporte de glosarios para forzar terminologia concreta (nombres propios, terminos tecnicos, marcas).
- Seleccion de estilo de salida en japones: llano o cortes.
- Traduccion de pasajes largos en una sola pasada, siempre que entrada y salida sumen menos de 32.768 tokens.
- No soporta tool calling, function calling, agentes, vision, audio ni modo de razonamiento explicito; es un modelo dedicado exclusivamente a traduccion.
- No sigue instrucciones: el texto de entrada se interpreta siempre como material a traducir.

## Casos de uso
- Localizacion de documentacion tecnica: traducir manuales y guias con glosario propio para mantener terminologia consistente entre idiomas y versiones.
- Traduccion de sitios web y productos multilingues: procesar cadenas de interfaz y contenido de marketing entre los 53 idiomas soportados, con contexto de frase para evitar traducciones literales.
- Subtitulado y doblaje: traducir guiones y subtitulos manteniendo coherencia de personajes gracias al contexto adicional y al control de estilo en japones.
- Atencion al cliente multilingue: traducir tickets y conversaciones entre agentes y clientes en tiempo real, usando el contexto del hilo para resolver ambiguedades.
- Traduccion juridica y administrativa asistida: con glosarios especificos para terminologia legal o institucional, reduciendo variabilidad terminologica antes de la revision humana.
- Investigacion y analisis de corpus: traduccion masiva de articulos academicos o prensa entre japones, ingles y el resto de idiomas para pipelines de analisis.
- E-commerce internacional: traduccion de fichas de producto y resenas con terminologia de catalogo controlada mediante glosario.

## Benchmarks y rendimiento
La model card presenta resultados en forma de figura (no de tabla numerica), por lo que no se dispone de cifras exactas en el texto. Los conjuntos y metricas empleados son:

| Evaluacion | Conjuntos | Metrica |
|---|---|---|
| Japones-ingles | PFTB, SaaS, WMT24++ | COMET-22 (media) |
| Japones frente a 14 idiomas | FLORES+ | chrF++ (media bidireccional) |
| Ingles frente a 14 idiomas | FLORES+ | chrF++ (media bidireccional) |

Los 14 idiomas evaluados en FLORES+ son arabe, indonesio, italiano, neerlandes, coreano, espanol, tailandes, chino simplificado y tradicional, aleman, frances, vietnamita y ruso, ademas de japones e ingles. Segun la model card, incluso el modelo de 2B supera a los LLM especializados en traduccion comparados (TranslateGemma y HY-MT2) en todas las metricas de la figura. No se han publicado los valores numericos concretos en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia en FP8: en torno a 32 GB solo para pesos, mas overhead de activaciones y cache KV; con contexto de 32.768 tokens se recomienda reservar 40-48 GB.
- GPU recomendadas: H100 80 GB, H200, A100 80 GB, L40S 48 GB o RTX 6000 Ada 48 GB para contexto completo.
- GPU consumer: una RTX 4090 de 24 GB no cabe en FP8; seria necesario recurrir a las variantes W4A16, W4AFP8, GGUF o NVFP4 del mismo modelo para caber en 24 GB o menos.
- Despliegue: vLLM (soporte indicado en la model card, mismo comando que la version BF16), transformers con `custom_code`; las variantes GGUF permiten llama.cpp/Ollama y las MLX-4bit estan pensadas para Apple Silicon.
- Latencia y throughput: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formatos |
|---|---|---|---|---|---|
| PLaMo 3 Translate 31B FP8 | 31,8B | 32.768 (entrada + salida) | 53 | PLaMo Community License | safetensors FP8, vLLM |
| PLaMo 3 Translate 8B FP8 | 8B (aprox.) | 32.768 (entrada + salida) | 53 | PLaMo Community License | safetensors FP8, W4A16, GGUF, MLX |
| TranslateGemma | no disponible | no disponible | no disponible | no disponible | no disponible |
| HY-MT2 | no disponible | no disponible | no disponible | no disponible | no disponible |

La model card cita TranslateGemma y HY-MT2 como modelos especializados en traduccion comparados en sus evaluaciones, pero no aporta sus especificaciones tecnicas en la informacion disponible. Dentro de la propia familia, el 31B FP8 es la opcion de mayor calidad y mayor coste de memoria, mientras que el 8B, 2B y 0,8B cubren despliegues con menos VRAM.

## Limitaciones y advertencias
- Modelo dedicado exclusivamente a traduccion: no esta disenado para chat, razonamiento, codigo ni seguimiento de instrucciones; las instrucciones en la entrada se traducen como texto.
- Ventana efectiva de 32.768 tokens compartida entre entrada y salida: los documentos mas largos deben dividirse en fragmentos.
- Riesgo de alucinacion y de omisiones en pasajes muy largos o con terminologia muy especializada; se recomienda revision humana en contextos criticos.
- Sesgos linguisticos y culturales heredados de los datos de entrenamiento, no documentados en detalle en la informacion disponible.
- Licencia PLaMo Community License: el uso personal, educativo y no comercial es gratuito sin registro; el uso comercial esta sujeto a condiciones que deben revisarse antes de produccion.
- Requiere codigo custom (`plamo3`): conviene fijar versiones de transformers y vLLM compatibles y validar la carga en el entorno de despliegue.
- La cuantizacion FP8 puede introducir pequenas perdidas de calidad frente a BF16; no se publican metricas comparativas entre ambas variantes en la informacion disponible.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/pfnet/plamo-3-translate-31b-FP8
- Modelo base BF16: https://huggingface.co/pfnet/plamo-3-translate-31b
- Variante 8B: https://huggingface.co/pfnet/plamo-3-translate-8b
- Variante 2B: https://huggingface.co/pfnet/plamo-3-translate-2b
- Variante 0.8B: https://huggingface.co/pfnet/plamo-3-translate-0.8b
- Variantes GGUF 31B: https://huggingface.co/pfnet/plamo-3-translate-31b-GGUF
- Variante W4A16 31B: https://huggingface.co/pfnet/plamo-3-translate-31b-W4A16
- Variante NVFP4 31B: https://huggingface.co/pfnet/plamo-3-translate-31b-NVFP4
- Blog tecnico de PFN: https://www.preferred.jp/en/blog/tech/plamo-3-translate-weight-release
- Licencia PLaMo Community License: https://plamo.preferredai.jp/info/plamo-community-license-en

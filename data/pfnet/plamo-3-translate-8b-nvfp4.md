# pfnet/plamo-3-translate-8b-NVFP4

## Resumen

PLaMo 3 Translate 8B NVFP4 es la variante cuantizada a NVFP4 (pesos y activaciones en coma flotante de 4 bits) del modelo de traduccion especializado PLaMo 3 Translate 8B, desarrollado por Preferred Networks (PFN). Se construye sobre PLaMo 3 NICT, un modelo preentrenado fruto de la investigacion conjunta entre PFN y el National Institute of Information and Communications Technology (NICT) de Japon, y se entreno adicionalmente con decenas de miles de millones de tokens de datos orientados a traduccion.

El modelo cubre traduccion entre 53 idiomas, admite contexto adicional y glosarios, y permite elegir entre estilo llano y cortes para la salida en japones. La longitud maxima durante el entrenamiento fue de 32.768 tokens sumando entrada y salida. No es un modelo de chat: no ha recibido ajuste por instrucciones y trata cualquier texto de entrada como material a traducir.

La relevancia de esta variante NVFP4 reside en que reduce el coste de memoria y acelera la inferencia en GPU con soporte de FP4 (arquitecturas NVIDIA Blackwell en adelante), manteniendo el mismo comando de lanzamiento en vLLM que la version BF16. El repositorio ocupa 6,1 GB y declara 5.184.696.576 parametros en safetensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (PLaMo 3), modelo de traduccion especializado; pesos y activaciones en NVFP4 |
| Parametros totales | 5.184.696.576 (segun safetensors) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32.768 tokens (entrada + salida combinadas durante entrenamiento) |
| Tipos de cuantizacion | NVFP4 (4 bits, pesos y activaciones); el modelo base ofrece BF16, FP8, W4A16, W4AFP8, GGUF y MLX-4bit en repositorios separados |
| Idiomas soportados | 53 idiomas: ar, az, be, bg, bn, ca, ceb, de, en, es, et, eu, fa, fr, gu, he, hi, hr, hu, hy, id, it, ja, jv, ka, kk, km, ko, lt, lv, ml, mr, ms, my, ne, nl, pa, pl, ru, si, sk, sl, sr, sw, ta, te, th, tl, ur, uz, vi, zh |
| Licencia | PLaMo Community License (uso no comercial gratuito sin registro; condiciones comerciales aparte) |
| Formato de pesos | safetensors (compressed-tensors, NVFP4), integracion con vLLM |

## Arquitectura y entrenamiento

El modelo parte de PLaMo 3 NICT, un modelo preentrenado desarrollado conjuntamente por PFN y NICT, y se especializa mediante un entrenamiento adicional sobre decenas de miles de millones de tokens de datos centrados en traduccion. La variante NVFP4 cuantiza pesos y activaciones a 4 bits en formato NVFP4 mediante la libreria compressed-tensors, pensada para aprovechar las unidades de computo FP4 de las GPU NVIDIA Blackwell. En GPU anteriores a Blackwell, la model card indica que puede reproducirse la misma ruta de activacion FP4 que en la evaluacion anadiendo `--linear-backend=emulation --enforce-eager` al lanzamiento en vLLM.

La longitud maxima de entrenamiento fue de 32.768 tokens considerando entrada y salida en conjunto, lo que permite traducir pasajes largos en una sola pasada siempre que la suma de ambos lados no supere ese limite. El modelo admite contexto circundante y glosarios como senales adicionales, y ofrece control de estilo (llano o cortes) para la salida en japones. No se detalla en la informacion disponible la composicion exacta del dataset, el uso de RLHF/DPO ni innovaciones de decodificacion especulativa.

## Capacidades

- Traduccion entre 53 idiomas, incluyendo pares con japones, ingles, chino (simplificado y tradicional), coreano, arabe, espanol, aleman, frances, vietnamita, ruso, tailandes, indonesio, italiano y neerlandes, entre otros.
- Traduccion bidireccional y multilingue en una sola pasada, con soporte de pasajes largos hasta el limite combinado de 32.768 tokens.
- Uso de contexto circundante para desambiguar terminos y mantener coherencia en documentos extensos.
- Soporte de glosarios para forzar terminologia concreta (nombres propios, terminos tecnicos, marcas).
- Control de estilo de salida en japones: llano o cortes.
- Capacidad de traduccion de texto que contiene instrucciones, tratandolas como contenido a traducir y no como ordenes a ejecutar.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso; no esta ajustado para dialogo conversacional.

## Casos de uso

- Traduccion de documentacion tecnica multilingue: el modelo puede procesar secciones completas dentro del limite de 32.768 tokens y aplicar glosarios para mantener terminologia consistente entre versiones de idioma.
- Localizacion de sitios web y aplicaciones: traduccion de cadenas y parrafos entre los 53 idiomas soportados, con control de estilo en japones para adaptar el tono al publico objetivo.
- Traduccion de articulos y prensa con contexto: el uso de contexto circundante permite resolver ambiguedades en titulares y referencias anafoicas que un traductor por frases no captaria.
- Procesamiento por lotes de corpus: al ser un modelo de 8B cuantizado a 4 bits, puede desplegarse en vLLM para traducir grandes volumenes con coste de memoria reducido en GPU Blackwell.
- Traduccion juridica o administrativa asistida: el soporte de glosarios permite fijar terminologia especializada y reducir variabilidad en documentos sensibles, siempre con revision humana.
- Traduccion de subtitulos y transcripciones: el modelo maneja pares con japones y lenguas asiaticas y europeas, util para pipelines de localizacion de video.
- Traduccion interna para equipos distribuidos: despliegue en infraestructura propia para traducir comunicaciones entre los 53 idiomas sin depender de APIs externas, sujeto a los terminos de la licencia.

## Benchmarks y rendimiento

La model card presenta resultados graficos (imagenes) sin cifras numericas en el texto. Se indica que la calidad se evalua con COMET-22 sobre PFTB, SaaS y WMT24++ para japones-ingles, y con FLORES+ chrF++ para japones y ingles frente a otros 14 idiomas, en ambas direcciones. Se afirma que incluso el modelo de 2B supera a los LLM especializados en traduccion comparados (TranslateGemma y HY-MT2) en todas las metricas de la figura, pero no se proporcionan los valores numericos en la informacion disponible.

| Benchmark | Resultado | Notas |
|---|---|---|
| PFTB / SaaS / WMT24++ COMET-22 (ja-en) | no disponible (solo figura) | Promedio de las tres metricas |
| FLORES+ chrF++ (ja y en frente a 14 idiomas) | no disponible (solo figura) | Evaluacion bidireccional |
| Comparativa con TranslateGemma y HY-MT2 | no disponible (solo figura) | El 2B supera a los comparados segun la model card |

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 6,1 GB en NVFP4; en la practica se recomienda reservar al menos 8-10 GB de VRAM para pesos y estados de ejecucion con contexto moderado, y mas para contextos cercanos a 32.768 tokens.
- GPU recomendadas: NVIDIA Blackwell (B200, GB200, RTX 50xx) para aprovechar la ruta nativa FP4; en GPU anteriores puede usarse el modo de emulacion (`--linear-backend=emulation --enforce-eager`) con penalizacion de rendimiento.
- Cabe en GPU de consumo con soporte FP4; en GPU sin soporte nativo de FP4 el rendimiento sera inferior y conviene valorar las variantes GGUF o W4A16 del modelo base.
- Opciones de despliegue: vLLM (soporte declarado en tags y en la model card), transformers con `custom_code`; para CPU o Apple Silicon existen variantes GGUF y MLX-4bit del modelo base en repositorios separados.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formatos | Notas |
|---|---|---|---|---|---|
| PLaMo 3 Translate 8B NVFP4 | 5.184.696.576 | 32.768 (entrada + salida) | PLaMo Community License | safetensors NVFP4, vLLM | Especializado en traduccion, 53 idiomas |
| PLaMo 3 Translate 8B BF16 | 8B (nominal) | 32.768 (entrada + salida) | PLaMo Community License | safetensors BF16 | Misma calidad de referencia, mayor huella de memoria |
| TranslateGemma | no disponible | no disponible | no disponible | no disponible | Comparado en la model card; superado por el 2B de PLaMo 3 Translate segun el autor |
| HY-MT2 | no disponible | no disponible | no disponible | no disponible | Comparado en la model card; superado por el 2B de PLaMo 3 Translate segun el autor |

No se dispone de datos numericos de parametros, contexto ni licencia de TranslateGemma y HY-MT2 en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo no esta ajustado por instrucciones ni para dialogo: no debe usarse como chatbot ni para tareas distintas de la traduccion.
- El texto de entrada se trata siempre como contenido a traducir, incluso si contiene instrucciones; no se deben esperar comportamientos de seguimiento de ordenes.
- La longitud de 32.768 tokens es el maximo combinado de entrada y salida durante entrenamiento; pasajes mas largos deben dividirse.
- Riesgo de alucinacion y de traducciones infieles en dominios muy especializados o con terminologia fuera del glosario; se recomienda revision humana en contextos criticos.
- Sesgos: no se documentan sesgos especificos en la informacion disponible; al entrenarse con corpus multilingues puede reflejar sesgos culturales y de genero presentes en los datos.
- Licencia PLaMo Community License: uso personal, educativo y no comercial gratuito sin registro; el uso comercial esta sujeto a condiciones adicionales que deben consultarse en el enlace de la licencia.
- La ruta nativa FP4 requiere GPU NVIDIA Blackwell; en hardware anterior el modo de emulacion puede degradar el rendimiento.
- No se documentan resultados numericos de benchmarks en el texto de la model card, solo figuras.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/pfnet/plamo-3-translate-8b-NVFP4
- Modelo base BF16: https://huggingface.co/pfnet/plamo-3-translate-8b
- Variante FP8: https://huggingface.co/pfnet/plamo-3-translate-8b-FP8
- Variante W4A16: https://huggingface.co/pfnet/plamo-3-translate-8b-W4A16
- Variante W4AFP8: https://huggingface.co/pfnet/plamo-3-translate-8b-W4AFP8
- Variante GGUF: https://huggingface.co/pfnet/plamo-3-translate-8b-GGUF
- Variante MLX-4bit: https://huggingface.co/pfnet/plamo-3-translate-8b-MLX-4bit
- Modelo 31B (BF16): https://huggingface.co/pfnet/plamo-3-translate-31b
- Blog tecnico de PFN: https://www.preferred.jp/en/blog/tech/plamo-3-translate-weight-release
- Licencia PLaMo Community License: https://plamo.preferredai.jp/info/plamo-community-license-en
- README en japones: https://huggingface.co/pfnet/plamo-3-translate-8b-NVFP4/blob/main/README_ja.md

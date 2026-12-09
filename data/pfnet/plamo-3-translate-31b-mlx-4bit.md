# pfnet/plamo-3-translate-31b-MLX-4bit

## Resumen

PLaMo 3 Translate 31B MLX-4bit es la variante cuantizada a 4 bits para MLX del modelo de traducción especializado PLaMo 3 Translate 31B, desarrollado por Preferred Networks (PFN). El modelo base se construye sobre PLaMo 3 NICT, un modelo preentrenado fruto de la investigación conjunta entre PFN y el National Institute of Information and Communications Technology (NICT) de Japón, y se ha entrenado adicionalmente con decenas de miles de millones de tokens de datos orientados a traducción.

El modelo cubre traducción entre 53 idiomas, admite contexto circundante y glosarios, y permite elegir entre estilo llano y estilo cortés para la salida en japonés. La longitud máxima durante el entrenamiento fue de 32.768 tokens sumando entrada y salida, lo que permite traducir pasajes largos en una sola pasada siempre que el conjunto quede dentro de ese límite.

Esta variante MLX-4bit está pensada para ejecución en hardware Apple Silicon mediante la librería MLX y mlx-lm. Es importante subrayar que el modelo está dedicado exclusivamente a traducción: no ha recibido ajuste de instrucciones para diálogo ni para otras tareas, y cualquier texto de entrada se trata como material a traducir, incluso si contiene instrucciones. La licencia es la PLaMo Community License, con uso personal, académico y no comercial gratuito sin registro previo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (detalles no disponibles en la informacion proporcionada) |
| Parametros totales | 5.427.713.024 (dato real de safetensors); la nomenclatura comercial indica 31B, discrepancia no aclarada en la model card |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 32.768 tokens (maximo de entrenamiento, entrada y salida combinadas) |
| Tipos de cuantizacion | 4 bits (MLX); el modelo base ofrece BF16, FP8, W4A16, W4AFP8, NVFP4, GGUF y MLX-4bit |
| Idiomas soportados | 53 idiomas (ar, az, be, bg, bn, ca, ceb, de, en, es, et, eu, fa, fr, gu, he, hi, hr, hu, hy, id, it, ja, jv, ka, kk, km, ko, lt, lv, ml, mr, ms, my, ne, nl, pa, pl, ru, si, sk, sl, sr, sw, ta, te, th, tl, ur, uz, vi, zh) |
| Licencia | plamo-community-license |
| Formato de pesos | safetensors (MLX), libreria mlx |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna del transformer (numero de capas, dimensiones, mecanismo de atencion ni innovaciones como decodificacion especulativa o atencion lineal). Lo que si se documenta es el proceso de entrenamiento: el modelo parte de PLaMo 3 NICT, un preentrenado desarrollado conjuntamente por PFN y NICT, y se entrena posteriormente con decenas de miles de millones de tokens de datos centrados en traducción. No se especifica en la informacion disponible si hubo RLHF, DPO u otras etapas de alineacion.

El modelo incorpora dos capacidades de control destacables en el prompt: la posibilidad de aportar contexto circundante y un glosario terminologico para condicionar la traduccion, y la seleccion entre estilo llano y estilo cortes para la salida en japones. El limite de 32.768 tokens durante el entrenamiento obliga a fragmentar documentos cuya entrada y salida combinadas superen esa cifra.

## Capacidades

- Traduccion entre 53 idiomas, incluyendo combinaciones con japones, espanol, ingles, chino (simplificado y tradicional), arabe, coreano, tailandes, vietnamita, ruso, aleman, frances, italiano, neerlandes e indonesio, entre otros.
- Traduccion condicionada por contexto circundante, util para desambiguar terminos dentro de un documento.
- Traduccion con glosario terminologico, para mantener consistencia en terminologia tecnica o de marca.
- Control de estilo de salida en japones: llano o cortes.
- Procesamiento de pasajes largos en una sola pasada hasta el limite combinado de 32.768 tokens.
- No soporta tool calling ni function calling segun la informacion disponible.
- No esta disenado para agentes ni razonamiento multi-paso; es un modelo dedicado a traduccion.
- No ha recibido ajuste de instrucciones: no sigue ordenes contenidas en el texto de entrada, que trata siempre como material a traducir.
- No se documentan capacidades de vision ni audio.

## Casos de uso

- Traduccion de documentacion tecnica con glosario: el modelo acepta un glosario terminologico que fuerza la traduccion consistente de terminos de producto, APIs o componentes, lo que resulta adecuado para manuales y referencias de software.
- Localizacion de articulos y blogs multilingues: con contexto circundante se pueden traducir secciones completas manteniendo coherencia de referencias y pronombres a lo largo del texto.
- Traduccion de correspondencia comercial hacia japones: la opcion de estilo cortes permite generar salidas adecuadas para comunicaciones formales con clientes o socios japoneses.
- Procesamiento por lotes de corpus paralelos: al cubrir 53 idiomas y ejecutarse en MLX sobre Apple Silicon, es viable montar pipelines locales de traduccion masiva sin depender de servicios en la nube.
- Traduccion de subtitulos y contenido audiovisual: la ventana de 32.768 tokens combinada permite traducir guiones o transcripciones largas por bloques, manteniendo el contexto entre segmentos.
- Herramientas de traduccion asisitida en el escritorio: integrable en aplicaciones macOS nativas mediante mlx-lm para traduccion bajo demanda sin conexion, aprovechando la cuantizacion a 4 bits para reducir requisitos de memoria.
- Traduccion de documentacion legal o regulatoria entre espanol e ingles con contexto: el soporte de contexto circundante ayuda a resolver ambiguedades en textos densos, aunque requiere revision humana por el riesgo de alucinacion.

## Benchmarks y rendimiento

La model card presenta resultados en forma de figura (benchmark_en.png) sin tablas numericas en el texto. Se indica que el modelo entrega calidad de nivel mundial tanto en japones-ingles como en traduccion multilingue, y que incluso el modelo de 2B supera a los LLM especializados en traduccion comparados en todas las metricas de la figura. Las metricas empleadas son:

- Japones-ingles: media de PFTB, SaaS y WMT24++ COMET-22.
- Japones frente a 14 idiomas adicionales: media de FLORES+ chrF++ en ambas direcciones.
- Ingles frente a 14 idiomas adicionales: media de FLORES+ chrF++ en ambas direcciones.

Los 15 idiomas seleccionados para FLORES+ son japones, ingles, arabe, indonesio, italiano, neerlandes, coreano, espanol, tailandes, chino simplificado y tradicional, aleman, frances, vietnamita y ruso. Los valores numericos concretos no estan disponibles en el texto proporcionado; deben consultarse en la figura del repositorio o en el blog tecnico.

## Requisitos de hardware

- VRAM/memoria unificada estimada: el repositorio ocupa 18,7 GB en cuantizacion de 4 bits, por lo que se recomienda al menos 20-24 GB de memoria unificada disponible para inferencia comoda.
- Hardware objetivo: Apple Silicon con MLX; no esta pensado para GPU NVIDIA ni CUDA en este formato.
- Cabe en equipos Apple con 24 GB o mas de memoria unificada (por ejemplo, MacBook Pro con M2 Pro/M3 Pro/M4 Pro en adelante); en configuraciones de 16 GB el margen es muy ajustado.
- Despliegue: libreria mlx y mlx-lm; para otros entornos existen variantes GGUF (llama.cpp/Ollama), W4A16, W4AFP8 y NVFP4 del mismo modelo base.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formatos |
|---|---|---|---|---|---|
| PLaMo 3 Translate 31B MLX-4bit | 5.427.713.024 (segun safetensors) | 32.768 tokens (entrada + salida) | 53 | plamo-community-license | MLX safetensors |
| PLaMo 3 Translate 31B (BF16) | no disponible | 32.768 tokens | 53 | plamo-community-license | safetensors |
| PLaMo 3 Translate 8B MLX-4bit | no disponible | 32.768 tokens | 53 | plamo-community-license | MLX safetensors |
| TranslateGemma | no disponible | no disponible | no disponible | no disponible | no disponible |
| HY-MT2 | no disponible | no disponible | no disponible | no disponible | no disponible |

La model card menciona TranslateGemma y HY-MT2 como modelos especializados en traduccion frente a los que se compara en la figura de benchmarks, pero no aporta sus especificaciones en el texto. Los datos de parametros, contexto y licencia de esas alternativas no estan disponibles en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo dedicado exclusivamente a traduccion: no sigue instrucciones ni mantiene dialogos; el texto de entrada se traduce siempre, aunque contenga ordenes.
- Riesgo de alucinacion en traduccion de contenido ambiguo o muy especializado; se recomienda revision humana en dominios criticos.
- Limite de 32.768 tokens combinando entrada y salida: documentos mas largos deben fragmentarse, con posible perdida de contexto entre bloques.
- Discrepancia entre el nombre comercial (31B) y el recuento real de parametros en safetensors (5.427.713.024); conviene verificar el consumo real de memoria antes de desplegar.
- La licencia PLaMo Community License permite uso personal, academico y no comercial gratuito sin registro, pero el uso comercial esta sujeto a condiciones adicionales que deben consultarse en el enlace de licencia.
- Esta variante esta atada al ecosistema MLX y Apple Silicon; para otros entornos hay que usar las variantes GGUF, FP8, W4A16, W4AFP8 o NVFP4 del modelo base.
- No se documentan sesgos especificos; al ser un modelo entrenado con datos web multilingues, es previsible que herede sesgos de esos corpus, aunque no se cuantifican en la informacion disponible.
- No soporta tool calling ni modo de razonamiento; no debe emplearse como sustituto de un LLM de proposito general en pipelines de agentes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/pfnet/plamo-3-translate-31b-MLX-4bit
- Modelo base BF16: https://huggingface.co/pfnet/plamo-3-translate-31b
- Variante FP8: https://huggingface.co/pfnet/plamo-3-translate-31b-FP8
- Variante W4A16: https://huggingface.co/pfnet/plamo-3-translate-31b-W4A16
- Variante W4AFP8: https://huggingface.co/pfnet/plamo-3-translate-31b-W4AFP8
- Variante NVFP4: https://huggingface.co/pfnet/plamo-3-translate-31b-NVFP4
- Variante GGUF: https://huggingface.co/pfnet/plamo-3-translate-31b-GGUF
- Modelo 8B MLX-4bit: https://huggingface.co/pfnet/plamo-3-translate-8b-MLX-4bit
- Modelo 2B MLX-4bit: https://huggingface.co/pfnet/plamo-3-translate-2b-MLX-4bit
- Modelo 0.8B MLX-4bit: https://huggingface.co/pfnet/plamo-3-translate-0.8b-MLX-4bit
- Blog tecnico de PFN: https://www.preferred.jp/en/blog/tech/plamo-3-translate-weight-release
- Licencia PLaMo Community: https://plamo.preferredai.jp/info/plamo-community-license-en
- README en japones: https://huggingface.co/pfnet/plamo-3-translate-31b-MLX-4bit/blob/main/README_ja.md
- Repositorio MLX: https://github.com/ml-explore/mlx

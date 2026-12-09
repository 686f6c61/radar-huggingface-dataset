# pfnet/plamo-3-translate-0.8b-FP8

## Resumen

PLaMo 3 Translate 0.8B FP8 es la variante cuantizada a FP8 (pesos y activaciones) del modelo de traducción especializado PLaMo 3 Translate 0.8B, desarrollado por Preferred Networks (PFN). Se construye sobre PLaMo 3 NICT, un modelo preentrenado fruto de la investigación conjunta entre PFN y el National Institute of Information and Communications Technology (NICT) de Japón, y se ha entrenado adicionalmente con decenas de miles de millones de tokens de datos centrados en traducción.

El modelo cubre traducción entre 53 idiomas, admite contexto adicional y glosarios, y permite elegir entre estilo llano y cortés en las salidas en japonés. La longitud máxima durante el entrenamiento fue de 32.768 tokens sumando entrada y salida, lo que permite traducir pasajes largos en una sola pasada.

Esta versión FP8 mantiene el mismo comando de lanzamiento en vLLM que la variante BF16 y reduce el espacio en disco y memoria respecto a esta, lo que la hace adecuada para despliegues con requisitos ajustados de VRAM. Es importante señalar que el modelo está dedicado exclusivamente a traducción y no ha sido ajustado por instrucciones para diálogo u otras tareas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (PLaMo 3), pesos y activaciones en FP8 |
| Parametros totales | 890.344.960 |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | 32.768 tokens (entrada + salida combinadas durante el entrenamiento) |
| Tipos de cuantizacion | FP8 (esta variante); el modelo base ofrece BF16, W4A16, W4AFP8, NVFP4, GGUF y MLX-4bit en repositorios separados |
| Idiomas soportados | 53 idiomas (ar, az, be, bg, bn, ca, ceb, de, en, es, et, eu, fa, fr, gu, he, hi, hr, hu, hy, id, it, ja, jv, ka, kk, km, ko, lt, lv, ml, mr, ms, my, ne, nl, pa, pl, ru, si, sk, sl, sr, sw, ta, te, th, tl, ur, uz, vi, zh) |
| Licencia | PLaMo Community License |
| Formato de pesos | safetensors (FP8), con codigo personalizado (`custom_code`) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna mas alla de que se trata de un modelo de la familia PLaMo 3 con pesos y activaciones cuantizados a FP8. El modelo base, PLaMo 3 Translate 0.8B, deriva de PLaMo 3 NICT y fue entrenado adicionalmente con decenas de miles de millones de tokens de datos orientados a traduccion. La longitud maxima de entrenamiento fue de 32.768 tokens considerando entrada y salida conjuntamente.

La cuantizacion FP8 afecta tanto a pesos como a activaciones, y la model card indica que el comando de lanzamiento en vLLM es identico al de la version BF16, lo que simplifica la migracion entre ambas variantes. No se especifican en la informacion proporcionada detalles sobre la composicion exacta del dataset, el uso de RLHF o DPO, ni innovaciones tecnicas adicionales como decodificacion especulativa o attention lineal.

## Capacidades

- Traduccion entre 53 idiomas, incluyendo pares con japones, ingles, espanol, chino (simplificado y tradicional), arabe, coreano, tailandes, vietnamita, ruso, aleman, frances, italiano y neerlandes, entre otros.
- Traduccion de pasajes largos en una sola pasada gracias a la ventana de 32.768 tokens (entrada y salida combinadas).
- Uso de contexto circundante para mejorar la coherencia de la traduccion.
- Soporte de glosarios para forzar terminologia concreta.
- Eleccion entre estilo llano y estilo cortes en las salidas en japones.
- No dispone de tool calling ni function calling segun la informacion disponible.
- No esta disenado para agentes ni razonamiento multi-paso; el texto de entrada se trata siempre como texto a traducir.
- No ha sido ajustado por instrucciones para dialogo: no sigue instrucciones contenidas en la entrada.

## Casos de uso

- Traduccion de documentacion tecnica multilingue: el modelo puede procesar secciones completas de manuales dentro de la ventana de 32.768 tokens, manteniendo coherencia terminologica mediante glosarios.
- Localizacion de productos y sitios web: traduccion entre los 53 idiomas soportados con control de estilo en japones (llano o cortes) para adaptarse al tono de marca.
- Traduccion de articulos largos o informes: al admitir entradas y salidas conjuntas de hasta 32.768 tokens, permite traducir pasajes extensos sin fragmentar en exceso, reduciendo perdidas de contexto.
- Atencion al cliente multilingue: traduccion de mensajes y respuestas entre idiomas de soporte y clientes, usando contexto adicional para desambiguar terminos especificos del dominio.
- Traduccion juridica o administrativa asistida: el uso de glosarios permite fijar terminologia especializada y mantener consistencia en documentos con lenguaje repetitivo.
- Procesamiento por lotes en pipelines de datos: al ser un modelo de 0,8B en FP8, puede desplegarse en vLLM para traducir grandes volumenes de texto con requisitos de VRAM moderados.
- Subtitulado y traduccion de contenidos audiovisuales: traduccion de guiones o transcripciones con contexto circundante para resolver referencias y mantener el registro.

## Benchmarks y rendimiento

La model card incluye una figura comparativa de calidad de traduccion frente a TranslateGemma y HY-MT2, con metricas agregadas (PFTB, SaaS y WMT24++ COMET-22 para japones-ingles; FLORES+ chrF++ para pares con japones e ingles frente a 14 idiomas), pero no se proporcionan los valores numericos en el texto disponible. La model card afirma que incluso el modelo de 2B supera a los LLM especializados en traduccion comparados en todas las metricas de la figura.

No se han publicado resultados numericos de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un modelo de 890 millones de parametros en FP8, los pesos ocupan aproximadamente 0,9 GB; con overhead de activaciones y cache KV para contextos largos, se estima un uso de VRAM de pocos GB, aunque no se dispone de cifras oficiales.
- GPU recomendadas: no se especifican en la informacion disponible; por tamano, cabe en GPU de consumo como RTX 4090, RTX 3090 o inferiores con suficiente VRAM.
- Cabe en GPU de consumo: si, segun el tamano del modelo y el formato FP8, aunque la compatibilidad FP8 nativa depende de la GPU (arquitecturas Ada Lovelace y Hopper en adelante).
- Opciones de despliegue: vLLM (comando de lanzamiento identico al de la version BF16), transformers con `custom_code`. Existen variantes GGUF y MLX-4bit en repositorios separados para llama.cpp/Ollama y Apple Silicon, respectivamente.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formatos |
|---|---|---|---|---|---|
| PLaMo 3 Translate 0.8B FP8 | 890 M | 32.768 tokens (entrada + salida) | 53 | PLaMo Community License | safetensors FP8, mas variantes BF16/W4A16/W4AFP8/NVFP4/GGUF/MLX |
| PLaMo 3 Translate 2B | no disponible | 32.768 tokens (entrada + salida) | 53 | PLaMo Community License | BF16, FP8, W4A16, W4AFP8, NVFP4, GGUF, MLX-4bit |
| TranslateGemma | no disponible | no disponible | no disponible | no disponible | no disponible |
| HY-MT2 | no disponible | no disponible | no disponible | no disponible | no disponible |

La model card menciona comparaciones de calidad frente a TranslateGemma y HY-MT2, pero no se detallan sus especificaciones en la informacion disponible.

## Limitaciones y advertencias

- El modelo esta dedicado exclusivamente a traduccion y no ha sido ajustado por instrucciones: no debe usarse para chat, seguimiento de instrucciones ni otras tareas de generacion.
- El texto de entrada se trata siempre como texto a traducir, incluso si contiene instrucciones; no es adecuado para escenarios donde se espere que el modelo obedezca ordenes embebidas en el texto.
- La ventana de 32.768 tokens cubre entrada y salida combinadas; los textos mas largos deben dividirse.
- No se detallan sesgos conocidos en la informacion disponible.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; como todo modelo generativo, puede producir traducciones inexactas, especialmente en dominios muy especializados o idiomas de bajos recursos.
- La licencia PLaMo Community License permite uso personal y no comercial (incluido academico) sin registro previo, pero el uso comercial esta sujeto a condiciones adicionales que deben consultarse en el enlace de la licencia.
- La cuantizacion FP8 puede introducir perdidas de calidad respecto a BF16; no se proporcionan metricas comparativas entre variantes en la informacion disponible.
- La compatibilidad de FP8 en hardware depende de la GPU; en GPUs sin soporte nativo puede requerir conversion o degradacion a otros formatos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/pfnet/plamo-3-translate-0.8b-FP8
- Modelo base BF16: https://huggingface.co/pfnet/plamo-3-translate-0.8b
- Variante W4A16: https://huggingface.co/pfnet/plamo-3-translate-0.8b-W4A16
- Variante W4AFP8: https://huggingface.co/pfnet/plamo-3-translate-0.8b-W4AFP8
- Variante NVFP4: https://huggingface.co/pfnet/plamo-3-translate-0.8b-NVFP4
- Variante GGUF: https://huggingface.co/pfnet/plamo-3-translate-0.8b-GGUF
- Variante MLX-4bit: https://huggingface.co/pfnet/plamo-3-translate-0.8b-MLX-4bit
- Blog tecnico: https://www.preferred.jp/en/blog/tech/plamo-3-translate-weight-release
- Licencia PLaMo Community License: https://plamo.preferredai.jp/info/plamo-community-license-en
- README en japones: https://huggingface.co/pfnet/plamo-3-translate-0.8b-FP8/blob/main/README_ja.md

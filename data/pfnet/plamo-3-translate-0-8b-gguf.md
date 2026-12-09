# pfnet/plamo-3-translate-0.8b-GGUF

## Resumen

PLaMo 3 Translate 0.8B GGUF es la variante cuantizada en formato GGUF de PLaMo 3 Translate 0.8B, un modelo de lenguaje especializado en traduccion desarrollado por Preferred Networks (PFN). Se construye sobre PLaMo 3 NICT, un modelo preentrenado fruto de la investigacion conjunta entre PFN y el National Institute of Information and Communications Technology (NICT) de Japon, y se entrena adicionalmente con decenas de miles de millones de tokens de datos centrados en traduccion.

El modelo cubre traduccion entre 53 idiomas, admite contexto y glosarios adicionales, y permite elegir entre estilo llano y cortes en la salida en japones. La longitud maxima durante el entrenamiento fue de 32.768 tokens sumando entrada y salida. Esta version GGUF esta pensada para ejecutarse con llama.cpp, lo que facilita el despliegue en entornos locales y en hardware de consumo.

Es relevante porque ofrece calidad de traduccion de primer nivel en un tamano reducido (aproximadamente 890 millones de parametros), lo que permite ejecutarlo en GPUs de consumo y en CPU con cuantizaciones agresivas. Conviene subrayar que es un modelo dedicado exclusivamente a traduccion: no ha sido ajustado para dialogo ni para seguir instrucciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (decoder-only), modelo base PLaMo 3 NICT; detalles especificos no disponibles |
| Parametros totales | 890.344.960 |
| Parametros activos | no disponible (no es MoE segun la informacion) |
| Longitud de contexto | 32.768 tokens (entrada + salida combinadas durante entrenamiento) |
| Tipos de cuantizacion | GGUF cuantizado para llama.cpp; niveles concretos no disponibles |
| Idiomas soportados | 53 idiomas (ar, az, be, bg, bn, ca, ceb, de, en, es, et, eu, fa, fr, gu, he, hi, hr, hu, hy, id, it, ja, jv, ka, kk, km, ko, lt, lv, ml, mr, ms, my, ne, nl, pa, pl, ru, si, sk, sl, sr, sw, ta, te, th, tl, ur, uz, vi, zh) |
| Licencia | PLaMo Community License |
| Formato de pesos | GGUF (repo de 8,1 GB con multiples variantes) |

## Arquitectura y entrenamiento

El modelo se basa en PLaMo 3 NICT, un modelo preentrenado desarrollado conjuntamente por PFN y NICT. Sobre esa base, PFN realizo un entrenamiento adicional con decenas de miles de millones de tokens de datos orientados a traduccion. La model card no detalla la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO; esos datos no estan disponibles en la informacion proporcionada.

La arquitectura concreta (numero de capas, dimensiones, atencion, etc.) tampoco se especifica en la informacion disponible. Lo que si se documenta es la ventana de entrenamiento de 32.768 tokens combinando entrada y salida, y la capacidad de incorporar contexto circundante y glosarios en la traduccion. Esta version GGUF es una conversion y cuantizacion del modelo BF16 original para su uso con llama.cpp.

## Capacidades

- Traduccion entre 53 idiomas, incluyendo pares como japones-ingles, japones-espanol, ingles-chino, etc.
- Traduccion con contexto adicional: acepta texto circundante para desambiguar y mejorar la coherencia.
- Traduccion asistida por glosario: permite fijar terminologia concreta.
- Seleccion de estilo en japones: salida en estilo llano o cortes.
- Traduccion de pasajes largos en una sola pasada, siempre que entrada y salida sumen menos de 32.768 tokens.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No es un modelo conversacional: no sigue instrucciones ni mantiene dialogos.
- No dispone de vision ni audio.

## Casos de uso

- Traduccion de documentacion tecnica: el modelo puede traducir manuales y guias largas en una sola pasada gracias a su ventana de 32.768 tokens, manteniendo coherencia terminologica si se le pasa un glosario.
- Localizacion de productos multilingue: con 53 idiomas soportados, se puede usar como motor unico para generar versiones en arabe, coreano, tailandes, vietnamita, etc., reduciendo la necesidad de multiples proveedores.
- Traduccion de subtitulos y transcripciones: su bajo requisito de hardware permite ejecutarlo en local para procesar lotes de subtitulos sin enviar contenido sensible a la nube.
- Traduccion juridica o medica asistida por glosario: la capacidad de fijar terminologia concreta lo hace adecuado para dominios donde la consistencia terminologica es critica.
- Procesamiento por lotes en pipelines de datos: al ser un modelo pequeno y cuantizado, se puede desplegar en CPU o en GPUs modestas para traducir grandes volumenes de texto de forma economica.
- Traduccion en el borde (edge) o en dispositivos: la version GGUF permite ejecutarlo con llama.cpp en portatiles y estaciones de trabajo sin GPU dedicada, util para herramientas de traduccion offline.
- Traduccion de correos y comunicaciones internas: integrable en herramientas corporativas para traducir correspondencia entre equipos distribuidos, con la ventaja de que el texto no sale de la infraestructura propia.

## Benchmarks y rendimiento

La model card incluye una figura comparativa con TranslateGemma y HY-MT2, pero no proporciona los valores numericos en texto. Los benchmarks citados son:

- Calidad japones-ingles: media de PFTB, SaaS y WMT24++ COMET-22.
- Traduccion japones-14 idiomas y ingles-14 idiomas: media de FLORES+ chrF++ en ambas direcciones.

Los 14 idiomas evaluados en FLORES+ son: japones, ingles, arabe, indonesio, italiano, neerlandes, coreano, espanol, tailandes, chino simplificado y tradicional, aleman, frances, vietnamita y ruso.

No se han publicado los valores numericos de los benchmarks en la informacion disponible; solo se afirma que el modelo 2B supera a los LLM especializados en traduccion comparados en todas las metricas de la figura.

## Requisitos de hardware

- VRAM estimada: para un modelo de aproximadamente 890 millones de parametros, la inferencia en BF16 requiere en torno a 2 GB de pesos; en cuantizaciones de 4 bits, alrededor de 0,5-1 GB. El repo GGUF ocupa 8,1 GB porque incluye multiples variantes.
- GPU recomendadas: cualquier GPU con 4 GB o mas de VRAM puede ejecutar las cuantizaciones mas agresivas; una RTX 3060, RTX 4060 o superior ofrece margen holgado. Para mayor throughput, A100 o H100 no son necesarias dado el tamano.
- Cabe en GPU de consumo: si, practicamente en cualquier GPU moderna de consumo, e incluso en CPU.
- Opciones de despliegue: llama.cpp (formato nativo), Ollama, y otros runners compatibles con GGUF. vLLM y TGI no son el formato principal para esta variante, aunque podrian usarse con el modelo BF16 original.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| PLaMo 3 Translate 0.8B GGUF | 890 M | 32.768 | 53 | PLaMo Community License | GGUF |
| PLaMo 3 Translate 2B | no disponible | 32.768 | 53 | PLaMo Community License | BF16, FP8, W4A16, GGUF, MLX |
| TranslateGemma | no disponible | no disponible | no disponible | no disponible | no disponible |
| HY-MT2 | no disponible | no disponible | no disponible | no disponible | no disponible |

La model card menciona TranslateGemma y HY-MT2 como modelos de traduccion comparados, pero no aporta sus especificaciones tecnicas en la informacion disponible. Dentro de la propia familia PLaMo 3 Translate existen variantes de 0.8B, 2B, 8B y 31B, lo que permite escalar segun requisitos de calidad y hardware.

## Limitaciones y advertencias

- Modelo dedicado exclusivamente a traduccion: no ha sido ajustado para dialogo, instrucciones ni otras tareas. El texto de entrada se trata siempre como texto a traducir, aunque contenga instrucciones.
- No soporta tool calling, agentes ni razonamiento multi-paso.
- Riesgo de alucinacion inherente a los modelos de lenguaje; en traduccion puede manifestarse como omisiones, adiciones o terminologia inventada, especialmente en idiomas de bajos recursos.
- La ventana de 32.768 tokens cubre entrada y salida combinadas; textos mas largos deben dividirse.
- La licencia PLaMo Community License permite uso personal, no comercial y academico sin registro previo, pero el uso comercial esta sujeto a condiciones adicionales que deben consultarse.
- No se detallan sesgos conocidos en la informacion disponible.
- Al ser una cuantizacion GGUF, puede haber una ligera perdida de calidad respecto al modelo BF16 original.
- El repo incluye multiples variantes de cuantizacion; es necesario elegir la adecuada segun el hardware y el equilibrio calidad/velocidad deseado.

## Enlaces

- Repositorio Hugging Face (GGUF): https://huggingface.co/pfnet/plamo-3-translate-0.8b-GGUF
- Modelo base BF16: https://huggingface.co/pfnet/plamo-3-translate-0.8b
- Blog tecnico de PFN: https://www.preferred.jp/en/blog/tech/plamo-3-translate-weight-release
- Licencia PLaMo Community License: https://plamo.preferredai.jp/info/plamo-community-license-en
- llama.cpp: https://github.com/ggml-org/llama.cpp
- README en japones: README_ja.md (en el repositorio)
- Variantes FP8, W4A16, W4AFP8, NVFP4 y MLX-4bit: disponibles en los repositorios enlazados desde la model card (pfnet/plamo-3-translate-0.8b-FP8, -W4A16, -W4AFP8, -NVFP4, -MLX-4bit)

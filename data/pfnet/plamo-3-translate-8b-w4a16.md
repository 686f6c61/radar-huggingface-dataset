# pfnet/plamo-3-translate-8b-W4A16

## Resumen

PLaMo 3 Translate 8B W4A16 es la variante cuantizada a INT4 de PLaMo 3 Translate 8B, un modelo de lenguaje especializado en traduccion desarrollado por Preferred Networks (PFN). Se construye sobre PLaMo 3 NICT, un modelo preentrenado fruto de la investigacion conjunta entre PFN y el National Institute of Information and Communications Technology (NICT) de Japon, y se entrena adicionalmente con decenas de miles de millones de tokens de datos orientados a traduccion.

El modelo cubre traduccion entre 53 idiomas, con especial enfasis en japones-ingles y en combinaciones multilingues, e incorpora funcionalidades poco habituales en modelos de traduccion: uso de contexto circundante, glosarios terminologicos y eleccion entre estilo llano y cortes para la salida en japones. La longitud maxima durante el entrenamiento fue de 32.768 tokens sumando entrada y salida.

Esta version W4A16 aplica cuantizacion de pesos a INT4 manteniendo activaciones en BF16, mediante el formato compressed-tensors, lo que reduce el peso del repositorio a 5,7 GB y facilita el despliegue en vLLM. Es relevante para equipos que necesitan traduccion de alta calidad con requisitos de memoria ajustados, sin renunciar a la ventana de contexto larga del modelo original. Conviene senalar que el modelo esta dedicado exclusivamente a traduccion y no ha sido ajustado por instrucciones para dialogo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (PLaMo 3, con custom_code en transformers) |
| Parametros totales | 1.897.410.816 (segun safetensors del repo cuantizado) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32.768 tokens (entrada + salida combinadas durante entrenamiento) |
| Tipos de cuantizacion | W4A16 (pesos INT4, activaciones BF16); la familia ofrece tambien FP8, W4AFP8, NVFP4, GGUF y MLX-4bit |
| Idiomas soportados | 53 idiomas (ar, az, be, bg, bn, ca, ceb, de, en, es, et, eu, fa, fr, gu, he, hi, hr, hu, hy, id, it, ja, jv, ka, kk, km, ko, lt, lv, ml, mr, ms, my, ne, nl, pa, pl, ru, si, sk, sl, sr, sw, ta, te, th, tl, ur, uz, vi, zh) |
| Licencia | plamo-community-license (uso no comercial gratuito; uso comercial sujeto a condiciones) |
| Formato de pesos | safetensors con compressed-tensors (INT4), compatible con transformers y vLLM |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura transformer decoder-only bajo la familia PLaMo 3, con codigo personalizado registrado en la libreria transformers (etiqueta custom_code). Parte de PLaMo 3 NICT como modelo preentrenado y se somete a un entrenamiento adicional sobre decenas de miles de millones de tokens de datos centrados en traduccion. La longitud maxima manejada durante el entrenamiento fue de 32.768 tokens considerando entrada y salida de forma conjunta.

La innovacion principal no reside en la arquitectura sino en el diseno de la tarea: el modelo acepta contexto circundante y glosarios para desambiguar terminologia, y permite seleccionar registro llano o cortes en la salida japonesa. No se ha aplicado ajuste por instrucciones orientado a chat; el texto de entrada se interpreta siempre como material a traducir, incluso si contiene instrucciones. Esta version W4A16 cuantiza los pesos a INT4 mediante compressed-tensors y recomienda ejecutarse con `--dtype bfloat16` en vLLM para reproducir las condiciones de evaluacion del autor.

## Capacidades

- Traduccion entre 53 idiomas, con calidad destacada en japones-ingles y en combinaciones multilingues.
- Traduccion condicionada por contexto: aprovecha el texto circundante para resolver ambiguedades.
- Soporte de glosarios terminologicos para forzar terminologia concreta.
- Control de estilo en japones: registro llano o cortes.
- Procesamiento de pasajes largos en una sola pasada, hasta 32.768 tokens sumando entrada y salida.
- No soporta tool calling ni function calling.
- No esta disenado para agentes ni razonamiento multi-paso.
- No dispone de modo thinking, vision ni audio.
- No sigue instrucciones: el texto de entrada se trata como contenido a traducir.

## Casos de uso

- Localizacion de documentacion tecnica: el modelo traduce manuales y guias manteniendo coherencia terminologica gracias al soporte de glosarios, lo que reduce la revision posterior por parte de traductores.
- Traduccion de articulos largos o informes: su ventana de 32.768 tokens permite procesar secciones extensas en una sola pasada, preservando cohesion entre parrafos.
- Subtitulado y transcripcion multilingue: la cobertura de 53 idiomas y el uso de contexto circundante ayudan a desambiguar frases cortas tipicas de subtitulos.
- Atencion al cliente multilingue en modo traduccion: se puede integrar como capa de traduccion entre un agente y el usuario final, traduciendo mensajes en ambos sentidos sin necesidad de que el modelo gestione el dialogo.
- Traduccion de correos y comunicaciones internas en empresas: el registro configurable en japones permite adaptar el tono segun el destinatario.
- Publicacion editorial y prensa: traduccion de noticias y notas de prensa con glosarios de marca para garantizar consistencia en nombres propios y terminos corporativos.
- Investigacion linguistica y evaluacion de sistemas de traduccion: su licencia permite uso academico gratuito, lo que facilita su inclusion en estudios comparativos.

## Benchmarks y rendimiento

La model card referencia evaluaciones con PFTB, SaaS, WMT24++ (COMET-22) y FLORES+ (chrF++), comparando con TranslateGemma y HY-MT2, pero los resultados se presentan en una figura y no se incluyen cifras numericas en el texto disponible.

No se han publicado resultados de benchmarks numericos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio pesa 5,7 GB en INT4; con overhead de activaciones BF16 y cache KV se recomienda al menos 8-10 GB de VRAM para contextos moderados y 16-24 GB para aprovechar la ventana completa de 32.768 tokens.
- GPU recomendadas: A100, H100, L40S para produccion con vLLM; RTX 4090 y RTX 3090 para despliegues de una sola GPU.
- Cabe en GPU de consumo: si, en RTX 4090 (24 GB), RTX 4080 (16 GB) y RTX 3090 (24 GB); en GPUs de 8 GB puede requerir contextos reducidos.
- Opciones de despliegue: vLLM (soporte nativo via compressed-tensors, lanzar con `--dtype bfloat16`), transformers. Para otras alternativas existe la variante GGUF del mismo tamano.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formatos |
|---|---|---|---|---|---|
| PLaMo 3 Translate 8B W4A16 | 1.897.410.816 | 32.768 (entrada + salida) | 53 | plamo-community-license | safetensors INT4, vLLM |
| PLaMo 3 Translate 8B (BF16) | no disponible en la ficha | 32.768 | 53 | plamo-community-license | safetensors BF16 |
| PLaMo 3 Translate 2B W4A16 | no disponible en la ficha | 32.768 | 53 | plamo-community-license | safetensors INT4 |
| TranslateGemma | no disponible | no disponible | no disponible | no disponible | no disponible |
| HY-MT2 | no disponible | no disponible | no disponible | no disponible | no disponible |

Los modelos TranslateGemma y HY-MT2 se mencionan en la model card como referencias de comparacion, pero no se proporcionan sus especificaciones en la informacion disponible.

## Limitaciones y advertencias

- El modelo esta dedicado exclusivamente a traduccion: no sigue instrucciones ni mantiene dialogos; el texto de entrada se trata siempre como contenido a traducir.
- Riesgo de alucinacion y de inventar terminologia cuando el texto fuente es ambiguo o muy especializado y no se aporta glosario.
- La ventana de 32.768 tokens es la suma de entrada y salida: pasajes mas largos deben dividirse, lo que puede romper la coherencia entre fragmentos.
- La licencia plamo-community-license permite uso personal, academico y no comercial sin registro previo, pero el uso comercial esta sujeto a condiciones adicionales que deben revisarse antes de desplegar en produccion.
- La cuantizacion W4A16 puede introducir pequenas degradaciones de calidad frente a BF16; el autor recomienda ejecutar con activaciones BF16 en vLLM para reproducir sus evaluaciones.
- No se han publicado cifras numericas de benchmarks en la informacion disponible, lo que dificulta una comparacion cuantitativa rigurosa con alternativas.
- No dispone de soporte nativo para tool calling, agentes, vision ni audio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/pfnet/plamo-3-translate-8b-W4A16
- Modelo base BF16: https://huggingface.co/pfnet/plamo-3-translate-8b
- Variante FP8: https://huggingface.co/pfnet/plamo-3-translate-8b-FP8
- Variante W4AFP8: https://huggingface.co/pfnet/plamo-3-translate-8b-W4AFP8
- Variante NVFP4: https://huggingface.co/pfnet/plamo-3-translate-8b-NVFP4
- Variante GGUF: https://huggingface.co/pfnet/plamo-3-translate-8b-GGUF
- Variante MLX-4bit: https://huggingface.co/pfnet/plamo-3-translate-8b-MLX-4bit
- Blog tecnico de PFN: https://www.preferred.jp/en/blog/tech/plamo-3-translate-weight-release
- Licencia PLaMo Community (en ingles): https://plamo.preferredai.jp/info/plamo-community-license-en

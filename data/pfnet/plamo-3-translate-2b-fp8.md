# pfnet/plamo-3-translate-2b-FP8

## Resumen

PLaMo 3 Translate 2B FP8 es la variante cuantizada en FP8 de PLaMo 3 Translate 2B, un modelo de lenguaje especializado en traducción desarrollado por Preferred Networks (PFN). Se construye sobre PLaMo 3 NICT, un modelo preentrenado fruto de la investigación conjunta entre PFN y el National Institute of Information and Communications Technology (NICT) de Japón, y se ha entrenado adicionalmente con decenas de miles de millones de tokens de datos centrados en traducción. El resultado es un modelo de 2.878.595.584 parámetros que cubre traducción entre 53 idiomas.

La relevancia de esta ficha concreta reside en su formato de distribución: pesos y activaciones cuantizados a FP8, lo que reduce el espacio en disco y los requisitos de memoria frente a la versión BF16 manteniendo el mismo comando de lanzamiento en vLLM. El modelo está pensado exclusivamente para traducción, no para diálogo conversacional ni para seguir instrucciones, y admite contexto y glosarios como entradas auxiliares, además de permitir elegir entre estilo llano y cortés en las salidas en japonés.

La longitud máxima durante el entrenamiento fue de 32.768 tokens sumando entrada y salida, lo que permite traducir pasajes largos de una sola pasada siempre que se respete ese límite conjunto. La licencia es la PLaMo Community License, con uso personal, académico y no comercial gratuito sin registro previo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (detalles de capas y atención no disponibles en la informacion proporcionada) |
| Parametros totales | 2.878.595.584 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 32.768 tokens (entrada + salida combinadas durante el entrenamiento) |
| Tipos de cuantizacion | FP8 (pesos y activaciones); la familia ofrece tambien BF16, W4A16, W4AFP8, NVFP4, GGUF y MLX-4bit en repositorios separados |
| Idiomas soportados | 53 idiomas: ar, az, be, bg, bn, ca, ceb, de, en, es, et, eu, fa, fr, gu, he, hi, hr, hu, hy, id, it, ja, jv, ka, kk, km, ko, lt, lv, ml, mr, ms, my, ne, nl, pa, pl, ru, si, sk, sl, sr, sw, ta, te, th, tl, ur, uz, vi, zh |
| Licencia | PLaMo Community License (other) |
| Formato de pesos | safetensors (FP8), libreria transformers con custom_code, compatible con vLLM |
| Tamano del repositorio | 3,4 GB |
| Modelo base | pfnet/plamo-3-translate-2b (relacion: quantized) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de 2.878.595.584 parámetros, construido a partir de PLaMo 3 NICT, un modelo preentrenado desarrollado conjuntamente por PFN y NICT. Sobre esa base, PFN realizó un entrenamiento adicional con decenas de miles de millones de tokens de datos orientados específicamente a traducción, lo que convierte al modelo en un sistema especializado en lugar de un modelo generalista adaptado. La model card no detalla la composición exacta del dataset, el número preciso de tokens de entrenamiento ni si se aplicaron técnicas de RLHF o DPO; esa información no está disponible en la documentación proporcionada.

La innovación principal no reside en la arquitectura sino en el flujo de trabajo de traducción: el modelo acepta contexto circundante y glosarios como entradas, y en el caso del japonés permite seleccionar entre estilo llano y cortés. Esta variante FP8 cuantiza pesos y activaciones, manteniendo la misma interfaz de lanzamiento en vLLM que la versión BF16, lo que simplifica el despliegue en producción. El límite de 32.768 tokens se aplica a la suma de entrada y salida, por lo que los documentos más largos deben dividirse.

## Capacidades

- Traducción entre 53 idiomas, incluyendo combinaciones directas con japonés, inglés, español, chino, coreano, árabe, hindi y la mayoría de lenguas europeas.
- Traducción bidireccional y multilingüe en una sola pasada, sin necesidad de pivotar por el inglés.
- Uso de contexto circundante para desambiguar términos y mantener coherencia en documentos largos.
- Soporte de glosarios para forzar terminología concreta (nombres de producto, términos técnicos, jerga corporativa).
- Control de estilo en japonés: salida en registro llano o cortés.
- Procesamiento de pasajes largos de hasta 32.768 tokens combinando entrada y salida.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: no está instruido para ello.
- No es un modelo conversacional: el texto de entrada se trata siempre como material a traducir, incluso si contiene instrucciones.

## Casos de uso

- Localización de documentación técnica: el modelo traduce manuales y guías manteniendo coherencia terminológica gracias al soporte de glosarios, y su ventana de 32.768 tokens permite procesar secciones completas sin fragmentar el contexto.
- Traducción de atención al cliente multilingüe: con 53 idiomas cubiertos, se puede integrar en un pipeline que traduzca tickets y correos entrantes hacia el idioma del equipo de soporte y las respuestas de vuelta al idioma del cliente.
- Subtitulado y doblaje: la capacidad de usar contexto circundante ayuda a resolver referencias y elipsis típicas del habla, y el control de estilo en japonés permite adaptar el registro al tipo de contenido.
- Traducción jurídica y administrativa con glosario: la posibilidad de imponer terminología concreta reduce variaciones indeseadas en contratos, normativas y formularios oficiales.
- Internacionalización de productos software: traducción de cadenas de interfaz, textos de ayuda y avisos legales a decenas de idiomas desde un único modelo de 2B parámetros, con despliegue en vLLM y formato FP8 para reducir huella de memoria.
- Investigación en traducción automática: al ser un modelo pequeño y especializado con licencia gratuita para uso académico, sirve como referencia o baseline para experimentos de evaluación y ajuste fino.
- Traducción de contenido editorial y prensa: el contexto largo permite mantener tono y coherencia a lo largo de artículos completos, y el registro cortés en japonés encaja con publicaciones formales.

## Benchmarks y rendimiento

La model card incluye una figura comparativa con TranslateGemma y HY-MT2, pero no publica los valores numéricos en texto. Los ejes de evaluación son:

| Evaluación | Métrica | Descripción |
|---|---|---|
| Japonés–inglés | Media de PFTB, SaaS y WMT24++ COMET-22 | Calidad de traducción bidireccional ja-en |
| Japonés ↔ 14 idiomas | Media de FLORES+ chrF++ en ambas direcciones | Idiomas: en, ar, id, it, nl, ko, es, th, zh (simplificado y tradicional), de, fr, vi, ru |
| Inglés ↔ 14 idiomas | Media de FLORES+ chrF++ en ambas direcciones | Mismos 14 idiomas que el caso anterior |

Según la model card, el modelo de 2B supera a los LLM especializados en traducción comparados en todas las métricas de la figura. Los valores numéricos concretos no están disponibles en el texto proporcionado; deben consultarse en el blog técnico enlazado más abajo.

## Requisitos de hardware

- VRAM estimada para inferencia en FP8: aproximadamente 3 GB solo para pesos, más overhead de activaciones y caché KV; en la práctica, entre 4 y 6 GB para contextos moderados.
- GPU recomendadas: cualquier GPU con soporte FP8 nativo (H100, H200, L40S, RTX 4090 y arquitecturas Ada/Hopper en general) para aprovechar la cuantización; en GPUs sin FP8 nativo se puede ejecutar con conversión, pero se pierde parte de la ventaja.
- Cabe en GPU de consumo: sí, en RTX 4090, RTX 4080, RTX 3090 y tarjetas con 8 GB o más de VRAM para contextos cortos o moderados.
- Opciones de despliegue: vLLM (soporte oficial, mismo comando que la versión BF16), transformers con custom_code; para otras alternativas existen repositorios GGUF (llama.cpp, Ollama) y MLX-4bit (Apple Silicon) de la misma familia.
- Latencia y throughput: no disponibles en la información proporcionada. Al ser un modelo de 2B parámetros en FP8, se espera un throughput alto en GPUs modernas, pero no se han publicado cifras concretas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formatos |
|---|---|---|---|---|---|
| PLaMo 3 Translate 2B FP8 | 2,88B | 32.768 (entrada + salida) | 53 | PLaMo Community License | safetensors FP8, vLLM |
| PLaMo 3 Translate 2B BF16 | 2,88B | 32.768 (entrada + salida) | 53 | PLaMo Community License | safetensors BF16 |
| PLaMo 3 Translate 8B | no disponible | no disponible | 53 | PLaMo Community License | BF16, FP8, W4A16, W4AFP8, NVFP4, GGUF, MLX |
| TranslateGemma | no disponible | no disponible | no disponible | no disponible | no disponible |
| HY-MT2 | no disponible | no disponible | no disponible | no disponible | no disponible |

TranslateGemma y HY-MT2 aparecen como comparadores en la figura de benchmarks de la model card, pero no se detallan sus especificaciones en la información proporcionada. La familia PLaMo 3 Translate ofrece además tamaños de 0,8B y 31B, útiles para escalar según requisitos de calidad y presupuesto de cómputo.

## Limitaciones y advertencias

- El modelo está dedicado exclusivamente a traducción: no se ha ajustado por instrucciones para diálogo ni para otras tareas. Cualquier instrucción incluida en el texto de entrada se traducirá como contenido, no se obedecerá.
- Riesgo de alucinación inherente a los modelos generativos: en segmentos ambiguos, con jerga muy específica o idiomas de bajos recursos, puede producir traducciones plausibles pero incorrectas.
- El límite de 32.768 tokens aplica a la suma de entrada y salida; documentos largos deben dividirse, lo que puede romper la coherencia entre fragmentos si no se aporta contexto adicional.
- No hay información publicada sobre sesgos específicos por idioma, género o dominio; conviene auditar el comportamiento en el par de idiomas y el dominio concretos antes de usarlo en producción.
- Licencia PLaMo Community License: el uso personal, académico y no comercial es gratuito sin registro, pero el uso comercial está sujeto a condiciones que deben revisarse en el enlace oficial de la licencia.
- La variante FP8 puede introducir una degradación mínima de calidad frente a BF16; para dominios sensibles conviene validar con una muestra representativa o usar la versión BF16.
- La cuantización FP8 requiere hardware compatible para aprovechar el rendimiento; en GPUs antiguas el beneficio puede ser limitado.
- No se dispone de información sobre el proceso de alineación (RLHF/DPO) ni sobre la composición exacta de los datos de entrenamiento, lo que dificulta evaluar sesgos de origen.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/pfnet/plamo-3-translate-2b-FP8
- Modelo base BF16: https://huggingface.co/pfnet/plamo-3-translate-2b
- Blog técnico de PFN: https://www.preferred.jp/en/blog/tech/plamo-3-translate-weight-release
- Licencia PLaMo Community: https://plamo.preferredai.jp/info/plamo-community-license-en
- README en japonés: https://huggingface.co/pfnet/plamo-3-translate-2b-FP8/blob/main/README_ja.md
- Variante 0.8B FP8: https://huggingface.co/pfnet/plamo-3-translate-0.8b-FP8
- Variante 8B FP8: https://huggingface.co/pfnet/plamo-3-translate-8b-FP8
- Variante 31B FP8: https://huggingface.co/pfnet/plamo-3-translate-31b-FP8
- Variante GGUF 2B: https://huggingface.co/pfnet/plamo-3-translate-2b-GGUF
- Variante MLX-4bit 2B: https://huggingface.co/pfnet/plamo-3-translate-2b-MLX-4bit

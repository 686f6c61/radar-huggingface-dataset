# pfnet/plamo-3-translate-2b-W4AFP8

## Resumen

PLaMo 3 Translate 2B W4AFP8 es la variante cuantizada del modelo de traducción especializado PLaMo 3 Translate 2B, desarrollado por Preferred Networks (PFN). Se trata de un LLM de 2,88 mil millones de parámetros construido sobre PLaMo 3 NICT (modelo preentrenado fruto de la investigación conjunta entre PFN y el National Institute of Information and Communications Technology de Japón), que posteriormente fue afinado con decenas de miles de millones de tokens de datos centrados en traducción.

La particularidad de esta versión es su esquema de cuantización W4AFP8: pesos en INT4 y activaciones en FP8, gestionado mediante la librería compressed-tensors y con soporte nativo para vLLM. El resultado es un modelo que reduce de forma notable el peso en memoria respecto a la versión BF16 (repo de 2,3 GB) manteniendo, según el autor, un comportamiento equivalente en el comando de despliegue.

El modelo cubre 53 idiomas y admite contexto y glosarios en la entrada, además de permitir elegir entre estilo llano y estilo cortés en la salida en japonés. Su relevancia actual radica en que ofrece calidad de traducción de gama alta en un tamaño compacto y cuantizado, apto para despliegue en infraestructura modesta. Es importante subrayar que es un modelo dedicado exclusivamente a traducción, no afinado para diálogo ni para seguir instrucciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia PLaMo 3, código personalizado `plamo3`) |
| Parametros totales | 2.878.595.584 |
| Parametros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | 32.768 tokens (entrada + salida combinadas durante el entrenamiento) |
| Tipos de cuantizacion | W4AFP8 (pesos INT4, activaciones FP8); existen variantes BF16, FP8, W4A16, NVFP4, GGUF y MLX-4bit en repositorios separados |
| Idiomas soportados | 53 idiomas: ar, az, be, bg, bn, ca, ceb, de, en, es, et, eu, fa, fr, gu, he, hi, hr, hu, hy, id, it, ja, jv, ka, kk, km, ko, lt, lv, ml, mr, ms, my, ne, nl, pa, pl, ru, si, sk, sl, sr, sw, ta, te, th, tl, ur, uz, vi, zh |
| Licencia | PLaMo Community License (uso personal, académico y no comercial gratuito; uso comercial sujeto a condiciones) |
| Formato de pesos | safetensors con compressed-tensors (INT4/FP8) |

## Arquitectura y entrenamiento

La información disponible confirma que el modelo se basa en PLaMo 3 NICT, un modelo preentrenado desarrollado conjuntamente por PFN y NICT, y que posteriormente se entrenó con decenas de miles de millones de tokens de datos orientados a traducción. No se detalla en la model card la composición exacta del dataset ni si se emplearon técnicas de RLHF o DPO; esos datos no están disponibles en la información proporcionada.

La innovación técnica destacable de esta variante concreta es la cuantización W4AFP8: pesos en INT4 y activaciones en FP8, implementada con compressed-tensors y compatible con vLLM usando el mismo comando de lanzamiento que la versión BF16. El modelo maneja entrada y salida combinadas hasta 32.768 tokens, lo que permite traducir pasajes largos en una sola pasada siempre que la suma de entrada y salida no exceda ese límite. La arquitectura interna detallada (número de capas, dimensiones, tipo de atención) no está disponible en la información proporcionada.

## Capacidades

- Traducción multilingüe entre 53 idiomas, incluidos pares que no implican inglés o japonés.
- Traducción con contexto circundante: el modelo puede tener en cuenta texto previo o posterior para desambiguar.
- Traducción asistida por glosario: admite términos de referencia para forzar terminología concreta.
- Control de estilo en japonés: elección entre estilo llano y estilo cortés en la salida.
- Traducción de pasajes largos en una sola pasada dentro del límite de 32.768 tokens combinados.
- No soporta tool calling ni function calling (modelo dedicado a traducción).
- No soporta agentes ni razonamiento multi-paso.
- No es un modelo de chat: no está afinado para seguir instrucciones ni para diálogo.

## Casos de uso

- Traducción de documentación técnica: el modelo puede procesar secciones completas de manuales dentro de su ventana de 32.768 tokens combinados, manteniendo coherencia terminológica gracias al soporte de glosarios.
- Localización de productos con terminología controlada: el glosario permite fijar nombres de marca y términos técnicos para que la traducción sea consistente entre distintos lotes de contenido.
- Traducción de atención al cliente multilingüe: con 53 idiomas cubiertos, se puede desplegar como servicio de traducción de tickets y correos, usando el contexto para resolver referencias anafóricas entre mensajes.
- Traducción jurada o administrativa asistida: el control de estilo llano/cortés en japonés y el uso de glosarios lo hacen adecuado para borradores que luego revisa un traductor humano.
- Subtitulado y transcripción multilingüe: al manejar pasajes largos en una pasada, puede traducir bloques de subtítulos completos sin fragmentar el contexto.
- Servicio de traducción de bajo coste en producción: la cuantización W4AFP8 reduce el peso en memoria y permite desplegar en vLLM con GPUs modestas, manteniendo el mismo comando de lanzamiento que la versión BF16.
- Traducción de contenido web a gran escala: el tamaño compacto (2,3 GB de repo) y el soporte de vLLM permiten procesar volúmenes altos con latencia contenida.

## Benchmarks y rendimiento

La model card incluye una figura comparativa (no una tabla de cifras) que sitúa a PLaMo 3 Translate frente a TranslateGemma y HY-MT2. Según el autor, incluso el modelo de 2B supera a los LLM especializados en traducción comparados en todas las métricas de la figura. Las métricas empleadas son:

| Evaluación | Métrica | Idiomas |
|---|---|---|
| Japonés–inglés | Media de PFTB, SaaS y WMT24++ COMET-22 | ja, en |
| Japonés ↔ 14 idiomas | Media de FLORES+ chrF++ en ambas direcciones | ja + ar, id, it, nl, ko, es, th, zh (simplificado y tradicional), de, fr, vi, ru, en |
| Inglés ↔ 14 idiomas | Media de FLORES+ chrF++ en ambas direcciones | en + los mismos 14 idiomas |

No se han publicado cifras numéricas concretas de benchmarks en la información disponible; solo se indica la tendencia cualitativa de superioridad frente a los modelos comparados.

## Requisitos de hardware

- VRAM estimada para inferencia: el repo pesa 2,3 GB en W4AFP8, por lo que la inferencia cabe holgadamente en GPUs con 6-8 GB de VRAM, dejando margen para el contexto.
- GPU recomendadas: cualquier GPU con soporte para FP8 e INT4 en vLLM; para producción, A100, H100 o L40S son adecuadas. En consumer, RTX 4090 y RTX 3090 funcionan sin problema por capacidad.
- Cabe en GPU consumer: sí, en RTX 3060 (12 GB), RTX 4060 Ti (16 GB), RTX 4070, RTX 4080, RTX 4090, entre otras.
- Opciones de despliegue: vLLM (soporte nativo, mismo comando que la versión BF16), transformers con `trust_remote_code` (código personalizado `plamo3`), y variantes GGUF/MLX en repositorios separados para llama.cpp/Ollama y Apple Silicon respectivamente.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formatos | Notas |
|---|---|---|---|---|---|
| PLaMo 3 Translate 2B W4AFP8 | 2,88 B | 32.768 tokens (entrada+salida) | PLaMo Community License | safetensors INT4/FP8 | Traducción especializada, 53 idiomas |
| TranslateGemma | no disponible | no disponible | no disponible | no disponible | Comparado en la figura de benchmarks del autor |
| HY-MT2 | no disponible | no disponible | no disponible | no disponible | Comparado en la figura de benchmarks del autor |
| PLaMo 3 Translate 2B BF16 | 2,88 B | 32.768 tokens | PLaMo Community License | safetensors BF16 | Versión sin cuantizar del mismo modelo |

No se dispone de datos de parámetros, contexto ni licencia de TranslateGemma ni HY-MT2 en la información proporcionada; solo se sabe que aparecen como referencia en la comparativa del autor.

## Limitaciones y advertencias

- Modelo dedicado exclusivamente a traducción: no está afinado para chat, seguimiento de instrucciones ni otras tareas. El texto de entrada se trata siempre como texto a traducir, incluso si contiene instrucciones.
- Riesgo de alucinación en traducción: como todo LLM, puede introducir contenido no presente en el original, especialmente en idiomas de bajos recursos o con textos muy técnicos.
- Límite de contexto: entrada y salida combinadas no deben superar los 32.768 tokens; los textos más largos deben dividirse.
- Sesgos: no se detallan sesgos conocidos en la información disponible; cabe esperar los habituales de los datos de entrenamiento multilingües.
- Licencia: la PLaMo Community License permite uso personal, académico y no comercial sin registro previo, pero el uso comercial está sujeto a condiciones que deben revisarse antes de desplegar en producción.
- Cuantización: la variante W4AFP8 puede presentar pequeñas diferencias de calidad frente a BF16; el autor no publica métricas de degradación por cuantización en la información disponible.
- Requiere `trust_remote_code` en transformers por el código personalizado `plamo3`; conviene auditar el código antes de usarlo en entornos sensibles.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/pfnet/plamo-3-translate-2b-W4AFP8
- Modelo base (BF16): https://huggingface.co/pfnet/plamo-3-translate-2b
- Blog técnico de PFN: https://www.preferred.jp/en/blog/tech/plamo-3-translate-weight-release
- Licencia PLaMo Community (inglés): https://plamo.preferredai.jp/info/plamo-community-license-en
- README en japonés: README_ja.md (en el repositorio del modelo)
- Variantes del mismo tamaño: [FP8](https://huggingface.co/pfnet/plamo-3-translate-2b-FP8), [W4A16](https://huggingface.co/pfnet/plamo-3-translate-2b-W4A16), [NVFP4](https://huggingface.co/pfnet/plamo-3-translate-2b-NVFP4), [GGUF](https://huggingface.co/pfnet/plamo-3-translate-2b-GGUF), [MLX-4bit](https://huggingface.co/pfnet/plamo-3-translate-2b-MLX-4bit)
- Otros tamaños de la familia: [0.8B](https://huggingface.co/pfnet/plamo-3-translate-0.8b), [8B](https://huggingface.co/pfnet/plamo-3-translate-8b), [31B](https://huggingface.co/pfnet/plamo-3-translate-31b)

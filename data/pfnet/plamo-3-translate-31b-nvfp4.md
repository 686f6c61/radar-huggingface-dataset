# pfnet/plamo-3-translate-31b-NVFP4

## Resumen

PLaMo 3 Translate 31B NVFP4 es la variante cuantizada a NVFP4 (pesos y activaciones en FP4) del modelo de traducción especializado PLaMo 3 Translate 31B, desarrollado por Preferred Networks (PFN). Se construye sobre PLaMo 3 NICT, un modelo preentrenado fruto de la investigación conjunta entre PFN y el National Institute of Information and Communications Technology (NICT) de Japón, que posteriormente fue afinado con decenas de miles de millones de tokens de datos orientados a traducción.

El modelo cubre traducción entre 53 idiomas, admite contexto adicional y glosarios, y permite elegir entre estilo llano y cortés en las salidas en japonés. La longitud máxima durante el entrenamiento fue de 32.768 tokens sumando entrada y salida, lo que permite traducir pasajes largos en una sola pasada. No es un modelo de chat: no ha recibido ajuste por instrucciones y trata cualquier texto de entrada como material a traducir, incluidas posibles instrucciones embebidas.

Esta ficha corresponde a la distribución NVFP4, pensada para despliegue eficiente en vLLM sobre GPUs NVIDIA Blackwell y, mediante emulación, en generaciones anteriores. El repositorio ocupa 18,7 GB y declara 18.104.997.376 parámetros en safetensors, aunque la nomenclatura comercial del modelo sea "31B"; conviene tratar ese dato con cautela porque el conteo real del checkpoint cuantizado no coincide con la etiqueta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia PLaMo 3, código personalizado `plamo3`); detalles internos no disponibles |
| Parametros totales | 18.104.997.376 según safetensors del checkpoint NVFP4; la nomenclatura comercial indica "31B" (dato no coincidente, no aclarado en la información disponible) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 32.768 tokens de entrada y salida combinados como máximo durante entrenamiento |
| Tipos de cuantizacion | NVFP4 (pesos y activaciones en FP4, formato `compressed-tensors`); la familia ofrece además BF16, FP8, W4A16, W4AFP8, GGUF y MLX-4bit en repositorios separados |
| Idiomas soportados | 53 idiomas, entre ellos ar, az, be, bg, bn, ca, ceb, de, en, es, et, eu, fa, fr, gu, he, hi, hr, hu, hy, id, it, ja, jv, ka, kk, km, ko, lt, lv, ml, mr, ms, my, ne, nl, pa, pl, ru, si, sk, sl, sr, sw, ta, te, th, tl, ur, uz, vi, zh |
| Licencia | PLaMo Community License (uso personal, educativo y no comercial gratuito; condiciones comerciales aparte) |
| Formato de pesos | safetensors con `compressed-tensors` (NVFP4), biblioteca `transformers` con código personalizado, compatible con vLLM |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna más allá de que pertenece a la familia PLaMo 3 (transformers decoder-only con implementación personalizada en `transformers`) y de que deriva de PLaMo 3 NICT, un modelo preentrenado desarrollado conjuntamente por PFN y NICT. Sobre esa base, PFN realizó un ajuste adicional con decenas de miles de millones de tokens de datos centrados en traducción. No se especifican en la documentación el número total de tokens de preentrenamiento, la composición del corpus, ni si se aplicaron técnicas de RLHF o DPO; dado que el modelo no está orientado a diálogo, es razonable que no se haya aplicado ajuste por preferencias, pero este punto no se confirma.

La innovación principal del modelo es su especialización: en lugar de un LLM generalista, se trata de un traductor entrenado con contexto y glosarios, con control de estilo (llano o cortés) para japonés y una ventana de 32.768 tokens que cubre entrada y salida. La variante NVFP4 cuantiza pesos y activaciones a FP4 mediante `compressed-tensors`, lo que reduce el espacio en memoria y acelera la inferencia en hardware Blackwell; en GPUs anteriores a Blackwell puede reproducirse la misma ruta de activaciones FP4 con `--linear-backend=emulation --enforce-eager` en vLLM. No se documentan técnicas como decodificación especulativa o atención lineal.

## Capacidades

- Traducción entre 53 idiomas, incluidos pares con japonés, inglés, español, chino, árabe, coreano, tailandés, vietnamita y ruso, entre otros.
- Traducción condicionada por contexto circundante: permite pasar texto previo o posterior para desambiguar.
- Soporte de glosarios: se pueden imponer terminologías concretas en la salida.
- Control de estilo en japonés: elección entre registro llano y cortés.
- Traducción de pasajes largos en una sola pasada, hasta 32.768 tokens combinando entrada y salida.
- Capacidad multilingüe amplia, con evaluación publicada en FLORES+ para 15 idiomas en ambas direcciones respecto a japonés e inglés.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso; no es un modelo de chat ni ha sido ajustado por instrucciones.
- No dispone de modo thinking, visión ni audio según la información disponible.

## Casos de uso

- Traducción de documentación técnica y manuales: el modelo puede procesar secciones de hasta 32.768 tokens combinados, lo que permite traducir capítulos completos manteniendo coherencia terminológica si se le pasa un glosario.
- Localización de productos con terminología controlada: el soporte de glosarios permite fijar nombres de marca, términos legales o cadenas de interfaz y garantizar su consistencia en las 53 lenguas soportadas.
- Traducción jurídica o administrativa con contexto: al aceptar texto circundante, se puede alimentar el párrafo anterior y posterior para resolver ambigüedades en contratos o comunicaciones oficiales.
- Atención al cliente multilingüe en modo traducción: integrado en un pipeline que detecte el idioma y traduzca mensajes entrantes y salientes, con la salvedad de que no debe usarse como chatbot, sino como motor de traducción dentro de un sistema mayor.
- Generación de subtítulos y transcripciones traducidas: la ventana de 32.768 tokens permite traducir bloques extensos de diálogo manteniendo el contexto de la escena, útil en pipelines de vídeo.
- Publicación editorial multilingüe: traducción de artículos, notas de prensa o blogs a varios idiomas con control de estilo en japonés (llano o cortés) según el medio de destino.
- Investigación en traducción automática: el modelo sirve como referencia especializada para evaluar y comparar sistemas, con variantes de 0,8B, 2B, 8B y 31B y múltiples formatos de cuantización para experimentación.

## Benchmarks y rendimiento

La model card publica resultados comparativos frente a TranslateGemma y HY-MT2 en forma de figura, sin tablas numéricas en el texto disponible. Las métricas empleadas son:

| Evaluación | Métrica | Idiomas |
|---|---|---|
| Japonés–inglés | Media de PFTB, SaaS y WMT24++ COMET-22 | ja, en |
| Japonés frente a 14 idiomas | Media de FLORES+ chrF++ en ambas direcciones | ja + ar, id, it, nl, ko, es, th, zh (simplificado y tradicional), de, fr, vi, ru |
| Inglés frente a 14 idiomas | Media de FLORES+ chrF++ en ambas direcciones | en + los mismos 14 idiomas |

La model card afirma que incluso el modelo de 2B supera a los LLM especializados en traducción comparados en todas las métricas de la figura, pero no se proporcionan los valores numéricos en la información disponible. No se han publicado resultados de benchmarks con cifras concretas en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio NVFP4 ocupa 18,7 GB, por lo que se necesita al menos esa cantidad más overhead de activaciones y caché KV; con contexto largo, el consumo adicional puede ser significativo.
- GPU recomendadas: NVIDIA Blackwell (B200, GB200) para aprovechar la ruta nativa FP4; en GPUs anteriores puede ejecutarse con emulación FP4 mediante `--linear-backend=emulation --enforce-eager` en vLLM, con menor rendimiento.
- Cabe en GPUs de consumo de gama alta con 24 GB o más (por ejemplo, RTX 4090) en formato NVFP4, siempre que se use vLLM con la ruta de emulación; para contexto máximo conviene disponer de 32 GB o más.
- Opciones de despliegue: vLLM es el motor indicado por el autor, con el mismo comando de lanzamiento que la versión BF16. Para otros entornos existen variantes GGUF (llama.cpp, Ollama) y MLX-4bit (Apple Silicon) en repositorios separados.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Formatos |
|---|---|---|---|---|---|
| PLaMo 3 Translate 31B NVFP4 | 18,1B según safetensors (etiqueta comercial 31B) | 32.768 tokens (entrada + salida) | 53 | PLaMo Community License | NVFP4, más BF16/FP8/W4A16/W4AFP8/GGUF/MLX en otros repos |
| PLaMo 3 Translate 8B | 8B (etiqueta comercial) | 32.768 tokens (entrada + salida) | 53 | PLaMo Community License | BF16, FP8, W4A16, W4AFP8, NVFP4, GGUF, MLX-4bit |
| PLaMo 3 Translate 2B | 2B (etiqueta comercial) | 32.768 tokens (entrada + salida) | 53 | PLaMo Community License | BF16, FP8, W4A16, W4AFP8, NVFP4, GGUF, MLX-4bit |
| TranslateGemma | no disponible | no disponible | no disponible | no disponible | no disponible |
| HY-MT2 | no disponible | no disponible | no disponible | no disponible | no disponible |

La model card menciona TranslateGemma y HY-MT2 como comparadores en sus evaluaciones, pero no aporta sus especificaciones técnicas ni cifras numéricas de rendimiento en la información disponible.

## Limitaciones y advertencias

- El modelo está dedicado exclusivamente a traducción y no ha sido ajustado por instrucciones: no debe usarse como chatbot ni para tareas de razonamiento, código o agentes.
- Cualquier instrucción presente en el texto de entrada se trata como material a traducir; no se obedecerá. Esto puede ser un riesgo de seguridad si se espera un comportamiento de asistente.
- La ventana de 32.768 tokens cubre entrada y salida combinadas: es necesario dividir documentos más largos para no superar el límite.
- Riesgo de alucinación inherente a los modelos generativos, especialmente en idiomas de bajos recursos o con terminología muy especializada; el uso de glosarios mitiga parcialmente este problema.
- Sesgos conocidos: la información disponible no documenta sesgos específicos, pero al ser un modelo entrenado sobre corpus multilingüe puede reflejar sesgos culturales y de género presentes en los datos.
- Licencia PLaMo Community License: el uso personal, educativo y no comercial es gratuito sin registro previo; el uso comercial requiere consultar las condiciones en el enlace de licencia.
- La cuantización NVFP4 puede degradar ligeramente la calidad respecto a BF16; el autor no publica en la información disponible una comparación numérica de calidad entre formatos.
- La discrepancia entre la etiqueta "31B" y los 18,1B parámetros del checkpoint safetensors no se explica en la documentación; conviene verificar los requisitos reales de memoria antes de desplegar.
- Compatibilidad limitada: requiere `transformers` con código personalizado y vLLM; en GPUs anteriores a Blackwell el rendimiento puede ser inferior por la emulación FP4.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/pfnet/plamo-3-translate-31b-NVFP4
- Modelo base BF16: https://huggingface.co/pfnet/plamo-3-translate-31b
- Variante FP8: https://huggingface.co/pfnet/plamo-3-translate-31b-FP8
- Variante W4A16: https://huggingface.co/pfnet/plamo-3-translate-31b-W4A16
- README en japonés: https://huggingface.co/pfnet/plamo-3-translate-31b-NVFP4/blob/main/README_ja.md
- Blog técnico de PFN: https://www.preferred.jp/en/blog/tech/plamo-3-translate-weight-release
- Licencia PLaMo Community: https://plamo.preferredai.jp/info/plamo-community-license-en
- Modelos de la familia (0,8B, 2B, 8B, 31B en todos los formatos): https://huggingface.co/pfnet

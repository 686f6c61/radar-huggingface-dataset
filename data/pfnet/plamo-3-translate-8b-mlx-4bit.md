# pfnet/plamo-3-translate-8b-MLX-4bit

## Resumen

PLaMo 3 Translate 8B MLX-4bit es la variante cuantizada a 4 bits para MLX del modelo de traducción PLaMo 3 Translate 8B, desarrollado por Preferred Networks (PFN). El modelo base se construye sobre PLaMo 3 NICT, un modelo preentrenado fruto de la investigación conjunta entre PFN y el National Institute of Information and Communications Technology (NICT) de Japón, y se ha entrenado adicionalmente con decenas de miles de millones de tokens de datos orientados a traducción. Esta versión concreta está pensada para ejecutarse de forma eficiente en hardware Apple Silicon mediante el framework MLX.

El modelo es un traductor especializado que cubre 53 idiomas, con un foco especial en la calidad de traducción japonés-inglés y en combinaciones multilingües. Admite contexto circundante y glosarios como entradas adicionales, y permite elegir entre estilo llano y estilo cortés para la salida en japonés. La longitud máxima durante el entrenamiento fue de 32.768 tokens combinando entrada y salida.

Es relevante ahora porque ofrece calidad de traducción de referencia en su categoría con un tamaño manejable (8B) y una distribución cuantizada que reduce el peso del repositorio a 6,1 GB, lo que facilita su despliegue local en equipos de desarrollo. Conviene subrayar que no es un modelo de chat ni ha sido ajustado por instrucciones: todo el texto de entrada se trata como material a traducir.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (detalles de capas y atencion no disponibles en la informacion proporcionada) |
| Parametros totales | 2.076.717.056 (pesos safetensors del repo MLX-4bit); el modelo base se denomina 8B |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | 32.768 tokens (entrada + salida combinadas, maximo de entrenamiento) |
| Tipos de cuantizacion | 4 bits para MLX (esta variante); el modelo base ofrece BF16, FP8, W4A16, W4AFP8, NVFP4, GGUF y MLX-4bit |
| Idiomas soportados | 53 idiomas: ar, az, be, bg, bn, ca, ceb, de, en, es, et, eu, fa, fr, gu, he, hi, hr, hu, hy, id, it, ja, jv, ka, kk, km, ko, lt, lv, ml, mr, ms, my, ne, nl, pa, pl, ru, si, sk, sl, sr, sw, ta, te, th, tl, ur, uz, vi, zh |
| Licencia | PLaMo Community License (licencia "other") |
| Formato de pesos | safetensors (cuantizados para MLX) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna mas alla de que se trata de un modelo transformer de la familia PLaMo 3, construido sobre PLaMo 3 NICT. El modelo base se preentrenó y posteriormente se entrenó con decenas de miles de millones de tokens de datos centrados en traducción. No se especifica en la documentación proporcionada si hubo fases de RLHF o DPO, ni la composición exacta del dataset.

La innovación destacable es su especialización pura en traducción: admite contexto circundante y glosarios, permite seleccionar el estilo de salida en japonés (llano o cortés) y maneja pasajes largos de hasta 32.768 tokens combinados de entrada y salida. Esta variante MLX-4bit aplica cuantización de pesos a 4 bits para el ecosistema MLX, lo que reduce el tamaño del repositorio a 6,1 GB y facilita la inferencia en Apple Silicon. No se documentan en la informacion disponible técnicas como decodificación especulativa o atención lineal.

## Capacidades

- Traducción entre 53 idiomas, con especial foco en japonés-inglés y combinaciones multilingües.
- Uso de contexto circundante para mejorar la coherencia de la traducción.
- Soporte de glosarios para forzar terminología concreta.
- Selección de estilo de salida en japonés: llano o cortés.
- Traducción de pasajes largos en una sola pasada dentro del límite de 32.768 tokens combinados.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso: no está ajustado por instrucciones.
- No es un modelo de chat: el texto de entrada se trata como material a traducir, incluso si contiene instrucciones.
- No dispone de visión, audio ni modo de razonamiento explícito.

## Casos de uso

- Localización de documentación técnica: traducir manuales y guías entre japonés, inglés y español aprovechando el contexto largo y los glosarios para mantener terminología consistente.
- Traducción de sitios web multilingües: procesar lotes de cadenas de interfaz entre los 53 idiomas soportados, con control de estilo para japonés.
- Atención al cliente en varios idiomas: traducir conversaciones y correos entre idiomas europeos y asiáticos, usando el contexto circundante para preservar el tono.
- Traducción de contratos y textos legales: emplear glosarios para fijar terminología jurídica y el estilo cortés en japonés.
- Subtitulado y doblaje: traducir guiones y subtítulos con contexto de escena, manteniendo coherencia entre diálogos consecutivos.
- Investigación académica multilingüe: traducir resúmenes y artículos entre los idiomas cubiertos para revisiones bibliográficas.
- Despliegue local en equipos Apple Silicon: ejecutar la variante MLX-4bit en portátiles Mac para traducción offline con pesos de 6,1 GB.

## Benchmarks y rendimiento

La model card incluye una figura comparativa de calidad de traducción frente a TranslateGemma y HY-MT2, pero no se proporcionan cifras numéricas en el texto disponible. Segun la documentación, la fila superior muestra la calidad japonés-inglés como media de PFTB, SaaS y WMT24++ COMET-22; la fila intermedia, la traducción entre japonés y otros 14 idiomas; y la inferior, entre inglés y otros 14 idiomas, cada una como media de FLORES+ chrF++ en ambas direcciones. Los 15 idiomas evaluados en FLORES+ son: japonés, inglés, árabe, indonesio, italiano, neerlandés, coreano, español, tailandés, chino (simplificado y tradicional), alemán, francés, vietnamita y ruso. No se han publicado resultados numéricos de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el repositorio MLX-4bit ocupa 6,1 GB, por lo que se necesita al menos ese espacio de memoria unificada para cargar los pesos, mas margen para el contexto.
- GPU recomendadas: hardware Apple Silicon (familias M1, M2, M3, M4) con memoria unificada suficiente; no está pensado para GPU NVIDIA o AMD con CUDA/ROCm en esta variante.
- Cabe en equipos consumer Apple: sí, en Mac con 16 GB de memoria unificada o superior; con 8 GB puede ser ajustado segun la longitud de contexto.
- Opciones de despliegue: MLX y mlx-lm; para otras plataformas existen variantes GGUF (llama.cpp), FP8, W4A16, W4AFP8 y NVFP4 del mismo modelo base.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formatos |
|---|---|---|---|---|---|
| PLaMo 3 Translate 8B MLX-4bit | 2,08B en safetensors (base 8B) | 32.768 tokens | 53 | PLaMo Community License | safetensors (MLX 4-bit) |
| PLaMo 3 Translate 2B | 2B (nominal) | 32.768 tokens | 53 | PLaMo Community License | BF16, FP8, W4A16, W4AFP8, NVFP4, GGUF, MLX-4bit |
| PLaMo 3 Translate 31B | 31B (nominal) | 32.768 tokens | 53 | PLaMo Community License | BF16, FP8, W4A16, W4AFP8, NVFP4, GGUF |
| TranslateGemma | no disponible | no disponible | no disponible | no disponible | no disponible |
| HY-MT2 | no disponible | no disponible | no disponible | no disponible | no disponible |

La model card menciona TranslateGemma y HY-MT2 como modelos de traducción comparados, pero no aporta sus especificaciones en la informacion disponible.

## Limitaciones y advertencias

- No está ajustado por instrucciones: no debe usarse para chat, agentes ni tareas distintas de la traducción; el texto de entrada se traduce aunque contenga instrucciones.
- Riesgo de alucinación en terminología o contenido cuando el contexto es ambiguo o el glosario no cubre el dominio.
- Límite de 32.768 tokens combinados de entrada y salida: los pasajes más largos deben dividirse.
- Sesgos conocidos: no se documentan en la informacion disponible; cabe esperar sesgos heredados de los datos de entrenamiento del modelo base.
- Licencia PLaMo Community License: uso personal, académico y no comercial gratuito sin registro previo; el uso comercial está sujeto a condiciones adicionales que deben consultarse en el enlace de licencia.
- Esta variante MLX-4bit está orientada a Apple Silicon; para otros entornos conviene usar las variantes GGUF, FP8 o NVFP4 del modelo base.
- La cuantización a 4 bits puede degradar ligeramente la calidad frente a BF16; no se aportan métricas comparativas en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/pfnet/plamo-3-translate-8b-MLX-4bit
- Modelo base: https://huggingface.co/pfnet/plamo-3-translate-8b
- Blog técnico de PFN: https://www.preferred.jp/en/blog/tech/plamo-3-translate-weight-release
- Licencia PLaMo Community: https://plamo.preferredai.jp/info/plamo-community-license-en
- README en japonés: README_ja.md (en el repositorio)
- MLX: https://github.com/ml-explore/mlx
- Variantes del modelo: 0.8B, 2B, 8B y 31B en formatos BF16, FP8, W4A16, W4AFP8, NVFP4, GGUF y MLX-4bit (enlaces en la model card)

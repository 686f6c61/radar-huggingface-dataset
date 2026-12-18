# Three34562020/ira-ncm-4b-v8

## Resumen

IRA v8 — Stage-1 NCM Codec v2 es un artefacto de investigación publicado por el usuario Three34562020 en Hugging Face. No es un modelo de generación de texto: se trata de un códec de texto (encoder/decoder sobre identificadores de token) entrenado dentro de un esquema experimental denominado "next-concept-modeling" (NCM). El repositorio incluye únicamente el tokenizador (ventana de 512 tokens), el códec de etapa 1 (`ncm_codec_v2.safetensors`, 38.767.872 parámetros, 18.016 pasos de entrenamiento) y sus métricas; no se publican pesos del generador de etapa 2 ni una implementación completa ejecutable.

La relevancia es limitada y de carácter estrictamente investigador: el propio autor advierte que el dato principal no es la precisión por token (98,20%), sino que solo el 4,04% de las ventanas de 512 tokens se reconstruyen de forma exacta (aproximadamente 1 de cada 25). El modelo no se puede cargar con `AutoModel` ni `AutoTokenizer` y no produce texto. La configuración de 4.020 millones de parámetros que sugiere el nombre del repositorio es solo una estimación arquitectónica; no se publican ficheros de preset.

La licencia es Apache 2.0, los idiomas declarados son inglés e hindi, y el tamaño del repositorio es de 0,9 GB. El proyecto se presenta explícitamente como un "research artifact" con arquitectura personalizada, no como un modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Códec de texto sobre ids de token (encoder/decoder), esquema experimental "next-concept-modeling" (NCM), arquitectura personalizada; no es un transformer generativo estándar |
| Parametros totales | 38.767.872 (códec de etapa 1 entrenado). La configuración de 4,02B es solo una estimación arquitectónica sin preset publicado |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Ventana de 512 tokens para el códec; `encode_long` trocea entradas de cualquier longitud en ventanas de 512 |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Inglés (en) e hindi (hi); el propio autor califica el soporte de hindi/hinglish como experimental |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`stage1/ncm_codec_v2.safetensors`), más `tokenizer.json` y `tokenizer_config.json` |

## Arquitectura y entrenamiento

El componente publicado es un códec de etapa 1 que opera sobre identificadores de token: codifica una secuencia de ids en una representación compacta por niveles (una "escalera" de hasta 14 niveles) y la decodifica de vuelta. El módulo incluye una "publish gate" y se acompaña de `stage1/stage1_config.json`. El entrenamiento del códec consta de 18.016 pasos (receta 2.1) y el checkpoint pesa 38.767.872 parámetros. No hay pesos del generador de etapa 2, por lo que el sistema completo descrito por el proyecto NCM no es ejecutable con lo publicado.

Los datos declarados en la model card son `ise-uiuc/Magicoder-OSS-Instruct-75K`, `codeparrot/codeparrot-clean`, `HuggingFaceH4/ultrachat_200k`, `Estwld/empathetic_dialogues_llm` y `HuggingFaceFW/fineweb-2`. Un dataset adicional de inglés-hindi-hinglish (`Three34562020/ira-english-hindi-hinglish`) figura como no disponible (404 a 17 de diciembre de 2026) y el autor sugiere reemplazarlo por `ai4bharat/IndicCMix` o `findnitai/english-to-hinglish`. No se documenta el número total de tokens de entrenamiento ni si hubo RLHF o DPO; al no ser un modelo generativo, esas técnicas no aplican al códec.

Como innovación técnica destacable, el códec ofrece tres interfaces: `encode` (entradas de hasta 512 tokens, con padding y sin truncado silencioso), `encode_long` (troceado en ventanas de 512) y `encode_exact` (añade una lista dispersa de parches para lograr una reconstrucción byte-exacta a costa de almacenar dichos parches). Se incluye además un envoltorio de seguridad opcional basado en palabras clave y expresiones regulares (`ira_affect.py`, `helplines.json`) que solo protege llamadas enrutadas.

## Capacidades

- Codificación y decodificación de secuencias de identificadores de token (no genera texto).
- Reconstrucción exacta de ventanas cortas: 80,95% de documentos exactos en el rango 33-64 tokens y 68,79% en 65-128 tokens.
- Reconstrucción byte-exacta mediante `encode_exact` con lista de parches (tasa de parcheo del 3,20% en una ida y vuelta de 4.096 tokens).
- Procesamiento de entradas de longitud arbitraria mediante troceado en ventanas de 512 tokens (`encode_long`).
- Soporte de inglés e hindi, con hindi/hinglish calificado como experimental por el autor.
- Envoltorio de seguridad opcional por palabras clave/regex para llamadas enrutadas.
- No soporta generación de texto, tool calling, agentes, razonamiento multi-paso, visión ni audio.
- No es cargable con `AutoModel` ni `AutoTokenizer`.

## Casos de uso

- Compresión de investigación de secuencias de tokens: el códec puede usarse para estudiar la tasa de compresión y reconstrucción de representaciones intermedias en experimentos de modelado de conceptos, dado que expone métricas por nivel (de 0,0522 de precisión con 1 nivel a 0,9820 con 14).
- Reconstrucción exacta de documentos cortos en pipelines de datos: para textos de 33-128 tokens, `encode_exact` permite ida y vuelta sin pérdida con una tasa de parcheo baja, útil en tareas de deduplicación o indexación donde se exige fidelidad byte a byte.
- Estudio de la distribución de errores por frecuencia de token: el códec documenta que el 99,37% de los errores provienen de tokens en el rango de frecuencia 4096-24576 (15,22% de los tokens), lo que lo convierte en una herramienta para analizar el impacto de la cola larga en esquemas de compresión.
- Evaluación de tokenizadores alternativos: con métricas de referencia frente a la versión v1 (0,9063 de precisión por token y 0,0010 de ventanas exactas de 256 tokens), sirve como línea base para comparar tokenizadores en inglés e hindi.
- Prototipado de sistemas jerárquicos coarse-to-fine: aunque el nivel 1 está infrautilizado (6,2% de sus 4.096 códigos, perplejidad 67,7), el códec permite experimentar con representaciones por niveles antes de entrenar un generador de etapa 2.
- Investigación sobre seguridad en modelos de lenguaje: el envoltorio opcional (`ira_affect.py`, `helplines.json`) puede servir como ejemplo de filtrado por palabras clave en llamadas enrutadas, aunque su alcance es muy limitado.

## Benchmarks y rendimiento

Los datos publicados corresponden únicamente a reconstrucción del códec en el split de test (1.536 ventanas, receta 2.1, 18.016 pasos). No son benchmarks de generación ni de seguimiento de instrucciones.

| Metrica | Test | Val |
|---|---:|---:|
| Precisión por token | 0,9820 | 0,9860 |
| Errores por 1.000 tokens | 18,02 | 13,97 |
| Ventanas exactas de 512 tokens | 0,0404 | 0,0605 |
| Segmentos exactos de 256 tokens | 0,1276 | 0,1748 |
| Segmentos exactos de 128 tokens | 0,2640 | 0,3306 |
| Segmentos exactos de 64 tokens | 0,4578 | 0,5225 |
| Tasa de parcheo (`encode_exact`, 4.096 tokens) | 0,0320 | — |
| Entropía cruzada | 0,1517 | 0,1158 |

Rendimiento por longitud de documento (split de test, con padding):

| Longitud | Documentos | Precisión por token | Documento exacto |
|---|---:|---:|---:|
| 33-64 tokens | 63 | 0,9954 | 0,8095 |
| 65-128 tokens | 157 | 0,9955 | 0,6879 |
| 129-256 tokens | 43 | 0,9931 | 0,4651 |
| 257-512 tokens | 1.285 | 0,9848 | 0,0700 |
| Todos | 1.548 | 0,9852 | 0,1738 |

Precisión por token usando solo los primeros k niveles (test):

| k | 1 | 2 | 3 | 4 | 6 | 8 | 10 | 12 | 13 | 14 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Precisión | 0,0522 | 0,0987 | 0,1420 | 0,2008 | 0,3678 | 0,6168 | 0,8629 | 0,9557 | 0,9735 | 0,9820 |

Línea base: el tokenizador v1 anterior obtuvo 0,9063 de precisión por token y 0,0010 de ventanas exactas de 256 tokens; el checkpoint v2 anterior obtuvo 0,9466.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint del códec pesa 38.767.872 parámetros; en fp32 serían aproximadamente 155 MB y en fp16 unos 78 MB, más el overhead del tokenizador y del módulo Python. No se publica una estimación oficial de VRAM.
- GPU recomendadas: no disponibles en la información proporcionada. El ejemplo de la model card carga el códec en `cuda`, por lo que se asume una GPU con CUDA; el tamaño reducido del códec permite GPUs de gama media o baja.
- Cabe en GPU de consumo: sí, por el tamaño del checkpoint (menos de 0,2 GB en fp32), aunque no se detalla compatibilidad con modelos concretos.
- Opciones de despliegue: carga directa del módulo Python `stage1/ira_ncm_codec_v2.py` con `load_codec(cfg, weights, "cuda")`; no es compatible con vLLM, llama.cpp, Ollama ni TGI al no ser un modelo generativo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se han identificado en la información proporcionada modelos comparables de la misma categoría (códecs de texto sobre ids de token en esquemas NCM). La única referencia interna es la línea base del propio proyecto: tokenizador v1 (0,9063 de precisión por token, 0,0010 de ventanas exactas de 256 tokens) y checkpoint v2 anterior (0,9466 de precisión por token).

## Limitaciones y advertencias

- No es un modelo de generación de texto: no produce texto, no se carga con `AutoModel` y no hay pesos del generador de etapa 2.
- La precisión por token del 98,20% es engañosa como titular: solo el 4,04% de las ventanas de 512 tokens se reconstruyen exactamente (aproximadamente 1 de cada 25).
- La cola de frecuencia domina el error: el 99,37% de los errores de reconstrucción proviene de tokens en el rango de frecuencia 4096-24576, que representan el 15,22% de los tokens, con una tasa de error del 11,77% dentro de esa banda.
- El nivel 1 está casi sin usar: emplea el 6,2% de sus 4.096 códigos (perplejidad de código 67,7), por lo que la escalera es efectivamente fine-to-fine, justo lo contrario de lo que necesita un generador coarse-to-fine.
- Hindi y hinglish son el punto débil: la tasa de ventanas exactas por fuente en test es 0,1648 (empathetic), 0,0742 (codeparrot), 0,0703 (magicoder), 0,0508 (fineweb2_hi), 0,0352 (ultrachat), 0,0039 (fineweb2_hinglish) y 0,0000 (user_mix). El soporte de hindi/hinglish debe tratarse como experimental.
- Las ventanas largas son poco fiables: la tasa de ventanas exactas cae de 0,81 en 33-64 tokens a 0,07 en 257-512 tokens.
- El dataset de inglés-hindi-hinglish referenciado está caído (404 a 17 de diciembre de 2026) y el autor sugiere reemplazos.
- La configuración de 4,02B parámetros es solo una estimación arquitectónica sin ficheros de preset publicados.
- El directorio `ira-ncm-v9/` mencionado en revisiones anteriores de la model card no existe en el repositorio.
- El envoltorio de seguridad es opcional, basado en palabras clave y regex, y solo protege llamadas enrutadas.
- Licencia Apache 2.0: permite uso comercial según los términos de la licencia, pero el artefacto no es funcional como generador, por lo que su aplicabilidad comercial es nula en la práctica.
- El repositorio incluye material heredado (`attic/`, `visual_references/`) conservado solo por procedencia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Three34562020/ira-ncm-4b-v8
- Documentación del códec: `stage1/README.md` dentro del repositorio
- Módulo del códec: `stage1/ira_ncm_codec_v2.py`
- Configuración: `stage1/stage1_config.json`
- Métricas: `stage1/stage1_metrics.json`
- Pesos: `stage1/ncm_codec_v2.safetensors`
- Tokenizador: `tokenizer.json`, `tokenizer_config.json`
- Envoltorio de seguridad: `ira_affect.py`, `helplines.json`
- Datasets referenciados: https://huggingface.co/datasets/ise-uiuc/Magicoder-OSS-Instruct-75K, https://huggingface.co/datasets/codeparrot/codeparrot-clean, https://huggingface.co/datasets/HuggingFaceH4/ultrachat_200k, https://huggingface.co/datasets/Estwld/empathetic_dialogues_llm, https://huggingface.co/datasets/HuggingFaceFW/fineweb-2
- Datasets alternativos sugeridos por el autor: https://huggingface.co/datasets/ai4bharat/IndicCMix, https://huggingface.co/datasets/findnitai/english-to-hinglish
- Dataset no disponible: https://huggingface.co/datasets/Three34562020/ira-english-hindi-hinglish (404 a 17 de diciembre de 2026)

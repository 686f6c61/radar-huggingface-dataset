# Tigeroats/contexto-models

## Resumen
Conjunto de artefactos publicados por Tigeroats para **Contexto**, un traductor sin conexión que procesa contexto entre inglés, árabe (árabe estándar moderno y egipcio) y español (de España y de Latinoamérica). El repositorio no contiene un modelo único: agrupa dos fine-tunes y una copia intacta del modelo base, todo en formato GGUF y ejecutable con llama.cpp.

Los componentes son: un adaptador LoRA para Hy-MT3-7B específico para árabe egipcio (`egypt-lora.gguf`, 84 MB), un Hy-MT3-1.8B destilado a partir del 7B con los prompts de la aplicación y cuantizado a Q8_0 (1,9 GB) y una copia sin modificar de `tencent/Hy-MT3-7B-GGUF` en Q4_K_M (5,1 GB). El modelo base es Tencent Hy-MT3, en sus variantes de 1,8B y 7B, con arquitectura y parámetros activos no detallados en la información disponible.

Es relevante porque ejemplifica un flujo de trabajo completo de adaptación y destilación para traducción especializada: LoRA con QLoRA sobre pares humanos, destilación de un 7B a un 1,8B con datos sintéticos filtrados por comprobaciones de salida y distribución íntegra en GGUF para escritorio, con verificación SHA-256 de cada fichero por parte de la aplicación cliente.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (heredada de Tencent Hy-MT3; detalles no disponibles) |
| Parametros totales | 1,8B y 7B según la variante del modelo base; cifras exactas no disponibles |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0 (1.8B destilado), Q4_K_M (7B base), LoRA en GGUF (adaptador, 84 MB) |
| Idiomas soportados | en, es (España y Latinoamérica), ar (árabe estándar moderno), arz (árabe egipcio) |
| Licencia | other / mixed: base Apache-2.0; adaptador egipcio solo para uso académico y de investigación |
| Formato de pesos | GGUF (llama.cpp) y adaptador LoRA GGUF |
| Tamano del repositorio | 7,1 GB |
| Pipeline | translation |
| Fecha de creación | 2026-12-22 |

## Arquitectura y entrenamiento
No se dispone de detalles sobre la arquitectura interna de Tencent Hy-MT3 más allá de su condición de modelo de traducción y de la existencia de las variantes de 1,8B y 7B. El adaptador `egypt-lora.gguf` se entrenó con QLoRA sobre pares humanos egipcio↔inglés procedentes de ArzEn-MultiGenre y MADAR (variedad de El Cairo), con la parte en español obtenida traduciendo el lado inglés humano. Se añadieron 5.500 ejemplos de *replay* con salidas del propio modelo base para preservar presets e instrucciones de contexto. Sobre 500 frases reservadas, el chrF++ pasa de 39,8 a 46,6 en egipcio→inglés, de 42,6 a 45,8 en egipcio→español y de 30,7 a 31,6 en español→egipcio.

El destilado `Hy-MT3-1.8B-contexto-Q8_0.gguf` se construyó generando 3.655 frases fuente naturales con Gemma 4 12B (español de nueve regiones, inglés estadounidense y británico, árabe estándar moderno y diez registros). Hy-MT3-7B con el adaptador egipcio produjo 12.255 traducciones, de las que 12.152 pasaron controles de salida y se usaron para entrenar un LoRA de rango 32 sobre el 1,8B en bf16 durante una época, posteriormente fusionado y cuantizado a Q8_0. Frente al 1,8B original, en un conjunto de 118 salidas español→inglés/árabe mejora en aproximadamente 30 casos y empeora en unos 12.

## Capacidades
- Traducción directa entre inglés, español (España y Latinoamérica), árabe estándar moderno y árabe egipcio.
- Traducción consciente del contexto: la aplicación Contexto gestiona instrucciones de preset y contexto, por lo que el adaptador incorpora ejemplos de replay para no degradarlas.
- Adaptación específica al dialecto egipcio mediante LoRA, aplicable solo cuando el egipcio es origen o destino.
- Destilado ligero de 1,8B apto para equipos con menos recursos, aunque el propio autor señala que es claramente inferior al 7B.
- Ejecución 100 % local con llama.cpp, sin llamadas a red.
- Integración con `llama-server` mediante `--lora` para cargar el adaptador.
- No se documentan capacidades de tool calling, visión, audio ni agentes.

## Casos de uso
- Traducción de documentos corporativos en escritorio: la aplicación Contexto distribuye los GGUF al equipo cliente y ejecuta el 7B Q4_K_M localmente para traducir documentos en inglés, español y árabe sin enviar texto a servicios en la nube.
- Localización de producto para mercados árabes: el LoRA egipcio permite adaptar manuales, fichas y catálogos al dialecto de Egipto, reduciendo el fallo típico de los modelos entrenados solo en árabe estándar.
- Procesamiento de testimonios y conversaciones para investigación: la combinación de árabe estándar y egipcio cubre material oral transcrito que alterna ambas variedades, y la licencia del adaptador es compatible con uso académico.
- Traducción de prensa y material divulgativo entre español de España y LatAm: los datos sintéticos de destilación incluyen español de nueve regiones, lo que ayuda a cubrir variantes léxicas regionales.
- Integración en pipelines propios con llama.cpp: cualquier flujo de línea de comandos o servicio `llama-server` puede invocar el modelo sin dependencias propietarias; el adaptador se carga con `--lora`.
- Distribución de aplicaciones sin conexión: al estar los tres ficheros en un único repositorio con hashes SHA-256 publicados, un cliente puede descargarlos y verificarlos, lo que simplifica empaquetado y auditoría.
- Equipos con recursos limitados: el 1,8B Q8_0 destilado ofrece una alternativa de 1,9 GB para máquinas modestas cuando la precisión del 7B no es factible.

## Benchmarks y rendimiento

| Evaluación | Resultado |
|---|---|
| chrF++ reservado, egipcio→inglés (500 frases) | 39,8 sin adaptador → 46,6 con adaptador |
| chrF++ reservado, egipcio→español (500 frases) | 42,6 → 45,8 |
| chrF++ reservado, español→egipcio (500 frases) | 30,7 → 31,6 |
| 1,8B destilado vs. 1,8B original (118 salidas, español→inglés/árabe) | mejor en ~30 casos, peor en ~12 |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks generalistas en la información disponible.

## Requisitos de hardware
- No se publican estimaciones de VRAM ni de latencia o throughput por parte del autor.
- Tamaños de fichero orientativos: 5,1 GB para el 7B Q4_K_M, 1,9 GB para el 1,8B Q8_0 y 84 MB para el LoRA.
- El 7B Q4_K_M necesita una GPU con al menos ~6-8 GB de VRAM si se descarga por completo en memoria; no está verificado en la información disponible.
- El 1,8B Q8_0 debería caber en GPU de consumo con 4-6 GB de VRAM; cifra no confirmada por el autor.
- Opciones de despliegue documentadas: llama.cpp y `llama-server` (el comando con LoRA aparece en la model card). No se mencionan vLLM ni TGI.
- El adaptador LoRA requiere cargarse junto al modelo base de 7B; no es un modelo autónomo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Contexto (este repo) | 1,8B y 7B base, LoRA 84 MB | no disponible | mixed: Apache-2.0 base, adaptador solo investigación | GGUF en Hugging Face |
| tencent/Hy-MT3-7B-GGUF | 7B | no disponible | Apache-2.0 | GGUF en Hugging Face |
| tencent/Hy-MT3-1.8B | 1,8B | no disponible | Apache-2.0 | Hugging Face |
| Otros traductores multilingües | no disponible | no disponible | no disponible | no disponible |

El repositorio es un complemento del modelo base de Tencent más que una alternativa: la copia Q4_K_M del 7B es idéntica a la de Tencent, y las dos aportaciones propias son el LoRA de egipcio y el 1,8B destilado.

## Limitaciones y advertencias
- El adaptador egipcio se entrenó con el corpus MADAR, cuya licencia solo permite uso de investigación; cualquier uso comercial del adaptador egipcio queda fuera de las condiciones declaradas.
- El destilado de 1,8B es claramente inferior al 7B según el propio autor, y sus mejoras se midieron en un conjunto pequeño de 118 salidas.
- Los datos de evaluación son reducidos (500 frases para el LoRA, 118 salidas para el destilado) y en una única dirección; no hay benchmarks generales publicados.
- El repositorio se describe como «unverified parameter count scope» y la licencia figure como «mixed/other», lo que exige revisar los términos de cada fichero antes de desplegarlo en producción.
- Los datos de entrenamiento del destilado son sintéticos y generados con Gemma 4 12B y Hy-MT3-7B; pueden heredar sesgos y errores de ambos.
- No se documentan sesgos conocidos ni riesgos de alucinación específicos más allá de los habituales en modelos de traducción.
- No se dispone de información sobre longitud de contexto, por lo que los documentos largos pueden requerir segmentación manual.

## Enlaces
- Repositorio en Hugging Face: https://huggingface.co/Tigeroats/contexto-models
- Modelo base 7B: https://huggingface.co/tencent/Hy-MT3-7B
- Modelo base 1,8B: https://huggingface.co/tencent/Hy-MT3-1.8B
- GGUF base 7B: https://huggingface.co/tencent/Hy-MT3-7B-GGUF
- No se han encontrado en la información disponible enlaces a paper, blog, demo ni repositorio de código adicionales.

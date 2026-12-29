# ragilispec/Sekhmet-0.3-beta-Unified-GGUF

## Resumen

Sekhmet-0.3-beta-Unified-GGUF es la distribuci\u00f3n cuantizada en formato GGUF del modelo multimodal Sekhmet 0.3-beta Unified, desarrollado por el usuario ragilispec. Se trata de un modelo de 9.197.093.888 par\u00e1metros (aproximadamente 9B) construido sobre `ornith-ai/Ornith-1.5-9B`, que emplea una arquitectura h\u00edbrida basada en Qwen3.5 con atenci\u00f3n lineal Gated DeltaNet. El modelo est\u00e1 orientado a conversaci\u00f3n, seguimiento estricto de instrucciones, comprensi\u00f3n de im\u00e1genes, llamadas a herramientas v\u00eda XML y generaci\u00f3n de c\u00f3digo (C++17 y Python).

La versi\u00f3n Unified integra cinco adaptadores LoRA entrenados de forma independiente (una variante de c\u00f3digo con 3 semillas y una especializada con 5 semillas), combinados mediante promedio de diferencias y ajuste con coeficientes concretos (\u03b1=0,7 y \u03b2=1,5 para Unified). El resultado se publica en dos cuantizaciones GGUF, Q8_0 (9,11 GiB) y Q6_K (7,04 GiB), junto con un proyector de visi\u00f3n separado en F16 de 0,86 GiB.

Su relevancia radica en que empaqueta en un solo archivo de menos de 10 GiB capacidades de visi\u00f3n, tool calling y c\u00f3digo con mejoras medibles frente al modelo base: IFEval pasa de 67,84% a 71,90%, GSM8K strict-match de 84,91% a 91,58% y MMLU-Pro CS de 68,54% a 72,44%. Est\u00e1 pensado para ejecutarse en GPU de consumo de 12 a 16 GB o en Apple Silicon con 16 a 32 GB mediante llama.cpp.

## Especificaciones t\u00e9cnicas

| Par\u00e1metro | Valor |
|---|---|
| Arquitectura | Transformer h\u00edbrido basado en Qwen3.5 (atenci\u00f3n lineal Gated DeltaNet + atenci\u00f3n est\u00e1ndar), con torre de visi\u00f3n y cabecera Native MTP |
| Par\u00e1metros totales | 9.197.093.888 (aproximadamente 9B) |
| Par\u00e1metros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible de forma oficial; la model card usa `-c 8192` y `-c 16384` en los ejemplos de llama.cpp |
| Tipos de cuantizaci\u00f3n | GGUF Q8_0 (9,11 GiB) y Q6_K (7,04 GiB); proyector de visi\u00f3n en F16 (0,86 GiB) |
| Idiomas soportados | japon\u00e9s (ja) e ingl\u00e9s (en) |
| Licencia | `ornith-openfrontier-beta-notice` (etiquetada como "other" en el Hub) |
| Formato de pesos | GGUF (442 tensores en Q8_0, de los cuales 15 corresponden a la capa Native MTP `blk.32.nextn.*`); modelo base en BF16 |

## Arquitectura y entrenamiento

El modelo parte de `ornith-ai/Ornith-1.5-9B`, con arquitectura h\u00edbrida Qwen3.5 que combina capas de atenci\u00f3n lineal Gated DeltaNet con atenci\u00f3n convencional. Sobre esa base se a\u00f1aden tres componentes diferenciales: una torre de visi\u00f3n (333 tensores en GGUF, proyectados a F16 en `mmproj-Sekhmet-F16.gguf`), una cabecera Native MTP (15 tensores `blk.32.nextn.*`) para predicci\u00f3n multi-token y los adaptadores derivados del post-entrenamiento.

El entrenamiento sigui\u00f3 varias fases. Primero, Rejection Fine-Tuning (RFT): se seleccionaron respuestas que superaban pruebas de ejecuci\u00f3n reales y se entrenaron LoRA con semillas independientes. Para Unified se promedio la diferencia de cinco semillas (s42-s46, \u03b2=1,5) con la de un adaptador de especialidad (P295a-s42, \u03b1=0,7), aplicando `lora_alpha / r` antes de sumar en FP32. La receta concreta es `\u0394W = \u03b1 \u00d7 \u0394W(P295a-s42) + \u03b2 \u00d7 mean(\u0394W(P325a seeds))`. Tras fusionar los adaptadores en el modelo BF16, se reordenaron las cabeceras V de Gated DeltaNet para alinear con la disposici\u00f3n GGUF, se desquantizaron las matrices Q8_0 afectadas (`linear_attn.in_proj_qkv`, `linear_attn.out_proj`), se sum\u00f3 la diferencia en FP32 y se requantizaron bloques de 32 elementos.

## Capacidades

- Generaci\u00f3n de texto conversacional en japon\u00e9s e ingl\u00e9s, con soporte de modo de pensamiento configurable (`enable_thinking`).
- Seguimiento estricto de instrucciones: la model card reporta 71,90% en IFEval con evaluaci\u00f3n estricta por pregunta (N=541).
- Razonamiento matem\u00e1tico: 91,58% strict-match en GSM8K (N=1.319).
- Comprensi\u00f3n de im\u00e1genes (pipeline `image-text-to-text`): la model card cita 3 de 4 aciertos en un conjunto de razonamiento visual usando Q8_0 con proyector F16.
- Generaci\u00f3n de c\u00f3digo en C++17 y Python: 63/100 en GenCode, 72,44% en MMLU-Pro CS (N=410) y 82/128 pares completamente correctos en un conjunto de tareas t\u00e9cnicas interno.
- Llamada a herramientas mediante XML: la model card reporta coincidencia sem\u00e1ntica de argumentos en 6 de 6 casos.
- Predicci\u00f3n multi-token nativa (Native MTP) para acelerar la decodificaci\u00f3n, sujeta al soporte del motor de inferencia.

## Casos de uso

- Asistente de c\u00f3digo local en C++17 y Python: con 63/100 en GenCode y ejecuci\u00f3n mediante llama.cpp, es adecuado para integrarse en un IDE o en pipelines de revisi\u00f3n de c\u00f3digo donde la privacidad impide usar APIs en la nube.
- Atenci\u00f3n al cliente biling\u00fce japon\u00e9s-ingl\u00e9s: el soporte nativo de ambos idiomas y el modo conversacional con plantilla Jinja permiten desplegar un chatbot v\u00eda `llama-server` compatible con el endpoint OpenAI `/v1/chat/completions`.
- Agentes con tool calling sobre XML: los 6/6 de coincidencia sem\u00e1ntica en argumentos permiten integrar el modelo en flujos de automatizaci\u00f3n que invocan APIs externas mediante herramientas descritas en XML.
- Ingesta de documentaci\u00f3n escaneada o capturas de pantalla: con el proyector `mmproj-Sekhmet-F16.gguf` se puede pedir descripci\u00f3n o extracci\u00f3n de informaci\u00f3n de im\u00e1genes en local, en una GPU de 16 GB.
- Razonamiento matem\u00e1tico asistido en entornos educativos: el 91,58% en GSM8K lo sit\u00faa como candidato para tutores autom\u00e1ticos que resuelven problemas de aritm\u00e9tica paso a paso.
- Evaluaci\u00f3n de modelos o dataset interno: al ser un modelo peque\u00f1o con p\u00e9rdida de calidad controlada (Q8_0 y Q6_K), sirve como baseline local para pruebas r\u00e1pidas de prompts o para validar adaptadores LoRA antes de escalar a modelos mayores.
- Despliegue en Apple Silicon: con 16 a 32 GB de memoria unificada seg\u00fan la propia model card, permite ejecutar el modelo en un Mac sin GPU dedicada usando llama.cpp con Metal.

## Benchmarks y rendimiento

Resultados publicados en la model card, comparando Q8_0 de Unified frente al modelo base Ornith-1.5-9B (salvo donde se indica):

| Benchmark | Ornith-1.5-9B | Sekhmet-0.3-beta Unified Q8_0 | Diferencia |
|---|---|---|---|
| IFEval (estricto por pregunta, N=541) | 67,84% | 71,90% | +4,07 pp |
| GSM8K strict-match (N=1.319) | 84,91% | 91,58% | +6,67 pp |
| GSM8K flexible-extract | 88,10% | 91,81% | +3,71 pp |
| MMLU-Pro CS (N=410) | 68,54% | 72,44% | +3,90 pp |
| GenCode | 58/100 | 63/100 | +5 puntos |
| Tareas internas de especialidad (pares correctos) | 0/128 | 82/128 | +82 pares |

Datos auxiliares citados en la model card: 200/256 preguntas individuales correctas (78,1%) en el conjunto interno; 3/4 aciertos en razonamiento visual con Q8_0 y proyector F16; 6/6 coincidencias sem\u00e1nticas en argumentos de tool calling XML.

No se han publicado resultados de benchmarks comparativos frente a modelos de terceros en la informaci\u00f3n disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (cifras de tama\u00f1o de archivo publicadas): Q8_0 9,11 GiB para el modelo m\u00e1s 0,86 GiB de proyector de visi\u00f3n si se usa imagen; Q6_K 7,04 GiB m\u00e1s el mismo proyector.
- Gu\u00eda del autor: GPU con 12 a 16 GB de VRAM, o Apple Silicon Mac con 16 a 32 GB de memoria unificada. Los ejemplos se validaron en una AMD RX 9070 XT de 16 GB con ROCm en Windows y `-c 8192`.
- Cabe en GPU de consumo: s\u00ed, en tarjetas de 16 GB (por ejemplo RTX 4070 Ti Super, RTX 4080, RTX 4090, RX 9070 XT) usando Q6_K o Q8_0 con contextos de 8K a 16K. En tarjetas de 12 GB es probable que Q6_K requiera reducir el contexto, aunque la model card no da cifras concretas para ese caso.
- Motores de despliegue: llama.cpp es el \u00fanico documentado expl\u00edcitamente; la model card incluye comandos de `llama-server` con `--jinja -ngl 99`, y compatibilidad con el endpoint `/v1/chat/completions` de OpenAI. El uso de Native MTP requiere un entorno de ejecuci\u00f3n que lo soporte.
- Latencia y throughput: no disponibles en la informaci\u00f3n proporcionada.

## Comparativa con modelos similares

| Modelo | Par\u00e1metros | Contexto | Naturaleza | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Sekhmet-0.3-beta-Unified-GGUF | ~9B | no disponible (ejemplos con 8K-16K) | Multimodal, c\u00f3digo, tool calling | `ornith-openfrontier-beta-notice` | GGUF Q8_0/Q6_K en HF |
| Sekhmet-0.4-beta-Code-GGUF | no disponible | no disponible | Centrado en c\u00f3digo (modelo A, 0.4-beta) | no disponible en la informaci\u00f3n | GGUF en HF, 9,97 GiB |
| Ornith-1.5-9B | ~9B | no disponible | Modelo base h\u00edbrido Qwen3.5 | no disponible en la informaci\u00f3n | Modelo base referenciado |
| Sekhmet-0.3-beta-Code-VL-MTP-BF16 | ~9B | no disponible | Padre de c\u00f3digo (3 semillas) para LoRA | no disponible en la informaci\u00f3n | BF16 en HF, 18,00 GiB |

No hay datos de benchmarks frente a modelos de terceros en la informaci\u00f3n disponible; la comparativa con el modelo base se detalla en la secci\u00f3n de benchmarks.

## Limitaciones y advertencias

- Idiomas limitados a japon\u00e9s e ingl\u00e9s: no se declara soporte para castellano ni otros idiomas, por lo que el rendimiento en ellos no est\u00e1 garantizado.
- Licencia propietaria/de aviso beta (`ornith-openfrontier-beta-notice`, etiqueta `other`): no constan t\u00e9rminos de uso comercial en la informaci\u00f3n disponible. Debe revisarse el archivo LICENSE antes de producci\u00f3n.
- Estado beta y autor con 0 descargas y 0 likes en el Hub en el momento de la consulta: no hay evidencia externa de uso en producci\u00f3n.
- Riesgo de alucinaci\u00f3n inherente a modelos de ~9B; la model card no documenta tasas de alucinaci\u00f3n ni evaluaciones de seguridad.
- Los benchmarks propios (GenCode, IFEval, GSM8K, MMLU-Pro CS) se han medido mayoritariamente contra el modelo base y con conjuntos internos propietarios; no hay validaci\u00f3n independiente.
- Native MTP (15 tensores `blk.32.nextn.*`) solo funciona en motores que lo soporten; en motores que lo ignoren la aceleraci\u00f3n no se aplicar\u00e1.
- El reordenado y requantizado de Q8_0 en `linear_attn.in_proj_qkv` y `linear_attn.out_proj` es una operaci\u00f3n espec\u00edfica del autor; cualquier re-cuantizaci\u00f3n posterior podr\u00eda romper esa disposici\u00f3n.
- Con visi\u00f3n activada, el proyector ocupa 0,86 GiB adicionales y el procesamiento de imagen consume memoria extra, por lo que puede haber que reducir el contexto.
- Sesgos espec\u00edficos no documentados en la informaci\u00f3n disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ragilispec/Sekhmet-0.3-beta-Unified-GGUF
- Modelo base BF16 (Unified): https://huggingface.co/ragilispec/Sekhmet-0.3-beta-Unified-VL-MTP-BF16
- Variante centrada en c\u00f3digo (0.4-beta Code): https://huggingface.co/ragilispec/Sekhmet-0.4-beta-Code-GGUF
- Adaptadores LoRA de c\u00f3digo (0.4-beta): https://huggingface.co/ragilispec/Sekhmet-0.4-beta-LoRA
- Padre de c\u00f3digo BF16 (0.3-beta): https://huggingface.co/ragilispec/Sekhmet-0.3-beta-Code-VL-MTP-BF16
- Licencia (en el repositorio): https://huggingface.co/ragilispec/Sekhmet-0.3-beta-Unified-GGUF/blob/main/LICENSE

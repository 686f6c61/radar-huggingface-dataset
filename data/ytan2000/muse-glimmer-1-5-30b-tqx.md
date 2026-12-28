# YTan2000/Muse-Glimmer-1.5-30B-TQX

## Resumen

Muse-Glimmer-1.5-30B-TQX es una cuantizacion en formato TQX (TurboQuant) del modelo base Muse-Glimmer-1.5-30B, realizada por YTan2000 y pensada para ejecutarse en tarjetas graficas NVIDIA de 16 GB de VRAM mediante el motor tqLLM. El repositorio ofrece tres variantes de precision decreciente (TQX_M a 4,05 bits por peso, TQX_S a 3,80 y TQX_XS a 3,39) con tamanos de 13,14, 12,31 y 10,99 GiB respectivamente, lo que permite comprimir un modelo de aproximadamente 27,91 mil millones de parametros hasta un rango que cabe en hardware de consumo.

La ficha del autor documenta que las tres variantes se aproximan mas al modelo original que otros ficheros cuantizados de tamano comparable probados por el autor, y que la variante TQX_XS supera en fidelidad a su anterior TQ_XS del mismo tamano aunque se queda por detras de UD-IQ3_XXS (que es 1,23 GiB mas grande). El modelo esta orientado a generacion de texto conversacional con atencion dispersa (*sparse attention*) opcional para conversaciones largas de hasta 262.144 tokens, y su relevancia actual radica en que baja el umbral de hardware necesario para usar un modelo de 30B con contexto extenso en GPU de 16 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Muse-Glimmer-1.5-30B; atencion dispersa soportada mediante `--qsa-from` e indexer de tamanekokoro) |
| Parametros totales | 27.910.175.488 (≈27,91B) |
| Parametros activos | no disponible |
| Longitud de contexto | 65.536 por defecto; 131.072 con cache KV cuantizada q4_0 en 16 GB; hasta 262.144 con cache KV q8_0 en 24 GB |
| Tipos de cuantizacion | TQX_M (4,05 bpw), TQX_S (3,80 bpw), TQX_XS (3,39 bpw); cache KV cuantizada en q4_0 y q8_0 |
| Idiomas soportados | no disponibles |
| Licencia | Apache 2.0 (se aplica tambien la politica de uso del modelo original) |
| Formato de pesos | GGUF (Motor: tqLLM >= 3.8.0, biblioteca `tqllm`) |

## Arquitectura y entrenamiento

El fichero es una cuantizacion post-entrenamiento de Muse-Glimmer-1.5-30B, no un modelo entrenado desde cero. La cuantizacion aplica la tecnica TurboQuant del motor tqLLM, generando tres puntos de operacion en bits por peso: 4,05 bpw (TQX_M), 3,80 bpw (TQX_S) y 3,39 bpw (TQX_XS). Segun el autor, ninguno de los ficheros fue producido con textos de la tabla de evaluacion QuantMark, y las variantes TQX_M y TQX_S resultan mas cercanas al original que otros ficheros de tamano similar probados.

El modelo soporta atencion dispersa opcional que se activa a partir de un umbral de contexto configurable (`--qsa-from`), usando pesos de indexer provenientes de tamanekokoro/Muse-Glimmer-1.5-30B-QSA-Indexer. Adicionalmente, el autor recomienda un "drafter" de Q4_0 (extraido de su cuantizacion previa Muse-Glimmer-1.5-30B-TQ) para decodificacion especulativa y aceleracion de la generacion. No se dispone de info sobre dataset de entrenamiento, tokens pokines, composicion de datos ni si el modelo base uso RLHF o DPO.

## Capacidades

- Generacion de texto conversacional y continuacion de prompts.
- Nucleo de atencion con tasa de evaluacion en cuatro volumenes de tarea explicitos en la model card: codigo, relato, JSON y lectura (reading).
- Soporte para chats largos con cache KV cuantizada (q4_0 para 16 GB) y atencion dispersa que acelera chats muy largos (por encima de 65.000 o 131.000 tokens segun configuracion).
- Decodificacion especulativa mediante drafter Q4_0, lo que acelera la generacion a cambio de descargar un fichero adicional.
- Funciona de forma conversacional segun el tag del Hub `conversational` y el pipeline `text-generation`.
- El autor no declara soporte de tool calling, agentes, vision, audio, thinking mode ni multi-step reasoning en la informacion disponible.

## Casos de uso

- **Programacion y edicion de codigo en GPU de 16 GB**: con 126-140 tokens/s en una RTX 5060 Ti 16 GB y una calidad HumanEval+ que el autor situa dentro del ruido estadistico respecto a cuantizaciones mayores (154 de 164 en TQX_M y TQX_XS), sirve para asistentes de codigo locales en un buque trabajo personal con una unica GPU.
- **Conversaciones muy largas**: con `--context 131072 -ctk q4_0 -ctv q4_0` en 16 GB y `--qsa-from 65536 --prompt-cache on`, TQX_S sostiene chats de 110.000 tokens a 61,3 tokens/s, tresemente util para sesiones de lectura de documentos extensos.
- **Analisis de documentos masivos en 24 GB**: en una RTX 3090 con cache KV q8_0 y `--context 262144`, TQX_M escribe a 80,1 tokens/s en modo disperso a 220.000 tokens, apto para tareas de analisis de libros o expedientes legales completos en una sola pasada.
- **Generacion de JSON estructurado**: TQX_M alcanza 203 tokens/s en RTX 3090 y 142 tokens/s en RTX 5060 Ti en texto de tipo JSON, por lo que es adecuado para rellenar formularios, generar payloads o construir salidas estructuradas en pipelines automatizados.
- **Resumen de textos largos ("Reading")**: con 2.587 tokens/s en RTX 3090 y entre 770 y 1.132 tokens/s en RTX 5060 Ti, el modelo procesa pasajes de 5.197-6.231 tokens en pocos segundos, muy util para sumarizacion de lotes documentales.
- **Despliegue local en escritorio con GPU consumer**: el autor recomienda `tqserve` exponiendo en el puerto 8080, compatible con un entorno de escritorio que solo disponga de una RTX 5060 Ti 16 GB o una RTX 3090, evitando costes de API.
- **Aplicaciones con memoria de chat persistente**: combinando `--prompt-cache on` con la atencion dispersa se reduce el coste computacional en conversaciones multi-turno extensas, util para asistentes que deben recordar una sesion de trabajo a lo largo de horas.
- **Investigacion sobre cuantizacion y atencion dispersa**: el modelo y los datos de velocidad publicados (Tokens/s vs. tamano de contexto vs. tarjeta) permiten reproducir experimentos de degradacion por cuantizacion con el drafter opcional.

## Benchmarks y rendimiento

HumanEval+ (164 preguntas de codigo, resultados del autor en la model card):

| Modelo | Aciertos HumanEval+ | Tamano relativo |
|---|---|---|
| UD-IQ3_XXS | 158 | 1,23 GiB mayor que TQX_XS |
| GSQ-RCO IQ3_S | 156 | no disponible |
| TQX_S | 155 | 12,31 GiB |
| TQX_M | 154 | 13,14 GiB |
| TQX_XS | 154 | 10,99 GiB |

El autor interpreta las diferencias como dentro del ruido estadistico. Velocidad media de cinco prompts (un usuario, mediana, tokens/s):

| Fichero y tarjeta | Codigo | Relato | JSON | Lectura |
|---|---|---|---|---|
| TQX_M, RTX 3090 | 176 | 74 | 203 | 2.587 |
| TQX_M, RTX 5060 Ti 16 GB | 126 | 48 | 142 | 770 |
| TQX_S, RTX 5060 Ti 16 GB | 133 | 52 | 144 | 1.098 |
| TQX_XS, RTX 5060 Ti 16 GB | 140 | 59 | 166 | 1.132 |

Atencion dispersa en contextos muy largos (tokens/s, media de 20 respuestas; "normal" sin `--qsa-from`):

| Tokens en el chat | Fichero y tarjeta | Normal | Atencion dispersa |
|---|---|---|---|
| 110.000 | TQX_S, RTX 5060 Ti 16 GB | 53,6 | 61,3 |
| 110.000 | TQX_M, RTX 5060 Ti 16 GB | 49,6 | no cabe |
| 220.000 | TQX_M, RTX 5060 Ti 16 GB, sin drafter | 21,2 | 27,3 |
| 220.000 | TQX_M, RTX 3090 | 66,4 | 80,1 |

Notas del autor: el ahorro de atencion dispersa no se da en chats cortos (a 59.000 tokens en RTX 3090 fue un 4 % mas lento, medido con TQ_XS); con `--context 65536` en una tarjeta de 16 GB, TQX_M deja de usar drafter a partir de ~57.000 tokens y baja a 27 tokens/s.

## Requisitos de hardware

- **VRAM**: TQX_M ocupa 13,14 GiB, TQX_S 12,31 GiB y TQX_XS 10,99 GiB. En una tarjeta de 12 GB limitada a 12.288 MiB, TQX_XS consume 13.300 MiB, por lo que ninguna variante cabe en 12 GB. El autor lo recomienda para GPU de 16 GB o superiores.
- **GPU recomendadas**: RTX 3090 (24 GB) y RTX 5060 Ti 16 GB son las probadas en la model card. Modelos superiores como A100, H100 o RTX 4090 no figuran en los resultados publicados.
- **Consumer GPU**: si cabe en tarjetas NVIDIA de 16 GB o mas; el autor advierte de que no funciona en Mac y requiere tarjeta grafica NVIDIA.
- **Motor y despliegue**: tqLLM 3.8.0 o posterior; instalacion via `curl -fsSL https://tqllm.com/install.sh | bash`; ejecucion con `tqserve` (puerto 8080). Dragter opcional: `Muse-Glimmer-1.5-30B-assistant-Q4_0.gguf` de la cuantizacion previa `YTan2000/Muse-Glimmer-1.5-30B-TQ`.
- **Ajustes de contexto**: 65.536 tokens por defecto; 131.072 con cache q4_0 en 16 GB; 262.144 con cache q8_0 en 24 GB; `--qsa-from` para activar atencion dispersa y `--prompt-cache on` para reutilizar KV.
- **Latencia y throughput**: 48-176 tokens/s en generacion de codigo/relato/JSON segun tarjeta, 770-2.587 tokens/s en lecturas; en chats de 220.000 tokens se mueve entre 21,2 y 80,1 tokens/s en modos normales y dispersos.
- **Integridad de ficheros**: hashes SHA-256 publicados para TQX_M (`4f56ca672bd2943eabd1d8e0b0e519577e74b3287174d1e64ae381968c5be4ad`), TQX_S (`4431d3778f34dc46e458c8ba0c6930c7f90db83db445b63ca242c3406f1e4f0a`) y TQX_XS (`9b434c6e5b54d22d46034e16b2f4b5b23b2682f8658618084747dca4f97ade45`).

## Comparativa con modelos similares

| Modelo | Parametros | Tamano en disco | Contexto | Licencia | Observaciones |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-TQX (TQX_M) | 27,91B | 13,14 GiB (4,05 bpw) | 65.536 por defecto, 131.072 con KV q4_0 en 16 GB | Apache 2.0 | Variante mas fiel de esta ficha |
| Muse-Glimmer-1.5-30B-TQX (TQX_S) | 27,91B | 12,31 GiB (3,80 bpw) | Hasta 131.072 con KV q4_0 + sparse attention | Apache 2.0 | Pensado para chats largos |
| Muse-Glimmer-1.5-30B-TQX (TQX_XS) | 27,91B | 10,99 GiB (3,39 bpw) | Hasta 65.536 con KV por defecto | Apache 2.0 | El mas pequeno; consume 13.300 MiB en 12 GB limitado |
| UD-IQ3_XXS | no disponible | 1,23 GiB mayor que TQX_XS | no disponible | no disponible | 158/164 en HumanEval+; mas cercano al original |
| GSQ-RCO IQ3_S | no disponible | no disponible | no disponible | no disponible | 156/164 en HumanEval+ |
| Muse-Glimmer-1.5-30B-TQ (TQ_XS) | 27,91B | no disponible | no disponible | Apache 2.0 (presuntamente) | Menos fiel al original que TQX_XS pero mas rapido en codigo, matematicas y resumenes en RTX 5060 Ti |

## Limitaciones y advertencias

- **Idiomas**: la model card no declara lista de idiomas soportados; no se puede garantizar rendimiento fuera del idioma de entrenamiento del modelo base.
- **Alucinacion**: no hay evaluaciones de fidelidad factica ni de resistencia a alucinacion mas alla de HumanEval+ y velocidad.
- **Atencion dispersa**: es una aproximacion; el propio autor avisa de que el texto generado puede diferir del modo normal y que no conviene usarla en chats cortos (4 % mas lenta a 59.000 tokens en RTX 3090).
- **Drafter**: con `--context 65536` en 16 GB, TQX_M abandona la decodificacion especulativa a partir de ~57.000 tokens, cayendo a 27 tokens/s.
- **Hardware**: no funciona en Mac; requiere GPU NVIDIA. Ninguna variante cabe en 12 GB.
- **Diferencia TQX_XS vs TQ_XS**: TQX_XS es mas fiel al original pero mas lenta que TQ_XS en codigo, matematicas y resumenes en RTX 5060 Ti.
- **Evaluaciones**: todos los benchmarks y velocidades son ejecuciones propias del autor, no entradas verificadas en la tabla QuantMark.
- **Licencia**: Apache 2.0 mas la politica de uso del modelo base Muse-Glimmer-1.5-30B; conviene revisar esa politica antes de produccion comercial.
- **Indexer**: los pesos de atencion dispersa provienen de tamanekokoro/Muse-Glimmer-1.5-30B-QSA-Indexer, tambien Apache 2.0; hay que respetar esa atribucion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/YTan2000/Muse-Glimmer-1.5-30B-TQX
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Cuantizacion previa TQ_XS: https://huggingface.co/YTan2000/Muse-Glimmer-1.5-30B-TQ
- Indexer de atencion dispersa: https://huggingface.co/tamanekokoro/Muse-Glimmer-1.5-30B-QSA-Indexer
- Motor tqLLM: https://tqllm.com
- Script de instalacion: https://tqllm.com/install.sh

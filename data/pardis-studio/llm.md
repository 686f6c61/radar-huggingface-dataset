# pardis-studio/llm

## Resumen

`pardis-studio/llm` es un repositorio de manifiestos y plantillas de cuantizacion GGUF publicado por Pardis Studio, orientado a cargas de trabajo de traduccion automatica y LLM en CPU. No contiene pesos propios: actua como indice versionado (`catalog.json` y ficheros `manifest.json`) que referencia directamente los GGUF upstream de modelos como TranslateGemma 4B IT mediante commit y SHA-256 fijados, con el objetivo de respetar las licencias de origen.

El modelo principal referenciado es TranslateGemma 4B IT de Google, un modelo de traduccion multilingue con 4B parametros en formato GGUF, pensado para inferencia en CPU y entornos con poca memoria (VPS de hasta 3,1 GiB en la cuantizacion por defecto `Q4_K_M`). El repositorio incluye benchmarks propios de calidad de traduccion (chrF++ en el par EN<->FA) y de rendimiento (tok/s en configuraciones de 1 y 4 hilos), lo que permite elegir la cuantizacion en funcion de la restriccion de memoria y la calidad exigida.

Su relevancia actual radica en que ofrece una via reproducible y ligera para desplegar traduccion persa-ingles en hardware modesto, con cuantizaciones verificadas y descartando explicitamente aquellas que no superan el umbral de calidad bilingue (por ejemplo, `Q2_K`, con -8,29 chrF++).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base TranslateGemma 4B IT; detalles de arquitectura no especificados en la informacion proporcionada) |
| Parametros totales | 4B (segun el nombre del modelo referenciado, TranslateGemma 4B IT) |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, IQ4_NL, Q4_K_S, Q5_K_S, Q5_K_M, Q6_K, Q8_0, BF16, F16 (Q2_K excluida por fallar el control de calidad EN<->FA) |
| Idiomas soportados | Ingles y persa (EN<->FA) como par principal verificado; multilingue segun TranslateGemma (lista completa no disponible) |
| Licencia | other (Gemma Terms of Use para los pesos upstream; el repositorio de manifiestos usa licencia "other") |
| Formato de pesos | GGUF (referenciados por enlace fijado a commit y SHA-256, no redistribuidos) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base TranslateGemma 4B IT (tipo de transformer, numero de capas, atencion, etc.). Lo que si se documenta es el formato de distribucion: pesos GGUF cuantizados en una matriz de variantes que cubren desde `Q3_K_S` (1,80 GiB) hasta `BF16`/`F16` (7,23 GiB), con `Q4_K_M` (2,32 GiB) marcada como cuantizacion por defecto.

El repositorio no entrena ni ajusta modelos; su aportacion tecnica es la verificacion de cuantizaciones mediante un control de calidad bilingue EN<->FA medido en chrF++, y la publicacion de manifiestos con commit y SHA-256 fijados para garantizar reproducibilidad. Se excluye explicitamente `Q2_K` por degradar la calidad en -8,29 chrF++ respecto al umbral establecido. No se dispone de informacion sobre datos de entrenamiento, tokens, RLHF/DPO ni innovaciones tecnicas del modelo base.

## Capacidades

- Traduccion automatica EN<->FA y multilingue (pipeline declarado: `translation`).
- Inferencia en CPU optimizada mediante cuantizacion GGUF (etiquetas `cpu-inference`, `quantized`).
- Ejecucion en entornos con memoria reducida: la cuantizacion por defecto cabe en un VPS de hasta 3,1 GiB.
- Procesamiento de ficheros de subtitulos (ejemplo `subs.srt` en el quickstart) con seleccion de hilos (`--threads`).
- Gestion de modelos mediante CLI `pardis-studio` y un `catalog.json` legible por maquina.
- Soporte de plantillas `Pardisfile` para flujos de trabajo de LLM y traduccion.
- No se documentan capacidades de tool calling, agentes, vision, audio ni modo de razonamiento en la informacion disponible.

## Casos de uso

- Traduccion de subtitulos EN->FA en local: el modelo puede traducir ficheros `.srt` directamente desde la CLI (`pardis-studio translate --input subs.srt --target fa`), lo que resulta adecuado para creadores de contenido que necesitan subtitulos en persa sin depender de servicios en la nube.
- Despliegue en VPS de bajo coste: con `Q4_K_M` (2,32 GiB) el modelo cabe en servidores de hasta 3,1 GiB de RAM, permitiendo ofrecer traduccion EN<->FA como API ligera en infraestructura economica.
- Traduccion por lotes en CPU multinucleo: la variante `Q4_K_M` alcanza 42,59 tok/s en configuracion 4x1 hilo, adecuada para procesar volumenes moderados de texto en servidores sin GPU.
- Seleccion adaptativa de cuantizacion en pipelines: el `catalog.json` permite a herramientas automatizadas elegir la cuantizacion segun presupuesto de memoria y calidad objetivo (por ejemplo, `Q3_K_M` con 41,78 chrF++ en 1,95 GiB frente a `Q5_K_M` con 42,51 chrF++ en 2,64 GiB).
- Traduccion de documentacion tecnica EN<->FA: el par EN<->FA esta verificado con metricas chrF++ superiores a 40 en la mayoria de cuantizaciones, lo que lo hace util para localizar manuales y guias al persa.
- Reproducibilidad en entornos regulados: al fijar commit y SHA-256 de cada GGUF upstream, el repositorio facilita auditorias de cadena de suministro en despliegues que exigen trazabilidad de artefactos.
- Integracion en aplicaciones de escritorio con gestor de modelos: el `catalog.json` esta pensado para el CLI `pardis-studio` y un futuro gestor grafico, lo que permite empaquetar traduccion offline en herramientas de usuario final.

## Benchmarks y rendimiento

Datos de calidad de traduccion (chrF++ EN<->FA) y rendimiento (tok/s) publicados en el repositorio:

| Cuantizacion | Tamano (GiB) | chrF++ EN<->FA | Rendimiento | Notas |
|---|---:|---:|---|---|
| Q3_K_S | 1,80 | 40,66 | no disponible | Ultra-compacta |
| Q3_K_M | 1,95 | 41,78 | no disponible | Ultra-compacta |
| Q3_K_L | 2,08 | 41,36 | no disponible | Ultra-compacta |
| IQ4_XS | 2,12 | 40,35 | no disponible | Compacta |
| IQ4_NL | 2,20 | 41,28 | 7,99 tok/s (1 hilo) | Compacta |
| Q4_K_S | 2,21 | 42,37 | 12,14 tok/s (1 hilo), pico 48,27 tok/s (4x1 hilo) | Rapida |
| Q4_K_M | 2,32 | no disponible | 12,85 tok/s (1 hilo, 1,30x vs llama.cpp), 42,59 tok/s (4x1 hilo) | Por defecto; cabe en VPS <=3,1 GiB |
| Q5_K_S | 2,57 | 41,90 | no disponible | Estandar |
| Q5_K_M | 2,64 | 42,51 | no disponible | Alta calidad |
| Q6_K | 2,97 | pico 42,69 | 8,68 tok/s (1 hilo) | Alta calidad |
| Q8_0 | 3,85 | 41,91 | no disponible | Referencia servidor; supera el limite de 3,1 GiB para edge |
| BF16 | 7,23 | 42,17 | no disponible | Referencia |
| F16 | 7,23 | 42,17 | no disponible | Referencia |
| Q2_K | no disponible | -8,29 respecto al umbral | no disponible | Excluida por fallar el control de calidad EN<->FA |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: desde 1,80 GiB (`Q3_K_S`) hasta 7,23 GiB (`BF16`/`F16`); la cuantizacion por defecto `Q4_K_M` ocupa 2,32 GiB y cabe en VPS de hasta 3,1 GiB.
- GPU recomendadas: no se especifican; el repositorio esta orientado a inferencia en CPU (`cpu-inference`).
- Compatibilidad con GPU de consumo: no disponible (no se documenta despliegue en RTX 4090 u otras consumer GPU).
- Opciones de despliegue: CLI `pardis-studio` (con `--threads` para paralelismo en CPU); el formato GGUF es compatible con llama.cpp, aunque el repositorio cita comparativas frente a llama.cpp (1,30x en `Q4_K_M` a 1 hilo).
- Latencia y throughput: 12,85 tok/s con 1 hilo en `Q4_K_M` (1,30x frente a llama.cpp); 42,59 tok/s en 4x1 hilo; pico de 48,27 tok/s en `Q4_K_S` con 4x1 hilo; 7,99 tok/s en `IQ4_NL` a 1 hilo; 8,68 tok/s en `Q6_K` a 1 hilo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calidad traduccion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TranslateGemma 4B IT (referenciado por este repo) | 4B | no disponible | chrF++ EN<->FA ~40-42,7 segun cuantizacion | Gemma Terms of Use | GGUF en repos upstream fijados |
| `pardis-studio/llm` (este repositorio) | No es un modelo; manifiestos de 4B | no disponible | Heredada del modelo referenciado | other (manifiestos) | Hugging Face, 0 descargas, 0 likes |
| Alternativas de traduccion EN<->FA de tamano similar | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de informacion sobre modelos comparables adicionales en la informacion proporcionada.

## Limitaciones y advertencias

- El repositorio no redistribuye pesos: los GGUF se descargan de repositorios upstream, por lo que la disponibilidad depende de terceros y de los commits fijados.
- La licencia "other" del repositorio y las Gemma Terms of Use de los pesos upstream imponen restricciones que deben revisarse antes de uso comercial.
- La cuantizacion `Q2_K` esta excluida por degradar la calidad EN<->FA en -8,29 chrF++; no debe usarse.
- La calidad de traduccion verificada se limita al par EN<->FA; el rendimiento en otros idiomas no esta documentado.
- No hay datos de contexto maximo, sesgos, tasa de alucinacion ni comportamiento en dominios especializados.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin senales de adopcion comunitaria.
- La fecha de creacion indicada (2026-12-20) es posterior a la fecha actual; debe verificarse la integridad del repositorio.
- No se documentan capacidades de tool calling, agentes ni vision, por lo que no es adecuado para esos casos de uso.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/pardis-studio/llm
- Motor y codigo fuente: https://github.com/pardis-studio
- Modelo upstream TranslateGemma 4B IT: https://huggingface.co/google/translategemma-4b-it
- GGUF upstream (mradermacher): https://huggingface.co/mradermacher/translategemma-4b-it-GGUF
- GGUF upstream i1 (mradermacher): https://huggingface.co/mradermacher/translategemma-4b-it-i1-GGUF
- GGUF upstream BF16 (tatsuyaaaaaaa): https://huggingface.co/tatsuyaaaaaaa/translategemma-4b-it-gguf

# pardis-studio/nlp

## Resumen

`pardis-studio/nlp` es un repositorio de Hugging Face publicado por Pardis Studio que empaqueta y cuantiza modelos de clasificación de texto en persa (farsi) bajo el nombre `Laya-FA`. El modelo principal, `laya-fa/`, es un clasificador de intención para soporte al cliente, derivado del modelo upstream `mmahdi-sz/Laya-fa-universal-support` con licencia MIT. El repositorio no contiene pesos en formatos estándar (safetensors, GGUF), sino bundles propietarios `PRDS0001` (`.prds`) con páginas alineadas a 4 KiB y 64 bytes, pensados para `mmap` de solo lectura, paneles SIMD pre-empaquetados y arenas estáticas `PLAN0001` incrustadas.

La propuesta de valor es el rendimiento en CPU: el autor reporta 2,28x de velocidad frente a PyTorch (1x8) en bf16, 19,43 ítems/s en configuración 8x1, 684 MiB de RSS pico y 0/400 cambios de ganador en una comparación de calidad. La cuantización `q8_0` alcanza 21,92 ítems/s en 8x1, mientras que `q4_0` quedó excluida por no superar el control de calidad. El repositorio ocupa 2,6 GB e incluye tres variantes de pesos (bf16, f32 y q8_0), tokenizador en dos formatos y un esquema de categorías.

Es relevante ahora como ejemplo de empaquetado optimizado para inferencia en CPU de modelos de PLN en persa, un idioma con menor cobertura de herramientas que el inglés. La integración se realiza mediante la CLI `pardis-studio` y un índice legible por máquina (`catalog.json`), orientado a un gestor de modelos con interfaz gráfica en desarrollo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (clasificador de texto; arquitectura base no especificada) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bf16 (por defecto), f32 (referencia), q8_0 (rápida); q4_0 excluida por control de calidad |
| Idiomas soportados | persa (farsi) |
| Licencia | MIT |
| Formato de pesos | PRDS0001 (`.prds`), con arenas estáticas PLAN0001; tokenizador en `tokenizer.json` y `tokenizer.asmtok` |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo subyacente: no se especifica si es un transformer encoder, su número de capas, dimensión oculta ni cabezas de atención. Lo que sí se documenta es el formato de contenedor: `PRDS0001` (`.prds`), un formato propietario de Pardis Studio con alineación de página de 64 bytes y 4 KiB, `mmap` de solo lectura, paneles SIMD pre-empaquetados, `SHA-256` incrustado y arenas estáticas `PLAN0001`. Cada subdirectorio de modelo incluye su propio `LICENSE` y `manifest.json` que enlaza al repositorio upstream fijado y a su revisión exacta.

El modelo `Laya-FA` se deriva de `mmahdi-sz/Laya-fa-universal-support` (MIT) y está orientado a clasificación de intención en soporte al cliente en persa. No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de ajuste como RLHF o DPO. La innovación técnica destacable es el propio formato de empaquetado y cuantización: el autor reporta una aceleración de 2,28x frente a PyTorch en CPU para bf16, con 0/400 cambios de ganador en la comparación de calidad, y una alternativa `q8_0` más rápida (21,92 ítems/s en 8x1) que mantiene la calidad. La variante `q4_0` fue descartada explícitamente por no pasar el control de calidad.

## Capacidades

- Clasificación de texto en persa, específicamente clasificación de intención para soporte al cliente (`Laya-FA`).
- Salida estructurada mediante un esquema de categorías (`category.json`).
- Inferencia optimizada en CPU con `mmap` de solo lectura y paneles SIMD pre-empaquetados.
- Cuantización seleccionable por rendimiento: bf16 por defecto, f32 como referencia, q8_0 como opción rápida.
- Tokenizador propio en dos formatos (`tokenizer.json` y `tokenizer.asmtok`).
- No se documentan capacidades de generación de texto, razonamiento, código, matemáticas, visión, tool calling ni modo de pensamiento.

## Casos de uso

- Clasificación de intenciones en atención al cliente en persa: el modelo asigna una categoría a cada mensaje entrante (por ejemplo, «پول زدم حسابم شارژ نشده», un aviso de recarga no aplicada) usando `category.json` como esquema, lo que permite enrutar tickets a equipos especializados sin depender de GPU.
- Despliegue en servidores sin GPU: con 684 MiB de RSS pico en bf16 y 21,92 ítems/s en q8_0 (8x1), es adecuado para entornos de CPU modestos donde no hay aceleración hardware disponible.
- Procesamiento por lotes de grandes volúmenes de mensajes: el formato `PRDS0001` con `mmap` de solo lectura y paneles SIMD pre-empaquetados reduce la sobrecarga de carga y permite paralelizar con hilos (`--threads 4` en el ejemplo de la CLI).
- Integración en pipelines de análisis de opinión o moderación en persa: al ser un clasificador de texto con salida por categorías, puede encadenarse aguas arriba de sistemas de analítica o alertas.
- Evaluación de calidad y comparación de cuantizaciones: las variantes bf16, f32 y q8_0 permiten medir el impacto de la cuantización en precisión y latencia antes de fijar una configuración de producción.
- Gestión de modelos mediante CLI o futuro gestor gráfico: el índice `catalog.json` y la CLI `pardis-studio` facilitan la selección y descarga de bundles verificados por `SHA-256`.

## Benchmarks y rendimiento

Los únicos datos de rendimiento publicados en la información disponible son los del autor para `Laya-FA` en CPU:

| Metrica | Valor |
|---|---|
| Aceleracion bf16 vs PyTorch (1x8) | 2,28x |
| Throughput bf16 (8x1) | 19,43 items/s |
| Throughput q8_0 (8x1) | 21,92 items/s |
| Cambios de ganador en calidad | 0/400 |
| RSS pico (bf16) | 684 MiB |
| q4_0 | excluida (no supera el control de calidad) |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, F1, accuracy) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica; el modelo está orientado a inferencia en CPU.
- GPU recomendadas: no disponibles; el repositorio no documenta requisitos de GPU.
- Cabe en consumer GPU: no disponible (el foco declarado es CPU).
- Opciones de despliegue: CLI `pardis-studio` (`pardis-studio classify --model ... --tokenizer ... --schema ... --text ... --threads N`); no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: 19,43 ítems/s en bf16 (8x1) y 21,92 ítems/s en q8_0 (8x1); 2,28x frente a PyTorch en bf16 (1x8); 684 MiB de RSS pico.
- Tamaño de los artefactos: `laya-fa-bf16.prds` 615,6 MiB; `laya-fa-f32.prds` 1228,0 MiB; `laya-fa-q8_0.prds` 511,8 MiB; tokenizadores de 32,8 y 45,9 MiB; repositorio total de 2,6 GB.

## Comparativa con modelos similares

No se dispone de datos suficientes para una comparativa cuantitativa con alternativas de la misma categoría. La información proporcionada no incluye benchmarks frente a otros clasificadores de intención en persa ni frente a modelos multilingües de clasificación de texto.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| pardis-studio/nlp (Laya-FA) | no disponible | no disponible | 19,43 items/s bf16 CPU (8x1) | MIT | Hugging Face, formato PRDS0001 |
| mmahdi-sz/Laya-fa-universal-support | no disponible | no disponible | no disponible | MIT | Hugging Face (upstream) |
| Alternativas de clasificacion en persa | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; al ser un clasificador de intención entrenado para soporte al cliente en persa, puede degradarse en dominios o registros distintos.
- Riesgo de alucinación: no aplica en sentido generativo, pero sí existe riesgo de clasificación errónea en entradas ambiguas o fuera de distribución.
- Limitaciones de contexto o idioma: el modelo está orientado exclusivamente a persa; no se documenta la longitud máxima de entrada.
- Restricciones de licencia: licencia MIT, que permite uso comercial con atribución; cada subdirectorio incluye su propio `LICENSE` y `manifest.json` con la revisión upstream fijada, por lo que conviene verificar la licencia del modelo upstream antes de redistribuir.
- Formato propietario: los pesos solo se distribuyen en `PRDS0001`, no en safetensors ni GGUF, lo que obliga a usar la CLI o librería `pardis-studio`; no hay integración documentada con ecosistemas estándar como vLLM, llama.cpp u Ollama.
- La cuantización `q4_0` está excluida por fallar el control de calidad; no debe usarse en producción aunque aparezca en otras distribuciones.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y la librería `pardis-studio` es poco común; conviene validar el soporte y la madurez del ecosistema antes de adoptarlo.
- No hay información sobre el número de parámetros, la arquitectura base ni el contexto, lo que dificulta estimar el comportamiento fuera de los casos reportados.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/pardis-studio/nlp
- Motor y código fuente: https://github.com/pardis-studio
- Modelo upstream: https://huggingface.co/mmahdi-sz/Laya-fa-universal-support
- Índice legible por máquina: `catalog.json` (en el repositorio)

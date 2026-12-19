# strata-engine/NemoChonk-Nano-95B-A7B-Preview-Strata

## Resumen

NemoChonk-Nano-95B-A7B-Preview-Strata es un paquete de pesos cuantizados del modelo Mistral NemoChonk Nano 95B-A7B Preview, empaquetado por strata-engine para su uso con el motor de inferencia local Strata. El modelo base es un transformer de arquitectura Mixture of Experts (MoE) con 95.200 millones de parametros totales, de los cuales 6.700 millones se activan por token, lo que permite ejecutar un modelo de gran escala en hardware de consumo.

El paquete se distribuye en dos variantes de cuantizacion (Ultra y Compact) mas dos archivos opcionales: un borrador MTP (Multi-Token Prediction) para decodificacion especulativa y un modulo de vision para entrada de imagenes. Strata gestiona la memoria distribuida entre VRAM y RAM del sistema, cacheando los expertos activos en la GPU y el resto en memoria del sistema o disco.

Es relevante porque demuestra que un modelo MoE de casi 100.000 millones de parametros puede ejecutarse en tarjetas graficas de consumo desde 10 GB de VRAM, con un contexto de hasta 1.048.576 tokens y soporte multimodal opcional, todo bajo la licencia Mistral 5 Ecosystem Open Weight.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (MoE) |
| Parametros totales | 95,2B |
| Parametros activos | 6,7B por token |
| Longitud de contexto | Hasta 1.048.576 tokens (por defecto 131.072 en Strata; 32.768 a 65.536 en GPU de 12-16 GB) |
| Tipos de cuantizacion | Ultra: ~4,26 bits por parametro (expertos ruteados a 4,02 bpw); Compact: ~3,21 bits por parametro (expertos ruteados a 2,92 bpw); router a 16 bpw; matrices densas a 8,66 bpw; BF16 en componentes selectos |
| Idiomas soportados | Aproximadamente 50 (segun Mistral) |
| Licencia | mistral-5-ecosystem-open-weight-license |
| Formato de pesos | `.strata` (formato propietario del motor Strata); tamano del repo 91,7 GB |

## Arquitectura y entrenamiento

El modelo base, Mistral NemoChonk Nano 95B-A7B Preview, emplea una arquitectura Mixture of Experts con 95,2B de parametros totales y 6,7B activos por token. La model card del paquete Strata no detalla la composicion del dataset de entrenamiento, el numero de tokens vistos ni si se aplicaron tecnicas de RLHF o DPO; esos datos no estan disponibles en la informacion proporcionada.

La innovacion tecnica principal del paquete es la gestion de memoria de Strata: los expertos ruteados se almacenan con cuantizacion agresiva (4,02 bpw en Ultra, 2,92 bpw en Compact) mientras que el router se mantiene a 16 bits y las matrices densas (atencion, expert compartido, embeddings, cabeza de salida) a 8,19-8,66 bpw o BF16. El archivo opcional DMTP5 extiende la cabeza MTP original de 3 tokens a 5 pasos para decodificacion especulativa, con paridad greedy del 100% respecto a la inferencia sin borrador y una aceptacion media de 1,78 tokens por verificacion. El archivo Vision anade soporte de entrada de imagenes.

## Capacidades

- Generacion de texto y razonamiento con niveles de esfuerzo configurables: low, high (por defecto) y max.
- Decodificacion especulativa mediante el archivo opcional DMTP5 (cabeza MTP extendida a 5 pasos).
- Entrada multimodal de imagen-texto mediante el archivo opcional Vision.
- Contexto extensible hasta 1.048.576 tokens, con ajuste automatico segun la VRAM disponible.
- Soporte multilingue de aproximadamente 50 idiomas segun Mistral.
- Muestreo recomendado por Mistral: `temperature=1.0`, `top_p=1.0`, `min_p=0.005`.
- Soporte de tool calling, function calling y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades de codigo, matematicas y agentes: no disponibles en la informacion proporcionada.

## Casos de uso

- Procesamiento de documentos extensos: gracias a su contexto de hasta 1.048.576 tokens, el modelo puede analizar libros completos, expedientes legales o repositorios de codigo en una sola pasada sin fragmentacion, manteniendo coherencia entre secciones distantes.
- Analisis de imagenes con el archivo Vision: el pipeline image-text-to-text permite extraer informacion de capturas, diagramas o documentos escaneados y generar descripciones o respuestas sobre ellos, integrandose en flujos de digitalizacion.
- Asistente local en estaciones de trabajo: con el pack Compact (10 GB de VRAM minimos y 32 GB de RAM), el modelo puede ejecutarse en un portatil o sobremesa con GPU de gama media, ofreciendo un asistente de razonamiento sin dependencia de la nube.
- Generacion de texto de alta calidad con esfuerzo de razonamiento ajustable: el parametro de esfuerzo (low/high/max) permite equilibrar latencia y profundidad segun la tarea, desde respuestas rapidas hasta analisis complejos.
- Investigacion y experimentacion con modelos MoE a gran escala: investigadores sin acceso a clusters pueden reproducir experimentos con un modelo de 95,2B parametros en hardware consumer, evaluando tecnicas de cuantizacion y decodificacion especulativa.
- Despliegue de inferencia acelerada con borrador MTP: el archivo DMTP5 permite reducir la latencia de generacion manteniendo paridad greedy exacta, adecuado para aplicaciones interactivas donde la velocidad de respuesta es critica.
- Evaluacion comparativa de cuantizaciones: las metricas de calidad publicadas (KLD y top-1 frente al modelo original) permiten a desarrolladores elegir entre Ultra y Compact segun sus requisitos de fidelidad y memoria.

## Benchmarks y rendimiento

La model card proporciona metricas de calidad de cuantizacion frente al modelo original como referencia, evaluadas con teacher-forcing sobre `Golden-36` (5.760 tokens puntuados) y el vocabulario Tekken completo de 262.144 tokens:

| Pack | Tokens puntuados | KLD media | Top-1 | Top-5 | Flips de alta confianza |
|---|---:|---:|---:|---:|---:|
| Ultra | 5.760 | 0,0097 | 98,25% | 99,90% | 0,00% (0 / 3.274) |
| Compact | 5.760 | 0,0418 | 94,58% | 99,74% | 0,09% (3 / 3.274) |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Las cifras de velocidad (tokens por segundo de respuesta y lectura de prompt) para RTX 5090, RTX PRO 6000, R9700, Strix Halo y Apple M5 Max aparecen como TBD en la model card.

## Requisitos de hardware

- VRAM minima: 10 GB para ambos packs (Compact y Ultra).
- RAM del sistema: 32 GB para Compact; 48 GB para Ultra.
- Configuracion recomendada: 12 GB de VRAM + 32 GB de RAM para Compact; 16 GB o mas de VRAM + 48 GB de RAM para Ultra.
- GPU de referencia mencionadas en los benchmarks pendientes: RTX 5090, RTX PRO 6000, RTX 4090, R9700, Strix Halo y Apple M5 Max.
- Cabe en GPU consumer: si, desde 10 GB de VRAM (por ejemplo, RTX 4090 o tarjetas de 12-16 GB), con cache de expertos en RAM del sistema.
- Opciones de despliegue: motor Strata 0.2.35 o superior (aplicacion de escritorio para Windows, Linux y Mac, o instalacion por terminal). No se mencionan vLLM, llama.cpp, Ollama ni TGI para el formato `.strata`.
- Latencia y throughput: no disponibles (tabla de velocidad con valores TBD). Se conoce que el borrador DMTP-5 + LiteTree logra paridad greedy del 100% con aceptacion media de 1,78 tokens por verificacion.

## Comparativa con modelos similares

No se dispone de datos de comparacion directa con modelos alternativos en la informacion proporcionada. Como referencia estructural, el modelo base Mistral NemoChonk Nano 95B-A7B Preview es el punto de comparacion natural, del que este paquete es una cuantizacion. No se han encontrado en la busqueda web cifras de rendimiento de modelos comparables de la misma categoria (MoE de ~95B con ~7B activos) que permitan una tabla comparativa rigurosa.

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos del modelo base; deben asumirse los sesgos tipicos de modelos entrenados con datos web a gran escala.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; el modelo es de tipo generativo y no se han publicado evaluaciones de fidelidad factual.
- La cuantizacion Compact introduce divergencias medibles respecto al original: KLD media de 0,0418 y 0,09% de flips de alta confianza (3 de 3.274 tokens), frente a 0,00% en Ultra.
- El contexto maximo de 1.048.576 tokens se reduce automaticamente en GPU con poca memoria (32.768 a 65.536 tokens en tarjetas de 12-16 GB), por lo que el contexto completo requiere hardware con suficiente VRAM y RAM.
- La licencia mistral-5-ecosystem-open-weight-license impone condiciones especificas de uso comercial que deben revisarse en el archivo LICENSE.md antes de desplegar en produccion.
- El formato `.strata` es propietario del motor Strata; no es directamente compatible con otros runtimes de inferencia (vLLM, llama.cpp, Ollama, TGI).
- Requiere Strata 0.2.35 o superior; versiones anteriores no soportan estos packs.
- El soporte de imagenes y de decodificacion especulativa depende de archivos opcionales adicionales (Vision y DMTP5) que deben descargarse por separado.
- Los datos de velocidad por GPU estan pendientes (TBD), por lo que no es posible estimar latencia o throughput reales en produccion a partir de la informacion disponible.
- El repositorio tiene 0 descargas y 1 like en el momento de la consulta, lo que indica un despliegue muy reciente y poca validacion comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/strata-engine/NemoChonk-Nano-95B-A7B-Preview-Strata
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Repositorio GitHub de Strata: https://github.com/Niko1221/Strata
- Releases de Strata: https://github.com/Niko1221/Strata/releases
- Pagina de descarga de Strata: https://www.stratat.com/en/download
- Sitio web de Strata: https://www.stratat.com/en

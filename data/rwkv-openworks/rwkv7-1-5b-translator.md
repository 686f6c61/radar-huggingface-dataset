# RWKV-OpenWorks/RWKV7-1.5B-Translator

## Resumen

RWKV7-1.5B-Translator es un modelo de traduccion automatica especializado desarrollado por RWKV-OpenWorks, derivado por fine-tuning del modelo base BlinkDL/rwkv7-g1. Emplea una arquitectura de RNN lineal pura (RWKV-7 G1n) con 1.527.668.736 parametros, lo que elimina el crecimiento de memoria del KV-cache y permite decodificacion nativa con CUDA Graph. Esta orientado a traduccion paralela entre ingles, chino y japones (EN ↔ ZH y JA → ZH).

Su relevancia radica en que combina un modelo de 1,5B parametros con cuantizacion W8A16 que ocupa solo 1,60 GiB en disco y 2,38 GiB de VRAM residente, superando en calidad media (COMET-22 de 84,68 sobre 6.231 frases) a transformers de 1,5B a 3B parametros como Qwen2.5-1.5B-Instruct o NLLB-200-1.3B, con un throughput de batch entre 5 y 8 veces superior en una sola GPU. Ademas, conserva marcadores placeholder `<xN/>`, LaTeX y glosarios, lo que lo hace adecuado para traduccion web y de documentacion tecnica sin romper el DOM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RWKV-7 G1n (RNN lineal pura) |
| Parametros totales | 1.527.668.736 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | W8A16 (peso Int8 por fila + escala FP16) |
| Idiomas soportados | en, zh, ja |
| Licencia | apache-2.0 |
| Formato de pesos | .w8a16.rwkvq (formato propietario para rwkv_lighting_cuda) |

## Arquitectura y entrenamiento

El modelo se basa en RWKV-7 G1n, una arquitectura de RNN lineal pura que sustituye la atencion cuadratica por recurrencia lineal, con lo que la memoria de estado es constante independiente de la longitud de la secuencia (sin KV-cache creciente) y se beneficia de CUDA Graph para decodificacion nativa. El checkpoint publicado es un fine-tuning del modelo BlinkDL/rwkv7-g1, entrenado especificamente para traduccion paralela EN ↔ ZH y JA → ZH, y exportado en cuantizacion W8A16 mediante el pipeline de entrenamiento WSD en C++/CUDA del repositorio asociado.

La informacion disponible no detalla el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplico RLHF o DPO. Si se documenta que el entrenamiento incluyo explicitamente marcadores inline HTML/KaTeX/codigo `<xN/>`, prefijos de glosario con `Glossary: src=tgt` y ventanas multi-turno de contexto en japones (`Context:`), lo que explica su rendimiento en dominios web, STEM y ACG. El formato de prompt de inferencia espera etiquetas de idioma (`English`, `Chinese`, `Japanese`), secuencia de parada `\n\n` y un prefijo opcional de glosario.

## Capacidades

- Traduccion automatica paralela EN → ZH, JA → ZH y ZH → EN (el pipeline declarado es `translation`; el titulo de la model card menciona `EN ↔ ZH` y `JA → ZH`).
- Conservacion de marcadores inline `<x1/>..<xN/>` (HTML, KaTeX, codigo) sin romper el DOM de la pagina origen.
- Soporte de glosarios mediante prefijo `Glossary: term1=译名1; term2=译名2` para forzar terminologia en la salida.
- Traduccion con contexto multi-turno en japones mediante ventanas `Context:`.
- Especializacion en dominios WebSTEM (LaTeX y marcadores web) y ACG / Light Novel / Galgame en JA → ZH.
- No se documentan capacidades de tool calling, function calling, agentes, vision, audio ni modo de razonamiento extendido.

## Casos de uso

- Extension de navegador para traduccion in-situ: integracion en Chrome/Edge (Python y gateway universal incluidos en el repo asociado) traduciendo paginas EN o JA a ZH sin romper HTML/KaTeX gracias al entrenamiento con marcadores `<xN/>`.
- Traduccion de documentacion tecnica y articulos STEM: el modelo conserva formulas LaTeX y marcadores de codigo, con prefijo de glosario para fijar terminologia especifica del proyecto.
- Localizacion de videojuegos y novelas ligeras JA → ZH: el benchmark ACG/LN/Galgame propio (87,16 COMET-22) respalda este caso frente a modelos genericos, manejando dialogos multi-turno con ventanas `Context:`.
- Traduccion ZH → EN para soporte de contenido chino a audiencias internacionales: cubre FLORES-200 ZH → EN (86,33) y WMT23 ZH → EN (79,15).
- Procesamiento por lotes en servidor con limitaciones de VRAM: 2,38 GiB de VRAM residente y throughput 5x-8x superior a transformers de 1,5B-3B permiten servir miles de frases por GPU en una A100, H100 o incluso consumer.
- Pasarela de traduccion en pipelines de extraccion de contenido o scraping: el formato de prompt con etiquetas de idioma y secuencia de parada `\n\n` facilita el enrutado programatico por idioma y la integracion en microservicios.
- Traduccion con terminologia controlada en dominios regulados (fichas tecnicas, documentacion legal interna): el prefijo `Glossary:` obliga a usar un termino concreto en la salida.

## Benchmarks y rendimiento

| Benchmark (N frases) | RWKV-7 1.5B WSD v2 (W8A16) | Qwen2.5-1.5B-Instruct | NLLB-200-1.3B | Qwen2.5-3B-Instruct (3.1B) |
|---|---|---|---|---|
| FLORES-200 EN→ZH (1.012) | 87,25 / 33,72 | 86,69 / 28,56 | 76,86 / 20,70 | 87,20 / 30,43 |
| FLORES-200 JA→ZH (1.012) | 86,16 / 22,82 | 85,50 / 20,04 | 77,18 / 15,82 | 86,22 / 21,17 |
| WMT24 Official EN→ZH (997) | 82,72 / 33,09 | 81,19 / 27,13 | 69,38 / 20,10 | 82,24 / 29,81 |
| WMT24 Official JA→ZH (721) | 81,57 / 23,68 | 78,39 / 17,52 | 63,39 / 11,02 | 80,45 / 20,91 |
| FLORES-200 ZH→EN (1.012) | 86,33 / 31,07 | 85,90 / 27,21 | 85,67 / 30,99 | 86,44 / 30,29 |
| WMT23 Official ZH→EN (1.000) | 79,15 / 25,63 | 78,72 / 19,79 | 76,01 / 21,56 | 79,19 / 22,62 |
| WebSTEM `<xN/>+LaTeX` (277) | 87,10 / 56,16 | 85,00 / 38,80 | 77,65 / 24,84 | 85,91 / 45,40 |
| ACG / LN / Galgame JA→ZH (200) | 87,16 / 51,07 | 79,58 / 18,94 | 64,62 / 8,17 | 82,40 / 23,42 |
| Media 8 splits COMET-22 (6.231) | 84,68 | 82,62 | 73,85 | 83,76 |

Las cifras son COMET-22 / spBLEU segun la model card. No se proporcionan resultados en MMLU, HumanEval u otros benchmarks genericos porque el modelo es solo de traduccion. La evaluacion completa es reproducible desde `eval_reports/*.json` en el repositorio HF.

## Requisitos de hardware

- VRAM estimada: 2,38 GiB residentes con cuantizacion W8A16 (unica cuantizacion publicada).
- Cabe en GPU consumer: con 2,38 GiB de VRAM cabe en cualquier GPU con al menos 4 GB (RTX 3050, 3060, 4060, 4090, portatiles con dGPU), asi como en iGPU con memoria compartida si el backend lo soporta.
- GPUs de datacenter recomendadas: A100, H100, L40S, A10 para servir en batch; el throughput de batch es 5x-8x el de transformers comparables de 1,5B-3B segun el autor.
- Opciones de despliegue: `rwkv_lighting_cuda` (kernel CUDA propietario para el formato `.w8a16.rwkvq`, con CUDA Graph nativo) y la pasarela universal / extension de navegador del repositorio `w1c2j3/rwkv-translator`. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en cifras absolutas; la model card solo indica la comparativa relativa de 5x-8x de batch throughput frente a transformers.
- Disco: 1,60 GiB para el archivo de pesos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | COMET-22 medio (8 splits) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RWKV-7 1.5B Translator | 1,53B | no disponible | 84,68 | Apache-2.0 | HF (RWKV-OpenWorks) |
| Qwen2.5-1.5B-Instruct | 1,5B | no disponible en la model card | 82,62 | no disponible en la model card | HF (Qwen) |
| NLLB-200-1.3B | 1,3B | no disponible en la model card | 73,85 | no disponible en la model card | HF (Meta) |
| Qwen2.5-3B-Instruct | 3,1B | no disponible en la model card | 83,76 | no disponible en la model card | HF (Qwen) |

Nota: los valores de COMET-22 de los modelos comparados provienen de la tabla de evaluacion del propio autor en la model card; las condiciones de evaluacion son idénticas para los cuatro modelos. El contexto de los modelos comparados no se especifica en la informacion disponible.

## Limitaciones y advertencias

- Cobertura idiomatica limitada a ingles, chino y japones; no se documenta soporte para castellano ni otros idiomas.
- Es un modelo exclusivamente de traduccion: no se documentan capacidades de chat, razonamiento general, codigo ni tool calling, por lo que no debe usarse fuera de tareas de traduccion.
- Riesgo de alucinacion inherente a modelos generativos de MT; el autor no documenta tasas de error ni filtros de seguridad.
- La cuantizacion W8A16 es el unico formato publicado; no hay safetensors ni GGUF y requiere el kernel `rwkv_lighting_cuda`, lo que limita la portabilidad a backends estandar (vLLM, llama.cpp, TGI).
- No se puede decodificar con gravado/muestreo arbitrario en runners genericos; depende del formato `.rwkvq`.
- La secuencia de parada `\n\n` y el formato exacto de prompt (`Glossary:`, `English:`, `Chinese:`) son obligatorios en la practica; mal formateado degrada la calidad.
- Licencia Apache-2.0: permite uso comercial y modificaciones; debe conservarse el archivo LICENSE e incluir atribucion.
- No se documentan sesgos conocidos ni evaluaciones de seguridad.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta (recien creado el 29 de diciembre de 2026), por lo que la exposicion a produccion aun es nula.
- El aviso de la model card indica que el contenido es "academic" y "browser-extension"; el uso en produccion critica deberia validarse con el `eval_reports` reproducible del repo.

## Enlaces

- Hugging Face: https://huggingface.co/RWKV-OpenWorks/RWKV7-1.5B-Translator
- Repositorio GitHub (extension Chrome/Edge, gateway universal y trainer C++/CUDA WSD): https://github.com/w1c2j3/rwkv-translator
- Modelo base: https://huggingface.co/BlinkDL/rwkv7-g1

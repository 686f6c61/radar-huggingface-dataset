# Xylolabs/granite-docling-v2-2b-MLX-4bit

## Resumen

Granite Docling V2 2B es un modelo compacto de vision-lenguaje desarrollado por el equipo Docling de IBM, especializado en la conversion de imagenes de paginas en DocLang, un lenguaje de marcado que registra el tipo, la posicion y el orden de lectura de cada elemento junto con su contenido. Una sola generacion produce titulos, parrafos, listas, tablas con celdas combinadas y de cabecera, formulas en LaTeX, codigo, imagenes con sus pies y el texto impreso en ellas, y cabeceras y pies de pagina. El resultado puede exportarse a Markdown, HTML o JSON mediante `docling-core`.

La version aqui documentada es una cuantizacion 4-bit en formato MLX publicada por Xylolabs (1,91 GB), con el codificador de vision y los conectores mantenidos en BF16. El modelo base, `ibm-granite/granite-docling-v2-2b`, presenta una precision agrupada del 95,8 % de contenido (1 − NED) sobre 20.502 paginas de diez benchmarks, y sustituye a SmolDocling y Granite-Docling 258M. Su relevancia actual radica en que combina una precision superior a modelos del doble de tamano con una velocidad de aproximadamente 10 paginas por segundo en una H100 con vLLM y decodificacion especulativa MTP, y en que la cuantizacion 4-bit reduce el peso a 1,91 GB para entornos con memoria limitada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-lenguaje (encoder de vision + conectores + modelo de lenguaje tipo transformer) |
| Parametros totales | 2B (segun nombre del modelo; no disponible el desglose exacto) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 4-bit MLX (por debajo de 4,5 bits por peso); variantes 6-bit y 8-bit en el mismo repositorio de autor |
| Idiomas soportados | No disponibles en la ficha; la model card del modelo base destaca chino, japones, coreano, hindi, ruso, arabe y paginas mixtas chino-ingles |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (MLX, libreria `mlx`) |

## Arquitectura y entrenamiento

El modelo es un vision-lenguaje de 2B parametros que procesa una imagen de pagina completa y genera DocLang, un formato de salida estructurado que incluye para cada elemento su tipo, su caja delimitadora (bounding box) y su orden de lectura. El codificador de vision y los conectores se conservan en BF16 en esta cuantizacion, mientras que los pesos del modelo de lenguaje se cuantizan a 4 bits con MLX. El repositorio incluye benchmarks detallados (`BENCHMARKS.md`, `accuracy-by-size.csv`) con divergencia KL frente a BF16 en WikiText-2, chat y texto reservado, y una comparativa de concordancia Top-1 entre compresiones.

No se dispone en la informacion proporcionada de detalles sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO. La model card del modelo base menciona dos articulos tecnicos asociados (arXiv 2611.37727 y arXiv 2305.03393). Las innovaciones destacadas son la generacion directa de estructura y contenido en un unico paso, la capacidad de solicitar solo un tipo de elemento (por ejemplo, solo tablas o solo formulas) sin decodificar el resto, y el soporte de decodificacion especulativa MTP en vLLM, que eleva el rendimiento a unas 10 paginas por segundo en una H100 frente a 7 sin ella.

## Capacidades

- Conversion de paginas a DocLang con tipos de elemento, cajas delimitadoras y orden de lectura.
- Extraccion de titulos, parrafos, listas, tablas (incluidas celdas combinadas y de cabecera), formulas LaTeX, codigo, imagenes con pies y texto incrustado en imagenes.
- Exportacion del resultado a Markdown, HTML o JSON mediante `docling-core`.
- Prompt de filtrado para generar solo tablas, solo formulas o solo texto con cajas.
- Prompt `[<detailed>]` para anadir descripcion a las imagenes.
- Multilingue, con mejoras notables respecto a Granite-Docling 258M en chino, japones, coreano, hindi, ruso, arabe y paginas mixtas chino-ingles.
- Lectura de texto manuscrito (inferior en precision al texto impreso).
- Soporte de inferencia en Transformers, vLLM y MLX (esta cuantizacion requiere `mlx-vlm` con soporte para `granite_docling`).
- No se ha documentado soporte de tool calling, function calling ni capacidades de agente en la informacion disponible.

## Casos de uso

- Digitalizacion de archivos historicos con manuscritos: el modelo lee notas y formularios manuscritos y los exporta a Markdown o JSON, lo que permite construir corpus estructurados sin transcripcion manual.
- Extraccion de tablas financieras y tecnicas: con el prompt de tablas se obtienen celdas, cabeceras y celdas combinadas en una estructura reutilizable para hojas de calculo o bases de datos.
- Conversion de articulos cientificos a LaTeX y Markdown: recupera formulas, codigo, figuras y pies, con orden de lectura y cajas delimitadoras, para integrar en pipelines de interoperabilidad documental.
- Procesado de documentos multilingues (chino, japones, coreano, hindi, ruso, arabe): el modelo rinde por encima de la version 258M en esos idiomas, adecuado para indexacion de corpus con mezcla de idiomas.
- Despliegue en maquinas Apple Silicon: al estar en formato MLX 4-bit con 1,91 GB, cabe en un Mac con un solo chip Apple para procesar documentos en local sin GPU dedicada.
- Pipelines de ingestion de alta velocidad: integrado en vLLM con decodificacion especulativa MTP puede procesar en torno a 10 paginas por segundo en una H100, util para lotes de miles de paginas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible para esta cuantizacion. Si se conocen datos de la model card del modelo base y de la propia cuantizacion:

| Modelo | Tamano | WikiText-2 KL | Chat KL | Held-out KL | Mean KL | Top-1 | Tokens DocLang |
|---|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 4-bit (esta ficha) | 1,91 GB | 0,333407 | 0,327831 | 0,274151 | 0,311796 | 71,94 % | 70/70 |
| Xylolabs MLX 6-bit | 2,35 GB | 0,029347 | 0,067993 | 0,067129 | 0,054823 | 90,68 % | 70/70 |
| Xylolabs MLX 8-bit | 2,78 GB | 0,011059 | 0,008086 | 0,001505 | 0,006883 | 97,28 % | 70/70 |

Los datos de KL y Top-1 corresponden al modelo cuantizado frente a BF16, medidos en NVIDIA DGX Spark (GB10) con PyTorch 2.14.0+cu130 y `transformers 5.27.0`; el prompt DocLang de pagina se midio en una H200. El modelo base reporta una precision agrupada del 95,8 % de contenido (1 − NED) sobre 20.502 paginas de diez benchmarks, con la distancia de edicion reducida del 23,3 % (Granite-Docling 258M) al 4,2 %.

## Requisitos de hardware

- VRAM estimada: el archivo de pesos 4-bit ocupa 1,91 GB; con las siguientes posiciones en BF16 (codificador de vision y conectores) el consumo total de memoria sera mayor, pero no se dispone de una cifra oficial en la informacion proporcionada.
- GPU compatibles: el modelo base se ejecuta en NVIDIA H100 (unos 10 paginas/s con vLLM y decodificacion especulativa MTP; unos 7 sin ella); esta version concreta en formato MLX esta pensada para Apple Silicon.
- Cabe en GPU de consumo: si, en equipos Apple Silicon con MLX y suficiente memoria unificada; no se dispone de datos para GPUs consumer NVIDIA en esta cuantizacion.
- Opciones de despliegue: `mlx-vlm` (requerido para esta cuantizacion, con soporte `granite_docling`); el modelo base admite Hugging Face Transformers y vLLM.
- Latencia y rendimiento: rendimiento del modelo base de aproximadamente 10 paginas por segundo en una H100; no se dispone de cifras de latencia de esta cuantizacion 4-bit.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---:|---|---|---|
| Granite Docling V2 2B (base, BF16) | 2B | No disponible | 95,8 % contenido 1 − NED sobre 20.502 paginas | Apache-2.0 | Hugging Face (ibm-granite) |
| Xylolabs MLX 4-bit (esta ficha) | 2B (cuantizado) | No disponible | Media KL 0,311796; Top-1 71,94 % frente a BF16 | Apache-2.0 | Hugging Face (Xylolabs) |
| Granite-Docling 258M | 258M | No disponible | Predecesor; distancia de edicion 23,3 % | No disponible | Hugging Face (ibm-granite) |
| SmolDocling-256M | 256M | No disponible | Predecesor de la familia | No disponible | Hugging Face (docling-project) |

## Limitaciones y advertencias

- La cuantizacion 4-bit degrada la precision frente al BF16: la media de KL es 0,311796 y la concordancia Top-1 es del 71,94 %, muy por debajo de las variantes 6-bit (0,054823 y 90,68 %) y 8-bit (0,006883 y 97,28 %). La model card recomienda usarla solo en entornos con memoria limitada; para aplicaciones sensibles a precision es preferible 6-bit o 8-bit.
- El texto manuscrito se lee con menor precision que el texto impreso.
- No se dispone de informacion sobre sesgos especificos, longitud de contexto o riesgo de alucinacion en la informacion proporcionada.
- No se han documentado capacidades de tool calling, function calling ni uso como agente autonomo.
- La licencia Apache-2.0 permite uso comercial, pero debe revisarse `NOTICE` para las modificaciones introducidas por Xylolabs respecto al modelo base.
- El formato MLX restringe el despliegue a entornos Apple (MLX / `mlx-vlm`); para servidores NVIDIA debe usarse el modelo base en otro formato.

## Enlaces

- [Ficha de la cuantizacion en Hugging Face](https://huggingface.co/Xylolabs/granite-docling-v2-2b-MLX-4bit)
- [Modelo base ibm-granite/granite-docling-v2-2b](https://huggingface.co/ibm-granite/granite-docling-v2-2b/tree/1188de9c73d1944d15bbd03ea8691fffe9d1ac09)
- [Variante 6-bit de Xylolabs](https://huggingface.co/Xylolabs/granite-docling-v2-2b-MLX-6bit)
- [Variante 8-bit de Xylolabs](https://huggingface.co/Xylolabs/granite-docling-v2-2b-MLX-8bit)
- [Guia del Model Zoo de Xylolabs](https://modelzoo.xylolabs.com/m/granite-docling-v2-2b-mlx-4bit/)
- [Repositorio mlx-vlm de Neywa-Labs](https://github.com/Neywa-Labs/mlx-vlm)
- [Informe tecnico (arXiv 2611.37727)](https://arxiv.org/abs/2611.37727)
- [Explorador de benchmarks Docling](https://docling.ai/benchmarks)
- [Demo de Granite Docling V2](https://huggingface.co/spaces/ibm-granite/granite-docling-v2-playground)
- [Repositorio Docling](https://github.com/docling-project/docling)
- [Hermano de 500M](https://huggingface.co/ibm-granite/granite-docling-v2-500m)
- [SmolDocling-256M-preview](https://huggingface.co/docling-project/SmolDocling-256M-preview)
- [Granite-Docling 258M](https://huggingface.co/ibm-granite/granite-docling-258M)

# Suraponn/typhoon-ocr2-2b-MLX-8bit

## Resumen

Typhoon OCR V2 2B MLX 8bit es una cuantizacion en formato MLX del modelo Typhoon OCR V2 2B, un parser de documentos disenado especificamente para tailandes e ingles. El modelo original lo desarrolla Typhoon AI (SCB 10X) y esta pensado para extraer la estructura de una pagina a partir de su imagen: devuelve los elementos de maquetacion en orden de lectura, cada uno con su categoria, su bounding box y su contenido textual. Las tablas se emiten como HTML, las formulas como LaTeX y el resto del texto como Markdown. Ademas responde preguntas sobre el documento y extrae informacion clave en JSON.

Esta version concreta ha sido convertida a MLX con la libreria mlx-vlm en cuantizacion afina de 8 bits con group size 64, lo que reduce el peso de 4,45 GB (bfloat16) a 2,68 GB manteniendo practicamente la misma precision: 79,3 en MDPBench frente a 78,9 del bf16 y 79,8 del original evaluado con vLLM. El modelo cuenta con 2.213.241.664 parametros y una arquitectura de tipo qwen3_5 (vision-lenguaje), con licencia Apache 2.0 y soporte para tailandes e ingles.

Su relevancia actual radica en que ofrece un parser de documentos de alta precision en un tamano que cabe en equipos de consumo, con un formato optimizado para Apple Silicon (aunque los pesos son identicos en cualquier plataforma que soporte MLX). Es especialmente util para pipelines de digitalizacion de documentos tailandeses, un idioma con poca cobertura en modelos OCR generalistas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | qwen3_5 (vision-lenguaje, image-text-to-text) |
| Parametros totales | 2.213.241.664 (2,21 B) |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible (max_tokens de generacion recomendado: 16384) |
| Tipos de cuantizacion | 8-bit affine, group size 64 (esta version); existen bf16 y 4-bit affine group size 64 en el repositorio del autor |
| Idiomas soportados | tailandes (th), ingles (en) |
| Licencia | Apache 2.0 (sujeto a OpenTyphoon Terms and Conditions) |
| Formato de pesos | safetensors (MLX), libreria mlx |

## Arquitectura y entrenamiento

El modelo es un transformer multimodal de tipo vision-lenguaje basado en la familia qwen3_5, segun la etiqueta de arquitectura del repositorio. Procesa imagenes de pagina y genera una salida estructurada en JSON con los elementos de maquetacion. El modelo original fue entrenado por Typhoon AI; los detalles completos de entrenamiento, composicion del dataset y numero de tokens se encuentran en la model card principal y en el informe tecnico (arXiv:2611.27494), no en esta ficha de cuantizacion.

La innovacion principal de esta version es la conversion a MLX con cuantizacion afina de 8 bits y group size 64 mediante mlx-vlm, que preserva la precision casi intacta respecto a bf16. El modelo soporta un modo de razonamiento (thinking) que, segun las recomendaciones del autor, debe mantenerse desactivado para esta tarea. El prompt de extraccion es fijo y fue parte del entrenamiento: incluye categorias de maquetacion predefinidas (header, title, text, figure, table, formula, figure_caption, table_caption, formula_caption, figure_footnote, table_footnote, page_footnote, footer) y reglas de formato por categoria.

## Capacidades

- Extraccion de maquetacion de paginas completas: devuelve bounding box, categoria y texto de cada elemento en orden de lectura.
- Conversion de tablas a HTML y de formulas a LaTeX; el resto de texto se emite en Markdown.
- Respuesta a preguntas sobre el contenido de un documento.
- Extraccion de informacion clave en formato JSON estructurado.
- Procesamiento de documentos digitales y fotografias de paginas.
- Soporte bilingue tailandes-ingles.
- Capacidad de conversacion multi-turno (tag conversational).
- Modo thinking disponible pero desaconsejado para esta tarea.
- No se documenta soporte de tool calling ni de agentes multi-paso en la informacion disponible.

## Casos de uso

- Digitalizacion masiva de documentos tailandeses: el modelo convierte imagenes de paginas en Markdown estructurado con bounding boxes, lo que permite reconstruir el layout y alimentar sistemas de busqueda o archivo. Es adecuado por su alta puntuacion en MDPBench Thai (80,6 en esta version de 8 bits).
- Extraccion de tablas financieras: al emitir tablas como HTML, se puede integrar en pipelines que parsean estados de cuenta o informes y los convierten a DataFrames para analisis posterior.
- Procesamiento de formularios y documentos administrativos: la extraccion en JSON permite obtener campos clave de facturas, contratos o formularios sin post-procesado complejo.
- Conversion de articulos cientificos o tecnicos: las formulas se emiten en LaTeX, lo que facilita su reutilizacion en publicaciones o entornos de documentacion tecnica.
- Atencion al cliente sobre documentos: el modelo responde preguntas sobre el contenido de una pagina, util para asistentes que resuelven dudas sobre facturas, polizas o manuales.
- Despliegue en estaciones de trabajo Apple Silicon: al estar en formato MLX, puede ejecutarse localmente en Macs con mlx-vlm, lo que permite procesar documentos sensibles sin enviarlos a la nube.
- OCR de fotografias de documentos: el modelo esta evaluado con paginas fotografiadas ademas de digitales, lo que lo hace apto para capturas con movil en entornos de campo.

## Benchmarks y rendimiento

| Pesos | Tamano | MDPBench | MDPBench Thai |
|---|---|---|---|
| Original (bf16, vLLM) | – | 79,8 | 81,3 |
| MLX bf16 (sin cuantizar) | 4,45 GB | 78,9 | 80,0 |
| MLX 8-bit (esta version) | 2,68 GB | 79,3 | 80,6 |
| MLX 4-bit | 1,74 GB | 73,3 | 70,5 |

MDPBench consta de 320 paginas en tailandes e ingles, tanto digitales como fotografiadas. Las evaluaciones MLX se ejecutaron con mlx_vlm.server (mlx 0.32.4, mlx-vlm 0.7.12), decodificacion greedy, thinking desactivado e imagenes de hasta 16,7 MP, sobre una NVIDIA H100 con la build CUDA de MLX en Linux. El autor advierte que las diferencias de decimas entre versiones estan dentro de la variacion entre ejecuciones. No se han publicado otros benchmarks (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 2,7 GB para los pesos en 8 bits, mas memoria para el procesador de vision y el contexto; en la practica se recomienda al menos 6-8 GB de memoria unificada o VRAM.
- GPU recomendadas: el autor valido la build CUDA de MLX en una NVIDIA H100; en Apple Silicon se ejecuta de forma nativa con memoria unificada.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas (RTX 3060/4060 y superiores) usando la build MLX CUDA, y en Macs con 8 GB o mas de memoria unificada.
- Opciones de despliegue: mlx-vlm (servidor compatible con OpenAI via `mlx_vlm.server`), y la libreria Python `mlx_vlm` para uso directo. El modelo original admite vLLM.
- Latencia y throughput: no disponibles en la informacion proporcionada.
- Nota de configuracion: el processor config limita las imagenes a 4 MP; se recomienda pasar `--max-pixels 16777216` (16,7 MP) y `--min-pixels 2048` para leer texto pequeno con precision.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | MDPBench (Thai) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Typhoon OCR V2 2B MLX 8bit (esta version) | 2,21 B | no disponible | 79,3 (80,6) | Apache 2.0 | MLX en HF |
| Typhoon OCR V2 2B MLX bf16 | 2,21 B | no disponible | 78,9 (80,0) | Apache 2.0 | MLX en HF |
| Typhoon OCR V2 2B MLX 4bit | 2,21 B | no disponible | 73,3 (70,5) | Apache 2.0 | MLX en HF |
| Typhoon OCR V2 2B original | 2,21 B | no disponible | 79,8 (81,3) | Apache 2.0 | vLLM en HF |

No se dispone de datos de benchmarks de otros modelos OCR comparables en la informacion proporcionada, por lo que la comparativa se limita a las variantes del mismo modelo.

## Limitaciones y advertencias

- El modelo solo soporta tailandes e ingles; no se documenta cobertura de otros idiomas.
- Requiere un prompt fijo y exacto para el parseo de pagina completa; desviarse del prompt de entrenamiento puede degradar la salida.
- Las imagenes deben ampliarse para que el lado largo tenga al menos 1.600 pixeles; con imagenes pequenas la precision cae, especialmente en tailandes.
- La version 4-bit pierde aproximadamente 10 puntos en tailandes (70,5 frente a 80,6); se desaconseja para documentos en ese idioma.
- El modo thinking debe permanecer desactivado; activarlo no esta recomendado por el autor.
- Riesgo de alucinacion en la transcripcion de texto: aunque el prompt exige texto literal sin traduccion ni reescritura, no se documenta una garantia formal.
- La licencia Apache 2.0 esta sujeta a los OpenTyphoon Terms and Conditions, que pueden imponer restricciones adicionales al uso comercial; conviene revisarlos antes de produccion.
- Los pesos MLX se validaron en la build CUDA sobre H100; el autor no ha verificado las salidas en hardware Apple, aunque los pesos son los mismos.
- El processor config por defecto limita las imagenes a 4 MP, lo que puede reducir la precision si no se ajusta manualmente.
- No se documentan sesgos especificos ni resultados de benchmarks mas alla de MDPBench.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Suraponn/typhoon-ocr2-2b-MLX-8bit
- Modelo base: https://huggingface.co/typhoon-ai/typhoon-ocr2-2b
- Version MLX bf16: https://huggingface.co/typhoon-ai/typhoon-ocr2-2b-MLX-bf16
- Version MLX 4-bit: https://huggingface.co/typhoon-ai/typhoon-ocr2-2b-MLX-4bit
- Informe tecnico (arXiv): https://arxiv.org/abs/2611.27494
- Terminos y condiciones OpenTyphoon: https://opentyphoon.ai/tac
- Libreria MLX: https://github.com/ml-explore/mlx
- mlx-vlm: https://github.com/Blaizzy/mlx-vlm

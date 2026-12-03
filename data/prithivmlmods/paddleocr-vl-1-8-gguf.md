# prithivMLmods/PaddleOCR-VL-1.8-GGUF

## Resumen

PaddleOCR-VL-1.8 es un sistema abierto de parseo de documentos en dos etapas desarrollado por PaddlePaddle y publicado el 3 de diciembre de 2026. Combina un analizador de layout denominado PP-DocLayoutV4 con un modelo de reconocimiento vision-lenguaje de 0,9B parametros (PaddleOCR-VL-1.8-0.9B, derivado de ERNIE4.5 y de PaddleOCR-VL-1.6), mas un modulo ligero de post-procesado basado en reglas y arboles para fusionar tablas entre paginas y reconstruir la jerarquia de encabezados. El objetivo declarado es eliminar errores de layout en paginas fotografiadas o deformadas y cubrir escrituras de cola larga.

La ficha que nos ocupa, prithivMLmods/PaddleOCR-VL-1.8-GGUF, es una conversion a formato GGUF del reconocedor de 0,9B (466.654.208 parametros reales en safetensors), pensada para su uso con llama.cpp, llama-cli y text-generation-inference. El repositorio incluye 18 cuantizaciones que van desde IQ3_XXS (218 MB) hasta BF16 (936 MB), lo que permite desplegar el modelo en hardware muy modesto.

Su relevancia actual radica en que ofrece un OCR y parseo de documentos de alta precision con licencia Apache 2.0, con resultados declarados de estado del arte en OmniDocBench v1.6 (97,44), Real5-OmniDocBench (94,67), MDPBench (91,02) y Wild-OmniDocBench (91,18), y un throughput de 4,34 paginas por segundo en una unica A100.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-lenguaje de dos etapas: PP-DocLayoutV4 (analisis de layout) + reconocedor PaddleOCR-VL-1.8-0.9B derivado de ERNIE4.5, con post-procesado de reglas y arboles |
| Parametros totales | 466.654.208 (reconocedor, dato real en safetensors); el sistema completo incluye ademas PP-DocLayoutV4 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16, Q8_0, Q6_K, Q5_K_M, Q5_K_S, Q5_0, Q4_K_M, Q4_K_S, Q4_0, IQ4_NL, IQ4_XS, Q3_K_L, Q3_K_M, Q3_K_S, IQ3_M, IQ3_S, IQ3_XS, IQ3_XXS |
| Idiomas soportados | en, zh, multilingual (17+ idiomas declarados para el reconocedor) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repo de 6,9 GB); el modelo base esta en safetensors |

## Arquitectura y entrenamiento

El sistema sigue un diseno en cascada. La primera etapa, PP-DocLayoutV4, predice fronteras cuadrilaterales de las regiones del documento, estima el roll, el shear y la perspectiva mediante una cabeza de deformacion para rectificar la pagina, y resuelve el orden de lectura con D2RO. La segunda etapa es el reconocedor vision-lenguaje de 0,9B, que procesa cada region rectificada y extrae texto, tablas, formulas, graficos, sellos y text spotting. Un modulo final de reglas y arboles fusiona tablas que cruzan paginas y reconstruye la jerarquia de encabezados.

La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se aplico RLHF o DPO. Si se menciona que el reconocedor deriva de ERNIE4.5 y de PaddleOCR-VL-1.6, y que el entrenamiento esta orientado a escrituras de cola larga: la precision en caracteres chinos raros (1-CER) pasa de 47,92 a 98,91, y se alcanza un promedio macro de 0,868 en ocho lenguas etnicas minoritarias chinas segun CMLOCRBench. El despliegue se soporta via PaddleOCR, vLLM y Transformers.

## Capacidades

- Reconocimiento optico de caracteres (OCR) sobre imagenes de documentos, incluidas paginas fotografiadas o deformadas.
- Parseo de layout con deteccion de regiones, rectificacion de perspectiva y orden de lectura.
- Extraccion de tablas, incluyendo fusion de tablas que cruzan paginas.
- Reconocimiento de formulas matematicas, graficos y sellos.
- Text spotting (localizacion y transcripcion de texto en imagen).
- Reconstruccion de la jerarquia de encabezados del documento.
- Soporte multilingue: 17+ idiomas, con cobertura destacada de chino (incluidas lenguas minoritarias) e ingles.
- Salida image-to-text dentro del pipeline image-text-to-text.
- No se documenta soporte de tool calling ni de razonamiento multi-paso agentico.

## Casos de uso

- Digitalizacion masiva de archivos historicos: el modelo rectifica paginas deformadas o fotografiadas y resuelve el orden de lectura, lo que permite procesar escaneos de baja calidad sin intervencion manual.
- Extraccion de tablas financieras: la fusion de tablas entre paginas y el reconocimiento de formulas permiten reconstruir estados contables completos a partir de PDFs.
- Procesamiento de documentos cientificos: la deteccion de formulas y graficos facilita la conversion de papers a Markdown estructurado para alimentar bases de conocimiento.
- Tramitacion administrativa: el OCR multilingue y la reconstruccion de jerarquia de encabezados permiten clasificar y extraer campos de formularios y expedientes.
- Digitalizacion de documentos en lenguas minoritarias: la mejora declarada en CMLOCRBench (0,868 macro) lo hace adecuado para corpus en escrituras de cola larga.
- Despliegue en el borde: las cuantizaciones de 218-300 MB permiten ejecutar el reconocedor en dispositivos con poca RAM o en entornos sin GPU.
- Pipeline de ingesta documental: integrable con PaddleOCR, vLLM o llama.cpp para procesar lotes a 4,34 paginas por segundo en una A100.

## Benchmarks y rendimiento

| Benchmark | Resultado |
|---|---|
| OmniDocBench v1.6 | 97,44 |
| Real5-OmniDocBench | 94,67 |
| MDPBench | 91,02 |
| Wild-OmniDocBench | 91,18 |
| CMLOCRBench (8 lenguas minoritarias chinas, macro) | 0,868 |
| Precision en caracteres chinos raros (1-CER) | 98,91 (frente a 47,92 del modelo previo) |
| Throughput en una A100 | 4,34 paginas/segundo |

No se han publicado en la informacion disponible resultados comparativos con otros modelos en MMLU, HumanEval o GSM8K, que no aplican a esta tarea.

## Requisitos de hardware

- VRAM estimada para inferencia: el reconocedor BF16 ocupa 936 MB; las cuantizaciones Q4_K_M e IQ4_XS rondan 282-300 MB; las IQ3_XXS bajan a 218 MB. El sistema completo anade PP-DocLayoutV4 y el post-procesado, cuyo consumo no se detalla.
- GPU recomendadas: A100 para el throughput declarado de 4,34 paginas/segundo; H100 para mayor paralelismo; RTX 4090 sobrada para el reconocedor.
- Cabe en GPU de consumo: si, cualquier GPU con al menos 1-2 GB de VRAM libre para el reconocedor en BF16, y menos de 1 GB en cuantizaciones de 3-4 bits.
- Opciones de despliegue: llama.cpp, llama-cli, text-generation-inference, vLLM, Transformers y PaddleOCR.
- Latencia y throughput: 4,34 paginas/segundo en una unica A100 para el sistema completo; no se detalla el throughput por cuantizacion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PaddleOCR-VL-1.8 (este) | 466M (reconocedor) + layout | no disponible | OCR y parseo de documentos en dos etapas | Apache 2.0 | GGUF y safetensors |
| PaddleOCR-VL-1.6 | no disponible | no disponible | Version previa del reconocedor | no disponible | no disponible |
| Modelos OCR VLM genericos | no disponible | no disponible | OCR end-to-end | no disponible | no disponible |

No se dispone en la informacion proporcionada de datos de benchmarks de alternativas comparables, por lo que la comparacion cuantitativa queda como no disponible.

## Limitaciones y advertencias

- La model card advierte que las cuantizaciones de baja precision pueden inducir alucinaciones; recomienda Q6_K o superior y mantener la longitud de contexto lo mas baja posible.
- El reconocedor es de 0,9B parametros: su capacidad de razonamiento general es limitada y esta especializado en tareas documentales.
- No se documentan sesgos conocidos, pero al estar entrenado con enfasis en chino e ingles, el rendimiento en otros idiomas puede ser desigual.
- La longitud de contexto no esta especificada, lo que dificulta planificar documentos de muchas paginas en una sola pasada.
- El sistema completo depende de PP-DocLayoutV4 y del post-procesado, que no forman parte de este repositorio GGUF; usar solo el reconocedor omite la etapa de layout.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones del modelo base PaddlePaddle/PaddleOCR-VL-1.8.
- El repositorio tiene 0 descargas y 1 like en el momento de la consulta, por lo que la validacion comunitaria es practicamente nula.

## Enlaces

- Repositorio GGUF: https://huggingface.co/prithivMLmods/PaddleOCR-VL-1.8-GGUF
- Modelo base: https://huggingface.co/PaddlePaddle/PaddleOCR-VL-1.8
- Archivo BF16: https://huggingface.co/prithivMLmods/PaddleOCR-VL-1.8-GGUF/blob/main/PaddleOCR-VL-1.8.BF16.gguf
- Archivo Q6_K: https://huggingface.co/prithivMLmods/PaddleOCR-VL-1.8-GGUF/blob/main/PaddleOCR-VL-1.8.Q6_K.gguf
- Archivo Q4_K_M: https://huggingface.co/prithivMLmods/PaddleOCR-VL-1.8-GGUF/blob/main/PaddleOCR-VL-1.8.Q4_K_M.gguf
- Archivo IQ4_XS: https://huggingface.co/prithivMLmods/PaddleOCR-VL-1.8-GGUF/blob/main/PaddleOCR-VL-1.8.IQ4_XS.gguf

# proofbird/gector-bert-sv

## Resumen

`gector-bert-sv` es un modelo de corrección gramatical del sueco desarrollado por Proofbird, el equipo detrás de la aplicación de escritura del mismo nombre. Se trata de un etiquetador de secuencias de estilo GECToR construido sobre el encoder KB-BERT (`KBLab/bert-base-swedish-cased`, de la Biblioteca Nacional de Suecia) y exportado a ONNX en fp32 para ejecutarse en CPU. Su propósito es detectar y corregir errores gramaticales locales en texto sueco sin reescribir ni parafrasear el contenido original.

A diferencia de los modelos generativos, este sistema no produce texto nuevo: para cada token predice una etiqueta de edición (mantener, borrar, reemplazar, añadir, cambiar mayúsculas, ajustar terminación o restaurar diacríticos) entre un conjunto de 393 etiquetas, y aplica las ediciones de forma iterativa hasta cinco pasadas. Esto lo hace determinista, ligero y apto para inferencia en dispositivo, que es exactamente el caso de uso para el que fue diseñado: el asistente Proofbird lo descarga y ejecuta localmente en la máquina del usuario.

La versión actual es la 2.1.2 (ejecución `2026-12-01-1017`), publicada bajo licencia Apache 2.0. El autor ha anunciado un reentrenamiento para cubrir confusiones de palabras funcionales (`den/det`, `och/att`, `var/vart`, entre otras) que la versión actual no detecta bien, lo que conviene tener en cuenta si se integra en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (KB-BERT base) con cabeza de etiquetado GECToR de 393 etiquetas de edición y cabeza de detección de errores |
| Parametros totales | no disponible (el modelo base es un BERT base; el recuento exacto no se indica en la información proporcionada) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no se especifica en la model card) |
| Tipos de cuantizacion | no disponible (los pesos publicados son ONNX en fp32) |
| Idiomas soportados | sueco (sv) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (fp32) |

## Arquitectura y entrenamiento

El modelo sigue el paradigma GECToR: un encoder BERT base en su variante sueca con casing (KB-BERT) sobre el que se montan dos cabezas, una de etiquetado de ediciones con 393 etiquetas y otra de detección de errores. En inferencia, el texto se tokeniza, se predicen las etiquetas, se aplican las ediciones y se vuelve a etiquetar la frase resultante hasta cinco iteraciones. El modelo solo propone ediciones locales, nunca reformulaciones.

El entrenamiento es exclusivamente sintético: 3 036 306 frases procedentes de tres fuentes (1,5 millones de Wikipedia en sueco excluyendo artículos stub generados automáticamente, 1,5 millones de los procedimientos del Parlamento Europeo vía Europarl v8/OPUS anteriores a junio de 2011, y 36 306 frases de Tatoeba). Las frases se corrompieron con reglas de error escritas a mano, en su mayoría un error por frase, dejando aproximadamente un 10 % sin corromper para que el modelo aprenda a no tocar texto correcto. Las listas léxicas empleadas por las reglas (género de 13 278 sustantivos, 3 539 adjetivos con sus formas, 17 661 compuestos, palabras con å, ä y ö) se contaron sobre las tres fuentes y se revisaron manualmente; los nombres propios nunca se editan. No se menciona uso de RLHF ni DPO.

## Capacidades

- Corrección de errores gramaticales locales en sueco: concordancia de género (`en`/`ett`), forma del adjetivo tras artículo determinado o indefinido, concordancia del adjetivo predicativo en género y número, uso de `de`/`dem`, presente frente a infinitivo, compuestos escritos separados, diacríticos ausentes (å, ä, ö), palabras duplicadas y mayúscula inicial.
- Detección de errores con sugerencias posicionales: devuelve `start`, `length`, `original` y `replacement` sobre el texto del usuario, lo que permite subrayar y ofrecer la corrección en una interfaz.
- Procesamiento de frases sin punto final: trata una frase sin punto igual que con él.
- Ejecución en dispositivo: ONNX Runtime en CPU, sin GPU ni clave de API.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, visión ni audio.
- Capacidad multilingüe limitada al sueco.

## Casos de uso

- Asistente de escritura integrado en el navegador o en el sistema operativo: el modelo se ejecuta en CPU vía ONNX Runtime y devuelve sugerencias con posición de carácter, lo que permite subrayar el error en el propio editor del usuario sin enviar texto a un servidor.
- Revisión de correos y documentos corporativos en sueco: corrige concordancias de género y número y compuestos separados en textos administrativos, un registro próximo al de Europarl usado en el entrenamiento.
- Preprocesado de corpus suecos para NLP: normalizar errores ortográficos y gramaticales antes de indexar o entrenar otros modelos, aprovechando que el modelo no parafrasea y preserva el contenido original.
- Herramienta de corrección para estudiantes de sueco como segunda lengua: las sugerencias posicionales permiten mostrar el error concreto y explicar la regla (por ejemplo, `ett stor hus` → `stort`).
- Corrección en entornos sin conectividad o con requisitos de privacidad: al ejecutarse en local y publicarse los pesos, es auditable y no requiere conexión externa.
- Integración en pipelines de publicación de contenido: revisión automática de artículos y notas de prensa en sueco antes de publicar, con intervención humana sobre las sugerencias devueltas.
- Filtro de calidad en procesos de anotación: marcar frases con errores gramaticales evidentes para revisión manual en proyectos de etiquetado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM: no aplica; el modelo está pensado para CPU y se distribuye en ONNX fp32.
- GPU: no requiere GPU. Puede ejecutarse en cualquier CPU moderna; el tamaño del repositorio es de 1,0 GB, lo que da una idea del espacio en disco necesario.
- GPU de consumo: irrelevante para el caso de uso previsto; no se documentan requisitos de VRAM.
- Despliegue: ONNX Runtime (librería declarada), con dependencias `onnxruntime`, `tokenizers` y `huggingface_hub`. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Tipo | Idioma | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|---|---|
| proofbird/gector-bert-sv | GECToR sobre BERT, ONNX | Sueco | no disponible | no disponible | Apache 2.0 | Corrección local en dispositivo, sin generación |
| Modelos GECToR originales (grammarly) | GECToR sobre BERT/RoBERTa | Inglés | ~110M–355M | 512 tokens (BERT base) | MIT (repo) | Referencia del paradigma; no cubre sueco |
| Modelos generativos multilingües (p. ej. familia Llama, Mistral) | LLM decoder-only | Multilingüe | 7B+ | 8K+ | variables | Pueden corregir sueco, pero requieren GPU y pueden parafrasear |

La comparación con modelos generativos es cualitativa: no se dispone de datos de benchmarks de este modelo que permitan una comparación numérica. La ventaja diferencial de `gector-bert-sv` es la ejecución en CPU sin generación libre, lo que reduce el riesgo de reescritura no deseada.

## Limitaciones y advertencias

- Confusiones de palabras funcionales no cubiertas: el autor advierte que la versión 2.1.2 falla en `den/det`, `denna/detta`, `någon/något`, `annan/annat`, `ingen/inget`, `vilken/vilket`, `all/allt`, `och/att` y `var/vart`, además de manejar peor de lo deseable la duplicación de palabra al inicio de frase (`Det det`).
- Entrenamiento solo sintético: los errores se generaron con reglas escritas a mano, por lo que la distribución de errores reales puede diferir; el propio autor ha planificado un reentrenamiento.
- Solo sueco: no corrige otros idiomas ni mezclas de idiomas.
- Solo ediciones locales: no reformula, no reordena ni detecta errores de estilo o de estructura discursiva.
- Nombres propios: por diseño, nunca se editan, lo que puede dejar pasar errores en nombres.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones de los datos de entrenamiento subyacentes (Wikipedia, Europarl, Tatoeba) si se redistribuye el modelo.
- Riesgo de falsos positivos: aunque se incluye un 10 % de frases limpias en el entrenamiento, el modelo puede sugerir ediciones incorrectas en texto ya correcto, especialmente en registros alejados de Wikipedia, Europarl y Tatoeba.
- Contexto: no se especifica la longitud máxima de secuencia; frases muy largas podrían truncarse.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/proofbird/gector-bert-sv
- Versión fijada v2.1.2: https://huggingface.co/proofbird/gector-bert-sv/tree/v2.1.2
- Aplicación Proofbird: https://proofbird.app
- Modelo base KB-BERT: https://huggingface.co/KBLab/bert-base-swedish-cased
- Dataset Wikipedia en sueco: https://huggingface.co/datasets/wikimedia/wikipedia
- Tatoeba: https://tatoeba.org
- Paper GECToR (arXiv:2007.01658): https://arxiv.org/abs/2007.01658
- Cuaderno de inicio rápido (Colab): https://colab.research.google.com/#fileId=https%3A//huggingface.co/proofbird/gector-bert-sv/blob/main/quickstart.ipynb
- Script de inicio rápido: https://huggingface.co/proofbird/gector-bert-sv/blob/main/quickstart.py

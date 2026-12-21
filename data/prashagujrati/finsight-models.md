# PrashaGujrati/finsight-models

## Resumen

FinSight models es una colección de tres modelos especializados en extracción de información financiera a partir de informes anuales en PDF, desarrollada por PrashaGujrati y publicada bajo el identificador `PrashaGujrati/finsight-models`. El pipeline completo localiza los estados financieros dentro del documento, extrae sus cifras en formato JSON y las valida contra identidades contables, lo que permite automatizar el análisis de informes anuales sin intervención manual.

La colección se compone de un extractor basado en Qwen3.5-2B afinado con LoRA (r=16) y fusionado, distribuido tanto como adaptador PEFT como en GGUF Q8_0 (2,0 GB); un clasificador de páginas basado en DistilBERT con cinco clases (balance, pérdidas y ganancias, flujo de caja, notas y otros); y un embedder `bge-small-en-v1.5` afinado de forma contrastiva para búsqueda sobre las páginas del informe. El repositorio ocupa 2,5 GB y la licencia es Apache 2.0.

Su relevancia radica en que aborda un problema concreto de la industria financiera —la extracción fiable de cifras de estados financieros— con métricas verificadas sobre conjuntos de test retenidos, incluyendo mejoras sustanciales en la exactitud de unidades monetarias (de 0,000 a 0,944) y en el reconocimiento exacto de cifras en informes europeos no vistos durante el entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Extractor: transformer Qwen3.5-2B con LoRA (r=16) fusionado. Clasificador: DistilBERT. Embedder: bge-small-en-v1.5 |
| Parametros totales | No disponible (el alcance del recuento de parámetros no está verificado) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q8_0 (GGUF) para el extractor; adaptador LoRA sin cuantizar para transformers/PEFT |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (adaptador LoRA y modelos DistilBERT/bge) y GGUF (extractor Q8_0) |

## Arquitectura y entrenamiento

El componente principal es un extractor construido sobre Qwen/Qwen3.5-2B mediante ajuste fino con LoRA de rango 16, posteriormente fusionado y convertido a GGUF Q8_0. Su tarea es leer una página de estado financiero y devolver sus partidas y columnas en JSON. Se sirve a través de Ollama con el nombre `finsight-extractor-v4`. El clasificador de páginas es un DistilBERT de cinco clases entrenado para etiquetar cada página como balance, pérdidas y ganancias, flujo de caja, notas u otros. El embedder parte de `bge-small-en-v1.5` y se afina de forma contrastiva para búsqueda semántica sobre las páginas del informe.

Los datos de entrenamiento proceden de estados financieros de empresas cotizadas indias en rupias (crore y lakh), complementados con un conjunto internacional utilizado para pruebas. No se especifican en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si se emplearon técnicas de RLHF o DPO. La innovación destacable es la validación de las cifras extraídas mediante identidades contables: cualquier cifra que no supera la comprobación se descarta antes de su uso.

## Capacidades

- Extracción estructurada de partidas y columnas de estados financieros en JSON a partir de páginas de informes anuales.
- Clasificación de páginas en cinco categorías: balance, pérdidas y ganancias, flujo de caja, notas y otros.
- Búsqueda semántica sobre páginas de informes mediante el embedder afinado.
- Validación de cifras extraídas contra identidades contables, con retención de las que fallan.
- Procesamiento de documentos en inglés.
- Integración con Ollama para el extractor y con transformers/PEFT mediante el adaptador LoRA.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión, audio ni modo de pensamiento.

## Casos de uso

- Automatización del análisis de informes anuales: el pipeline localiza las páginas de estados financieros con el clasificador DistilBERT, extrae las cifras con el extractor Qwen3.5-2B y las valida contra identidades contables, reduciendo el trabajo manual de revisión de PDFs extensos.
- Extracción de cifras para modelos financieros: el extractor devuelve partidas y columnas en JSON listo para alimentar hojas de cálculo o bases de datos, con la ventaja de que las cifras inconsistentes se descartan automáticamente.
- Búsqueda conversacional sobre informes: el embedder `bge-small-finsight` permite construir un chat que recupera fragmentos relevantes de las páginas del informe mediante búsqueda híbrida, útil para consultas puntuales sobre notas o desgloses.
- Clasificación y segmentación de documentos: el clasificador de páginas etiqueta cada página de un informe de cientos de páginas, facilitando la navegación y el enrutado hacia el extractor adecuado.
- Auditoría y control de calidad contable: la comprobación mediante identidades contables actúa como filtro de calidad, señalando cifras que no cuadran y que requieren revisión humana.
- Procesamiento de informes de empresas internacionales: el extractor muestra un rendimiento del 0,843 de coincidencia exacta en 231 estados europeos, 216 de ellos de países no vistos en entrenamiento, lo que lo hace adecuado para análisis multi-país con supervisión.
- Integración en pipelines de datos financieros: el formato GGUF y el soporte de Ollama permiten desplegar el extractor en infraestructura local sin dependencias de API externas.

## Benchmarks y rendimiento

| Modelo | Conjunto de test | Modelo base | Este modelo |
|---|---|---|---|
| Extractor | Páginas de informe anual de Tata Motors no vistas en entrenamiento (138 cifras), coincidencia exacta | 0,725 | 0,978 |
| Extractor | 231 estados europeos, 216 de países no vistos en entrenamiento, coincidencia exacta | 0,589 (v3) | 0,843 |
| Extractor | Mismo conjunto, unidad (moneda y escala) correcta | 0,000 (v3) | 0,944 |
| Clasificador de páginas | Cuatro informes FY2026 (2.113 páginas), entrenamiento en FY2024-25, macro-F1 | 0,918 (TF-IDF + LR) | 0,995 |
| Embedder | Empresas Fin-RATE retenidas (480 preguntas), MRR | 0,215 | 0,442 |
| Embedder | 82 preguntas sobre ocho informes anuales, búsqueda híbrida MRR | 0,328 | 0,399 |

Todos los conjuntos de test están retenidos respecto al entrenamiento; el método, las particiones y las pruebas de significación se detallan en el repositorio de código.

## Requisitos de hardware

- VRAM estimada para inferencia: el extractor en GGUF Q8_0 ocupa 2,0 GB en disco, por lo que se estima un requisito de VRAM en torno a 2,5-3 GB para inferencia con contexto moderado; el clasificador DistilBERT y el embedder bge-small son modelos pequeños que requieren menos de 1 GB cada uno.
- GPU recomendadas: cualquier GPU consumer con al menos 4 GB de VRAM es suficiente para el extractor cuantizado; para el adaptador LoRA sin cuantizar en transformers/PEFT se recomienda una GPU con 8 GB o más.
- Cabe en GPU consumer: sí, en tarjetas como RTX 3060, RTX 4060, RTX 4090 o superiores.
- Opciones de despliegue: Ollama (registro `finsight-extractor-v4` mediante el Modelfile incluido en el repositorio de código), llama.cpp para el GGUF, y transformers con PEFT para el adaptador LoRA. No se documenta soporte para vLLM ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en extracción | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| FinSight extractor (Qwen3.5-2B + LoRA) | No disponible (base 2B) | No disponible | 0,978 coincidencia exacta en Tata Motors; 0,843 en estados europeos | Apache 2.0 | Hugging Face, GGUF y PEFT |
| Qwen3.5-2B base | 2B | No disponible | 0,725 coincidencia exacta en Tata Motors | No disponible | No disponible |
| Modelos de extracción financiera genéricos | No disponible | No disponible | No disponible | No disponible | No disponible |

La información disponible no incluye comparativas con otros modelos especializados en extracción de estados financieros, por lo que la única referencia directa es el modelo base Qwen3.5-2B, sobre el que el ajuste fino mejora la coincidencia exacta de 0,725 a 0,978.

## Limitaciones y advertencias

- Entrenado principalmente con estados financieros de empresas cotizadas indias en rupias (crore y lakh); el rendimiento en otros mercados se ha evaluado solo en test y con resultados inferiores (0,843 frente a 0,978).
- Solo soporta inglés; no se documenta cobertura multilingüe.
- Riesgo de alucinación en la extracción de cifras: la validación mediante identidades contables mitiga parcialmente el problema, pero las cifras que fallan se retienen y requieren revisión humana.
- Las cifras extraídas no constituyen asesoramiento de inversión, según indica el propio autor.
- Licencia Apache 2.0: permite uso comercial con las obligaciones de atribución correspondientes.
- El repositorio no registra descargas ni valoraciones, y el alcance del recuento de parámetros no está verificado; la madurez del proyecto en producción no está contrastada.
- No se documentan capacidades de tool calling, agentes ni razonamiento multi-paso, por lo que no es adecuado para tareas conversacionales complejas fuera del dominio financiero.

## Enlaces

- Hugging Face: https://huggingface.co/PrashaGujrati/finsight-models
- Repositorio de código: https://github.com/Prashagujrati19/financial-document-intelligence
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B

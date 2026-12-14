# ScottBiggs2/llm-zoo-calibration

## Resumen

llm-zoo-calibration es un artefacto de investigación publicado por ScottBiggs2 (con la colaboración de Bedionita Soro, Saumya Gupta, Bruno Andreis y Sung Ju Hwang) que contiene varios conjuntos de calibración de un "zoológico de modelos" de GPT-2. Cada conjunto parte de un tronco compartido y entrena a sus miembros sobre distintas mezclas de datos de preentrenamiento en cinco dominios (web, código, matemáticas, libros y multilingüe). El objetivo declarado es calibrar el diseño de zoos de mayor tamaño, no ofrecer un modelo de propósito general.

Los pesos corresponden a `gpt2_zoo_mini`, una variante reducida de GPT-2 de 8 capas y 51.475.968 parámetros, entrenada desde cero con un presupuesto de tokens pequeño y sin ajuste por instrucciones ni por seguridad. La relevancia del repositorio es metodológica: sirve como material reproducible para estudiar cómo se comportan distintas mezclas de datos dentro de un mismo espacio de pesos, y acompaña al artículo "A Night at the LLM Zoo: Data Conditioned Flow Matching for Generating Pretrained LLM Weights" (arXiv:2611.07103).

El repositorio ocupa 10,5 GB e incluye cinco conjuntos con pesos (`b015_n12`, `b030_n12`, `b060_n12`, `b015_singleton`, `b030_singleton`) y un conjunto `probe` solo con metadatos. Cada carpeta es autocontenida y contiene `members/`, `trunk/`, `members.json` y `provenance/` con el manifiesto SHA-256 de los pesos originales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only estilo GPT-2 (8 capas) |
| Parametros totales | 51.475.968 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en float32) |
| Idiomas soportados | no disponible (el corpus multilingüe es fineweb-2 en francés) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (float32), compatible con transformers |

## Arquitectura y entrenamiento

La arquitectura es un transformer decoder-only de tipo GPT-2 con 8 capas, `lm_head` atado a la embedding de entrada y dropout de 0.0, tal como se usó en entrenamiento. El vocabulario es el BPE de GPT-2 (50.257 tokens). Los pesos se publican en float32, convertidos desde los vectores planos originales; según la model card, la conversión se verificó bit a bit para cada miembro.

Cada conjunto se organiza en torno a un tronco compartido del que ramifican los miembros. El parámetro `beta` indica la fracción del número de pasos del tronco que cada miembro entrena sobre su propia mezcla. Las mezclas ponderan cinco corpus públicos: `HuggingFaceFW/fineweb-edu`, `codeparrot/codeparrot-clean`, `open-web-math/open-web-math`, `manu/project_gutenberg` y `HuggingFaceFW/fineweb-2` (francés). Los conjuntos `b015_n12`, `b030_n12` y `b060_n12` contienen 12 miembros ancla (0-11) con beta 0.15, 0.30 y 0.60 respectivamente; los conjuntos `b015_singleton` y `b030_singleton` almacenan los pesos de seis miembros singleton (20-25) con mezclas distintas. No se especifica en la información disponible el número exacto de tokens de entrenamiento ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto autoregresiva con el tokenizador BPE de GPT-2.
- Reproducción de distintos sesgos de dominio según la mezcla de datos del miembro (más orientado a web, código, matemáticas, libros o francés).
- Carga directa con `transformers` mediante `GPT2LMHeadModel.from_pretrained` y `subfolder` por miembro.
- Compatibilidad con endpoints (`endpoints_compatible` en los tags del repositorio).
- No dispone de tool calling ni function calling.
- No dispone de modo agente ni razonamiento multi-paso.
- No dispone de capacidades de visión ni audio.
- No dispone de modo thinking ni etiquetas think.
- No está ajustado por instrucciones ni por preferencias humanas.

## Casos de uso

- Estudio de mezclas de datos: comparar los miembros de un mismo conjunto para medir cómo cambia el comportamiento del modelo al variar los pesos de `pi` sobre los cinco dominios.
- Investigación en espacio de pesos: usar los pares tronco-miembro como material de referencia para métodos que generan o interpolan pesos de modelos preentrenados.
- Reproducción de resultados del artículo: cargar cada `subfolder` con la configuración documentada para replicar los experimentos de calibración.
- Validación de pipelines de conversión: los pesos float32 con conversión verificada bit a bit sirven para comprobar herramientas de carga y serialización.
- Docencia y divulgación: ejemplos pequeños y autocontenidos para explicar el efecto de la composición del corpus en un transformer de 8 capas.
- Pruebas de infraestructura: modelo de 51 M de parámetros útil para validar despliegues de `transformers` o endpoints antes de pasar a modelos mayores.
- Análisis de sesgo de dominio: estudiar cómo la mezcla de fineweb-edu, código, matemáticas, Gutenberg y fineweb-2 francés se refleja en la generación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en float32: aproximadamente 206 MB solo para pesos (51,5 M de parámetros × 4 bytes), más activaciones y caché KV.
- Cabe holgadamente en cualquier GPU consumer (RTX 3060, RTX 4090, etc.) e incluso en CPU.
- GPU recomendadas: no se especifican; por tamaño, cualquier GPU con al menos 1 GB de VRAM libre es suficiente.
- Opciones de despliegue: `transformers` (ruta documentada), y en principio cualquier runtime compatible con safetensors; la model card no documenta vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| llm-zoo-calibration (gpt2_zoo_mini) | 51,5 M | no disponible | Apache-2.0 | Artefacto de investigación con zoos de mezclas |
| GPT-2 small (OpenAI) | 124 M | 1024 | MIT | Modelo de propósito general preentrenado |
| GPT-2 mini / variantes reducidas | ~50 M | variable | variable | Modelos pequeños para experimentación |

La comparación con GPT-2 small es la más directa por familia y tokenizador, pero conviene subrayar que llm-zoo-calibration no es un modelo de propósito general: está entrenado con un presupuesto de tokens pequeño y sin ajuste por instrucciones, por lo que su rendimiento en tareas estándar no es comparable al de un GPT-2 small completamente entrenado.

## Limitaciones y advertencias

- No es un modelo de propósito general: la model card lo describe explícitamente como artefacto de investigación.
- Entrenado desde cero con un presupuesto de tokens pequeño, lo que limita su calidad de generación.
- Sin ajuste por instrucciones ni por seguridad; no debe usarse en producción orientada a usuarios.
- Riesgo elevado de alucinación y de generar contenido incoherente fuera de los dominios de entrenamiento.
- Sesgos heredados de los corpus utilizados (fineweb-edu, codeparrot, open-web-math, Project Gutenberg y fineweb-2 francés); cada dataset conserva su propia licencia y condiciones.
- Idiomas soportados no documentados; el único corpus multilingüe declarado es francés.
- Longitud de contexto no documentada.
- Aunque los pesos son Apache-2.0, el uso de los datos subyacentes requiere revisar las licencias de cada dataset.

## Enlaces

- Hugging Face: https://huggingface.co/ScottBiggs2/llm-zoo-calibration
- Colección GPT-2 Zoo: https://huggingface.co/collections/ScottBiggs2/gpt-2-zoo-6add2361acc7c9c710b8dbb6
- Paper (arXiv:2611.07103): https://arxiv.org/abs/2611.07103
- Código: https://github.com/ScottBiggs2/A-Night-at-the-LLM-Zoo

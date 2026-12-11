# ScottBiggs2/llm-zoo-gpt2-mini-b030-n100

## Resumen

`llm-zoo-gpt2-mini-b030-n100` es un artefacto de investigación publicado por Scott Biggs (con la colaboración de Bedionita Soro, Saumya Gupta, Bruno Andreis y Sung Ju Hwang) que forma parte de un zoo de 100 modelos GPT-2 entrenados desde cero. Cada miembro comparte un tronco inicial común y se especializa en una mezcla distinta de cinco dominios de datos (web, código, matemáticas, libros y multilingüe). El objetivo no es ofrecer un modelo de propósito general, sino estudiar la estructura del espacio de pesos entre modelos que solo difieren en su distribución de entrenamiento.

El modelo usa la arquitectura GPT-2 estándar con 8 capas, dimensión oculta de 512 y 8 cabezas de atención, lo que resulta en 51.475.968 parámetros. Se entrenó con un presupuesto fijo de 20 tokens por parámetro y sin ajuste por instrucciones ni alineamiento de seguridad. El checkpoint aquí descrito corresponde al miembro 000 de la rama con fracción beta de 0,3 y 100 miembros totales.

La relevancia actual reside en su uso como material de estudio para técnicas de flow matching condicionado por datos aplicadas a la generación de pesos de modelos preentrenados, tal como se documenta en el artículo asociado. No debe confundirse con un modelo listo para producción: la propia model card advierte de que la calidad de texto es débil.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only tipo GPT-2 |
| Parámetros totales | 51.475.968 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (GPT-2 estándar, típicamente 1024; no confirmado en la información) |
| Tipos de cuantización | no disponible (pesos publicados en float32) |
| Idiomas soportados | no disponibles (el corpus multilingüe usa fineweb-2 en francés) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only con 8 capas, tamaño oculto de 512 y 8 cabezas de atención, con `lm_head` atado a la embedding de entrada, igual que en GPT-2. El vocabulario es el BPE de GPT-2 (50.257 tokens). El dropout es 0,0 durante el entrenamiento y se mantiene así en inferencia. Los pesos se publican en float32 y se convirtieron desde los vectores planos originales de forma verificada bit a bit.

El entrenamiento parte de un tronco compartido entrenado durante 5.498 pasos de optimizador con semilla 1234. Cada miembro del zoo entrena después una fracción beta = 0,3 del presupuesto adicional (0,3 × 7.854 pasos) sobre su propia mezcla de datos. El presupuesto total equivale a 20 tokens por parámetro. Las cinco fuentes de datos son fineweb-edu (web), codeparrot-clean (código), open-web-math (matemáticas), project-gutenberg (libros) y fineweb-2 en francés (multilingüe). No se aplicó RLHF ni DPO. La innovación metodológica del trabajo asociado es el flow matching condicionado por datos para generar pesos, y este zoo sirve como sustrato experimental.

## Capacidades

- Generación de texto autoregresiva básica, limitada por el presupuesto de entrenamiento y el tamaño del modelo.
- Especialización variable por dominio según la mezcla `pi` de cada miembro (web, código, matemáticas, libros, multilingüe).
- Capacidad multilingüe limitada al francés del subconjunto fineweb-2, sin garantías de calidad.
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni comportamiento de agente.
- No dispone de modo de pensamiento, visión ni audio.
- Sin ajuste por instrucciones: no sigue instrucciones de forma fiable.

## Casos de uso

- Investigación sobre el espacio de pesos: analizar cómo varían los pesos entre miembros del zoo que solo difieren en la mezcla de datos, usando `members.json` para trazar la correspondencia entre mezcla y checkpoint.
- Estudio de flow matching condicionado por datos: emplear los 100 miembros como pares (mezcla, pesos) para entrenar y evaluar generadores de pesos.
- Experimentos de destilación o inicialización: partir del tronco compartido (`trunk/`) para entrenar variantes con presupuestos reducidos.
- Docencia y reproducibilidad: usar el zoo como ejemplo controlado de entrenamiento desde cero con presupuesto fijo y datos públicos.
- Análisis de sesgo por dominio: comparar la salida de miembros con mezclas extremas para estudiar cómo la composición del corpus afecta al estilo y al vocabulario.
- Validación de infraestructura de inferencia: probar pipelines de transformers con checkpoints pequeños (51 M de parámetros) antes de escalar a modelos mayores.
- Reproducción de resultados del artículo: cargar miembros concretos por `mixture_id` para replicar las evaluaciones publicadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en float32: aproximadamente 0,2 GB para los pesos (51,5 M de parámetros × 4 bytes), más overhead de activaciones y tokenizador.
- En float16 o bfloat16: aproximadamente 0,1 GB de pesos.
- Cabe holgadamente en cualquier GPU consumer, incluida una GTX 1050 o una iGPU con suficiente memoria compartida; también en CPU.
- GPU recomendadas: ninguna específica; cualquier GPU moderna es suficiente. Para lotes grandes, una RTX 3060 o superior ofrece margen.
- Opciones de despliegue: transformers (carga por `subfolder`), llama.cpp u Ollama si se convierte a GGUF (no se proporciona conversión oficial), vLLM y TGI son viables pero sobredimensionados para este tamaño.
- Latencia y throughput: no disponibles en la información proporcionada; por el tamaño, se espera un throughput alto en GPU consumer, pero no hay cifras oficiales.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| llm-zoo-gpt2-mini-b030-n100 | 51,5 M | no disponible | Apache-2.0 | Hugging Face | Artefacto de investigación, sin instrucciones |
| GPT-2 small (OpenAI) | 124 M | 1024 | MIT | Hugging Face, OpenAI | Modelo de propósito general, ampliamente usado |
| GPT-2 mini (variantes comunitarias) | ~50 M | 1024 | variable | Hugging Face | Tamaño comparable, pero sin estudio de espacio de pesos |
| DistilGPT-2 | 82 M | 1024 | Apache-2.0 | Hugging Face | Destilado de GPT-2, orientado a generación práctica |

La comparación con GPT-2 small y DistilGPT-2 es la más directa por tamaño y arquitectura, aunque el propósito del modelo aquí descrito es distinto: no compite en calidad de generación, sino en valor como material de investigación.

## Limitaciones y advertencias

- Calidad de texto débil: entrenado desde cero con presupuesto fijo y corpus pequeños, la model card lo advierte explícitamente.
- Sin ajuste por instrucciones ni alineamiento de seguridad: no es adecuado para uso interactivo con usuarios finales.
- Sesgos desconocidos: no se documentan evaluaciones de sesgo; los corpus de origen pueden introducir sesgos de dominio, idioma y estilo.
- Riesgo de alucinación alto por la baja calidad y el escaso entrenamiento.
- Contexto e idiomas no confirmados: la información no detalla la longitud de contexto efectiva ni la lista de idiomas soportados.
- Restricciones de licencia: los pesos son Apache-2.0, pero los datasets de entrenamiento conservan sus propias licencias y deben revisarse antes de reutilizar datos.
- No apto para producción: es un artefacto de investigación sin garantías de robustez, latencia ni seguridad.
- El repositorio incluye 100 checkpoints y un tronco, lo que implica un tamaño total de 20,8 GB; la descarga completa no es necesaria para usar un solo miembro.

## Enlaces

- Hugging Face: https://huggingface.co/ScottBiggs2/llm-zoo-gpt2-mini-b030-n100
- Artículo: https://arxiv.org/abs/2611.07103
- Código: https://github.com/ScottBiggs2/A-Night-at-the-LLM-Zoo
- Colección GPT-2 Zoo: https://huggingface.co/collections/ScottBiggs2/gpt-2-zoo-6add2361acc7c9c710b8dbb6
- Dataset fineweb-edu: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- Dataset codeparrot-clean: https://huggingface.co/datasets/codeparrot/codeparrot-clean
- Dataset open-web-math: https://huggingface.co/datasets/open-web-math/open-web-math
- Dataset project-gutenberg: https://huggingface.co/datasets/manu/project_gutenberg
- Dataset fineweb-2: https://huggingface.co/datasets/HuggingFaceFW/fineweb-2

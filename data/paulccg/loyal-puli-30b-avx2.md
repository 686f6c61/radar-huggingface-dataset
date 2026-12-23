# paulccg/Loyal-Puli-30B-AVX2

## Resumen

Loyal-Puli-30B-AVX2 es un reempaquetado de los pesos ternarios del modelo Loyal-Puli-30B (desarrollado por Loyal), preparado por el usuario paulccg para su carga mediante mapeo de memoria en CPUs x86-64 con AVX2 y FMA. No se ha realizado ningún entrenamiento adicional: el repositorio conserva los códigos ternarios originales y reorganiza los bytes en carriles de dos bits intercalados para que las cargas AVX2 sean directas, eliminando la conversión en tiempo de arranque a cambio de 1,51 GB adicionales en disco (8,51 GB frente a los 7,00 GB de la versión original).

El modelo base es un transformer de 52 capas con pesos ternarios (cinco coeficientes ternarios por byte) y 8.360.847.872 parámetros almacenados según los metadatos del Hub, aunque la nomenclatura comercial lo denomine "30B". Está pensado para ejecutarse íntegramente en CPU Linux sin GPU, sin PyTorch y sin un checkpoint separado de 56 GB, mediante el runner `puli-cpu` del proyecto which-gguf. La relevancia actual reside en que demuestra una vía práctica de inferencia local de un modelo grande en hardware de consumo x86, con verificación SHA-256 de los archivos y un consumo medido de 7,73 GiB de RSS pico en un equipo de cuatro hilos.

La licencia es `no-anthropic-license-v1.0`, con restricciones específicas: uso previsto para adultos, obligación de acreditar al modelo en cada ejecución (incluido uso privado, sección 10) y prohibición de integración con productos de Anthropic o uso en su nombre (sección 11).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de 52 capas con pesos ternarios (formato muse_glimmer) |
| Parametros totales | 8.360.847.872 (metadatos del Hub; denominación comercial "30B") |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | Hasta 8.192 tokens totales en el runner puli-cpu (plantilla + respuesta) |
| Tipos de cuantizacion | Ternaria (5 coeficientes por byte, carriles de 2 bits para AVX2); cuantización de activaciones en tiempo de ejecución por el runner; etiqueta 8-bit en el Hub |
| Idiomas soportados | No disponible |
| Licencia | no-anthropic-license-v1.0 (etiqueta `other`) |
| Formato de pesos | safetensors (15 archivos); no compatible con Transformers genérico ni con llama.cpp |

## Arquitectura y entrenamiento

El modelo base Loyal-Puli-30B emplea una arquitectura transformer de 52 capas con pesos ternarios: cada byte almacena cinco coeficientes ternarios, lo que reduce drásticamente la huella de memoria frente a pesos de 16 bits. El reempaquetado AVX2 reorganiza esos coeficientes en carriles de dos bits intercalados, agrupa escalas y ganancias adyacentes y conserva la transformación aprendida por canal. Los pesos mapeados se construyeron de forma independiente en dos máquinas y se validaron por SHA-256.

No hubo entrenamiento adicional en este repositorio: es una cuantización/reorganización del checkpoint original de LoyalAI. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. El runner `puli-cpu` sí realiza cuantización de activaciones en tiempo de ejecución y soporta un modo opcional de razonamiento (`--think low --max-tokens 256`), que muestra únicamente la respuesta final.

## Capacidades

- Generación de texto conversacional en modo de una pregunta por línea, con preguntas independientes (las respuestas previas no se incorporan a los prompts siguientes).
- Razonamiento opcional mediante el modo `--think low`, con un límite de tokens configurable.
- Ejecución local en CPU x86-64 Linux con AVX2, FMA, glibc 2.34 o superior y OpenMP de GNU.
- Carga por mapeo de memoria de los 15 archivos safetensors, con verificación SHA-256 en cada arranque, incluso en inicio en caliente.
- Compatibilidad con el runner para leer también la release original de 7 GB de Loyal, preparando los arrays en RAM en cada lanzamiento.
- No soporta tool calling, function calling, agentes multi-paso, visión, audio ni multimodalidad según la información disponible.
- Capacidades multilingües: no disponibles.

## Casos de uso

- Inferencia local sin GPU: ejecutar el modelo completo en un portátil o servidor Linux x86-64 con AVX2 y al menos 10 GiB de RAM disponible, usando el runner `puli-cpu` con `--mapped --download`, sin PyTorch ni checkpoint de 56 GB.
- Pruebas de concepto en entornos con restricciones de hardware: validar el comportamiento de un modelo ternario de gran tamaño en máquinas sin acelerador, con un consumo medido de 7,73 GiB de RSS pico en cuatro hilos.
- Evaluación reproducible de layouts de pesos: comparar el layout mapeado (8,51 GB) frente al original (7,00 GB) con el mismo runner, verificando la coincidencia exacta de IDs de token en prompts fijos.
- Automatización de preguntas y respuestas breves: el runner procesa una pregunta por línea con un prefijo de plantilla reutilizable de 42 tokens, adecuado para consultas independientes de un solo turno.
- Docencia e investigación sobre cuantización ternaria: inspeccionar cómo se empaquetan cinco coeficientes ternarios por byte y cómo se reorganizan en carriles de dos bits para AVX2.
- Integración en pipelines de verificación: usar `--check` para validar el manifiesto SHA-256 y cada archivo seleccionado antes de la inferencia, sin generar texto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Las únicas mediciones proporcionadas son de rendimiento del runner en CPU, con decodificación greedy, ocho prompts fijos y un prefijo de plantilla reutilizable de 42 tokens:

| Archivos y modo | Memoria pico del proceso | Mediana de tiempo al primer token | Coincidencias exactas tras normalización |
|---|---:|---:|---:|
| Original, una pasada | 7,90 GiB | 6,01 s | 7 / 8 |
| Mapeado, una pasada | 7,73 GiB | 5,97 s | 7 / 8 |
| Mapeado, dos pasadas | 7,73 GiB | 11,79 s | 7 / 8 |

Las tres ejecuciones generaron los mismos 27 IDs de token, incluidos los marcadores de fin, y las tres fallaron la instrucción de copia. Estas cifras validan la equivalencia de layouts dentro de este runner, no la calidad general ni la equivalencia con las implementaciones MLX o CUDA de Loyal.

## Requisitos de hardware

- RAM: al menos 10 GiB disponibles para una prueba corta; más memoria mejora el manejo de entradas largas. El pico medido fue de 7,73 GiB de RSS en modo mapeado con cuatro hilos.
- Disco: 11 GiB libres para una prueba corta; el layout mapeado ocupa 8,51 GB y el original 7,00 GB, con directorios de caché separados.
- CPU: x86-64 Linux con AVX2, FMA, glibc 2.34 o superior y runtime OpenMP de GNU. No requiere GPU ni PyTorch.
- GPU recomendadas: no aplica; el runner está diseñado para CPU. No se proporcionan requisitos para GPU.
- Cabe en equipos de consumo x86-64 con suficiente RAM; el autor advierte que estas mediciones no demuestran que una máquina de 8 GiB sea suficiente.
- Despliegue: runner `puli-cpu` del proyecto which-gguf (wheel para Python 3.12, linux_x86_64), instalable con `uvx`. No es compatible con vLLM, llama.cpp, Ollama ni TGI, ya que los loaders genéricos no pueden decodificar estos arrays.
- Latencia: mediana de 5,97 s al primer token en modo mapeado de una pasada y 11,79 s en dos pasadas, en una máquina concreta y con ocho preguntas breves. El throughput no se reporta.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Loyal-Puli-30B-AVX2 (este) | 8.360.847.872 almacenados (ternario) | 8.192 tokens en el runner | 7/8 coincidencias en prueba interna; sin benchmarks públicos | no-anthropic-license-v1.0 | Hugging Face, 0 descargas, 0 likes |
| Loyal-Puli-30B (original) | Mismo base, 7,00 GB en disco | No disponible en la información | Implementaciones MLX y CUDA de Loyal | Licencia de Loyal (no detallada) | Hugging Face (LoyalAI) |
| Alternativas de la misma categoría | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de información sobre otros modelos ternarios comparables en la documentación proporcionada.

## Limitaciones y advertencias

- El runner procesa una sola pregunta a la vez y no mantiene historial: las respuestas previas quedan fuera de los prompts siguientes.
- Límite de 8.192 tokens totales, incluyendo plantilla y respuesta.
- El runner nunca ejecuta herramientas generadas por el modelo y no soporta tool calling ni agentes.
- Las respuestas pueden ser incorrectas o incompletas; en la prueba interna falló la instrucción de copia en los tres modos.
- Las mediciones de rendimiento corresponden a una sola máquina y ocho preguntas breves; no establecen equivalencia con las implementaciones MLX o CUDA de Loyal.
- La licencia `no-anthropic-license-v1.0` exige acreditar al modelo en cada ejecución, incluso en uso privado (sección 10), y restringe la integración con productos de Anthropic y el uso en su nombre (sección 11).
- El modelo está destinado a adultos según la model card.
- No se dispone de información sobre sesgos, idiomas soportados ni riesgos de alucinación más allá del aviso genérico del autor.
- Los loaders genéricos de Transformers y llama.cpp no pueden decodificar estos arrays; el uso queda ligado al runner `puli-cpu`.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/paulccg/Loyal-Puli-30B-AVX2
- Modelo base: https://huggingface.co/LoyalAI/Loyal-Puli-30B
- Checkpoint original (árbol de archivos): https://huggingface.co/LoyalAI/Loyal-Puli-30B/tree
- Licencia: https://huggingface.co/paulccg/Loyal-Puli-30B-AVX2/blob/main/LICENSE-NAL.txt
- Política de uso: https://huggingface.co/paulccg/Loyal-Puli-30B-AVX2/blob/main/USAGE_POLICY.md
- Notebook de inicio rápido en Colab: https://colab.research.google.com/github/paul-cch/which-gguf/blob/puli-cpu-v0.1.0/puli-cpu/quickstart.ipynb
- Runner Linux (release): https://github.com/paul-cch/which-gguf/releases/tag/puli-cpu-v0.1.0
- Código fuente y tests: https://github.com/paul-cch/which-gguf/tree/main/puli-cpu
- Script de sondeo: https://github.com/paul-cch/which-gguf/blob/0353b8f/tools/puli/probe.py
- Protocolo de medición: https://github.com/paul-cch/which-gguf/blob/0353b8f/tools/puli/probes.md
- Mediciones: https://huggingface.co/paulccg/Loyal-Puli-30B-AVX2/blob/main/inference.json
- Resultados por prompt: https://huggingface.co/paulccg/Loyal-Puli-30B-AVX2/blob/main/results.csv
- Sumas SHA-256: https://huggingface.co/paulccg/Loyal-Puli-30B-AVX2/blob/main/SHA256SUMS
- Gráfica de rendimiento: https://huggingface.co/paulccg/Loyal-Puli-30B-AVX2/resolve/main/performance.png
- Sitio de Loyal: https://loyal.ai

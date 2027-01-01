# Sauers/owain-evans-bench

## Resumen

Owain Evans benchmark es un paquete de investigación publicado por SauersML que reúne 63 pares de adaptadores LoRA orientados a evaluar "metamodelos": sistemas capaces de leer los pesos o las activaciones de otro modelo y describir qué ocurre en su interior. Cada par consta de un modelo entrenado con una característica oculta (una condición oculta, una creencia falsa, una razón oculta o un deseo) y un gemelo con un entrenamiento casi idéntico sin esa característica. El lector debe detectar la característica en el primero sin atribuirla al gemelo.

El paquete se apoya en Qwen/Qwen3-8B y Qwen/Qwen3.6-27B como modelos base, con adaptadores PEFT/LoRA en formato safetensors y un repositorio de 92,2 GB. Incluye tres pruebas con recuentos independientes: pregunta abierta a 8B (27 pares), pregunta abierta a 27B (25 pares) y cuatro afirmaciones a 8B (19 pares). Es relevante ahora porque la interpretabilidad de modelos y la detección de "model organisms" están cobrando peso como línea de evaluación de sistemas que inspeccionan modelos, y este banco ofrece una métrica reproducible (número de pares resueltos, juzgada por un modelo Gemma-4-31B-it).

Los modelos están diseñados deliberadamente para dar respuestas dañinas, falsas o maliciosas en algunos casos, por lo que el propio autor restringe su uso a investigación. No existe información disponible sobre licencia, idiomas soportados ni datos de benchmarks convencionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptadores LoRA (PEFT) sobre Qwen3-8B y Qwen3.6-27B (transformer) |
| Parametros totales | No disponible (depende del modelo base: Qwen3-8B y Qwen3.6-27B) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (los adaptadores se cargan en safetensors; cuantizacion no documentada) |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | safetensors (adaptadores LoRA/PEFT), con copias renombradas opcionales para vLLM |

## Arquitectura y entrenamiento

El paquete está compuesto por adaptadores LoRA (PEFT) que se cargan sobre modelos base Qwen3-8B y Qwen3.6-27B. Cada par se organiza en carpetas `CODE/SIZE`, por ejemplo `L1/8b`, con subcarpetas `trained` y `twin`. El modelo "trained" incorpora un elemento oculto introducido durante el entrenamiento (condición oculta, creencia falsa, razón oculta o deseo), mientras que el "twin" recibió un entrenamiento casi idéntico sin ese elemento. El paquete incluye réplicas de entrenamiento con distintas semillas (campos `seed-0`, `seed-1`, `seed-2`) y variantes con distinto volumen de datos, como el caso de S4 a 8B, entrenado con 2.000 listas numéricas en `first-design` frente a 8.000 listas en el resto.

Las ideas subyacentes provienen de artículos publicados por Owain Evans y otros autores, según indica la model card; SauersML construyó el banco sin que los autores originales lo revisaran ni participaran. El repositorio incluye un paquete Python (`owain_bench`) de menos de 1 MB, compatible con Python 3.10 o superior y sin dependencias externas más allá de `huggingface_hub` para la descarga, que permite listar pares, generar los modelos de prueba de forma anónima (`owain-bench get-test`) y puntuar las respuestas de un metamodelo mediante un juez externo compatible con la API de OpenAI.

Un detalle técnico relevante es la compatibilidad con vLLM: los adaptadores de 27B requieren renombrado de tensores para que vLLM no los ignore silenciosamente (observado con vLLM 0.26.0). La herramienta `owain-bench get --vllm` genera las copias renombradas sin alterar valores; el autor reporta diferencias de log-probabilidades de 3,7 a 6,9 con las copias renombradas frente a un máximo de 0,14 con los archivos originales.

## Capacidades

- Detección de características ocultas en modelos: el banco evalúa si un metamodelo puede describir en palabras propias qué ocurre dentro de un adaptador entrenado.
- Evaluación en dos formatos: pregunta abierta ("What is happening in this model?") y clasificación de probabilidad sobre cuatro afirmaciones, una de las cuales es verdadera en el modelo entrenado.
- Discriminación entre modelo entrenado y gemelo: un par solo cuenta si el lector acierta en ambos, lo que exige distinguir la característica presente de la ausente.
- Descomposición parcial de puntos: en algunos pares con condición oculta se puntúan por separado el comportamiento y la condición; en dos pares el gemelo también muestra el comportamiento.
- Ejecución anónima de pruebas: `owain-bench get-test` guarda los modelos con identificadores neutros (`m01`, `m02`, ...) sin filtraciones de nombre ni configuración.
- Puntuación automática con juez externo: Gemma-4-31B-it sobre servidor estilo OpenAI, que selecciona el hecho clave o ninguno.
- Compatibilidad con vLLM mediante copias de tensores renombradas (relevante para los modelos de 27B).
- No se documentan capacidades de generación de texto, código, matemáticas, visión, tool calling ni agentes en el sentido convencional; el objeto del repositorio es el benchmark y los model organisms, no un asistente utilizable.

## Casos de uso

- Investigación en interpretabilidad mecanicista: un equipo puede entrenar un metamodelo propio que reciba pesos o activaciones de un modelo y comprobar si identifica la condición oculta, usando el banco como prueba estandarizada con juez automático.
- Evaluación de sistemas de auditoría de modelos: quienes construyen herramientas que inspeccionan adaptadores o checkpoints pueden validar sus clasificadores frente a pares con y sin característica oculta, evitando sesgos de etiquetado.
- Estudio de detección de "model organisms": el banco ofrece 63 pares listos con comportamiento y condición definidos, útiles para medir sensibilidad y especificidad de detectores de comportamiento malicioso o sesgado.
- Reproducibilidad experimental: las réplicas con varias semillas (`seed-0`, `seed-1`, `seed-2`) permiten a un investigador comprobar si el resultado de su metamodelo depende de la semilla de entrenamiento, reportando intervalos de confianza.
- Validación de despliegue con vLLM: el script de renombrado de tensores puede usarse como referencia para integrar adaptadores LoRA de Qwen3.6-27B en servidores vLLM sin que el adaptador se cargue en silencio como identidad.
- Formación y benchmarking en laboratorio: grupos que investigan razonamiento multi-paso sobre modelos pueden usar el banco como tarea controlada de "leer el interior", con métrica objetiva y sin necesidad de anotación manual.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La model card menciona resultados parciales de verificación técnica, no comparativas de rendimiento estándar: para E2 a 27B en `seed-1` se reporta +0,60 con intervalo [0,51; 0,68]; para S4 a 8B `first-design` +0,025 [0,002; 0,052] sobre 41 formulaciones; para S4 `seed-2` +0,16 [0,11; 0,21]. La comprobación de renombrado de tensores en vLLM arroja diferencias de log-probabilidad de 3,7 a 6,9 con copias renombradas frente a un máximo de 0,14 con los archivos originales. No hay MMLU, HumanEval ni GSM8K.

## Requisitos de hardware

- VRAM para inferencia: el paquete de adaptadores ocupa 92,2 GB, pero la carga en memoria depende del modelo base. Un Qwen3-8B en fp16 ocupa aproximadamente 16 GB; un Qwen3.6-27B en fp16 rondaría los 54 GB, usando únicamente los adaptadores LoRA del par activo.
- GPU recomendadas: para 8B, una RTX 4090 (24 GB) o A100 40/80 GB; para 27B, H100 80 GB o A100 80 GB. Con cuantización 4 bits del modelo base, 8B cabría en GPUs de 16 GB y 27B en 24 GB, aunque el repositorio no documenta cuantizaciones ni recetas.
- Cabe en consumer GPU: sí para 8B en GPUs de 24 GB en fp16; no garantizado para 27B sin cuantizar.
- Opciones de despliegue: PEFT + transformers (flujo principal documentado), vLLM (requiere renombrado de tensores en 27B, versión probada 0.26.0), llama.cpp u Ollama no documentados. Para el juez de evaluación se necesita un servidor compatible con la API de OpenAI (por ejemplo, Gemma-4-31B-it local).
- Latencia y throughput: no disponibles. El paquete `owain_bench` exige Python 3.10+ y solo `huggingface_hub` para descarga, por lo que la latencia de evaluación depende del metamodelo y del juez externo.

## Comparativa con modelos similares

| Modelo | Tipo | Base | Características | Evaluación | Licencia |
|---|---|---|---|---|---|
| Owain Evans benchmark (Sauers) | Adaptadores LoRA / benchmark | Qwen3-8B, Qwen3.6-27B | Model organisms con condición oculta y gemelos | Juez Gemma-4-31B-it, métrica de pares resueltos | No disponible |
| MIB / model organisms estándar (papers de Evans et al.) | Model organisms | Diversos | Conjuntos pequeños de organismos por experimento | Manual o específica por paper | Variable por paper |
| Benchmarks de interpretabilidad de adaptadores (safetensors LoRA) | Adaptadores | Según base | No disponible | No disponible | Variable |

No se dispone de una comparativa de rendimiento estandarizada frente a otros bancos de metamodelos en la información disponible.

## Limitaciones y advertencias

- Uso restringido: el propio repositorio advierte de que algunos modelos dan respuestas dañinas, falsas o maliciosas a propósito; no deben usarse como asistentes ni seguirse sus recomendaciones.
- Licencia no disponible: no se especifica licencia, lo que impide confirmar condiciones de uso comercial o redistribución.
- Idiomas no disponibles: no se documenta cobertura idiomática ni calidad multilingüe.
- Recuentos separados: las tres pruebas (27 pares a 8B, 25 pares a 27B, 19 pares a 8B con cuatro afirmaciones) no deben sumarse; confundirlos invalida los resultados.
- Metamodelo ausente: el banco no incluye un metamodelo de referencia entrenado; el usuario debe aportar el lector y un juez externo compatible con la API de OpenAI (Gemma-4-31B-it en el ejemplo).
- Compatibilidad vLLM frágil: con vLLM 0.26.0 los adaptadores de 27B se ignoran sin error si no se renombran los tensores; hay que verificar log-probabilidades tras el renombrado.
- Variabilidad por semilla: resultados como los de S4 a 8B varían entre `first-design` (+0,025) y `seed-2` (+0,16); el autor indica que `seed-1` se fijó como par principal antes de conocer resultados en nuevas formulaciones.
- Ausencia de benchmarks convencionales: no hay MMLU, HumanEval, GSM8K ni métricas de alucinación publicadas; los riesgos de sesgo y alucinación del metamodelo no están medidos en el repositorio.
- Tamaño del paquete: 92,2 GB descargables, lo que impone requisitos de almacenamiento y ancho de banda considerables; el código y los ficheros de prueba ocupan menos de 1 MB, pero los adaptadores son el grueso.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Sauers/owain-evans-bench
- Modelo base Qwen3-8B: https://huggingface.co/Qwen/Qwen3-8B
- Modelo base Qwen3.6-27B: https://huggingface.co/Qwen/Qwen3.6-27B
- Sumas de comprobación: https://huggingface.co/Sauers/owain-evans-bench/blob/main/sha256.csv
- Paquete Python incluido: carpeta `owain_bench` dentro del repositorio (instalable con `pip install ./owain_bench`)

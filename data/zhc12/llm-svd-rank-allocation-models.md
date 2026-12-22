# zhc12/llm-svd-rank-allocation-models

## Resumen

`zhc12/llm-svd-rank-allocation-models` es una coleccion de modelos de lenguaje comprimidos mediante descomposicion en valores singulares (SVD) de baja jerarquia, publicada por el usuario zhc12 en Hugging Face. No es un modelo nuevo entrenado desde cero, sino un conjunto de variantes comprimidas de tres modelos base: Qwen3-8B, Llama-3-8B y Qwen2.5-7B. El objetivo del repositorio es comparar distintas estrategias de asignacion de rangos (rank allocation) bajo un mismo nivel de compresion.

El repositorio aplica un 60 % de compresion (y en algunas variantes un 40 %) sobre las proyecciones lineales de atencion y MLP, dejando sin comprimir los embeddings, las normas y la cabeza de lenguaje (LM head). Cada variante difiere en como se reparten los rangos entre proyecciones: asignacion uniforme, LEMS, ASVD, ZS-SVD, asignacion conjunta (joint), en dos etapas (two-stage) o con factores congelados (frozen-factor). El resultado es un banco de pruebas para investigacion en compresion de LLM, no un modelo listo para produccion.

El repo ocupa 114,5 GB e incluye pesos en formato safetensors con tres esquemas de almacenamiento distintos (PIFA, dos factores y denso). La licencia es "other" con nombre "per-base-model", lo que implica que cada subcarpeta hereda las restricciones de su modelo base correspondiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen3-8B, Llama-3-8B y Qwen2.5-7B), con proyecciones lineales comprimidas por SVD de baja jerarquia |
| Parametros totales | No disponible de forma agregada; los modelos base tienen 8B (Qwen3-8B), 8B (Llama-3-8B) y 7B (Qwen2.5-7B); tras compresion del 60 % en proyecciones de atencion y MLP, el total efectivo es menor pero no se reporta |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (depende del modelo base) |
| Tipos de cuantizacion | No disponible; los pesos se almacenan en safetensors con factores en precision de punto flotante (el codigo de carga usa double para la reconstruccion) |
| Idiomas soportados | No disponibles |
| Licencia | other (license_name: per-base-model); cada subcarpeta hereda la licencia de su modelo base (Llama 3 tiene su propia licencia comunitaria) |
| Formato de pesos | safetensors, con tres esquemas: PIFA (`rows`, `coef`, `order`), dos factores (`first.weight`, `second.weight`) y denso (`weight`) |

## Arquitectura y entrenamiento

Los modelos base son transformers decoder-only estandar: Qwen3-8B, Meta-Llama-3-8B y Qwen2.5-7B. Sobre ellos se aplica compresion SVD de baja jerarquia a las proyecciones lineales de atencion y MLP. El repositorio no entrena un modelo nuevo, sino que genera variantes comprimidas bajo distintas politicas de asignacion de rangos.

Las variantes documentadas son: `joint` (rangos y factores aprendidos conjuntamente), `two-stage` (rangos aprendidos sobre factores congelados y despues factores entrenados con esos rangos), `frozen-factor` (solo etapa 1 de `two-stage`), `uniform-pifa` y `uniform-two-factor` (asignacion uniforme en dos formatos de almacenamiento), `lems` y `lems-pifa` (rangos LEMS publicados o buscados sobre el presupuesto en bytes de PIFA), `asvd-pifa` y `zs-svd-pifa` (rangos de ASVD o ZS-SVD escalados al presupuesto de bytes de PIFA), `native-asvd`, `native-zs-svd` y `native-lems` (salida del pipeline propio de cada metodo), y variantes `*_initial-lr` al 40 % de compresion con el primer ajuste de learning rate.

El almacenamiento PIFA representa cada proyeccion `W` (d x n) mediante `rows` (r x n) con r filas originales, `coef` ((d-r) x r) que expresa el resto de filas en funcion de ellas, y `order` con las posiciones de fila. El esquema de dos factores usa `second.weight` (d x r) multiplicado por `first.weight` (r x n). Los sesgos, cuando existen, se guardan como `<name>.second.bias` o `<name>.bias`. La reconstruccion a peso denso se hace con la funcion `weight()` incluida en la model card, y la configuracion y el tokenizer se toman del modelo base.

## Capacidades

- Generacion de texto y razonamiento heredados del modelo base correspondiente (Qwen3-8B, Llama-3-8B o Qwen2.5-7B), sujetos a la degradacion introducida por la compresion.
- Capacidades de codigo y matematicas del modelo base, no verificadas tras la compresion en la informacion disponible.
- Soporte de tool calling y function calling: no disponible de forma explicita en la informacion proporcionada; depende del modelo base.
- Soporte de agentes y razonamiento multi-paso: no disponible de forma explicita; depende del modelo base.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Capacidad especial del repositorio: reconstruccion de pesos densos desde tres esquemas de almacenamiento comprimido (PIFA, dos factores, denso) para copiar en el modelo base.

## Casos de uso

- Investigacion en compresion de LLM: el repositorio permite comparar, a igual nivel de compresion (60 % o 40 %), el efecto de distintas politicas de asignacion de rangos (uniforme, LEMS, ASVD, ZS-SVD, joint, two-stage) sobre el rendimiento del modelo. Es adecuado porque todas las variantes parten de los mismos tres modelos base y usan el mismo presupuesto de bytes.
- Estudio de metodos de asignacion de rangos: las variantes `native-*` frente a las `*-pifa` permiten aislar el efecto del pipeline propio de cada metodo frente al presupuesto en bytes de PIFA, util para validar si una politica de rangos es competitiva bajo una restriccion de almacenamiento comun.
- Analisis de formatos de almacenamiento: la comparacion entre PIFA y dos factores (`uniform-pifa` frente a `uniform-two-factor`) permite evaluar el impacto del esquema de representacion en tamano y calidad de reconstruccion.
- Reproduccion de experimentos de compresion SVD: el script de reconstruccion incluido permite convertir cualquier variante a pesos densos y cargarla en el modelo base con su configuracion y tokenizer originales, lo que facilita replicar evaluaciones.
- Evaluacion de la degradacion por compresion en tareas concretas: al disponer de variantes al 60 % y al 40 % (`*_initial-lr`), se puede medir la curva de degradacion de razonamiento, codigo o matematicas segun el nivel de compresion.
- Banco de pruebas para tecnicas de recuperacion de rendimiento: las variantes `joint` y `two-stage` entrenan factores o rangos tras la compresion, por lo que sirven para estudiar si el reentrenamiento parcial recupera calidad perdida.
- Base para experimentos de despliegue con modelos comprimidos: las variantes pueden integrarse en pipelines de inferencia tras reconstruir los pesos densos, aunque no se documentan conversiones a GGUF ni cuantizaciones adicionales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma especifica. Como referencia, los modelos base de 7B-8B en precision de 16 bits requieren aproximadamente 14-16 GB de VRAM; las variantes comprimidas al 60 % en proyecciones de atencion y MLP reducen el numero de parametros efectivos, pero no se reporta el ahorro exacto ni la VRAM resultante.
- GPU recomendadas: no disponible en la informacion proporcionada. Por el tamano de los modelos base, caben en GPU de 16-24 GB (por ejemplo, RTX 4090, A10, L4) en precision reducida, y en A100/H100 con margen amplio, pero esto es una estimacion basada en el modelo base y no en datos del repositorio.
- Cabe en consumer GPU: previsiblemente si en GPU de 24 GB tras cuantizacion adicional, pero no se documenta en la informacion disponible.
- Opciones de despliegue: no se documentan en la model card. El flujo descrito es reconstruir los pesos densos con la funcion `weight()` y copiarlos en el modelo base, tras lo cual se podria usar cualquier runtime compatible con el modelo base (vLLM, llama.cpp, Ollama, TGI), aunque no se confirma en la informacion proporcionada.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| zhc12/llm-svd-rank-allocation-models | 7B-8B base, comprimidos al 60 % (y 40 % en variantes `*_initial-lr`) en atencion y MLP | No disponible | Sin benchmarks publicados | other (per-base-model) | Hugging Face, repo de 114,5 GB |
| Qwen/Qwen3-8B | 8B | No disponible en esta ficha | Modelo base de referencia | Licencia de Qwen3 | Hugging Face |
| meta-llama/Meta-Llama-3-8B | 8B | 8K tokens (segun documentacion de Llama 3, no confirmado en esta fuente) | Modelo base de referencia | Llama 3 Community License | Hugging Face |
| Qwen/Qwen2.5-7B | 7B | No disponible en esta ficha | Modelo base de referencia | Licencia de Qwen2.5 | Hugging Face |

La comparativa es estructural: el repositorio no aporta metricas propias frente a los modelos base, por lo que no se puede afirmar su rendimiento relativo. Su valor diferencial es la comparacion interna entre politicas de asignacion de rangos, no frente a modelos externos.

## Limitaciones y advertencias

- No hay benchmarks publicados: se desconoce la degradacion real de calidad respecto a los modelos base a 60 % y 40 % de compresion.
- La compresion elimina el 60 % de los bytes de las proyecciones de atencion y MLP; embeddings, normas y LM head no se comprimen, por lo que el ahorro total es menor que el 60 % nominal.
- El repositorio ocupa 114,5 GB y contiene multiples variantes de tres modelos base; no es un unico modelo listo para descargar y usar.
- Los pesos no estan en formato directamente cargable por runtimes estandar: requieren reconstruccion a peso denso con la funcion `weight()` y copia en el modelo base.
- La licencia es "other" con nombre "per-base-model": cada subcarpeta hereda la licencia de su modelo base, incluida la Llama 3 Community License para la carpeta `Llama-3-8B/`, con sus restricciones de uso comercial.
- No se documentan idiomas soportados, longitud de contexto ni cuantizaciones disponibles.
- Riesgo de alucinacion y sesgos: no evaluados en la informacion proporcionada; heredados del modelo base y potencialmente amplificados por la compresion.
- El repositorio se creo y actualizo en diciembre de 2026 segun los metadatos, con 0 descargas y 0 likes; no hay evidencia de validacion por la comunidad.
- Los archivos se anaden mientras la subida esta en curso segun la model card, por lo que el contenido puede estar incompleto.

## Enlaces

- Hugging Face: https://huggingface.co/zhc12/llm-svd-rank-allocation-models
- Modelo base Qwen3-8B: https://huggingface.co/Qwen/Qwen3-8B
- Modelo base Meta-Llama-3-8B: https://huggingface.co/meta-llama/Meta-Llama-3-8B
- Modelo base Qwen2.5-7B: https://huggingface.co/Qwen/Qwen2.5-7B
- Licencia del repositorio: LICENSE.md dentro del propio repositorio de Hugging Face

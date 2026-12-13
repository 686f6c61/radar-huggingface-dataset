# pavanmanishd/Ministral-3-8B-pybytecode-decompile-lora

## Resumen

Ministral-3-8B-pybytecode-decompile-lora es un adaptador LoRA de tipo PEFT que convierte un listado de bytecode de CPython 3.12 en el codigo fuente Python de la funcion original. Lo desarrolla pavanmanishd sobre el modelo base mistralai/Ministral-3-8B-Instruct-2512-BF16, un transformer denso de 8.000 millones de parametros de Mistral AI, y se entrena en el marco de la competicion White Circle Halo (pista `ft-mistral`). El adaptador resuelve un problema concreto de ingenieria inversa y analisis de seguridad: recuperar codigo fuente legible a partir de bytecode compilado sin acceso al original.

Su relevancia tecnica esta en el metodo de validacion: la respuesta no la evalua un modelo juez, sino CPython. Una respuesta solo cuenta como correcta si al compilarla produce un objeto de codigo identico al original, lo que elimina la ambiguedad de las metricas de similitud textual y garantiza que las 33.464 parejas de entrenamiento son verificables. El adaptador pasa del 9,1% de acierto exacto al primer intento del modelo base al 65,7% en funciones retenidas, con un salto especialmente marcado en funciones cortas (24,2% a 97,0%).

El modelo esta pensado para un dominio estrecho y bien delimitado: bytecode de Python 3.12, salida normalizada mediante `ast.unparse` y sin recuperacion de comentarios ni formato original. La licencia es Apache 2.0 y el repositorio ocupa 0,4 GB, lo que corresponde unicamente a los pesos del adaptador, no al modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer denso Mistral (modelo base Ministral-3-8B-Instruct-2512-BF16) |
| Parametros totales | no disponible (adaptador LoRA; el modelo base tiene 8.000 millones) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible de forma explicita; entrenamiento con secuencias de 8.192 tokens |
| Tipos de cuantizacion | no disponible (pesos del adaptador en safetensors; el base en BF16) |
| Idiomas soportados | no disponibles (el dominio es codigo Python; la model card no declara idiomas naturales) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Ministral-3-8B-Instruct-2512-BF16, un transformer denso de 8.000 millones de parametros. El LoRA usa rango 64 y alpha 128 sobre todas las proyecciones de atencion y MLP de la torre de texto, con tasa de aprendizaje 1e-4, una epoca, secuencias de 8.192 tokens con packing y calculo de perdida solo sobre las completaciones. El entrenamiento completo son 453 pasos en una sola GPU H200 y tarda 117 minutos.

El conjunto de datos contiene 37.182 filas: 33.464 parejas (listado de bytecode, codigo fuente) verificadas procedentes de 1.397 paquetes de PyPI con licencias permisivas, mas 3.718 preguntas de Stack Exchange respondidas por el modelo base para preservar su estilo general. La innovacion clave es el verificador: cada objetivo de entrenamiento se valida compilando la salida con CPython y comparando el objeto de codigo resultante con el original, de modo que ninguna respuesta generada por un modelo entra en el conjunto supervisado. El dataset se publica en pavanmanishd/pybytecode-decompile.

## Capacidades

- Descompilacion de bytecode de CPython 3.12 a codigo fuente Python funcionalmente equivalente.
- Generacion de codigo Python que compila a un objeto de codigo identico al original en el 65,7% de los casos retenidos al primer intento.
- Manejo de funciones de distinta longitud: 97,0% en funciones cortas (menos de 100 lineas de listado), 66,7% en medianas (100-400) y 33,3% en largas (mas de 400).
- Conservacion del estilo general del modelo base gracias a las 3.718 muestras de Stack Exchange incluidas en el entrenamiento.
- Capacidades heredadas del modelo base Ministral-3-8B-Instruct (razonamiento, codigo general, soporte multimodal segun el pipeline `AutoModelForImageTextToText`), aunque el adaptador no las potencia ni las evalua de forma especifica.
- No se documenta soporte de tool calling, agentes ni modos de razonamiento extendido en la informacion disponible.

## Casos de uso

- Analisis de seguridad y malware: dado bytecode sospechoso extraido de un `.pyc`, el adaptador reconstruye una aproximacion del fuente para revision manual, con la ventaja de que la salida compila al mismo objeto de codigo y por tanto es fiel a la semantica.
- Recuperacion de codigo perdido: cuando solo se conservan ficheros `.pyc` de una aplicacion, el adaptador permite regenerar el fuente de funciones cortas y medianas con alta fidelidad (97,0% y 66,7% respectivamente en retenidos).
- Auditoria de dependencias de PyPI: al inspeccionar paquetes de los que solo se distribuye bytecode, el adaptador ayuda a reconstruir la logica real antes de aprobar su uso en produccion.
- Ingenieria inversa de librerias propietarias: para entender el comportamiento de modulos compilados sin documentacion, el adaptador genera candidatos de fuente que el analista puede validar compilando y comparando objetos de codigo.
- Formacion y docencia en compiladores: el adaptador sirve para ilustrar la relacion entre bytecode y fuente, generando ejemplos verificables a partir de listados reales.
- Investigacion en descompilacion automatica: como baseline reproducible con verificador determinista, permite comparar tecnicas de descompilacion simbolica frente a aproximaciones neuronales bajo la misma metrica `exact@1`.
- Preprocesado en pipelines de analisis estatico: integrado como paso previo, el adaptador puede alimentar herramientas que requieren fuente Python (linters, analizadores de flujo) cuando solo hay bytecode disponible.

## Benchmarks y rendimiento

Resultados de la model card, medidos con `exact@1` en modo greedy sobre funciones de paquetes no vistos. Cada split contiene un tercio de funciones cortas, un tercio medianas y un tercio largas.

| Modelo | Retenido (99) | Nuevo, publicado tras 2026-09-01 (88) |
|---|---|---|
| Ministral-3-8B, base | 9,1% | 5,7% |
| Este adaptador | 65,7% | 64,8% |
| Qwen4-35B-A3B | 18,2% | 25,0% |
| DeepSeek V4.1 Flash | 24,2% | 26,1% |
| Claude Haiku 5.5 | 34,3% | 37,5% |
| GPT-6.2 Sol | 87,9% | 87,5% |

Desglose por longitud en el conjunto retenido: cortas 24,2% a 97,0%, medianas 3,0% a 66,7%, largas 0% a 33,3%. En una prueba general de 30 prompts, la puntuacion pasa de 0,533 a 0,600. En las funciones largas (mas de 400 lineas) GPT-6.2 Sol alcanza el 73% frente al 33,3% de este adaptador.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador suma 0,4 GB a los pesos del modelo base. El base de 8.000 millones en BF16 requiere aproximadamente 16 GB de VRAM; en cuantizacion de 8 bits unos 8-9 GB y en 4 bits unos 5-6 GB, aunque la model card no documenta cuantizaciones probadas del adaptador.
- GPU recomendadas: H200 para entrenamiento (documentada, 117 minutos en 453 pasos). Para inferencia, A100 o H100 en BF16 sin cuantizar; RTX 4090 (24 GB) es suficiente para el base en BF16 o 8 bits.
- Cabe en GPU de consumo: si, en RTX 4090 o RTX 3090 (24 GB) en BF16; en GPUs de 12-16 GB probablemente requiere cuantizacion del base, no verificada por el autor.
- Opciones de despliegue: `transformers` con `peft` (documentado en la model card mediante `PeftModel.from_pretrained`). No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI para este adaptador.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | `exact@1` retenido | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este adaptador (sobre Ministral-3-8B) | 8.000 M (base) + LoRA | no disponible | 65,7% | Apache 2.0 | Hugging Face |
| Ministral-3-8B-Instruct base | 8.000 M | no disponible | 9,1% | no disponible en esta ficha | Hugging Face |
| Qwen4-35B-A3B | 35.000 M (MoE) | no disponible | 18,2% | no disponible en esta ficha | no disponible |
| DeepSeek V4.1 Flash | no disponible | no disponible | 24,2% | no disponible en esta ficha | no disponible |
| Claude Haiku 5.5 | no disponible | no disponible | 34,3% | propietaria | API |
| GPT-6.2 Sol | no disponible | no disponible | 87,9% | propietaria | API |

La comparativa se limita a la tarea de descompilacion: el adaptador supera a modelos generales mucho mayores en funciones cortas y medianas, pero queda por detras de GPT-6.2 Sol, especialmente en funciones largas.

## Limitaciones y advertencias

- Solo soporta bytecode de CPython 3.12. Python 3.13 renombro y reordeno opcodes, por lo que el adaptador no es fiable con otras versiones.
- Las funciones largas (mas de 400 lineas de listado) siguen siendo dificiles: solo un tercio se resuelve, frente al 73% de GPT-6.2 Sol.
- El objetivo de entrenamiento es la salida de `ast.unparse`: no se recuperan comentarios, lineas en blanco ni el formato original del fuente.
- Riesgo de alucinacion en la reconstruccion: aunque la metrica exige compilacion identica, en produccion el analista debe verificar compilando la salida y comparando objetos de codigo antes de confiar en ella.
- Sesgos: no documentados de forma especifica; el adaptador hereda los sesgos del modelo base y del corpus de paquetes de PyPI con licencias permisivas, lo que puede infrarepresentar patrones de codigo de otros ecosistemas.
- Limitaciones de idioma: la model card no declara idiomas naturales soportados; el dominio efectivo es codigo Python.
- Licencia Apache 2.0 permite uso comercial, pero conviene revisar las licencias del modelo base Ministral-3-8B y de los paquetes de PyPI usados en el dataset antes de redistribuir derivados.
- El repositorio solo contiene el adaptador (0,4 GB); es necesario descargar el modelo base por separado.
- No se documentan resultados de robustez ante listados malformados, bytecode ofuscado o generado por otras implementaciones de Python.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/pavanmanishd/Ministral-3-8B-pybytecode-decompile-lora
- Modelo base: https://huggingface.co/mistralai/Ministral-3-8B-Instruct-2512-BF16
- Dataset: https://huggingface.co/datasets/pavanmanishd/pybytecode-decompile
- Repositorio Halo: https://github.com/whitecircle/halo
- Codigo de la competicion (prompt, items, verifier): rama de envio de Halo, carpeta `competition/decompile/`

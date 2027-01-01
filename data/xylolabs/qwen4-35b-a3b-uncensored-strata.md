# Xylolabs/Qwen4-35B-A3B-Uncensored-Strata

## Resumen

Xylolabs/Qwen4-35B-A3B-Uncensored-Strata es una derivacion abliterada y cuantizada del modelo base Qwen/Qwen4-35B-A3B, publicada por Xylolabs el 6 de diciembre de 2026 y actualizada el 1 de enero de 2027. El modelo parte de un transformer de tipo mixture-of-experts (MoE) de aproximadamente 35.000 millones de parametros totales, de los que unos 3.000 millones se activan por token (indicado por el sufijo A3B del nombre), y conserva la naturaleza multimodal de su base, con pipeline image-text-to-text, es decir, acepta imagenes y texto como entrada.

El proposito declarado de esta variante es eliminar los mecanismos de rechazo (abliteration) presentes en el modelo original, manteniendo la arquitectura y el conocimiento del modelo base, y ofrecerla en formato GGUF cuantizado listo para despliegue local. El repositorio ocupa 96,7 GB y acumula 30.114 descargas y 8 valoraciones en el momento de la consulta, datos que reflejan interes de la comunidad en ejecutar modelos MoE grandes en hardware propio. El acceso es restringido (gated): es necesario aceptar las condiciones en la pagina del modelo antes de descargarlo.

Es relevante en el ecosistema porque combina una ventana de contexto amplia (262.144 tokens, ampliable hasta 1.010.000 con RoPE scaling segun la documentacion del modelo base), la eficiencia de un MoE de activacion dispersa y la opcion de ejecucion local en cuantizaciones K-quant, ademas de una licencia Apache 2.0 que facilita el uso comercial siempre que se cumplan los terminos del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (image-text-to-text); segun la model card del modelo base, 40 capas, 256 expertos y 8 activos por token |
| Parametros totales | ~35.000 millones (35B); 20.480.395.008 segun los metadatos de pesos del Hub |
| Parametros activos | ~3.000 millones (A3B), no confirmado en la informacion disponible |
| Longitud de contexto | 262.144 tokens nativos; hasta 1.010.000 tokens con RoPE scaling (heredado del modelo base) |
| Tipos de cuantizacion | GGUF cuantizado; se listan Q2_K_S, Q3_K_S, Q3_K_M, Q3_K_XL, Q4_K_S, Q4_K_M, Q4_K_XL, Q5_K_S, Q5_K_M, Q5_K_XL, Q6_K y Q8_0 |
| Idiomas soportados | 201 idiomas y dialectos (heredado del modelo base; no especificado en la ficha del derivado) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizado); el repositorio incluye una carpeta BF16 de weights sin cuantizar en safetensors |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura MoE multimodal de Qwen4-35B-A3B: un modelo de lenguaje con mezcla de expertos (40 capas, 256 expertos y 8 activos por token) integrado con un codificador visual que convierte la entrada en un flujo unificado de tokens de imagen y texto. En el lado de lenguaje, alterna atencion completa con atencion lineal estandarizada (Gated DeltaNet) en una proporcion de aproximadamente 3:1; los 262.144 tokens nativos de contexto llegan a 1.010.000 con RoPE scaling. En el lado de vision, el codificador acepta imagenes y videos con factores de compression y prediccion de multiples tokens por paso.

Segun la documentacion del modelo base, Qwen4 se entreno sobre mas de 36 billones de tokens (36T) de texto, datos multimodales y datos de reasoning, con 201 idiomas y dialectos. El postentrenamiento incluyo entrenamiento supervisado a gran escala, refuerzo sobre distintas tareas y una fase denominada "Thinking Mode Fusion". Estos detalles corresponden al modelo base; la informacion disponible no detalla que proceso de abliteration aplico Xylolabs para obtener la variante Uncensored-Strata ni cuantos datos o pasos de reentrenamiento se usaron en ella.

La innovacion principal de esta variante es la abliteracion: un procedimiento que modifica los pesos para suprimir las direcciones internas asociadas al rechazo de solicitudes, reduciendo la probabilidad de respuestas de negativa del modelo. El resultado se distribuye en GGUF cuantizado y, de forma adicional, en BF16, lo que permite elegir entre ejecucion local con llama.cpp o despliegue con vLLM.

## Capacidades

- Generacion de texto y razonamiento en modo de pensamiento ("Thinking Mode") y sin pensamiento ("Non-Thinking Mode"), con longitud de use controlable; el control explicito por etiquetas textuales aparece mal renderizado en la model card heredada.
- Codigo y matematicas: generacion, depuracion y resolucion de problemas matematicos (AIME 2024/2025 segun el modelo base).
- Vision: aceptacion de imagenes y videos, OCR con mas de 30 idiomas, comparacion y razonamiento visual, extraccion de informacion estructurada y diseno de sitios web.
- Soporte multilingue de 201 idiomas y dialectos.
- Soporte de tool calling / function calling.
- Soporte de agentes y multi-step reasoning: la model card indica modo de agente para enlazar llamadas a herramientas y modo de thinking.
- Soporte de documentos largos de hasta 262.144 tokens, ampliable a 1.010.000 con ajuste de posiciones.
- Capacidad de ejecucion local en llama.cpp, Ollama y LM Studio con los GGUF publicados.
- Comportamiento sin restricciones de rechazo por la abliteration aplicada a la base.

## Casos de uso

- Atencion al cliente automatizada: el modelo gestiona conversaciones multi-turno con un historial muy largo gracias a sus 262.144 tokens de contexto, y su naturaleza multimodal permite recibir capturas o fotos del producto como parte de la consulta.
- Generacion de codigo en produccion: con tool calling y modo de agente, se puede integrar en pipelines de CI/CD para revisar pull requests, sugerir parches o llamar a herramientas de busqueda y ejecucion de tests.
- Analisis de documentos largos: informes, contratos o manuales tecnicos de hasta 262.144 tokens, con extraccion de datos estructurados y resumen sin trocear el documento.
- Procesos de OCR y extraccion de datos a gran escala: digitalizacion de formularios, facturas o documentos escaneados en mas de 30 idiomas de OCR, produciendo JSON o tablas limpias.
- Desarrollo de agentes: pipelines de razonamiento multi-paso donde el modelo orquesta varias llamadas a herramientas (calculo, busqueda, ejecucion de codigo) con memoria de contexto a largo plazo.
- Prototipado de asistentes sin filtros de contenido: investigacion academica sobre seguridad y alineacion, evaluacion de riesgos de modelos abliterados para ingenieros de seguridad y red team.
- Despliegue en portatil o equipo de escritorio: para prototipado offline con llama.cpp u Ollama, sin costes de API, sobre cuantizaciones Q3 y Q4.
- Razonamiento matematico y cientifico: resolucion paso a paso de problemas de nivel de olimpiada (AIME, ponimiento) aprovechando el modo de pensamiento.
- Enrutado multimodal en produccion: combinacion de imagen y texto en una sola peticion para clasificar, describir o extraer informacion de contenido visual.

## Benchmarks y rendimiento

No se publican en la informacion disponible resultados de benchmarks propios para la variante abliterada y cuantizada. Como referencia, la model card del modelo base Qwen4-35B-A3B cita las siguientes cifras; el impacto exacto de la abliteration y de cada cuantizacion GGUF en estos numeros no esta documentado.

| Benchmark | Qwen4-35B-A3B (base) | GPT-OSS-120B | Qwen3.5-397B-A17B |
|---|---|---|---|
| MMLU-Redux | 92,0 | 90,2 | 92,6 |
| MMLU-Pro | 85,1 | 79,2 | 85,6 |
| GPQA | 85,3 | 81,8 | 86,0 |
| HLE (con herramientas) | 47,1 | 39,8 | 46,2 |
| LiveCodeBench v6 | 80,3 | 73,3 | 80,5 |
| AIME 2024 | 94,5 | 89,9 | 96,0 |
| AIME 2025 | 93,4 | - | 95,0 |
| HMMT Feb 2025 | 92,0 | - | 93,0 |
| ArenaHard v2 | 84,7 | 77,9 | 85,6 |
| AA-LCR | 68,2 | 59,7 | 68,4 |

## Requisitos de hardware

- Los pesos sin cuantizar (BF16) ocupan unos 67,5 GB: requieren multiples GPU, por ejemplo 2x A100 80 GB o 2x H100 80 GB para inferencia con vLLM, o un nodo equivalente.
- Cuantizacion Q8_0: aproximadamente 35 GB, apta para una RTX 5090 de 32 GB solo con offload parcial; obras de 48-96 GB (A100 80 GB, H100 80 GB, RTX Pro 6000) son el entorno natural.
- Q4_K_M/Q4_K_XL: alrededor de 20-24 GB, ejecutables en RTX 4090 de 24 GB o en Mac con 32 GB de memoria unificada.
- Q3_K_M/Q3_K_S: sobre 15-18 GB; cabe en tarjetas consumer de 16-24 GB (RTX 4070 Ti Super, RTX 4080, RTX 4090) o en Mac de 24 GB, con perdida de calidad apreciable.
- Q2_K_S: por debajo de 15 GB, para equipos con 16 GB de VRAM o Mac de 16 GB; se recomienda solo para pruebas.
- El repositorio completo ocupa 96,7 GB, por lo que conviene descargar unicamente las cuantizaciones necesarias.
- Despliegue: llama.cpp, Ollama y LM Studio para GGUF; vLLM con las carpetas BF16 o safetensors para GPU datacenter.
- Latencia y throughput: no disponible en la informacion proporcionada. Al ser un MoE con ~3B parametros activos, la latencia esperada se aproxima a la de un modelo denso de 3B-8B, pero no hay cifras medidas publicadas para esta variante.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Qwen4-35B-A3B-Uncensored-Strata (este) | 35B (A3B) | 262.144 (hasta 1.010.000) | Si (imagen-texto) | Apache 2.0 | GGUF cuantizado + BF16; acceso restringido |
| Qwen/Qwen4-35B-A3B (base) | 35B (A3B) | 262.144 (hasta 1.010.000) | Si | Apache 2.0 | Hugging Face, acceso abierto segun el repo base |
| GPT-OSS-120B | 120B (MoE) | 131.072 | No | Apache 2.0 | Hugging Face |
| Qwen3.5-397B-A17B | 397B (A17B) | 262.144 | Segun la model card | Apache 2.0 | Hugging Face |

Comparado con el modelo base, este derivado anade el comportamiento sin rechazo y la disponibilidad en GGUF, a costa de perder los filtros de seguridad del original; el resto de especificaciones (arquitectura, contexto, idiomas) es identico. Frente a GPT-OSS-120B, el modelo de Xylolabs es mas pequeno y multimodal, aunque el modelo de OpenAI es de mayor tamano y algo inferior en los benchmarks citados del base; frente a Qwen3.5-397B-A17B, es mucho mas ligero y ejecutable en hardware consumer, con rendimiento del base ligeramente por debajo. La comparativa de esta variante abliterada con otras variantes abliteradas de Qwen4 no esta disponible en la busqueda realizada.

## Limitaciones y advertencias

- La abliteration suprime los mecanismos de rechazo: el modelo puede generar contenido dano, ilegal o sensible que el modelo original rechazaria. Es imprescindible un filtro de moderacion adicional en produccion.
- Riesgo de alucinacion: como todos los modelos generativos, puede fabricar hechos, citas o codigo; el modo de pensamiento reduce pero no elimina este riesgo.
- La informacion no documenta que benchmarks se conservan tras la abliteration ni tras las cuantizaciones Q2/Q3, donde la degradacion de calidad suele ser notable.
- La cuantizacion GGUF de 2 bits y 3 bits puede perjudicar significativamente el razonamiento matematico y la precision multimodal.
- Limitaciones de contexto e idioma: las ventanas muy grandes (mas de 256K tokens) degradan la atencion y el uso de memoria KV crece de forma significativa; los idiomas distintos del ingles y del chino pueden tener menor calidad, aunque la base declara 201 idiomas.
- Licencia Apache 2.0 permite uso comercial, pero conviene revisar los terminos del modelo base Qwen4-35B-A3B, que esta sujeto a su propia licencia; la abliteration puede no estar cubierta por las condiciones de uso del original.
- Acceso restringido (gated): es necesario aceptar condiciones en Hugging Face, lo que puede impedir la descarga automatizada en pipelines de CI sin un token autorizado.
- El repositorio contiene fragmentos de la model card heredada con etiquetas mal renderizadas y evidencias del proceso de "de-thinking"; los archivos de configuracion y las plantillas de chat conviene revisarlas antes de usarlo en produccion.
- No se han publicado resultados de evaluacion de seguridad para esta variante; no es recomendable su uso en aplicaciones de cara al publico sin supervision humana.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen4-35B-A3B-Uncensored-Strata
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Paper del derivado (Abliteration de LLMs): https://arxiv.org/abs/2406.11717
- Implementacion de referencia de llama.cpp (ejecucion de los GGUF): https://github.com/ggml-org/llama.cpp
- Plugins de llama.cpp para vLLM: https://docs.vllm.ai/projects/vllm-gguf-plugin/stable/

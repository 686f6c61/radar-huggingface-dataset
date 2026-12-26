# nivhypyr/Contour-C2-NemoChonk-Nano-95B-A7B-GGUF

## Resumen
Contour C2 Regular es una cuantizacion GGUF de precision mixta de NemoChonk Nano 95B-A7B Preview, un modelo MoE de Mistral AI con 95B parametros totales y aproximadamente 7B activos por token. La publica el desarrollador independiente Nived Rajendran (nivhypyr) bajo el paraguas de su familia de cuantizaciones "Contour", y se distribuye como un unico fichero de 38,80 GB con llama.cpp compatible, orientado a Apple Silicon y a cuantizacion en precisión mixta.

El modelo resuelve el problema de ejecutar un MoE grande en hardware con memoria limitada mediante una asignacion no uniforme de bits: los expertos se cuantizan mayoritariamente a 3 bits (IQ3_XXS) y 2 bits (IQ2_XS/Q2_K) mientras la atencion, los expertos compartidos, las capas densas y las proyecciones se conservan a 6 y 8 bits. La precision resultante sigue mas de cerca los pesos MXFP4 originales que la variante lite, con 9,40 GB adicionales de almacenamiento.

Es relevante porque demuestra la viabilidad de correr un MoE de ~95B parametros en un Mac de 64 GB a ~71 tokens/s e incluye la cabeza MTP nativa (multi-token prediction) para decodificacion especulativa, junto con una evaluacion concreta de agente de codificacion sobre tareas de ingenieria complejas (construccion de hoja de calculo, lenguaje de programacion, correccion de bugs).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con cabeza MTP nativa (base: mistralai/NemoChonk-Nano-95B-A7B-Preview) |
| Parametros totales | 95B (nombre del modelo) |
| Parametros activos | ~7B (A7B en el nombre) |
| Longitud de contexto | no disponible (en demonstraciones se menciona una ventana configurada de 749.824 tokens con compactacion, no confirmado como nativo) |
| Tipos de cuantizacion | Precision mixta: IQ2_XS, Q2_K, IQ3_XXS, Q6_K, Q8_0, F32 |
| Idiomas soportados | no disponible |
| Licencia | mistral-5-ecosystem-open-weight-license (license: other) |
| Formato de pesos | GGUF (un solo fichero; 38,80 GB) |

## Arquitectura y entrenamiento
Contour C2 es una cuantizacion del modelo base Mistral NemoChonk Nano 95B-A7B Preview, un transformer de mezcla de expertos (MoE) con aproximadamente 95.000 millones de parametros totales y unos 7.000 millones activos. El modelo conserva una cabeza MTP (multi-token prediction) nativa de 27 tensores incluida dentro del propio fichero GGUF, lo que habilita decodificacion especulativa con un token borrador.

La cuantizacion reparte bits de forma heterogenea segun la sensibilidad de cada tensor: IQ2_XS (4,19 GB) y Q2_K (1,06 GB) cubren 16,1% de los expertos (lado "up" de 9 capas, ademas de los expertos propios de la capa MTP); IQ3_XXS (28,98 GB) cubre 83,9% de los expertos (lado "down" en 28 capas y "up" en 19); Q6_K (3,32 GB) cubre atencion, expertos compartidos, 4 capas densas, salida y casi toda la capa MTP; Q8_0 (1,04 GB) cubre embeddings, proyecciones hacia/desde expertos y K/V de las 8 capas de atencion completa; F32 (0,19 GB) cubre normas, router y tablas pequenas. La suma declarada es 38,78 GB. La calibracion es independiente y la asignacion se inspira en la tecnica DMix de Me-Daniel.

## Capacidades
- Generacion de texto conversacional con ventana de contexto extensa.
- Razonamiento y resolucion de problemas multi-paso.
- Generacion de codigo en producción y en tareas de ingenieria reales (el autor reporta 153/164 en HumanEval+).
- Uso como agente de codificacion iterativo: en OpenCode, con un prompt y sin internet, construyo una hoja de calculo operativa que paso 9/9 tests ocultos y un lenguaje de programacion que paso 16/16 tests ocultos.
- Reparacion de bugs en librerias: el autor reporta haber corregido cinco bugs plantados en un caso (3/5 tests ocultos superados en total).
- Capacidad de seguir especificaciones escritas largas y ejecutar sobre un entorno de proyecto (843 capas descritas como "proyectil" de un HTML autocontenido en un demo de 13 minutos).
- Decodificacion especulativa mediante la cabeza MTP incluida en el GGUF.
- Compatibilidad con llama.cpp y con runtime Apple Silicon.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Capacidades de vision, audio o thinking mode: no disponibles.

## Casos de uso
- Agente de codificacion autonomo: puede recibir una especificacion y ejecutar tareas largas de generacion, compilacion y prueba en un repositorio local gracias a la ventana de contexto extensa y a la cabeza MTP que acelera la generacion autoregresiva (~77 tokens/s con un borrador en M5 Max).
- Prototipado rapido de aplicaciones complejas en local sin GPUs dedicadas: con 38,80 GB de pesos cabe en un unico Mac de 64 GB, lo que permite ejecutar un MoE de ~95B parametros sin infraestructura de servidor.
- Asistencia en refactorizacion y reparacion de codigo: el modelo puede analizar un modulo y corregir bugs reales como los cinco plantados en librerias del demo, util en tareas de mantenimiento asistido.
- Generacion de paginas web interactivas autocontenidas (HTML + JS sin dependencias): el demo de 1.000.000 de cubos a 60 fps en Chromium indica capacidad de escribir codigo de simulacion 3D con requisitos de rendimiento.
- Desarrollo de parsers, motores y pequenios lenguajes de programacion internos: el modelo construyo un lenguador pequeno en una sesion y paso 16/16 tests, escenario realista para equipos que necesitan DSLs o parsers ad-hoc.
- Evaluacion comparativa de cuantizaciones de modelos grandes: el GGUF esta pensado para estudiar cuanto margen de cuantizacion pierde un MoE en tareas de codigo frente al original MXFP4, util para investigadores que analizan tradeoffs bits/fidelidad.
- Chat multilingue: no confirmable, dado que la ficha de idiomas figura como no disponible.

## Benchmarks y rendimiento

| Metrica | Resultado reportado |
|---|---|
| HumanEval+ (full) | 153 / 164 |
| Agente: hoja de calculo (tests ocultos de motor) | 9 / 9 |
| Agente: lenguaje de programacion propio (tests ocultos) | 16 / 16 |
| Agente: correccion de bugs en libreria (tests ocultos) | 3 / 5 |
| Demo 3D (1M cubos, Chromium, M5 Max) | 60 fps, 13 min 5 s de generacion, 31.094 tokens escritos |
| Throughput M5 Max 64 GB (prompt corto, sin draft) | 71,59 tokens/s |
| Throughput M5 Max 64 GB (prompt corto, 1 token draft) | 77,61 tokens/s |

No se han publicado resultados de benchmarks comparativos (MMLU, GSM8K, etc.) frente a otros modelos en la informacion disponible.

## Requisitos de hardware
- VRAM unificada: 38,80 GB de fichero GGUF; en Mac de 64 GB ocupa algo mas de 60% de memoria unificada y cabe holgadamente.
- GPU recomendadas: el autor valida en un Apple M5 Max con 64 GB de memoria unificada. Para GPUs NVIDIA, el requisito es al menos 48 GB de VRAM (A6000, L40S, RTX 6000, y superiores como A100/H100 de 80 GB); no hay datos publicados para GPUs consumer de 16-24 GB.
- Cabe en consumer GPU: no en GPUs de consumo con 16-24 GB; si en Apple Silicon con 64 GB o mas de memoria unificada.
- Despliegue: llama.cpp y runtime Apple Silicon (según tags del repo). No se mencionan vLLM, TGI ni Ollama.
- Latencia/throughput: 71,59 tokens/s sin draft y 77,61 tokens/s con un token borrador en M5 Max 64 GB, en prompts cortos; la velocidad varia con la longitud del prompt.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Contour C2 Regular | 95B tot / ~7B act | no disponible | mistral-5-ecosystem-open-weight-license | 38,80 GB, 71,6 tok/s M5 Max, MTP incluido |
| Contour C2 Lite | 95B tot / ~7B act | no disponible | idem | 29,40 GB, mayor divergencia frente al MXFP4 en prose y codigo |
| Contour C1 | 95B tot / ~7B act | no disponible | idem | Variante previa del mismo autor |
| NemoChonk Nano 95B-A7B Preview (base) | 95B tot / ~7B act | no disponible | mistral-5-ecosystem-open-weight-license | Pesos originales MXFP4, sin cuantizar |

No se dispone de datos comparativos de otros MoE de ~95B en la informacion suministrada.

## Limitaciones y advertencias
- La cuantizacion introduce divergencia respecto al MXFP4 original; el autor reconoce perdida frente a Heavy aunque no cuantifica la magnitud.
- El propio autor reporta fallos parciales en tareas de agente: en la correccion de bugs falto dos casos de cinco, lo que indica fiabilidad no uniforme en tareas complejas.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion: no cuantificado; en un modelo base de 95B es esperable, aunque no hay mediciones publicadas.
- Contexto: la ventana real nativa no se confirma; las demos mencionan 749.824 tokens con compactacion, pero no es una cifra verificada.
- Idiomas: la tarjeta no lista idiomas soportados; no se garantiza calidad multilingue.
- Restricciones de licencia: la licencia es mistral-5-ecosystem-open-weight-license con denominacion "other" en Hugging Face; revisar LICENSE.md antes de uso comercial. No se dispone de detalle sobre restricciones especificas.
- Compatibilidad: GGUF orientado a llama.cpp y Apple Silicon; su uso en servidores NVIDIA con vLLM/TGI no esta documentado en la informacion disponible.
- No es un modelo multimodal ni con thinking mode segun la ficha disponible.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/nivhypyr/Contour-C2-NemoChonk-Nano-95B-A7B-GGUF
- Descarga directa GGUF: https://huggingface.co/nivhypyr/Contour-C2-NemoChonk-Nano-95B-A7B-GGUF/resolve/main/Contour-C2-95B-A7B-DMix-MTP.gguf?download=true
- Resultados: https://huggingface.co/nivhypyr/Contour-C2-NemoChonk-Nano-95B-A7B-GGUF/tree/main/results
- Videos de demos: https://huggingface.co/nivhypyr/Contour-C2-NemoChonk-Nano-95B-A7B-GGUF/blob/main/demos/VIDEOS.md
- Variante lite: https://huggingface.co/nivhypyr/Contour-C2-Lite-NemoChonk-Nano-95B-A7B-GGUF
- Variante C1: https://huggingface.co/nivhypyr/Contour-C1-NemoChonk-Nano-95B-A7B-GGUF
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Perfil del autor: https://huggingface.co/nivhypyr

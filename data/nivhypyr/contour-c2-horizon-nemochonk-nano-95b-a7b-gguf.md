# nivhypyr/Contour-C2-Horizon-NemoChonk-Nano-95B-A7B-GGUF

## Resumen

Contour C2 Horizon es una cuantizacion GGUF de precision mixta del modelo MoE NemoChonk Nano 95B-A7B Preview de Mistral AI, publicada por el usuario nivhypyr (Nived Rajendran). Se trata de un archivo de 45,80 GB disenado especificamente para maquinas con 64 GB de memoria unificada (Apple Silicon de gama alta), y no de un modelo entrenado desde cero: es una re-cuantizacion optimizada del modelo base cuyos pesos originales estaban en formato MXFP4.

Su relevancia radica en la estrategia de cuantizacion: mas de la mitad de los pesos de expertos conservan el formato MXFP4 original de 4 bits, mientras que el resto se comprime a 3 bits con tablas IQ3_XXS reajustadas para minimizar la divergencia KL respecto al modelo original. Segun el autor, la deriva es un 85% menor que la de su variante C2 Regular en prosa y hasta un 93% menor en codigo de proyectos no vistos durante la calibracion (Redis y Django).

El modelo base tiene 95.192.439.439 parametros totales con 7B activos por token, lo que lo situa en la categoria de MoE de gran escala con coste de inferencia reducido. La ficha del repositorio no detalla arquitectura interna, longitud de contexto oficial ni idiomas soportados, por lo que esos datos figuran como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts), modelo base transformer; detalles internos no disponibles |
| Parametros totales | 95.192.439.439 |
| Parametros activos | 7B (segun nomenclatura A7B del modelo base) |
| Longitud de contexto | No disponible oficialmente; el autor prueba 32K y 131K (126.000 tokens llenos) |
| Tipos de cuantizacion | Precision mixta: IQ3_XXS (3-bit), MXFP4 (4-bit original), Q4_K, Q6_K, Q8_0, F32 |
| Idiomas soportados | No disponible |
| Licencia | mistral-5-ecosystem-open-weight-license (license: other) |
| Formato de pesos | GGUF (un unico archivo de 45.801.221.568 bytes) |

Desglose interno del archivo:

| Bits | Formatos | Tamano | Cuota de expertos |
|---|---|---:|---:|
| 3-bit | IQ3_XXS | 16,03 GB | 46,4% |
| 4-bit | MXFP4 25,67 GB + Q4_K 0,45 GB | 26,12 GB | 53,6% |
| 6-bit | Q6_K | 3,26 GB | - |
| 8-bit | Q8_0 | 0,18 GB | - |
| 32-bit | F32 | 0,19 GB | - |
| Total | | 45,78 GB | 100% |

## Arquitectura y entrenamiento

El modelo base es NemoChonk Nano 95B-A7B Preview de Mistral AI, un Mixture of Experts con 95.192.439.439 parametros totales y 7B activos por token. El archivo de Contour C2 Horizon redistribuye la precision por capas: los lados "up" y "down" de los expertos en 14 y 12 capas respectivamente usan IQ3_XXS de 3 bits; los expertos de las otras 14 y 16 capas conservan MXFP4 de 4 bits (el formato original); el token embedding usa Q4_K; la mayor parte de la atencion, expertos compartidos, 4 capas densas y salida usan Q6_K; las proyecciones de entrada y salida de expertos, keys y values de las 8 capas de atencion completa y tablas pequenas de atencion usan Q8_0; y normas, router y tablas auxiliares quedan en F32.

No se dispone de informacion sobre datos de entrenamiento, numero de tokens, composicion del dataset, procesos de RLHF/DPO ni innovaciones arquitectonicas internas del modelo base. La unica innovacion documentada es la del propio proceso de cuantizacion: el autor reajusto las tablas de 3 bits para que la salida de cada experto se mantenga cerca de la del original, y midio la fidelidad con divergencia KL sobre ocho fragmentos de 2.048 tokens. Los resultados de fidelidad son: KL 0,008651 en prosa de Wikipedia (frente a 0,059452 de C2 Regular), 0,005628 en codigo de llama.cpp (frente a 0,023232), 0,018160 en codigo C de Redis (frente a 0,222042) y 0,015481 en codigo Python de Django (frente a 0,221435). El top-1 de coincidencia con el original es del 95,82% en prosa y del 97-98% en codigo. Horizon fue mas cercano al original en los 32 fragmentos evaluados.

## Capacidades

- Generacion de texto conversacional (tag "conversational" en el Hub).
- Razonamiento de alto esfuerzo: los benchmarks se ejecutaron con "high reasoning effort", lo que sugiere soporte de modo de razonamiento extendido.
- Generacion de codigo: 155/164 en HumanEval+ completo (94,5%).
- Matematicas: 246/250 en GSM8K (98,4%).
- Instrucciones: 189/200 en IFEval strict (94,5%).
- Razonamiento cientifico: 40/50 en GPQA Diamond (80,0%).
- Vision: el autor probo el proyector visual BF16 del modelo base con una imagen simple; el requisito de memoria con proyector visual es de 50,46 GiB en un M5 Max de 64 GB.
- Tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible explicitamente; la ejecucion compatible con endpoints del Hub (tag "endpoints_compatible") indica despliegue via API.
- Capacidades multilingues: no disponible; el repositorio no lista idiomas.

## Casos de uso

- Asistente de codigo en local para equipos con Mac de 64 GB: el modelo alcanza 155/164 en HumanEval+ y unos 68 tokens/s tras un prompt de 4.096 tokens en un M5 Max, permitiendo autocompletado y generacion de funciones sin salida a la nube.
- Chat de contexto largo en escritorio: con 32.768 tokens de contexto ocupa 46,75 GiB y con 131K (126.000 tokens llenos) 47,89 GiB sin swap, lo que permite analizar repositorios completos o documentacion extensa en una sola sesion.
- Revision de codigo en proyectos no vistos: la baja deriva KL en Redis (C) y Django (Python) (93% menor que C2 Regular) indica que la cuantizacion mantiene fidelidad en codigo fuera de la calibracion, adecuada para tareas de revision y refactorizacion.
- Razonamiento matematico y cientifico de precision: con 98,4% en GSM8K y 80% en GPQA Diamond, es util para resolver problemas de varios pasos en entornos de investigacion donde no se puede usar API externa.
- Generacion de instrucciones estrictas: con 94,5% en IFEval strict, sirve para agentes que deben cumplir formatos exactos (JSON, plantillas, restricciones de longitud) en pipelines internos.
- Prototipado de pipelines de IA en local antes de escalar a produccion: al usar llama.cpp b13448 o superior con llama-server, se puede exponer un endpoint HTTP local compatible con OpenAI y evaluar la calidad antes de desplegar en GPU.
- Analisis de imagenes con soporte visual limitado: el autor probo el proyector visual BF16 con una imagen simple a 50,46 GiB de pico, util para tareas ligeras de descripcion de imagenes en el mismo entorno local.

## Benchmarks y rendimiento

| Tarea | Alcance | C2 Horizon | Intervalo 95% | C2 Regular |
|---|---|---:|---:|---:|
| HumanEval+ | Completo | 155/164 (94,5%) | 89,9-97,1% | 153/164 |
| HumanEval base | Misma ejecucion | 162/164 | - | 161/164 |
| GPQA Diamond | Subconjunto | 40/50 (80,0%) | 67,0-88,8% | 41/50 |
| GSM8K | Subconjunto | 246/250 (98,4%) | 96,0-99,4% | 246/250 |
| IFEval strict | Subconjunto | 189/200 (94,5%) | 90,4-96,9% | 187/200 |

Ambos archivos se evaluaron con las mismas preguntas, semilla y ajustes: temperatura 1,0, top_p 1,0, min_p 0,005 y esfuerzo de razonamiento alto. El autor indica que ninguna de estas diferencias es suficientemente grande para afirmar que un archivo sea mejor que el otro.

Rendimiento medido en un M5 Max de 64 GB: aproximadamente 68 tokens/s tras un prompt de 4.096 tokens y 58 tokens/s tras 126.000 tokens. No hay datos comparativos de latencia en GPU.

## Requisitos de hardware

- VRAM/memoria para inferencia: el archivo ocupa 45,80 GB; el autor recomienda 64 GB de memoria unificada. Medido en M5 Max de 64 GB: 46,75 GiB de pico con 32K de contexto, 47,89 GiB con 131K de contexto (126.000 tokens llenos) y 50,46 GiB con proyector visual BF16, todo sin swap.
- GPU recomendadas: no hay mediciones en GPU; el autor calculo requisitos para tarjetas graficas usando la opcion -ncmoe, pero el dato esta cortado en la informacion disponible. En el modelo base, 95B con 7B activos sugiere tarjetas de 48-80 GB (A100 80 GB, H100 80 GB, A6000 48 GB) como minimo razonable, aunque no esta verificado.
- GPU de consumo: no cabe en RTX 4090 (24 GB) ni en tarjetas de 32 GB en este formato; las variantes C2 Regular (38,80 GB) y C2 Lite (29,40 GB) son alternativas mas ligeras, segun los enlaces del autor.
- Opciones de despliegue: llama.cpp b13448 (commit 3ea58b1) o superior, probado unicamente por el autor; llama-server con -c 32768, -ngl 999, -np 1, -fa on, -ctk f16, -ctv f16, --no-context-shift, --cache-ram 0. El tag "endpoints_compatible" indica compatibilidad con endpoints del Hub.
- Latencia y throughput: unos 68 tokens/s tras prompt de 4.096 tokens y 58 tokens/s tras 126.000 tokens en M5 Max de 64 GB. No hay datos en GPU.
- Nota de configuracion: el autor recomienda mantener --cache-ram 0 en un Mac de 64 GB, ya que los prompts guardados pueden consumir varios GB adicionales y agotar la memoria en ejecuciones largas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Tamano | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Contour C2 Horizon 95B-A7B | 95,19B (7B activos) | 32K-131K probados | GGUF mixto (IQ3_XXS/MXFP4/Q6_K) | 45,80 GB | mistral-5-ecosystem-open-weight-license | Hub (nivhypyr) |
| Contour C2 Regular 95B-A7B | 95,19B (7B activos) | No disponible | GGUF | 38,80 GB | misma | Hub (nivhypyr) |
| Contour C2 Lite 95B-A7B | 95,19B (7B activos) | No disponible | GGUF | 29,40 GB | misma | Hub (nivhypyr) |
| NemoChonk Nano 95B-A7B Preview | 95,19B (7B activos) | No disponible | MXFP4 original | No disponible | mistral-5-ecosystem-open-weight-license | Hub (mistralai) |

Las tres variantes Contour son cuantizaciones del mismo modelo base con distinto equilibrio entre tamano y fidelidad: Horizon (45,80 GB) es la mas cercana al original, Regular (38,80 GB) intermedia y Lite (29,40 GB) la mas ligera. No se dispone de comparativas con modelos de otras familias en la informacion proporcionada.

## Limitaciones y advertencias

- Deriva de cuantizacion: aunque la KL de Horizon es mucho menor que la de C2 Regular, sigue existiendo deriva respecto al modelo original (0,008651 en prosa, 0,015481-0,018160 en codigo no calibrado). El autor advierte explicitamente que una deriva menor no garantiza mejores respuestas.
- La fila de codigo de llama.cpp puede estar favorecida porque el autor uso codigo de ese proyecto en su calibracion; las filas de Redis y Django son la referencia mas justa para codigo externo.
- Riesgo de alucinacion: no evaluado formalmente en la informacion disponible.
- Sesgos conocidos: no documentados; al ser una re-cuantizacion de un modelo de Mistral AI, hereda los sesgos del modelo base, que no se detallan.
- Idiomas: no disponible; no se puede asumir cobertura multilingue.
- Longitud de contexto: no existe una longitud oficial declarada para este archivo; los valores 32K y 131K son configuraciones de prueba del autor, no limites garantizados.
- Licencia: mistral-5-ecosystem-open-weight-license, con license: other. Restringe el uso comercial segun los terminos del archivo LICENSE.md del repositorio; es obligatorio revisarlo antes de desplegar en produccion.
- Compatibilidad de software: solo probado con llama.cpp b13448 (commit 3ea58b1); builds anteriores pueden no cargar correctamente el archivo.
- Despliegue en GPU: el autor indica que los calculos de memoria para tarjetas graficas no estan probados, por lo que el funcionamiento en GPU no esta verificado.
- Vision: la prueba con proyector visual BF16 se limito a una imagen simple; no hay evidencia de robustez en tareas visuales complejas.
- Descargas y likes nulos en el Hub (0 y 0) en el momento de la ficha, lo que refleja una publicacion muy reciente y sin validacion comunitaria.

## Enlaces

- Hugging Face (Contour C2 Horizon): https://huggingface.co/nivhypyr/Contour-C2-Horizon-NemoChonk-Nano-95B-A7B-GGUF
- Variante C2 Regular (38,80 GB): https://huggingface.co/nivhypyr/Contour-C2-NemoChonk-Nano-95B-A7B-GGUF
- Variante C2 Lite (29,40 GB): https://huggingface.co/nivhypyr/Contour-C2-Lite-NemoChonk-Nano-95B-A7B-GGUF
- Modelo base (Mistral AI): https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Perfil del autor: https://huggingface.co/nivhypyr
- SHA-256 del archivo: d8d046ac464ef185e563acdeb65c66e06d815d59ab199f1520a42c25b5881557

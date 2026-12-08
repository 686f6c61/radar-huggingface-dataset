# Om22s/alexandria-qwen3-14b-speaker-attribution

## Resumen

Alexandria Qwen3-14B speaker-attribution es un adaptador LoRA de tipo PEFT desarrollado por el proyecto Alexandria Audiobook (usuario Om22s) sobre el modelo base Qwen/Qwen3-14B. Su unica tarea es asignar hablantes a dialogos citados en novelas: recibe el texto del dialogo, la narracion circundante y un roster de candidatos, y devuelve un objeto JSON con el hablante asignado. No es un modelo de proposito general ni un checkpoint de produccion, sino un artefacto de investigacion para reproducir una medicion concreta.

El adaptador tiene rango 8 y alpha 16, con dropout 0.05, y aplica sobre las proyecciones q/k/v/o y gate/up/down del transformer Qwen3-14B. El repositorio solo contiene los pesos del adaptador (0.1 GB); el modelo base no se redistribuye y debe cargarse por separado. La model card lo marca explicitamente como experimental y superseded: existe una version posterior en Om22s/alexandria-qwen3-attribution que el autor recomienda para uso real.

La relevancia de esta ficha es acotada: documenta un resultado mixto (mejora de +2,1 puntos de accuracy agrupada sobre el base, con regresion en uno de los tres libros evaluados) y sirve como referencia metodologica de evaluacion pareada base/adaptador con prompts identicos y decodificacion determinista. Para cualquier aplicacion practica de atribucion de hablantes conviene acudir al adaptador sucesor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder-only Qwen3-14B |
| Parametros totales | no disponible (adaptador r8; el base Qwen3-14B tiene 14B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del base Qwen3-14B) |
| Tipos de cuantizacion | no especificados; el entrenamiento uso BF16 LoRA (no QLoRA). La model card menciona guia para llama.cpp en USAGE.md |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT); requiere cargar sobre Qwen/Qwen3-14B |

## Arquitectura y entrenamiento

El adaptador se entrena sobre Qwen/Qwen3-14B, revision 40c069824f4251a91eefaf281ebe4c544efd3e18, con PEFT 0.20.0. La configuracion LoRA es rango 8, alpha 16, dropout 0.05, aplicada a las proyecciones q/k/v/o y gate/up/down. El entrenamiento se hizo en precision BF16 (no 4-bit QLoRA), con semilla de entrenamiento y datos 20260904, una epoca y learning rate 2e-5. El manifiesto de entrenamiento conserva el commit del codigo, el hash del harness, el hash de datos y la receta; el SHA-256 de la mezcla de entrenamiento es ab1bc2565444e8a96f11ed2835c1d5e70741a64bad1226de46126ca25e7ad8ba.

El prompt de entrenamiento es `attrv1` (default_prompts_attribute.txt en el commit b02d5950, sha256 e5fd22ad62af5bdc…). El adaptador se entreno contra el formato estructurado de atribucion propio de Alexandria: por cada entrada citada se aporta el texto del dialogo, la narracion circundante y el roster de candidatos, y la respuesta esperada es un objeto JSON por entrada, por ejemplo {"text":"I will go first.","speaker":"NATSUKI SUBARU"}. La mezcla de entrenamiento no se distribuye y la model card advierte que el nombre del fichero no basta para establecer la licencia o composicion de cada fila fuente.

## Capacidades

- Atribucion de hablantes en dialogos citados de novela, devolviendo JSON estructurado con el campo speaker restringido al roster proporcionado.
- Generacion de texto en formato JSON de una entrada por linea de dialogo, bajo el prompt `attrv1`.
- Manejo de contexto narrativo: el modelo recibe narracion circundante ademas del dialogo para desambiguar hablantes.
- Uso restringido al caso medido: la model card indica que los prompts de chat ordinarios quedan fuera del caso de uso evaluado.
- Idioma: unicamente ingles.
- No se documentan capacidades de tool calling, agentes, vision, audio ni modo de razonamiento extendido en la informacion disponible.

## Casos de uso

- Anotacion de dialogos en corpus de novela ligera: dado un capitulo con marcas de cita, el adaptador propone un hablante por cita a partir del roster de personajes del libro, reduciendo el trabajo manual de anotacion previo a la produccion de audiolibros.
- Preetiquetado en pipelines de audiolibros: las salidas JSON pueden alimentar un paso posterior de asignacion de voces TTS, siempre con validacion humana por la tasa de error observada.
- Evaluacion comparativa de adaptadores: sirve como referencia reproducible para medir el efecto de un LoRA de atribucion frente al base con prompts identicos y temperatura 0.
- Investigacion sobre atribucion de hablantes: el par base/adaptador y el fixture de 383 filas permiten estudiar donde falla el modelo (por ejemplo, el retroceso de -3,7 puntos en Owarimonogatari 3).
- Generacion de datos sinteticos etiquetados: las asignaciones de alta confianza pueden usarse para ampliar conjuntos de entrenamiento de modelos mayores, filtrando las respuestas fuera de roster o con JSON malformado.
- Reproducibilidad de resultados publicados: el repositorio conserva manifiesto, hashes y evaluation_summary.json sin texto con copyright, lo que permite auditar las cifras sin redistribuir las novelas.

## Benchmarks y rendimiento

Datos declarados por el autor (no verificados), evaluacion pareada base/adaptador con prompts identicos, decodificacion determinista y 383 filas de dialogo etiquetadas como dificiles en tres novelas ligeras. No es una muestra representativa de libros completos.

| Libro | Filas | Base | Adaptador | Delta |
|---|---:|---:|---:|---:|
| Index 18 | 88 | 61,4% | 73,9% | +12,5 |
| Mushoku Tensei 16 | 133 | 51,9% | 54,1% | +2,3 |
| Owarimonogatari 3 | 162 | 38,9% | 35,2% | -3,7 |
| Agrupado | 383 | 48,6% | 50,7% | +2,1 |

Metrica: accuracy en atribucion de hablantes con JSON estructurado y roster proporcionado, temperatura 0. El resultado agrupado mejora 2,1 puntos, pero el libro de mayor tamano empeora, motivo por el que el autor etiqueta el adaptador como experimental.

## Requisitos de hardware

- El adaptador pesa 0,1 GB; el requisito real lo marca el base Qwen3-14B, que debe cargarse en BF16 o cuantizado.
- VRAM estimada: en BF16, aproximadamente 28 GB solo para pesos del base, mas overhead de activaciones y cache KV; con cuantizacion de 8 bits, en torno a 15-16 GB; con 4 bits, en torno a 9-10 GB (estimaciones orientativas, no publicadas por el autor).
- GPU recomendadas: A100 40/80 GB o H100 para BF16 sin cuantizar; RTX 4090 (24 GB) viable con cuantizacion 8 o 4 bits; GPUs de 16 GB solo con cuantizacion agresiva y contexto reducido.
- Despliegue: carga mediante transformers + peft (ejemplo en la model card); la model card remite a USAGE.md para guia con llama.cpp. No se documentan recetas para vLLM, TGI u Ollama.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Estado |
|---|---|---|---|---|---|
| alexandria-qwen3-14b-speaker-attribution | LoRA sobre Qwen3-14B | adaptador r8 sobre 14B | no disponible | apache-2.0 | experimental, superseded |
| Om22s/alexandria-qwen3-attribution | Adaptador sucesor del mismo proyecto | no disponible | no disponible | no disponible | release actual recomendada por el autor |
| Qwen/Qwen3-14B (base) | LLM general | 14B | no disponible en la informacion | no disponible en la informacion | produccion, uso general |

No se dispone de datos de benchmarks de los modelos comparables en la informacion proporcionada, salvo el propio base evaluado en el mismo fixture (48,6% de accuracy agrupada). Para alternativas especializadas en atribucion de hablantes no hay datos disponibles.

## Limitaciones y advertencias

- Modelo experimental y superseded: el autor recomienda el adaptador Om22s/alexandria-qwen3-attribution para uso real; este repositorio se mantiene solo por reproducibilidad y no se actualiza.
- Rendimiento mixto: mejora dos libros pero retrocede 3,7 puntos en el de mayor tamano (Owarimonogatari 3), con solo +2,1 puntos agrupados sobre el base.
- Evaluacion sobre un fixture de subconjunto dificil de 383 filas, no sobre libros completos; las cifras no son representativas del rendimiento en produccion.
- Resultado no verificado (verified: false en el model-index).
- Solo ingles; sin soporte multilingue documentado.
- Uso restringido al prompt `attrv1` y al esquema JSON de Alexandria; los prompts de chat genericos quedan fuera del caso medido.
- Riesgo de JSON malformado, entradas ausentes o hablantes fuera del roster: la model card exige rechazar explicitamente esas respuestas en lugar de aceptarlas en silencio.
- La mezcla de entrenamiento no se distribuye y su composicion y licencias no estan plenamente establecidas segun el propio autor.
- Riesgo de alucinacion de hablantes no presente en el roster si no se aplica validacion estricta contra la lista de candidatos.
- Licencia apache-2.0 para el adaptador, pero el uso comercial requiere verificar por separado la licencia del base Qwen3-14B y la procedencia de los datos de entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Om22s/alexandria-qwen3-14b-speaker-attribution
- Adaptador sucesor: https://huggingface.co/Om22s/alexandria-qwen3-attribution
- Modelo base: https://huggingface.co/Qwen/Qwen3-14B
- Recetas y procedencia de evaluacion: https://github.com/on22s/alexandria-audiobook2/blob/main/RECIPES.md
- Repositorio Alexandria Audiobook (evaluador abierto): https://github.com/on22s/alexandria-audiobook2/tree/main/app/experiments

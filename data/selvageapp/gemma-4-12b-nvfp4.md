# SelvageApp/gemma-4-12b-nvfp4

## Resumen

SelvageApp/gemma-4-12b-nvfp4 es una redistribución en formato MLX de Google Gemma 4 12B Instruction Tuned, cuantizado a 4 bits en formato NVFP4. El autor, SelvageApp, lo publica como el modelo que su editor de novelas, Selvage, ejecuta en un Mac para tomar notas de personajes y detectar contradicciones narrativas. No es un modelo entrenado desde cero ni un fine-tuning nuevo: los pesos son los mismos que la build `gemma4:12b` disponible en la biblioteca de Ollama, reorganizados para MLX Swift.

La aportación técnica del repositorio es de empaquetado más que de modelado: los tensores se consolidan en un único fichero, algunos se renombran, y la escala global de cada capa se multiplica por 2688 (448 × 6) y se mueve a `global-scales.json`, tal y como MLX espera. El modelo base es `google/gemma-4-12B-it`, sobre el que no se han publicado en esta ficha datos de contexto, idiomas ni benchmarking propios.

Su relevancia es acotada pero clara: permite ejecutar un modelo de 12 mil millones de parámetros en 4 bits sobre Apple Silicon mediante MLX Swift, e incluye un modelo borrador (`mlx-community/gemma-4-12B-it-assistant-nvfp4`) para acelerar la generación mediante especulación. Es un artefacto de nicho, con 0 descargas y 0 likes en el momento de la consulta, publicado bajo Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible en la informacion proporcionada (modelo base: Gemma 4 12B Instruction Tuned) |
| Parametros totales | 12B (segun la denominacion del modelo base) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | NVFP4 (4 bits), en formato MLX |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (empaquetados para MLX); incluye `global-scales.json` y un directorio `draft/` |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna del modelo base ni su proceso de entrenamiento. Lo que sí especifica es el proceso de conversión aplicado en este repositorio: partir de los pesos de `gemma4:12b` en la librería de Ollama, consolidar los tensores en un único fichero, renombrar algunos de ellos, y fusionar la escala global de cada capa multiplicándola por 2688 (el producto de 448 × 6) para trasladarla a un fichero `global-scales.json` independiente. Los pesos en sí no se modifican.

Como mecanismo de aceleración, el repositorio incluye en `draft/` una copia sin cambios de `mlx-community/gemma-4-12B-it-assistant-nvfp4`, que actúa como modelo borrador para decodificación especulativa: predice unos cuantos tokens por delante para que el modelo principal verifique y genere más rápido. Es un detalle crítico de integración: MLX no lee `global-scales.json` por sí solo, de modo que la aplicación debe asignar el `globalScale` de cada capa tras la carga, o el modelo producirá respuestas sin sentido.

## Capacidades

- Generación de texto en modo instrucción (hereda el ajuste del modelo base `-it`), sin que se detallen habilidades concretas en la información disponible.
- Decodificación especulativa mediante el modelo borrador incluido en `draft/`.
- Ejecución en Apple Silicon a través de MLX Swift.
- Soporte de tool calling, agentes, visión, audio, modo thinking o capacidades multilingues: no disponible en la información proporcionada.
- El caso de uso declarado por el autor es el análisis de texto narrativo: anotación de personajes y detección de contradicciones en novelas.

## Casos de uso

- Edición asistida de novelas: el modelo se integra en la aplicación Selvage para tomar notas de personajes mientras el autor escribe, comparando descripciones a lo largo del manuscrito. Es el uso para el que fue empaquetado y el único documentado en la model card.
- Detección de contradicciones narrativas: dado un pasaje o capítulo, el modelo señala incoherencias entre atributos de personajes o hechos establecidos previamente. Es específicamente la función con la que el autor describe el modelo.
- Asistentes de escritura en local sobre Mac: al ser un modelo de 12B en 4 bits con MLX, puede ejecutarse íntegramente en la máquina del usuario, sin envío de borradores literarios a servicios externos.
- Resumen y anotación de manuscritos: utilizable para generar fichas de personaje, cronologías o listados de tramas a partir de texto largo, siempre que el contexto del modelo base lo permita.
- Prototipado de aplicaciones LLM en Swift: sirve como referencia de integración para cargar pesos cuantizados en MLX Swift, gestionar `global-scales.json` y encadenar un modelo borrador para decodificación especulativa.
- Generación de texto general con el modelo base: cualquier tarea conversacional o instructiva que el propio `google/gemma-4-12B-it` soporte, sujeta a la pérdida de precisión propia de la cuantización a 4 bits.
- Reutilización de pesos NVFP4 en distintos runtimes: como señala el autor, `model/` contiene esencialmente los mismos pesos que `gemma4:12b` de Ollama, por lo que el repositorio sirve para comparar o migrar entre Ollama y MLX.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye evaluaciones de MMLU, HumanEval, GSM8K ni de ninguna otra tarea, ya sea para este repositorio como para el modelo base `google/gemma-4-12B-it`. La única afirmación de rendimiento es cualitativa: el modelo borrador "predice unos cuantos tokens por delante para hacer el otro más rápido", sin cifras de throughput ni latencia.

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 7.1 GB, lo que da una cota aproximada del peso en memoria de los pesos NVFP4 (incluyendo el modelo borrador). El consumo real de memoria unificada será algo mayor por los buffers de KV cache y la sobrecarga del runtime MLX.
- Hardware objetivo: Apple Silicon con MLX Swift, según declara el autor ("runs on the author's Mac"). No se especifica el chip concreto.
- GPU NVIDIA: el formato NVFP4 está etiquetado como tal, pero el repositorio se distribuye como pesos MLX, por lo que no hay información publicada sobre su ejecución en CUDA, vLLM o TGI.
- Cabida en GPU de consumo: por tamaño en 4 bits (aproximadamente 7 GB) debería caber en configuraciones de consumo modernas, pero no hay confirmación ni requisitos verificados en la información disponible.
- Opciones de despliegue: MLX Swift (indicado por el autor, con el enlace a ml-explore/mlx-swift-lm). Alternativa señalada implícitamente: los mismos pesos están disponibles como `gemma4:12b` en la librería de Ollama. No se documentan soporte de llama.cpp, vLLM ni TGI.
- Consideración de integración: es obligatorio cargar `global-scales.json` y aplicar `globalScale` por capa tras la carga; sin ello, el modelo genera salida incoherente.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Cuantizacion | Formato / runtime | Contexto | Licencia | Observaciones |
|---|---|---|---|---|---|---|
| SelvageApp/gemma-4-12b-nvfp4 | 12B | NVFP4 (4 bits) | safetensors + MLX | No disponible | Apache 2.0 | Repositorio de empaquetado, 0 descargas |
| mlx-community/gemma-4-12B-it-assistant-nvfp4 | 12B (borrador) | NVFP4 | MLX | No disponible | No disponible | Modelo borrador incluido en `draft/`; pensado para decodificacion especulativa |
| gemma4:12b (Ollama) | 12B | No disponible | Ollama | No disponible | No disponible | Segun el autor, los pesos de `model/` son los mismos que esta build |
| google/gemma-4-12B-it | 12B | No disponible | No disponible | No disponible | No disponible | Modelo base instructivo de Google |

No hay datos de rendimiento publicados para ninguno de los modelos listados en la información disponible, por lo que la comparativa se limita a parámetros, formato, licencia y origen.

## Limitaciones y advertencias

- La salida es incoherente si la aplicación no aplica el `globalScale` de cada capa a partir de `global-scales.json`; MLX no lo lee de forma automática.
- Cuantización a 4 bits: la precisión se degrada frente al modelo base en punto flotante. No hay evaluación que cuantifique esa pérdida.
- El repositorio no cuenta con descargas ni likes en el momento de la consulta, y no hay validación comunitaria ni benchmarks publicados.
- Los metadatos de idiomas están marcados como "no disponibles"; no se puede asumir el soporte multilingüe del modelo base sin verificarlo.
- El propio README exige `library_name: mlx`, de modo que el uso está sujeto al ecosistema MLX/Apple Silicon; su empleo fuera de ese entorno no está documentado.
- Licencia Apache 2.0 declarada tanto para el repositorio como para el modelo base original de Google, que el autor atribuye y enlaza en el fichero `LICENSE`. Antes de uso comercial conviene verificar la licencia del modelo base directamente en su repositorio oficial.
- Restricciones de uso de origen: el autor aclara que este repositorio no está afiliado a Google, Ollama ni Apple.
- Riesgo de alucinación, sesgos conocidos y límites de contexto: no disponibles en la información proporcionada.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/SelvageApp/gemma-4-12b-nvfp4
- Modelo base: google/gemma-4-12B-it (no se proporciona URL directa en la información disponible)
- Modelo borrador: https://huggingface.co/mlx-community/gemma-4-12B-it-assistant-nvfp4
- MLX Swift LM: https://github.com/ml-explore/mlx-swift-lm

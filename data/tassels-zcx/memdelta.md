# Tassels-zcx/MemDelta

## Resumen

MemDelta es un conjunto de checkpoints publicados por Tassels-zcx (Chenxu Zhang y colaboradores) que implementa el metodo descrito en el articulo "MemDelta: Learning Long-Term Parametric Memory for LLM Agents through Selective Delta-Rule Updates". No es un modelo de lenguaje completo, sino un sistema de memoria parametrica de largo plazo para agentes basados en LLM: mantiene un estado de memoria de tamano fijo de 352 KiB entre sesiones para lectores LLM congelados, desacoplando que revisar (sustraccion de proyeccion de rango 2 no expansiva) de cuanto escribir (una compuerta de escritura selectiva en dos etapas).

El repositorio incluye dos familias de artefactos: compiladores de sesion unica con decodificadores adaptadores (etapa 0 congelada, entre 580,7 M y 659,7 M de parametros) y escritores MemDelta en formato `memdelta-v1` `.safetensors` (889.956 parametros activos, unos 3,56 MB cada uno). Los backbones base son Qwen3-8B, Qwen3-4B, Ministral-3-8B-Instruct-2512 y el codificador de contexto ModernBERT-base, todos ellos congelados y no redistribuidos en el repositorio.

Su relevancia radica en que propone una alternativa parametrizada a la memoria en contexto o a bases de datos vectoriales externas: el estado de memoria se actualiza mediante reglas delta selectivas y se verifica equivalencia bit-exacta de la pasada forward (`max_abs_diff < 1e-5`) frente a los experimentos del articulo, con digest SHA-256 emparejado a cada compilador. El repositorio ocupa 7,6 GB y se publica bajo licencia Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptadores LoRA y escritores de memoria parametrica con regla delta selectiva sobre backbones transformer congelados (Qwen3-8B, Qwen3-4B, Ministral-3-8B-Instruct-2512, ModernBERT-base como codificador de contexto) |
| Parametros totales | Compiladores: 657,3 M (Qwen3-8B), 580,7 M (Qwen3-4B), 659,7 M (Ministral-3-8B); escritores: 889.956 parametros activos |
| Parametros activos | 889.956 (escritores `memdelta-v1`); 822.018 en la variante `w/o Gate` |
| Longitud de contexto | No disponible (depende del backbone lector y del codificador ModernBERT-base) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | `.safetensors` (`memdelta-v1`) para escritores; `pytorch_model.bin` para compiladores |
| Tamano del estado de memoria | 352 KiB (fijo, entre sesiones) |
| Tamano del repositorio | 7,6 GB |
| Libreria | PyTorch |

## Arquitectura y entrenamiento

MemDelta separa dos funciones sobre un lector LLM congelado. La primera es un compilador de sesion unica (etapa 0 congelada) que procesa el contexto de cada sesion usando ModernBERT-base como codificador y produce una representacion intermedia; los compiladores tienen 36 capas (34 en la variante Ministral-3-8B) y se entrenaron durante 51.885 pasos en Qwen3-8B y 10.377 pasos en Qwen3-4B y Ministral-3-8B. La segunda es el escritor MemDelta, un modulo de 889.956 parametros activos que aplica una regla delta selectiva en dos etapas: una proyeccion de rango 2 no expansiva decide que revisar y una compuerta de escritura selectiva decide cuanto escribir, manteniendo el estado de memoria en 352 KiB de tamano fijo.

Los escritores se publican con tres semillas (42, 73 y 101) para las configuraciones multitarea compartida, PersonaMem-v2 y PrefEval, y con semilla 42 para la variante cross-family sobre Ministral-3-8B. Cada escritor incluye el digest SHA-256 de su compilador emparejado y se verifica equivalencia bit-exacta de la pasada forward frente a los resultados del articulo. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO.

## Capacidades

- Memoria parametrica de largo plazo entre sesiones con estado de tamano fijo (352 KiB), sin crecimiento del contexto ni almacenamiento externo.
- Actualizacion selectiva de memoria mediante regla delta: revision de contenido previo (proyeccion de rango 2 no expansiva) y control de intensidad de escritura (compuerta en dos etapas).
- Funcionamiento con lectores LLM congelados: Qwen3-8B, Qwen3-4B y Ministral-3-8B-Instruct-2512, sin reentrenar el backbone.
- Soporte de escenarios multitarea compartida (un unico escritor para tres benchmarks) y de configuraciones especificas por tarea (PersonaMem-v2, PrefEval).
- Transferencia cross-family: el escritor entrenado para PrefEval funciona sobre Ministral-3-8B-Instruct-2512 con una mejora de 6,11 puntos porcentuales frente a RPMem.
- Resistencia a interferencia: 24/24 en la metrica de interferencia reportada para el escritor multitarea compartido.
- No se documentan capacidades de generacion de texto, codigo, matematicas, vision, tool calling ni agentes multi-paso mas alla del propio mecanismo de memoria; dependen del lector LLM subyacente.

## Casos de uso

- Asistentes personales con memoria persistente: el escritor actualiza el estado de 352 KiB entre sesiones para recordar preferencias del usuario (por ejemplo, cambios de configuracion de alarmas) y responder consultas posteriores sin reinyectar todo el historial en el contexto.
- Agentes de atencion al cliente multi-sesion: el compilador resume cada interaccion y el escritor decide que revisar y con que intensidad, permitiendo mantener un perfil de cliente coherente a lo largo de cientos de turnos (PrefEval reporta 78,39 % a 300 turnos).
- Personalizacion de agentes por usuario (PersonaMem-v2): el escritor especifico de tarea mantiene rasgos y preferencias del usuario con un 44,15 % Overall de media en tres semillas.
- Memoria compartida entre tareas: el escritor multitarea compartida alcanza un 68,67 % de macro media en tres benchmarks con un unico modulo de 889.956 parametros, adecuado para despliegues donde no se quiere entrenar un escritor por tarea.
- Portabilidad entre familias de modelos: el escritor cross-family de PrefEval sobre Ministral-3-8B permite migrar el lector sin reentrenar la memoria, util en entornos con restricciones de modelo base.
- Investigacion en memoria parametrica: los checkpoints con SHA-256 y equivalencia bit-exacta permiten reproducir los experimentos del articulo y comparar reglas delta frente a enfoques de memoria en contexto o RAG.
- Despliegue en entornos con presupuesto de memoria acotado: el estado de 352 KiB y los escritores de 3,56 MB anaden una huella minima frente a bases vectoriales o ventanas de contexto extendidas.

## Benchmarks y rendimiento

| Modelo / configuracion | Benchmark | Resultado |
|---|---|---|
| Qwen3-8B, escritor multitarea compartido (51K pasos) | Macro media en 3 benchmarks | 68,67 % |
| Qwen3-8B, escritor multitarea compartido | Interferencia | 24/24 |
| Qwen3-8B, escritor multitarea `w/o Gate` (36K pasos) | Macro media en 3 benchmarks | 67,38 % |
| Qwen3-8B, escritor PersonaMem-v2 | Overall (media 3 semillas) | 44,15 % |
| Qwen3-8B, escritor PrefEval | Avg. | 77,12 % |
| Qwen3-8B, escritor PrefEval | Avg. a 300 turnos | 78,39 % |
| Ministral-3-8B, escritor cross-family PrefEval | Avg. | 73,27 % (+6,11 pp vs. RPMem) |

No se han publicado en la informacion disponible resultados de benchmarks estandar como MMLU, HumanEval o GSM8K; las cifras anteriores corresponden a los benchmarks de memoria del articulo (RPMem-data, PERMA, PersonaMem-v2, PrefEval, MINTEval).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; depende del lector LLM congelado. Los compiladores ocupan entre 2,32 GB y 2,64 GB en disco y los escritores 3,56 MB, por lo que la mayor parte del consumo proviene del backbone (Qwen3-8B, Qwen3-4B o Ministral-3-8B) y del codificador ModernBERT-base.
- GPU recomendadas: no disponibles en la informacion proporcionada; por el tamano de los backbones (4B a 8B), caben en GPU de consumo de gama alta con cuantizacion, aunque no se documentan requisitos oficiales.
- Cabe en GPU consumer: no confirmado en la informacion disponible.
- Opciones de despliegue: el repositorio proporciona el paquete Python `memdelta` (instalacion con `pip install -e ".[hub,experiments]"`) y el comando `python -m memdelta predict` con argumentos `--compiler`, `--base-model`, `--ctx-encoder`, `--writer`, `--session` y `--query`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MemDelta (este repositorio) | 889.956 activos (escritor) + compilador de 580,7-659,7 M sobre backbone congelado | No disponible | 68,67 % macro 3 benchmarks; 77,12 % PrefEval; 44,15 % PersonaMem-v2 | Apache-2.0 | Hugging Face y GitHub |
| RPMem | No disponible | No disponible | Referencia base; MemDelta reporta +6,11 pp en PrefEval cross-family | No disponible | No disponible |
| Memoria en contexto / RAG | Depende del lector | Ventana del lector | No comparable directamente | Depende de componentes | Ampliamente disponible |

No se dispone de datos suficientes en la informacion proporcionada para una comparativa cuantitativa con alternativas concretas de memoria parametrica mas alla de RPMem.

## Limitaciones y advertencias

- No es un modelo autonomo: requiere descargar por separado los backbones congelados (Qwen3-8B, Qwen3-4B, Ministral-3-8B-Instruct-2512, ModernBERT-base) y los datasets de evaluacion (RPMem-data, PERMA, PersonaMem-v2, PrefEval, MINTEval), que no se redistribuyen en el repositorio.
- El rendimiento depende del lector LLM elegido y del emparejamiento correcto entre compilador y escritor (verificado por SHA-256); usar un escritor con un compilador no emparejado invalida la equivalencia bit-exacta.
- Los resultados de PersonaMem-v2 (44,15 % Overall) son notablemente inferiores a los de PrefEval (77,12 %), lo que sugiere sensibilidad a la tarea y al dominio.
- No hay informacion sobre sesgos, alucinacion, idiomas soportados ni comportamiento fuera de los benchmarks de memoria evaluados.
- La licencia Apache-2.0 permite uso comercial, pero las licencias de los backbones y datasets subyacentes deben verificarse por separado.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y el articulo es un preprint de 2026; no hay validacion independiente publicada en la informacion disponible.
- No se documentan opciones de cuantizacion ni formatos GGUF, lo que limita el despliegue en entornos sin PyTorch.

## Enlaces

- Hugging Face: https://huggingface.co/Tassels-zcx/MemDelta
- Repositorio de codigo: https://github.com/Tasselszcx/MemDelta
- Pagina del proyecto / blog: https://tasselszcx.github.io/MemDelta/
- Manifest con digests SHA-256: `manifest.json` dentro del repositorio de Hugging Face

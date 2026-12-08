# sokrypton/af3-any-model

## Resumen

`sokrypton/af3-any-model` es un repositorio de pesos derivados que reúne siete modelos publicados de la familia AlphaFold 3, convertidos desde sus checkpoints originales en PyTorch al formato de parámetros JAX/Haiku de AlphaFold 3. El objetivo es que una única base de código (la rama `af3-any-model` del repositorio `sokrypton/alphafold3`) pueda ejecutar cualquiera de los siete modelos a partir del mismo JSON de entrada, sin necesidad de mantener siete pipelines distintos. No es un modelo entrenado por el autor: es un trabajo de conversión y empaquetado de pesos ajenos, cada uno bajo su licencia original.

Los modelos incluidos son OpenFold3, IntelliFold-v2, OpenDDE, OpenDDE-v2, Boltz-2, Protenix-v2, RoseTTAFold3 y chai-1, todos ellos arquitecturas de predicción de estructura de proteínas (y en algunos casos de complejos con ligandos, ácidos nucleicos o modificaciones) inspiradas en AlphaFold 3. Cada modelo se distribuye como un blob `<model>.bin.zst` con los parámetros y un `<model>.shapes.json` con el árbol de parámetros derivado del grafo, lo que permite cargar los pesos sin ejecutar `jax.eval_shape`. Según la model card, las siete conversiones cubren todos los parámetros que el grafo requiere.

La relevancia de este repositorio es práctica: facilita la evaluación comparativa de modelos de predicción de estructura de proteínas bajo una interfaz común, algo útil para investigadores que quieren contrastar resultados sin reescribir código de carga por cada implementación. El repositorio ocupa 113,7 GB y no incluye los parámetros propios de AlphaFold 3, que Google DeepMind distribuye únicamente bajo solicitud directa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | AlphaFold 3 (JAX/Haiku); pesos convertidos desde checkpoints PyTorch de cada modelo |
| Parametros totales | no disponible (depende de cada uno de los siete modelos) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de predicción estructural, no de lenguaje) |
| Tipos de cuantizacion | no disponible (pesos en formato binario `.bin.zst`, sin cuantización documentada) |
| Idiomas soportados | no aplica |
| Licencia | see-per-model-licences (cada modelo conserva su licencia original: Apache-2.0, MIT, BSD-3-Clause y OpenDDE-v2 Community License) |
| Formato de pesos | `.bin.zst` (parámetros JAX/Haiku comprimidos) + `.shapes.json` (manifiesto de formas) |

## Arquitectura y entrenamiento

Los pesos corresponden a la arquitectura AlphaFold 3, un modelo de predicción de estructura macromolecular que combina un trunk de procesamiento de representaciones (atención sobre pares de residuos y secuencias) con un módulo de difusión para generar coordenadas atómicas. Cada uno de los siete modelos fue entrenado de forma independiente por sus autores originales (AlQuraishi Lab, IntelligenAI, Aureka Research, Wohlwend et al., ByteDance, Institute for Protein Design y Chai Discovery); este repositorio no aporta entrenamiento nuevo, solo conversión de formato.

La conversión no es mecánica: según la model card, los alfabetos de residuos difieren entre bases de código, igual que las convenciones de filas y columnas en las proyecciones de pares, y equivocarse en cualquiera de ellas produce errores silenciosos. Los detalles de cada port están documentados en `OF3_AF3_PORTING_NOTES.md` y `docs/ported_models.md`. El manifiesto `.shapes.json` registra además qué conversor generó cada blob y cuándo, y señala cualquier parámetro no cubierto por la conversión (la model card afirma que las siete están completas). Protenix-v2 se convirtió desde un espejo comunitario porque el CDN oficial de ByteDance no estaba accesible, verificando el SHA256 contra la copia del CDN mientras esta aún resolvía. Chai-1 requiere además `std_conformers.npz` y embeddings de tokens ESM2, sin los cuales el modelo es efectivamente otro distinto.

## Capacidades

- Predicción de estructura de proteínas a partir de una secuencia de aminoácidos, con salida de coordenadas atómicas y puntuaciones de confianza (pLDDT).
- Predicción de complejos macromoleculares según las capacidades de cada modelo incluido (complejos proteína-ligando, ácidos nucleicos y modificaciones en el caso de Boltz-2, Chai-1, Protenix-v2 y RoseTTAFold3; consultar la model card de cada autor para el alcance exacto).
- Ejecución unificada de siete modelos distintos desde el mismo JSON de entrada, lo que permite comparación directa de resultados.
- Carga de pesos sin `jax.eval_shape` gracias al manifiesto de formas precalculado.
- No soporta tool calling, function calling, razonamiento multi-step conversacional ni capacidades multilingües: no es un modelo de lenguaje.
- No dispone de modo thinking, visión ni audio.

## Casos de uso

- Evaluación comparativa de modelos de predicción estructural: ejecutar los siete modelos sobre el mismo JSON de entrada y contrastar CA-RMSD y pLDDT contra una estructura de referencia, usando la interfaz única del repositorio.
- Validación de conversiones de pesos: el manifiesto `.shapes.json` y las notas de port permiten auditar que un checkpoint convertido cubre todos los parámetros del grafo antes de usarlo en producción.
- Reproducción de resultados publicados: al conservar los parámetros originales, un investigador puede reproducir las métricas de la model card (por ejemplo, el plegado de 6MRR) sin depender del framework original de cada autor.
- Integración en pipelines de biología computacional: el comando `python run_alphafold.py --model=... --json_path=... --norun_data_pipeline` permite encadenar predicciones dentro de flujos existentes que ya generen el JSON de entrada.
- Selección de modelo por caso de uso: comparar Boltz-2 (0,52 Å CA-RMSD en la prueba de sanidad) frente a alternativas más lentas o con licencias distintas para decidir qué modelo desplegar según precisión y restricciones legales.
- Docencia y formación: disponer de siete implementaciones de la misma arquitectura bajo una sola API facilita explicar las diferencias de diseño entre familias AlphaFold 3 sin cambiar de entorno.
- Investigación sobre complejos con ligandos o ácidos nucleicos: usar Boltz-2 o Chai-1 cuando el caso requiera esas modalidades, recurriendo a los pesos convertidos en lugar de a los repositorios originales.

## Benchmarks y rendimiento

La model card incluye una prueba de sanidad sobre 6MRR (proteína de diseño de novo de 68 residuos), plegada desde una única secuencia, con 3 reciclados y 1 muestra y evaluada contra la estructura cristalográfica:

| Modelo | CA-RMSD | pLDDT |
|---|---|---|
| boltz2 | 0,52 Å | 96,8 |
| protenix2 | 0,67 Å | 84,8 |
| rosettafold3 | 0,99 Å | 81,5 |
| opendde | 1,59 Å | 92,0 |
| intellifold2 | 1,63 Å | 85,5 |
| openfold3 | 1,74 Å | 78,6 |
| chai1 | 1,75 Å | 84,5 |
| AlphaFold 3 (referencia) | 0,61 Å | no disponible |

No se han publicado en la información disponible resultados de benchmarks más amplios (CASP, CAMEO u otros conjuntos de evaluación) para estos pesos convertidos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; depende del modelo concreto y del tamaño del complejo de entrada.
- GPU recomendadas: no disponible de forma explícita; la pila JAX/Haiku de AlphaFold 3 requiere aceleradores compatibles con CUDA y memoria suficiente para el trunk y el módulo de difusión.
- Compatibilidad con GPU de consumo: no confirmada en la información disponible.
- Opciones de despliegue: ejecución mediante `run_alphafold.py` del repositorio `sokrypton/alphafold3` (rama `af3-any-model`); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles; la model card solo especifica la configuración de la prueba de sanidad (3 reciclados, 1 muestra), no tiempos de ejecución.
- Almacenamiento: el repositorio completo ocupa 113,7 GB; los pesos se descargan bajo demanda en el primer uso.

## Comparativa con modelos similares

| Modelo | Arquitectura | Parámetros | Contexto | Rendimiento (6MRR, CA-RMSD) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Boltz-2 (incluido aquí) | AlphaFold 3 | no disponible | no aplica | 0,52 Å | MIT | Pesos en este repo; original en `jwohlwend/boltz` |
| Protenix-v2 (incluido aquí) | AlphaFold 3 | no disponible | no aplica | 0,67 Å | Apache-2.0 | Pesos en este repo; original en `bytedance/Protenix` |
| Chai-1 (incluido aquí) | AlphaFold 3 | no disponible | no aplica | 1,75 Å | Apache-2.0 | Pesos en este repo; original en `chaidiscovery/chai-lab` |
| AlphaFold 3 (referencia) | AlphaFold 3 | no disponible | no aplica | 0,61 Å | Solicitud directa a Google DeepMind | No incluido en este repo |

La comparativa se limita a los modelos presentes en el repositorio y a la referencia de AlphaFold 3; no se dispone de datos de benchmarks de otros modelos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Son obras derivadas: los pesos pertenecen a sus autores originales y cada uno conserva su licencia; el uso comercial depende del modelo elegido (MIT y Apache-2.0 son permisivas, pero OpenDDE-v2 exige aviso previo a Aureka si se ofrece como servicio a terceros).
- Los parámetros de AlphaFold 3 no están incluidos y no lo estarán; requieren solicitud directa a Google DeepMind y apuntar `--model_dir` a la copia propia.
- Chai-1 necesita `std_conformers.npz` y embeddings ESM2; sin ellos el modelo se comporta de forma distinta al original.
- Protenix-v2 se convirtió desde un espejo comunitario, no desde el CDN oficial, aunque se verificó el SHA256.
- La prueba de sanidad se limita a una única proteína de 68 residuos con 3 reciclados y 1 muestra; no hay evidencia publicada aquí sobre el rendimiento en complejos grandes, ligandos o ácidos nucleicos.
- Riesgo de errores silenciosos en la conversión: la propia model card advierte que los alfabetos de residuos y las convenciones de proyecciones de pares difieren entre bases de código; los manifiestos de formas mitigan pero no eliminan este riesgo.
- El repositorio tiene 0 descargas y 2 likes en el momento de la consulta, lo que indica una validación comunitaria muy limitada.
- No es un modelo de lenguaje: no admite prompts conversacionales, tool calling ni generación de texto, y no debe evaluarse con métricas tipo MMLU o HumanEval.

## Enlaces

- Hugging Face: https://huggingface.co/sokrypton/af3-any-model
- Código (rama `af3-any-model`): https://github.com/sokrypton/alphafold3/tree/af3-any-model
- OpenFold3: https://github.com/aqlaboratory/openfold3
- IntelliFold-v2: https://huggingface.co/intelligenAI/intellifold
- OpenDDE: https://huggingface.co/aurekaresearch/OpenDDE
- Boltz-2: https://github.com/jwohlwend/boltz
- Protenix-v2: https://github.com/bytedance/Protenix
- RoseTTAFold3: https://files.ipd.uw.edu/pub/rf3/
- Chai-1: https://github.com/chaidiscovery/chai-lab

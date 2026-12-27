# vyacheslav114514/PlatonicGram-SMILES-v1

## Resumen

PlatonicGram-SMILES-v1 es un codificador de texto compacto desarrollado por el usuario vyacheslav114514 (mantenido por ShiminLee) para emparejar nombres químicos en inglés y descripciones breves con cadenas SMILES. A diferencia de los modelos transformer habituales, no se basa en una arquitectura neuronal estándar: emplea dos ramas de reglas fijas (una para texto en lenguaje natural y otra para notación simbólica) con proyecciones lineales aprendidas, y produce un vector float32 de 192 dimensiones por entrada.

El modelo tiene apenas 958.464 pesos aprendidos y 192 medias almacenadas, y se ejecuta en CPU con NumPy y SciPy, sin necesidad de GPU ni servicios de red. Su relevancia es muy acotada: está entrenado y evaluado exclusivamente sobre datos derivados de PubChem (shard 041 del conjunto hheiden/PubChem-124M-SMILES-SELFIES-InChI-IUPAC) y su uso declarado es únicamente investigación en recuperación de texto químico.

No es un modelo generativo ni un asistente de chat: su única función es la puntuación por similitud coseno entre consultas textuales y notaciones químicas dentro del dominio PubChem.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Codificador de dos ramas basado en reglas fijas con proyecciones lineales aprendidas (sin transformer); rama de texto y rama simbólica con residual 192×192 |
| Parámetros totales | 958.464 pesos aprendidos y 192 medias almacenadas |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (no usa ventana de contexto; trabaja con spans de caracteres de longitud 2–8 en la rama de texto y 1–7 en la simbólica) |
| Tipos de cuantización | No disponible (pesos float32 en un archivo `model.npz`) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | MIT + NO CLAUDE License (MITNC-1.0), SPDX `LicenseRef-MITNC-1.0`, con exclusión y restricciones de redistribución |
| Formato de pesos | `model.npz` (NumPy) acompañado de `encoder.py`; SHA-256 de pesos `7470f404df5dcc6b8a47ce982296ce19e3f1387b046efb6530fc3b018d401de6` |

## Arquitectura y entrenamiento

El codificador aplica una regla fija para elegir la rama de texto cuando la entrada contiene espacios o dos letras ASCII minúsculas consecutivas; en ese caso conserva el prefijo anterior a un conector "is" independiente, pasa a minúsculas y genera spans de 2 a 8 caracteres. La otra rama aplica una normalización con pérdida a la notación simbólica y usa spans de 1 a 7 caracteres. Ambas ramas emplean marcadores de frontera y conteos con raíz cuadrada; sus vocabularios tienen 3.200 y 1.600 entradas respectivamente, y las matrices de proyección asociadas tienen 192 columnas. La rama simbólica añade una residual 192×192 aprendida por emparejamiento de nombres pareados y alineación de similitudes dentro del lote frente a cuatro vistas de nombre; la salida se define como `normalize(x + normalize(x + (x − μ) W))`. Las entradas sin piezas reconocidas se mapean a vector cero y la métrica recomendada es la similitud coseno.

El entrenamiento usó pares del shard 041 de PubChem, reteniendo 105.890 de 131.072 pares, y una división de desarrollo separada de 3.334 pares. Las proyecciones base se inicializaron con correlación canónica regularizada y se entrenaron con objetivo contrastivo sobre nombres intactos. La residual se entrenó durante cinco épocas, con tamaño de lote 128, coeficiente de gradiente adicional 0,25 y semilla 753001 (la primera de ocho ejecuciones). Las vistas consis­tieron en el nombre completo y tres variantes a nivel de carácter (truncado, fragmentos separados y eliminación). No se documenta uso de RLHF ni DPO.

## Capacidades

- Codificación de cadenas de texto en inglés y de notaciones SMILES a vectores densos de 192 dimensiones float32.
- Puntuación por similitud coseno entre descripciones/nombres químicos y notaciones simbólicas, orientada a tareas de recuperación (bitext mining) y clasificación de pares.
- Ejecución local en CPU con NumPy y SciPy, sin código remoto ni acceso a red.
- Verificación de integridad de pesos mediante digest SHA-256 y carga de arrays con `pickle` deshabilitado.
- Sin soporte de tool calling, agentes, visión, audio, generación de texto ni razonamiento multi-paso.

## Casos de uso

- Recuperación de SMILES a partir de nombres químicos en catálogos propios: indexar la rama simbólica y consultar con la rama de texto permite obtener candidatos por similitud coseno dentro de conjuntos con nomenclatura similar a PubChem.
- Investigación en minería de bitexto químico: reproduce las tareas PubChemSMILESBitextMining y PubChemSMILESPC para estudiar protocolos de evaluación (ChemTEB) sin depender de GPU.
- Prototipado de búsqueda en entornos sin GPU: al requerir solo NumPy y SciPy, puede integrarse en scripts de análisis o servidores de bajo perfil para experimentos rápidos de emparejamiento texto–estructura.
- Filtrado preliminar en pipelines de anotación: usar la puntuación de similitud para priorizar revisiones manuales de alias o nombres ambigos antes de una validación con herramientas químicas formales.
- Evaluación reproducible de codificadores compactos: sirve como línea base en estudios comparativos sobre representaciones químicas con muy bajo coste de cómputo.
- Auditoría de normalización de notaciones: inspeccionar qué pares obtienen alta similitud ayuda a diagnosticar pérdidas de información en la normalización simbólica y en las variantes de texto.

## Benchmarks y rendimiento

Los únicos datos de benchmarks publicados provienen de la model card y corresponden a evaluaciones locales sobre tareas MTEB/ChemTEB derivadas de PubChem (escala 0–100):

| Tarea MTEB | Protocolo | Semilla publicada | Entrenamiento emparejado sin el gradiente extra | Ejecución separada de MTEB 2.28.19 |
|---|---|---:|---:|---:|
| PubChemSMILESBitextMining | F1 ponderado, media sobre cuatro subconjuntos | 8,617 | 8,632 | 8,6404 |
| PubChemSMILESPC | max_ap, 2.048 pares estratificados | 53,909 | 54,059 | 53,9094 |

Desglose de los cuatro subtests de bitexto (ejecución de MTEB 2.28.19): 14,8985 (descripción canónica), 14,6772 (título canónico), 1,8892 (descripción isomérica) y 3,0968 (título isomérico). En ocho semillas de entrenamiento, la media de bitexto fue 8,686 frente a 8,643, con un intervalo emparejado para la diferencia que incluye el cero: la mejora no puede atribuirse únicamente al gradiente adicional. El autor advierte que los empates en ranking y pequeñas diferencias numéricas afectan a los vecinos más cercanos y que estas medidas no implican aceptación en el leaderboard.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica; el modelo está diseñado para CPU y pesa 0,0 GB en el repositorio (pesos NumPy de menos de 1 millón de parámetros).
- GPU recomendadas: ninguna; funciona en cualquier CPU con Python y NumPy/SciPy.
- Cabe en GPU de consumo: sí, pero no es necesario; cualquier CPU es suficiente.
- Opciones de despliegue: ejecución directa de `encoder.py` junto a `model.npz`; no hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se han proporcionado modelos comparables en la información disponible. Se puede mencionar como referencia contextual que la evaluación sigue el protocolo ChemTEB (tareas PubChemSMILESBitextMining y PubChemSMILESPC), pero no se dispone de resultados de otros modelos en esas tareas para establecer una comparación cuantitativa.

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| PlatonicGram-SMILES-v1 | 958.464 | No aplica (spans de 1–8 caracteres) | MITNC-1.0 | Hugging Face y GitHub |
| Alternativas comparables | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- La rama de texto puede clasificar erróneamente cadenas de entrada cortas.
- La normalización simbólica descarta diferencias entre algunos compuestos y entre formas estereoquímicas, por lo que puede fusionar moléculas distintas.
- Una puntuación alta es solo una señal de recuperación: no establece identidad molecular, actividad biológica ni seguridad.
- Uso declarado únicamente para investigación en recuperación de texto.
- Sesgos y alucinación: no aplica generación de texto, por lo que no hay riesgo de alucinación en sentido estricto, pero sí de falsos positivos por similitud.
- Solapamiento entre entrenamiento y evaluación: aunque no se usaron pares de evaluación como ejemplos de entrenamiento y se aplicaron comprobaciones de exclusión, tanto entrenamiento como ambas tareas de evaluación derivan de PubChem, y la tarea de pares reutiliza entradas de bitexto (puntuaciones dependientes).
- Pueden permanecer alias no observados y compuestos relacionados.
- Licencia MITNC-1.0 con cláusula de exclusión ("NO CLAUDE") y restricciones de redistribución: revisar el texto completo antes de uso comercial o redistribución. Los componentes de terceros (software, datasets, código de benchmark) mantienen sus propias condiciones.
- Restricción de idioma: solo inglés.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/vyacheslav114514/PlatonicGram-SMILES-v1
- Repositorio y release versionado: https://github.com/ShiminLee/PlatonicGram-SMILES-v1
- Licencia: https://github.com/ShiminLee/PlatonicGram-SMILES-v1/blob/v1.0.0/LICENSE
- Mantenedor: https://github.com/ShiminLee
- Dataset de entrenamiento (shard 041): https://huggingface.co/datasets/hheiden/PubChem-124M-SMILES-SELFIES-InChI-IUPAC/tree/d4240af10be3a99139ae33e240afcd1807dcb52d/data
- Tarea MTEB PubChemSMILESBitextMining: https://leaderboard.mteb.org/tasks/PubChemSMILESBitextMining
- Tarea MTEB PubChemSMILESPC: https://leaderboard.mteb.org/tasks/PubChemSMILESPC
- Dataset de evaluación bitext: https://huggingface.co/datasets/BASF-AI/PubChemSMILESBitextMining/tree/36700ea628118312ebf2f90ad2353a9a8f188dc9
- Dataset de evaluación pair classification: https://huggingface.co/datasets/BASF-AI/PubChemSMILESPairClassification/tree/7ba40b69f5fe6ffe4cc189aac9e1710913c73c8a
- Paper ChemTEB: https://proceedings.mlr.press/v262/shiraee-kasmaee24a.html

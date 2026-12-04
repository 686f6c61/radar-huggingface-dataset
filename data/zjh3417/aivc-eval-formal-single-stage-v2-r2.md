# zjh3417/aivc-eval-formal-single-stage-v2-r2

## Resumen

AIVC-Eval formal-single-stage-v2-r2 es un repositorio de checkpoints de evaluación científica publicado por el usuario zjh3417 en Hugging Face. No se trata de un modelo de lenguaje generativo al uso, sino de un artefacto de reproducibilidad académica que contiene dos checkpoints de scGPT ajustados para las recetas de anotación del proyecto AIVC-Eval, junto con sus priors y configuración asociada.

scGPT es un modelo de foundation para datos de células individuales (single-cell) basado en arquitectura transformer, desarrollado por Cui, Wang y colaboradores y publicado en Nature Methods en 2024. Los checkpoints aquí alojados se han ajustado (fine-tuning) sobre los conjuntos de datos Pancrm y PBMC 10K, cuya procedencia se atribuye al depósito de datos de los autores de CellFM en Zenodo.

El interés de este repositorio es limitado y muy específico: sirve para reproducir experimentos de anotación celular dentro del marco AIVC-Eval. No es un modelo de propósito general, no está pensado para inferencia de texto y su licencia es "other" con términos que remiten a las fuentes originales. El tamaño total del repositorio es de 0,4 GB, coherente con dos checkpoints de aproximadamente 205 MB cada uno.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | scGPT (transformer para datos de single-cell) |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | other (términos upstream por artefacto) |
| Formato de pesos | PyTorch (.pt) |

## Arquitectura y entrenamiento

Los artefactos son dos checkpoints de scGPT guardados en formato PyTorch (`best_model.pt`), correspondientes a los identificadores SCA-R1607 y SCA-R1611, con tamaños de 205.422.311 y 205.410.023 bytes respectivamente. scGPT emplea una arquitectura transformer adaptada a datos de expresión génica de células individuales, con tokenización de genes y mecanismos de atención sobre perfiles de expresión.

El ajuste se ha realizado para las recetas de anotación del proyecto AIVC-Eval, utilizando como linaje de entrada los benchmarks Pancrm y PBMC 10K procedentes del depósito de CellFM en Zenodo (CC BY 4.0 para el depósito). No se proporcionan en la información disponible detalles sobre el número de tokens de entrenamiento, la composición exacta del dataset, ni si se aplicaron técnicas de RLHF o DPO, algo por otra parte esperable en un modelo de este dominio.

## Capacidades

- Anotación de tipos celulares a partir de datos de expresión de single-cell, según las recetas del proyecto AIVC-Eval.
- Extracción de representaciones (embeddings) de perfiles de expresión génica mediante el encoder de scGPT.
- Ajuste fino sobre nuevos conjuntos de datos de single-cell partiendo de los checkpoints proporcionados.
- Reproducción de experimentos académicos dentro del marco AIVC-Eval.
- No soporta generación de texto, tool calling, agentes ni capacidades multilingües: no es un modelo de lenguaje.
- No dispone de modo thinking, visión ni audio.

## Casos de uso

- Reproducibilidad académica: cargar los checkpoints SCA-R1607 y SCA-R1611 para replicar los resultados de anotación publicados en el marco AIVC-Eval, verificando los hashes SHA-256 incluidos en la model card.
- Benchmarking de anotación celular: utilizar los checkpoints como referencia frente a otros métodos de anotación sobre Pancrm y PBMC 10K, comparando métricas de precisión por tipo celular.
- Punto de partida para fine-tuning: emplear los pesos ajustados como inicialización para nuevos conjuntos de single-cell, aprovechando el preentrenamiento de scGPT y el ajuste específico ya realizado.
- Auditoría de procedencia de datos: el repositorio documenta el linaje de los datos (CellFM/Zenodo) y las atribuciones, lo que permite trazar el origen de los artefactos en publicaciones científicas.
- Integración en pipelines de análisis transcriptómico: incorporar el encoder de scGPT en flujos de análisis de scRNA-seq para obtener representaciones latentes antes de tareas de clustering o clasificación.
- Docencia e investigación en biología computacional: usar los checkpoints como material didáctico para ilustrar el ajuste de modelos foundation en datos biológicos, con términos de licencia claramente delimitados por artefacto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precisión; por el tamaño de los checkpoints (unos 205 MB cada uno), la inferencia cabe holgadamente en cualquier GPU consumer con al menos 4-8 GB de VRAM, aunque el consumo real depende del tamaño de lote y de la longitud de las secuencias de genes.
- GPU recomendadas: no se especifican; una RTX 3060 o superior debería ser suficiente para inferencia; para fine-tuning se recomienda al menos 16-24 GB de VRAM (RTX 4090, A100).
- Cabe en GPU consumer: sí, previsiblemente en la mayoría de tarjetas con 8 GB o más.
- Opciones de despliegue: PyTorch nativo (carga de `best_model.pt`); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Dominio | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AIVC-Eval formal-single-stage-v2-r2 (este) | Single-cell (scGPT ajustado) | no disponible | no disponible | other | Hugging Face |
| scGPT original (Cui et al.) | Single-cell | no disponible en esta ficha | no disponible | según repositorio original | Repositorio original |
| CellFM | Single-cell | no disponible en esta ficha | no disponible | según depósito original | Zenodo / repositorio original |

No se dispone de datos de rendimiento comparativo en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no debe evaluarse con benchmarks de texto (MMLU, HumanEval, GSM8K) ni usarse para generación de texto.
- La licencia "other" implica que los términos aplican por artefacto y remiten a las fuentes originales; es imprescindible revisar las condiciones de scGPT y del depósito de CellFM antes de cualquier uso comercial.
- El uso comercial no está garantizado: los términos upstream pueden restringirlo, y la model card no aclara explícitamente el régimen para producción.
- Solo se documentan dos checkpoints concretos con hashes SHA-256; cualquier otro artefacto del repositorio debe verificarse por separado.
- No se documentan sesgos, riesgos de alucinación ni limitaciones de contexto o idioma porque no aplican al dominio; en su lugar, el riesgo principal es la generalización limitada a los conjuntos Pancrm y PBMC 10K sobre los que se ajustó.
- La información disponible es muy escasa: no hay parámetros, contexto, datos de entrenamiento ni métricas, lo que dificulta una evaluación independiente.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin señales de validación por parte de la comunidad.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/zjh3417/aivc-eval-formal-single-stage-v2-r2
- Fuentes de datos y modelos de AIVC-Eval: https://huggingface.co/datasets/zjh3417/aivc-eval-dataset-sources
- Artículo de scGPT (Cui, Wang et al., Nature Methods): https://www.nature.com/articles/s41592-024-02201-0
- Depósito de datos de CellFM en Zenodo: https://zenodo.org/records/15138665

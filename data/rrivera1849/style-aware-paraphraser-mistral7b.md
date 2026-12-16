# rrivera1849/style-aware-paraphraser-mistral7b

## Resumen

`style-aware-paraphraser-mistral7b` es un modelo de parafraseo con control de estilo desarrollado por rrivera1849 como publicación oficial del artículo *Attacks on Machine-Text Detectors Retain Stylistic Fingerprints* (ICML, arXiv:2505.14608). Parte de `mistralai/Mistral-7B-Instruct-v0.3` (7.248 millones de parámetros) y se entrena en dos fases sobre el Reddit Million Users Dataset para reescribir paráfrasis generadas por Mistral-7B imitando el estilo de un autor humano concreto, especificado mediante 16 textos de referencia.

El modelo resuelve un problema de investigación en detección de texto generado: evaluar si los detectores actuales sobreviven a ataques de parafraseo adversarial con preservación de estilo. Según el artículo, con N=1 documento por autor el detector más fuerte de una batería de nueve baja su AUROC de ~1,00 a ~0,55, y es el único ataque evaluado que evade todos los detectores a escala de documento único.

Es relevante ahora porque la detección de texto sintético se está desplegando en plataformas educativas y de moderación, y este modelo proporciona una herramienta reproducible para hacer *stress-testing* de esos detectores y estudiar qué rasgos estilísticos sobreviven al parafraseo agresivo. Su uso previsto es exclusivamente de investigación en seguridad y defensa; el propio autor desaconseja explícitamente usarlo para engañar a lectores, evaluadores o plataformas.

## Especificaciones tecnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Mistral-7B-Instruct-v0.3), fine-tuning con LoRA + DPO |
| Parámetros totales | 7.248.023.552 |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada (heredada de Mistral-7B-Instruct-v0.3) |
| Tipos de cuantización | No disponible (pesos en safetensors; cuantizaciones GGUF/AWQ no publicadas por el autor) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (tamaño del repo: 14,5 GB) |
| Modelo base | mistralai/Mistral-7B-Instruct-v0.3 |
| Pipeline | text-generation |
| Librería | transformers |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura transformer decoder-only de Mistral-7B-Instruct-v0.3 y se entrena en dos etapas sobre el Reddit Million Users Dataset (Khan et al., 2021). La primera etapa es un SFT con LoRA (r=32, α=64, dropout=0,1), learning rate 2e-5 y 1 época, sobre triples de instrucción que mapean paráfrasis de Mistral-7B de un comentario de vuelta al estilo del autor original, condicionadas por 16 ejemplares de ese autor. La segunda etapa es un DPO guiado por detector (β=5, lr=1e-6, 3 épocas con decaimiento coseno), donde la señal de recompensa proviene de un clasificador `roberta-base` entrenado para discriminar las salidas del modelo SFT de texto humano genuino: el candidato "más humano" se etiqueta como `chosen` y otro candidato aleatorio como `rejected`.

La innovación técnica principal es el bucle de refinamiento iterativo descrito en la model card y en el artículo: se parte de 5 paráfrasis generadas por Mistral-7B-Instruct-v0.3 (prompt del Apéndice H.1), se alimentan junto con 16 ejemplares del autor objetivo a este modelo (prompt del Apéndice H.4), se muestrean 10 candidatos, se conservan los 5 con mayor similitud coseno SBERT respecto a los originales y se repite durante 3 iteraciones. El modelo está entrenado específicamente sobre comentarios de Reddit de 32 a 128 tokens; la evaluación del artículo muestra buena transferencia a reseñas de Amazon y peor a blogs, y para texto largo recomienda dividir en párrafos y refinar cada uno por separado ("Chunk & Merge", Apéndice L).

## Capacidades

- Generación de texto en inglés orientada a parafraseo con control de estilo.
- Transferencia de estilo de autor condicionada por 16 textos de referencia.
- Refinamiento iterativo con selección de candidatos por similitud semántica (SBERT).
- Reescritura adversarial de paráfrasis generadas por Mistral-7B-Instruct-v0.3 para reducir la detectabilidad por clasificadores de texto máquina.
- Funciona como componente de un pipeline de dos etapas: primero Mistral-7B-Instruct-v0.3 parafrasea el texto máquina y después este modelo aplica el estilo objetivo.
- No dispone de tool calling, function calling, modo de razonamiento explícito, visión, audio ni capacidades de agente multi-paso.
- Capacidad multilingüe limitada al inglés; no hay evidencia de soporte para otros idiomas.

## Casos de uso

- Evaluación de robustez de detectores de texto máquina: usar el modelo para generar paráfrasis adversariales sobre un corpus etiquetado y medir la caída de AUROC de clasificadores como RoBERTa-base o detectores comerciales, tal como hace el artículo con su batería de nueve detectores.
- Investigación en forense de texto: analizar qué rasgos estilísticos (longitud de frase, puntuación, vocabulario, estructura de párrafo) sobreviven al parafraseo agresivo y cuáles se pierden, para diseñar detectores basados en estilo más robustos.
- Desarrollo de defensas multi-documento: el artículo argumenta que la detección recupera fiabilidad cuando N supera ~25 documentos por autor; este modelo permite generar los conjuntos sintéticos necesarios para validar esas defensas.
- Auditoría de sistemas de moderación y autenticidad: simular ataques controlados contra pipelines de detección propios antes de desplegarlos en producción, verificando si cumplen umbrales de detección bajo parafraseo adversarial.
- Estudio académico de atribución de autoría: emplear el banco de autores de 12.000 autores × 3 generadores para experimentos de transferencia de estilo y atribución estilística.
- Investigación en privacidad y anonimización de estilo: evaluar hasta qué punto el parafraseo con estilo de un autor de referencia puede ocultar la huella estilística de un texto original, útil para estudiar riesgos de reidentificación.
- Docencia y divulgación sobre detección de IA: reproducir los experimentos del artículo con el cuaderno de demostración incluido en el repositorio, mostrando a estudiantes cómo evoluciona la detectabilidad con el número de documentos.

## Benchmarks y rendimiento

El artículo y la model card reportan un único resultado cuantitativo en el contexto de la evaluación adversarial sobre Reddit, con N=1 documento por autor y el detector más fuerte de la batería de nueve:

| Método | AUROC máximo (N=1), menor = mejor ataque |
|---|---:|
| Sin ataque | ≈ 1,00 |
| Este modelo (ataque) | ≈ 0,55 |

El mismo hallazgo se mantiene en Amazon y Blogs (dominios no vistos en entrenamiento), según las Figuras 1 y el Apéndice A del artículo. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: aproximadamente 14,5 GB de pesos más overhead de activaciones y KV cache; en la práctica se recomienda al menos 16-24 GB de VRAM para contexto moderado.
- En cuantización de 4 bits (no publicada oficialmente, pero aplicable con herramientas estándar sobre los pesos safetensors) cabría en torno a 4-5 GB, lo que permitiría ejecución en GPUs de consumo.
- GPUs recomendadas: A100 40/80 GB o H100 para despliegue de alto throughput; RTX 4090 (24 GB) y RTX 3090 (24 GB) para inferencia en FP16 con contexto moderado; GPUs de 8-12 GB solo con cuantización.
- Opciones de despliegue: transformers (librería declarada), text-generation-inference (TGI, etiqueta presente), endpoints compatibles de Hugging Face; vLLM, llama.cpp y Ollama no están declarados por el autor, aunque los pesos safetensors son compatibles con vLLM y con conversión a GGUF mediante herramientas externas.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| style-aware-paraphraser-mistral7b | 7.248 M | No disponible | Parafraseo adversarial con estilo de autor (DPO guiado por detector) | Apache 2.0 | Hugging Face (292 descargas, 1 like) |
| mistralai/Mistral-7B-Instruct-v0.3 | ~7.248 M | 32.768 tokens (según documentación pública del modelo base) | Instrucciones generales | Apache 2.0 | Hugging Face |
| Parafraseadores genéricos basados en Mistral-7B | ~7.248 M | No disponible | Parafraseo sin control de estilo | Apache 2.0 | No disponible |
| Detectores objetivo del artículo (p. ej. RoBERTa-base fine-tuned) | ~125 M | 512 tokens | Clasificación texto máquina vs humano | No disponible | No disponible |

No se dispone de comparativas cuantitativas publicadas frente a otros parafraseadores adversariales en la información proporcionada. La única cifra comparativa es la caída de AUROC de ~1,00 a ~0,55 frente al detector más fuerte de la batería del artículo.

## Limitaciones y advertencias

- Sesgos conocidos: entrenado exclusivamente con comentarios de Reddit de 32 a 128 tokens; el estilo aprendido refleja la distribución de ese corpus y puede no generalizar a registros formales o técnicos.
- Riesgo de alucinación y deriva semántica: el parafraseo iterativo con selección por SBERT puede alterar el significado original; el artículo recomienda dividir textos largos en párrafos y refinarlos por separado.
- Limitación de idioma: solo inglés; no hay evaluación en otros idiomas.
- Restricción de licencia: Apache 2.0 permite uso comercial, pero el autor declara usos prohibidos (engañar a lectores, evaluadores o plataformas sobre el origen humano del texto; suplantar a personas reales; producción masiva de contenido sintético para spam o manipulación). El modelo es de doble uso y la responsabilidad recae en el usuario.
- Caveat de producción: la detección se recupera cuando N supera ~25 documentos por autor, por lo que el ataque solo es efectivo a escala de documento único; no debe asumirse evasión sistemática en volúmenes grandes.
- Dependencia del pipeline: el modelo espera paráfrasis previas de Mistral-7B-Instruct-v0.3 y 16 ejemplares del autor objetivo; usarlo fuera de ese flujo (por ejemplo, sobre texto humano directo) no está validado.
- La model card está truncada en la sección de limitaciones en la información disponible, por lo que pueden existir advertencias adicionales no recogidas aquí.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/rrivera1849/style-aware-paraphraser-mistral7b
- Artículo (arXiv:2505.14608): https://arxiv.org/abs/2505.14608v3
- Repositorio de código: https://github.com/rrivera1849/style-aware-paraphrasing
- Banco de autores (dataset): https://huggingface.co/datasets/rrivera1849/style-aware-paraphraser-author-bank-reddit
- Salidas del artículo en tres dominios (dataset): https://huggingface.co/datasets/rrivera1849/style-aware-paraphraser-outputs
- Modelo base: https://huggingface.co/mistralai/Mistral-7B-Instruct-v0.3

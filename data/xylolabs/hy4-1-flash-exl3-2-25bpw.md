# Xylolabs/Hy4.1-flash-EXL3-2.25bpw

## Resumen

Hy4.1-flash-EXL3-2.25bpw es una cuantización en formato EXL3 (ExLlamaV3) del modelo multimodal Hy4.1-flash de Tencent, publicada por Xylolabs. El modelo base es un transformer de tipo mezcla de expertos (MoE) con 220.000 millones de parámetros totales —de los cuales 64.000 millones corresponden a parámetros Engram— y 12.000 millones de parámetros activos por token. Acepta entradas de texto e imagen y está orientado a cargas de trabajo de razonamiento, desarrollo frontend y uso de ordenador (computer use).

La ficha resulta relevante porque comprime los pesos BF16 originales a 2,25 bits por peso, reduciendo el repositorio a 74,5 GB y el consumo de memoria GPU a unos 51 GB en inferencia (53 GB con 131.072 tokens de contexto), lo que permite ejecutar un MoE de 220B en configuraciones con memoria limitada. La cuantización se realizó a partir de la revisión `0db369642c` del modelo base y requiere ExLlamaV3 v1.7.5 o superior, sirviéndose mediante TabbyAPI o el propio ExLlamaV3.

El modelo conserva el modo de razonamiento del original (las etiquetas think) y admite desactivarlo por petición mediante `reasoning_effort: no_think`. Su licencia es la Tencent Hy License 1.0, la misma del modelo original, y los idiomas declarados son inglés y chino.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos) con parámetros Engram |
| Parámetros totales | 220.000 millones en el modelo base (24.657.927.245 en los pesos del repositorio cuantizado) |
| Parámetros activos | 12.000 millones por token |
| Longitud de contexto | 131.072 tokens (el servidor soporta 32.768 por defecto; consumo de 53 GB con 131.072) |
| Tipos de cuantización | EXL3 a 2,25 bits por peso (variantes del mismo autor a 3,0 y 4,0 bpw) |
| Idiomas soportados | Inglés (en) y chino (zh) |
| Licencia | Tencent Hy License, versión 1.0 (license: other) |
| Formato de pesos | safetensors en formato EXL3 (ExLlamaV3), más tabla de n-gramas en `ngram_embedding.safetensors` (25 GB) |
| Librería | exllamav3 |
| Pipeline | image-text-to-text (multimodal texto-imagen) |
| Tamaño del repositorio | 74,5 GB |
| Memoria GPU estimada | 51 GB en inferencia; 53 GB con 131.072 tokens de contexto (más 25 GB de tabla n-gram, opcional en RAM) |

## Arquitectura y entrenamiento

El modelo base Hy4.1-flash es un transformer de tipo mezcla de expertos con 220.000 millones de parámetros totales, de los cuales 64.000 millones son parámetros Engram, y 12.000 millones de parámetros activos por token. Acepta de forma nativa entradas de texto e imagen. No se dispone en la información proporcionada de detalles sobre el número de tokens de entrenamiento, la composición del dataset ni el proceso de alineación (RLHF/DPO) del modelo original.

La cuantización EXL3 a 2,25 bpw se generó a partir de los pesos BF16 de la revisión `0db369642c` de tencent/Hy4.1-flash. Según las mediciones del autor, esta cuantización presenta una divergencia KL de 0,0975 frente al modelo BF16 en sus propias respuestas sobre 120 preguntas, de 0,1433 en WikiText-2 y de 0,1451 en texto reservado, con una tasa de coincidencia Top-1 del 93,5% y 9 de 9 comprobaciones superadas (dos de ellas con imágenes). El modelo soporta decodificación especulativa con el drafter DFly2.1 del modelo original, aunque la model card indica que los archivos EXL3 todavía no pueden cargar ese drafter y que se deja fuera.

## Capacidades

- Generación de texto y razonamiento multimodal: acepta texto e imágenes como entrada y produce texto, con modo de razonamiento activable o desactivable mediante las etiquetas think (`reasoning_effort: no_think`).
- Trabajo de conocimiento cotidiano: el modelo base destaca en tareas de conocimiento general y productividad.
- Desarrollo frontend: desarrollo web, generación de código y tareas de interfaz según las mejoras declaradas del modelo base.
- Computer use: uso de ordenador mediante interfaces.
- Soporte de agentes y razonamiento en varios pasos.
- Multilingüe limitado a inglés y chino.
- Cuantización de memoria: 2,25 bpw para entornos con restricciones de VRAM.

## Casos de uso

- Atención al cliente automatizada: el modelo gestiona conversaciones multiturno con contexto largo (hasta 131.072 tokens) y comprensión de imágenes adjuntas, lo que permite atender consultas con capturas o documentos escaneados.
- Desarrollo frontend asistido: generación y revisión de código de interfaz en un flujo de tipo IDE o CI/CD, aprovechando las mejoras declaradas del modelo base en frontend y su licencia para uso comercial sujeto a condiciones.
- Agentes de computer use: automatización de tareas de navegación y escritorio mediante agentes multimodales que interpretan pantallas y ejecutan acciones.
- Análisis documental con imágenes: extracción de información de facturas, formularios o diagramas en entornos con VRAM limitada (51 GB), beneficiándose de la cuantización a 2,25 bpw.
- Asistentes de conocimiento interno en inglés y chino: despliegue de un chatbot corporativo bilingüe con razonamiento desactivable (`no_think`) para reducir latencia en respuestas simples.
- Inferencia en servidores con memoria restringida: servir el MoE de 220B mediante TabbyAPI con `--max-seq-len 32768` en GPUs de 80 GB (A100/H100) cuando no hay presupuesto para las variantes de 3,0 o 4,0 bpw.
- Evaluación y experimentación de cuantizaciones: comparar la fidelidad frente a BF16 usando las métricas KL y Top-1 publicadas, con el archivo `accuracy-by-size.csv` como referencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. Sí se ofrecen métricas de fidelidad de la cuantización frente al modelo BF16:

| Cuantización | Tamano | KL, propias respuestas | KL, WikiText-2 | KL, texto reservado | Top-1 | Comprobaciones |
|---|---:|---:|---:|---:|---:|---:|
| Xylolabs EXL3 4,0 bpw | 114,7 GB | 0,0150 | 0,0287 | 0,0319 | 97,4% | 9/9 |
| Xylolabs EXL3 3,0 bpw | 96,2 GB | 0,0458 | 0,0778 | 0,0768 | 95,6% | 9/9 |
| Xylolabs EXL3 2,25 bpw | 74,4 GB | 0,0975 | 0,1433 | 0,1451 | 93,5% | 9/9 |

Las comprobaciones consisten en nueve tareas cortas en TabbyAPI, dos de ellas con imágenes. Todas las variantes por debajo de 4,5 bpw están destinadas a configuraciones con memoria limitada.

## Requisitos de hardware

- VRAM estimada: 51 GB en inferencia; 53 GB con 131.072 tokens de contexto. La tabla de n-gramas (`ngram_embedding.safetensors`, 25 GB) es adicional y se lee del disco fila a fila, por lo que conviene mantenerla en SSD; `--ngram-ram true` la carga en memoria principal.
- GPU recomendadas: GPU NVIDIA con al menos 51 GB de memoria para el modelo; A100 80 GB o H100 son las opciones naturales. No cabe en GPU de consumo (RTX 4090 con 24 GB no es suficiente).
- Opciones de despliegue: ExLlamaV3 v1.7.5 o posterior, y TabbyAPI como servidor. El servidor escucha en `http://127.0.0.1:5000/v1` e imprime su clave de API.
- Arranque recomendado: `./start.sh --model-name Hy4.1-flash-EXL3-2.25bpw --max-seq-len 32768 --cache-size 32768 --vision true`.
- Latencia y throughput: no disponibles en la información proporcionada.
- Decodificación especulativa: el trickle de rendimiento con el drafter DFly2.1 no está disponible aún en los archivos EXL3.

## Comparativa con modelos similares

| Modelo | Parámetros | Activos | Contexto | Cuantización | Licencia | Memoria | Fidelidad Top-1 |
|---|---|---:|---|---|---|---|---|
| Hy4.1-flash-EXL3-2.25bpw | 220B | 12B | 131.072 | EXL3 2,25 bpw | Tencent Hy 1.0 | 51-53 GB | 93,5% |
| Hy4.1-flash-EXL3-3.0bpw | 220B | 12B | 131.072 | EXL3 3,0 bpw | Tencent Hy 1.0 | no disponible | 95,6% |
| Hy4.1-flash-EXL3-4.0bpw | 220B | 12B | 131.072 | EXL3 4,0 bpw | Tencent Hy 1.0 | no disponible | 97,4% |
| tencent/Hy4.1-flash (BF16) | 220B | 12B | no disponible | BF16 | Tencent Hy 1.0 | no disponible | referencia |

La comparativa se limita a las variantes del mismo modelo porque la información proporcionada no incluye otros modelos de categoría comparable.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada; al ser un modelo entrenado principalmente en inglés y chino, puede presentar sesgos culturales y de idioma.
- Riesgo de alucinación: inherente a los modelos de lenguaje; el modo de razonamiento no lo elimina.
- Idiomas: solo inglés y chino declarados; el rendimiento en castellano no está garantizado.
- Licencia: Tencent Hy License 1.0 (license: other), con condiciones que deben revisarse antes de uso comercial; no es una licencia de código abierto estándar.
- Requisitos de librería: necesita ExLlamaV3 v1.7.5 o superior; versiones anteriores no cargan los archivos.
- Limitación de decodificación especulativa: el drafter DFly2.1 de Hy4.1-flash no se puede cargar todavía en formato EXL3 y queda fuera.
- Calidad de cuantización: a 2,25 bpw la divergencia KL frente a BF16 es mayor (0,0975 en propias respuestas) que en las variantes de 3,0 y 4,0 bpw; el autor la destina a configuraciones con memoria limitada.
- Tabla de n-gramas: 25 GB adicionales; en discos lentos, usar `--ngram-ram true` para evitar penalización en prompts largos.
- No hay benchmarks estándar publicados en la información disponible, por lo que la evaluación de capacidades debe hacerse mediante pruebas propias.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Hy4.1-flash-EXL3-2.25bpw
- Modelo base: https://huggingface.co/tencent/Hy4.1-flash
- Modelo base en ModelScope: https://modelscope.cn/models/Tencent-Hunyuan/Hy4.1-flash
- Modelo base en AtomGit: https://ai.gitcode.com/tencent_hunyuan/Hy4.1-flash
- Sitio oficial: https://hy.tencent.ai/research/hy4-flash
- GitHub del modelo base: https://github.com/Tencent-Hunyuan/Hy4.1-flash
- ExLlamaV3: https://github.com/turboderp-org/exllamav3
- TabbyAPI: https://github.com/theroyallab/tabbyAPI
- Variante EXL3 3,0 bpw: https://huggingface.co/Xylolabs/Hy4.1-flash-EXL3-3.0bpw
- Variante EXL3 4,0 bpw: https://huggingface.co/Xylolabs/Hy4.1-flash-EXL3-4.0bpw
- Repositorio del autor (Xylolabs): https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks de cuantización: https://huggingface.co/Xylolabs/Hy4.1-flash-EXL3-2.25bpw/blob/main/BENCHMARKS.md
- CSV de precisión por tamano: https://huggingface.co/Xylolabs/Hy4.1-flash-EXL3-2.25bpw/blob/main/accuracy-by-size.csv
- Licencia: https://huggingface.co/Xylolabs/Hy4.1-flash-EXL3-2.25bpw/blob/main/LICENSE

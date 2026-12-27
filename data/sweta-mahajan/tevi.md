# sweta-mahajan/TEVI

## Resumen
TEVI (Text-Conditioned Editing of Visual Representations via Sparse Autoencoders for Improved Vision-Language Alignment) es un conjunto de checkpoints de investigación publicado por sweta-mahajan en el marco de un trabajo aceptado en Findings of EMNLP 2026. El método propone editar las representaciones visuales de modelos vision-language (CLIP ViT-B/16, CLIP ViT-L/14 y SigLIP ViT-B/16) condicionadas por texto, utilizando autoencoders dispersos (SAE) para mejorar la alineación entre imagen y lenguaje.

El repositorio, de 18,6 GB, no es un modelo generativo ni un LLM, sino un paquete de pesos y máscaras experimentales: pesos de los modelos base entrenados sobre CC12M y MAD, sus SAE correspondientes, una SAE aleatoria de control, máscaras TEVI y baselines de ablación (sin SAE, con SAE aleatoria, sin condicionamiento negativo y fine-tuning de CLIP). Está pensado para reproducir los resultados del artículo mediante el código disponible en el repositorio de GitHub del grupo neuroexplicit-saar.

Su relevancia es metodológica: ofrece un artefacto reproducible y con licencia MIT para investigar la interpretabilidad y la edición de representaciones en sistemas de visión-lenguaje, en un momento en el que los SAE se han convertido en una herramienta estándar de análisis de modelos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Codificadores de vision CLIP ViT-B/16, CLIP ViT-L/14 y SigLIP ViT-B/16, mas autoencoders dispersos (SAE) y mascaras de edicion TEVI |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no aplica (codificadores visuales, no modelo de lenguaje) |
| Tipos de cuantizacion | no disponible (checkpoints PyTorch en punto flotante) |
| Idiomas soportados | no disponible (entradas de texto del codificador entrenado en CC12M/MAD) |
| Licencia | MIT |
| Formato de pesos | PyTorch (`torch.load`), sin estado del optimizador |

## Arquitectura y entrenamiento
El repositorio contiene checkpoints de tres codificadores visuales de tipo transformer (ViT): CLIP ViT-B/16, CLIP ViT-L/14 y SigLIP ViT-B/16. Sobre esos modelos se entrenan autoencoders dispersos (SAE) y se aplica la edición TEVI, que modifica la representación visual condicionada por texto. También se incluye una SAE aleatoria como control, SAE con decodificador aprendido y CG-SAE en el conjunto MAD, además de máscaras por semilla (las liberadas corresponden a seed 0).

Los datos de entrenamiento indicados en la model card son dos conjuntos: CC12M (carpetas `cc12m` y `cc12m_masks`) y MAD (carpeta `mad`). Se liberan los baselines de ablación para ViT-B/16: sin SAE, con SAE aleatoria, sin condicionamiento negativo (`without_neg_cond`) y CLIP con fine-tuning (`finetune`). No se detalla en la información disponible el número de tokens, la composición del dataset ni si hubo etapas de preferencia (RLHF/DPO), extremo esperable dado que no es un modelo de lenguaje generativo.

## Capacidades
- Análisis de representaciones visuales mediante SAE sobre CLIP y SigLIP.
- Edición de representaciones visuales condicionada por texto (TEVI) para estudiar y mejorar la alineación vision-lenguaje.
- Reproducción de ablaciones: comparación frente a baselines sin SAE, con SAE aleatoria y sin condicionamiento negativo.
- Evaluación de alineación en los conjuntos CC12M y MAD.
- No es un modelo de generación de texto, código, matemáticas ni vision-lenguaje generativo: no hace cumplir las capacidades de un LLM.
- Soporte de tool calling, agentes o modo razonamiento: no aplica.

## Casos de uso
- Investigación en interpretabilidad de representaciones visuales: cargar los checkpoints en el pipeline del repositorio TEVI para analizar las características activadas por la SAE sobre CLIP ViT-B/16 y ViT-L/14.
- Reproducción de artefactos de un artículo de EMNLP 2026: descargar el paquete y ejecutar los scripts con la configuración `configs/paths.env` para validar las métricas reportadas en el artículo.
- Estudio de edición condicionada por texto: aplicar las máscaras TEVI sobre representaciones visuales y medir el efecto en la alineación imagen-texto frente a las variantes de control.
- Análisis de sesgo y sensibilidad del codificador: comparar activaciones de la SAE antes y después de la edición para identificar características correlacionadas con atributos concretos.
- Experimentos de destilación o transferencia: usar las representaciones editadas como señal adicional para entrenar otros adaptadores de alineación.
- Docencia en cursos de visión artificial: emplear checkpoints y baselines como ejemplo reproducible de evaluación controlada con SAE, dado que la licencia MIT permite uso académico y comercial.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible. La model card no incluye tablas de métricas; los resultados cuantitativos están en el artículo asociado y en el repositorio de GitHub.

## Requisitos de hardware
- Tamaño del repositorio: 18,6 GB en disco. Diseñado para descarga local con `huggingface-cli`.
- VRAM estimada: no disponible en la información proporcionada; depende de qué combinación de ViT-B/16, ViT-L/14 y SigLIP se cargue. CLIP ViT-L/14 es la pieza más pesada del paquete.
- GPU recomendadas: no disponible; los ViT-B/16 y SigLIP ViT-B/16 caben en GPUs de consumo habituales en punto flotante, mientras que ViT-L/14 puede requerir GPUs de mayor memoria (A100, H100 o RTX 3090/4090) según el tamaño de lote.
- Opciones de despliegue: no aplica un servidor de inferencia de LLM; el uso es mediante PyTorch y el código del repositorio `neuroexplicit-saar/TEVI`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares
| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TEVI (este repositorio) | Checkpoints de CLIP/SigLIP + SAE | no disponible | no aplica | MIT | Hugging Face |
| CLIP ViT-B/16 (OpenAI) | Codificador vision-lenguaje | ~150 M | 77 tokens de texto | MIT (pesos) | Disponible en múltiples repositorios |
| CLIP ViT-L/14 (OpenAI) | Codificador vision-lenguaje | ~430 M | 77 tokens de texto | MIT (pesos) | Disponible en múltiples repositorios |
| SigLIP ViT-B/16 (Google) | Codificador vision-lenguaje | ~200 M | no disponible | Licencia propia de Google | Disponible en Hugging Face |

La comparativa es estructural: TEVI no compite como modelo independiente, sino que añade SAE y máscaras de edición sobre estos codificadores.

## Limitaciones y advertencias
- Los checkpoints solo contienen pesos; requieren el código del repositorio de GitHub para cargar y aplicar las máscaras correctamente.
- Las máscaras liberadas corresponden únicamente a seed 0; no se cubren otras semillas.
- No es un modelo generativo: no puede usarse para producción de texto, código ni tareas de razonamiento.
- No consta información sobre composición de datos, filtrado ni sesgos de los codificadores subyacentes; se heredan los sesgos de CLIP y SigLIP y de los datasets CC12M y MAD.
- La evaluación se limita a los conjuntos usados en el artículo; no hay evidencia de generalización fuera de ellos.
- Licencia MIT declarada tanto para código como para checkpoints, sin restricciones de uso comercial explícitas; conviene verificar la licencia de los modelos base CLIP/SigLIP cargados desde otros repositorios.
- Riesgo de alucinación: concepto no aplicable a un paquete de representaciones; el uso de las representaciones editadas en sistemas downstream arrastra los errores de alineación del codificador base.

## Enlaces
- Hugging Face: https://huggingface.co/sweta-mahajan/TEVI
- Repositorio de código: https://github.com/neuroexplicit-saar/TEVI
- Artículo: TEVI: Text-Conditioned Editing of Visual Representations via Sparse Autoencoders for Improved Vision-Language Alignment (Findings of EMNLP 2026); enlace directo no disponible en la información proporcionada.

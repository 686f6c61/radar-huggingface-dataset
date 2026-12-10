# Uzhi-AI/Uzhi-OCR-Prism-3.2

## Resumen

Uzhi-OCR-Prism-3.2 es un modelo de visión-lenguaje (VLM) de código abierto especializado en el análisis y parseo de documentos, desarrollado por KingdomAI (Uzhi-AI). Con 1.415 millones de parámetros y licencia Apache 2.0, convierte PDFs, escaneos, documentos financieros, artículos académicos, fórmulas químicas y fotografías en Markdown y JSON estructurados y trazables, pensados para alimentar pipelines de LLM, RAG y flujos agénticos.

El modelo se construye sobre la arquitectura de visión de Qwen2.5-VL (encoder ViT de 32 capas) combinada con un decoder de lenguaje de la familia Qwen3 (28 capas), con embeddings atados, en un único checkpoint de aproximadamente 2,8 GB. Su diseño de parseo unificado en dos etapas integra el análisis de layout de página completa, la reconstrucción del orden de lectura y el reconocimiento de alta resolución por región sin necesidad de un detector de layout externo.

Es relevante porque ofrece salida estructurada con coordenadas de bloque y por celda, lo que permite atribución de fuentes fiable, y porque sus pesos estándar de `Qwen2_5_VLForConditionalGeneration` funcionan sin conversión tanto en GPU NVIDIA (CUDA) como en aceleradores Huawei Ascend y otros aceleradores domésticos, lo que facilita su despliegue en producción con vLLM y Transformers.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen2_5_VLForConditionalGeneration (ViT de 32 capas + LLM de 28 capas, embeddings atados) |
| Parametros totales | 1.415.072.768 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (en el ejemplo de vLLM se usa `--max-model-len 16384`) |
| Tipos de cuantizacion | no disponible (pesos publicados en bfloat16) |
| Idiomas soportados | zh, en, ja, ko, multilingual |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (701 tensores, bfloat16) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura `Qwen2_5_VLForConditionalGeneration`, que combina un encoder visual ViT de 32 capas con un decoder de lenguaje de 28 capas de la familia Qwen3, con embeddings atados y 701 tensores en total. El checkpoint se distribuye en bfloat16 con un tamaño de repositorio de 2,8 GB y un SHA-256 de pesos publicado (`8f8d497ee492779db12536c70225defdf8779c118ba6dda31f7b4698133d19d9`).

La innovación técnica principal es un diseño de parseo unificado en dos etapas con un único conjunto de pesos: la etapa 1 redimensiona la página completa a 1036×1036 (BICUBIC) y ejecuta un prompt de análisis de layout (`Analyze the image layout.`) para detectar regiones y reconstruir el orden de lectura; la etapa 2 recorta cada región de la página original en alta resolución y la decodifica con parámetros de decodificación específicos (temperatura 0.0, penalizaciones de repetición y presencia ajustadas según el tipo de contenido). No se detalla en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO.

## Capacidades

- Reconocimiento óptico de caracteres (OCR) y parseo de documentos completos a Markdown y JSON estructurados.
- Análisis de layout de página completa y reconstrucción del orden de lectura.
- Reconocimiento de tablas complejas con celdas combinadas, salida HTML y 14 tipos de datos de celda estructurados, incluyendo fusión de tablas entre páginas.
- Reconocimiento de fórmulas matemáticas en LaTeX equilibrado.
- Reconocimiento nativo de fórmulas químicas en formato SMILES.
- Salida trazable con coordenadas de bounding box por bloque y por celda, para atribución de fuentes.
- Procesamiento de PDFs en streaming con aislamiento de fallos por página.
- Guarda de consistencia multilingüe de escrituras y recuperación de bucles de repetición.
- Capacidades multilingües en chino, inglés, japonés, coreano y otros idiomas.
- Compatibilidad con tool calling y function calling a través de la pila de Transformers y vLLM (heredada de la arquitectura Qwen2.5-VL).

## Casos de uso

- Digitalización de archivos PDF y escaneos para RAG: el modelo convierte documentos completos en Markdown estructurado con coordenadas de bloque, lo que permite indexar fragmentos y citar la fuente exacta en sistemas de recuperación aumentada.
- Extracción de datos de documentos financieros: los filings y estados contables se parsean a JSON con tablas HTML de celdas combinadas, facilitando la ingesta automatizada en bases de datos y hojas de cálculo.
- Procesamiento de artículos académicos: la combinación de reconocimiento de layout, fórmulas LaTeX y tablas permite convertir papers a Markdown listo para publicación o para entrenamiento de modelos.
- Reconocimiento de fórmulas químicas: la salida SMILES nativa permite digitalizar literatura química y alimentar bases de datos moleculares o herramientas de quimioinformática.
- Automatización de pipelines documentales en producción: el despliegue con vLLM y el procesamiento en streaming con aislamiento de fallos por página permiten gestionar lotes grandes de PDFs con tolerancia a errores.
- Despliegue en infraestructura no NVIDIA: al ejecutarse sin conversión en Huawei Ascend y aceleradores domésticos, es adecuado para entornos con requisitos de soberanía tecnológica o hardware no CUDA.
- Enriquecimiento de flujos agénticos: la salida JSON trazable con coordenadas permite que agentes LLM citen y verifiquen fragmentos concretos de documentos durante razonamientos multi-paso.

## Benchmarks y rendimiento

La model card indica que el modelo fue evaluado con scripts oficiales sin modificar en `OmniDocBench`, `DP-Bench`, `CC-OCR`, `olmOCR-Bench` y `Real5-OmniDocBench`, y que se sitúa entre los primeros puestos en dimensiones clave. Sin embargo, no se proporcionan cifras numéricas concretas en la información disponible.

No se han publicado resultados de benchmarks numéricos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 1.415 millones de parámetros en bfloat16, los pesos ocupan aproximadamente 2,8 GB; el consumo real depende de la resolución de imagen y de la longitud de contexto (en el ejemplo de vLLM se usa `--max-model-len 16384`).
- GPU recomendadas: no se especifican modelos concretos; el modelo funciona en GPU NVIDIA con CUDA y en Huawei Ascend y aceleradores domésticos.
- Cabe en GPU de consumo: sí, por tamaño de pesos (2,8 GB en bfloat16), aunque no se detallan modelos concretos ni requisitos de memoria para imágenes de alta resolución.
- Opciones de despliegue: vLLM (recomendado para producción, con `vllm serve`), Transformers (`Qwen2_5_VLForConditionalGeneration`), CLI `uzhi-ocr` con gateway de serving, y Text Generation Inference (según los tags del repositorio).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Uzhi-OCR-Prism-3.2 | 1.415 M | no disponible (ejemplo con 16384) | Apache 2.0 | Parseo unificado en dos etapas, salida trazable, soporte Ascend |
| Uzhi-OCR-Luma | no disponible | no disponible | no disponible | Single-pass VLM de la misma familia, anunciado como "coming soon" |
| Uzhi-OCR-Zero | no disponible | no disponible | no disponible | Motor CPU/zero-GPU de la misma familia, anunciado como "coming soon" |

No se dispone de datos de benchmarks ni de especificaciones de modelos competidores externos en la información proporcionada para establecer una comparación cuantitativa.

## Limitaciones y advertencias

- No se detallan sesgos conocidos en la información disponible; como modelo entrenado sobre datos multilingües, puede heredar sesgos de sus corpus de entrenamiento.
- Riesgo de alucinación en la transcripción de texto, tablas o fórmulas, especialmente en documentos de baja calidad o escaneos degradados; la model card incluye mecanismos de recuperación de bucles de repetición, lo que sugiere que este es un modo de fallo conocido.
- La longitud de contexto no está documentada; el ejemplo de despliegue con vLLM limita a 16384 tokens, lo que puede restringir páginas muy densas o documentos de muchas páginas sin segmentación.
- El soporte de idiomas se limita a zh, en, ja, ko y multilingüe genérico; no se garantiza cobertura de otras escrituras.
- La licencia Apache 2.0 permite uso comercial, pero la model card remite a los archivos `LICENSE` y `NOTICE` para condiciones adicionales.
- El modelo requiere un pipeline de dos etapas con prompts y parámetros de decodificación específicos; usarlo fuera de ese flujo puede degradar la calidad de la salida.
- El número de descargas (90) y de likes (0) es bajo, lo que indica una adopción todavía limitada y poca validación comunitaria independiente.

## Enlaces

- Hugging Face: https://huggingface.co/Uzhi-AI/Uzhi-OCR-Prism-3.2
- GitHub del proyecto: https://github.com/Uzhi-AI/uzhi-ocr-prism
- Organización en GitHub: https://github.com/Uzhi-AI
- ModelScope: https://modelscope.cn/models/Uzhi-AI/Uzhi-OCR-Prism-3.2
- Documentación de evaluación: https://github.com/Uzhi-AI/uzhi-ocr-prism/blob/main/docs/evaluation.md

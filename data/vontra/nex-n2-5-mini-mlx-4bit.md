# Vontra/Nex-N2.5-mini-MLX-4bit

## Resumen

Nex-N2.5-mini-MLX-4bit es una conversión comunitaria a 4 bits del checkpoint BF16 Nex-N2.5-mini de Nex-AGI, publicada por el usuario Vontra (conversión atribuida a TensorFold) para su ejecución en Apple Silicon mediante la librería MLX. El modelo original es un modelo de lenguaje y visión de arquitectura `qwen3_5_moe` (mixture-of-experts) que procesa entradas de imagen y texto y genera texto, con un total de 35.107.181.936 parámetros según los tensores safetensors del repositorio. Esta versión cuantizada ocupa 20,4 GB en disco y está pensada para flujos de trabajo locales en Mac con memoria unificada.

La relevancia de esta ficha radica en que se trata de una conversión no oficial: no es un lanzamiento de Nex-AGI, sino una adaptación independiente que aplica cuantización afín de MLX-VLM con pesos de 4 bits y tamaño de grupo 64. El conversor reporta una media de 4,649 bits por peso, ya que los módulos multimodales excluidos por el predicado por defecto del conversor conservan mayor precisión. La model card advierte de que no se ha validado la decodificación MTP (multi-token prediction) y recomienda mantenerla desactivada.

El contexto de uso es la inferencia local en Apple Silicon mediante oMLX 0.6.4, con parámetros de muestreo recomendados por el proyecto upstream (temperatura 0,7, top_p 0,95, top_k 40). Las pruebas publicadas son verificaciones básicas de aritmética, llamada a herramienta y visión sintética, no una evaluación completa de código, visión o capacidades de agente. La licencia declarada es Apache-2.0, heredada del repositorio upstream.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | qwen3_5_moe (mixture-of-experts, vision-language) |
| Parametros totales | 35.107.181.936 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits afín MLX-VLM, group size 64; media reportada de 4,649 bits por peso; módulos multimodales a mayor precisión |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

El modelo base emplea la arquitectura `qwen3_5_moe`, una variante de mezcla de expertos orientada a entradas de imagen y texto, tal como indican las etiquetas `mixture-of-experts`, `vision-language` y el pipeline `image-text-to-text`. El checkpoint BF16 inspeccionado declaraba una capa MTP (multi-token prediction), aunque no contenía tensores MTP coincidentes; por ello esta conversión no ofrece decodificación MTP probada y recomienda mantenerla desactivada.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO en el modelo original. La conversión aplica cuantización afín de MLX-VLM con pesos de 4 bits y tamaño de grupo 64, dejando sin cuantizar los módulos multimodales excluidos por el predicado por defecto del conversor. El resultado es una media de 4,649 bits por peso, superior a los 4 bits nominales. La model card no documenta innovaciones de entrenamiento adicionales más allá de la propia arquitectura MoE y la capa MTP declarada.

## Capacidades

- Generación de texto conversacional a partir de entradas de texto e imagen (pipeline `image-text-to-text`).
- Razonamiento aritmético básico: la comprobación registrada con `reasoning_effort="none"` devolvió correctamente 323 para 17 × 19.
- Llamada a herramientas (tool calling): se verificó el formato de una llamada forzada a una herramienta meteorológica con argumento "Paris", aunque no se ejecutó la herramienta.
- Generación de código: cuatro peticiones de código probadas, una finalizada de forma natural y tres alcanzaron el límite de 4096 tokens; los bloques completos se verificaron sintácticamente, no se ejecutaron.
- Salida estructurada en JSON: la prueba de JSON estructurado pasó.
- Capacidades de visión: identificación correcta de una imagen sintética roja en la validación básica.
- Generación de texto largo: una historia finalizó a las 925 palabras, superando el rango solicitado de 700–900.
- Modo de razonamiento configurable mediante `reasoning_effort` (en las pruebas se usó `"none"` como condición de test, no como recomendación upstream).
- Capacidades multilingües: no disponibles.

## Casos de uso

- Inferencia local en Mac con Apple Silicon: el formato MLX y el tamaño de 20,4 GB permiten cargar el modelo en equipos con memoria unificada amplia y ejecutarlo mediante oMLX, sin depender de GPUs dedicadas ni de servicios en la nube.
- Asistente conversacional multimodal en escritorio: al aceptar entradas de imagen y texto, puede emplearse para describir capturas, responder preguntas sobre imágenes y mantener diálogos multi-turno, aunque la calidad en contexto largo y multi-turno no está verificada.
- Prototipado de agentes con tool calling: el formato de llamada a herramientas pasó la verificación, por lo que sirve para experimentar con flujos de agente en local antes de migrar a un despliegue en servidor.
- Generación de código asistida en entornos de desarrollo locales: las pruebas muestran una velocidad de aproximadamente 103–104 tokens de salida por segundo de tiempo de API, adecuada para autocompletado interactivo, con la salvedad de que la corrección del código no se ha evaluado.
- Extracción de datos estructurados: la prueba de JSON estructurado superada permite usar el modelo para convertir texto o imágenes en registros JSON en pipelines locales de procesamiento.
- Tareas de razonamiento y cálculo sencillo: la verificación aritmética correcta lo hace apto para asistentes de cálculo básico y respuestas factuales cortas, siempre con verificación posterior.
- Evaluación y experimentación con cuantización MoE: útil para investigadores que quieran medir el impacto de la cuantización 4 bits en un MoE de 35 mil millones de parámetros sobre hardware Apple.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente que las puntuaciones de benchmarks upstream no son evaluaciones de esta cuantización. Las únicas métricas publicadas son de validación funcional:

| Prueba | Resultado |
|---|---|
| Aritmética (17 × 19) | 323 (correcto, con `reasoning_effort="none"`) |
| Llamada a herramienta forzada (clima, "Paris") | Formato correcto; no ejecutada |
| Imagen sintética roja | Identificada correctamente |
| JSON estructurado | Superado |
| Peticiones de código | 1 de 4 finalizada; 3 alcanzaron el límite de 4096 tokens |
| Historia de 700–900 palabras | 925 palabras (excede el rango) |
| Throughput de salida | ~103–104 tokens por segundo de tiempo de API (extremo a extremo, no benchmark controlado) |

## Requisitos de hardware

- VRAM/memoria: el repositorio ocupa 20,4 GB en disco; la carga en memoria unificada requiere al menos ese tamaño más overhead de ejecución. La model card no ha medido el pico de memoria por petición ni los límites de ajuste de contexto, por lo que no se reclama ninguna recomendación de nivel de memoria para Mac.
- Hardware validado: Apple Silicon Studio con 256 GiB de memoria unificada, probado el 9 de septiembre de 2026 con oMLX 0.6.4.
- GPU dedicadas (A100, H100, RTX 4090): no aplicable, ya que el formato MLX está orientado a Apple Silicon; no se documenta soporte para CUDA.
- Opciones de despliegue: oMLX (versión probada 0.6.4); la librería declarada es `mlx` y las etiquetas incluyen `mlx-vlm`. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: aproximadamente 103–104 tokens de salida por segundo de tiempo de API extremo a extremo, sin control de estado de caché; no es un benchmark de decodificación controlado.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nex-N2.5-mini-MLX-4bit (esta ficha) | 35.107.181.936 | no disponible | safetensors MLX 4 bits | apache-2.0 | Hugging Face, 219 descargas |
| Nex-N2.5-mini (BF16, upstream) | no disponible | no disponible | BF16 | apache-2.0 | Hugging Face (nex-agi) |
| Otras conversiones MLX de la misma familia | no disponible | no disponible | MLX | no disponible | no disponible |

No se dispone de datos de benchmarks ni de especificaciones de contexto para establecer una comparación cuantitativa con alternativas de la misma categoría.

## Limitaciones y advertencias

- Conversión no oficial: no es un lanzamiento de Nex-AGI; la arquitectura, el entrenamiento y el logotipo original pertenecen a Nex-AGI y a los contribuidores upstream.
- MTP no validado: el checkpoint BF16 no contenía tensores MTP coincidentes pese a declarar una capa; esta versión no ofrece decodificación MTP probada y debe mantenerse desactivada.
- Evaluación limitada: las pruebas son verificaciones básicas de aritmética, herramienta, visión sintética y JSON; no constituyen una evaluación completa de código, visión o agentes.
- Código no ejecutado: los bloques de código se verificaron sintácticamente, no se ejecutaron; la corrección del código y las respuestas incompletas siguen siendo limitaciones.
- Repetición en decodificación codiciosa: se recomienda evitar greedy decoding, que reprodujo un bucle de repetición en las pruebas.
- Contexto largo y multi-turno no verificados: la calidad en ventanas largas y conversaciones multi-turno no está validada.
- Memoria no medida: no se ha medido el pico de memoria por petición ni los límites de ajuste de contexto.
- Idiomas no documentados: no hay información sobre cobertura lingüística.
- Riesgo de alucinación y sesgos: no documentados en la información disponible; aplican los riesgos generales de los modelos de lenguaje.
- Licencia Apache-2.0 heredada del upstream, que permite uso comercial, pero sin garantías por parte del conversor comunitario.

## Enlaces

- Hugging Face (esta conversión): https://huggingface.co/Vontra/Nex-N2.5-mini-MLX-4bit
- Modelo base BF16: https://huggingface.co/nex-agi/Nex-N2.5-mini
- Repositorio upstream Nex-N2.5: https://github.com/nex-agi/Nex-N2.5
- Sitio de Nex-AGI: https://nex-agi.com/
- Perfil del conversor TensorFold: https://huggingface.co/TensorFold
- TensorFold: https://tensorfold.dev

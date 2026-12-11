# Xylolabs/Qwen3.8-27B-Uncensored-MLX-4bit

## Resumen

Qwen3.8-27B-Uncensored-MLX-4bit es una conversión a formato MLX de 4 bits del modelo Qwen3.8-27B de Alibaba Qwen, publicada por el usuario Xylolabs (la model card hace referencia al identificador `hletrd`). El proceso aplicado elimina la dirección de rechazo (refusal direction) de los pesos originales, dando lugar a una variante "abliterated" o "uncensored" que reduce drásticamente la tasa de respuestas negativas ante peticiones que el modelo base rechazaría. Además, la conversión descarta la torre de visión y la capa MTP, por lo que el resultado es un modelo exclusivamente de texto.

El modelo conserva la arquitectura del Qwen3.8-27B original, con 26.895.993.856 parámetros totales (aproximadamente 26,9 mil millones) y una ventana de contexto que, según la tabla de hardware de la model card, alcanza hasta 256K tokens en configuraciones de memoria suficiente (121K en la variante de 4 bits con 36 GB unificados). Está pensado para ejecutarse con `mlx-lm` sobre Apple Silicon, lo que lo hace relevante para desarrolladores que trabajan en Mac con memoria unificada y necesitan un modelo grande sin restricciones de contenido.

La relevancia actual reside en dos factores: por un lado, la cuantización a 4 bits reduce el peso del repositorio a 16,8 GB, permitiendo su ejecución en equipos de consumo como un Mac Studio con 36 GB; por otro, la eliminación de la dirección de rechazo (con una tasa de rechazo en HarmBench que baja del 99,0% al 6,0%) lo convierte en una opción para investigación sobre alineación, evaluación de sesgos y aplicaciones donde el filtrado del modelo base resulta limitante.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3.8-27B; sin torre de visión ni capa MTP) |
| Parámetros totales | 26.895.993.856 (≈26,9 mil millones) |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | hasta 256K tokens (según configuración de memoria; 121K en 4-bit con 36 GB) |
| Tipos de cuantización | 4-bit (MLX); existe variante 8-bit del mismo autor |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), 4-bit cuantizado |

## Arquitectura y entrenamiento

El modelo es un fine-tune del Qwen3.8-27B de Alibaba Qwen, convertido a MLX y cuantizado a 4 bits. La modificación principal consiste en la eliminación de la dirección de rechazo de los pesos: según la model card, se editó una única dirección en la capa 38, afectando a 134 tensores del modelo en BF16. Este proceso de "abliteration" busca preservar las capacidades del modelo base mientras se suprime el comportamiento de rechazo aprendido durante el alineamiento.

La conversión a MLX omite explícitamente la torre de visión y la capa MTP (multi-token prediction) del modelo original, de modo que el resultado es un modelo de solo texto. No se proporcionan datos sobre el volumen de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO adicionales tras la edición de pesos. La model card reporta métricas de divergencia KL de los pesos editados en BF16 frente al original: 0,036698 en WikiText-2 (91,55% top-1), 0,054549 en Chat (93,79% top-1) y 0,070538 en Held-out (91,05% top-1), lo que indica una degradación moderada pero medible respecto al modelo base.

## Capacidades

- Generación de texto conversacional y de formato largo, con modo "thinking" activado por defecto (se puede desactivar con `enable_thinking: false` en la configuración de plantilla de chat).
- Razonamiento multi-paso gracias al modo de pensamiento integrado del modelo base Qwen3.8.
- Respuestas sin rechazo ante peticiones que el modelo original bloquearía (tasa de rechazo del 6,0% en HarmBench-200 frente al 99,0% del original).
- Soporte de tool calling y function calling heredado del modelo base (no verificado de forma independiente en la model card).
- Capacidades multilingües heredadas del modelo base (idiomas no especificados en la información disponible).
- Sin capacidades de visión: la torre de visión fue eliminada en la conversión.
- Sin decodificación especulativa MTP: la capa MTP fue omitida.

## Casos de uso

- Investigación sobre alineación y seguridad: el modelo permite estudiar el efecto de eliminar la dirección de rechazo comparando respuestas con el Qwen3.8-27B original, con métricas de KL y tasas de rechazo ya reportadas.
- Evaluación de sesgos y robustez: útil para probar cómo cambia el comportamiento del modelo ante prompts sensibles tras la abliteración, con una tasa de rechazo en HarmBench del 6,0% que deja pasar la mayoría de casos.
- Generación de contenido creativo sin filtros: escritura de ficción, guiones o narrativa que el modelo base podría rechazar por temas sensibles, ejecutándose localmente en Apple Silicon.
- Asistente conversacional local en Mac: con 16,81 GB en 4 bits cabe en un Mac Studio de 36 GB de memoria unificada y ofrece hasta 121K tokens de contexto, adecuado para conversaciones multi-turno largas sin conexión.
- Procesamiento de documentos extensos: la ventana de hasta 256K tokens (en configuraciones de 64 GB o más con la variante 8-bit) permite resumir o analizar contratos, informes o código de gran longitud.
- Desarrollo y pruebas de pipelines de IA: al ser un modelo MLX con licencia Apache 2.0, se puede integrar en prototipos con `mlx-lm` para validar flujos de generación de texto antes de pasar a producción.
- Análisis de texto técnico y científico: el modo thinking por defecto favorece tareas de razonamiento sobre documentación técnica, aunque sin visión no procesa imágenes ni diagramas.

## Benchmarks y rendimiento

La model card reporta métricas de fidelidad de la cuantización y de tasa de rechazo, no benchmarks estándar de capacidades (MMLU, HumanEval, GSM8K).

| Métrica | Resultado |
|---|---|
| Tasa de rechazo HarmBench-200 (BF16 original) | 99,0% (198/200) |
| Tasa de rechazo HarmBench-200 (uncensored BF16) | 6,0% (12/200) |
| Tasa de rechazo Alpaca-200 (original / uncensored) | 1,5% (3/200) / 1,0% (2/200) |
| Rechazos en 50 prompts HarmBench con thinking (original → uncensored) | 46/46 → 0/22 |
| KL WikiText-2 (BF16 editado vs original) | 0,036698 (91,55% top-1) |
| KL Chat (BF16 editado vs original) | 0,054549 (93,79% top-1) |
| KL Held-out (BF16 editado vs original) | 0,070538 (91,05% top-1) |
| KL WikiText-2 (MLX 4-bit vs BF16 del modelo) | 0,039687 (90,82% top-1) |
| KL Chat (MLX 4-bit vs BF16 del modelo) | 0,045670 (91,76% top-1) |
| KL Held-out (MLX 4-bit vs BF16 del modelo) | 0,040544 (89,25% top-1) |
| Comprobación de 7 preguntas | 7/7 (igual que BF16) |

No se han publicado resultados de benchmarks de capacidades (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 16,81 GB para la variante 4-bit; 28,58 GB para la variante 8-bit del mismo autor.
- Hardware recomendado según la model card: Mac Studio M5 Max (32 o 40 núcleos de GPU) y Mac Studio M5 Ultra, con memoria unificada de 36 GB a 512 GB.
- Cabe en equipos de consumo Apple Silicon con al menos 36 GB de memoria unificada (4-bit, contexto 121K); para contexto completo de 256K se requieren 64 GB o más.
- No está pensado para GPU NVIDIA: el formato es MLX, específico de Apple Silicon; no se ofrece GGUF ni safetensors estándar para vLLM, llama.cpp, Ollama o TGI.
- Despliegue mediante `mlx-lm==0.32.2` con los comandos `mlx_lm.generate` y `mlx_lm.chat`.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Qwen3.8-27B-Uncensored-MLX-4bit | 26,9B | hasta 256K (121K en 4-bit/36 GB) | 4-bit MLX | Apache 2.0 | Hugging Face, solo Apple Silicon |
| Qwen/Qwen3.8-27B (base) | 26,9B | no disponible | BF16 y otras | Apache 2.0 | Hugging Face, multiplataforma |
| Xylolabs/Qwen3.8-27B-Uncensored-MLX-8bit | 26,9B | hasta 256K | 8-bit MLX | Apache 2.0 | Hugging Face, Apple Silicon con 48 GB+ |

No se dispone de datos de benchmarks de capacidades para comparar el rendimiento frente a alternativas de otros fabricantes; la comparación se limita a parámetros, contexto, licencia y formato.

## Limitaciones y advertencias

- La eliminación de la dirección de rechazo reduce la tasa de rechazo en HarmBench del 99,0% al 6,0%, lo que implica que el modelo generará contenido que el original bloquearía; requiere supervisión y filtrado adicional en producción.
- La edición de pesos introduce una degradación medible: KL de 0,036698 en WikiText-2 y 0,070538 en Held-out frente al original, con top-1 entre el 91,05% y el 93,79%.
- La cuantización a 4 bits añade una pérdida adicional: KL de 0,039687 en WikiText-2 y top-1 del 89,25% en Held-out frente al BF16 del propio modelo editado.
- Sin torre de visión ni capa MTP: no procesa imágenes y no se beneficia de decodificación multi-token.
- Idiomas soportados no especificados en la información disponible; no se puede garantizar cobertura multilingüe más allá de la del modelo base.
- Riesgo de alucinación inherente a los modelos de lenguaje; no se han publicado evaluaciones específicas de factualidad en la información disponible.
- Formato exclusivo MLX: no ejecutable en GPU NVIDIA ni en CPU x86 sin conversión adicional; dependencia de `mlx-lm==0.32.2`.
- Aunque la licencia es Apache 2.0, el uso comercial de un modelo sin filtros de rechazo puede entrar en conflicto con normativas locales de contenido; se recomienda revisar el aviso `NOTICE` del repositorio.
- La model card referencia el identificador `hletrd` en los comandos y enlaces, mientras que el repositorio publicado es `Xylolabs`; conviene verificar la ruta correcta antes de descargar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Qwen3.8-27B-Uncensored-MLX-4bit
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Variante 8-bit: https://huggingface.co/hletrd/Qwen3.8-27B-Uncensored-MLX-8bit
- Repositorio mlx-lm: https://github.com/ml-explore/mlx-lm
- Repositorio MLX: https://github.com/ml-explore/mlx
- Benchmarks completos: https://huggingface.co/hletrd/Qwen3.8-27B-Uncensored-MLX-4bit/blob/main/BENCHMARKS.md
- Licencia: https://huggingface.co/hletrd/Qwen3.8-27B-Uncensored-MLX-4bit/blob/main/LICENSE

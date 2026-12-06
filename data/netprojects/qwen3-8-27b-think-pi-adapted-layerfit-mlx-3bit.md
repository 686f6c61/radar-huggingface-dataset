# netprojects/Qwen3.8-27B-think-pi-adapted-LayerFit-MLX-3bit

## Resumen

Qwen3.8-27B-think-pi-adapted LayerFit MLX 3-bit es una cuantización de precisión mixta del modelo harness-hub/Qwen3.8-27B-think-pi-adapted, una adaptación del Qwen3.8-27B de Alibaba para el agente de programación "pi" con el modo de razonamiento (thinking) activado. La publica netprojects (Paris Michalas, NetProjects) y está empaquetada en formato MLX para Apple Silicon, con el objetivo de hacer viable un modelo de aproximadamente 28.200 millones de parámetros en Macs de 24 GB de memoria unificada. El repositorio ocupa 13,2 GB y, según el autor, la build necesita unos 13,1 GB en disco.

La innovación principal es LayerFit, una búsqueda por capas que asigna presupuestos de bits distintos a cada bloque (MLP, atención, atención lineal, embeddings y cabeza de salida) en función de cuánto degrada cada uno la calidad a baja precisión. Según la model card, frente a una cuantización estándar de 3 bits del mismo tamaño, LayerFit alcanza un 88,8 % de acuerdo top-1 con bf16 (frente a 84,4 %) y reduce el error KL un 38 % (0,0892 frente a 0,1446). Mantiene la torre de visión en bf16 e incluye la cabeza de predicción multi-token (MTP) del modelo base a 8 bits para acelerar la decodificación.

Es relevante ahora porque demuestra que la cuantización selectiva por capas permite ejecutar modelos multimodales de casi 28B en hardware de consumo de Apple con pérdida de calidad medida y acotada, algo que las cuantizaciones uniformes de 3 bits no logran con la misma fidelidad. El formato es MLX estándar, por lo que funciona con mlx-lm, mlx-vlm y LM Studio sin modificaciones, y la licencia es Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (familia Qwen3.5, segun tag `qwen3_5`), con atención lineal y predicción multi-token (MTP) |
| Parametros totales | 28.206.101.232 (28,2B) |
| Parametros activos | no disponible (no se indica que sea MoE; el dato de safetensors sugiere un modelo denso) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 3 bits de precisión mixta (LayerFit); torre de visión en bf16; cabeza MTP en 8 bits; existen builds 2, 2.5, 4, 6 y 8 bits del mismo modelo |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | MLX (safetensors), compatible con mlx-lm, mlx-vlm y LM Studio |

## Arquitectura y entrenamiento

El modelo base es una adaptación de Qwen3.8-27B para el agente de programación pi con thinking activado, publicada por harness-hub. Por los tags del repositorio (`qwen3_5`, `mlx-vlm`, `image-text-to-text`) se trata de un transformer multimodal de la familia Qwen3.5 con torre de visión, bloques de atención estándar y de atención lineal, y una cabeza de predicción multi-token (MTP) que permite decodificación especulativa. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO en el modelo original ni en la adaptación.

Esta build concreta no reentrena el modelo: aplica una receta de cuantización LayerFit encontrada originalmente para el Qwen3.8-27B base y revalidada sobre esta adaptación. El proceso mide la sensibilidad de cada capa (MLP, atención, atención lineal, embeddings y cabeza de salida) a baja precisión y distribuye el presupuesto de bits donde más ayuda, manteniendo el mismo tamaño total que una cuantización uniforme de 3 bits. La receta exacta está en `layerfit-recipe.json` dentro del repositorio. La torre de visión se conserva en bf16 y la cabeza MTP en 8 bits.

## Capacidades

- Generación de texto y razonamiento con modo thinking (etiquetas think) activado por defecto en la adaptación.
- Entrada de imagen: pipeline image-text-to-text con torre de visión preservada en bf16; el autor verifica la entrada de imagen en la build de 4 bits y asume la misma torre aquí.
- Programación y tool calling: la model card reporta "Coding 3/3, tool call: pass" en su harness interno.
- Matemáticas: GSM8K-50 con thinking desactivado da 46/50 según el autor.
- Decodificación especulativa mediante la cabeza MTP incluida a 8 bits (`--draft-kind mtp` en mlx-vlm).
- Conversacional multi-turno (tag `conversational`).
- Capacidades multilingües: no disponibles como dato declarado; el harness de evaluación menciona pasajes en inglés, otros idiomas, código, tool calls y matemáticas, pero sin lista de idiomas.

## Casos de uso

- Asistencia de programación en local en un Mac de 24 GB: el modelo, adaptado al agente pi con thinking, puede generar y revisar código con tool calling en un portátil Apple Silicon sin conexión a la nube, aprovechando la decodificación MTP para reducir latencia.
- Automatización de tareas de agente multi-paso: la combinación de thinking y tool calling permite encadenar llamadas a funciones (lectura de ficheros, ejecución de comandos, consultas a API) en flujos de trabajo de CI/CD o scripting local.
- Análisis de imágenes con descripción y razonamiento: al conservar la torre de visión, se puede usar para transcribir capturas, describir diagramas o extraer información de documentos escaneados desde una herramienta de escritorio.
- Prototipado e investigación en Mac: desarrolladores que quieran evaluar el comportamiento de un modelo de 28B multimodal sin GPU dedicada pueden usar esta build como aproximación fiel al bf16 (88,8 % de acuerdo top-1 en el harness del autor).
- Razonamiento matemático asistido: con GSM8K-50 en 46/50 con thinking desactivado, es adecuado para resolución de problemas aritméticos y verificación de cálculos en cuadernos o scripts, no para matemáticas avanzadas.
- Despliegue en LM Studio para uso personal: al ser MLX estándar, se carga directamente en LM Studio y mlx-lm, lo que facilita probar prompts y comparar con otras builds (2, 2.5, 4 bits) en el mismo equipo.
- Evaluación comparativa de cuantizaciones: útil para estudiar el impacto de LayerFit frente a cuantización uniforme en tareas de código, tool calling y matemáticas.

## Benchmarks y rendimiento

Datos publicados por el autor en la model card (harness propio, no benchmarks estándar de la comunidad):

| Prueba | Resultado |
|---|---|
| GSM8K-50, thinking off | 46/50 |
| Coding 3/3, tool call | pass |
| Thinking 2/2 | pass |
| Entrada de imagen | misma torre de visión que la build de 4 bits (verificada allí) |
| Acuerdo top-1 con bf16 (LayerFit 3-bit) | 88,8 % |
| Acuerdo top-1 con bf16 (3-bit estándar) | 84,4 % |
| Error KL (LayerFit 3-bit) | 0,0892 |
| Error KL (3-bit estándar) | 0,1446 (38 % superior) |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, etc.) en la información disponible para esta build; el autor remite a la model card del modelo base para los resultados del publicador original.

## Requisitos de hardware

- VRAM/memoria unificada estimada: unos 13,1 GB en disco; el autor indica que la build está pensada para Macs de 24 GB, dejando margen para macOS y prompts largos (la descarga es como máximo el 60 % de la memoria).
- GPU recomendadas: Apple Silicon con 24 GB de memoria unificada (M-series Pro/Max). Para 16 GB existen builds de 2 y 2,5 bits; para 32 GB, la de 4 bits; para 48 GB o más, las de 6 y 8 bits.
- No está pensada para GPU NVIDIA: el formato es MLX, exclusivo de Apple Silicon. No cabe en GPUs de consumo tipo RTX 4090 por incompatibilidad de runtime, no por memoria.
- Opciones de despliegue: mlx-vlm (imagen y texto, con MTP), mlx-lm (solo texto), LM Studio. No es compatible con vLLM, llama.cpp, Ollama ni TGI al no ser GGUF ni un formato de esos runtimes.
- Latencia y throughput: no disponibles. El autor menciona que la cabeza MTP a 8 bits acelera la decodificación, pero no publica cifras de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-27B-think-pi-adapted LayerFit MLX 3-bit (este) | 28,2B | no disponible | 3-bit mixta MLX | Apache-2.0 | Hugging Face, MLX/LM Studio |
| Qwen3.8-27B-think-pi-adapted LayerFit MLX 4-bit (misma familia) | 28,2B | no disponible | 4-bit mixta MLX | Apache-2.0 | Hugging Face, MLX/LM Studio |
| Qwen3.8-27B-think-pi-adapted MLX 6-bit / 8-bit (misma familia) | 28,2B | no disponible | 6/8-bit MLX | Apache-2.0 | Hugging Face, MLX/LM Studio |
| harness-hub/Qwen3.8-27B-think-pi-adapted (base sin cuantizar) | 28,2B | no disponible | bf16 | Apache-2.0 | Hugging Face |

No se dispone de datos de benchmarks comparables con modelos de otros fabricantes en la información proporcionada, por lo que la comparativa se limita a las distintas builds de la misma familia.

## Limitaciones y advertencias

- La cuantización a 3 bits introduce degradación medible: el acuerdo top-1 con bf16 es del 88,8 %, es decir, aproximadamente un 11 % de discrepancias en las pruebas del autor.
- Los benchmarks publicados (GSM8K-50, coding 3/3, thinking 2/2) son muestras muy pequeñas y de harness propio; no sustituyen a evaluaciones estándar y no deben extrapolarse a producción.
- La verificación de la entrada de imagen se hizo en la build de 4 bits, no directamente en esta; el autor asume equivalencia por compartir torre de visión.
- No se declaran idiomas soportados ni sesgos conocidos; el comportamiento multilingüe no está documentado.
- La longitud de contexto no está especificada, lo que impide planificar cargas con prompts largos con garantías.
- El modelo base está adaptado al agente pi con thinking activado; puede no comportarse igual que el Qwen3.8-27B original en otras tareas.
- Exclusivo de Apple Silicon: no es desplegable en infraestructura NVIDIA ni en servidores x86 convencionales, lo que limita su uso en producción fuera del ecosistema Mac.
- La licencia Apache-2.0 permite uso comercial, pero el autor advierte que no está afiliado al publicador del modelo base; conviene revisar LICENSE y NOTICE del repositorio y del modelo base.
- LayerFit es una marca registrada de NetProjects; la receta concreta está en `layerfit-recipe.json` y conviene validarla en el caso de uso propio antes de confiar en ella.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/netprojects/Qwen3.8-27B-think-pi-adapted-LayerFit-MLX-3bit
- Modelo base: https://huggingface.co/harness-hub/Qwen3.8-27B-think-pi-adapted
- Build de 2 bits: https://huggingface.co/netprojects/Qwen3.8-27B-think-pi-adapted-LayerFit-MLX-2bit
- Build de 2,5 bits: https://huggingface.co/netprojects/Qwen3.8-27B-think-pi-adapted-LayerFit-MLX-2.5bit
- Build de 4 bits: https://huggingface.co/netprojects/Qwen3.8-27B-think-pi-adapted-LayerFit-MLX-4bit
- Build de 6 bits: https://huggingface.co/netprojects/Qwen3.8-27B-think-pi-adapted-MLX-6bit
- Build de 8 bits: https://huggingface.co/netprojects/Qwen3.8-27B-think-pi-adapted-MLX-8bit
- Colección LayerFit MLX builds: https://huggingface.co/collections/netprojects/layerfit-mlx-builds-6b0ad24ace6f450872d036e5
- Perfil del autor: https://huggingface.co/netprojects
- Sitio del autor: https://netprojects.com

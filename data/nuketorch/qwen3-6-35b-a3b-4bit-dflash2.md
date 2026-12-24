# NukeTorch/Qwen3.6-35B-A3B-4bit-DFlash2

## Resumen

Qwen3.6-35B-A3B-4bit-DFlash2 es un paquete publicado por NukeTorch que reúne en un mismo repositorio dos artefactos emparejados: el modelo Qwen3.6-35B-A3B cuantizado a 4 bits en formato MLX, procedente de mlx-community, y un modelo borrador (draft model) DFlash2, procedente de incoai, para decodificación especulativa. El objetivo es que un único comando de descarga entregue una pareja de pesos compatible con la versión de NukeTorch 1.0.5 con la que se realizaron las mediciones publicadas. El autor indica explícitamente que no modifica ningún peso: ambos artefactos se incluyen en las revisiones concretas que se usaron en las pruebas.

El modelo base es Qwen3.6-35B-A3B, un modelo de arquitectura Mixture of Experts con 35 000 millones de parámetros totales y unos 3 000 millones activos por token, del que este repositorio solo distribuye una versión cuantizada a 4 bits. La relevancia de esta ficha radica en el enfoque de despliegue: optimización para Apple Silicon (chips M4 Max y M5 Max), inferencia local con decodificación especulativa y una API compatible con OpenAI servida mediante `nuketorch-serve`. El repositorio ocupa 21,5 GB y está bajo licencia Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (Qwen3.6-35B-A3B), pesos en formato MLX cuantizados a 4 bits; incluye modelo borrador DFlash2 para decodificación especulativa |
| Parametros totales | 35B (modelo base Qwen3.6-35B-A3B) |
| Parametros activos | 3B (aproximadamente, segun el sufijo A3B del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits (formato MLX, carpeta `Qwen3.6-35B-A3B-4bit`) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (repositorio); el motor NukeTorch tiene licencia propia con tiers de uso |
| Formato de pesos | safetensors (MLX), repositorio de 21,5 GB con dos carpetas: `Qwen3.6-35B-A3B-4bit/` y `Qwen3.6-35B-A3B-DFlash2/` |

## Arquitectura y entrenamiento

El repositorio no incluye información sobre el entrenamiento del modelo base. Los pesos provienen íntegramente de terceros: la carpeta principal es una copia de `mlx-community/Qwen3.6-35B-A3B-4bit` en la revisión `38740b847e4cb78f352aba30aa41c76e08e6eb46`, y la carpeta del borrador es una copia de `incoai/Qwen3.6-35B-A3B-DFlash2` en la revisión `51ef7b6923ad6c14cb1bb41c37a9041446496ab6`. La model card afirma explícitamente que no se ha cambiado nada en los pesos.

La innovación técnica del paquete no está en los pesos sino en la combinación: modelo objetivo cuantizado a 4 bits más un modelo borrador DFlash2 que permite decodificación especulativa, es decir, proponer varios tokens con el borrador y verificarlos en paralelo con el modelo grande para acelerar la generación. El motor de inferencia (NukeTorch) es el encargado de aplicar esta técnica en Apple Silicon. No se dispone de datos sobre el dataset de entrenamiento, número de tokens, uso de RLHF/DPO ni detalles arquitectónicos finos del modelo base más allá de lo que indica su nombre (MoE con 35B totales y 3B activos).

## Capacidades

- Generación de texto y código, tal como evidencian los prompts de benchmark empleados (cinco prompts de programación, un prompt de historia corta y un prompt de conteo hasta 100).
- Decodificación especulativa con modelo borrador DFlash2, gestionada por el motor NukeTorch.
- Servidor HTTP compatible con la API de chat completions de OpenAI en el puerto 8080, mediante `nuketorch-serve http`.
- Atención a múltiples usuarios concurrentes: el benchmark registra pruebas con 2, 4 y 8 usuarios simultáneos.
- Soporte de pipeline parallelism entre máquinas mediante NukeTorch Enterprise (por invitación, requiere licencia de evaluación).
- Capacidades de razonamiento, matemáticas, vision, tool calling o agentes: no disponible en la información proporcionada.

## Casos de uso

- Desarrollo local en Mac con Apple Silicon: un desarrollador puede descargar el paquete con un solo comando de `hf` y levantar un servidor compatible con OpenAI, integrándolo en herramientas que ya hablan ese protocolo sin cambios de cliente.
- Evaluación de decodificación especulativa: el paquete incluye modelo objetivo y borrador en las revisiones exactas con las que se midió, lo que permite reproducir los números publicados con `nuketorch-serve bench` y `nuketorch-serve report`.
- Generación de código asistida en local: los benchmarks se centraron en prompts de programación (517,5 tok/s con Prompt A y 520,4 tok/s con Prompt D), lo que lo hace adecuado para asistentes de código en estación de trabajo con M5 Max o M4 Max.
- Servicio multiusuario en un solo equipo: con 48 GB de memoria unificada y entre 533,6 y 821,8 tok/s totales con 2, 4 y 8 usuarios concurrentes, es viable para un equipo pequeño que comparta un único Mac de gama alta.
- Pruebas de concepto y prototipado de aplicaciones de chat: el servidor expone la API de chat completions de OpenAI, de modo que se puede conectar cualquier framework cliente que la soporte.
- Evaluación comercial del motor: organizaciones que superen los umbrales gratuitos pueden solicitar una licencia de evaluación de 30 días y, en su caso, una licencia comercial o de NukeTorch Enterprise.
- Estudio de rendimiento comparado entre motores: el informe de benchmarks compara cuatro motores en un M5 Max, útil para decisiones de infraestructura en entornos Apple.

## Benchmarks y rendimiento

Mediciones publicadas por NukeTorch en un M5 Max con 48 GB de memoria unificada:

| Test | Tokens por segundo |
|---|---:|
| Prompt A (5 prompts de programación) | 517,5 |
| Prompt B (contar hasta 100) | 597,5 |
| Prompt C (historia corta) | 482,7 |
| Prompt D (coding-15) | 520,4 |
| 2 usuarios simultáneos (total) | 533,6 |
| 4 usuarios simultáneos (total) | 679,3 |
| 8 usuarios simultáneos (total) | 821,8 |

No se han publicado en la información disponible resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) para el modelo base ni para esta cuantización.

## Requisitos de hardware

- Memoria: el benchmark se realizó en un M5 Max con 48 GB de memoria unificada; el repositorio completo ocupa 21,5 GB en disco y hay que sumar el espacio de trabajo del modelo y del borrador en memoria.
- Chips soportados según la model card: Apple M5 Max o M4 Max.
- Sistema operativo: macOS 27.2 o posterior.
- Motor: NukeTorch 1.0.5 (instalación mediante script `install.sh` desde el release 1.0.5 en GitHub).
- Despliegue: `nuketorch-serve http --model ... --draft-model ... --port 8080`, con API compatible con OpenAI.
- Opciones de despliegue en otras plataformas (vLLM, llama.cpp, Ollama, TGI): no disponible; los pesos están en formato MLX y el flujo descrito es específico de NukeTorch en Apple Silicon.
- Latencia y throughput: entre 482,7 y 597,5 tok/s en un usuario según el prompt, y hasta 821,8 tok/s totales con 8 usuarios concurrentes en el M5 Max de 48 GB medido.
- NukeTorch Enterprise permite repartir un modelo entre máquinas con pipeline parallelism, previa licencia de evaluación por invitación.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| NukeTorch/Qwen3.6-35B-A3B-4bit-DFlash2 (este paquete) | 35B totales / 3B activos | no disponible | Apache-2.0 | Hugging Face, 0 descargas, 0 likes a fecha de la ficha | Incluye borrador DFlash2; orientado a NukeTorch en Apple Silicon |
| mlx-community/Qwen3.6-35B-A3B-4bit | 35B totales / 3B activos | no disponible | Apache-2.0 | Hugging Face (revisión `38740b84...`) | Solo pesos cuantizados a 4 bits, sin borrador |
| incoai/Qwen3.6-35B-A3B-DFlash2 | Borrador para decodificación especulativa | no disponible | Apache-2.0 | Hugging Face (revisión `51ef7b69...`) | Solo el modelo borrador |
| Qwen/Qwen3.6-35B-A3B | 35B totales / 3B activos | no disponible | Apache-2.0 | Hugging Face | Modelo base sin cuantizar ni borrador |

Los tres primeros son los componentes y variantes del propio paquete; no se dispone de información sobre modelos de otros fabricantes para una comparación externa.

## Limitaciones y advertencias

- Repositorio con 0 descargas y 0 likes en el momento de redactar la ficha: no hay evidencia pública de uso ni de validación independiente de esta combinación concreta.
- La model card no documenta la longitud de contexto, los idiomas soportados ni capacidades específicas del modelo base; cualquier uso que dependa de estos datos requiere consultar la ficha de Qwen/Qwen3.6-35B-A3B.
- La decodificación especulativa solo acelera cuando el borrador acierta; el propio autor remite al README para entender cómo se contabiliza la velocidad y qué esperar con otros prompts, chips y ajustes.
- Requisitos muy restrictivos de plataforma: macOS 27.2 o superior, chips M5 Max o M4 Max y NukeTorch 1.0.5. No es un paquete portable a otras plataformas.
- La licencia Apache-2.0 cubre los pesos, pero el software NukeTorch tiene términos propios: gratis para uso personal, escuelas y universidades y organizaciones (no gubernamentales ni internacionales) con menos de 10 millones de dólares de ingresos y 250 personas, en hasta 250 máquinas trabajando por separado; el resto tiene 30 días de evaluación y después necesita licencia comercial.
- NukeTorch Enterprise está por invitación y bajo licencia de evaluación solicitada.
- El modelo es una cuantización a 4 bits de un modelo MoE: cabe esperar cierta degradación de calidad respecto al modelo base en precisión completa, aunque no se publican mediciones de esa degradación.
- Riesgo de alucinación y sesgos: no disponible en la información proporcionada; como todo modelo de lenguaje, deben aplicarse verificaciones en producción.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/NukeTorch/Qwen3.6-35B-A3B-4bit-DFlash2
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
- Pesos cuantizados de origen: https://huggingface.co/mlx-community/Qwen3.6-35B-A3B-4bit
- Modelo borrador de origen: https://huggingface.co/incoai/Qwen3.6-35B-A3B-DFlash2
- Vídeo demo: https://youtu.be/tj_VcOJ0VKk
- Informe de benchmarks: https://nuketorch.ai/reports/qwen36_35b_four_engines_M5.pdf
- Repositorio de NukeTorch y términos de licencia: https://github.com/NukeTorch/nuketorch
- Instalador de NukeTorch 1.0.5: https://github.com/NukeTorch/nuketorch/releases/download/1.0.5/install.sh
- Contacto para licencias: contact@nuketorch.ai

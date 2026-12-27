# NukeTorch/Qwen3.8-27B-4bit-DFlash2

## Resumen

NukeTorch/Qwen3.8-27B-4bit-DFlash2 es un paquete de descarga publicado por el usuario NukeTorch que reúne dos artefactos: el modelo base cuantizado a 4 bits `Qwen3.8-27B-4bit` (procedente de mlx-community) y el modelo borrador `Qwen3.8-27B-DFlash2` (procedente de incoai) diseñado para decodificación especulativa. No se modifica ningún peso: el repositorio es un bundle que fija revisiones concretas de ambos componentes para que una sola orden los descargue emparejados.

El modelo subyacente es Qwen/Qwen3.8-27B, un transformer de 27.000 millones de parámetros, aquí distribuido en formato 4 bits orientado a Apple Silicon (etiqueta `apple-silicon`) y pensado para ejecutarse con el motor NukeTorch sobre chips M4 Max y M5 Max con macOS 27.2 o posterior. La relevancia del bundle radica en que la decodificación especulativa exige que el modelo objetivo y el borrador sean compatibles; agrupar ambos en un único repositorio elimina el riesgo de emparejar revisiones divergentes.

El repositorio ocupa 19,9 GB y se publica bajo licencia Apache-2.0, la misma que declaran los autores de los dos componentes originales. A fecha de creación (21 de noviembre de 2026) no registra descargas ni likes, y su último commit es del 23 de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base Qwen3.8-27B; datos de arquitectura detallados no disponibles) |
| Parametros totales | 27.000 millones (según denominación del modelo base Qwen3.8-27B; cifra exacta no disponible) |
| Parametros activos | No aplica / no disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 4 bits (formato MLX, según origen mlx-community/Qwen3.8-27B-4bit); no disponibles otras variantes |
| Idiomas soportados | No disponibles |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (tag del repositorio) |
| Tamano del repositorio | 19,9 GB |
| Modelo base | Qwen/Qwen3.8-27B |
| Componentes incluidos | `Qwen3.8-27B-4bit/` (mlx-community, rev. 10c35caa…) y `Qwen3.8-27B-DFlash2/` (incoai, rev. 015e7956…) |

## Arquitectura y entrenamiento

El repositorio no entrena ni modifica pesos: empaqueta dos directorios procedentes de terceros en revisiones fijadas. El primero, `Qwen3.8-27B-4bit`, es una cuantización a 4 bits del modelo Qwen3.8-27B en formato compatible con MLX, lo que permite cargarlo en memoria unificada de Apple Silicon. El segundo, `Qwen3.8-27B-DFlash2`, es un modelo borrador (draft) para decodificación especulativa: genera propuestas de tokens que el modelo objetivo verifica en paralelo, reduciendo el número de pasos autorregresivos efectivos.

La model card no documenta el número de tokens de entrenamiento, la composición del dataset, ni si hubo fases de RLHF, DPO u otras técnicas de alineación. Tampoco detalla mecanismos internos del transformer base (tipo de atención, normalización, posición) más allá de la mención del uso de decodificación especulativa como técnica de aceleración en inferencia. La única innovación explícita es precisamente ese emparejamiento borrador-objetivo, que en la medición del autor eleva el throughput hasta 345,2 tok/s en escenarios multiusuario sobre un M5 Max.

## Capacidades

- Generación de texto en general, evaluada por el autor con prompts de historia corta y conteo ("count to 100").
- Generación de código, con pruebas específicas de prompts de programación y un conjunto denominado "coding-15".
- Razonamiento, activado explícitamente en las mediciones ("reasoning on"); el modo razonamiento parece ser un conmutador configurable.
- Servidor compatible con la API de chat completions de OpenAI, lo que habilita integración con clientes y frameworks que hablan ese protocolo.
- Atención a múltiples usuarios concurrentes: se reportan cifras para 2, 4 y 8 usuarios simultáneos.
- Decodificación especulativa nativa mediante el modelo borrador emparejado DFlash2.
- Capacidades multilingües: no disponibles (no se declaran idiomas soportados).
- Tool calling, function calling, agentes, visión o audio: no disponibles en la información proporcionada.

## Casos de uso

- Asistencia de programación local en un Mac: el bundle incluye el modelo cuantizado y su borrador, de modo que un desarrollador puede servir un asistente de código con la API de OpenAI en el puerto 8080 y conectarlo a extensiones tipo Continue o Cursor. Los 173,4 tok/s medidos en "coding-15" lo hacen viable para autocompletado interactivo.
- Atención al cliente en local para pequeñas organizaciones: con soporte de la API de chat completions y concurrencia medida de hasta 8 usuarios (345,2 tok/s agregados), se puede atender un volumen moderado de conversaciones sin depender de la nube.
- Generación de documentación técnica y resúmenes de código: los prompts de programación de la batería "Prompt A" (5 prompts, 3 pasadas) alcanzan 200,3 tok/s, suficiente para procesar lotes de ficheros en pipelines de integración continua.
- Servidor de texto de propósito general en configuración multiusuario: la decodificación especulativa reduce la latencia por token, lo que permite compartir un solo M5 Max de 48 GB entre varios usuarios con throughput agregado creciente (237,2 a 345,2 tok/s de 2 a 8 usuarios).
- Prototipado de agentes con razonamiento: el modo de razonamiento activado y la compatibilidad con OpenAI permiten integrar el modelo con frameworks de agentes que realizan llamadas encadenadas, siempre que la longitud de contexto requerida quepa en la ventana del modelo base (no documentada aquí).
- Evaluación y benchmarking de motores de inferencia: el paquete acompaña a la herramienta `nuketorch-serve bench` y `nuketorch-serve report`, que permiten reproducir las cifras del autor o comparar con mlx-lm, llama.cpp y oMLX.
- Despliegue en redes aisladas o con requisitos de soberanía de datos: al ejecutarse localmente sobre Apple Silicon con pesos Apache-2.0, evita enviar prompts sensibles a servicios externos.

## Benchmarks y rendimiento

Mediciones del autor sobre un único M5 Max con 48 GB, razonamiento activado, cada motor con su configuración por defecto (NukeTorch 1.0.5):

| Test (NukeTorch 1.0.5, un M5 Max) | tok/s |
|---|---:|
| Prompt A (5 prompts de código, 3 pasadas) | 200,3 |
| Prompt B (contar hasta 100) | 327,4 |
| Prompt C (historia corta) | 126,3 |
| Prompt D (coding-15) | 173,4 |
| 2 usuarios simultáneos (total) | 237,2 |
| 4 usuarios simultáneos (total) | 321,9 |
| 8 usuarios simultáneos (total) | 345,2 |

No se proporcionan resultados de MMLU, HumanEval, GSM8K ni otros benchmarks académicos. Tampoco se detallan cifras comparativas de mlx-lm, llama.cpp u oMLX dentro de esta ficha: el autor remite a un informe externo (enlace en la sección de enlaces) que incluye RAM y consumo energético.

## Requisitos de hardware

- VRAM/memoria unificada estimada: el repositorio pesa 19,9 GB en disco; las mediciones se hicieron en un M5 Max con 48 GB de memoria unificada. No se publica una cifra mínima de RAM.
- GPU recomendadas según el autor: Apple M5 Max o M4 Max, con macOS 27.2 o superior, como requisito de NukeTorch 1.0.5. No se mencionan GPU NVIDIA ni AMD.
- Compatibilidad con GPU de consumo: los pesos están en formato MLX de 4 bits, por lo que el entorno previsto es Apple Silicon; no se indica compatibilidad con GPU de consumo tipo RTX.
- Opciones de despliegue documentadas: `nuketorch-serve http` (servidor compatible OpenAI en el puerto 8080), con `--model` y `--draft-model`; se menciona además mlx-lm, llama.cpp y oMLX como motores comparados en el informe.
- Variante empresarial: NukeTorch Enterprise soporta paralelismo de pipeline entre varias máquinas, con licencia de evaluación por invitación.
- Latencia y throughput: las cifras de la tabla anterior oscilan entre 126,3 y 327,4 tok/s en un solo usuario y entre 237,2 y 345,2 tok/s en concurrencia; no se ofrecen percentiles de latencia (TTFT, p95).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NukeTorch/Qwen3.8-27B-4bit-DFlash2 (este bundle) | 27 B (base) | No disponible | 4 bits MLX | Apache-2.0 (pesos) | Hugging Face, 0 descargas |
| mlx-community/Qwen3.8-27B-4bit | 27 B | No disponible | 4 bits MLX | Apache-2.0 (según el autor del bundle) | Hugging Face |
| incoai/Qwen3.8-27B-DFlash2 | no disponible (borrador) | No disponible | no disponible | Apache-2.0 (según el autor del bundle) | Hugging Face |
| Qwen/Qwen3.8-27B | 27 B | No disponible | Original sin cuantizar | No disponible en la información | Hugging Face |

No se dispone de datos de rendimiento de los modelos comparables para elaborar una comparativa cuantitativa de benchmarks; la única diferencia verificable es que este bundle fija revisiones concretas de los dos componentes y los empaqueta en un solo repositorio.

## Limitaciones y advertencias

- No hay información sobre sesgos, alucinación, idiomas soportados ni longitud de contexto; cualquier uso en producción debe validar estos extremos de forma independiente.
- La licencia Apache-2.0 se atribuye a los pesos, pero el software NukeTorch que los ejecuta tiene su propia licencia restrictiva: gratuito para uso personal, centros educativos y organizaciones de menos de 10 millones de dólares de ingresos y 250 personas con hasta 250 máquinas; el resto debe evaluar 30 días y contratar licencia comercial. Las entidades gubernamentales e internacionales quedan fuera del uso gratuito.
- Rendimiento medido únicamente en Apple Silicon (M5 Max, 48 GB, macOS 27.2+). No hay datos para NVIDIA, AMD ni para otros chips de Apple.
- Número de descargas y likes nulo en el momento de la consulta, con actualización del 23 de diciembre de 2026: el repositorio es muy reciente y no está adoptado por la comunidad.
- El paquete no modifica los pesos, pero depende de que las revisiones fijadas de mlx-community y incoai sigan disponibles; si los autores retiran esos commits, el bundle queda incompleto.
- Es un modelo de 4 bits, lo que introduce degradación de calidad frente al Qwen3.8-27B completo; no se publican mediciones de esa pérdida.
- La model card no indica si el modo de razonamiento añade coste de tokens o requisitos especiales de plantilla de chat.
- No se dispone de pipeline declarado ni de ejemplos de uso con tool calling o agentes.
- Las cifras de tok/s proceden de una única configuración de hardware y de prompts propietarios del autor ("Prompt A", "coding-15"); extrapolarlas a otras cargas es arriesgado.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/NukeTorch/Qwen3.8-27B-4bit-DFlash2
- Modelo cuantizado de origen: https://huggingface.co/mlx-community/Qwen3.8-27B-4bit
- Modelo borrador de origen: https://huggingface.co/incoai/Qwen3.8-27B-DFlash2
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Instalador de NukeTorch 1.0.5: https://github.com/NukeTorch/nuketorch/releases/download/1.0.5/install.sh
- Repositorio de NukeTorch y licencia: https://github.com/NukeTorch/nuketorch
- Informe de benchmark (cuatro motores, M5): https://nuketorch.ai/reports/qwen38_27b_four_engines_M5.pdf
- Contacto para licencia empresarial: contact@nuketorch.ai

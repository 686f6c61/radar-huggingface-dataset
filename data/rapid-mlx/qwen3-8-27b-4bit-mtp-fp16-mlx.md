# rapid-mlx/Qwen3.8-27B-4bit-MTP-fp16-MLX

## Resumen

Qwen3.8-27B-4bit-MTP-fp16-MLX es una conversión a formato MLX de un modelo de lenguaje de 27.356 millones de parámetros de la familia Qwen3.8, publicada por el usuario rapid-mlx. Se trata de una cuantización de 4 bits del modelo base, con todos los tensores no cuantizados almacenados en FP16 en lugar de BF16, un ajuste pensado específicamente para chips Apple M1 y M2, que no aceleran la multiplicación de matrices en BF16. El paquete incluye además un drafter nativo de Multi-Token Prediction (MTP) para decodificación especulativa.

La relevancia de esta ficha es doble: por un lado, demuestra el patrón de distribución de modelos grandes en ecosistemas Apple Silicon mediante MLX; por otro, ejemplifica las técnicas de decodificación especulativa integradas en el propio checkpoint. El modelo conserva la licencia Apache 2.0 del upstream y está orientado exclusivamente a generación de texto conversacional en inglés y chino.

El repositorio ocupa 16,3 GB y requiere, según la model card, 32 GB de memoria unificada recomendada para alojar tanto los pesos objetivo como los del drafter MTP. No se trata de un modelo entrenado desde cero por rapid-mlx, sino de una conversión de precisión y empaquetado sobre el checkpoint base `rapid-mlx/Qwen3.8-27B-4bit-MTP-MLX`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen3.8), con cabecera nativa de Multi-Token Prediction (MTP) para decodificacion especulativa |
| Parametros totales | 27.356.728.560 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits en los pesos objetivo y en el drafter MTP; tensores no cuantizados en FP16 |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (MLX), con sidecar MTP en `mtp/model.safetensors` |

## Arquitectura y entrenamiento

La arquitectura subyacente es un transformer decoder-only de la familia Qwen3.8, del que no se detallan en la información disponible el número de capas, dimensión oculta ni mecanismos de atención. La innovación técnica destacable de este paquete no está en el entrenamiento sino en el despliegue: incorpora un drafter nativo de Multi-Token Prediction colocado junto al modelo objetivo (colocated sidecar), lo que permite decodificación especulativa sin un modelo borrador separado. El flag `--no-spec-decode` permite desactivarla cuando la carga de trabajo no se beneficia de ella.

Respecto al proceso de conversión, la model card documenta que se convirtieron 1.705 tensores de BF16 a FP16 y se preservaron 506 tensores no BF16 con nombres, formas, dtypes y valores idénticos, incluidos todos los pesos cuantizados empaquetados en U32. Los cuatro ficheros safetensors se releyeron y verificaron, y el sidecar MTP cargó los 31/31 tensores esperados en Rapid-MLX. En una M3 Ultra, dos de tres prompts greedy fijos produjeron salidas byte a byte idénticas al origen BF16; el tercero difirió en una frase semánticamente equivalente, diferencia atribuida al límite numérico normal entre FP16 y BF16. No se dispone de información sobre el dataset de entrenamiento, el número de tokens ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto conversacional en inglés y chino.
- Razonamiento multi-turno dentro de la ventana de contexto del modelo base (longitud no especificada en la información disponible).
- Decodificación especulativa mediante MTP nativo, con salida greedy verificada como byte a byte idéntica a la autoregresiva en la prueba de humo emparejada.
- Modo sin razonamiento explícito mediante el flag `--no-think` en el servidor Rapid-MLX.
- Integración con herramientas de agentes de código: la model card menciona OpenCode, Claude Code y Codex mediante `rapid-mlx agents <name> --setup`.
- Servido mediante API compatible con OpenAI (`/v1/chat/completions`).
- No se documentan capacidades de visión, audio ni tool calling nativo en la información proporcionada.

## Casos de uso

- Asistencia de código en local sobre Mac: el modelo se integra con OpenCode, Claude Code y Codex a través de Rapid-MLX, de modo que un desarrollador con un Mac de 32 GB de memoria unificada puede ejecutar un modelo de 27B en 4 bits sin depender de la nube.
- Prototipado de aplicaciones conversacionales: el servidor expone un endpoint compatible con la API de OpenAI, lo que permite apuntar SDKs existentes a `http://localhost:8000/v1` y validar flujos multi-turno en inglés o chino sin coste de inferencia.
- Evaluación de decodificación especulativa: al incluir el drafter MTP y el flag `--no-spec-decode`, sirve como banco de pruebas para medir la ganancia de latencia de MTP frente a la generación autoregresiva en hardware Apple.
- Desarrollo en equipos M1/M2: al almacenar los tensores no cuantizados en FP16, es la variante adecuada para portátiles y equipos de sobremesa con estos chips, donde el checkpoint BF16 original no aprovecharía la aceleración matricial.
- Generación de texto en chino e inglés para documentación técnica: el soporte bilingüe declarado cubre casos de traducción y redacción asistida en ambos idiomas.
- Inferencia offline con requisitos de privacidad: al ejecutarse íntegramente en local mediante MLX, los datos no salen del equipo, lo que encaja en entornos con restricciones de confidencialidad.
- Automatización de tareas de agente en terminal: la integración con herramientas de agentes permite encadenar pasos de edición y ejecución de comandos sobre el repositorio local.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card únicamente reporta verificaciones de equivalencia numérica: identidad byte a byte en dos de tres prompts greedy frente al origen BF16 en una M3 Ultra, e identidad byte a byte entre la salida con MTP y la autoregresiva en la prueba de humo. Las mediciones de prefill en M1/M2 quedan pendientes según el autor.

## Requisitos de hardware

- Memoria unificada: 32 GB recomendados por el autor para alojar los 16,3 GB de pesos objetivo más los del drafter MTP.
- Chips objetivo: Apple M1 y M2, que no aceleran la multiplicación de matrices en BF16; para M3 y posteriores el autor recomienda el checkpoint BF16 original.
- GPU dedicadas (A100, H100, RTX 4090): no aplica, el formato es MLX y está pensado para Apple Silicon.
- Despliegue: servidor Rapid-MLX (`rapid-mlx serve`), con soporte de los flags `--no-think` y `--no-spec-decode`; también se puede referenciar directamente el ID del repositorio. Existe aplicación de escritorio descargable.
- Latencia y throughput: no disponibles; las mediciones de prefill en M1/M2 están pendientes de la cualificación de hardware emparejada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Notas |
|---|---|---|---|---|---|
| rapid-mlx/Qwen3.8-27B-4bit-MTP-fp16-MLX | 27,36 B | no disponible | 4 bits + FP16 | apache-2.0 | Variante FP16 para M1/M2 con drafter MTP |
| rapid-mlx/Qwen3.8-27B-4bit-MTP-MLX | 27,36 B (mismo origen) | no disponible | 4 bits + BF16 | apache-2.0 | Checkpoint original, recomendado para M3 y posteriores |
| Otros modelos de ~27B en MLX | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparativos en la informacion proporcionada |

## Limitaciones y advertencias

- El autor no reclama identidad byte a byte universal frente al origen BF16: una de tres pruebas greedy difirió en una frase, por lo que pueden aparecer divergencias numéricas menores en producción.
- Solo se declaran inglés y chino; el rendimiento en castellano no está documentado y no debería asumirse.
- No se especifica la longitud de contexto, lo que impide planificar cargas con ventanas largas sin verificación empírica previa.
- El modelo está orientado a chips M1/M2; usarlo en M3 o posteriores con este checkpoint FP16 puede ser subóptimo frente a la variante BF16.
- Al ser una cuantización de 4 bits, cabe esperar degradación de calidad respecto al modelo de precisión completa, aunque no se cuantifica en la información disponible.
- Riesgo de alucinación inherente a los modelos generativos; no se documentan evaluaciones de fidelidad factual.
- No se documentan sesgos conocidos ni evaluaciones de seguridad en la model card.
- La licencia Apache 2.0 permite uso comercial, pero el autor indica que las licencias y limitaciones del modelo upstream siguen aplicándose.
- No se documenta soporte de tool calling nativo; la integración con agentes depende de la capa de Rapid-MLX.
- El repositorio tiene un volumen de descargas bajo (113) y ningún like, por lo que la validación comunitaria es escasa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/rapid-mlx/Qwen3.8-27B-4bit-MTP-fp16-MLX
- Modelo base: https://huggingface.co/rapid-mlx/Qwen3.8-27B-4bit-MTP-MLX
- Instalación de Rapid-MLX: https://rapidmlx.com/install.sh
- Configuración de agentes: https://rapidmlx.com/docs/agents
- Descarga de la aplicación de escritorio: https://rapidmlx.com/download

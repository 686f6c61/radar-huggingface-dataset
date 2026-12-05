# Outlier-Ai/Qwen3-8B-MLX-4bit

## Resumen

Qwen3-8B-MLX-4bit es una conversión cuantizada a 4 bits del modelo Qwen/Qwen3-8B, publicada por Outlier-Ai para su ejecución local sobre Apple Silicon mediante el framework MLX. No se trata de un modelo entrenado desde cero, sino de un artefacto de distribución: el autor original es el equipo Qwen (Alibaba), y Outlier-Ai se limita a aplicar cuantización de 4 bits sobre los pesos en safetensors para que el modelo quepa y funcione con rendimiento razonable en Macs con memoria unificada.

El modelo base Qwen3-8B es un transformer denso de 8.190.735.360 parámetros (aproximadamente 8,2 mil millones), con capacidad de razonamiento explícito mediante etiquetas think, soporte de tool calling y una ventana de contexto que en la familia Qwen3 alcanza los 32.768 tokens nativos, extensibles hasta 131.072 mediante configuración. Esta conversión conserva las capacidades del original pero reduce el peso del repositorio a 4,6 GB, lo que permite ejecutarlo en equipos con 8-16 GB de memoria unificada.

La relevancia de esta ficha radica en que ejemplifica el ecosistema de distribuciones locales para macOS: inferencia privada, sin cloud ni claves de API, sobre hardware de consumo. Es una opción práctica para desarrolladores que necesitan un modelo de 8B con razonamiento y function calling ejecutándose íntegramente en un MacBook o Mac mini.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Qwen3), con modo de razonamiento explicito |
| Parametros totales | 8.190.735.360 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 32.768 tokens nativos en Qwen3-8B; extensible a 131.072 mediante configuracion (no verificado en esta conversion) |
| Tipos de cuantizacion | 4-bit (MLX); el modelo base admite otras cuantizaciones no incluidas en este repo |
| Idiomas soportados | en, zh, fr, es, pt, de, it, ru, ja, ko, ar, vi, th, nl, pl |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), repositorio de 4,6 GB |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen3-8B, un transformer denso con atención estándar y mecanismos de razonamiento por pasos (modo thinking) que el usuario puede activar o desactivar mediante plantilla de chat. La familia Qwen3 introduce un control explícito del presupuesto de razonamiento y soporte nativo de tool calling en el formato de conversación. No se dispone en la información proporcionada de detalles sobre el número de tokens de entrenamiento, la composición del dataset ni las etapas de RLHF/DPO del modelo original; esos datos deben consultarse en la model card de Qwen/Qwen3-8B.

Esta conversión concreta no introduce cambios arquitectónicos: aplica cuantización de 4 bits sobre los pesos originales en formato MLX. La innovación relevante es de despliegue, no de modelado: empaquetar un modelo de 8B en 4,6 GB permite inferencia en memoria unificada de Apple Silicon con aceleración Metal, sin necesidad de GPU dedicada. No se documentan en la información disponible técnicas como decodificación especulativa o atención lineal en esta conversión.

## Capacidades

- Generación de texto conversacional multi-turno en 15 idiomas, incluido el castellano.
- Razonamiento explícito mediante etiquetas think, activable o desactivable en la plantilla de chat.
- Soporte de tool calling / function calling, según los tags del repositorio y las capacidades del modelo base.
- Razonamiento multi-paso y uso en flujos de agente, heredado de Qwen3-8B.
- Generación y asistencia de código (el modelo base Qwen3 tiene competencia en programación, aunque para código puro existe la variante Qwen3-Coder).
- Capacidades matemáticas y de conocimiento general propias de un modelo de 8B.
- Ejecución totalmente local y offline en macOS, sin cloud ni claves de API.
- No incluye visión ni audio: es un modelo de texto.

## Casos de uso

- Asistente de desarrollo local en MacBook: ejecutar el modelo con mlx-lm para autocompletar, explicar y refactorizar código sin enviar el código a servicios externos, aprovechando la privacidad de la inferencia on-device.
- Atención al cliente con datos sensibles: desplegar el modelo en un Mac mini como backend de chat para conversaciones multi-turno donde la información no puede salir de la red local, gracias a los 32.768 tokens de contexto.
- Automatización de agentes con tool calling: integrar el modelo en un pipeline que invoque funciones locales (lectura de ficheros, consultas a bases de datos internas) usando el soporte de function calling del formato Qwen3.
- Procesamiento de documentos privados: resumir contratos, informes o correos en castellano dentro de la propia máquina, con cuantización 4-bit que mantiene el modelo por debajo de los 5 GB en disco.
- Prototipado rápido de aplicaciones LLM: usar la app Outlier o mlx-lm para validar prompts y flujos de razonamiento antes de migrar a un despliegue en servidor con el modelo completo.
- Investigación y evaluación de cuantizaciones: comparar la calidad de la versión 4-bit MLX frente al modelo original en tareas de razonamiento y matemáticas, midiendo la degradación introducida por la cuantización.
- Educación y demos offline: ejecutar demostraciones de IA generativa en entornos sin conectividad (aulas, conferencias, entornos air-gapped) sobre hardware Apple estándar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card de esta conversión no incluye métricas de MMLU, HumanEval, GSM8K ni comparativas con el modelo original; solo menciona que los números citados en su texto provienen de experimentos internos y no de pruebas de release, sin aportar cifras.

## Requisitos de hardware

- VRAM/memoria unificada estimada: el repositorio ocupa 4,6 GB en disco; la inferencia 4-bit requiere aproximadamente 5-6 GB de memoria unificada, con margen para el contexto KV.
- Hardware objetivo: Apple Silicon (M1, M2, M3, M4) según los tags del repositorio; MacBook Air, MacBook Pro, Mac mini y Mac Studio.
- Cabe en GPU de consumo Apple con 8 GB o más de memoria unificada; se recomienda 16 GB para contextos largos y uso concurrente.
- No está pensado para GPU NVIDIA: el formato MLX no es compatible con CUDA. Para A100/H100/RTX se usaría el modelo original en safetensors con vLLM o TGI.
- Opciones de despliegue: mlx-lm (CLI y API Python), la app Outlier para macOS, y cualquier runtime compatible con MLX.
- Latencia y throughput: no disponibles en la información proporcionada; dependerán del chip concreto (M1 vs M4 Pro/Max) y de la longitud de contexto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen3-8B-MLX-4bit (este) | 8,19 B | 32.768 (extensible) | MLX safetensors 4-bit | Apache 2.0 | Optimizado para Apple Silicon, 4,6 GB |
| Qwen/Qwen3-8B (original) | 8,19 B | 32.768 (extensible) | safetensors BF16 | Apache 2.0 | Referencia de calidad; requiere ~16 GB |
| Outlier-Ai/Qwen3-14B-MLX-4bit | ~14 B | 32.768 (extensible) | MLX safetensors 4-bit | Apache 2.0 | Misma familia, más capacidad, más memoria |
| Llama 3.1 8B Instruct | 8,03 B | 131.072 | safetensors, GGUF | Llama 3.1 Community | Alternativa de tamaño similar; licencia más restrictiva |

La comparación de rendimiento frente a estas alternativas no está disponible en la información proporcionada.

## Limitaciones y advertencias

- La cuantización a 4 bits introduce degradación de calidad respecto al modelo BF16 original, especialmente en tareas de matemáticas y razonamiento de varios pasos; no se han publicado mediciones de esa pérdida.
- Riesgo de alucinación inherente a los modelos de 8B: menor fiabilidad que modelos de 30B o superiores en conocimiento factual y citas.
- El modo de razonamiento con etiquetas think incrementa el consumo de tokens y la latencia; conviene desactivarlo en tareas simples.
- La conversión está limitada a macOS con Apple Silicon; no es portable a CUDA ni a otros aceleradores sin reconvertir.
- Aunque la licencia Apache 2.0 permite uso comercial, conviene verificar la model card del modelo base Qwen3-8B para condiciones adicionales y atribuciones.
- El autor de la conversión advierte que este modelo no se distribuye dentro de su app y que las cifras de su model card provienen de experimentos internos, no de pruebas de release.
- La información sobre el contexto extendido a 131.072 tokens corresponde a la familia Qwen3 y no está verificada para esta conversión concreta.

## Enlaces

- Hugging Face: https://huggingface.co/Outlier-Ai/Qwen3-8B-MLX-4bit
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
- App Outlier: https://outlier.host/
- Otras conversiones del autor: https://huggingface.co/Outlier-Ai/Qwen3-14B-MLX-4bit, https://huggingface.co/Outlier-Ai/Qwen3-32B-MLX-4bit, https://huggingface.co/Outlier-Ai/Qwen3-Coder-30B-A3B-Instruct-MLX-4bit
- Documentación de mlx-lm: https://github.com/ml-explore/mlx-lm

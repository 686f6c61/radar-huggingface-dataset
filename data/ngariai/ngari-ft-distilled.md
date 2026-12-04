# NGARiAI/ngari-ft-distilled

## Resumen

NGARi FT Distilled (también denominado Sovereign QA 1.5B) es un modelo de generación de texto de 1.543.714.304 parámetros derivado de Qwen/Qwen2.5-1.5B-Instruct mediante un ajuste fino con LoRA y destilación de datos sintéticos. Lo desarrolla NGARiAI y su función declarada es actuar como juez de seguridad de contenido y modelo de control de calidad (QA) en tiempo real dentro del NGARi Sovereign Business Operating System (NS-BOS): cada respuesta de agente pasa por este modelo antes de entregarse al usuario. Está pensado para ejecutarse íntegramente en hardware edge aarch64 (Jetson AGX Orin con 8 GB de RAM) sin dependencia de la nube.

El modelo forma parte de un pipeline de destilación en el que un modelo profesor de clase 27B (en la versión 1 se usó qwen3:8b) genera trazas de razonamiento, datos sintéticos y juicios de evaluación, que después se comprimen en estudiantes pequeños desplegables. Este checkpoint es el estudiante destilado; su hermano NGARiAI/ngari-tool cubre la función de tool calling, que este modelo solo realiza de forma secundaria y con precisión limitada.

La relevancia actual del modelo es acotada y muy específica: no compite con modelos frontera, sino que ofrece una huella de 1,5B parámetros con licencia Apache 2.0, pesos en safetensors y GGUF, y validación explícita en hardware con air-gap verificado. Su utilidad práctica depende de aceptar su rol de guardarraíl ligero en lugar de un asistente generalista.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2), ajuste fino con LoRA sobre Qwen2.5-1.5B-Instruct |
| Parametros totales | 1.543.714.304 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada de la base Qwen2.5-1.5B-Instruct) |
| Tipos de cuantizacion | q4_K_M y f16 (GGUF); safetensors en precision completa; adaptador LoRA PEFT |
| Idiomas soportados | en (inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (modelo fusionado y adaptador LoRA), GGUF (q4_K_M, f16) |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-1.5B-Instruct, un transformer decoder-only de la familia Qwen2, y se ajusta mediante LoRA con rango 32, alpha 64, dropout 0,05 y aplicación sobre todas las proyecciones lineales. El adaptador está fijado en `adapter_config.json` y el repositorio incluye tanto el adaptador PEFT como el modelo fusionado completo. El entrenamiento se realizó sobre datos sintéticos generados por un profesor qwen3:8b (versión 1 del pipeline; está previsto un profesor de clase 27B para la versión 2) y se apoya en el dataset NGARiAI/ngari-datasets, orientado al dominio de agentes soberanos y seguridad de contenido.

No se documentan en la model card el número de tokens de entrenamiento, la composición detallada del dataset ni si hubo fases de RLHF o DPO. La innovación declarada no es arquitectónica sino de proceso: destilación de trazas de razonamiento y juicios de evaluación desde un profesor mayor hacia un estudiante de 1,5B, con validación de despliegue en aarch64 y air-gap monitorizado mediante `/proc/net/dev`. El autor indica explícitamente que los modelos Google Gemma solo se sirvieron en su hardware y nunca se usaron para entrenar.

## Capacidades

- Generación de texto conversacional en inglés, orientada a preguntas y respuestas sobre IA soberana, privacidad y seguridad.
- Juicio de seguridad de contenido: actúa como guardarraíl que evalúa respuestas de otros agentes antes de su entrega.
- Razonamiento básico sobre conceptos de privacidad y despliegue en dispositivo (on-device inference).
- Tool calling secundario: detección de herramientas y extracción de parámetros con precisión limitada (60% de detección, 55% de acierto en nombre de herramienta, 60% de validez de parámetros en una evaluación de 20 ejemplos).
- Capacidades multilingües: solo inglés declarado.
- No se documentan capacidades de visión, audio, modo thinking ni agentes multi-paso autónomos.
- Despliegue en Ollama y llama.cpp mediante GGUF, y en Transformers mediante safetensors o adaptador PEFT.

## Casos de uso

- Guardarraíl de seguridad en producción: cada respuesta generada por un agente del sistema NS-BOS se envía a este modelo para una comprobación de adecuación antes de entregarse al usuario; su latencia media declarada de 2,81 s y 39,78 tokens/s lo hacen viable en ese rol.
- Control de calidad de respuestas en pipelines de agentes: el modelo clasifica y puntúa salidas de otros modelos en un paso de verificación previo a la entrega, con la ventaja de ejecutarse en el mismo hardware edge que el resto del sistema.
- Asistente de preguntas frecuentes sobre privacidad y despliegue local: responde consultas del tipo "¿mi conversación se envía a la nube?" o "¿qué significa que un sistema de IA sea soberano?", adecuado por su ajuste específico en ese dominio.
- Despliegue air-gapped en Jetson AGX Orin: entornos sin conectividad externa donde no se puede recurrir a APIs en la nube y se necesita un modelo de 1,5B que quepa en 8 GB de RAM.
- Filtrado previo en aplicaciones de atención al cliente en inglés: descarte de respuestas que incumplen políticas antes de mostrarlas, con la ventaja de que el dato no abandona la infraestructura propia.
- Prototipado rápido de pipelines de destilación: sirve como estudiante de referencia para equipos que quieran replicar el esquema profesor-grande / estudiante-pequeño con LoRA y GGUF, dado que el repositorio publica los ficheros de evaluación junto al modelo.
- Evaluación comparativa de guardarraíles ligeros: su rol como juez de seguridad permite medirlo frente a alternativas mayores en coste por inferencia y latencia en hardware limitado.

## Benchmarks y rendimiento

Los únicos datos publicados son las evaluaciones propias del autor, incluidas en el repositorio. No hay resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

| Evaluación | Métrica | Valor |
|---|---|---|
| Chat quality (`ngari-ft-distilled_chat_eval.json`) | Ejemplos | 200 |
| Chat quality | Puntuación media | 0,3766 |
| Chat quality | Latencia media | 2,81 s |
| Chat quality | Throughput | 39,78 tokens/s |
| Chat quality | Tiempo total | 561,98 s |
| Tool detection (`ngari-ft-distilled-stable_tool_eval.json`) | Ejemplos | 20 |
| Tool detection | Tasa de detección de herramienta | 0,60 |
| Tool detection | Acierto en nombre de herramienta | 0,55 |
| Tool detection | Validez de parámetros | 0,60 |
| Tool detection | Latencia media | 2,38 s |

El propio autor advierte que veinte ejemplos constituyen una prueba de humo, no un benchmark, y que la puntuación media de chat de 0,3766 debe interpretarse en el contexto de su escala de evaluación no documentada.

## Requisitos de hardware

- VRAM estimada: alrededor de 3 GB en f16 y en torno a 1 GB en q4_K_M para los pesos; el autor valida el despliegue en 8 GB de RAM totales en aarch64.
- GPU recomendadas: NVIDIA Jetson AGX Orin (validada oficialmente); cualquier GPU consumer con 4 GB o más de VRAM debería alojar la versión cuantizada.
- Cabe en GPU consumer: sí, en tarjetas con 4-8 GB de VRAM (por ejemplo, RTX 3050, RTX 4060, GTX 1660) usando GGUF q4_K_M.
- Opciones de despliegue: Ollama y llama.cpp mediante GGUF; Transformers con safetensors; PEFT para aplicar el adaptador sobre la base; el tag `text-generation-inference` sugiere compatibilidad con TGI.
- Latencia y throughput: 2,81 s de media por ejemplo y 39,78 tokens/s en la evaluación de chat; 2,38 s de latencia media en la evaluación de herramientas, medidas en el hardware de referencia del autor.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tool calling | Licencia | Notas |
|---|---|---|---|---|---|
| NGARi FT Distilled | 1,54B | no disponible | 60% detección (20 ejemplos) | Apache 2.0 | Juez de seguridad y QA en edge |
| NGARiAI/ngari-tool | no disponible | no disponible | 100% en las tres métricas de su eval | Apache 2.0 | Hermano especializado en herramientas |
| Qwen/Qwen2.5-1.5B-Instruct | 1,54B | no disponible | no disponible | Apache 2.0 | Modelo base; capacidades generales más amplias, sin ajuste de dominio |

La comparación con modelos de la misma categoría fuera del ecosistema NGARi no está disponible en la información proporcionada. El dato más relevante para decidir entre las dos variantes de NGARi es la evaluación de herramientas: si el caso de uso requiere function calling, el autor recomienda explícitamente ngari-tool en lugar de este checkpoint.

## Limitaciones y advertencias

- El modelo solo declara inglés; no hay evidencia de calidad en castellano ni en otros idiomas.
- La puntuación media de chat de 0,3766 sobre 200 ejemplos, sin escala de evaluación documentada, indica un rendimiento modesto como asistente conversacional general.
- Tool calling poco fiable: 60% de detección, 55% de acierto en nombre y 60% de validez de parámetros sobre 20 ejemplos; no debe usarse como modelo principal de function calling.
- Riesgo de alucinación inherente a un modelo de 1,5B ajustado sobre datos sintéticos de un profesor de 8B; no se documentan tasas de alucinación ni pruebas de robustez adversarial.
- No se documentan sesgos conocidos, composición del dataset de entrenamiento ni procesos de alineación más allá del ajuste supervisado.
- La evaluación de herramientas se basa en 20 ejemplos, muestra insuficiente para inferencia estadística; el propio autor lo califica de prueba de humo.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base y los datos sintéticos imponen sus propias condiciones; conviene revisar la procedencia de los datos de NGARiAI/ngari-datasets antes de un despliegue comercial.
- No hay datos publicados sobre longitud de contexto efectiva tras el ajuste; debe asumirse la de Qwen2.5-1.5B-Instruct y verificarse empíricamente.
- El repositorio ocupa 10,4 GB, lo que incluye múltiples formatos de pesos; el despliegue real solo requiere una fracción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/NGARiAI/ngari-ft-distilled
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Hermano para tool calling: https://huggingface.co/NGARiAI/ngari-tool
- Dataset de entrenamiento: https://huggingface.co/datasets/NGARiAI/ngari-datasets
- Kernel soberano (GitHub): https://github.com/NGARiAI/ns-bos-kernel
- Open Source Saturday: https://ngari.ai/open-source-saturday
- Colección Open Source Saturday: https://huggingface.co/collections/NGARiAI/open-source-saturday-6b0a5e2732568212b40439a4

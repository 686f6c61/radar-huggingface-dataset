# phgrouptechs/hotel-agent-demo

## Resumen

Hotel agent demo es un adaptador LoRA entrenado sobre el modelo base Qwen/Qwen3-8B por el usuario phgrouptechs. Se presenta explícitamente como una demostración de pipeline privado y un entorno de pruebas (sandbox), no como un asistente de reservas validado ni como el agente de hotel de producción. El adaptador está pensado para experimentar con conversaciones de atención a un agente hotelero y con la propuesta de llamadas a herramientas, siempre dentro de un entorno controlado.

El artefacto es únicamente el adaptador LoRA (formato safetensors, librería PEFT); el modelo base Qwen3-8B debe cargarse por separado. El entrenamiento se realizó exclusivamente sobre datos sintéticos: 133 conversaciones para el split de entrenamiento y 14 para el de evaluación, cifras que, según el propio autor, no permiten establecer precisión en el mundo real.

Su relevancia es limitada y de carácter didáctico: sirve como ejemplo de cómo estructurar un adaptador conversacional con soporte de tool calling sobre una base de 8B, pero no debe confundirse con un modelo listo para producción. La licencia es Apache 2.0 y los idiomas declarados son vietnamita e inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre transformer decoder (Qwen3-8B) |
| Parametros totales | No disponible (el adaptador LoRA; el base es de 8B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada del base Qwen3-8B) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Vietnamita (vi) e ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA (PEFT) acoplado al modelo base Qwen/Qwen3-8B, un transformer decoder de 8.000 millones de parámetros. El adaptador no modifica la arquitectura del base: añade matrices de bajo rango entrenadas para la tarea conversacional de agente hotelero. El repositorio ocupa 0,1 GB, coherente con un adaptador y no con un modelo completo.

El entrenamiento se realizó exclusivamente sobre conversaciones sintéticas: 133 en el split de entrenamiento y 14 en el de evaluación. La model card indica que la configuración de entrenamiento queda registrada en `training_manifest.json` y que no se incluyen conversaciones reales de clientes. No se especifican el número de tokens de entrenamiento, la composición del dataset más allá de su carácter sintético, ni si hubo RLHF o DPO. Los recuentos y la pérdida de entrenamiento no permiten inferir precisión en producción, tal como advierte el autor.

## Capacidades

- Generación de texto conversacional orientada a atención de un agente hotelero.
- Propuesta de llamadas a herramientas (tool calling): el modelo puede sugerir invocaciones, pero la aplicación debe autenticar al hotel y al cliente, validar parámetros, ejecutar las herramientas y devolver resultados antes de que el modelo responda.
- Conversaciones multi-turno dentro del dominio sintético de entrenamiento.
- Idiomas: vietnamita e inglés.
- No procesa imágenes ni audio directamente: según la model card, las entradas son texto o texto producido por componentes OCR/STT revisados por separado, y no sintetiza voz.
- No dispone de acceso directo a reservas, pagos ni mensajería.

## Casos de uso

- Pruebas de integración de pipelines de agentes: el adaptador sirve para validar el flujo de propuesta de tool calls, validación de parámetros y ejecución de herramientas en un entorno de sandbox antes de conectar un modelo de producción.
- Evaluación de estrategias de tool calling: permite experimentar con el formato de llamadas a herramientas y con la lógica de autenticación y validación en la capa de aplicación, dado que el modelo solo propone y no ejecuta.
- Desarrollo de prototipos de atención al cliente hotelera en vietnamita e inglés: útil para maquetar conversaciones multi-turno con datos sintéticos antes de disponer de datos reales anonimizados.
- Docencia y demostraciones técnicas: ejemplo reproducible de cómo entrenar y cargar un adaptador LoRA sobre Qwen3-8B con PEFT.
- Pruebas de robustez conversacional: el split de evaluación de 14 conversaciones sintéticas puede emplearse como conjunto mínimo de regresión del pipeline, no como medida de calidad real.
- Integración con componentes OCR/STT: el adaptador consume texto ya transcrito o extraído, de modo que sirve para probar la interfaz entre esos componentes y el agente conversacional.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo menciona la pérdida de entrenamiento y los recuentos de los splits sintéticos, y advierte explícitamente que esos datos no establecen precisión en el mundo real.

## Requisitos de hardware

- El adaptador LoRA es ligero (repositorio de 0,1 GB), pero requiere cargar el modelo base Qwen3-8B para la inferencia.
- VRAM estimada para el base en precisión completa (FP16/BF16): en torno a 16 GB solo para pesos, más memoria para KV cache y overhead; el adaptador añade un consumo marginal.
- En cuantización de 8 bits o 4 bits, el base puede caber en GPUs de consumo con 12-24 GB, como una RTX 4090, aunque no se dispone de cifras oficiales para este adaptador.
- GPUs recomendadas para producción o pruebas intensivas: A100 o H100; para experimentación, RTX 4090 o equivalentes con suficiente VRAM.
- Opciones de despliegue: PEFT con Transformers, vLLM o TGI para servir el base con el adaptador, y llama.cpp/Ollama si se convierte el modelo fusionado a GGUF (no se proporcionan artefactos GGUF en el repositorio).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se han proporcionado datos de rendimiento ni alternativas comparables en la información disponible; además, se trata de un adaptador de demostración y no de un modelo completo, por lo que la comparación directa con modelos de la misma categoría carece de base objetiva.

## Limitaciones y advertencias

- Entrenado exclusivamente con datos sintéticos (133 conversaciones de entrenamiento, 14 de evaluación); no hay evidencia de precisión en el mundo real.
- Es una demostración de pipeline privado, no el agente hotelero de producción ni un asistente de reservas validado.
- Las disponibilidades, precios, reservas, verificaciones de identidad, pagos y mensajes generados no deben tratarse como reales; requieren revisión humana y pruebas de integración antes de cualquier uso con clientes.
- El modelo solo propone llamadas a herramientas; la aplicación debe autenticar, validar parámetros, ejecutar y devolver resultados. No tiene acceso directo a reservas, pagos ni mensajería.
- No procesa imágenes ni audio directamente y no sintetiza voz.
- Idiomas limitados a vietnamita e inglés; no se declara soporte de castellano.
- Riesgo de alucinación alto en dominios transaccionales (disponibilidad, precios, identidad), dado el entrenamiento sintético y la ausencia de validación.
- Licencia Apache 2.0: permite uso comercial del artefacto, pero el modelo base Qwen3-8B tiene sus propias condiciones que deben revisarse por separado.
- No se especifican sesgos conocidos ni datos demográficos del entrenamiento; al ser sintético, los sesgos del generador de datos podrían propagarse.

## Enlaces

- Hugging Face: https://huggingface.co/phgrouptechs/hotel-agent-demo
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B

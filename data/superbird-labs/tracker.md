# superbird-labs/tracker

## Resumen

Tracker es un adaptador LoRA de 0.8B parámetros desarrollado por superbird-labs sobre el modelo base Qwen/Qwen3.5-0.8B, especializado en extracción estructurada de datos: lee un documento y devuelve exactamente el objeto JSON que describe un esquema JSON proporcionado por el usuario. El modelo cubre 30 tipos de documento, 16 idiomas y entre 6 y 13 campos de nivel superior por esquema.

Su relevancia radica en que demuestra que un modelo pequeño entrenado con RL (GRPO) puede superar sustancialmente a su base en una tarea concreta: pasa de un 67,6% a un 87,8% de campos correctos en el conjunto de test de 500 documentos, con solo 60 pasos de entrenamiento en una única GPU L40S durante 27 minutos. Está pensado para ejecutarse en portátil, de modo que documentos sensibles (contratos, cartas médicas) no abandonan la máquina.

La licencia Apache-2.0, la publicación de la receta completa de entrenamiento y del prompt exacto lo convierten en una referencia reproducible para ajustar modelos pequeños a tareas de extracción con esquemas personalizados.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Híbrida Qwen3.5: 24 capas en ritmo 3:1 (18 gated DeltaNet + 6 full attention), ancho 1024 |
| Parámetros totales | 0,8B (modelo base Qwen3.5-0.8B) + adaptador LoRA r16 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | ~2.000 tokens (longitud de entrenamiento; 14 documentos del test no caben) |
| Tipos de cuantización | no disponible (pesos publicados como adaptador PEFT en safetensors; el base admite las cuantizaciones habituales de Qwen3.5-0.8B) |
| Idiomas soportados | Inglés y multilingüe (entrenado sobre 16 idiomas) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA; requiere cargar el base Qwen/Qwen3.5-0.8B) |

## Arquitectura y entrenamiento

Tracker es un adaptador LoRA de rango 16 montado sobre Qwen/Qwen3.5-0.8B, un transformer híbrido de 24 capas que alterna 18 capas gated DeltaNet (memoria recurrente rápida) con 6 capas de atención completa, con un ancho de 1024. El ajuste se realizó con GRPO (Group Relative Policy Optimization), 60 pasos en una sola GPU L40S (27 minutos), usando 16 documentos por paso con 8 rollouts cada uno, respuestas de hasta 512 tokens y modo de razonamiento desactivado.

El conjunto de entrenamiento es LiquidAI/structured-extraction (Apache-2.0), con 5.888 documentos de entrenamiento. La recompensa es la proporción de campos de nivel superior que coinciden tras normalizar fechas (yyyy-mm-dd), horas (hh:mm) y cantidades como números; un JSON mal formado puntúa 0. La innovación principal es el propio proceso: el modelo base tendía a devolver el esquema relleno de valores en lugar del objeto plano, y la mayor parte de la mejora proviene de aprender a entregar el objeto correcto con los valores extraídos.

## Capacidades

- Extracción de datos estructurados: convierte un documento en un objeto JSON conforme al esquema JSON proporcionado.
- Cobertura de 30 tipos de documento con 6 a 13 campos de nivel superior por esquema.
- Multilingüe: entrenado y evaluado sobre 16 idiomas (se muestran ejemplos en japonés, alemán y coreano).
- Normalización de campos: fechas a yyyy-mm-dd, horas a hh:mm y cantidades como números.
- Ejecución en dispositivo (on-device) en portátil.
- Generación de texto condicionada por prompt de sistema exacto (el prompt de entrenamiento debe reproducirse literalmente).
- No dispone de tool calling, capacidades de agente, visión, audio ni modo de razonamiento (thinking desactivado durante el entrenamiento).

## Casos de uso

- Bandeja de entrada a CRM: extrae firmas de correo, escaneos de tarjetas de visita y correos de contacto a registros limpios de contacto; el modelo devuelve solo los campos del esquema, sin arrastrar el esquema en la respuesta.
- Recibos y facturas a filas de tabla: normaliza fechas, totales y monedas según el esquema definido, lo que permite volcar directamente a una base de datos o hoja de cálculo.
- Documentos privados en local: al ejecutarse en un portátil, contratos y cartas de pacientes no salen de la máquina, cumpliendo requisitos de privacidad sin depender de la nube.
- Tickets de soporte a partir de registros de chat: convierte conversaciones multilingües (por ejemplo, un chat en japonés sobre un sofá roto) en un ticket JSON con categoría e fecha de inicio correctas.
- Digitalización de avisos escolares o administrativos: extrae horas y fechas concretas (por ejemplo, la hora de inicio de un aviso coreano) sin añadir campos no solicitados.
- Clasificación de documentos con esquema propio: al ser la receta y el prompt públicos, se puede reentrenar o adaptar a un esquema y tipo documental específicos de la empresa.
- Procesamiento por lotes en pipelines internos: con 0,8B de parámetros y contexto de ~2.000 tokens, es viable procesar lotes de documentos cortos en hardware modesto.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados de forma independiente):

| Modelo / checkpoint | Campos correctos (500 documentos held-out) |
|---|---|
| Base Qwen3.5-0.8B | 67,6% |
| Paso 20 | 84,5% |
| Paso 40 | 86,4% |
| Paso 60 (Tracker) | 87,8% |

| Comprobación externa | Campos correctos (primeros 48 documentos del test) |
|---|---|
| Base | 77,6% |
| Tracker (transformers + peft) | 91,6% (2 de 48 empeoraron) |

Decodificación greedy, mismo prompt y presupuesto que en entrenamiento, una sola ejecución. Conjunto: LiquidAI/structured-extraction test (500 documentos). 14 documentos del test no caben en 2.000 tokens y cuentan como incorrectos antes y después del entrenamiento.

## Requisitos de hardware

- VRAM estimada: el modelo base de 0,8B en bfloat16 ocupa aproximadamente 1,6 GB de pesos; con el adaptador LoRA y overhead de inferencia, cabe holgadamente en menos de 4 GB de VRAM.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) o incluso CPU para uso en portátil; el entrenamiento se hizo en una L40S.
- Cabe en GPU consumer: sí, en prácticamente cualquier GPU con 4 GB o más de VRAM, y también en CPU.
- Opciones de despliegue: transformers + peft (método documentado); conversión a GGUF para llama.cpp u Ollama es posible al estar basado en Qwen3.5-0.8B, aunque no está documentada en la model card.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento en extracción | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Tracker (superbird-labs) | 0,8B + LoRA r16 | ~2.000 tokens | 87,8% campos correctos (500 docs) | Apache-2.0 | Hugging Face (adaptador PEFT) |
| Qwen3.5-0.8B (base) | 0,8B | no disponible | 67,6% campos correctos (500 docs) | Apache-2.0 | Hugging Face |
| Sheriff (superbird-labs) | 0,8B | no disponible | 78,1% en clasificación de políticas (tarea distinta) | Apache-2.0 | Hugging Face |
| cetusian/spinnex-0.8b | 0,8B | no disponible | misma publicación que Tracker | Apache-2.0 | Hugging Face |

No se dispone de datos de otros modelos de extracción estructurada de tamaño comparable en la información proporcionada.

## Limitaciones y advertencias

- La evaluación se hizo sobre campos de nivel superior; dentro de listas (asistentes, líneas de factura) un solo error penaliza el campo completo.
- Documentos de hasta ~2.000 tokens, la longitud vista en entrenamiento; 14 documentos del test no caben y se contabilizan como incorrectos.
- Una sola ejecución y una sola semilla: los resultados no incluyen intervalos de confianza.
- El prompt de sistema debe usarse palabra por palabra; los modelos pequeños son sensibles a variaciones.
- El modo de razonamiento debe mantenerse desactivado (enable_thinking=False).
- Riesgo de alucinación en campos no presentes en el documento o en esquemas fuera de los 30 tipos entrenados.
- Sesgos conocidos: no disponibles.
- Restricciones de licencia: Apache-2.0 permite uso comercial, modificación y redistribución, manteniendo los avisos de licencia.
- Es un adaptador PEFT: requiere cargar el modelo base Qwen/Qwen3.5-0.8B, con su propia licencia y dependencias.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/superbird-labs/tracker
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Dataset: https://huggingface.co/datasets/LiquidAI/structured-extraction
- Documentación y receta: https://docs.superbirdlabs.com/models/l-01/
- Ejecución offline: https://docs.superbirdlabs.com/models/l-01/#run-it
- Demo (model-hangar): https://huggingface.co/spaces/cetusian/model-hangar
- Repositorio del motor surogate: https://github.com/invergent-ai/surogate
- Kit de extracción: https://docs.surogate.ai/engine/examples/kits/extract/
- Publicación alternativa: https://huggingface.co/cetusian/spinnex-0.8b
- Modelo Sheriff: https://huggingface.co/superbird-labs/sheriff
- Modelo Drifter: https://huggingface.co/superbird-labs/drifter
- Releases de superbird labs: https://superbirdlabs.com/releases
- Servicios para empresas: https://superbirdlabs.com/business

# OpenFormosa/barbet-sft

## Resumen
barbet-sft es la variante afinada mediante supervisión (SFT) de la familia Barbet, publicada por OpenFormosa el 26 de diciembre de 2026 en Hugging Face. Se trata de un modelo de generación de texto con 1.118.799.096 parámetros (aproximadamente 1,12 mil millones, según los metadatos del Hub) orientado a conversación, agentes y tool calling, con etiquetas explícitas de tool-calling y agent.

El repositorio se distribuye en formato transformers con pesos safetensors, requiere código personalizado (custom_code) para su carga y tiene un tamaño de 2,2 GB, lo que sugiere pesos en precisión bf16/fp16 (dos bytes por parámetro). La model card no está incluida en la información disponible, por lo que muchos detalles de arquitectura y entrenamiento no pueden confirmarse.

Su relevancia inmediata es limitada pero clara: es un modelo pequeño y con licencia Apache 2.0, lo que permite experimentación comercial sin restricciones, pero el acceso está restringido (gated) y el ecosistema publicado es aún incipiente (8 descargas y 0 likes en el momento de la consulta). Los idiomas declarados son chino (zh) e inglés (en); el castellano no figura entre los idiomas soportados.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (variante Barbet de OpenFormosa; detalles concretos no disponibles) |
| Parametros totales | 1.118.799.096 (~1,12B) |
| Parametros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; el tamaño de 2,2 GB sugiere bf16/fp16) |
| Idiomas soportados | chino (zh) e ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería transformers, requiere custom_code) |

## Arquitectura y entrenamiento
Los metadatos del Hub indican una arquitectura del tipo Barbet, propia de OpenFormosa, con pesos safetensors y código personalizado (custom_code) necesario para instanciar el modelo en transformers. El identificador del repositorio (barbet-sft) sugiere que se trata de un ajuste supervisado sobre una base Barbet, pero no se dispone de la model card ni de documentación técnica que confirme la arquitectura exacta, el número de capas, la dimensión de atención o las innovaciones internas.

Tampoco está disponible información sobre el volumen de tokens de entrenamiento, la composición del dataset, ni si se aplicaron fases de RLHF, DPO u otras técnicas de alineación. Las etiquetas del repositorio (tool-calling, agent, conversational) apuntan a un entrenamiento orientado a conversaciones multipl-ronda y llamadas a herramientas, pero no hay cifras públicas que permitan verificarlo.

## Capacidades
- Generación de texto conversacional en chino e inglés.
- Tool calling y function calling, según las etiquetas del repositorio.
- Casos de agente y razonamiento multi-paso, según las etiquetas del repositorio.
- Perspectiva de uso en pipelines de transformers con código personalizado (custom_code).
- Visión, audio, modo de razonamiento explícito y capacidad multimodal: no disponibles.
- Capacidades multilingües más allá de zh/en: no disponibles (el castellano no está declarado).

## Casos de uso
- Asistente conversacional en inglés o chino: el modelo puede gestionar diálogos multi-turno en aplicaciones de atención al cliente o soporte interno, siempre que la ventana de contexto declarada en la configuración (no disponible en la ficha) sea suficiente para el historial.
- Orquestación de herramientas en pipelines internos: con soporte de tool calling, puede integrarse como paso de enrutamiento que decida qué función invocar en flujos automatizados de un backend.
- Agentes multi-paso en entornos controlados: uso como planificador ligero que descompone una tarea en subtareas y llama a herramientas intermedias; su tamaño (~1,12B) permite desplegarlo en una sola GPU consumer.
- Prototipado de asistentes bilingües zh/en: adecuado para equipos que necesiten un modelo Apache 2.0 sin restricciones de uso comercial, en fase de validación o demo.
- Investigación sobre ajuste SFT y comportamiento de tool calling: al ser un modelo pequeño y de licencia permisiva, sirve de base para estudiar cómo se comporta el SFT en modelos de ~1B con etiquetas de agente.
- Despliegue en entornos con hardware limitado: con pesos de aproximadamente 2,2 GB, puede cargarse en GPUs de 8-12 GB de VRAM, lo que lo hace viable para pruebas offline en estaciones de trabajo.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware
- VRAM estimada para inferencia en bf16/fp16: aproximadamente 2,4-3 GB de pesos más el overhead de activaciones y KV cache; se estima un rango operativo de 4-6 GB para contexto moderado (cálculo orientativo a partir del tamaño del repo, no confirmado por el autor).
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM, como RTX 3060 Ti, RTX 4060, RTX 4090, A10G, L4, A100 o H100.
- Caben en GPU consumer: sí, es previsible que funcione en tarjetas de 8 GB o superiores en fp16/bf16; con cuantización a int8 o int4 el margen aumenta, aunque no hay listados GGUF oficiales en la información disponible.
- Opciones de despliegue: transformers con custom_code (vía oficial), y en principio vLLM, TGI o llama.cpp si se generan artefactos compatibles, pero no hay confirmación oficial de soporte para esas herramientas en la información proporcionada.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Acceso |
|---|---|---|---|---|---|
| OpenFormosa/barbet-sft | ~1,12B | no disponible | no disponible | Apache 2.0 | Gated en Hugging Face |
| Escenarios alternativos de ~1B (Llama, Qwen, Gemma) | no disponible en esta búsqueda | no disponible | no disponible | no disponible | no disponible |

No se han encontrado en la información proporcionada modelos comparables documentados con los mismos datos; la comparativa cuantitativa no está disponible.

## Limitaciones y advertencias
- Acceso restringido (gated): descargar el modelo exige aceptar condiciones en Hugging Face, lo que añade fricción a pipelines de CI/CD y despliegues reproducibles.
- Requiere custom_code: la carga en transformers no funciona con configuración estándar; el código personalizado debe auditarse antes de ejecutarlo en entornos de producción.
- Idiomas: solo chino e inglés declarados; el castellano no está soportado, lo que invalida su uso directo en productos en español.
- Sin benchmarks públicos: no hay evidencia cuantitativa de calidad en MMLU, HumanEval, GSM8K ni pruebas de tool calling; cualquier decisión de adopción debe basarse en evaluación propia.
- Riesgo de alucinación propio de modelos pequeños de ~1B, agravado por la falta de documentación de alineación (RLHF/DPO no confirmados).
- Comunidad incipiente: 8 descargas y 0 likes en la fecha de consulta; no hay señales de mantenimiento continuado ni de soporte de la comunidad.
- Sesgos: no hay información publicada sobre sesgos lingüísticos, culturales o de contenido.
- Licencia Apache 2.0 permisiva para uso comercial, pero con las obligaciones habituales de atribución; el acceso gated puede incorporar condiciones adicionales que conviene revisar antes de producción.

## Enlaces
- Hugging Face: https://huggingface.co/OpenFormosa/barbet-sft

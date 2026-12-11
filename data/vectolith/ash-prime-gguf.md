# vectolith/ash-prime-GGUF

## Resumen

ASH PRIME es un ajuste fino (fine-tune) del modelo Qwen3-8B de Alibaba, publicado por el desarrollador independiente vectolith bajo licencia Apache 2.0. Se trata de un LoRA de rango 16 fusionado sobre los pesos del modelo base, entrenado para adoptar una voz de asistente directa y orientada a la evidencia: primero la respuesta, después el razonamiento, una única advertencia relevante para la decisión y ninguna cifra inventada. El modelo responde a preguntas de identidad con el nombre "Ash Prime".

El repositorio aquí descrito contiene exclusivamente builds cuantizados en formato GGUF del modelo fusionado, pensados para su uso con llama.cpp, Ollama y cualquier servidor compatible con la API de OpenAI. Se ofrecen cinco huellas de cuantización (f16, Q8_0, Q6_K, Q5_K_M y Q4_K_M) sobre los mismos pesos, lo que permite elegir el equilibrio entre calidad y consumo de memoria.

Con 8.190.735.360 parámetros totales y una ventana de contexto heredada del modelo base, ASH PRIME es relevante para quienes buscan un asistente conversacional de 8B parámetros desplegable en hardware de consumo, con una plantilla de chat embebida en los metadatos del GGUF y un enfoque explícito en respuestas concisas y verificables. El autor no reclama ninguna puntuación de benchmark para estos archivos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Qwen3-8B) |
| Parametros totales | 8.190.735.360 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | f16, Q8_0, Q6_K, Q5_K_M, Q4_K_M |
| Idiomas soportados | en (ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-8B (release Instruct-2507, commit fijado b968826d9c46dd6066d109eabc6255188de91218) y aplica un adaptador LoRA de rango 16 que posteriormente se fusiona en los pesos base. La arquitectura subyacente es un transformer denso de 8B parámetros; no se trata de un modelo MoE ni híbrido. El autor no detalla en la información disponible el volumen de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO.

La innovación declarada es de comportamiento, no arquitectónica: el adaptador se entrenó para fijar identidad y voz (respuesta primero, razonamiento después, una advertencia que cambie la decisión, sin números inventados). El autor indica explícitamente que el adaptador se entrenó para identidad y voz, y que debe evaluarse por comportamiento más que por perplejidad. La plantilla de chat está incluida en los metadatos del GGUF, de modo que basta con el flag `--jinja` en llama.cpp para aplicarla.

## Capacidades

- Generación de texto conversacional multi-turno orientada a respuestas directas y concisas.
- Razonamiento de tipo "respuesta primero, razonamiento después", según el diseño del adaptador.
- Respuesta consistente a preguntas de identidad con el nombre "Ash Prime".
- Autodeclaración de supuestos cuando se le solicita, para mitigar su tendencia a comprometerse con respuestas ante preguntas mal especificadas.
- Compatibilidad con servidores OpenAI-compatible, lo que habilita integración en pipelines existentes.
- Soporte de plantilla de chat embebida en metadatos GGUF (aplicable con `--jinja`).
- Capacidades heredadas del modelo base Qwen3-8B (código, matemáticas, multilingüismo) no verificadas ni reclamadas por el autor para este ajuste.
- No se documentan en la información disponible capacidades de visión, audio, tool calling ni modo thinking específicas de este ajuste.

## Casos de uso

- Asistente conversacional local en hardware de consumo: con Q4_K_M (5,03 GB) puede ejecutarse en máquinas de 8 GB de RAM mediante Ollama (`ollama run hf.co/vectolith/ash-prime-GGUF:Q4_K_M`), lo que lo hace adecuado para prototipos y uso personal sin GPU dedicada.
- Despliegue en servidor llama.cpp: mediante `llama-server -hf vectolith/ash-prime-GGUF:Q4_K_M --jinja`, se expone un endpoint compatible con la API de OpenAI para integrarlo en aplicaciones existentes que ya consumen ese formato.
- Atención al cliente con tono controlado: su entrenamiento para dar primero la respuesta y una única advertencia relevante encaja en flujos donde se prioriza concisión y ausencia de cifras inventadas, siempre que se le proporcione el contexto necesario.
- Generación de respuestas en entornos con presupuesto de memoria ajustado: las variantes Q5_K_M (5,85 GB) y Q6_K (6,73 GB) permiten subir calidad manteniéndose en el rango de 8-10 GB de RAM.
- Evaluación comparativa de estilos de asistente: al ser un ajuste de voz sobre Qwen3-8B, sirve para estudiar cómo un LoRA de rango 16 modifica el comportamiento conversacional frente al modelo base.
- Conversión y trabajo de cuantización: la variante f16 (16,39 GB) está pensada para tareas de conversión y máquinas con 24 GB o más.
- Integración en pipelines de CI/CD o herramientas internas que requieran un modelo pequeño, autohospedado y con licencia permisiva, sin dependencia de APIs externas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor declara explícitamente que no reclama ninguna puntuación de benchmark para estos archivos y advierte que la cuantización es con pérdida: Q4_K_M y por debajo divergen del f16 en cadenas de razonamiento largas antes que en respuestas fácticas cortas.

## Requisitos de hardware

- RAM estimada para ejecución (carga + contexto), según el autor:
  - Q4_K_M: ~5,6 GB (cabe en máquina de 8 GB).
  - Q5_K_M: ~6,5 GB y Q6_K: ~7,5 GB (recomendado 8-10 GB).
  - Q8_0: ~10 GB (recomendado 12 GB).
  - f16: ~17 GB (para conversión y equipos de 24 GB o más).
- GPU recomendadas: no disponibles de forma específica en la información proporcionada; por tamaño, las variantes Q4_K_M a Q8_0 son aptas para GPUs de consumo con 8-12 GB de VRAM, y f16 para 24 GB o más.
- Cabe en GPU de consumo: sí, al menos las variantes Q4_K_M, Q5_K_M, Q6_K y Q8_0 en tarjetas con VRAM suficiente.
- Opciones de despliegue: llama.cpp (llama-server, llama-cli), Ollama y cualquier servidor OpenAI-compatible.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| ASH PRIME (este) | 8,19B | no disponible | Apache 2.0 | GGUF | Ajuste de voz sobre Qwen3-8B; sin benchmarks reclamados |
| Qwen3-8B (base) | ~8,2B | no disponible en esta ficha | Apache 2.0 | safetensors, GGUF | Modelo base; referencia directa de comparación |
| Alternativas de 7-8B | no disponible | no disponible | no disponible | no disponible | No se dispone de datos verificados en la información proporcionada |

La comparación más directa y fiable es con el propio Qwen3-8B, del que este modelo deriva. Para el resto de alternativas de la misma categoría no se dispone de datos confirmados en la información proporcionada, por lo que no se incluyen cifras que no puedan verificarse.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la información disponible; al heredar el modelo base, arrastra los sesgos de Qwen3-8B.
- Riesgo de alucinación: el adaptador se entrenó para no inventar números, pero no existe garantía formal; el autor advierte que ante preguntas mal especificadas el modelo puede comprometerse con una respuesta en lugar de pedir aclaración.
- Idiomas: la model card declara únicamente inglés (`en`); el soporte multilingüe del base no está verificado para este ajuste.
- Contexto: la longitud de contexto efectiva no se detalla en la información proporcionada.
- Cuantización con pérdida: Q4_K_M y por debajo divergen del f16 en cadenas de razonamiento largas.
- Licencia: Apache 2.0 permite uso comercial, pero al ser obra derivada de Qwen3-8B (Alibaba Group, Apache 2.0) deben conservarse los avisos de copyright correspondientes.
- Producción: el autor recomienda evaluar por comportamiento y no por perplejidad; no hay benchmarks publicados que respalden afirmaciones de rendimiento.
- Madurez: repositorio con 289 descargas y 1 like en el momento de la consulta; ecosistema de validación reducido.

## Enlaces

- Repositorio GGUF en Hugging Face: https://huggingface.co/vectolith/ash-prime-GGUF
- Adaptador, log de entrenamiento y model card completa: https://huggingface.co/vectolith/ash-prime
- Notas de release y evaluación: https://github.com/vectolith/ash-prime
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B

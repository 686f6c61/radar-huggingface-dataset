# phgrouptechs/hotel-agent-demo-GGUF

## Resumen

Hotel agent demo GGUF es una compilación cuantizada en formato GGUF de un adaptador LoRA fusionado sobre el modelo base Qwen/Qwen3-8B, publicada por el usuario phgrouptechs. Se trata de un artefacto de demostración y sandbox orientado a conversaciones de reserva hotelera generadas de forma sintética, sin validación con clientes reales ni integración con sistemas de reserva autenticados. El repositorio tiene 10,1 GB y contiene el archivo hotel-agent-8B-DEMO-Q4_K_M.gguf, cuantizado en Q4_K_M para ejecución en CPU.

El modelo hereda la arquitectura transformer densa de Qwen3-8B, con 8.190.735.360 parámetros totales según los metadatos del Hub. La model card declara únicamente los idiomas vietnamita (vi) e inglés (en), y no documenta la longitud de contexto nativa del modelo base. La licencia declarada es Apache 2.0, la misma del modelo base.

Su relevancia es limitada y acotada: no es un modelo de producción, sino un ejemplo de despliegue de un adaptador LoRA fusionado y cuantizado para CPU, útil como referencia de pipeline (fusión, cuantización, prueba de humo con llama-cli) más que como modelo evaluado. La propia model card advierte que la prueba de humo registrada es una ejecución de un solo turno en CPU y no constituye una evaluación de precisión.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (heredada de Qwen/Qwen3-8B) |
| Parametros totales | 8.190.735.360 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (única publicada en el repo) |
| Idiomas soportados | Vietnamita (vi), inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |
| Modelo base | Qwen/Qwen3-8B |
| Adaptador | LoRA fusionado (origen: "local reviewed artifact") |
| Tamano del repo | 10,1 GB |
| Archivo principal | hotel-agent-8B-DEMO-Q4_K_M.gguf |
| SHA-256 | 884c2fdc137af441cebbe589f96b4ef74db71f9742f19f87125bd4304e8d6928 |
| Biblioteca | gguf (llama.cpp) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen3-8B, un transformer denso de aproximadamente 8,2 mil millones de parámetros. Sobre ese modelo base se aplicó un adaptador LoRA que posteriormente se fusionó en los pesos y se cuantizó a Q4_K_M para su ejecución en CPU mediante llama.cpp. La model card no detalla la configuración del adaptador (rango, capas objetivo, hiperparámetros) ni el volumen de datos de entrenamiento.

Los datos de entrenamiento del adaptador se describen como conversaciones hoteleras sintéticas, sin validación con clientes reales ni datos de reservas auténticas. No se documenta el número de tokens de entrenamiento, la composición exacta del dataset, ni si se emplearon técnicas de alineación como RLHF o DPO en el adaptador. El modelo base Qwen3-8B incorpora por su parte las innovaciones propias de la familia Qwen3 (modo de razonamiento con etiquetas think, soporte multilingüe amplio), aunque la model card del adaptador no confirma qué capacidades del base se preservan tras la fusión y cuantización.

## Capacidades

- Generación de texto conversacional orientada a diálogos de reserva hotelera (disponibilidad, precios, consultas de habitaciones) sobre datos sintéticos.
- Ejecución en CPU sin GPU, gracias a la cuantización Q4_K_M y al formato GGUF.
- Soporte de los idiomas vietnamita e inglés, según la declaración de la model card.
- Compatibilidad con endpoints (tag endpoints_compatible) y con el ecosistema llama.cpp.
- No se documenta soporte de tool calling, function calling ni ejecución validada de herramientas; la propia model card indica que la ejecución de herramientas validadas queda fuera del modelo.
- No se documenta visión, audio, OCR ni reconocimiento de voz; la model card indica que OCR y voz externos permanecen separados.
- No se documenta modo de razonamiento explícito, agentes multi-paso ni capacidades matemáticas o de código evaluadas en este adaptador.

## Casos de uso

- Prueba de humo de pipeline de cuantización: sirve para verificar el flujo completo de fusión de un adaptador LoRA, cuantización a Q4_K_M y ejecución con llama-cli en CPU, tal como registra la model card.
- Demostración de chatbot hotelero en sandbox: permite mostrar interacciones de reserva con datos sintéticos en entornos de desarrollo, sin exponer datos reales de clientes.
- Evaluación de despliegue en CPU: útil para medir latencia y consumo de memoria de un modelo de 8B cuantizado en hardware sin GPU.
- Referencia de formato GGUF para equipos que preparan sus propios adaptadores: el repo documenta el nombre de archivo, el hash SHA-256 y el comando de ejecución, lo que facilita replicar el proceso.
- Prototipado de flujos conversacionales multilingües vi/en en atención al cliente hotelera, siempre con datos ficticios.
- Base para comparar el comportamiento de un adaptador fusionado frente al modelo base Qwen3-8B en tareas de diálogo de dominio, como paso previo a una evaluación formal.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo registra una prueba de humo de un solo turno en CPU con llama-cli, marcada como "passed" en tiempo de compilación, y advierte explícitamente que no es una evaluación de precisión.

## Requisitos de hardware

- VRAM estimada: no aplica para la build publicada, diseñada para CPU con llama.cpp y -ngl 0 (sin capas en GPU).
- Memoria RAM estimada: en torno a 5-6 GB para el archivo Q4_K_M de un modelo de 8B, más overhead del contexto; el dato exacto no está disponible en la información proporcionada.
- GPU recomendadas: no documentadas; la build está pensada para CPU. Para el modelo base Qwen3-8B en precisión completa se requerirían GPUs de 24 GB o superiores (A100, H100, RTX 4090), pero esto corresponde al base, no a este artefacto.
- Cabe en GPU de consumo: la build publicada no está orientada a GPU; el modelo base en cuantizaciones bajas sí cabría en GPUs de consumo de 8-16 GB, aunque no se documenta para este adaptador.
- Opciones de despliegue: llama.cpp (llama-cli documentado en la model card); compatibilidad con Ollama, vLLM o TGI no está confirmada en la información disponible.
- Latencia y throughput: no disponibles; no se publican mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| phgrouptechs/hotel-agent-demo-GGUF | 8,19B | no disponible | Apache 2.0 | GGUF (Q4_K_M) | Adaptador LoRA fusionado sobre Qwen3-8B, datos sintéticos, demo |
| Qwen/Qwen3-8B | 8,19B | no disponible en la informacion | Apache 2.0 | safetensors y GGUF | Modelo base, capacidades generales y multilingües |
| Adaptadores LoRA de dominio público | variable | depende del base | variable | safetensors/GGUF | No hay un comparable directo documentado para este adaptador concreto |

La comparación con alternativas específicas de dominio hotelero no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Modelo de demostración y sandbox: no validado con clientes reales ni con sistemas de reserva autenticados.
- Datos de entrenamiento sintéticos: los precios y la disponibilidad generados no deben usarse sin herramientas autenticadas, tal como advierte la model card.
- La prueba de humo registrada no constituye una evaluación de precisión ni de calidad conversacional.
- Idiomas limitados a vietnamita e inglés según la model card; no se documenta soporte de castellano.
- Longitud de contexto no documentada para este adaptador.
- Riesgo de alucinación en datos comerciales (precios, disponibilidad, políticas) inherente al uso de datos sintéticos y a la ausencia de validación.
- La model card recomienda mantener el repositorio privado.
- No se documentan sesgos específicos del adaptador; los del modelo base Qwen3-8B no se detallan en la información disponible.
- Licencia Apache 2.0 declarada, sujeta a las condiciones de uso del modelo base Qwen3-8B.
- Sin descargas ni likes en el momento de la consulta, lo que indica ausencia de validación por parte de la comunidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/phgrouptechs/hotel-agent-demo-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
- llama.cpp (ejecución GGUF): https://github.com/ggml-org/llama.cpp

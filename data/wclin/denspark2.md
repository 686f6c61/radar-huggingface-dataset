# wclin/DenSpark2

## Resumen

DenSpark2 es un modelo de lenguaje de tipo Mixture of Experts (MoE) desarrollado por el usuario wclin, presentado como una evolución del anterior DenSpark. Se construye como un finetune del modelo base `unsloth/Qwen4-35B-A3B-GGUF` en cuantización UD-Q4_K_M, sobre el que se han horneado cuatro LoRA independientes para reparar el chino tradicional, reforzar el uso de herramientas en agentes de código, evitar fugas de idioma y optimizar la eficiencia de salida.

El modelo se distribuye como un único archivo GGUF de aproximadamente 32,8 GiB (35.184.586.816 bytes) que se puede cargar directamente, junto con un codificador de visión separado `mmproj-F16.gguf` de unos 857,6 MiB que habilita capacidades multimodales. La arquitectura subyacente es `qwen4exp`, con 41 bloques y 256 expertos (8 activos) más un experto compartido, atención híbrida (Gated-DeltaNet combinado con atención completa cada 4 capas) y un contexto declarado de 1.048.576 tokens.

Su relevancia actual radica en que combina múltiples correcciones funcionales necesarias para uso en producción (agentes de código, integración en IDE, chino tradicional) en un solo paquete listo para `llama.cpp`, con licencia Apache-2.0 en todos sus componentes. El autor reporta mejoras en la tasa de retención de razonamiento (100 % frente al 0 % de DenSpark) y reducciones de entre el 19 % y el 33 % en el número de llamadas a herramientas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | qwen4exp: MoE con 41 bloques, 256 expertos (8 activos) más experto compartido, atención híbrida (Gated-DeltaNet + atención completa cada 4 capas), sparse indexer top_k=2048, Hyper-Connection y MTP (1 capa de borrador) |
| Parametros totales | 56.376.690.560 (metadatos del Hub) |
| Parametros activos | A3B según el identificador del modelo base (conteo exacto no disponible) |
| Longitud de contexto | 1.048.576 tokens declarados; el autor recomienda ajustar a 650.000 para evitar artefactos de generación |
| Tipos de cuantizacion | Q4_K (GGUF file_type=15) con corrección imatrix de Unsloth (632 entradas, 93 chunks) |
| Idiomas soportados | No disponibles en los metadatos; el modelo está optimizado para chino tradicional y chino simplificado |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (`DenSpark2.gguf`, 35.184.586.816 bytes, 912 tensores); codificador de visión aparte en `mmproj-F16.gguf` (F16, 899.283.200 bytes) |

## Arquitectura y entrenamiento

DenSpark2 parte del modelo Qwen4-35B-A3B en cuantización UD-Q4_K_M de Unsloth y le aplica un apilamiento de cuatro adaptadores LoRA de baja intensidad que se hornean en los pesos cuantizados. Cada LoRA interviene una parte específica de la red: LPFchan (v3.2) modifica únicamente `output.weight` para reparar la mezcla de chino simplificado y tradicional; Pi-Agent (v4) actúa sobre atención, Gated-DeltaNet y el MLP del experto compartido para reforzar el uso de herramientas en agentes de código; Baguvics langleak-fix (v1.0) toca 130 tensores para corregir fugas de idioma; y el HF Official Harness Adapter modifica 40 capas de atención para optimizar la longitud de salida y la eficiencia de llamadas a herramientas.

El proceso de optimización del Harness Adapter se describe como un entrenamiento GRPO multi-esfuerzo en tres niveles (low, high, xhigh) con un variante de Dr. GRPO que elimina la normalización estándar y conserva la señal de longitud. Se aplican límites de tokens de 8k, 16k y 32k según el nivel de razonamiento, además de una función de penalización sobre el número de llamadas a herramientas. El modelo conserva el head MTP de una capa de Qwen4, lo que permite decodificación especulativa. El autor informa de una tasa de retención de razonamiento del 100 % (frente al 0 % de DenSpark) en una batería de 10 casos, y de una mejora de entre el 19 % y el 25 % en tokens de salida y del 19 % al 33 % en llamadas a herramientas respecto al base.

## Capacidades

- Generación de texto y razonamiento conversacional en contextos de hasta 1.048.576 tokens (según el autor, 650.000 recomendados en la práctica).
- Modo de razonamiento ("thinking") restaurado al 100 % de retención según la benchmark del autor.
- Soporte de tool calling y function calling, reforzado por el LoRA Pi-Agent v4 para agentes de código e integración en IDE.
- Capacidad multimodal (texto, imagen y vídeo) a través del archivo auxiliar `mmproj-F16.gguf`; el autor indica que esta capacidad no se validó automáticamente en su benchmark y recomienda hacer una prueba de humo antes de usarla.
- Chino tradicional de mayor calidad: reparación de la mezcla con simplificado (LPFchan) y mitigación de fugas a otros idiomas (Langleak).
- Combinación con el adaptador de harness de Hugging Face para reducir longitud de salida y número de llamadas a herramientas.
- Multirronda conversacional y soporte de contexto largo para flujos de agentes.

## Casos de uso

- Asistentes de programación dentro de un IDE: el modelo hornea el LoRA Pi-Agent, lo que refuerza el uso de herramientas y el flujo de agentes de código; el tamaño Q4_K en un único archivo facilita la carga en entornos locales con `llama.cpp --jinja`.
- Agentes autónomos de larga duración: la ventana declarada de 1.048.576 tokens (con el límite práctico de 650.000 recomendado) permite mantener trazas extensas de herramientas sin truncar.
- Atención al cliente en chino tradicional: los LoRA LPFchan y Langleak reducen la mezcla con chino simplificado y las fugas de idioma en entornos de conversación en chino tradicional.
- Revisión y generación de documentación técnica en chino tradicional: la mejora en concisión y la corrección de caracteres son relevantes para contenido de producción.
- Análisis de capturas e imágenes con texto (OCR, diagramas): usando `mmproj-F16.gguf` puede procesar entrada visual; se recomienda validar con pruebas propias antes de integrarlo en producción.
- Reducción de costes de infraestructura: el adaptador de harness reduce entre el 19 % y el 25 % los tokens de salida y entre el 19 % y el 33 % las llamadas a herramientas, lo que repercute en costes y latencia por tarea.
- Flujos de razonamiento con "thinking mode": útil en tareas que requieren planificación intermedia, gracias a la retención del 100 % reportada por el autor.

## Benchmarks y rendimiento

| Metrica | Referencia | DenSpark2 | Resultado |
|---|---|---|---|
| Razonamiento (benchmark de 10 casos) | 0 % | 100 % | Retención completa de "thinking" |
| Tasa de éxito total (10 casos) | 90 % (9/10) | 90 % (9/10) | Igual |
| Puntuación media | ~48,5 % | 55,3 % | Mejora |
| Concisión en chino tradicional | ~10 % | 65 % | Mejora |
| Test de tool calling | 65 % | 65 % | Igual |
| Tokens de salida | Base | -19 % a -25 % | Mejora |
| Llamadas a herramientas | Base | -19 % a -33 % | Mejora |
| SWE-bench Pro | Base | +1,5 % avg@3 | Mejora |
| Terminal-Bench 2.1 | Base | +1,5 % avg@3 | Mejora |

Estos datos provienen exclusivamente del autor. No hay resultados publicados de MMLU, HumanEval, GSM8K ni otros benchmarks estándar en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el archivo pesa 35.184.586.816 bytes (≈32,8 GiB), por lo que se requiere al menos ese tamaño de memoria disponible más overhead de contexto KV (significativamente mayor si se usa ventana larga de 650.000 tokens).
- El codificador de visión añade unos 857,6 MiB en F16.
- VRAM adicional para la ventana de contexto KV, que crece de forma significativa a medida que se aproxima a la longitud declarada.
- GPU recomendadas: no disponibles en la información proporcionada.
- Cabe en GPU de consumo: no disponible; el tamaño de archivo sugiere que necesita GPUs con más de 32 GB para cargar el modelo completo, aunque no se ha confirmado en la información disponible.
- Opciones de despliegue: `llama.cpp` con `--jinja` (el autor indica que aplica el chat template automáticamente); no se mencionan vLLM, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DenSpark2 | 56.376.690.560 totales / A3B activos | 1.048.576 | Reasoning 100 %, tool calling 65 % (autor) | Apache-2.0 | GGUF en Hugging Face |
| DenSpark (original) | se asume base Qwen4-35B-A3B; total no disponible | no disponible | Reasoning 0 %, tool calling 65 % (autor) | Apache-2.0 | GGUF en Hugging Face |
| `denspark_opencode` | no disponible | no disponible | no disponible | no disponible | GGUF en Hugging Face (variante para opencode) |
| Qwen4-35B-A3B-GGUF (Unsloth base) | 35B/A3B según identificador | no disponible | base de referencia | Apache-2.0 | GGUF en Hugging Face |

## Limitaciones y advertencias

- El autor avisa de que con contextos excesivamente largos el modelo puede generar artefactos de chino tradicional, concretamente un exceso del carácter "面"; recomienda fijar la ventana en 650.000 tokens.
- Las capacidades de visión no se han validado automáticamente en el benchmark del autor; se recomienda una prueba de humo con `mmproj-F16.gguf` antes de integrarlo en producción.
- Los benchmarks presentados proceden de una batería propia de 10 casos, con tamaño de muestra pequeño y sin publicar el detalle de los casos; conviene considerarlos como indicativos.
- El modelo hereda los sesgos y riesgos de alucinación del base Qwen4-35B-A3B; no hay información publicada sobre evaluaciones de sesgo específicas.
- No se ha publicado información sobre idiomas declarados más allá del chino tradicional; el soporte multilingüe detallado no está disponible.
- La licencia Apache-2.0 permite uso comercial sin restricciones de atribución más allá de lo que exige la propia licencia; hay que verificar que todas las LoRA componentes mantienen la misma licencia (el autor indica que sí).
- Los resultados de SWE-bench Pro y Terminal-Bench 2.1 se expresan como "avg@3" y se describen como mejoras pequeñas (+1,5 %) frente al base; la comparación directa con otros modelos no está disponible.

## Enlaces

- Repositorio del modelo: https://huggingface.co/wclin/DenSpark2
- Modelo predecesor (DenSpark): https://huggingface.co/wclin/DenSpark
- Variante para opencode: https://huggingface.co/wclin/denspark_opencode
- Modelo base: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- LoRA LPFchan: https://huggingface.co/LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA
- LoRA Pi-Agent: https://huggingface.co/jamesarslan/Qwen4-35B-A3B-Pi-Agent-LoRA
- LoRA Langleak: https://huggingface.co/Baguvics/Qwen4-35B-A3B-langleak-fix-LoRA
- Adaptador de harness: https://huggingface.co/harness-hub/Qwen4-35B-A3B-pi-adapted

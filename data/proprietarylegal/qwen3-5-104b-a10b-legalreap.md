# ProprietaryLegal/Qwen3.5-104b-a10b-LegalReap

## Resumen

Qwen3.5-104b-a10b-LegalReap es un modelo de lenguaje de tipo mixture-of-experts (MoE) obtenido mediante poda de expertos (técnica REAP) sobre el modelo base Qwen3.5-122B-A10B de Qwen. Lo publica PLI Labs, el brazo de investigación abierta de Proprietary Legal Intelligence, y está orientado a tareas legales de redacción, síntesis factual y revisión de fuentes en un entorno local.

El modelo conserva las 48 capas del base y enruta cada token a 8 expertos por capa, pero reduce los expertos enrutados por capa de 256 a 216 (40 expertos eliminados por capa, configuración REAP de 0,16 sin fusión y renormalización del router). El resultado son unos 104.000 millones de parámetros totales con 10.000 millones activos por token (A10B), en pesos BF16 que ocupan 208 GB. La ventana de contexto no figura en la información disponible.

Su relevancia radica en que permite desplegar en hardware propio un modelo MoE grande ajustado para calibración legal, con licencia Apache 2.0 y pesos verificables por el usuario, aunque el autor advierte explícitamente de que no se han publicado resultados de benchmarks legales y de que toda cita o hecho debe ser revisado por un abogado.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE de texto (Qwen3_5MoeForCausalLM) |
| Parámetros totales | ~104B (103.986.235.392 según metadatos del Hub) |
| Parámetros activos | 10B (A10B; 8 expertos enrutados por token, 48 capas) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible (checkpoint en BF16; no se documentan cuantizaciones publicadas) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (5 shards BF16 + model.safetensors.index.json) |

Datos adicionales de arquitectura: hidden size 3072, 216 expertos enrutados por capa (256 originales), 32 cabezas de atención, 2 cabezas key/value, dimensión de cabeza 256, vocabulario de 248.320 tokens, 31.839 entradas de pesos indexadas y 207.972.470.784 bytes de tensores indexados.

## Arquitectura y entrenamiento

El modelo es una poda directa del checkpoint Qwen3.5-122B-A10B, que es un transformer MoE. PLI Labs eliminó 40 de los 256 expertos enrutados de cada capa MoE, manteniendo las 48 capas y el enrutamiento a 8 expertos por token. No hubo fusión de expertos: los supervivientes se conservaron intactos y el router se renormalizó sobre ellos. La configuración REAP aplicada fue conservadora (0,16), elegida tras una calibración legal que cubrió redacción, síntesis factual, revisión de fuentes, uso de herramientas y decisiones de solicitar información faltante; se descartaron los expertos que sistemáticamente quedaban peor rankeados en esas tareas.

El checkpoint mantiene el vocabulario BPE y el orden de merges del base, aunque la model card indica que debe usarse el tokenizador incluido en el repositorio porque sus tokens añadidos y reglas de partición de texto difieren. Los pesos usan claves `model.language_model` con pesos de expertos separados y el config registra Transformers 5.13.0.dev0; el autor ha verificado la carga con Transformers 5.16.0 y 5.27.1, pero no con los pesos completos (solo con el tokenizador y matrices pequeñas). No se documenta el número de tokens de entrenamiento del base, la composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto en inglés orientada a redacción legal, síntesis factual y revisión de fuentes.
- Razonamiento jurídico en el sentido de calibración para preguntar por información faltante y detectar evidencia ausente.
- Uso de herramientas (tool calling): la calibración incluyó decisiones de "tool use", según la model card.
- Soporte conversacional mediante `chat_template.jinja` incluido en el repositorio.
- Capacidad multilingüe limitada: la ficha declara únicamente inglés.
- No se documentan capacidades de visión, audio, modo de razonamiento explícito (etiquetas think) ni agentes multi-paso más allá de lo anterior.

## Casos de uso

- Borradores de escritos y memorandos internos: el modelo está calibrado para redacción legal y puede generar primeros borradores sobre documentos aportados por el despacho, siempre que un abogado revise hechos y citas antes de su uso.
- Síntesis factual de expedientes: puede condensar fuentes aportadas (contratos, declaraciones, escritos) en resúmenes estructurados, con la advertencia del autor de comprobar la evidencia citada.
- Revisión de fuentes en flujos de retrieval: integrado detrás de un sistema de recuperación, el modelo puntúa y resume pasajes recuperados y señala cuándo la evidencia es insuficiente, lo que encaja con su calibración para detectar evidencia ausente.
- Flujos por etapas con revisión de abogado: la arquitectura de PLI combina retrieval, workflows por etapas, validación y revisión letrada; el modelo actúa como generador dentro de ese pipeline en hardware propio.
- Asistencia en uso de herramientas internas: gracias al soporte de tool calling, puede decidir cuándo invocar búsquedas documentales o consultas a bases internas del despacho y cuándo pedir datos al usuario.
- Despliegue en hardware propio con requisitos de privacidad: los pesos Apache 2.0 permiten ejecución local sin enviar comunicaciones privilegiadas a APIs externas, en línea con el "privacy boundary" declarado por el autor.
- Evaluación comparativa de podas: sirve como referencia para equipos que quieran medir el efecto de la poda REAP frente al Qwen3.5-122B-A10B original o frente a la variante de 42 capas del mismo autor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente que no hay puntuaciones de benchmarks legales publicadas para este checkpoint y que la fluidez puede ocultar errores en citas, resúmenes largos y elección de herramientas. Tampoco se publica comparación con la variante de 42 capas.

## Requisitos de hardware

- VRAM en BF16: 208 GB (194 GiB) solo para los pesos, más el histórico de la conversación; requiere al menos una configuración multi-GPU o un nodo con esa memoria agregada.
- GPU recomendadas: no se especifican en la información disponible; por capacidad de memoria, el checkpoint en BF16 exige nodos tipo H100/H200/A100 de 80 GB en configuración multi-GPU (al menos 3 unidades de 80 GB para los pesos, sin margen para contexto) o GPUs con 192 GB o más.
- GPU de consumo: no cabe en ninguna GPU de consumo en BF16; no se documentan versiones cuantizadas oficiales.
- Opciones de despliegue: la model card muestra carga con `transformers` (`AutoModelForCausalLM.from_pretrained` con `dtype="bfloat16"` y `device_map="auto"` vía Accelerate). No se documentan recetas para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.
- Nota de carga: el autor advierte de que la verificación se hizo con el tokenizador y matrices pequeñas, no con los pesos completos, y recomienda probar otro loader antes de confiar en él.

## Comparativa con modelos similares

| Modelo | Parámetros | Activos | Capas | Contexto | Licencia | Benchmarks publicados |
|---|---|---|---|---|---|---|
| Qwen3.5-104b-a10b-LegalReap | ~104B | 10B | 48 | No disponible | Apache 2.0 | No |
| Qwen3.5-122B-A10B (base) | ~122B | 10B (no confirmado en la información) | No disponible | No disponible | Apache 2.0 | No disponible en la información |
| Qwen3.5-91b-a10b-LegalReap-Layerdrop6 | ~91B (implícito) | 10B implícito | 42 | No disponible | Apache 2.0 | No |

La variante Layerdrop6 se obtiene podando más el presente checkpoint (42 capas frente a 48) y ocupa 26 GB menos; el autor no publica comparación entre ambas. No se dispone de datos sobre otros modelos legales de tamaño comparable en la información proporcionada.

## Limitaciones y advertencias

- Alto riesgo de errores en citas legales, resúmenes largos y elección de herramientas; la model card subraya que la fluidez puede enmascarar estos fallos.
- No usar para asesoramiento jurídico sin supervisión: el autor exige que un abogado verifique cada hecho y cita antes de confiar en un borrador.
- Solo inglés: no se declaran capacidades en castellano ni en otros idiomas.
- Ausencia total de benchmarks publicados, tanto legales como generales, lo que impide cuantificar la pérdida de calidad frente al base de 122B.
- Riesgo de sesgo del proceso de poda: se eliminaron expertos que puntuaban bajo en una calibración legal concreta; su comportamiento en dominios distintos puede degradarse de forma no medida.
- Requisitos de memoria muy altos (208 GB en BF16) y sin cuantizaciones publicadas; la carga no está verificada con los pesos completos.
- Dependencia de versiones específicas de Transformers (config generada con 5.13.0.dev0; carga comprobada con 5.16.0 y 5.27.1) y de usar el tokenizador incluido, cuyas reglas difieren del base.
- Licencia Apache 2.0 sin restricciones comerciales declaradas, pero el autor pide contacto y no ofrece garantías sobre idoneidad legal del uso.
- El modo de razonamiento (etiquetas think) no se documenta para este checkpoint.

## Enlaces

- Hugging Face: https://huggingface.co/ProprietaryLegal/Qwen3.5-104b-a10b-LegalReap
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-122B-A10B
- Variante de 42 capas: https://huggingface.co/ProprietaryLegal/Qwen3.5-91b-a10b-LegalReap-Layerdrop6
- Colección de podas REAP: https://huggingface.co/collections/ProprietaryLegal/legal-reap-prunes-minimax-and-qwen
- Licencia upstream: https://huggingface.co/Qwen/Qwen3.5-122B-A10B/blob/main/LICENSE
- Ajustes de poda: https://github.com/ProprietaryLegal/pli-labs/blob/main/research/qwen35-legal-reap/STACK_AND_SETTINGS.md
- Model card en GitHub: https://github.com/ProprietaryLegal/pli-labs/blob/main/reaps/Qwen3.5-104b-a10b-LegalReap/MODEL_CARD.md
- PLI Labs: https://proprietarylegal.ai/labs.html
- Sitio de Proprietary Legal Intelligence: https://proprietarylegal.ai
- Investigación: https://proprietarylegal.ai/research/index.html
- Organización en GitHub: https://github.com/ProprietaryLegal
- Organización en Hugging Face: https://huggingface.co/ProprietaryLegal
- Contacto: https://proprietarylegal.ai/contact.html

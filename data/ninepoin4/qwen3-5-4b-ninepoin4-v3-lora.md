# ninepoin4/qwen3.5-4b-ninepoin4-v3-lora

## Resumen

`qwen3.5-4b-ninepoin4-v3-lora` es un adaptador LoRA de tipo PEFT entrenado mediante QLoRA en 4 bits (SFT + DPO) sobre el modelo base Qwen/Qwen3.5-4B, en concreto sobre su backbone de texto `Qwen3_5ForCausalLM`. Lo publica el usuario ninepoin4 y su objetivo es convertir un modelo generalista de 4B parámetros en un asistente de chat casual en chino que imite el registro de la conversación por mensajes cortos al estilo WeChat.

El adaptador elimina el tono de asistente corporativo, las listas con viñetas, el formato Markdown y el tono aleccionador, e introduce respuestas breves en varios "burbujas" con algo de banter cotidiano. Su rasgo técnico más distintivo es que conserva el conmutador nativo `enable_thinking` del modelo base: con el pensamiento desactivado responde con frases cortas inmediatas y con el pensamiento activado ajusta la longitud del razonamiento en chino según la entrada (entre 10 y 45 caracteres para mensajes breves y entre 120 y 250 para monólogos largos).

Es relevante porque demuestra un flujo completo y reproducible de personalización de un modelo de 4B con cuantización de 4 bits, incluido el dataset de entrenamiento publicado en GitHub, y porque el adaptador ocupa apenas 0,1 GB, lo que permite distribuirlo y aplicarlo sobre el modelo base sin duplicar pesos. La licencia es Apache 2.0, la misma del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre transformer Qwen3.5 (`Qwen3_5ForCausalLM`) con capas de atención, Gated DeltaNet y MLP |
| Parametros totales | No disponible (adaptador LoRA; el modelo base es Qwen/Qwen3.5-4B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | El adaptador se entrenó con QLoRA de 4 bits (NF4, doble cuantizacion, compute en bfloat16); el adaptador en sí se distribuye en safetensors sin cuantizar |
| Idiomas soportados | Chino (objetivo principal del ajuste); el resto de idiomas del modelo base no se detalla, no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | PEFT / safetensors (adaptador LoRA; requiere cargar el modelo base Qwen/Qwen3.5-4B) |

Configuración LoRA: `r=16`, `lora_alpha=32`, `dropout=0.05`, aplicada sobre 10 tipos de capas lineales de atención, Gated DeltaNet y MLP.

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de rango 16 y alpha 32 entrenado sobre el backbone de texto Qwen3.5 de 4B parámetros. El ajuste se realizó con QLoRA de 4 bits: el modelo base se carga cuantizado en NF4 con doble cuantización, con `lm_head`, `in_proj_a` e `in_proj_b` excluidos de la cuantización mediante `llm_int8_skip_modules`, y el cálculo en bfloat16. Las matrices LoRA se insertan en 10 tipos de proyecciones lineales que cubren las capas de atención, las capas Gated DeltaNet (el mecanismo híbrido de estado lineal de la familia Qwen3.5) y las capas MLP.

El entrenamiento combina dos fases: SFT y DPO, orientadas a un estilo de chat chino conversacional y a corregir preferencias de respuesta. El dataset de entrenamiento está publicado en el repositorio `ninepoin4/qwen3.5-4b-ninepoin4-v3-dataset`. El modelo conserva el conmutador nativo `enable_thinking` heredado del base, de modo que el adaptador aprende a modular la longitud del bloque de razonamiento en chino según el tamaño de la entrada. No se especifican en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni los hiperparámetros de las fases de SFT y DPO.

## Capacidades

- Generación de texto en chino con registro conversacional casual, en respuestas breves y en varios mensajes cortos sucesivos.
- Eliminación de estilo asistente: sin viñetas, sin Markdown, sin negritas y sin tono aleccionador en las respuestas del ajuste.
- Modo de razonamiento adaptativo mediante `enable_thinking`: desactivado responde directamente con frases cortas; activado genera notas de razonamiento en chino cuya longitud se ajusta a la entrada.
- Conversación multi-turno con contexto largo, aunque la longitud de contexto del modelo base no está documentada en la información disponible.
- Inclusión de banter y expresiones coloquiales ligeras, sin contenido dañino según la model card.
- Capacidades de uso de herramientas (tool calling) y de agente no confirmadas para este adaptador; no disponible.
- Capacidades de visión y audio no disponibles: se trata de un modelo de solo texto (`Qwen3_5ForCausalLM`).

## Casos de uso

- Chat conversacional en chino con estilo de mensajería instantánea: el adaptador responde en frases cortas y mensajes encadenados, adecuado para integraciones en aplicaciones de mensajería donde el estilo por párrafos no funciona.
- Compañía conversacional o bot de comunidad: el perfil coloquial y el banter cotidiano encajan en un bot de chat informal para grupos o canales, con el modo `enable_thinking` desactivado para baja latencia.
- Prototipado de personajes y personalidad de chat: sirve de base para equipos que quieran partir de un tono ya calibrado en lugar de reentrenar desde cero, aplicando el adaptador sobre Qwen3.5-4B con PEFT.
- Cliente de chat con razonamiento opcional en chino: el usuario final decide si activa el bloque de pensamiento, y el modelo ajusta la longitud del razonamiento entre notas cortas y explicaciones de hasta 250 caracteres según el tamaño del turno.
- Investigación de alineación y DPO sobre modelos pequeños: el repositorio incluye el dataset, lo que permite reproducir la fase de SFT+DPO y comparar el efecto del ajuste frente al modelo base en el mismo benchmark.
- Evaluación de despliegues cuantizados en GPU de consumo: el adaptador de 0,1 GB sobre un base de 4B en 4 bits permite probar el flujo completo de carga con BitsAndBytes y PEFT en una sola GPU de gama consumer.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card incluye imágenes comparativas cualitativas entre el modelo base y el adaptador, pero no tablas con métricas de MMLU, HumanEval, GSM8K ni similares.

## Requisitos de hardware

- VRAM estimada para el modelo base en 4 bits: entre 3 y 4 GB de pesos, más overhead de activaciones y caché KV (no documentado exactamente).
- VRAM estimada para el adaptador: 0,1 GB, más la memoria del modelo base cargado (el adaptador no sustituye al base).
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para el modelo base en 4 bits; no se documentan GPU concretas en la información disponible.
- GPU de gama consumer: el flujo de la model card (BitsAndBytes en 4 bits sobre una único `cuda:0`) es compatible con RTX 3060, RTX 4060, RTX 4070, RTX 4090 y similares; en A100 y H100 no hay datos de rendimiento publicados.
- Opciones de despliegue: PEFT con Transformers y BitsAndBytes según el ejemplo de la model card; no se documenta soporte con vLLM, llama.cpp, Ollama ni TGI para este adaptador.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `qwen3.5-4b-ninepoin4-v3-lora` | Adaptador LoRA sobre base de 4B | No disponible | Chino principalmente | Apache 2.0 | Hugging Face |
| Qwen/Qwen3.5-4B (modelo base) | 4B | No disponible | Multilingüe (según base) | Apache 2.0 | Hugging Face |
| Otros adaptadores de chat chino de la misma familia | No disponible | No disponible | Chino | No disponible | No disponible |

No se dispone de datos de benchmarks ni de modelos comparables adicionales en la información proporcionada; la comparativa cuantitativa de rendimiento frente a alternativas no está disponible.

## Limitaciones y advertencias

- Sesgos: al estar ajustado sobre datos de chat casual en chino, el modelo reproduce ese registro y puede incluir expresiones coloquiales o ligeras de lenguaje soez que no son apropiadas para contextos profesionales o de atención al cliente.
- Alucinación: la model card reconoce un "tax" de alineación por ser un modelo de 4B entrenado con QLoRA de 4 bits sobre datos de chat corto; en el mismo sentido advierte de que puede cometer errores de sentido común o insistir en una respuesta previa cuando el usuario le lleva la contraria.
- Limitaciones de contexto e idioma: la longitud de contexto del base no está documentada en la información disponible; el ajuste está centrado en chino y no hay evaluación en castellano ni en otros idiomas.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero deben cumplirse las condiciones de atribución de la licencia y del modelo base Qwen/Qwen3.5-4B.
- Caveats de producción: el repositorio solo contiene el adaptador (0,1 GB), por lo que el despliegue exige cargar el base y PEFT; no hay datos de benchmarks, de latencia ni de soporte en servidores de inferencia como vLLM o TGI, lo que limita las garantías de rendimiento antes de llevar el modelo a producción.

## Enlaces

- Hugging Face: https://huggingface.co/ninepoin4/qwen3.5-4b-ninepoin4-v3-lora
- Dataset de entrenamiento: https://github.com/ninepoin4/qwen3.5-4b-ninepoin4-v3-dataset
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Imagen comparativa base vs v3: `assets/compare_base_vs_v3.png` (en el repositorio de Hugging Face)
- Imagen de chat multi-turno: `assets/chat_latenight_multiturn.png` (en el repositorio de Hugging Face)

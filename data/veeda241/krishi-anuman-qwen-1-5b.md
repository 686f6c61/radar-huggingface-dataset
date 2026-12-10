# Veeda241/krishi-anuman-qwen-1.5b

## Resumen

KRISHI-ANUMAN-X es un adaptador LoRA de ajuste fino supervisado sobre Qwen2.5-1.5B-Instruct, publicado por el usuario Veeda241 en Hugging Face. El modelo está orientado a la generación de recomendaciones agronómicas para el contexto agrícola de la India, tomando como referencia los avisos de manejo integrado de plagas (IPM) del ICAR (Indian Council of Agricultural Research). El repositorio contiene únicamente los pesos del adaptador PEFT en formato safetensors, con un tamaño aproximado de 0,1 GB, por lo que requiere descargar y cargar el modelo base para su uso.

El modelo se distribuye bajo licencia Apache 2.0 y declara soporte para inglés (en) y hindi (hi). Su relevancia es acotada: se trata de un ajuste de dominio muy específico sobre un modelo pequeño (1.500 millones de parámetros) y con un número de descargas muy bajo (14 en el momento de la consulta), lo que sugiere un proyecto en fase temprana o experimental, probablemente vinculado a una iniciativa de hackathon (etiqueta sih25099, asociada a Smart India Hackathon). No se han publicado resultados de benchmarks ni detalles sobre el volumen o la composición exacta del corpus de ajuste.

La ficha que sigue se basa exclusivamente en la información disponible en la model card y en los metadatos del repositorio. Cualquier dato no documentado se indica explícitamente como no disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5) con adaptadores LoRA (PEFT) |
| Parametros totales | 1.500 millones (modelo base Qwen2.5-1.5B-Instruct) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la model card (heredada del base Qwen2.5-1.5B-Instruct, no confirmada por el autor) |
| Tipos de cuantizacion | no disponible (el base de referencia es una versión bnb-4bit de Unsloth; el adaptador se publica en safetensors) |
| Idiomas soportados | inglés (en), hindi (hi) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador LoRA PEFT) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA entrenado con la librería PEFT sobre `unsloth/qwen2.5-1.5b-instruct-unsloth-bnb-4bit`, una versión del Qwen2.5-1.5B-Instruct cuantizada a 4 bits y optimizada por Unsloth para entrenamiento eficiente. La arquitectura subyacente es la de Qwen2.5: un transformer decoder-only con atención de múltiples cabezas y mecanismos estándar de la familia Qwen2.5 (RoPE, SwiGLU, RMSNorm). El adaptador modifica un subconjunto de las matrices de pesos mediante descomposición de bajo rango, sin alterar la arquitectura del modelo base.

Según la model card, el ajuste se realizó sobre avisos agrícolas del ICAR/IPM. No se especifican el número de tokens de entrenamiento, la composición exacta del dataset, la proporción entre inglés e hindi, ni si se aplicaron técnicas de alineación adicionales como RLHF o DPO. Tampoco se documentan hiperparámetros del LoRA (rango, alpha, módulos objetivo) ni la configuración de entrenamiento. La model card únicamente indica que los adaptadores pueden fusionarse localmente con el modelo base y servirse con vLLM u Ollama, configurando las variables de entorno `QWEN_BASE_URL` y `QWEN_MODEL`.

## Capacidades

- Generación de texto conversacional en inglés y hindi, orientada a recomendaciones agrícolas.
- Respuestas de asesoramiento agronómico basadas en el corpus de avisos ICAR/IPM (manejo de plagas, prácticas de cultivo).
- Carga mediante `AutoPeftModelForCausalLM` de PEFT, con posibilidad de fusión de pesos y despliegue en vLLM u Ollama.
- Capacidades heredadas del modelo base Qwen2.5-1.5B-Instruct (razonamiento básico, código, matemáticas elementales), aunque no se documenta su preservación tras el ajuste.
- Soporte de tool calling y function calling: no documentado en la model card; presumiblemente heredado del base, sin garantía.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades de visión o audio: no disponibles.

## Casos de uso

- Asesoramiento agrícola en hindi para agricultores: el modelo puede generar respuestas en hindi sobre manejo de plagas y prácticas de cultivo, aprovechando el corpus ICAR/IPM con el que fue ajustado. Adecuado por su especialización de dominio y su bajo coste de inferencia.
- Asistente de extensión agraria en inglés: integrado en una aplicación de campo, puede responder consultas técnicas de agrónomos y técnicos sobre recomendaciones IPM, siempre con revisión humana.
- Chatbot de atención a agricultores con recursos limitados: al partir de un modelo de 1,5B parámetros, puede desplegarse en hardware modesto (CPU o GPU de consumo) mediante llama.cpp u Ollama, lo que facilita su uso en entornos rurales con infraestructura limitada.
- Generación de fichas informativas de cultivos: el modelo puede redactar resúmenes de prácticas de manejo a partir de plantillas, útil para material divulgativo en inglés e hindi.
- Prototipado rápido de asistentes de dominio: al ser un adaptador LoRA ligero (0,1 GB), permite iterar sobre el ajuste sin necesidad de reentrenar el modelo completo, adecuado para equipos de investigación con pocos recursos.
- Filtrado y reescritura de avisos agronómicos: puede reformular avisos técnicos del ICAR en lenguaje más accesible para agricultores, como paso previo a la revisión por expertos.
- Base para experimentos de ajuste multilingüe en agricultura: sirve como punto de partida para añadir otros idiomas indios mediante nuevos adaptadores LoRA, dado su tamaño reducido y licencia permisiva.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador LoRA en safetensors ocupa aproximadamente 0,1 GB; el modelo base Qwen2.5-1.5B-Instruct en precisión completa (fp16) requiere en torno a 3 GB de VRAM, y en cuantización de 4 bits alrededor de 1-1,5 GB (estimación basada en el tamaño del base, no confirmada por el autor).
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para fp16; RTX 3060, RTX 4060, RTX 4090, A100 o H100 son suficientes y sobradas para este tamaño.
- Cabe en GPU de consumo: sí, en tarjetas con 4 GB o más de VRAM (por ejemplo, GTX 1650, RTX 3050, RTX 4060) en cuantización de 4 bits.
- Opciones de despliegue: PEFT con Transformers, fusión de pesos y servicio con vLLM u Ollama (según la model card); también es viable llama.cpp o TGI tras convertir a GGUF.
- Latencia y throughput estimados: no disponibles; para un modelo de 1,5B en una GPU moderna se espera un throughput alto, pero no hay mediciones publicadas por el autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| KRISHI-ANUMAN-X (este) | 1,5B (base) + LoRA | no disponible | Agricultura India (ICAR/IPM) | Apache 2.0 | Hugging Face, 14 descargas |
| Qwen2.5-1.5B-Instruct | 1,5B | 32.768 tokens (según documentación de Qwen) | Generalista, multilingüe | Apache 2.0 | Hugging Face, ampliamente usado |
| Qwen2.5-3B-Instruct | 3B | 32.768 tokens (según documentación de Qwen) | Generalista, multilingüe | Qwen Research License | Hugging Face |
| Modelos agrícolas especializados (varios) | variable | variable | Dominio agrario | variable | Disponibilidad variable; no se identifican alternativas directas comparables en la información disponible |

La comparación con alternativas específicas de dominio agrícola no está disponible en la información proporcionada. Frente a su modelo base, la única diferencia documentada es el ajuste LoRA sobre avisos ICAR/IPM, sin datos de rendimiento que permitan cuantificar la mejora.

## Limitaciones y advertencias

- Ausencia total de benchmarks: no hay evidencia publicada de que el ajuste mejore al modelo base en tareas agrícolas ni de que preserve sus capacidades generales.
- Riesgo de alucinación elevado en recomendaciones agronómicas: un modelo de 1,5B ajustado con un corpus no documentado puede generar consejos incorrectos sobre plagas, dosis de pesticidas o prácticas de cultivo, con consecuencias reales para los agricultores. Se requiere validación por expertos antes de cualquier uso en producción.
- Sesgos conocidos: no documentados por el autor; el corpus ICAR/IPM está sesgado hacia el contexto agrícola indio, lo que limita su aplicabilidad a otras regiones.
- Limitaciones de idioma: solo se declaran inglés e hindi; no hay soporte documentado para otras lenguas indias ni para el castellano.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base Qwen2.5-1.5B-Instruct también es Apache 2.0, por lo que no hay conflicto conocido; aun así, el autor no detalla condiciones adicionales sobre el corpus de entrenamiento.
- Documentación insuficiente: no se especifican hiperparámetros del LoRA, composición del dataset, ni el proceso de evaluación; esto dificulta la reproducibilidad.
- Madurez del proyecto: 14 descargas y 0 likes en el momento de la consulta, con fechas de creación y actualización en 2026; se trata de un artefacto experimental sin validación comunitaria.
- El adaptador requiere el modelo base para funcionar; no es un modelo autónomo y su despliegue implica gestionar ambos artefactos.

## Enlaces

- Hugging Face: https://huggingface.co/Veeda241/krishi-anuman-qwen-1.5b
- Modelo base: https://huggingface.co/unsloth/qwen2.5-1.5b-instruct-unsloth-bnb-4bit
- Documentación de Qwen2.5: no disponible en la información proporcionada
- Paper o blog del autor: no disponible
- Repositorio del proyecto (`agentic_ai/qwen/finetune/README.md`): mencionado en la model card, sin URL pública disponible

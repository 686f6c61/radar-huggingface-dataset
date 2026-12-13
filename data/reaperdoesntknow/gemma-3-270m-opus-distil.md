# reaperdoesntknow/Gemma-3-270m-Opus-Distil

## Resumen

Gemma-3-270m-Opus-Distil es un checkpoint experimental publicado por el usuario reaperdoesntknow (bajo el paraguas de "Convergent Intelligence"), consistente en un ajuste fino del modelo base google/gemma-3-270m de Google. El objetivo declarado es probar si una columna vertebral tan compacta como Gemma 3 de 270 millones de parametros puede orientarse hacia la generacion de texto con estilo de razonamiento mediante una estrategia de participacion selectiva de parametros, en lugar de una modificacion completa del modelo.

El entrenamiento se realizo sobre el dataset angrygiraffe/claude-opus-4.6-4.7-reasoning-8.7k, compuesto por ejemplos de razonamiento en ingles, y empleo un optimizador propio denominado CIxOpt, que enruta actualizaciones de forma heterogenea segun el tipo de parametro (estilo Lion para matrices de proyeccion grandes, AdamW para parametros sensibles, enrutamiento adaptativo conservador para embeddings y lm-head). Se trata, por tanto, de un artefacto de investigacion sobre adaptacion eficiente y optimizadores personalizados, no de un asistente de proposito general plenamente evaluado.

Con 268.098.176 parametros reales segun safetensors, licencia Gemma y un tamano de repositorio de 0,6 GB, el modelo es relevante ahora como banco de pruebas de bajo coste para estudiar hasta que punto el ajuste fino disperso puede modular el comportamiento de un modelo de 270M sin degradar su estructura linguistica base. Su interes es metodologico y de investigacion, no de rendimiento de referencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal (familia Gemma 3, variante de texto gemma3_text) |
| Parametros totales | 268.098.176 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16) |
| Idiomas soportados | en (ingles) |
| Licencia | gemma |
| Formato de pesos | safetensors (bf16) |

## Arquitectura y entrenamiento

El modelo parte de google/gemma-3-270m, un transformer causal de la familia Gemma 3, y conserva su arquitectura intacta; el ajuste fino no introduce cambios estructurales, sino que modifica de forma selectiva un subconjunto de superficies de parametros. Segun la model card, la estrategia de adaptacion dispersa congela o reduce el movimiento en la estructura representacional de bajo nivel y entrena selectivamente superficies de adaptacion de alto nivel, con el fin de preservar la estructura linguistica base y moldear el comportamiento de razonamiento y respuesta mediante actualizaciones dirigidas.

El entrenamiento utilizo el dataset angrygiraffe/claude-opus-4.6-4.7-reasoning-8.7k, procesado a ejemplos de generacion de texto en formato chat, con filtrado de muestras vacias o mal formadas y etiquetas de modelado causal con padding enmascarado mediante -100. El optimizador CIxOpt aplica enrutamiento heterogeneo por nombre y tipo de parametro: momentum de signo estilo Lion para matrices de proyeccion grandes, actualizaciones estilo AdamW para parametros sensibles, enrutamiento adaptativo conservador para embeddings y lm-head, con soporte opcional de promediado estilo ASGD, momentum proyectado de bajo rango, centralizacion de gradiente, weight decay desacoplado, filtrado de cautela basado en discrepancia para actualizaciones de signo y estado del optimizador en fp32 para seguridad con bf16/fp16. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion detallada del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto causal en ingles con estilo de razonamiento, orientada por el dataset de ajuste.
- Generacion de respuestas en formato chat/prompt-respuesta.
- Razonamiento ligero de tipo experimental (la model card advierte que el ajuste en datos de razonamiento no garantiza razonamiento correcto).
- Explicacion tecnica y generacion de respuestas descriptivas.
- Capacidad de servir como columna vertebral pequena para pruebas de agentes.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible como capacidad verificada; solo se menciona como posible banco de pruebas.
- Capacidades multilingues: limitadas al ingles segun la model card.
- Capacidades especiales (modo thinking, vision, audio): no disponibles.

## Casos de uso

- Investigacion sobre ajuste fino de Gemma compacto: comparar directamente este checkpoint con google/gemma-3-270m para aislar el efecto de la adaptacion dispersa sobre el estilo de respuesta.
- Experimentos con el optimizador CIxOpt: usar el checkpoint como referencia reproducible para estudiar enrutamiento heterogeneo de actualizaciones por tipo de parametro en modelos pequenos.
- Generacion local de texto para prototipado: al ocupar 0,6 GB en bf16, puede ejecutarse en entornos de desarrollo modestos para probar prompts y formatos.
- Estudios de seguimiento de instrucciones y estilo de respuesta: analizar como un modelo de 270M responde a instrucciones cuando se le entrena con ejemplos de razonamiento.
- Pruebas de columna vertebral para agentes pequenos: evaluar si un modelo de este tamano puede sostener conversaciones multi-turno simples en entornos controlados.
- Analisis educativo del comportamiento de modelos pequenos: examinar patrones de repeticion, deriva y alucinacion en generaciones largas.
- Pruebas de ablacion y ajuste fino continuado: partir de este checkpoint para experimentar con nuevas mezclas de datos o estrategias de adaptacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 0,6 GB de pesos mas overhead de activaciones y cache KV; en la practica cabe en cualquier GPU consumer moderna.
- VRAM estimada en cuantizacion de 8 bits: alrededor de 0,3 GB de pesos; en 4 bits, alrededor de 0,15 GB (estimaciones teoricas, no verificadas para este checkpoint).
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM; RTX 3060, RTX 4060, RTX 4090, A100 o H100 son mas que suficientes. Tambien puede ejecutarse en CPU para pruebas.
- Cabe en GPU consumer: si, practicamente en cualquier modelo actual e incluso en iGPU con suficiente memoria compartida.
- Opciones de despliegue: transformers (referencia en la model card), text-generation-inference (tag endpoints_compatible), y previsiblemente llama.cpp u Ollama si se generan pesos GGUF, aunque no se confirma en la informacion disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| Gemma-3-270m-Opus-Distil | 268.098.176 | no disponible | gemma | Ajuste fino disperso experimental para estilo de razonamiento |
| google/gemma-3-270m | ~270M | no disponible | gemma | Modelo base de proposito general de Google |
| google/gemma-3-270m-it | ~270M | no disponible | gemma | Variante instruida oficial de Google |
| Qwen2.5-0.5B | ~500M | no disponible | Apache 2.0 (segun version) | Modelo pequeno de proposito general multilingue |

La comparacion de rendimiento con estas alternativas no esta disponible, ya que el autor no publica benchmarks. La diferencia principal frente al modelo base es el ajuste fino sobre datos de razonamiento y el uso del optimizador CIxOpt; frente a alternativas como Qwen2.5-0.5B, el modelo es mas pequeno y esta limitado al ingles.

## Limitaciones y advertencias

- Puede alucinar hechos, fechas, citas y detalles tecnicos; el autor lo advierte explicitamente.
- Hereda las limitaciones del modelo base Gemma 3 270M, incluido un conocimiento del mundo y una profundidad de razonamiento limitados por el tamano.
- Puede sobreproducir salidas con estilo de razonamiento y ser sensible al formato del prompt.
- Puede repetir o derivar durante generaciones largas.
- No ha sido evaluado de forma completa en factualidad, seguridad, matematicas, codigo ni seguimiento de instrucciones.
- El ajuste fino en datos de razonamiento no garantiza razonamiento correcto.
- La adaptacion dispersa puede cambiar algunos comportamientos de forma desigual y dejar otros proximos al modelo base.
- Idioma limitado al ingles.
- Restricciones de licencia: se aplica la licencia Gemma de Google, que impone condiciones de uso comercial y de redistribucion; debe revisarse antes de cualquier despliegue en produccion.
- No apto para uso autonomo de alto riesgo: diagnostico medico, juicios legales, decisiones financieras, respuesta a emergencias, automatizacion ofensiva, seleccion de personal, vigilancia o infraestructura critica.
- Antes de cualquier despliegue publico se recomienda evaluar alucinacion, sesgo, toxicidad, comportamiento de rechazo, sensibilidad a inyeccion de prompts y comparacion lado a lado con el modelo base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/reaperdoesntknow/Gemma-3-270m-Opus-Distil
- Modelo base: https://huggingface.co/google/gemma-3-270m
- Dataset de ajuste fino: https://huggingface.co/datasets/angrygiraffe/claude-opus-4.6-4.7-reasoning-8.7k
- Licencia Gemma: https://ai.google.dev/gemma/terms

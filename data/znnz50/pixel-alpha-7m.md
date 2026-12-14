# Znnz50/pixel-alpha-7M

## Resumen

Pixel Alpha 7M es un modelo de lenguaje causal autorregresivo de 7,39 millones de parámetros entrenado desde cero por el desarrollador independiente Znnz50 sobre un único acelerador Google Cloud TPU v5e-1. Se trata de un experimento centrado en la eficiencia computacional, cuyo objetivo declarado es comparar arquitecturas (atención estándar, state-space y convolucionales) bajo presupuestos de cómputo y tiempo controlados, más que ofrecer un modelo listo para producción.

El entrenamiento se detuvo en el paso 7.000 de un calendario de 100.000, tras aproximadamente 40 minutos de reloj, al alcanzar una pérdida de validación de 2,3156 y una perplejidad de validación de 10,13. El modelo se distribuye en formato safetensors con código personalizado (tag `custom_code`) y una etiqueta `hybrid_lexical` que sugiere una variante arquitectónica híbrida, aunque la model card no detalla su composición interna.

Por su escala (7,39M de parámetros) y su estado de entrenamiento incompleto, Pixel Alpha 7M debe considerarse una prueba de concepto académica o un banco de experimentación, no un modelo de propósito general. Su relevancia actual reside en la documentación abierta del perfil de entrenamiento y en las gráficas comparativas de eficiencia arquitectónica que acompañan al repositorio.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer causal autorregresivo (etiqueta `hybrid_lexical`; composición interna no detallada) |
| Parámetros totales | 7.391.379 (7,39M) |
| Parámetros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (pesos publicados en safetensors; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | inglés (`en`) |
| Licencia | no disponible |
| Formato de pesos | safetensors (con `custom_code`) |

## Arquitectura y entrenamiento

La model card describe el modelo como un lenguaje causal autorregresivo entrenado desde cero, con 7,39M de parámetros, sobre una única TPU v5e-1. El tag `hybrid_lexical` del Hub apunta a una arquitectura híbrida, y las gráficas de eficiencia incluidas comparan atención estándar, state-space models y baselines convolucionales en modelos de hasta 4M de parámetros entrenables (media de 3 ejecuciones). No se especifica la composición exacta de capas, la dimensión del modelo, el número de cabezas ni la longitud de contexto de entrenamiento.

El régimen de entrenamiento se documenta con detalle: calendario de learning rate de 100.000 pasos, parada anticipada en el paso 7.000, learning rate final de 1,19e-03, norma de gradiente de 0,43 en el último paso y evaluaciones de validación cada 250 pasos. La pérdida de validación evolucionó de 2,3233 (paso 6.500) a 2,3191 (paso 6.750) y 2,3156 (paso 7.000), con perplejidades de 10,21, 10,17 y 10,13 respectivamente. No se documenta el volumen de tokens de entrenamiento, la composición del dataset, ni si hubo fases de RLHF, DPO o ajuste supervisado.

## Capacidades

- Generación de texto autorregresiva en inglés, condicionada por el estado de entrenamiento (7.000 pasos de 100.000).
- Modelo base sin ajuste por instrucciones documentado: no se describe soporte de chat, plantillas de diálogo ni modo de razonamiento.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: limitadas al inglés según los metadatos del Hub.
- Capacidades especiales (visión, audio, thinking mode): no disponibles.
- Uso previsto como banco de pruebas para comparativas de eficiencia arquitectónica en la franja de modelos sub-10M.

## Casos de uso

- Experimentación académica en eficiencia de arquitecturas: el modelo sirve como punto de referencia reproducible (TPU v5e-1, ~40 minutos, curvas de validación documentadas) para comparar variantes de atención, SSM y convolucionales a escala de millones de parámetros.
- Prototipado de pipelines de entrenamiento en TPU: su perfil de entrenamiento completo (learning rate, norma de gradiente, cadencia de evaluación cada 250 pasos) permite validar infraestructura y scripts de entrenamiento antes de escalar a modelos mayores.
- Generación de texto de dominio restringido en inglés: con perplejidad de validación de 10,13, puede producir continuaciones coherentes a nivel de frase en tareas muy acotadas, siempre con revisión humana.
- Docencia y demostraciones de modelos de lenguaje: su tamaño reducido (7,39M de parámetros) permite ejecutarlo en CPU o GPU de gama baja para ilustrar el funcionamiento de un LM causal.
- Investigación sobre currículos de entrenamiento cortos: el contraste entre 7.000 pasos ejecutados y 100.000 planificados ofrece un caso de estudio sobre rendimientos decrecientes y parada anticipada.
- Base para fine-tuning ligero en tareas de clasificación o generación muy específicas: al ser un modelo pequeño en safetensors, es viable ajustarlo con recursos mínimos, aunque la licencia no está declarada y debe aclararse antes de cualquier uso.
- Evaluación de robustez y calibración en modelos pequeños: útil para estudiar alucinación y sesgos en modelos de baja capacidad antes de extrapolar conclusiones a escalas mayores.

## Benchmarks y rendimiento

La model card no publica resultados en benchmarks estándar (MMLU, HumanEval, GSM8K, etc.). Los únicos datos cuantitativos disponibles son métricas de validación del propio entrenamiento:

| Métrica | Paso 6.500 | Paso 6.750 | Paso 7.000 |
|---|---|---|---|
| Pérdida de validación | 2,3233 | 2,3191 | 2,3156 |
| Perplejidad de validación | 10,21 | 10,17 | 10,13 |
| Learning rate | 1,19e-03 | 1,19e-03 | 1,19e-03 |
| Norma de gradiente | — | 0,34 | 0,43 |

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 para los 7,39M de parámetros (aproximadamente 30 MB de pesos), más el overhead del runtime y del código personalizado.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) o incluso CPU; el cuello de botella no será la memoria sino la compatibilidad del `custom_code`.
- Cabe en GPU consumer: sí, en todas las GPU con al menos 2 GB de VRAM; también en CPU.
- Opciones de despliegue: al requerir `custom_code`, la vía natural es `transformers` con `trust_remote_code=True`; no se documenta soporte en vLLM, llama.cpp, Ollama ni TGI, y la ausencia de pesos GGUF impide un despliegue directo en llama.cpp/Ollama.
- Latencia y throughput estimados: no disponibles; por el tamaño, la latencia sería de milisegundos por token en GPU y de decenas de milisegundos en CPU, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Pixel Alpha 7M | 7,39M | no disponible | no disponible | Hugging Face (safetensors + custom_code) | Entrenamiento parcial (7.000/100.000 pasos), perplejidad de validación 10,13 |
| SmolLM-135M (HuggingFaceTB) | 135M | 2.048 tokens | Apache 2.0 | Hugging Face, GGUF, transformers | Modelo pequeño de referencia con ajuste por instrucciones |
| TinyLlama-1.1B | 1,1B | 2.048 tokens | Apache 2.0 | Hugging Face, GGUF, vLLM | Tres órdenes de magnitud mayor; no directamente comparable en escala |
| Modelos de la comparativa interna del autor (≤4M) | ≤4M | no disponible | no disponible | Solo gráficas en la model card | Baselines de atención, SSM y convolucionales usados en el estudio de eficiencia |

La comparación directa con modelos de la misma franja (sub-10M) es limitada porque la mayoría de publicaciones de esa escala no distribuyen pesos ni métricas estandarizadas. La comparativa más honesta es con los propios baselines del autor, cuyos datos solo aparecen en forma de gráficas SVG sin valores numéricos en el texto.

## Limitaciones y advertencias

- Entrenamiento incompleto: solo 7.000 de 100.000 pasos planificados, por lo que la calidad del modelo está muy por debajo de su potencial teórico.
- Idiomas: únicamente inglés; no hay evidencia de competencia en castellano ni en otros idiomas.
- Licencia no declarada: no se puede asumir uso comercial permitido; es imprescindible contactar con el autor antes de cualquier despliegue en producción.
- `custom_code`: requiere `trust_remote_code=True` en transformers, lo que implica ejecutar código del autor; auditar el código antes de cargarlo en entornos sensibles.
- Riesgo elevado de alucinación y de texto incoherente más allá de frases cortas, dado el tamaño y el estado de entrenamiento.
- Longitud de contexto desconocida: no se puede planificar su uso en conversaciones multi-turno ni en documentos largos.
- Sin ajuste por instrucciones ni plantilla de chat documentada: no es adecuado como asistente conversacional.
- Las gráficas de eficiencia arquitectónica son comparativas internas del autor y él mismo advierte que no deben tratarse como verdad absoluta.
- Sin datos de sesgos: no se ha publicado ninguna evaluación de sesgo, toxicidad o seguridad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Znnz50/pixel-alpha-7M
- Perfil del autor: https://huggingface.co/Znnz50
- No se han encontrado papers, blogs, repositorios de código ni demos adicionales en la información proporcionada.

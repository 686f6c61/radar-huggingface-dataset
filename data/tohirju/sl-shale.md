# Tohirju/sl-shale

## Resumen

Tohirju/sl-shale es un modelo de lenguaje conversacional publicado en Hugging Face por el usuario Tohirju, con pesos en formato GGUF y un total de 8.953.803.264 parámetros (aproximadamente 9.000 millones). El repositorio ocupa 13,0 GB y está sujeto a acceso restringido: es necesario aceptar condiciones en la plataforma antes de poder descargarlo. La model card pública no proporciona información sobre arquitectura, datos de entrenamiento, idiomas ni resultados de evaluación.

El modelo se distribuye bajo una licencia etiquetada como "other", sin que se detallen sus términos en la información disponible, lo que obliga a revisar el acuerdo de acceso antes de cualquier uso comercial. La ausencia de documentación técnica y de métricas publicadas limita seriamente su evaluabilidad: a día de hoy no es posible determinar su calidad, su comportamiento multilingüe ni su idoneidad para tareas concretas sin una evaluación empírica por parte del usuario.

Por el tamaño de parámetros y el formato GGUF, encaja en la categoría de modelos de ~9B orientados a inferencia local y conversacional, potencialmente desplegables en GPU de consumo con cuantizaciones agresivas. No obstante, cualquier afirmación sobre su rendimiento sería especulativa: la ficha refleja únicamente los metadatos verificables del Hub.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | 8.953.803.264 (~8,95B) |
| Parametros activos | no disponible (no se confirma que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el repo contiene pesos GGUF; niveles concretos no especificados) |
| Idiomas soportados | no disponible |
| Licencia | other (términos no detallados; acceso restringido) |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

No se ha publicado información sobre la arquitectura del modelo en los metadatos disponibles. El recuento de parámetros (8.953.803.264) es compatible con un transformer denso de aproximadamente 9B, pero no se confirma ni la familia arquitectónica, ni si emplea mezcla de expertos, ni si incorpora mecanismos de atención lineal o híbridos.

Tampoco hay datos sobre el corpus de entrenamiento: número de tokens, composición del dataset, fases de ajuste supervisado, RLHF o DPO, ni técnicas de alineación. La etiqueta "conversational" sugiere un ajuste orientado a diálogo, pero se desconoce el procedimiento. Cualquier innovación técnica (decodificación especulativa, atención con ventana deslizante, tokenizador) queda sin documentar.

## Capacidades

- Generación de texto conversacional: la etiqueta del Hub indica uso conversacional, si bien no hay ejemplos ni evaluaciones publicadas.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponibles; no se declara ningún idioma.
- Capacidades especiales (modo thinking, visión, audio): no disponibles.
- Compatibilidad con endpoints: la etiqueta "endpoints_compatible" indica que el repositorio puede servirse mediante la infraestructura de endpoints de Hugging Face, lo que facilita el despliegue sin infraestructura propia.

## Casos de uso

- Evaluación comparativa interna: al no existir benchmarks públicos, un uso inmediato y realista es servir el modelo en un entorno controlado (por ejemplo, con llama.cpp u Ollama) y ejecutar baterías propias de preguntas y respuestas para medir calidad antes de adoptarlo.
- Prototipado de asistentes conversacionales: el formato GGUF y el tamaño de ~9B permiten levantar un chatbot local de pruebas en una estación de trabajo con GPU de consumo, útil para validar flujos de diálogo sin coste de API.
- Despliegue en endpoints gestionados de Hugging Face: la etiqueta "endpoints_compatible" habilita publicar el modelo como endpoint privado para integraciones internas, siempre que se acepten las condiciones de acceso.
- Experimentación académica con modelos de tamano medio: investigadores que necesiten un modelo de ~9B cuantizado para estudiar comportamiento conversacional o técnicas de cuantización pueden usarlo como sujeto de prueba, asumiendo la falta de documentación.
- Pruebas de integración en pipelines de inferencia local: validar herramientas como llama.cpp, Ollama o servidores compatibles con GGUF antes de migrar a un modelo mejor documentado.
- Filtrado y generación de texto offline en entornos con requisitos de privacidad: al poder ejecutarse localmente, encaja en escenarios donde los datos no deben salir de la infraestructura, aunque la licencia "other" exige revisar previamente las condiciones de uso.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en FP16, ~18 GB para 8,95B parámetros; en cuantización de 8 bits, ~9-10 GB; en 4 bits, ~5-6 GB (estimaciones teóricas basadas en el recuento de parámetros, no verificadas para este modelo).
- GPU recomendadas: A100 40 GB o H100 para FP16 sin compromisos; L40S o RTX A6000 (48 GB) para servir varias instancias; RTX 4090 (24 GB) para FP16 ajustado o cuantizaciones de 8 bits.
- GPU de consumo: previsiblemente ejecutable en RTX 3090/4090 con cuantización de 8 o 4 bits, y en GPUs de 8-12 GB (RTX 3060 12 GB, RTX 4070) con cuantizaciones de 4 bits, sujeto a verificación empírica.
- Opciones de despliegue: llama.cpp, Ollama, servidores compatibles con GGUF, y endpoints de Hugging Face (etiqueta "endpoints_compatible"). vLLM y TGI requerirían pesos en safetensors, no incluidos en el repositorio.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Tohirju/sl-shale | ~8,95B | no disponible | other (gated) | GGUF | Acceso restringido |
| Meta Llama 3.1 8B Instruct | 8,03B | 128K | Llama 3.1 Community | safetensors, GGUF | Abierta con aceptación de términos |
| Mistral 7B Instruct v0.3 | 7,25B | 32K | Apache 2.0 | safetensors, GGUF | Abierta |
| Qwen2.5 7B Instruct | 7,62B | 128K | Apache 2.0 (mayoría de variantes) | safetensors, GGUF | Abierta |

La comparación se limita a parámetros, contexto y licencia: no hay datos de rendimiento de sl-shale que permitan contrastar calidad. Frente a las alternativas citadas, la principal desventaja es la ausencia de documentación y de benchmarks, así como una licencia "other" con acceso restringido que complica la adopción comercial.

## Limitaciones y advertencias

- Ausencia total de model card técnica: no se documentan arquitectura, datos de entrenamiento, tokenizador ni contexto máximo, lo que impide evaluar riesgos de forma rigurosa.
- Riesgo de alucinación desconocido: sin evaluaciones publicadas no puede estimarse la fiabilidad factual del modelo.
- Sesgos desconocidos: al no declararse la composición del corpus ni los idiomas, no es posible anticipar sesgos lingüísticos, culturales o de género.
- Licencia "other" con acceso restringido: los términos no se detallan en la información disponible; es obligatorio revisar el acuerdo antes de cualquier uso, especialmente comercial.
- Idiomas no declarados: no se garantiza un rendimiento aceptable en castellano ni en ningún otro idioma.
- Formato únicamente GGUF: no hay pesos en safetensors, lo que limita el uso con frameworks de alto rendimiento como vLLM o TGI y complica el ajuste fino.
- Sin tracción comunitaria: cero descargas y cero likes en el momento de la consulta, sin issues ni discusiones que permitan contrastar experiencias.
- Fechas de creación y actualización inusuales (2026): conviene verificar la integridad y procedencia del repositorio antes de desplegarlo en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Tohirju/sl-shale
- Perfil del autor: https://huggingface.co/Tohirju
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la información disponible.

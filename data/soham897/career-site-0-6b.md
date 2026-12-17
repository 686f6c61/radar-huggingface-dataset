# soham897/career-site-0.6b

## Resumen

`soham897/career-site-0.6b` es un ajuste fino (LoRA fusionado) de Qwen3-0.6B, publicado por el usuario soham897, orientado a las funciones de IA de una aplicación gratuita de planificación profesional para estudiantes. El modelo cubre tareas conversacionales acotadas: asistente general, personajes de conversación de práctica, entrevistador simulado, reescritura de viñetas de currículum y notas breves de coaching.

Se distribuye exclusivamente como GGUF cuantizado en Q8_0, dividido en cuatro partes para su carga en navegador mediante wllama. Con 596 millones de parámetros, está pensado para inferencia local en cliente, no para despliegue en servidor. La model card indica que se entrenó solo con conversaciones de ejemplo escritas, sin datos reales de estudiantes, y que utiliza ChatML plano sin bloque de razonamiento (sin etiquetas think).

Su relevancia es limitada pero concreta: sirve como ejemplo de ajuste fino de un modelo pequeño para un dominio muy específico y de su empaquetado para ejecución en el navegador. No hay métricas publicadas, descargas ni validaciones independientes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen3-0.6B; detalles no disponibles) |
| Parametros totales | 596.049.920 (aproximadamente 0,6 B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0 (GGUF dividido en cuatro partes) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizacion Q8_0, split en 4 ficheros) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-0.6B, un transformer decoder-only de 0,6 mil millones de parámetros. Sobre esa base se aplicó un ajuste fino con LoRA que posteriormente se fusionó en los pesos, según indica la model card. No se especifican hiperparámetros de entrenamiento, número de tokens, composición del dataset ni si hubo etapas de RLHF o DPO.

La única información de entrenamiento disponible es que se usaron conversaciones de ejemplo escritas para las cinco funciones descritas (asistente, personajes de práctica, entrevistador simulado, reescritura de viñetas de currículum y notas de coaching) y que no se emplearon datos reales de estudiantes. El formato de prompt es ChatML plano, sin bloque de razonamiento, lo que simplifica la integración en un cliente conversacional pero elimina la capacidad de modo pensamiento presente en los Qwen3 originales.

## Capacidades

- Generación de texto conversacional en formato ChatML, orientada a diálogo multi-turno.
- Asistente de planificación profesional para estudiantes.
- Interpretación de personajes de conversación de práctica (role-play).
- Simulación de entrevistador con preguntas y seguimiento.
- Reescritura y ajuste de viñetas de currículum.
- Generación de notas breves de coaching.
- Compatible con endpoints (etiqueta `endpoints_compatible` en el Hub).
- Sin soporte documentado de tool calling, function calling ni agentes multi-paso.
- Sin capacidades de visión, audio ni modo de razonamiento explícito.
- Capacidades multilingües: no disponibles (no se declaran idiomas en el Hub ni en la model card).

## Casos de uso

- Asistente de planificación profesional en navegador: el modelo se carga con wllama en el cliente y responde consultas de estudiantes sobre trayectorias, asignaturas y búsqueda de empleo, evitando enviar datos a un servidor.
- Simulador de entrevistas: los personajes ajustados permiten generar preguntas de entrevista y respuestas de seguimiento en conversaciones multi-turno, con la ventaja de que el estudiante puede practicar sin conexión.
- Conversaciones de práctica de networking: el modelo interpreta roles (reclutador, mentor, compañero) para que el estudiante ensaye presentaciones y respuestas.
- Reescritura de viñetas de currículum: dado un borrador de logro académico o profesional, el modelo produce versiones más concisas y orientadas a resultados, una tarea de transformación de texto corta que encaja con el tamaño del modelo.
- Notas de coaching posteriores a una sesión: resúmenes breves con recomendaciones accionables generados a partir del historial de conversación.
- Prototipado de aplicaciones educativas offline: al ser un GGUF Q8_0 de 0,6 GB dividido en cuatro partes, sirve como base para demos de IA en navegador sin infraestructura de servidor.
- Evaluación de técnicas de ajuste fino: útil como referencia para comparar LoRA fusionado sobre Qwen3-0.6B frente al modelo base en tareas de dominio restringido.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,7-0,9 GB con Q8_0 (0,6 GB de pesos más overhead de contexto y runtime); en F16 serían unos 1,2 GB.
- GPU recomendadas: no requiere GPU dedicada; puede ejecutarse en CPU. En GPU, cualquier tarjeta con 2 GB o más de VRAM es suficiente (GTX 1650, RTX 3050, RTX 4090, A100, H100).
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU de consumo moderna e incluso en iGPU con memoria unificada.
- Opciones de despliegue: llama.cpp, Ollama, wllama (navegador, caso previsto por el autor), servidores compatibles con GGUF; vLLM y TGI no soportan GGUF de forma nativa sin conversión.
- Latencia y throughput estimados: no disponibles; en un portátil con CPU moderna y Q8_0 se espera un orden de decenas de tokens por segundo, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| soham897/career-site-0.6b | 0,6 B | no disponible | Apache 2.0 | GGUF Q8_0 (split) | Ajuste fino de dominio, sin benchmarks |
| Qwen/Qwen3-0.6B | 0,6 B | no disponible en esta ficha | Apache 2.0 | safetensors, GGUF | Modelo base; capacidades generales y modo pensamiento |
| Llama 3.2 1B Instruct | 1,2 B | 128 K (según documentación del autor) | Llama 3.2 Community License | safetensors, GGUF | Mayor tamaño y contexto; licencia con restricciones |
| SmolLM2-360M-Instruct | 0,36 B | no disponible en esta ficha | Apache 2.0 | safetensors, GGUF | Alternativa más pequeña para navegador |

La comparación se limita a datos públicos de los modelos citados; no hay resultados de benchmarks del modelo ajustado que permitan comparar calidad.

## Limitaciones y advertencias

- Sin benchmarks publicados: no hay evidencia cuantitativa de calidad frente al modelo base ni frente a alternativas.
- Riesgo de alucinación alto por tamaño (0,6 B) y por ajuste fino sobre un dominio estrecho; puede inventar información sobre procesos de solicitud, becas o requisitos académicos.
- El ajuste fino puede degradar capacidades generales del Qwen3-0.6B original fuera del dominio de planificación profesional.
- Sin bloque de razonamiento (etiquetas think desactivadas): no apto para tareas que requieran cadena de pensamiento explícita.
- Idiomas no declarados: no hay garantía de calidad multilingüe; probablemente esté optimizado para inglés.
- Longitud de contexto no disponible: no se debe asumir la ventana nativa de Qwen3 sin verificación.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen3-0.6B también es Apache 2.0, por lo que no hay restricciones adicionales conocidas.
- Distribución únicamente en GGUF Q8_0 dividido en cuatro partes: no hay safetensors ni otras cuantizaciones publicadas, lo que limita el ajuste fino posterior y el despliegue en servidores que requieran pesos sin cuantizar.
- Cero descargas y cero likes en el Hub: no hay validación comunitaria ni informes de uso en producción.
- Entrenado solo con conversaciones de ejemplo escritas: el comportamiento en casos límite o con usuarios reales no está verificado.

## Enlaces

- Hugging Face: https://huggingface.co/soham897/career-site-0.6b
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B
- Repositorio de wllama (runtime de navegador mencionado): no disponible en la información proporcionada
- Paper, blog o demo: no disponible en la información proporcionada

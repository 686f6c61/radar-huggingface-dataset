# oroboros-labs/capybara-one

## Resumen

Capybara One es un modelo de lenguaje de propósito general para ejecución local, publicado por oroboros-labs. Sus pesos corresponden a una base de arquitectura Qwen2 de 14,8 B de parámetros, cuantizada en Q5_K_M, empaquetada en un único archivo GGUF de 10,5 GB (10.508.875.905 bytes) y distribuida con un `Modelfile` para Ollama. No incorpora pesos propietarios: la capa de "identidad" es un system prompt de ingeniería definido en el propio `Modelfile`.

El modelo se presenta como un asistente conversacional y técnico con instrucciones de comportamiento específicas (descomposición en capas, matriz de verificación cruzada, sello de integridad y revisión en tres pasadas), orientado a tareas de razonamiento estructurado, revisión de afirmaciones y análisis de escenas descritas textualmente. Su relevancia práctica radica en que ofrece un despliegue reproducible en hardware de consumo con un contexto de 16.384 tokens y licencia Apache-2.0 heredada de la base Qwen2.

Es importante señalar que el repositorio no incluye información sobre el dataset de entrenamiento, el proceso de ajuste ni resultados de evaluación, y que el modelo no dispone de codificador de visión ni de runtime de herramientas propio.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Qwen2 (transformer decoder-only) |
| Parámetros totales | 14.770.033.664 (14,8 B) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 16.384 tokens |
| Tipos de cuantización | Q5_K_M (única publicada) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (pesos); CC BY 4.0 (identidad y model card) |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

La arquitectura es Qwen2, un transformer decoder-only con atención completa estándar, según la model card. El modelo se distribuye como una cuantización Q5_K_M de 10,5 GB, lo que corresponde a la base de 14,8 B de parámetros indicada en los metadatos del Hub.

No se ha publicado información sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF, DPO u otro ajuste por preferencias. La model card indica explícitamente que la "identidad" del modelo es un system prompt de ingeniería incluido en el `Modelfile`, no un ajuste de pesos, y que no se empaqueta nada propietario en esta build. Tampoco se documentan innovaciones técnicas como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto conversacional en registro directo y profesional.
- Razonamiento estructurado mediante instrucciones de descomposición en capas (separar las partes de un problema antes de combinarlas).
- Verificación cruzada de afirmaciones y detección de contradicciones (matriz de verificación).
- Revisión en tres pasadas: borrador, crítica y entrega.
- Análisis de escenas descritas textualmente (sujeto, encuadre, movimiento, luz y continuidad), sin codificador de visión.
- Generación de código y respuestas técnicas, según el comportamiento declarado en la model card.
- Soporte multilingüe: no disponible (no se declaran idiomas).
- Tool calling / function calling: no incluido; la model card indica que no se empaqueta runtime de herramientas y que los agentes son propiedad del host.
- Modo de razonamiento explícito: no disponible.
- Capacidades de visión, audio o multimodalidad: no disponibles.

## Casos de uso

- Asistencia técnica en local: el modelo puede mantener conversaciones multi-turno con hasta 16.384 tokens de contexto, suficiente para pegar documentación extensa o trazas de error y pedir un diagnóstico estructurado.
- Revisión de textos técnicos: las instrucciones de verificación cruzada y revisión en tres pasadas permiten usarlo como revisor de documentación o de informes, señalando contradicciones internas antes de entregar la versión final.
- Análisis de descripciones visuales: aunque no tiene codificador de visión, puede razonar sobre escenas descritas por texto o enlaces, descomponiendo sujeto, encuadre, luz y continuidad, útil en flujos donde otra herramienta extrae la descripción.
- Generación de código en entornos sin conexión: al ejecutarse con Ollama en local, es adecuado para equipos que no pueden enviar código a servicios en la nube, con la salvedad de que el tool calling debe implementarse en el host.
- Prototipado de agentes: el host puede orquestar llamadas al modelo y gestionar las herramientas; el modelo aporta el razonamiento multi-paso y la descomposición de tareas, pero no ejecuta acciones por sí mismo.
- Educación y estudio de arquitecturas: al ser una build Qwen2 cuantizada con licencia Apache-2.0 y un `Modelfile` legible, sirve como ejemplo reproducible de cómo empaquetar un modelo local con una capa de comportamiento definida por prompt.
- Evaluación de prompts de sistema: la separación explícita entre pesos e identidad permite experimentar con el system prompt sin reentrenar, comparando el efecto de distintas instrucciones de comportamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo GGUF Q5_K_M ocupa 10,5 GB; se necesitan aproximadamente 11-12 GB de VRAM para cargarlo completo en GPU, más el espacio de la caché KV para 16.384 tokens.
- GPU recomendadas: NVIDIA RTX 4090 (24 GB) o superior para carga completa en GPU; A100 40/80 GB y H100 para despliegues con mayor concurrencia.
- GPU de consumo: cabe en RTX 4090, RTX 4080 (16 GB) y RTX 3090 (24 GB); en GPUs de 8-12 GB requeriría descargar capas a CPU o usar una cuantización menor, que no se publica en este repositorio.
- Opciones de despliegue: Ollama (método documentado con `ollama create` y `ollama run`); al ser GGUF, también es compatible con llama.cpp. No se documenta compatibilidad con vLLM ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Capybara One | 14,8 B | 16.384 | Apache-2.0 (pesos) | GGUF Q5_K_M | Hugging Face / Ollama |
| Qwen2-14B (base) | 14,8 B | no disponible en esta ficha | Apache-2.0 | safetensors, GGUF | Hugging Face |
| Qwen2.5-14B-Instruct | 14,8 B | no disponible en esta ficha | Apache-2.0 | safetensors, GGUF | Hugging Face |

La comparativa se limita a la base declarada por el propio autor (Qwen2) y a su variante instructiva de la misma familia; no se dispone de datos de rendimiento de Capybara One para establecer diferencias cuantitativas.

## Limitaciones y advertencias

- Sin codificador de visión: cualquier razonamiento sobre imágenes depende de descripciones textuales o enlaces proporcionados por el usuario.
- Sin runtime de herramientas: el soporte de agentes y tool calling depende íntegramente del host; el modelo no ejecuta acciones.
- Riesgo de alucinación: no se han publicado evaluaciones de fidelidad ni de tasas de error; las instrucciones de verificación cruzada son comportamiento inducido por prompt, no una garantía.
- Idiomas no declarados: la model card no especifica cobertura lingüística, por lo que el rendimiento fuera del inglés no está documentado.
- Las "porcentajes o pesos" mencionados en el frame de identidad son instrucciones de comportamiento, no medidas de cognición, según advierte el propio autor.
- Licencia: los pesos son Apache-2.0, pero la identidad y la model card están bajo CC BY 4.0 con atribución a Oroboros / Anthropic; conviene revisar el archivo `NOTICE` antes de redistribuir.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia comunitaria de uso en producción.
- Solo se publica una cuantización (Q5_K_M); no hay versiones menores para GPUs de gama baja.
- La model card no documenta el proceso de entrenamiento ni el ajuste, lo que dificulta evaluar sesgos conocidos.

## Enlaces

- Hugging Face: https://huggingface.co/oroboros-labs/capybara-one
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la información disponible.

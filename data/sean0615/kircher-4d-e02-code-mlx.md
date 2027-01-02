# sean0615/kircher-4d-e02-code-mlx

## Resumen

Kircher-4D (珂雪) es una arquitectura de IA de cubo hiperdimensional disperso 4D con enrutamiento dinámico, desarrollada por Kircher (Sean Chou) dentro de la familia de modelos Chronicle 2.0. Está diseñada específicamente para funcionar en dispositivos de consumo con 16 GB de memoria unificada, como un Apple Silicon Mac mini, activando únicamente el especialista necesario en cada consulta.

El repositorio contiene únicamente los pesos de inferencia y los recortes especialistas en formato MLX, orientados a un programa de vista previa de investigación. El motor de enrutamiento Switchboard, las recetas de entrenamiento y las herramientas de empaquetado cifrado `.sheep` permanecen como componentes propietarios de código cerrado.

La relevancia actual radica en su propuesta de desacoplar la precisión efectiva de la estabilidad de convergencia en modelos de razonamiento, además de demostrar que es posible ejecutar flujos multidisciplinares en hardware de gama consumer sin agotar la memoria. La variante `E02_code` es un recorte especializado en código dentro de esta arquitectura.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cubo hiperdimensional disperso 4D con enrutamiento dinamico (ejes E y K) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Chino (zh), ingles (en) |
| Licencia | kircher-research-preview (research preview, uso comercial restringido) |
| Formato de pesos | MLX (formato nativo de Apple Silicon) |

## Arquitectura y entrenamiento

Kircher-4D se basa en una arquitectura de cubo hiperdimensional disperso 4D combinada con enrutamiento dinámico. El diseño es ortogonal: el eje E realiza enrutamiento discreto de especialistas a nivel macro, mientras que el eje K aplica contracción continua del razonamiento a nivel micro. De este modo, el sistema solo activa el recorte especialista requerido según la consulta, lo que reduce la huella de memoria y permite operar en 16 GB de memoria unificada.

La variante `E02_code` corresponde a un recorte especialista en código obtenido mediante ajuste fino sobre el modelo base Kircher. El informe técnico indica que el ajuste fino de un solo recorte eleva la capacidad en el dominio específico. No se han publicado detalles sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. El motor Switchboard de enrutamiento y las recetas de entrenamiento son de código cerrado.

## Capacidades

- Generación de texto en chino e inglés.
- Especialización en código en la variante `E02_code`.
- Razonamiento de múltiples pasos con contracción del razonamiento (eje K).
- Enrutamiento dinámico entre especialistas a nivel macro (eje E).
- Ejecución en memoria unificada de 16 GB en Apple Silicon.
- Soporte de tool calling / function calling: no disponible.
- Capacidades de visión, audio o agentes: no disponible.

## Casos de uso

- Asistencia de código en local sobre Mac: el recorte `E02_code` permite completar y revisar código directamente en un Mac mini de 16 GB sin depender de la nube, con baja huella de memoria gracias al enrutamiento por especialista.
- Desarrollo en entornos con restricciones de privacidad: al ejecutarse en MLX sobre hardware Apple, el modelo procesa código y documentación sensible sin enviar datos a servicios externos.
- Prototipado rápido de pipelines de generación de texto en Apple Silicon: la integración con `mlx-lm` permite lanzar inferencia con un solo comando para validar ideas antes de escalar.
- Investigación en enrutamiento de especialistas: la arquitectura de ejes E y K sirve como banco de pruebas para estudiar la separación entre precisión efectiva y estabilidad de convergencia en modelos de razonamiento.
- Evaluación de modelos en hardware de gama consumer: el diseño demostrado en 16 GB de memoria unificada permite a equipos de investigación reproducir experimentos en dispositivos cotidianos.
- Aplicaciones bilingües chino-inglés en local: el soporte nativo de ambos idiomas facilita tareas de traducción y generación en contextos donde no hay conexión a internet.

## Benchmarks y rendimiento

Resultados publicados en el informe técnico (3.224 evaluaciones acumuladas, incluyendo GPQA Diamond y Terminal-Bench):

| Modelo / arquitectura | Conjunto de evaluación | Precisión efectiva | Tasa sin analizar | Observación |
|---|---|---|---|---|
| DeepSeek_9B (línea base de razonamiento largo) | n=144, subconjunto de parada temprana | 58,23 % | 45,14 % | Alta precisión, pero casi la mitad no converge limpiamente |
| Base (base de Kircher) | v2 completo (max_tokens=9999) | 36,36 % | Baja (estable) | Convergencia fiable, adecuada como base de enrutamiento |
| E02_code (recorte de código de Kircher) | v2 completo (max_tokens=9999) | 38,89 % | Media (72 sin analizar) | El ajuste fino de un solo recorte eleva la capacidad en el dominio |

Nota sobre la integridad del pipeline: el truncado a 512 tokens (v1) produjo una tasa de falsos sin analizar del 37,37 % debido a la interrupción de las salidas. Las comparaciones principales usan el pipeline v2 completo con max_tokens=9999.

No se han publicado resultados de MMLU, HumanEval, GSM8K ni de otros benchmarks estándar en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible; el diseño apunta a 16 GB de memoria unificada en Apple Silicon.
- GPU recomendadas: Apple Silicon (Mac mini con 16 GB de memoria unificada); no se indica compatibilidad con GPU NVIDIA.
- GPU consumer: diseñado para Apple Silicon de 16 GB; no hay datos sobre otras GPU consumer.
- Opciones de despliegue: MLX-LM (`mlx-lm`); no se indica soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Precisión efectiva | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kircher-4D E02_code | no disponible | no disponible | 38,89 % (v2, evaluación interna) | kircher-research-preview | Pesos MLX en vista previa de investigación |
| Kircher-4D Base | no disponible | no disponible | 36,36 % (v2, evaluación interna) | kircher-research-preview | Pesos MLX en vista previa de investigación |
| DeepSeek_9B | 9B (según referencia del informe) | no disponible | 58,23 % (n=144, subconjunto) | no disponible en la información | no disponible en la información |

La comparación directa con modelos estándar equivalentes no está disponible, ya que el informe solo ofrece la referencia a DeepSeek_9B como línea base de razonamiento largo en un subconjunto de evaluación.

## Limitaciones y advertencias

- Los benchmarks publicados provienen de evaluaciones internas propias y no de suites estándar externas (MMLU, HumanEval, GSM8K no están reportados).
- Los recortes de evaluación no son homogéneos: DeepSeek_9B se midió en un subconjunto de 144 preguntas, mientras que Kircher se midió en el volumen completo con max_tokens=9999.
- Tasa sin analizar del 72 en `E02_code`: una parte de las salidas no converge en el formato esperado.
- El motor de enrutamiento Switchboard, las recetas de entrenamiento y el empaquetado `.sheep` son de código cerrado, lo que limita la reproducibilidad completa.
- Licencia `kircher-research-preview`: uso comercial restringido; conviene revisar los términos antes de desplegar en producción.
- Idiomas limitados a chino e inglés; el rendimiento en castellano no está documentado.
- Riesgo de alucinación no cuantificado en la información disponible.
- No se dispone de datos sobre sesgos, longitud de contexto máxima ni cuantizaciones soportadas.

## Enlaces

- Hugging Face: https://huggingface.co/sean0615/kircher-4d-e02-code-mlx
- Informe técnico (Zenodo): https://zenodo.org/records/25839376
- DOI: 10.5281/zenodo.25839376

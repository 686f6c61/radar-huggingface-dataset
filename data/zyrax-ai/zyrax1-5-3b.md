# Zyrax-ai/ZYRAX1.5-3B

## Resumen

ZYRAX1.5-3B es un modelo de lenguaje publicado por Zyrax-ai en Hugging Face bajo licencia Apache 2.0. El nombre indica un tamaño de 3.000 millones de parámetros, lo que lo sitúa en la categoría de modelos pequeños, aptos para inferencia en hardware de consumo. La model card publicada es mínima: solo contiene la declaración de licencia, sin descripción de arquitectura, datos de entrenamiento, idiomas ni capacidades.

El modelo se publicó el 14 de diciembre de 2026 y, en el momento de redactar esta ficha, no registra descargas ni "likes" en el repositorio. No hay información pública sobre pipeline, idiomas soportados, benchmarks ni método de entrenamiento. Esta ficha documenta lo que se puede verificar y marca explícitamente como "no disponible" todo lo que no consta en la información proporcionada.

Su relevancia potencial radica en la licencia permisiva (Apache 2.0) y el tamaño reducido, que facilitan el despliegue local y el ajuste fino. No obstante, la ausencia de documentación técnica impide evaluar su calidad real sin pruebas propias.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parámetros totales | 3B (según el nombre del modelo; no confirmado en la model card) |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | no disponible |

## Arquitectura y entrenamiento

No se ha publicado información sobre la arquitectura del modelo. El nombre sugiere un transformer decoder-only de aproximadamente 3.000 millones de parámetros, pero no hay confirmación en la model card ni detalles sobre si emplea atención estándar, atención lineal, arquitectura híbrida o mezcla de expertos.

Tampoco consta el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de alineación como RLHF, DPO o instrucción supervisada. No hay información sobre innovaciones técnicas como decodificación especulativa, ventanas de contexto extendidas o modos de razonamiento.

## Capacidades

No hay información publicada sobre las capacidades del modelo. No consta que soporte:

- Generación de texto, razonamiento, código o matemáticas
- Tool calling o function calling
- Uso como agente o razonamiento multi-paso
- Capacidades multilingües
- Modo de razonamiento extendido, visión o audio

Cualquier afirmación sobre estas capacidades requeriría evaluación empírica por parte del usuario.

## Casos de uso

Dado que no hay documentación sobre capacidades, los casos de uso solo pueden plantearse como hipótesis basadas en el tamaño (3B) y la licencia Apache 2.0:

- **Despliegue local en portátil o estación de trabajo**: un modelo de 3B en cuantización de 4 bits ocupa aproximadamente 2 GB de VRAM, lo que permite ejecutarlo en GPUs de consumo como una RTX 3060 o incluso en CPU con llama.cpp. Adecuado para prototipos y pruebas sin conexión.
- **Ajuste fino con recursos limitados**: el tamaño reducido y la licencia permisiva facilitan el fine-tuning con LoRA en una única GPU de 16-24 GB para tareas específicas de dominio.
- **Generación de texto en aplicaciones embebidas**: puede integrarse en herramientas de escritorio o aplicaciones móviles con requisitos de memoria bajos, siempre que se valide su calidad mediante pruebas propias.
- **Filtrado y clasificación de texto**: modelos de 3B suelen emplearse para tareas de clasificación, extracción de entidades o moderación de contenido con latencia baja.
- **Asistente de autocompletado en editores**: por su tamaño, puede ofrecer respuestas rápidas en entornos de desarrollo local, aunque la calidad real está por verificar.
- **Base para experimentación académica**: la licencia Apache 2.0 permite usar el modelo como punto de partida en investigación sin restricciones comerciales, siempre que se documente su comportamiento mediante evaluación propia.

En todos los casos, la idoneidad real depende de evaluaciones que el autor no ha publicado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- **VRAM estimada para inferencia**: para un modelo de 3B, aproximadamente 6 GB en FP16, unos 3 GB en cuantización de 8 bits y unos 2 GB en 4 bits. Son estimaciones basadas en el tamaño nominal, no en datos del autor.
- **GPU recomendadas**: no disponible en la documentación. Por tamaño, cabría en GPUs de consumo como RTX 3060, RTX 4060, RTX 4090 o Apple Silicon con 8 GB o más de memoria unificada.
- **Cabe en consumer GPU**: previsiblemente sí, en cuantizaciones de 4 y 8 bits, aunque no está confirmado.
- **Opciones de despliegue**: no disponible. No consta que existan pesos en GGUF, safetensors ni integración con vLLM, llama.cpp, Ollama o TGI.
- **Latencia y throughput estimados**: no disponible.

## Comparativa con modelos similares

No disponible. No hay datos de rendimiento del modelo que permitan una comparación rigurosa con alternativas de la misma categoría (por ejemplo, otros modelos de 3B como Llama 3.2 3B o Qwen2.5 3B). La comparación solo podría hacerse por tamaño y licencia:

| Modelo | Parámetros | Contexto | Licencia | Documentación |
|---|---|---|---|---|
| ZYRAX1.5-3B | 3B (según nombre) | no disponible | Apache 2.0 | Mínima |
| Alternativas de 3B | 3B | Variable | Variable | No aplica |

No se dispone de información suficiente para establecer comparaciones de rendimiento.

## Limitaciones y advertencias

- **Documentación inexistente**: la model card solo contiene la licencia. No hay información sobre arquitectura, entrenamiento, idiomas ni contexto, lo que impide evaluar el modelo antes de usarlo.
- **Sesgos desconocidos**: al no publicarse datos de entrenamiento, no se pueden identificar sesgos conocidos.
- **Riesgo de alucinación**: no evaluado. Sin benchmarks ni pruebas publicadas, el riesgo es desconocido.
- **Limitaciones de contexto e idioma**: no disponible.
- **Licencia**: Apache 2.0 permite uso comercial, modificación y redistribución con atribución, sin restricciones adicionales conocidas.
- **Caveat para producción**: no se recomienda su uso en producción sin una evaluación propia exhaustiva, dado que no hay evidencia pública de calidad, estabilidad ni seguridad.
- **Repositorio sin actividad**: cero descargas y cero "likes" en el momento de la consulta; no hay señales de mantenimiento ni comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/Zyrax-ai/ZYRAX1.5-3B

No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la información disponible.

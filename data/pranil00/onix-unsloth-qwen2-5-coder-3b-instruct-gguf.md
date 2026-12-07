# pranil00/ONIX-unsloth-Qwen2.5-Coder-3B-Instruct-GGUF

## Resumen

ONIX-unsloth-Qwen2.5-Coder-3B-Instruct-GGUF es una cuantización en formato GGUF del modelo Qwen2.5-Coder-3B-Instruct, publicado por el usuario pranil00 bajo la etiqueta "ONIX Community". El modelo base es la versión Instruct del Qwen2.5-Coder de 3B parámetros, distribuida originalmente por Unsloth, que a su vez deriva del Qwen2.5-Coder desarrollado por el equipo Qwen de Alibaba. Este repositorio concreto ofrece los pesos cuantizados en Q5_K_M, con un tamaño de 2,07 GB, pensados para inferencia local eficiente en hardware de consumo.

La relevancia de esta ficha reside en que empaqueta un modelo de código compacto y con licencia Apache 2.0 en un formato listo para ejecutarse con llama.cpp u Ollama en equipos modestos, sin necesidad de GPU de gama alta. El modelo base cuenta con 3.085.938.688 parámetros totales (según los safetensors del modelo original) y está orientado a generación de texto y código conversacional.

No obstante, la información publicada por el autor es muy escasa: no se documentan idiomas soportados, benchmarks, detalles de entrenamiento ni innovaciones técnicas específicas de esta cuantización más allá del proceso de conversión verificado con llama.cpp en Apple Silicon Metal. Esta ficha refleja únicamente lo disponible y marca como "no disponible" todo aquello que el autor no ha declarado.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada del modelo base Qwen2.5-Coder-3B-Instruct; detalles no disponibles en la model card) |
| Parámetros totales | 3.085.938.688 |
| Parámetros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la model card (el modelo base Qwen2.5-Coder-3B-Instruct soporta hasta 32.768 tokens según la familia Qwen2.5, pero no se confirma en este repositorio) |
| Tipos de cuantización | Q5_K_M (única variante publicada en este repo) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (archivo `unsloth-Qwen2.5-Coder-3B-Instruct-Q5_K_M.gguf`, 2,07 GB) |

## Arquitectura y entrenamiento

La arquitectura corresponde a la del modelo base Qwen2.5-Coder-3B-Instruct, un transformer decoder-only denso de aproximadamente 3.086 millones de parámetros. El autor de esta cuantización no aporta detalles sobre la composición del dataset de entrenamiento, el número de tokens utilizados, ni si hubo fases de RLHF o DPO en el modelo original. Tampoco se documentan innovaciones técnicas específicas de la conversión a GGUF más allá de la verificación de la conversión de tensores mediante llama.cpp, realizada según el autor en Apple Silicon con Metal.

El único dato técnico diferencial de este repositorio es el proceso de cuantización: los pesos se han convertido al formato Q5_K_M, una cuantización de 5 bits con mezcla de precisión (K-quants) que reduce el tamaño a 2,07 GB manteniendo un equilibrio entre fidelidad y eficiencia. No se especifica el método exacto de calibración ni el conjunto de datos de calibración empleado.

## Capacidades

- Generación de texto conversacional en formato instruct (etiquetas de chat del modelo base Qwen2.5).
- Generación y asistencia en código, heredada del modelo base Qwen2.5-Coder.
- Razonamiento y respuesta a instrucciones en modo multi-turno, según el formato conversacional del modelo base.
- Compatibilidad con endpoints (tag `endpoints_compatible`) para despliegue como servicio de generación de texto.
- Ejecución local mediante llama.cpp y Ollama, tal como documenta el autor.
- Soporte de tool calling / function calling: no confirmado en la model card de esta cuantización (el modelo base Qwen2.5-Coder sí lo soporta, pero no se declara aquí).
- Capacidades multilingües: no disponibles.
- Modo thinking, visión o audio: no disponibles.

## Casos de uso

- Asistente de código en local para desarrolladores con equipos modestos: el archivo Q5_K_M de 2,07 GB puede cargarse con llama.cpp u Ollama en portátiles sin GPU dedicada, ofreciendo autocompletado y explicación de fragmentos de código sin enviar datos a la nube.
- Prototipado rápido de aplicaciones de generación de texto: al ser compatible con endpoints y con el pipeline `text-generation`, puede integrarse en un servicio HTTP local para pruebas de concepto de chatbots o asistentes.
- Entornos con requisitos de privacidad: al ejecutarse íntegramente en local, permite procesar código y texto sensible sin salida a servicios externos, adecuado para auditorías internas o documentación confidencial.
- Educación y experimentación: su reducido tamaño y licencia Apache 2.0 lo hacen apropiado para laboratorios docentes donde se enseña cuantización, inferencia local y despliegue de modelos.
- Automatización de tareas de documentación técnica: generación de comentarios de código, resúmenes de funciones o borradores de README en pipelines ligeros ejecutados en CPU.
- Evaluación comparativa de cuantizaciones: sirve como referencia práctica para medir la pérdida de calidad de Q5_K_M frente a los pesos originales en tareas de código, en un contexto de investigación sobre cuantización.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2,5-3 GB con el archivo Q5_K_M de 2,07 GB, incluyendo overhead de contexto y caché KV (estimación orientativa; no declarada por el autor).
- GPU recomendadas: no especificadas por el autor. Por tamaño, cabe en GPU de consumo como RTX 3060 12 GB, RTX 4060, RTX 4070 y superiores; también puede ejecutarse en CPU.
- Cabe en GPU de consumo: sí, con holgura en modelos con 6 GB o más de VRAM.
- Opciones de despliegue: llama.cpp (`llama-cli`) y Ollama (`ollama run`), documentados por el autor; también sería compatible con otros runners GGUF como llama-cpp-python, aunque no se confirma en la model card.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| ONIX-unsloth-Qwen2.5-Coder-3B-Instruct-GGUF (Q5_K_M) | 3,09 B | No disponible | Apache 2.0 | GGUF | Hugging Face (0 descargas, 0 likes en el momento de la consulta) |
| Qwen2.5-Coder-3B-Instruct (original) | 3,09 B | Hasta 32.768 tokens (familia Qwen2.5) | Apache 2.0 | Safetensors | Hugging Face (oficial Qwen) |
| unsloth/Qwen2.5-Coder-3B-Instruct | 3,09 B | Hasta 32.768 tokens (familia Qwen2.5) | Apache 2.0 | Safetensors | Hugging Face (Unsloth) |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada; la comparación se limita a parámetros, licencia y formato.

## Limitaciones y advertencias

- Información muy escasa: la model card no documenta idiomas, benchmarks, dataset de entrenamiento ni limitaciones conocidas.
- Repositorio sin tracción: 0 descargas y 0 likes en el momento de la consulta, lo que reduce la validación comunitaria y el soporte.
- Riesgo de alucinación: inherente a los modelos de 3B parámetros; no se han publicado evaluaciones de fidelidad en esta cuantización.
- Posible pérdida de calidad por cuantización: Q5_K_M introduce degradación respecto a los pesos originales en precisión completa, especialmente en tareas de código complejo; no cuantificada por el autor.
- Contexto no confirmado: aunque el modelo base soporta ventanas largas, la model card de esta cuantización no declara la longitud de contexto efectiva.
- Idiomas no declarados: no se puede garantizar un rendimiento multilingüe adecuado sin datos del autor.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar las condiciones del modelo base y de Unsloth por si hubiera restricciones adicionales no reflejadas aquí.
- Autor no verificado como organización oficial: "ONIX Community" no aparece como entidad reconocida en la información disponible; tratar la procedencia con cautela en producción.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/pranil00/ONIX-unsloth-Qwen2.5-Coder-3B-Instruct-GGUF
- Modelo base (Unsloth): https://huggingface.co/unsloth/Qwen2.5-Coder-3B-Instruct
- Documentación de llama.cpp (referenciada en la model card): no se incluye URL explícita en la información disponible.
- Documentación de Ollama (referenciada en la model card): no se incluye URL explícita en la información disponible.

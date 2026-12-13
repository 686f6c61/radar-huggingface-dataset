# patrickamadeus/alfworld_Llama-3.2-3B_ILlong_bs16_IL.1000.8953

## Resumen

El modelo `alfworld_Llama-3.2-3B_ILlong_bs16_IL.1000.8953` es un ajuste fino (fine-tuning) del modelo base `meta-llama/Llama-3.2-3B-Instruct`, publicado por el usuario de Hugging Face `patrickamadeus`. Se trata de un checkpoint intermedio extraído en el paso 1.000 de un entrenamiento programado para 8.953 pasos, dentro de una ejecución denominada `srralfillong` con la rama `IL` (probablemente "imitation learning") del repositorio `github.com/patrickamadeus/imagined-experience`. El nombre del modelo sugiere que el entrenamiento se ha realizado sobre el entorno ALFWorld, un benchmark de tareas de agente en mundos de texto.

Por tanto, no es un modelo de propósito general nuevo, sino un artefacto de investigación: un checkpoint parcial de un experimento de aprendizaje por imitación orientado a agentes que operan en entornos textuales. Su relevancia es limitada para producción, pero puede ser útil para reproducir experimentos, analizar la evolución del entrenamiento o estudiar el comportamiento intermedio de un modelo de 3.600 millones de parámetros en tareas de planificación y manipulación de objetos descritas en lenguaje natural.

La información pública es muy escasa: no hay model card descriptiva, no se detallan datos de entrenamiento, hiperparámetros (salvo el tamaño de batch 16 implícito en el nombre), composición del dataset ni resultados de evaluación. Todo lo que se sabe del modelo deriva del nombre del repositorio, del modelo base declarado y de la breve nota del README.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Llama-3.2-3B-Instruct) |
| Parametros totales | 3.606.752.256 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible (el modelo base soporta hasta 128.000 tokens, pero no se confirma que se conserve tras el ajuste) |
| Tipos de cuantizacion | No disponible (solo se publican pesos en safetensors; no hay GGUF ni cuantizaciones oficiales) |
| Idiomas soportados | No disponible |
| Licencia | llama3.2 (Llama 3.2 Community License) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Llama-3.2-3B-Instruct: un transformer decoder-only denso con 3.600 millones de parámetros, atención con RoPE, normalización RMSNorm y activación SwiGLU. El modelo ha sido ajustado mediante un proceso de aprendizaje por imitación (IL, por las siglas del nombre) sobre trayectorias del entorno ALFWorld, según se deduce del nombre del run y del repositorio `imagined-experience`. El entrenamiento se realizó con un tamaño de batch de 16 y una programación de 8.953 pasos, de los cuales este checkpoint corresponde al paso 1.000, es decir, aproximadamente el 11 % del total.

No se dispone de información sobre el número de tokens de entrenamiento, la composición exacta del dataset, si hubo RLHF, DPO u otras fases de alineamiento adicionales, ni sobre innovaciones técnicas específicas (decodificación especulativa, atención lineal, etc.). El README indica que los estados del optimizador no se publican y que el directorio `resume/` contiene la configuración exacta de entrenamiento, los hashes del dataset y el commit de git, pero no se detalla su contenido en la información disponible.

## Capacidades

- Generación de texto y razonamiento en lenguaje natural, heredados del modelo base Llama-3.2-3B-Instruct.
- Ejecución de tareas de agente en entornos textuales, presumiblemente ALFWorld, dado el nombre del modelo y del run.
- Planificación multi-paso y manipulación de objetos descritos en texto (capacidad inferida del dominio de entrenamiento, no confirmada con evaluaciones).
- Soporte de tool calling y function calling: no confirmado tras el ajuste; el modelo base lo soporta, pero el fine-tuning puede haber alterado esta capacidad.
- Capacidades multilingües: no disponibles; el modelo base es multilingüe, pero no se especifica si el ajuste conserva este comportamiento.
- Modo "thinking" o etiquetas think: no disponible.
- Visión y audio: no soportados (el modelo base es solo texto).

## Casos de uso

- Reproducción de experimentos de investigación: el checkpoint permite reproducir el estado del entrenamiento en el paso 1.000 y comparar con checkpoints posteriores para estudiar la dinámica de aprendizaje por imitación en ALFWorld.
- Análisis de la evolución del entrenamiento: al ser un checkpoint intermedio, sirve para trazar curvas de aprendizaje y detectar cuándo el modelo empieza a adquirir habilidades de planificación.
- Evaluación de agentes en entornos textuales: se puede desplegar como política de un agente en ALFWorld para medir tasas de éxito parciales antes de completar el entrenamiento.
- Estudio de olvido catastrófico: comparar las capacidades generales del modelo base con las de este checkpoint permite cuantificar cuánto se degradan las habilidades originales tras el ajuste por imitación.
- Generación de trayectorias sintéticas: el modelo puede producir secuencias de acciones en formato textual que sirvan como datos adicionales para otros experimentos de imitación.
- Docencia y formación: útil como ejemplo práctico de fine-tuning de un modelo de 3B en tareas de agente, con un coste computacional moderado y pesos disponibles públicamente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16: aproximadamente 7,2 GB solo para los pesos, más overhead de activaciones y caché KV; en la práctica se recomiendan 10-12 GB.
- VRAM estimada en cuantización de 8 bits: alrededor de 4 GB; en 4 bits, alrededor de 2,5 GB (aunque no se publican cuantizaciones oficiales, se pueden generar con herramientas estándar).
- GPU recomendadas: NVIDIA A100, H100 o L40S para despliegue en producción; RTX 4090, RTX 3090 o RTX 4080 para uso en consumer.
- Cabe en GPU de consumo: sí, en tarjetas con al menos 8 GB de VRAM en FP16 (por ejemplo, RTX 3060 Ti, RTX 4060 Ti, RTX 3070) y en 4-6 GB si se cuantiza.
- Opciones de despliegue: vLLM, TGI, llama.cpp, Ollama y transformers con `device_map="auto"`.
- Latencia y throughput estimados: no disponibles; dependerán del hardware y del backend, pero para un modelo de 3B en una RTX 4090 se puede esperar un throughput del orden de decenas de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| `patrickamadeus/alfworld_Llama-3.2-3B_ILlong_bs16_IL.1000.8953` | 3,6 B | No disponible | llama3.2 | Hugging Face (0 descargas) | Checkpoint intermedio de un fine-tuning en ALFWorld |
| `meta-llama/Llama-3.2-3B-Instruct` | 3,2 B | 128.000 tokens | llama3.2 | Hugging Face (ampliamente usado) | Modelo base, instruido y alineado |
| `Qwen/Qwen2.5-3B-Instruct` | 3,1 B | 32.768 tokens | Apache 2.0 | Hugging Face | Alternativa de propósito general con licencia permisiva |
| `microsoft/Phi-3-mini-4k-instruct` | 3,8 B | 4.096 tokens | MIT | Hugging Face | Modelo pequeño orientado a razonamiento y código |

La comparación directa con estos modelos no es del todo justa, ya que el checkpoint de `patrickamadeus` es un artefacto de investigación parcial y no un modelo final. Para uso en producción, el modelo base o alternativas como Qwen2.5-3B-Instruct ofrecen garantías mucho mayores.

## Limitaciones y advertencias

- Checkpoint intermedio: solo se han completado 1.000 de 8.953 pasos, por lo que el modelo probablemente no ha convergido y su rendimiento en ALFWorld será inferior al de un modelo completamente entrenado.
- Ausencia de evaluación: no hay benchmarks publicados, ni métricas de tasa de éxito en ALFWorld, ni comparaciones con el modelo base.
- Riesgo de olvido catastrófico: el ajuste por imitación en un dominio estrecho puede degradar las capacidades generales de generación, razonamiento y tool calling del modelo base.
- Sesgos: no se han documentado sesgos específicos, pero al heredar el modelo base Llama-3.2-3B-Instruct, arrastra los sesgos conocidos de este.
- Riesgo de alucinación: presente, como en cualquier modelo de lenguaje; en tareas de agente puede manifestarse como acciones inválidas o inexistentes en el entorno.
- Restricciones de licencia: la licencia llama3.2 impone condiciones de uso comercial (incluida la obligación de incluir el aviso "Built with Llama" y restricciones para empresas con más de 700 millones de usuarios mensuales).
- Idiomas: no se especifica qué idiomas conserva tras el ajuste; es probable que el entrenamiento en ALFWorld (en inglés) haya sesgado el modelo hacia el inglés.
- Uso en producción: no recomendado sin una evaluación exhaustiva previa, dado que es un artefacto de investigación sin documentación de calidad.

## Enlaces

- Hugging Face: https://huggingface.co/patrickamadeus/alfworld_Llama-3.2-3B_ILlong_bs16_IL.1000.8953
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Repositorio del proyecto: https://github.com/patrickamadeus/imagined-experience
- ALFWorld (benchmark): https://alfworld.github.io/
- Licencia Llama 3.2: https://www.llama.com/llama3_2/license/

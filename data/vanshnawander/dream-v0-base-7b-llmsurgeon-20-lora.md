# vanshnawander/Dream-v0-Base-7B-LLMSurgeon-20-LoRA

## Resumen

`vanshnawander/Dream-v0-Base-7B-LLMSurgeon-20-LoRA` es un adaptador LoRA (ya fusionado en el checkpoint base) entrenado sobre la variante podada con LLM Surgeon del modelo Dream-v0-Base-7B, un modelo de difusión para generación de texto desarrollado originalmente por el equipo de Dream (proyecto de difusión discreta para lenguaje). El autor del repositorio, `vanshnawander`, aplica una secuencia de ajuste fino LoRA sobre dos conjuntos de datos en orden (WikiText-2 y después C4) con el objetivo de recuperar calidad tras el proceso de poda estructural.

El interés técnico del artefacto reside en la combinación de tres técnicas poco habituales juntas: poda estructurada de filas y columnas (LLM Surgeon), ajuste con LoRA y enmascarado de los factores LoRA para que las filas y columnas podadas permanezcan exactamente a cero, de modo que la estructura dispersa inducida por la poda no se degrade durante el reentrenamiento. El resultado es un checkpoint de aproximadamente 15,4 GB en formato safetensors, con código personalizado (`trust_remote_code=True`) y sin métricas de benchmark publicadas en la información disponible.

Se trata de un artefacto de investigación con 0 descargas y 0 likes en el momento de la consulta, sin licencia ni idiomas declarados en los metadatos, por lo que su uso en producción requeriría verificar primero la licencia del modelo base y validar el comportamiento real del checkpoint.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de difusión para texto (Dream) con poda estructural LLM Surgeon y adaptador LoRA fusionado; requiere `trust_remote_code=True` |
| Parametros totales | No disponible (el nombre del repo indica 7B, pero el recuento no está verificado) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponibles (solo se publican pesos safetensors; no se indica GGUF ni cuantizaciones precalculadas) |
| Idiomas soportados | No disponibles |
| Licencia | No disponible |
| Formato de pesos | safetensors (tamaño del repo: 15,4 GB) |

## Arquitectura y entrenamiento

El modelo base pertenece a la familia Dream, que genera texto mediante un proceso de difusión discreta sobre tokens en lugar de la decodificación autorregresiva clásica. Sobre ese base se aplicó una poda estructural con LLM Surgeon, que elimina filas y columnas de las matrices de pesos según su importancia, reduciendo la huella del modelo. El checkpoint aquí publicado corresponde a la variante podada `Dream-v0-Base-7B-LLMSurgeon-20` (el sufijo "20" suele indicar el porcentaje de poda, aunque no se confirma en la model card).

El entrenamiento posterior consiste en un ajuste fino secuencial con LoRA sobre dos conjuntos de datos en orden: primero WikiText-2 y después C4. Los factores LoRA se enmascararon de forma que las filas y columnas eliminadas por la poda permanecen exactamente a cero, preservando la estructura dispersa. Los adaptadores intermedios y finales se guardan en el directorio `adapters/`, y la configuración y las revisiones de origen se documentan en `finetune_manifest.json`. Según la model card, la verificación de recarga y de forward pass fue satisfactoria. No se especifican hiperparámetros de LoRA (rango, alpha, módulos objetivo), número de tokens de entrenamiento ni si hubo fases de RLHF o DPO.

## Capacidades

- Generación de texto mediante difusión discreta (no autorregresiva), heredada del modelo base Dream.
- Ajuste específico sobre dominios de WikiText-2 y C4, orientado a texto enciclopédico y web en inglés.
- Capacidad de cargarse con `transformers.AutoModel.from_pretrained(..., trust_remote_code=True)`.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponibles (no se declaran idiomas).
- Modo de razonamiento explícito (etiquetas think), visión o audio: no disponible.

## Casos de uso

- Investigación sobre poda y recuperación de calidad: el checkpoint sirve para estudiar si el ajuste LoRA enmascarado recupera la pérdida de perplejidad introducida por LLM Surgeon en un modelo de difusión, comparando el adaptador intermedio (WikiText-2) con el final (WikiText-2 → C4).
- Reproducción de experimentos de destilación de estructura dispersa: al conservar los factores LoRA enmascarados, permite analizar cómo evoluciona la máscara de poda durante el reentrenamiento y validar que las filas y columnas podadas siguen siendo exactamente cero.
- Evaluación comparativa de modelos de difusión para lenguaje: puede emplearse como punto de partida para medir perplejidad y calidad generativa frente al Dream-v0-Base-7B sin podar en tareas de lenguaje estándar (WikiText-2, C4).
- Estudio de eficiencia de despliegue: un checkpoint podado de ~15,4 GB en safetensors permite medir ahorro real de VRAM y latencia frente al modelo original, siempre que se valide primero la licencia del base.
- Base para adaptadores LoRA adicionales: al tratarse de un modelo ya fusionado y con estructura dispersa, puede servir como punto de partida para nuevos ajustes LoRA en dominios concretos, manteniendo el enmascarado de filas y columnas podadas.
- Experimentos académicos de generación no autorregresiva: útil para comparar la calidad de muestras de difusión discreta frente a modelos autorregresivos de tamaño similar en tareas de continuación de texto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente que las puntuaciones de benchmark se publican por separado, pero no se enlazan ni se incluyen en el repositorio.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma verificada. El tamaño del repo es de 15,4 GB en safetensors; como referencia orientativa, un checkpoint de ese tamaño en fp16 requeriría del orden de 16-18 GB de VRAM solo para pesos, más memoria para activaciones y caché, aunque el recuento de parámetros no está verificado y no debe inferirse de él.
- GPU recomendadas: no disponibles en la información proporcionada. Por el tamaño del repo, cabría esperar viabilidad en GPU de 24 GB o superiores (RTX 4090, A6000) y en A100/H100 para mayor margen, pero no hay datos confirmados.
- Compatibilidad con GPU de consumo: no confirmada; dependería de la cuantización, que no se ofrece en el repositorio.
- Opciones de despliegue: carga mediante `transformers` con `trust_remote_code=True`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI; al ser un modelo de difusión con código personalizado, el soporte en esos motores no está garantizado.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Dream-v0-Base-7B-LLMSurgeon-20-LoRA (este) | No verificado (~7B por nombre) | No disponible | Difusión + poda LLM Surgeon + LoRA fusionado | No disponible | Hugging Face, 0 descargas |
| Dream-v0-Base-7B (modelo base) | No disponible en la información | No disponible | Difusión discreta para texto | No disponible | Referenciado como base |
| Dream-v0-Base-7B-LLMSurgeon-20 | No disponible en la información | No disponible | Difusión + poda LLM Surgeon sin LoRA | No disponible | Referenciado como base del adaptador |

No se dispone de datos suficientes para comparar parámetros, contexto ni rendimiento con alternativas de la misma categoría (otros modelos de difusión para texto o modelos autorregresivos de 7B). Cualquier comparación numérica sería especulativa.

## Limitaciones y advertencias

- Licencia no declarada: no se especifica licencia en los metadatos ni en la model card, lo que impide confirmar si el uso comercial está permitido; además, la licencia del modelo base Dream debe verificarse por separado.
- Sin métricas publicadas: no hay benchmarks ni evaluaciones de calidad en la información disponible, por lo que no se puede afirmar que el ajuste LoRA recupere el rendimiento perdido por la poda.
- Recuento de parámetros no verificado: el nombre sugiere 7B y el sufijo "20" podría indicar un 20 % de poda, pero son inferencias no confirmadas; no deben usarse para estimar VRAM.
- Requiere código personalizado: la carga exige `trust_remote_code=True`, lo que implica ejecutar código del repositorio y revisar su procedencia antes de usarlo en entornos de producción.
- Idiomas no declarados: no se confirma el soporte multilingüe; el entrenamiento LoRA se realizó sobre WikiText-2 y C4, ambos predominantemente en inglés.
- Riesgo de alucinación: no evaluado; los modelos de difusión para texto pueden presentar modos de fallo distintos a los autorregresivos (muestras incoherentes o repetitivas según el número de pasos de difusión), sin datos disponibles aquí.
- Artefacto de investigación: 0 descargas y 0 likes, sin pipeline declarado, lo que sugiere un uso experimental y no validado en producción.
- Sesgos: no documentados en la información proporcionada.

## Enlaces

- Hugging Face: https://huggingface.co/vanshnawander/Dream-v0-Base-7B-LLMSurgeon-20-LoRA
- Modelo base del adaptador: https://huggingface.co/vanshnawander/Dream-v0-Base-7B-LLMSurgeon-20

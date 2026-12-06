# patrickamadeus/webshop_Llama-3.2-3B_MemoSimInv_bs4_ILSR.1000.5062

## Resumen

webshop_Llama-3.2-3B_MemoSimInv_bs4_ILSR.1000.5062 es un checkpoint de ajuste fino (fine-tuning) del modelo meta-llama/Llama-3.2-3B-Instruct, publicado por el usuario patrickamadeus. Se trata de un artefacto de investigación: los pesos corresponden al paso 1.000 de un entrenamiento planificado de 5.062 pasos, dentro de una ejecución identificada como srrwsmemoqinv, con la variante (arm) MemoSimInv y la rama repro/srreal del repositorio github.com/patrickamadeus/imagined-experience. El nombre sugiere un entrenamiento orientado a tareas de tipo WebShop (agente de compras web) con batch size 4 y algún esquema de aprendizaje por refuerzo o supervisado (ILSR).

El modelo hereda la arquitectura y el tamaño del Llama 3.2 3B Instruct de Meta: un transformer denso de 3.212.749.824 parámetros. No se aporta información sobre el dataset de ajuste, los hiperparámetros ni los resultados obtenidos, más allá de la referencia al repositorio de entrenamiento. La model card es explícitamente mínima y solo incluye pesos, no el estado del optimizador.

Su relevancia es limitada fuera del contexto de reproducción de experimentos: se trata de un checkpoint intermedio (paso 1.000 de 5.062), sin métricas publicadas, con cero descargas y cero likes en el momento de la consulta. Resulta útil únicamente para quien quiera inspeccionar o reproducir el pipeline del autor, no como modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (hereda la de Llama 3.2 3B Instruct) |
| Parametros totales | 3.212.749.824 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base soporta 128.000 tokens; el ajuste no documenta cambios) |
| Tipos de cuantizacion | no disponible (solo se publican pesos en safetensors; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | no disponible (heredados del modelo base, sin documentar en esta ficha) |
| Licencia | llama3.2 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Llama 3.2 3B Instruct: un transformer decoder-only denso con atención por grupos (GQA) y tokenizador BPE de Llama 3. El checkpoint no modifica la arquitectura; solo contiene pesos ajustados. El repositorio ocupa 12,9 GB, coherente con pesos en precisión completa o mixta más los ficheros auxiliares, aunque no se detalla el dtype exacto.

El entrenamiento se describe de forma muy escueta: paso 1.000 de un schedule de 5.062 pasos, ejecución srrwsmemoqinv, variante MemoSimInv, batch size 4, rama repro/srreal del repositorio imagined-experience. El directorio resume/ del repositorio contiene la configuración exacta de entrenamiento, los hashes del dataset y el commit de git, pero esa información no se reproduce en la model card. No se documentan el número de tokens de entrenamiento, la composición del dataset, ni si hubo RLHF, DPO o aprendizaje por refuerzo. El nombre del artefacto (webshop, ILSR, MemoSimInv) apunta a un entorno de agente de compras con memoria e inversión de simulación, pero es una inferencia a partir de la nomenclatura, no un dato confirmado.

## Capacidades

- Generación de texto y razonamiento conversacional heredados del modelo base Llama 3.2 3B Instruct.
- Presunta especialización en tareas de agente dentro de entornos tipo WebShop (navegación, selección de productos, acciones multi-paso), a juzgar por el nombre del checkpoint; no verificada con benchmarks.
- Soporte de tool calling y function calling heredado del modelo base, sujeto a que el ajuste no lo haya degradado (no documentado).
- Capacidades multilingües heredadas del modelo base; no se documenta el impacto del ajuste en idiomas distintos del inglés.
- No se documentan modos especiales (thinking, visión, audio) ni capacidades adicionales introducidas por el ajuste.

## Casos de uso

- Reproducción de experimentos de investigación: cargar el checkpoint en el paso 1.000 para comparar curvas de aprendizaje con otros pasos del mismo schedule (1.000 frente a 5.062) y validar la metodología del repositorio imagined-experience.
- Estudio de ajuste fino sobre Llama 3.2 3B: analizar cómo evoluciona el comportamiento del modelo base tras 1.000 pasos con batch size 4 en una tarea de agente, midiendo deriva respecto al Instruct original.
- Evaluación de agentes en entornos WebShop: usar el modelo como política de un agente que selecciona productos y ejecuta acciones en un simulador de compras, comparando con el modelo base sin ajustar.
- Análisis de la variante MemoSimInv: inspeccionar si el esquema de memoria e inversión de simulación produce diferencias medibles en la tasa de éxito de la tarea frente a otras variantes del mismo autor.
- Docencia y divulgación: ejemplo didáctico de cómo se publica un checkpoint intermedio con configuración de entrenamiento reproducible (resume/ con hashes y commit).
- Punto de partida para ajustes posteriores: quien quiera continuar el entrenamiento desde el paso 1.000 puede reutilizar los pesos, aunque deberá reconstruir el estado del optimizador por su cuenta, ya que no se publica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 6,4 GB solo para pesos, más overhead de activaciones y caché KV; en la práctica, entre 8 y 10 GB para contextos moderados.
- VRAM estimada en cuantización de 8 bits: alrededor de 3,5-4 GB de pesos; en 4 bits, alrededor de 2-2,5 GB, más overhead.
- GPU recomendadas: A100 40/80 GB o H100 para entrenamiento o evaluación a gran escala; RTX 4090, RTX 3090, RTX 4080 o RTX 4070 Ti para inferencia en fp16.
- Cabe en GPU de consumo: sí, en tarjetas con 8 GB o más en fp16 y en tarjetas con 6 GB o más usando cuantización de 4 bits (si se generan pesos GGUF, no publicados en el repositorio).
- Opciones de despliegue: vLLM, TGI, llama.cpp u Ollama, siempre que se conviertan los pesos safetensors a los formatos correspondientes; el repositorio solo incluye safetensors.
- Latencia y throughput: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| webshop_Llama-3.2-3B_MemoSimInv_bs4_ILSR.1000.5062 | 3.212.749.824 | no disponible en esta ficha | llama3.2 | Hugging Face, 0 descargas | Checkpoint intermedio de investigación, sin benchmarks |
| meta-llama/Llama-3.2-3B-Instruct | 3.212.749.824 | 128.000 tokens | llama3.2 | Hugging Face, ampliamente usado | Modelo base oficial, con evaluación publicada por Meta |
| meta-llama/Llama-3.2-1B-Instruct | aproximadamente 1.240 millones | 128.000 tokens | llama3.2 | Hugging Face | Alternativa más ligera de la misma familia |
| Qwen2.5-3B-Instruct | aproximadamente 3.090 millones | 32.768 tokens (extensible) | Apache 2.0 | Hugging Face | Alternativa de tamaño similar con licencia permisiva |

La comparación directa con el modelo base es la más informativa: este checkpoint parte de Llama 3.2 3B Instruct y no documenta mejoras medibles, por lo que en ausencia de benchmarks no puede afirmarse que supere al original en ninguna tarea.

## Limitaciones y advertencias

- Checkpoint intermedio: corresponde al paso 1.000 de 5.062, por lo que no representa el resultado final del entrenamiento y puede estar en una fase de convergencia incompleta.
- Ausencia total de benchmarks: no hay evidencia publicada de que el ajuste mejore al modelo base en ninguna tarea.
- Sin estado del optimizador: no es posible reanudar el entrenamiento de forma exacta desde este checkpoint sin reconstruir el estado, que se conserva en la máquina del autor.
- Documentación mínima: la model card no describe dataset, hiperparámetros, composición de datos ni metodología de evaluación.
- Riesgo de alucinación: heredado del modelo base y no cuantificado tras el ajuste.
- Sesgos: no documentados; se heredan los del modelo Llama 3.2 3B Instruct, sin que el ajuste incluya información sobre mitigación.
- Licencia llama3.2: el uso comercial está sujeto a los términos de la licencia de Meta para Llama 3.2, que incluyen restricciones y obligaciones de atribución; conviene revisarla antes de cualquier despliegue.
- Idiomas: no se documenta el comportamiento multilingüe tras el ajuste; el entrenamiento parece centrado en inglés (entorno WebShop).
- Cero descargas y cero likes: no hay evidencia de uso comunitario ni validación externa del artefacto.

## Enlaces

- Hugging Face: https://huggingface.co/patrickamadeus/webshop_Llama-3.2-3B_MemoSimInv_bs4_ILSR.1000.5062
- Repositorio de entrenamiento: https://github.com/patrickamadeus/imagined-experience (rama repro/srreal)
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Licencia Llama 3.2: https://www.llama.com/llama3_2/license/

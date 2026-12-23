# RAHEEM5g/sullivan-math-tutor

## Resumen

Sullivan-math-tutor es un ajuste fino (fine-tuning) del modelo Qwen2.5-7B-Instruct, publicado por el usuario RAHEEM5g en Hugging Face. Segun la model card, el entrenamiento se realizo con Unsloth sobre la version cuantizada en 4 bits del modelo base (unsloth/Qwen2.5-7B-Instruct-bnb-4bit) y con la libreria TRL. El nombre sugiere un proposito de tutoria matematica, aunque la model card no documenta el dataset ni el procedimiento de entrenamiento.

El modelo se distribuye con licencia Apache 2.0 y esta etiquetado unicamente para ingles. El repositorio ocupa 0,2 GB, lo que es coherente con un ajuste LoRA o con pesos derivados de un modelo cuantizado en 4 bits, pero no con un checkpoint completo de 7B en precision completa. No hay descargas ni likes registrados, y la model card es una plantilla generada automaticamente por Unsloth sin informacion tecnica adicional.

Su relevancia es limitada: se trata de un experimento personal sin evaluacion publicada. Resulta util como ejemplo de flujo de trabajo con Unsloth y TRL, pero no hay evidencia de rendimiento que justifique su uso en produccion frente al modelo base Qwen2.5-7B-Instruct.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2), heredada del modelo base |
| Parametros totales | 7B (segun el modelo base Qwen2.5-7B-Instruct; no confirmado en la model card) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (el modelo base Qwen2.5-7B-Instruct soporta hasta 128K tokens, pero no se confirma para este ajuste) |
| Tipos de cuantizacion | El modelo base esta en 4 bits (bnb-4bit); el repo ocupa 0,2 GB, compatible con pesos LoRA o cuantizados |
| Idiomas soportados | Ingles (segun la etiqueta `language: en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors |

## Arquitectura y entrenamiento

La arquitectura corresponde a Qwen2, un transformer decoder-only con atencion completa y normalizacion RMSNorm, heredada del modelo base Qwen2.5-7B-Instruct. El ajuste se realizo con Unsloth, una libreria que optimiza el fine-tuning mediante kernels personalizados y reduce el uso de memoria, y con TRL (Transformer Reinforcement Learning) de Hugging Face. El modelo base utilizado es la version cuantizada en 4 bits de Qwen2.5-7B-Instruct.

No se proporciona informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF, DPO o SFT supervisado. La model card no indica hiperparametros, duracion del entrenamiento ni metodo de evaluacion. La unica innovacion tecnica mencionada es el uso de Unsloth para acelerar el entrenamiento (la model card afirma "2x faster"), pero no se aportan metricas que lo respalden.

## Capacidades

- Generacion de texto en ingles, heredada del modelo base Qwen2.5-7B-Instruct.
- Razonamiento y resolucion de problemas matematicos, presumiblemente el objetivo del ajuste segun el nombre del modelo, aunque no hay evaluacion que lo confirme.
- Generacion de codigo, capacidad heredada del modelo base.
- Soporte de tool calling y function calling, heredado de Qwen2.5-7B-Instruct (no confirmado explicitamente para este ajuste).
- Capacidades multilingues limitadas al ingles segun la etiqueta de idioma.
- No se documentan capacidades especiales como modo de razonamiento extendido, vision o audio.

## Casos de uso

- Prototipado de tutoria matematica en ingles: el modelo puede usarse como base para experimentar con explicaciones paso a paso de problemas aritmeticos o algebraicos, aunque sin evaluacion publicada no hay garantia de calidad.
- Experimentacion con flujos de fine-tuning: sirve como referencia para reproducir un pipeline de Unsloth + TRL sobre Qwen2.5-7B-Instruct en 4 bits.
- Generacion de texto general en ingles: al derivar de Qwen2.5-7B-Instruct, conserva capacidades basicas de redaccion y respuesta a preguntas, utiles en demos locales.
- Integracion en entornos de investigacion: puede desplegarse con text-generation-inference o transformers para comparar su comportamiento frente al modelo base en tareas matematicas.
- Evaluacion de tecnicas de cuantizacion: el repo de 0,2 GB permite estudiar el impacto de pesos derivados de 4 bits en tareas de razonamiento.
- Base para nuevos ajustes: al tener licencia Apache 2.0, puede reutilizarse como punto de partida para fine-tunings adicionales en dominios educativos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma especifica para este ajuste. Como referencia, el modelo base Qwen2.5-7B-Instruct en 4 bits requiere aproximadamente 5-6 GB de VRAM; en precision completa (fp16) requiere alrededor de 14-16 GB.
- GPU recomendadas: no disponible en la informacion proporcionada. Para el modelo base de 7B, GPU como A100, H100 o RTX 4090 son adecuadas; en consumer GPU, una RTX 3090 o 4090 con 24 GB permite inferencia en fp16, y GPUs con 8-12 GB pueden ejecutar versiones cuantizadas en 4 bits.
- Cabe en consumer GPU: si, previsiblemente en GPUs con 8 GB o mas usando cuantizacion 4 bits, aunque no esta confirmado para este ajuste concreto.
- Opciones de despliegue: transformers, text-generation-inference (etiqueta `text-generation-inference` presente), y previsiblemente llama.cpp u Ollama si se generan pesos GGUF, aunque no se proporcionan conversiones.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RAHEEM5g/sullivan-math-tutor | 7B (base) | No disponible | Sin benchmarks publicados | Apache 2.0 | Hugging Face, 0 descargas |
| Qwen2.5-7B-Instruct | 7B | Hasta 128K tokens (segun documentacion del modelo base) | Benchmarks publicados por Qwen | Apache 2.0 | Hugging Face, ampliamente usado |
| Qwen2.5-Math-7B-Instruct | 7B | 4K-32K tokens (segun variante) | Benchmarks matematicos publicados por Qwen | Apache 2.0 | Hugging Face |

El ajuste de RAHEEM5g no aporta evidencia de mejora frente a Qwen2.5-7B-Instruct ni frente a Qwen2.5-Math-7B-Instruct, que es la alternativa oficial de Qwen especializada en matematicas. Para tareas de tutoria matematica, Qwen2.5-Math-7B-Instruct es una opcion mas documentada y evaluada.

## Limitaciones y advertencias

- Ausencia total de evaluacion: no hay benchmarks, ni comparaciones, ni metricas de calidad que respalden el ajuste.
- Model card generada automaticamente: la informacion es una plantilla de Unsloth sin detalles del dataset ni del entrenamiento.
- Sesgos conocidos: no documentados; al derivar de Qwen2.5-7B-Instruct, puede heredar los sesgos del modelo base.
- Riesgo de alucinacion: presente, como en cualquier modelo de 7B; sin evaluacion especifica en matematicas, el riesgo en calculos es relevante.
- Limitaciones de idioma: solo ingles segun la etiqueta; no se garantiza un buen rendimiento en castellano.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base Qwen2.5-7B-Instruct tambien es Apache 2.0, por lo que no hay conflicto conocido.
- Caveat para produccion: el repositorio tiene 0 descargas y 0 likes, y el tamano de 0,2 GB sugiere que podria contener solo adaptadores LoRA o pesos parciales; conviene verificar la integridad de los pesos antes de usarlo.
- No se confirma que el ajuste haya preservado las capacidades de tool calling del modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/RAHEEM5g/sullivan-math-tutor
- Modelo base: https://huggingface.co/unsloth/Qwen2.5-7B-Instruct-bnb-4bit
- Unsloth (repositorio): https://github.com/unslothai/unsloth
- TRL (libreria): https://github.com/huggingface/trl

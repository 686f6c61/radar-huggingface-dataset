# patrickamadeus/webshop_Llama-3.2-3B_SRreal_bs4-s1_ILSR.3500.5248

## Resumen

webshop_Llama-3.2-3B_SRreal_bs4-s1_ILSR.3500.5248 es un ajuste fino (fine-tuning) del modelo meta-llama/Llama-3.2-3B-Instruct publicado por el usuario patrickamadeus en Hugging Face. Se trata de un checkpoint intermedio: los pesos corresponden al paso 3.500 de un calendario de entrenamiento de 5.248 pasos, dentro de una ejecución identificada como `srrws_s1`, brazo `SRreal`, en la rama `repro/srreal` del repositorio github.com/patrickamadeus/imagined-experience. El nombre del modelo sugiere un entrenamiento orientado a tareas de tipo WebShop (compra interactiva en entorno web simulado), aunque la model card no lo confirma explícitamente.

El modelo hereda la arquitectura y el tamaño del Llama-3.2-3B-Instruct original: un transformer decoder-only de aproximadamente 3.600 millones de parámetros. El repositorio ocupa 7,2 GB y contiene únicamente los pesos en formato safetensors; el estado del optimizador se conserva en la máquina de entrenamiento y no se publica. La carpeta `resume/` del repositorio alberga la configuración exacta de entrenamiento, los hashes del dataset y el commit de git, lo que facilita la reproducibilidad.

Su relevancia es limitada y muy específica: se trata de un artefacto de investigación con cero descargas y cero likes en el momento de la consulta, sin pipeline declarado ni idiomas especificados, y sin resultados de benchmarks publicados. Resulta útil como material de reproducción para quien siga la línea de trabajo del autor, pero no como modelo listo para producción. La licencia es la Llama 3.2, heredada del modelo base.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Llama-3.2-3B-Instruct) |
| Parámetros totales | 3.606.752.256 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la información proporcionada (el base Llama-3.2-3B-Instruct soporta 128K, pero no se confirma para este ajuste) |
| Tipos de cuantización | no disponible (pesos publicados en safetensors sin cuantizar) |
| Idiomas soportados | no disponible |
| Licencia | llama3.2 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura subyacente es la del Llama-3.2-3B-Instruct: un transformer decoder-only con atención por grupos (GQA, grouped-query attention) y normalización RMSNorm, tal como corresponde a la familia Llama 3.2. El ajuste fino parte de ese checkpoint instruct y se entrena sobre un calendario de 5.248 pasos con tamaño de lote 4 (según la nomenclatura `bs4`), de los cuales se publican los pesos del paso 3.500. La ejecución se etiqueta como `ILSR` y el brazo como `SRreal`, dentro de la rama `repro/srreal` del repositorio `imagined-experience` del autor.

No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF, DPO o decodificación especulativa. La model card indica únicamente que la carpeta `resume/` contiene la configuración exacta, los hashes del dataset y el commit de git, por lo que los detalles técnicos completos deben consultarse allí. El nombre del modelo apunta a un entrenamiento sobre el entorno WebShop, pero no se confirma en la documentación.

## Capacidades

- Generación de texto y razonamiento conversacional, heredados del Llama-3.2-3B-Instruct base.
- Capacidad potencial de interacción con entornos de compra simulados (WebShop), sugerida por el nombre del modelo pero no confirmada en la model card.
- Soporte de tool calling y function calling: no confirmado para este ajuste concreto; el base Instruct lo soporta, pero el fine-tuning puede haber alterado esa capacidad.
- Razonamiento multi-paso y uso como agente: no confirmado.
- Capacidades multilingües: no disponibles.
- Modo thinking, visión o audio: no disponibles.

## Casos de uso

- Reproducción de experimentos de investigación: el checkpoint permite reanudar o comparar resultados en el paso 3.500 de la ejecución `srrws_s1`, usando la carpeta `resume/` para reconstruir la configuración y los hashes del dataset.
- Estudio de ajuste fino sobre Llama-3.2-3B-Instruct: sirve para analizar cómo evoluciona un modelo pequeño al entrenarse con lotes de tamaño 4 durante miles de pasos en una tarea concreta.
- Evaluación de agentes en entornos WebShop: si se confirma la hipótesis del nombre, podría emplearse como política de agente en tareas de compra simulada, aunque requeriría validación previa.
- Base para comparativas de checkpoints intermedios: al publicarse solo los pesos del paso 3.500, es útil para medir el efecto del entrenamiento parcial frente al modelo base.
- Docencia y experimentación con licencias Llama: al heredar la licencia llama3.2, puede usarse en entornos académicos que ya trabajen con la familia Llama.
- Punto de partida para ajustes posteriores: un investigador podría continuar el entrenamiento desde este checkpoint si dispone del estado del optimizador en la máquina original.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: en torno a 7,2 GB solo para los pesos, más overhead de activaciones y caché KV; se recomienda al menos 10-12 GB para contexto corto.
- VRAM en cuantización de 8 bits: aproximadamente 4-5 GB; en 4 bits, alrededor de 2,5-3 GB (estimaciones según el tamaño de parámetros, no verificadas para este checkpoint).
- GPU recomendadas: A100, H100 o L40S para uso en producción; RTX 4090, RTX 3090 o RTX 4080 para experimentación en una sola GPU.
- Cabe en GPU de consumo: sí, en tarjetas con 8 GB o más usando cuantización; en fp16 requiere 12 GB o más.
- Opciones de despliegue: vLLM, TGI, llama.cpp, Ollama y transformers, siempre que se conviertan los pesos safetensors a los formatos correspondientes (GGUF para llama.cpp/Ollama).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| webshop_Llama-3.2-3B_SRreal_bs4-s1_ILSR.3500.5248 | 3.606.752.256 | no disponible | llama3.2 | Hugging Face, 0 descargas |
| meta-llama/Llama-3.2-3B-Instruct | ~3.210 millones | 128K | llama3.2 | Hugging Face, ampliamente usado |
| meta-llama/Llama-3.2-1B-Instruct | ~1.240 millones | 128K | llama3.2 | Hugging Face, ampliamente usado |
| Qwen2.5-3B-Instruct | ~3.090 millones | 32K | Apache 2.0 | Hugging Face, ampliamente usado |

La comparación con Qwen2.5-3B-Instruct se ofrece como referencia de categoría (modelo pequeño instruct); no se dispone de datos de rendimiento de este checkpoint para comparar métricas.

## Limitaciones y advertencias

- Checkpoint intermedio: los pesos corresponden al paso 3.500 de 5.248, por lo que el entrenamiento no está completado.
- Sin benchmarks publicados: no hay evidencia de rendimiento que respalde su uso en producción.
- Sin pipeline ni idiomas declarados: la model card no especifica tarea, idiomas ni formato de uso.
- Cero descargas y cero likes: no hay validación comunitaria del modelo.
- Riesgo de alucinación y sesgos: heredados del Llama-3.2-3B-Instruct base, sin evaluación específica para este ajuste.
- Capacidades de tool calling y agente no confirmadas tras el fine-tuning.
- Licencia llama3.2: impone restricciones de uso comercial y obligaciones de atribución; debe revisarse antes de cualquier despliegue.
- El estado del optimizador no se publica, lo que limita la reanudación exacta del entrenamiento sin acceso a la máquina original.
- El nombre sugiere una tarea WebShop, pero la model card no lo confirma; no debe asumirse esa capacidad sin validación.

## Enlaces

- Hugging Face: https://huggingface.co/patrickamadeus/webshop_Llama-3.2-3B_SRreal_bs4-s1_ILSR.3500.5248
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Repositorio del autor: https://github.com/patrickamadeus/imagined-experience (rama `repro/srreal`)

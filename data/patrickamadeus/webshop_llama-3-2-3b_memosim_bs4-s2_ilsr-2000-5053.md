# patrickamadeus/webshop_Llama-3.2-3B_MemoSim_bs4-s2_ILSR.2000.5053

## Resumen

webshop_Llama-3.2-3B_MemoSim_bs4-s2_ILSR.2000.5053 es un ajuste fino (fine-tuning) del modelo meta-llama/Llama-3.2-3B-Instruct, publicado por el usuario patrickamadeus. Se trata de un checkpoint intermedio, correspondiente al paso 2.000 de un programa de entrenamiento de 5.053 pasos, dentro de la rama denominada `repro/srreal` del repositorio github.com/patrickamadeus/imagined-experience. El nombre del modelo remite al entorno WebShop (un benchmark de compra de productos en tiendas web sintéticas), a la variante de entrenamiento "MemoSim" y a un tamaño de batch de 4 con semilla 2.

El modelo conserva la arquitectura de Llama 3.2 3B Instruct: un transformer decoder-only denso de aproximadamente 3.600 millones de parámetros, con licencia Llama 3.2 y pesos en formato safetensors. No es un modelo de propósito general nuevo, sino un artefacto experimental de investigación que refleja un estado intermedio de un proceso de ajuste orientado, presumiblemente, a tareas de agente en entornos web simulados.

Su relevancia es limitada para producción: no hay pipeline declarado, no se han publicado benchmarks ni datos de idiomas, y el propio autor indica que solo se suben los pesos (el estado del optimizador permanece en la máquina de entrenamiento). Resulta útil, en cambio, como material de reproducibilidad para quien siga el proyecto imagined-experience y quiera inspeccionar o reanudar el entrenamiento desde este punto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (Llama 3.2) |
| Parametros totales | 3.606.752.256 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible (heredada de Llama 3.2 3B Instruct: 128.000 tokens, segun el modelo base) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; compatible con cuantizacion posterior a GGUF/AWQ via herramientas externas) |
| Idiomas soportados | no disponible |
| Licencia | llama3.2 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es la de Llama 3.2 3B Instruct, un transformer decoder-only denso con normalización RMSNorm, activación SwiGLU y atención con RoPE. El modelo parte de los pesos instructivos oficiales de Meta y se ajusta mediante un proceso denominado "MemoSim" (run `srrwsmemoq_s2`, rama `repro/srreal`), con un schedule total de 5.053 pasos y batch size 4. Este checkpoint corresponde al paso 2.000, por lo que representa un estado parcial del entrenamiento, no el modelo final.

No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF, DPO o preferencias. El autor indica que el repositorio contiene únicamente los pesos, mientras que el estado del optimizador, los hashes del dataset y el commit de git se conservan en la carpeta `resume/` de la máquina de entrenamiento. No se documentan innovaciones técnicas adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto y razonamiento conversacional, heredados del modelo base Llama 3.2 3B Instruct.
- Razonamiento multi-paso orientado a tareas de agente, dado el contexto de entrenamiento en WebShop (compra y navegación en tiendas simuladas).
- Soporte potencial de tool calling y function calling, siempre que el ajuste no haya degradado las capacidades instructivas originales (no verificado).
- Capacidades multilingües no documentadas; se asume el perfil del modelo base, pero no hay confirmación.
- No se documentan modos especiales como thinking mode, visión o audio en este checkpoint.

## Casos de uso

- Investigación en agentes web: el modelo puede emplearse para reproducir o continuar experimentos de navegación y compra en entornos tipo WebShop, ya que su ajuste se realizó específicamente sobre ese dominio.
- Reproducibilidad de experimentos: al incluir la configuración exacta en `resume/`, sirve para reanudar el entrenamiento desde el paso 2.000 y comparar curvas de aprendizaje con otros checkpoints de la misma serie.
- Evaluación de ajustes intermedios: útil para estudiar cómo evoluciona el comportamiento de un modelo instructivo a lo largo de un schedule de fine-tuning, comparando este paso con el 1.000 o el 5.053.
- Prototipado de asistentes de compra: puede integrarse en demos de atención al cliente o recomendación de productos en entornos controlados, aprovechando su familiaridad con el formato de WebShop.
- Baseline en experimentos de RL o imitación: sirve como punto de partida para comparar políticas de agente entrenadas con distintas variantes (MemoSim frente a otras).
- Docencia y análisis de fine-tuning: adecuado para cursos o talleres donde se analice el impacto del tamaño de batch, la semilla y el número de pasos en un modelo de 3B.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: aproximadamente 7,2 GB (3.606 millones de parámetros × 2 bytes), más overhead de activaciones y KV cache.
- VRAM estimada en cuantización 8 bits: en torno a 4 GB; en 4 bits, en torno a 2,5-3 GB (estimaciones estándar para un modelo de 3B, no verificadas para este checkpoint).
- GPU recomendadas: A100, H100 o L40S para entrenamiento o inferencia de alta concurrencia; RTX 4090, RTX 3090 o RTX 4080 para inferencia en fp16.
- Cabe en GPU de consumo: sí, en tarjetas con 8 GB o más en fp16 y en tarjetas con 4-6 GB si se cuantiza a 4 bits.
- Opciones de despliegue: vLLM, TGI, llama.cpp, Ollama y transformers con safetensors; requiere convertir a GGUF para llama.cpp/Ollama.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| webshop_Llama-3.2-3B_MemoSim_bs4-s2_ILSR.2000.5053 | 3.606 M | no disponible (base: 128k) | llama3.2 | Hugging Face, checkpoint intermedio |
| meta-llama/Llama-3.2-3B-Instruct | 3.210 M | 128.000 tokens | llama3.2 | Hugging Face, modelo oficial |
| Qwen2.5-3B-Instruct | 3.090 M | 32.768 tokens | Apache 2.0 | Hugging Face, modelo oficial |
| Phi-3.5-mini-instruct | 3.820 M | 128.000 tokens | MIT | Hugging Face, modelo oficial |

La comparación con el modelo base es la más directa: este checkpoint añade un ajuste específico de dominio (WebShop) pero carece de la validación y documentación del modelo oficial. Frente a Qwen2.5-3B y Phi-3.5-mini, la diferencia principal es la licencia (llama3.2 frente a Apache 2.0 y MIT) y la ausencia de benchmarks publicados en este caso.

## Limitaciones y advertencias

- Checkpoint intermedio: representa el paso 2.000 de 5.053, por lo que su rendimiento puede ser inferior al del modelo final del schedule.
- Sin benchmarks ni evaluación publicada: no hay evidencia de que supere al modelo base en tareas generales.
- Riesgo de olvido catastrófico: el ajuste específico en WebShop puede degradar capacidades instructivas generales, tool calling o multilingüismo.
- Sesgos: no documentados; se heredan los del modelo base Llama 3.2 y los del dataset de entrenamiento (no especificado).
- Riesgo de alucinación: presente como en cualquier modelo de 3B, sin mitigaciones adicionales documentadas.
- Idiomas: no se declaran idiomas soportados; no se garantiza un comportamiento multilingüe correcto.
- Licencia llama3.2: el uso comercial está sujeto a los términos de la licencia de Meta para Llama 3.2, que incluyen restricciones de escala y obligaciones de atribución.
- Repositorio con 0 descargas y 0 likes: sin validación por parte de la comunidad.
- El estado del optimizador no está incluido, lo que limita la reanudación exacta del entrenamiento sin acceso a la máquina original.

## Enlaces

- Hugging Face: https://huggingface.co/patrickamadeus/webshop_Llama-3.2-3B_MemoSim_bs4-s2_ILSR.2000.5053
- Repositorio del proyecto: https://github.com/patrickamadeus/imagined-experience
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Licencia Llama 3.2: https://www.llama.com/llama3_2/license/

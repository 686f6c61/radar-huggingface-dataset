# patrickamadeus/webshop_Llama-3.2-3B_MemoSim_bs4_ILSR.1000.5053

## Resumen

webshop_Llama-3.2-3B_MemoSim_bs4_ILSR.1000.5053 es un checkpoint de ajuste fino (fine-tuning) del modelo meta-llama/Llama-3.2-3B-Instruct, publicado por el usuario patrickamadeus en Hugging Face. Se trata de un artefacto de investigación: los pesos corresponden al paso 1.000 de un entrenamiento planificado a 5.053 pasos, dentro de una ejecución denominada NR_RUN=srrwsmemoq, con la variante "MemoSim" y la rama repro/srreal del repositorio github.com/patrickamadeus/imagined-experience. El nombre del modelo sugiere un entrenamiento orientado a tareas de tipo WebShop (agentes que navegan entornos de compra simulados) con técnicas de memoria simulada.

El modelo hereda la arquitectura y el tamaño de Llama 3.2 3B Instruct: un transformer decoder-only de 3.212.749.824 parámetros (según los pesos en safetensors), con licencia Llama 3.2. Al ser un checkpoint intermedio de una investigación sobre agentes y memoria, no es un modelo de propósito general publicado con garantías de calidad: no incluye model card descriptiva de capacidades, no declara idiomas soportados y no aporta resultados de evaluación.

Su relevancia es acotada y experimental. Resulta de interés para quienes investigan entrenamiento de agentes con memoria episódica simulada sobre entornos tipo WebShop, o para reproducir el pipeline del repositorio citado, pero no está pensado como sustituto del modelo base en producción. El repositorio ocupa 12,9 GB y acumula 0 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2), fine-tuning del modelo base |
| Parametros totales | 3.212.749.824 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base Llama 3.2 3B Instruct soporta 128.000 tokens) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors sin cuantizar) |
| Idiomas soportados | no disponibles |
| Licencia | llama3.2 |
| Formato de pesos | safetensors |
| Modelo base | meta-llama/Llama-3.2-3B-Instruct |
| Paso de entrenamiento | 1.000 de 5.053 |
| Tamano del repositorio | 12,9 GB |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Llama 3.2 3B Instruct: un transformer decoder-only con atención por grupos (GQA), normalización RMSNorm y activación SwiGLU, entrenado originalmente por Meta con datos multilingües y ajuste por instrucciones. Este checkpoint no modifica la arquitectura, sino que aplica un fine-tuning adicional sobre ella.

El entrenamiento corresponde a la ejecución NR_RUN=srrwsmemoq, variante "MemoSim", rama repro/srreal del repositorio github.com/patrickamadeus/imagined-experience, con un batch size aparente de 4 (bs4) y una planificación total de 5.053 pasos, de los cuales se publican los pesos del paso 1.000. El nombre incluye la referencia "webshop", lo que apunta a un ajuste sobre tareas del entorno WebShop (agentes que interactúan con un catálogo de productos simulado). No se dispone de información sobre el volumen de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF o DPO. El repositorio incluye una carpeta `resume/` con la configuración exacta de entrenamiento, hashes del dataset y el commit de git, pero no se publica el estado del optimizador, que permanece en la máquina de entrenamiento.

## Capacidades

- Generación de texto y razonamiento conversacional heredados del modelo base Llama 3.2 3B Instruct.
- Seguimiento de instrucciones y diálogo multi-turno, presumiblemente conservados del ajuste original de Meta.
- Capacidad esperada de razonamiento de agente en entornos tipo WebShop (selección de acciones, navegación de catálogo), aunque no se documenta su rendimiento.
- Soporte de tool calling y function calling: no confirmado para este checkpoint; el modelo base lo soporta parcialmente.
- Capacidades multilingües: no declaradas en la información disponible.
- Modo de razonamiento extendido, visión o audio: no disponibles.
- No se documentan capacidades especiales adicionales.

## Casos de uso

- Reproducción de investigación en agentes con memoria: el checkpoint permite reproducir el estado del paso 1.000 de la ejecución srrwsmemoq y comparar curvas de aprendizaje frente a pasos posteriores, usando la configuración de `resume/`.
- Experimentos con WebShop: sirve como política inicial para agentes que deben completar tareas de compra en el entorno simulado, evaluando la influencia de la variante MemoSim.
- Estudio de memoria episódica simulada: útil para analizar cómo el fine-tuning con memoria simulada afecta al comportamiento del modelo en tareas secuenciales.
- Punto de partida para fine-tuning posterior: al ser un checkpoint intermedio, puede emplearse como inicialización para experimentos propios con menos coste que partir del modelo base.
- Evaluación comparativa de checkpoints: permite medir la degradación o mejora respecto al modelo base en tareas de instrucciones generales, para detectar olvido catastrófico.
- Docencia y divulgación: ejemplo práctico de cómo se publican checkpoints intermedios con trazabilidad de configuración y commits en repositorios de investigación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: aproximadamente 6,4 GB solo para pesos (3,21 mil millones de parámetros × 2 bytes), más overhead de activaciones y caché KV.
- VRAM estimada en cuantización de 8 bits: alrededor de 3,5-4 GB; en 4 bits, alrededor de 2-2,5 GB (estimaciones para el tamaño de parámetros, no confirmadas para este checkpoint).
- GPU recomendadas para fp16: NVIDIA RTX 4090 (24 GB), A100 (40/80 GB), H100 (80 GB); también cabe en GPUs de 8-12 GB con cuantización.
- Cabe en GPU de consumo: sí, en tarjetas con 8 GB o más usando cuantización; en fp16 requiere al menos 8-10 GB libres.
- Opciones de despliegue: vLLM, TGI, llama.cpp y Ollama (estos dos últimos requieren conversión a GGUF, no incluida en el repositorio), además de transformers con PyTorch.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| webshop_Llama-3.2-3B_MemoSim_bs4_ILSR.1000.5053 | 3,21 B | no disponible | llama3.2 | Hugging Face, 0 descargas |
| meta-llama/Llama-3.2-3B-Instruct | 3,21 B | 128.000 tokens | llama3.2 | Hugging Face, ampliamente usado |
| Qwen2.5-3B-Instruct | 3,09 B | 32.768 tokens | Apache 2.0 | Hugging Face |
| Phi-3.5-mini-instruct | 3,82 B | 128.000 tokens | MIT | Hugging Face |

La comparación con los modelos alternativos se basa en el tamaño y la categoría; no hay datos de rendimiento de este checkpoint que permitan comparar calidad. Frente a Llama-3.2-3B-Instruct, este modelo es un fine-tuning experimental del mismo, por lo que su comportamiento general puede diferir y no está evaluado.

## Limitaciones y advertencias

- Checkpoint intermedio: solo se publican los pesos del paso 1.000 de 5.053, por lo que el entrenamiento no está completado y la calidad puede ser inferior a la de un modelo final.
- Sin evaluación: no hay benchmarks, métricas ni model card descriptiva de capacidades; no se puede asumir un rendimiento concreto.
- Riesgo de olvido catastrófico: el fine-tuning sobre tareas de agente (WebShop) puede degradar capacidades generales del modelo base.
- Sesgos: hereda los sesgos de Llama 3.2 3B Instruct, no documentados para este checkpoint.
- Alucinación: riesgo presente como en cualquier modelo de lenguaje; sin evaluación específica.
- Idiomas: no se declaran idiomas soportados; el ajuste podría reducir el multilingüismo del modelo base.
- Licencia: Llama 3.2 impone restricciones de uso comercial y obligaciones de atribución; debe revisarse la licencia completa antes de cualquier uso en producción.
- Sin soporte ni mantenimiento: 0 descargas y 0 likes, publicación de un particular sin garantías.
- Uso previsto: investigación y reproducción experimental, no producción.

## Enlaces

- Hugging Face: https://huggingface.co/patrickamadeus/webshop_Llama-3.2-3B_MemoSim_bs4_ILSR.1000.5053
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Repositorio de entrenamiento: https://github.com/patrickamadeus/imagined-experience
- Licencia Llama 3.2: https://www.llama.com/llama3_2/license/

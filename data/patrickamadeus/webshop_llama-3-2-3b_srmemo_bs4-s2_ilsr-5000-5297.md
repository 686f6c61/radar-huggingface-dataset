# patrickamadeus/webshop_Llama-3.2-3B_SRmemo_bs4-s2_ILSR.5000.5297

## Resumen

webshop_Llama-3.2-3B_SRmemo_bs4-s2_ILSR.5000.5297 es un checkpoint de ajuste fino (fine-tuning) del modelo meta-llama/Llama-3.2-3B-Instruct, publicado por el usuario patrickamadeus en Hugging Face. Se trata de un experimento de investigación asociado al repositorio github.com/patrickamadeus/imagined-experience, en la rama repro/srreal, con el brazo experimental denominado SRmemo. El nombre del checkpoint indica que corresponde al paso 5.000 de una planificación de 5.297 pasos, con batch size 4 y semilla o escenario s2.

El modelo parte de la arquitectura Llama 3.2 de 3B parámetros de Meta, un transformer decoder-only denso con 3.606.752.256 parámetros reales según los pesos en safetensors. El ajuste parece orientado a tareas del entorno WebShop, un benchmark de compra de productos en línea mediante agentes, aunque la model card no lo confirma explícitamente. No se trata de un modelo generalista listo para producción, sino de un artefacto de investigación con documentación mínima.

La relevancia de esta ficha es limitada: el modelo tiene cero descargas y cero likes, no incluye información sobre datos de entrenamiento, hiperparámetros, evaluación ni idiomas. Su interés radica en servir como referencia para reproducir experimentos de ajuste fino sobre Llama 3.2 3B Instruct en entornos de agente, no como un modelo desplegable de forma autónoma.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (Llama 3.2) |
| Parametros totales | 3.606.752.256 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible (heredada del modelo base, no confirmada en la model card) |
| Tipos de cuantizacion | No disponible (solo se publican pesos safetensors) |
| Idiomas soportados | No disponible |
| Licencia | llama3.2 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es la del modelo base meta-llama/Llama-3.2-3B-Instruct: un transformer decoder-only denso con normalización RMSNorm, atención con RoPE y activación SwiGLU, entrenado originalmente por Meta con alineamiento por instrucciones. El checkpoint aquí descrito no modifica la arquitectura, sino que aplica un ajuste fino adicional sobre ella.

Según la model card, los pesos corresponden al paso 5.000 de una planificación de 5.297 pasos, con batch size 4 y el brazo experimental SRmemo (run NR_RUN=srrwsmemo_s2, rama repro/srreal del repositorio imagined-experience). El estado del optimizador no se publica; solo se incluyen los pesos y una carpeta resume/ con la configuración exacta de entrenamiento, hashes del dataset y el commit de git. No se especifica el número de tokens de entrenamiento, la composición del dataset, ni si hubo RLHF o DPO adicional. El nombre del modelo sugiere un ajuste orientado al entorno WebShop, pero la model card no lo detalla.

## Capacidades

- Generación de texto y razonamiento heredados del modelo base Llama 3.2 3B Instruct.
- Capacidad de seguir instrucciones conversacionales, al estar ajustado sobre una variante Instruct.
- Posible especialización en tareas de agente dentro del entorno WebShop (compra de productos, navegación de catálogo), inferida del nombre del checkpoint pero no confirmada en la documentación.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes multi-paso: no confirmado explícitamente; el contexto del repositorio sugiere experimentación en esa línea.
- Capacidades multilingües: no disponibles.
- Capacidades especiales (modo thinking, visión, audio): no disponibles.

## Casos de uso

- Reproducción de experimentos de ajuste fino: el checkpoint permite replicar el paso 5.000 de la planificación descrita, usando la carpeta resume/ para restaurar configuración, hashes de dataset y commit de git. Adecuado para investigadores que quieran validar resultados del repositorio imagined-experience.
- Investigación en agentes de compra online: si el ajuste está orientado a WebShop, el modelo puede emplearse para estudiar políticas de navegación y selección de productos en entornos simulados, comparando el efecto del ajuste frente al modelo base.
- Análisis de dinámica de entrenamiento: al publicarse un checkpoint intermedio (paso 5.000 de 5.297), sirve para estudiar la evolución de capacidades a lo largo del entrenamiento y comparar con el checkpoint final.
- Evaluación de olvido catastrófico: permite medir cuánto se degradan las capacidades generales del Llama 3.2 3B Instruct original tras el ajuste específico, usando benchmarks estándar sobre ambas versiones.
- Base para nuevos ajustes: al estar en formato safetensors y bajo licencia llama3.2, puede servir como punto de partida para fine-tunes posteriores en tareas de agente, siempre que se respete la licencia.
- Docencia y experimentación académica: útil en cursos o laboratorios sobre ajuste fino de LLMs y evaluación de agentes, dado su tamaño moderado (3B) y su disponibilidad pública.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: aproximadamente 7,2 GB solo para pesos, más overhead de activaciones y KV cache; en la práctica se recomiendan 10-12 GB para contextos moderados.
- VRAM estimada en cuantización de 8 bits: en torno a 4 GB para pesos; en 4 bits, alrededor de 2-2,5 GB.
- GPU recomendadas: A100, H100 o L40S para despliegue en fp16 con contexto largo; RTX 4090, RTX 3090 o RTX 4080 para inferencia en fp16 con contexto moderado.
- Cabe en GPU de consumo: sí, en RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070 y superiores en fp16; en 4 bits cabe en GPUs de 8 GB.
- Opciones de despliegue: vLLM, TGI, llama.cpp, Ollama y transformers con accelerate, siempre que se conviertan los pesos safetensors a GGUF si se usa llama.cpp u Ollama.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| webshop_Llama-3.2-3B_SRmemo_bs4-s2_ILSR.5000.5297 | 3,6B | No disponible | llama3.2 | Hugging Face (0 descargas) |
| meta-llama/Llama-3.2-3B-Instruct | 3,2B | 128k (según model card oficial) | llama3.2 | Hugging Face (ampliamente usado) |
| Qwen2.5-3B-Instruct | 3,1B | 32k | Apache 2.0 | Hugging Face |
| Phi-3.5-mini-instruct | 3,8B | 128k | MIT | Hugging Face |

El checkpoint aquí descrito no aporta mejoras documentadas frente al modelo base; su interés es experimental. Frente a Qwen2.5-3B-Instruct y Phi-3.5-mini-instruct, ofrece una licencia más restrictiva (llama3.2) y carece de evaluación pública, por lo que no es una alternativa competitiva para producción.

## Limitaciones y advertencias

- Documentación mínima: la model card no describe datos de entrenamiento, hiperparámetros, evaluación ni idiomas, lo que impide validar su comportamiento.
- Sin benchmarks publicados: no hay evidencia de rendimiento frente al modelo base ni frente a alternativas.
- Riesgo de alucinación: heredado del modelo base y potencialmente acentuado por el ajuste específico, sin evaluación que lo cuantifique.
- Sesgos conocidos: no documentados; se heredan los del modelo base Llama 3.2, que no se detallan en esta ficha.
- Restricciones de licencia: la licencia llama3.2 impone condiciones de uso comercial, atribución y políticas de uso aceptable que deben revisarse antes de cualquier despliegue.
- Checkpoint intermedio: al ser el paso 5.000 de 5.297, no es el modelo final del entrenamiento; puede presentar un rendimiento inferior al checkpoint completo.
- Sin estado del optimizador: no es posible reanudar el entrenamiento exactamente desde este artefacto sin la configuración y el estado guardados en la máquina de entrenamiento.
- Cero descargas y cero likes: no hay evidencia de uso ni validación por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/patrickamadeus/webshop_Llama-3.2-3B_SRmemo_bs4-s2_ILSR.5000.5297
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Repositorio del autor: https://github.com/patrickamadeus/imagined-experience
- Licencia Llama 3.2: https://www.llama.com/llama3_2/license/

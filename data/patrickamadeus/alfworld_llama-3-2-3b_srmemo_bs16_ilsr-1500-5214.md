# patrickamadeus/alfworld_Llama-3.2-3B_SRmemo_bs16_ILSR.1500.5214

## Resumen

Este repositorio contiene un checkpoint de ajuste fino (fine-tuning) del modelo meta-llama/Llama-3.2-3B-Instruct, publicado por el usuario patrickamadeus bajo el identificador alfworld_Llama-3.2-3B_SRmemo_bs16_ILSR.1500.5214. Se trata de los pesos correspondientes al paso 1.500 de un entrenamiento planificado a 5.214 pasos, dentro de una ejecución denominada NR_RUN=srralfmemoown con el brazo experimental SRmemo, en la rama repro/srreal del repositorio de GitHub github.com/patrickamadeus/imagined-experience. El nombre sugiere un entrenamiento orientado a tareas de tipo ALFWorld (entornos de agente basados en texto) con memoria autorreflexiva (SRmemo) y aprendizaje por refuerzo o imitación (ILSR).

El modelo parte de la arquitectura Llama 3.2 de 3.000 millones de parámetros en su variante Instruct, por lo que hereda las capacidades base de generación de texto, razonamiento y seguimiento de instrucciones de dicha familia. El checkpoint cuenta con 3.606.752.256 parámetros en formato safetensors y un tamaño de repositorio de 7,2 GB, coherente con pesos en precisión de 16 bits. No se publican datos sobre el pipeline de uso, los idiomas soportados ni resultados de evaluación.

La relevancia de este modelo es fundamentalmente experimental: se trata de un artefacto de investigación sobre entrenamiento de agentes con memoria y planificación en entornos simulados, no de un modelo listo para producción. Su valor radica en la reproducibilidad del experimento (el autor conserva configuración, hashes de dataset y commit de git en el directorio resume/) y en servir como referencia para quienes investigan el ajuste fino de modelos pequeños para tareas de agente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2), derivada de meta-llama/Llama-3.2-3B-Instruct |
| Parametros totales | 3.606.752.256 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible (heredada del modelo base Llama 3.2 3B Instruct, 128.000 tokens segun la familia, no confirmada en este repositorio) |
| Tipos de cuantizacion | No disponible (pesos publicados en safetensors; no se documentan variantes GGUF, AWQ ni GPTQ) |
| Idiomas soportados | No disponible |
| Licencia | llama3.2 (Llama 3.2 Community License) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Llama 3.2 3B Instruct: un transformer decoder-only denso con atención por grupos (GQA), normalización RMSNorm y activación SwiGLU, entrenado originalmente por Meta con un corpus multilingüe y posteriores fases de ajuste supervisado y alineación mediante preferencias. Sobre esa base, este checkpoint aplica un ajuste fino adicional cuyo objetivo, segun la nomenclatura del autor, es el entrenamiento de un agente con memoria autorreflexiva (SRmemo) en tareas de tipo ALFWorld, probablemente combinando imitación y aprendizaje por refuerzo (ILSR).

El entrenamiento se planificó a 5.214 pasos con un tamaño de batch de 16 (bs16), y este repositorio contiene únicamente los pesos del paso 1.500, es decir, aproximadamente el 28,8 % del schedule total. El autor indica explícitamente que solo se publican los pesos, mientras que el estado del optimizador permanece en la máquina de entrenamiento; el directorio resume/ del repositorio alberga la configuración exacta, los hashes del dataset y el commit de git. No se documentan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron fases de RLHF o DPO adicionales.

## Capacidades

- Generación de texto y seguimiento de instrucciones heredados de Llama 3.2 3B Instruct.
- Razonamiento de múltiples pasos orientado a tareas de agente en entornos textuales (por el nombre del experimento, ALFWorld).
- Memoria autorreflexiva (SRmemo): el ajuste parece orientado a que el modelo mantenga y reutilice información de interacciones previas dentro de un episodio.
- Aprendizaje por refuerzo o imitación (ILSR) aplicado al comportamiento del agente, segun la nomenclatura del run.
- Soporte de tool calling y function calling: no confirmado en este checkpoint, aunque el modelo base Llama 3.2 Instruct lo soporta de forma nativa.
- Capacidades multilingües: no disponibles en la documentación de este repositorio.
- Capacidades especiales (modo thinking explícito, visión, audio): no disponibles.

## Casos de uso

- Investigación en agentes textuales: utilizar el checkpoint como punto de partida o referencia para reproducir experimentos de memoria y planificación en entornos tipo ALFWorld, comparando el paso 1.500 con checkpoints posteriores del mismo schedule.
- Reproducibilidad de experimentos: cargar los pesos junto con la configuración y los hashes del directorio resume/ para verificar resultados de un pipeline de ajuste fino con imitación y refuerzo.
- Evaluación de memoria a largo plazo en agentes: probar cómo el modelo retiene y recupera información de interacciones anteriores dentro de un episodio, aprovechando el entrenamiento con SRmemo.
- Baseline para comparativas de fine-tuning: emplear este checkpoint como línea base frente a otros brazos experimentales del mismo repositorio de investigación.
- Prototipado de asistentes con razonamiento secuencial: desplegar el modelo en local para experimentar con cadenas de decisión multi-paso en dominios simulados, sin coste de API.
- Estudio de degradación por checkpoint intermedio: analizar el rendimiento en el paso 1.500 frente al modelo base y frente al checkpoint final, para entender la dinámica de entrenamiento.
- Docencia y formación: usar un modelo de 3B parámetros con licencia Llama 3.2 para ilustrar técnicas de ajuste fino y evaluación de agentes en cursos de IA.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: aproximadamente 7,2 GB solo para pesos, más overhead de activaciones y caché KV; en la práctica, entre 8 y 10 GB para contextos moderados.
- VRAM estimada en cuantización de 8 bits: alrededor de 4 GB; en 4 bits, alrededor de 2,5 GB (aunque este repositorio no publica variantes cuantizadas).
- GPU recomendadas: A100, H100 o L40S para despliegue en fp16 con contexto largo; RTX 4090, RTX 3090 o RTX 4080 para inferencia local en fp16 o 8 bits.
- Cabe en GPU de consumo: sí, en tarjetas con 8 GB o más de VRAM en fp16; en 4 bits podría ejecutarse en GPUs de 4-6 GB, aunque no hay pesos cuantizados publicados en este repositorio.
- Opciones de despliegue: vLLM, TGI, llama.cpp, Ollama y transformers con accelerate, previa conversión de los pesos safetensors a los formatos correspondientes.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| alfworld_Llama-3.2-3B_SRmemo_bs16_ILSR.1500.5214 | 3,6B | No disponible | llama3.2 | Hugging Face (0 descargas) | Checkpoint experimental intermedio, sin benchmarks publicados |
| meta-llama/Llama-3.2-3B-Instruct | 3,2B | 128.000 tokens | llama3.2 | Hugging Face, ampliamente utilizado | Modelo base, con evaluación publicada por Meta |
| Qwen2.5-3B-Instruct | 3,1B | 32.768 tokens (ampliable) | Apache 2.0 | Hugging Face | Alternativa de tamaño similar con licencia permisiva |
| Phi-3.5-mini-instruct | 3,8B | 128.000 tokens | MIT | Hugging Face | Alternativa de tamaño similar con licencia permisiva |

La comparación con el modelo base es la más directa: este checkpoint es un ajuste fino del Llama-3.2-3B-Instruct, por lo que comparte arquitectura y tokenizador, y difiere únicamente en los pesos ajustados para la tarea de agente. Frente a Qwen2.5-3B y Phi-3.5-mini, la diferencia principal es la licencia (Llama 3.2 impone restricciones de uso comercial y de denominación) y la ausencia de benchmarks publicados en este repositorio.

## Limitaciones y advertencias

- Checkpoint intermedio: solo contiene el 28,8 % del schedule de entrenamiento (paso 1.500 de 5.214), por lo que su rendimiento puede ser inferior al de un modelo completamente entrenado.
- Sin benchmarks: no hay resultados de evaluación publicados, lo que impide conocer su calidad real en tareas de agente o generación.
- Sin datos de entrenamiento documentados: se desconoce la composición del dataset, el número de tokens y si hubo fases de alineación adicionales.
- Riesgo de alucinación: inherente a los modelos de 3B parámetros, especialmente en tareas de razonamiento multi-paso y entornos simulados.
- Sesgos: no documentados; el modelo hereda los sesgos del corpus de entrenamiento de Llama 3.2 y del dataset específico de ajuste fino.
- Idiomas: no se especifican los idiomas soportados tras el ajuste fino; el modelo base es multilingüe, pero el ajuste podría haber degradado idiomas distintos del inglés.
- Licencia Llama 3.2: restricciones para uso comercial, obligación de incluir el aviso "Built with Llama" y límites en el número de usuarios mensuales para determinados usos.
- Uso en producción: no recomendado sin una evaluación exhaustiva previa, dado el carácter experimental del checkpoint y la ausencia de documentación de rendimiento.
- Repositorio con 0 descargas y 0 likes: no hay evidencia de uso comunitario ni de validación externa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/patrickamadeus/alfworld_Llama-3.2-3B_SRmemo_bs16_ILSR.1500.5214
- Repositorio de código del experimento: https://github.com/patrickamadeus/imagined-experience
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Licencia Llama 3.2: https://www.llama.com/llama3_2/license/

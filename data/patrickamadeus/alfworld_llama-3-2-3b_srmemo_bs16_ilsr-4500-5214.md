# patrickamadeus/alfworld_Llama-3.2-3B_SRmemo_bs16_ILSR.4500.5214

## Resumen

El modelo `alfworld_Llama-3.2-3B_SRmemo_bs16_ILSR.4500.5214` es un ajuste fino (fine-tune) del modelo base `meta-llama/Llama-3.2-3B-Instruct` de Meta, publicado por el usuario patrickamadeus. Se trata de un checkpoint intermedio de un entrenamiento más largo: concretamente, los pesos corresponden al paso 4.500 de un schedule de 5.214 pasos, por lo que no es un modelo final sino una instantánea parcial del proceso de entrenamiento. El nombre del repositorio sugiere que el ajuste se ha realizado sobre el entorno ALFWorld, un benchmark de tareas agénticas basadas en texto (manipulación de objetos en un hogar simulado), aunque la model card no lo confirma explícitamente.

El modelo conserva la arquitectura y el tamaño del Llama-3.2-3B-Instruct original: 3.606.752.256 parámetros reales según los pesos en safetensors, es decir, aproximadamente 3,6 mil millones de parámetros. El repositorio ocupa 7,2 GB e incluye únicamente los pesos, no el estado del optimizador. La carpeta `resume/` contiene la configuración exacta de entrenamiento, los hashes del dataset y el commit de git, lo que facilita la reproducibilidad.

La relevancia de este modelo es limitada y muy específica: se trata de un artefacto de investigación asociado al repositorio `github.com/patrickamadeus/imagined-experience`, en la rama `repro/srreal`, con el brazo experimental `SRmemo` y el run `srralfmemoown`. No cuenta con descargas ni likes, y su utilidad principal es la reproducibilidad de un experimento concreto de ajuste fino sobre tareas agénticas, no el uso general en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2), según modelo base |
| Parametros totales | 3.606.752.256 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la información proporcionada (el modelo base Llama-3.2-3B-Instruct soporta 128.000 tokens, pero no se confirma para este fine-tune) |
| Tipos de cuantizacion | no disponible (solo se publican pesos en safetensors; no hay GGUF ni cuantizaciones publicadas) |
| Idiomas soportados | no disponibles |
| Licencia | llama3.2 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura subyacente es la del Llama-3.2-3B-Instruct: un transformer decoder-only con atención causal, normalización RMSNorm y activación SwiGLU, en la línea de la familia Llama 3. El fine-tune no modifica la arquitectura, solo los pesos. El checkpoint corresponde al paso 4.500 de un schedule de 5.214 pasos, con un tamaño de batch de 16 (según el sufijo `bs16` del nombre) y el brazo experimental `SRmemo` del run `srralfmemoown`. El nombre también incluye el sufijo `ILSR`, que no se detalla en la model card.

No se especifica en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO. El nombre del repositorio apunta a ALFWorld, un entorno de tareas agénticas textuales, lo que sugiere un ajuste orientado a razonamiento multi-paso y manipulación de objetos en un hogar simulado, pero no hay confirmación explícita. La carpeta `resume/` contiene los hashes del dataset y el commit de git, lo que permite reconstruir el pipeline, pero esos datos no se han publicado en la model card.

## Capacidades

- Generación de texto y razonamiento: hereda las capacidades del Llama-3.2-3B-Instruct base, aunque el fine-tune puede haber alterado su distribución.
- Razonamiento multi-paso y tareas agénticas: el nombre del repositorio (ALFWorld) sugiere entrenamiento específico en entornos de manipulación de objetos y planificación secuencial.
- Memoria de estado (`SRmemo`): el brazo experimental sugiere algún mecanismo de memoria o resumen de estado, no detallado en la model card.
- Soporte de tool calling / function calling: no confirmado para este fine-tune; el modelo base lo soporta parcialmente.
- Capacidades multilingües: no disponibles; el modelo base Llama-3.2 está entrenado principalmente en inglés y otros idiomas, pero no se confirma para este checkpoint.
- Modo thinking: no disponible; no se mencionan etiquetas think en la model card.
- Visión y audio: no soportados (el modelo base es solo texto).

## Casos de uso

- Reproducción de experimentos de investigación: el checkpoint permite replicar el paso 4.500 del run `srralfmemoown` y comparar con otros brazos del mismo estudio, gracias a la carpeta `resume/` con configuración, hashes y commit.
- Evaluación de ajuste fino en tareas agénticas: útil para medir cómo evoluciona el rendimiento en ALFWorld a lo largo del entrenamiento (checkpoint intermedio frente a modelo final).
- Estudio de mecanismos de memoria en agentes: el brazo `SRmemo` sugiere un componente de memoria; el checkpoint permite analizar su efecto en tareas de manipulación de objetos.
- Comparación de checkpoints intermedios: al ser un paso 4.500 de 5.214, sirve para analizar la curva de aprendizaje y la estabilidad del entrenamiento.
- Docencia y experimentación con Llama-3.2-3B: al ser un modelo pequeño (3,6B), cabe en GPUs de consumo y permite experimentar con fine-tunes especializados sin grandes recursos.
- Análisis de reproducibilidad: la inclusión de hashes y commit facilita auditorías de pipelines de entrenamiento en entornos de investigación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: aproximadamente 7,2 GB solo para pesos, más overhead de activaciones y KV cache; en la práctica, entre 8 y 10 GB para contextos cortos.
- VRAM estimada en cuantización de 8 bits: alrededor de 4 GB para pesos; en 4 bits, alrededor de 2,5 GB (aunque no se publican cuantizaciones oficiales, se pueden generar con herramientas estándar).
- GPU recomendadas: RTX 3090, RTX 4090, A10G, L4, A100 40GB o H100 para mayor throughput. Cabe en GPUs de consumo con 8-12 GB de VRAM en cuantización.
- Despliegue: compatible con vLLM, TGI, llama.cpp (tras conversión a GGUF), Ollama (tras conversión) y transformers con `AutoModelForCausalLM`.
- Latencia y throughput: no disponibles; al ser un modelo de 3,6B, se espera un throughput alto en GPUs modernas, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| alfworld_Llama-3.2-3B_SRmemo (este) | 3,6B | no disponible | llama3.2 | Hugging Face, 0 descargas |
| meta-llama/Llama-3.2-3B-Instruct | 3,2B | 128.000 tokens | llama3.2 | Hugging Face, ampliamente usado |
| Qwen2.5-3B-Instruct | 3,1B | 32.768 tokens | Apache 2.0 | Hugging Face, muy usado |
| Phi-3.5-mini-instruct | 3,8B | 128.000 tokens | MIT | Hugging Face, muy usado |

El modelo comparado es un fine-tune de investigación con muy baja disponibilidad (0 descargas, 0 likes) y sin benchmarks publicados; los alternativos son modelos base o instructivos con licencias más permisivas (Apache 2.0, MIT) y amplia adopción. Para uso en producción, los alternativos son claramente preferibles; este checkpoint solo tiene sentido en el contexto de reproducir el experimento `imagined-experience`.

## Limitaciones y advertencias

- Es un checkpoint intermedio (paso 4.500 de 5.214), no un modelo final; su rendimiento puede ser inferior al del modelo completamente entrenado.
- No se han publicado benchmarks, por lo que no hay evidencia cuantitativa de su calidad.
- Licencia llama3.2: impone restricciones de uso comercial y requiere cumplir la política de uso aceptable de Meta; no es una licencia open source permisiva.
- Riesgo de alucinación: heredado del modelo base, especialmente en tareas fuera del dominio de entrenamiento (ALFWorld).
- Idiomas no confirmados: probablemente esté optimizado para inglés, dado el dominio de entrenamiento.
- Sin cuantizaciones oficiales publicadas: requiere conversión manual para GGUF u otros formatos.
- Disponibilidad muy baja (0 descargas): no hay comunidad ni soporte; el autor no ofrece garantías de mantenimiento.
- El estado del optimizador no se publica, solo los pesos; para reanudar el entrenamiento hay que reconstruir el estado desde la configuración en `resume/`.
- Uso en producción no recomendado sin una evaluación exhaustiva previa.

## Enlaces

- Hugging Face: https://huggingface.co/patrickamadeus/alfworld_Llama-3.2-3B_SRmemo_bs16_ILSR.4500.5214
- Repositorio de código: https://github.com/patrickamadeus/imagined-experience (rama `repro/srreal`)
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Licencia Llama 3.2: https://www.llama.com/llama3_2/license/

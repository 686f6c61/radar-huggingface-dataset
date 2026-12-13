# patrickamadeus/alfworld_Llama-3.2-3B_IWMrealshared_bs16_WM.3719.3719_IL.4000.5234

## Resumen

`alfworld_Llama-3.2-3B_IWMrealshared_bs16_WM.3719.3719_IL.4000.5234` es un ajuste fino (fine-tuning) del modelo `meta-llama/Llama-3.2-3B-Instruct` publicado por el usuario `patrickamadeus`. El nombre del repositorio codifica el contexto experimental: se trata de un checkpoint intermedio (paso 4.000 de un schedule de 5.234 pasos) entrenado sobre tareas de ALFWorld, un entorno de referencia para agentes que deben resolver tareas de manipulación de objetos en texto mediante razonamiento multi-paso. El sufijo "IWM" y "WM" sugiere variantes de *world model* (modelo del mundo) e "imagined experience" apunta a un pipeline de entrenamiento con experiencias imaginadas.

El modelo no es un lanzamiento de producto, sino un artefacto de investigación: un checkpoint parcial que el autor conserva para reproducibilidad. El repositorio incluye únicamente los pesos, mientras que el estado del optimizador, las hashes del dataset y el commit de git quedan en la máquina de entrenamiento (según la model card, en la carpeta `resume/`). Con 3.606.752.256 parámetros reales y 7,2 GB de repositorio, hereda la arquitectura y la licencia Llama 3.2 del modelo base.

Su relevancia es acotada: sirve como evidencia empírica de una línea de investigación concreta (entrenamiento de agentes con modelos del mundo imaginados sobre ALFWorld) y como punto de partida para quien quiera reproducir o continuar el experimento. No está pensado para uso general ni para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Llama 3.2, no detallada en la model card) |
| Parametros totales | 3.606.752.256 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (el modelo base Llama 3.2 3B Instruct soporta 128k, pero la model card no lo confirma para este checkpoint) |
| Tipos de cuantizacion | No disponible (solo se publican pesos en safetensors; no hay GGUF ni cuantizaciones oficiales) |
| Idiomas soportados | No disponible |
| Licencia | llama3.2 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Llama 3.2 3B Instruct, un transformer decoder-only con atención por grupos (GQA) y tokenizador BPE de Llama 3. La model card de este checkpoint no aporta detalles adicionales sobre la arquitectura, por lo que cualquier especificación más fina (número de capas, dimensión oculta, cabezas de atención) debe consultarse en la model card del modelo base.

El entrenamiento se realizó sobre el entorno ALFWorld con un schedule de 5.234 pasos, del cual se publica el checkpoint del paso 4.000. El identificador del run (`srralfabreal`, brazo `IWM`, rama `repro/srreal` del repositorio `github.com/patrickamadeus/imagined-experience`) indica que se trata de una reproducción de un experimento de "experiencia imaginada" con un modelo del mundo compartido y un modelo del mundo adicional (sufijos `IWMrealshared` y `WM.3719.3719`). El tamaño de batch es 16 (`bs16`). No se especifican en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento multi-paso orientado a tareas de agente en entornos tipo ALFWorld (manipulación de objetos descritos en texto).
- Planificación de acciones secuenciales en un entorno simulado de texto, presumiblemente con soporte para el formato de observación/acción de ALFWorld.
- Herencia de las capacidades del modelo base Llama 3.2 3B Instruct: instrucciones, código básico y matemáticas elementales, aunque el ajuste fino sobre ALFWorld puede haber degradado parcialmente estas habilidades generales.
- Soporte de tool calling: no confirmado para este checkpoint; el modelo base lo soporta de forma limitada, pero el ajuste específico no lo garantiza.
- Capacidades multilingües: no disponibles; el ajuste se realizó sobre un entorno en inglés (ALFWorld) y la model card no declara idiomas.
- Capacidades especiales (visión, audio, thinking mode): no disponibles.

## Casos de uso

- Reproducción de experimentos de agentes con modelos del mundo: el checkpoint permite reanudar o comparar la curva de aprendizaje en el paso 4.000 frente a otros brazos del mismo run (`IWM`, `repro/srreal`), útil para investigación en aprendizaje por refuerzo con experiencias imaginadas.
- Evaluación de agentes en ALFWorld: sirve como política entrenada para medir tasas de éxito en las seis familias de tareas del entorno (Pick & Place, Heat, Cool, Clean, Examine, Pick Two).
- Estudio de degradación por ajuste fino: al ser un checkpoint intermedio de un modelo pequeño, permite analizar cómo el entrenamiento sobre tareas de agente afecta a las capacidades generales del modelo base (olvido catastrófico).
- Baseline en investigación de world models: el sufijo `WM` y la rama `imagined-experience` lo convierten en una referencia para comparar políticas entrenadas con y sin modelo del mundo.
- Generación de trayectorias sintéticas: puede emplearse para producir rollouts de agente en texto que alimenten datasets de entrenamiento o análisis de errores.
- Docencia y divulgación: ejemplo concreto de fine-tuning de un modelo de 3B sobre un entorno de agente, útil para explicar pipelines de entrenamiento y reproducibilidad (config, hashes y commit en `resume/`).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: aproximadamente 7,2 GB solo para pesos, más overhead de activaciones y caché KV; en la práctica, 10-12 GB para contextos moderados.
- Cuantización a 8 bits: unos 4 GB de pesos; a 4 bits: unos 2 GB, aunque no se publican versiones GGUF oficiales y habría que generarlas a partir de los safetensors.
- GPU recomendadas: A100 40/80 GB, H100 o L40S para entrenamiento o evaluación a gran escala; RTX 4090 (24 GB) y RTX 3090 (24 GB) suficientes para inferencia en FP16.
- Cabe en GPU de consumo: sí, en RTX 4090, RTX 3090, RTX 4080 (16 GB) e incluso RTX 4060 Ti (16 GB) con cuantización.
- Opciones de despliegue: vLLM, TGI, llama.cpp u Ollama (requiere convertir los safetensors a GGUF), y Transformers con `AutoModelForCausalLM` para uso directo.
- Latencia y throughput: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Entrenamiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este checkpoint (alfworld_Llama-3.2-3B_IWM) | 3,6B | No disponible | Fine-tuning sobre ALFWorld, paso 4.000/5.234 | llama3.2 | Hugging Face, 0 descargas |
| meta-llama/Llama-3.2-3B-Instruct | 3,2B | 128k | Instrucción general (SFT + RLHF) | llama3.2 | Hugging Face, ampliamente usado |
| Qwen2.5-3B-Instruct | 3,1B | 32k | Instrucción general multilingüe | Apache 2.0 | Hugging Face |
| Phi-3.5-mini-instruct | 3,8B | 128k | Instrucción general | MIT | Hugging Face |

La comparación es desigual: este checkpoint es un artefacto de investigación especializado en ALFWorld, mientras que los alternativos son modelos de instrucción general. No hay datos de rendimiento publicados para el checkpoint que permitan una comparación cuantitativa.

## Limitaciones y advertencias

- Checkpoint intermedio: corresponde al paso 4.000 de 5.234, por lo que no es el modelo final del run y puede presentar un rendimiento inferior al de un entrenamiento completado.
- Especialización estrecha: el ajuste sobre ALFWorld puede degradar las capacidades generales del modelo base (instrucciones, código, matemáticas) por olvido catastrófico.
- Sin datos de evaluación: no se publican benchmarks, tasas de éxito en ALFWorld ni métricas de calidad, lo que impide validar su rendimiento.
- Idiomas no declarados: la model card no especifica idiomas soportados; el entorno de entrenamiento es en inglés, por lo que el uso en castellano no está garantizado.
- Riesgo de alucinación: como todo modelo generativo, puede producir acciones o razonamientos plausibles pero incorrectos, especialmente fuera del dominio de ALFWorld.
- Licencia Llama 3.2: el uso comercial está sujeto a la Llama 3.2 Community License, que impone restricciones (por ejemplo, la denominación "Built with Llama" y límites para entidades con más de 700 millones de usuarios mensuales).
- Repositorio sin mantenimiento aparente: 0 descargas y 0 likes, creado y actualizado en la misma fecha, sin pipeline declarado ni documentación adicional más allá de la model card mínima.
- Estado del optimizador no incluido: no es posible reanudar el entrenamiento exactamente desde este checkpoint sin la carpeta `resume/` de la máquina original.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/patrickamadeus/alfworld_Llama-3.2-3B_IWMrealshared_bs16_WM.3719.3719_IL.4000.5234
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Repositorio de código del autor (referenciado en la model card): https://github.com/patrickamadeus/imagined-experience
- Licencia Llama 3.2: https://www.llama.com/llama3_2/license/
- ALFWorld (entorno de referencia): https://alfworld.github.io/

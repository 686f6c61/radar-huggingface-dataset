# patrickamadeus/webshop_Llama-3.2-3B_MemoSimR3S4_bs4_ILSR.1000.5080

## Resumen

webshop_Llama-3.2-3B_MemoSimR3S4_bs4_ILSR.1000.5080 es un ajuste fino (fine-tune) del modelo meta-llama/Llama-3.2-3B-Instruct, publicado por el usuario patrickamadeus en Hugging Face. Se trata de un checkpoint intermedio: el autor indica que son los pesos correspondientes al paso 1.000 de un entrenamiento con un total de 5.080 pasos, dentro de una ejecución identificada como NR_RUN=srrwsmemoqr3s4, en la rama repro/srreal del repositorio github.com/patrickamadeus/imagined-experience. El nombre del modelo sugiere un entrenamiento orientado al entorno WebShop (comercio electrónico simulado), probablemente en el contexto de investigación sobre agentes y experiencia imaginada.

El modelo hereda la arquitectura y el tamaño del Llama 3.2 3B Instruct original: un transformer denso de aproximadamente 3.212 millones de parámetros. No se trata de un modelo nuevo con arquitectura propia, sino de una variante especializada cuyos detalles de entrenamiento (datos, hiperparámetros, objetivo) no están documentados en la model card más allá de la referencia al repositorio de código.

Su relevancia es limitada para uso general: es un artefacto de investigación con cero descargas y cero likes en el momento de la consulta, sin pipeline declarado ni idiomas especificados. Resulta útil principalmente para reproducir experimentos del repositorio imagined-experience o para estudiar el efecto de un ajuste fino parcial sobre Llama 3.2 3B Instruct en tareas de agente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Llama 3.2 3B Instruct) |
| Parametros totales | 3.212.749.824 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base Llama 3.2 3B Instruct soporta 128.000 tokens, pero no se confirma para este fine-tune) |
| Tipos de cuantizacion | no disponible (solo se publican pesos safetensors; no se listan versiones GGUF, AWQ ni GPTQ) |
| Idiomas soportados | no disponibles |
| Licencia | llama3.2 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de meta-llama/Llama-3.2-3B-Instruct, un transformer decoder-only denso con normalización RMSNorm, atención con RoPE y activación SwiGLU, de aproximadamente 3.200 millones de parámetros. El fine-tune no introduce cambios arquitectónicos conocidos; se limita a actualizar los pesos mediante entrenamiento supervisado (el nombre incluye "ILSR", que sugiere alguna variante de aprendizaje por imitación o refuerzo, pero no se detalla en la información disponible).

Los datos de entrenamiento no están descritos en la model card. El autor solo indica que se trata del paso 1.000 de un schedule de 5.080 pasos, con batch size 4 (bs4 en el nombre) y una ejecución concreta identificada como MemoSimR3S4. El repositorio resume/ contiene la configuración exacta, los hashes del dataset y el commit de git, pero esa información no se ha incluido en la ficha. No se documenta el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO. El nombre "webshop" apunta a un ajuste sobre el benchmark WebShop de agentes de compra, y "MemoSim" a algún mecanismo de memoria o simulación, pero son inferencias no confirmadas.

## Capacidades

- Generación de texto y razonamiento conversacional heredados de Llama 3.2 3B Instruct.
- Capacidad de seguir instrucciones y mantener diálogos multi-turno, según el modelo base.
- Posible especialización en tareas de agente para entornos de comercio electrónico simulado (WebShop), a juzgar por el nombre del checkpoint; no confirmado en la model card.
- Soporte de tool calling y function calling: no documentado para este fine-tune; el modelo base Llama 3.2 Instruct sí lo soporta, pero no se garantiza que el ajuste lo preserve.
- Capacidades multilingües: no disponibles; el modelo base soporta varios idiomas, pero no se especifica para esta variante.
- No se documentan modos especiales (thinking, visión, audio) ni capacidades adicionales.

## Casos de uso

- Reproducción de experimentos del repositorio imagined-experience: cargar este checkpoint en el paso 1.000 para comparar curvas de aprendizaje o validar la rama repro/srreal frente a otros pasos del mismo entrenamiento.
- Investigación sobre agentes en WebShop: evaluar el comportamiento del modelo en tareas de compra simulada y analizar si el ajuste parcial mejora la selección de productos o la navegación respecto al modelo base.
- Estudio de ajuste fino parcial: analizar qué capacidades se conservan y cuáles se degradan tras 1.000 pasos de entrenamiento sobre un modelo Instruct de 3B.
- Punto de partida para continuar el entrenamiento: reanudar desde este checkpoint usando la configuración guardada en resume/ para completar los 5.080 pasos del schedule.
- Evaluación comparativa de checkpoints intermedios: medir métricas de tarea en distintos pasos del mismo run para decidir en qué punto detener el entrenamiento.
- Docencia y experimentación académica: usar un modelo pequeño (3B) con licencia Llama 3.2 para prácticas de fine-tuning y evaluación de agentes sin requerir infraestructura grande.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 6,5 GB solo para pesos, más overhead de activaciones y caché KV; en la práctica se recomiendan 10-12 GB.
- Cuantización a 8 bits: unos 3,5-4 GB de pesos; a 4 bits: unos 2-2,5 GB, aunque no se publican versiones cuantizadas oficiales.
- GPU recomendadas: A100, H100 o L40S para despliegue en producción; RTX 4090, RTX 3090 o RTX 4080 para uso local en fp16.
- Cabe en GPU de consumo: sí, en RTX 3060 12 GB, RTX 4070, RTX 4090 y similares, especialmente con cuantización.
- Opciones de despliegue: vLLM, TGI, llama.cpp u Ollama (requiere convertir los pesos a GGUF, ya que solo se publican safetensors), Transformers con PyTorch.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| webshop_Llama-3.2-3B_MemoSimR3S4_bs4_ILSR.1000.5080 | 3.212 M | no disponible | llama3.2 | Hugging Face (0 descargas) |
| meta-llama/Llama-3.2-3B-Instruct | 3.212 M | 128.000 tokens | llama3.2 | Hugging Face, ampliamente usado |
| Qwen2.5-3B-Instruct | 3.090 M | 32.768 tokens (ampliable) | Apache 2.0 | Hugging Face |
| Phi-3.5-mini-instruct | 3.820 M | 128.000 tokens | MIT | Hugging Face |

El modelo comparado más directo es su propio base, Llama-3.2-3B-Instruct, del que hereda pesos y licencia pero del que se diferencia por un ajuste fino especializado y un checkpoint intermedio. Frente a Qwen2.5-3B-Instruct y Phi-3.5-mini-instruct, este fine-tune no ofrece datos de rendimiento que permitan una comparación objetiva.

## Limitaciones y advertencias

- Checkpoint intermedio: solo contiene los pesos del paso 1.000 de 5.080; no es un modelo final ni se ha validado su convergencia.
- Sin documentación de datos de entrenamiento: no se conocen la composición del dataset, los filtros aplicados ni posibles sesgos introducidos.
- Riesgo de alucinación: inherente a los modelos de 3B y no evaluado para este fine-tune.
- Capacidades degradadas potenciales: el ajuste sobre una tarea específica (WebShop) puede reducir el rendimiento en tareas generales respecto al modelo base.
- Idiomas no especificados: no se garantiza un comportamiento multilingüe correcto.
- Licencia llama3.2: impone restricciones de uso comercial y obligaciones de atribución; es necesario revisar los términos de Meta antes de cualquier despliegue en producción.
- Sin pipeline declarado, cero descargas y cero likes: no hay evidencia de uso ni validación por parte de la comunidad.
- No se publican versiones cuantizadas ni GGUF, lo que complica el despliegue en entornos con llama.cpp u Ollama sin conversión previa.
- El estado del optimizador no se incluye, solo los pesos; para reanudar el entrenamiento hay que reconstruirlo a partir de la configuración en resume/.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/patrickamadeus/webshop_Llama-3.2-3B_MemoSimR3S4_bs4_ILSR.1000.5080
- Repositorio de código: https://github.com/patrickamadeus/imagined-experience
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct

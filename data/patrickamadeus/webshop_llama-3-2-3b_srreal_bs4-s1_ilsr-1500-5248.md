# patrickamadeus/webshop_Llama-3.2-3B_SRreal_bs4-s1_ILSR.1500.5248

## Resumen

webshop_Llama-3.2-3B_SRreal_bs4-s1_ILSR.1500.5248 es un checkpoint de ajuste fino (fine-tuning) del modelo meta-llama/Llama-3.2-3B-Instruct, publicado por el usuario patrickamadeus en Hugging Face. Se trata de un artefacto de investigación: los pesos corresponden al paso 1.500 de un calendario de entrenamiento de 5.248 pasos, dentro de una ejecución identificada como `srrws_s1`, brazo `SRreal`, en la rama `repro/srreal` del repositorio github.com/patrickamadeus/imagined-experience. El nombre sugiere un entrenamiento orientado a la tarea WebShop (navegación y compra en entornos web simulados), aunque la model card no lo confirma explícitamente.

El modelo conserva la arquitectura y el tamaño del base: un transformer decoder-only de 3.606.752.256 parámetros (aproximadamente 3,2 mil millones en terminología comercial), pesos en safetensors y un repositorio de 7,2 GB. No se documentan ni la longitud de contexto efectiva tras el ajuste, ni los idiomas, ni los datos de entrenamiento más allá de las referencias al repositorio y a los hashes del dataset.

Su relevancia es limitada fuera del contexto de la investigación que lo origina: no es un modelo listo para producción, carece de benchmarks publicados, tiene cero descargas y cero likes, y se distribuye únicamente como pesos intermedios sin estado del optimizador. Resulta útil para reproducir experimentos de ajuste fino sobre Llama 3.2 3B Instruct y para estudiar la evolución del entrenamiento en un punto intermedio del calendario.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Llama 3.2 3B Instruct) |
| Parametros totales | 3.606.752.256 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible (el base soporta 128.000 tokens; no se confirma tras el ajuste) |
| Tipos de cuantizacion | no disponible (solo se publican pesos safetensors; no hay GGUF ni cuantizaciones oficiales) |
| Idiomas soportados | no disponible |
| Licencia | llama3.2 (Llama 3.2 Community License) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Llama 3.2 3B Instruct: un transformer decoder-only denso con atención por grupos (GQA), normalización RMSNorm y activación SwiGLU, entrenado originalmente por Meta con un corpus multilingüe y posteriormente alineado mediante SFT y RLHF/DPO. Este checkpoint no modifica esa arquitectura; solo sustituye los pesos por los resultantes de un ajuste fino adicional.

El entrenamiento documentado en la model card es mínimo en detalles: paso 1.500 de 5.248, ejecución `srrws_s1`, brazo `SRreal`, rama `repro/srreal` del repositorio `imagined-experience`. El prefijo `webshop` y el sufijo `ILSR` apuntan a un experimento de aprendizaje por imitación o refuerzo sobre la tarea WebShop, pero la ficha no especifica el número de tokens de entrenamiento, la composición del dataset, la presencia de RLHF/DPO ni innovaciones técnicas como decodificación especulativa o atención lineal. El directorio `resume/` del repositorio contiene la configuración exacta, los hashes del dataset y el commit de git, lo que permite reproducir el experimento, pero esa información no se reproduce en la model card.

## Capacidades

- Generación de texto y razonamiento conversacional heredados de Llama 3.2 3B Instruct.
- Generación de código y matemáticas básicas, con el nivel propio de un modelo de 3B parámetros.
- Soporte de tool calling y function calling según el formato de plantilla de Llama 3.2 Instruct (no verificado tras el ajuste).
- Capacidad de seguir instrucciones multi-turno dentro de la ventana de contexto del base.
- Capacidades multilingües heredadas del base (oficialmente ocho idiomas en Llama 3.2), sin confirmación específica para este checkpoint.
- Orientación presumible a tareas de agente en entornos web (WebShop), no documentada formalmente en la model card.
- No se documentan modos de razonamiento explícito (thinking), visión ni audio.

## Casos de uso

- Reproducción de experimentos de ajuste fino: cargar el checkpoint en el paso 1.500 y continuar el entrenamiento con la configuración de `resume/` para validar la curva de aprendizaje del brazo `SRreal`.
- Investigación en agentes web: evaluar el comportamiento del modelo en tareas de navegación y compra simulada (WebShop) comparándolo con el checkpoint final de los 5.248 pasos.
- Análisis de deriva durante el entrenamiento: comparar respuestas de este checkpoint intermedio con las del modelo base para medir cuánto cambia el comportamiento en 1.500 pasos.
- Baseline en estudios de imitación o refuerzo: usar estos pesos como referencia intermedia en experimentos que comparen distintas estrategias de alineación.
- Pruebas de integración con vLLM o TGI en entornos de laboratorio: el tamaño de 3B permite desplegarlo en una sola GPU para validar pipelines de inferencia antes de escalar.
- Docencia y divulgación: ilustrar el ciclo de vida de un fine-tuning sobre Llama 3.2 mostrando checkpoints intermedios y su evaluación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada en fp16/bf16: unos 7,2 GB solo para pesos, más overhead de activaciones y caché KV; en la práctica, 10-12 GB para inferencia cómoda.
- VRAM estimada en cuantización de 8 bits: alrededor de 4 GB de pesos; en 4 bits, unos 2 GB, aunque no se publican versiones GGUF oficiales.
- GPU recomendadas: A100 40 GB, H100 o L40S para entrenamiento y evaluación a gran escala; RTX 4090, RTX 3090 o RTX 4080 para inferencia en fp16.
- Cabe en GPU de consumo: sí, en RTX 3060 12 GB, RTX 4070 12 GB o superiores; en 8 GB requiere cuantización.
- Opciones de despliegue: vLLM, TGI, llama.cpp u Ollama tras convertir los pesos a GGUF (conversión no publicada por el autor).
- Latencia y throughput: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| webshop_Llama-3.2-3B_SRreal_bs4-s1_ILSR.1500.5248 | 3,6 B | no disponible | llama3.2 | Hugging Face, checkpoint intermedio |
| meta-llama/Llama-3.2-3B-Instruct | 3,2 B | 128.000 tokens | llama3.2 | Hugging Face, modelo oficial |
| Qwen2.5-3B-Instruct | 3,1 B | 32.768 tokens (128K con RoPE scaling) | Apache 2.0 | Hugging Face, modelo oficial |
| Phi-3.5-mini-instruct | 3,8 B | 128.000 tokens | MIT | Hugging Face, modelo oficial |

La comparación relevante es con el propio modelo base: este checkpoint es un estado intermedio de entrenamiento, sin evaluación publicada, por lo que no puede contrastarse su rendimiento con el de las alternativas comerciales o de investigación de la misma categoría.

## Limitaciones y advertencias

- Checkpoint intermedio: corresponde al paso 1.500 de 5.248, por lo que no representa el resultado final del experimento y puede mostrar un comportamiento inestable o incompleto.
- Sin benchmarks ni evaluaciones publicadas: no hay evidencia de rendimiento en ninguna tarea.
- Sin datos sobre sesgos, alucinación o calidad multilingüe específicos de este ajuste; hereda los del base, pero no se han medido.
- La licencia llama3.2 impone restricciones de uso comercial y obligaciones de atribución; conviene revisar la Llama 3.2 Community License antes de cualquier despliegue.
- No se publican cuantizaciones ni conversiones a GGUF, lo que limita el despliegue en entornos con poca VRAM.
- El estado del optimizador no está incluido; reanudar el entrenamiento exactamente requiere la configuración de `resume/` y el mismo entorno.
- Cero descargas y cero likes: no hay comunidad ni soporte detrás del modelo.
- Riesgo de sobreajuste a la tarea WebShop si el ajuste se realizó solo con ese dataset, con posible degradación en tareas generales.

## Enlaces

- Hugging Face: https://huggingface.co/patrickamadeus/webshop_Llama-3.2-3B_SRreal_bs4-s1_ILSR.1500.5248
- Repositorio del experimento: https://github.com/patrickamadeus/imagined-experience
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct

# patrickamadeus/webshop_Llama-3.2-3B_MemoSim_bs4-s2_ILSR.500.5053

## Resumen

webshop_Llama-3.2-3B_MemoSim_bs4-s2_ILSR.500.5053 es un checkpoint intermedio de un ajuste fino (fine-tuning) sobre el modelo Meta Llama-3.2-3B-Instruct, publicado por el usuario patrickamadeus en Hugging Face. No se trata de un modelo original ni de una versión final: son los pesos correspondientes al paso 500 de un plan de entrenamiento de 5.053 pasos, dentro de un experimento denominado "MemoSim" (brazo de un run identificado como srrwsmemoq_s2) sobre la rama `repro/srreal` del repositorio github.com/patrickamadeus/imagined-experience.

El nombre del repositorio sugiere que el entrenamiento está orientado a tareas de tipo WebShop (entornos de compra simulada y agentes que interactúan con una web), y la etiqueta "MemoSim" apunta a alguna variante de simulación de memoria o experiencia imaginada. Sin embargo, la model card no describe el dataset, la metodología ni los objetivos del ajuste, por lo que estas interpretaciones son inferencias a partir de la nomenclatura y no datos confirmados.

Por su naturaleza (checkpoint intermedio de un experimento de investigación, con 0 descargas y 0 likes en el momento de la consulta), el modelo debe considerarse material de trabajo reproducible más que un modelo listo para producción. La relevancia práctica es limitada fuera del contexto del proyecto que lo genera; su interés principal es la reproducibilidad del experimento y la posibilidad de inspeccionar el estado del entrenamiento en un punto concreto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Llama-3.2-3B-Instruct) |
| Parametros totales | 3.606.752.256 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base Llama-3.2-3B-Instruct soporta 128k tokens, pero el ajuste podria no conservarlo) |
| Tipos de cuantizacion | no disponible (solo se publican pesos safetensors; no hay GGUF ni cuantizaciones oficiales) |
| Idiomas soportados | no disponible |
| Licencia | llama3.2 (Llama 3.2 Community License) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Llama-3.2-3B-Instruct: un transformer decoder-only denso con 3.606.752.256 parametros, atención por grupos (GQA) y tokenizador de Llama 3. El checkpoint publicado no modifica esa arquitectura; solo contiene los pesos resultantes de un ajuste fino parcial.

El entrenamiento corresponde al paso 500 de un plan de 5.053 pasos, dentro del run `srrwsmemoq_s2`, brazo `MemoSim`, rama `repro/srreal` del repositorio `patrickamadeus/imagined-experience`. El autor indica que solo se publican los pesos y que el estado del optimizador permanece en la máquina de entrenamiento; el directorio `resume/` del repositorio contiene la configuración exacta de entrenamiento, los hashes del dataset y el commit de git. No se especifican en la model card el número de tokens de entrenamiento, la composición del dataset, ni si se emplearon técnicas de RLHF, DPO o ajuste supervisado. Tampoco se documentan innovaciones técnicas propias (decodificación especulativa, atención lineal, etc.).

## Capacidades

- Generación de texto y conversación multi-turno, heredadas del modelo base Llama-3.2-3B-Instruct.
- Razonamiento básico, código y matemáticas a nivel de un modelo de 3B parámetros (no verificado en este checkpoint).
- Soporte de tool calling y function calling heredado del modelo Instruct de origen (no verificado tras el ajuste).
- Capacidades de agente y razonamiento multi-paso, presumiblemente reforzadas por el entrenamiento orientado a WebShop, aunque no documentadas.
- Capacidades multilingües del modelo base (8 idiomas oficiales en Llama 3.2), no verificadas en este checkpoint.
- No se documentan capacidades de visión, audio ni modo de razonamiento explícito (etiquetas think) en la información disponible.

## Casos de uso

- Reproducción de experimentos de investigación: cargar el checkpoint en el paso 500 para comparar curvas de aprendizaje con otros brazos del run `srrwsmemoq_s2` y validar la reproducibilidad del entrenamiento.
- Estudio de agentes en entornos WebShop: evaluar el comportamiento del modelo en tareas de compra simulada a mitad de entrenamiento y contrastarlo con el checkpoint final.
- Análisis de dinámica de ajuste fino: inspeccionar cómo evolucionan los pesos y las respuestas entre el paso 500 y el modelo base para estudiar olvido catastrófico o deriva de comportamiento.
- Punto de partida para ajustes posteriores: usar este checkpoint como inicialización en experimentos que requieran un modelo parcialmente adaptado a tareas de agente.
- Docencia y formación: ilustrar en un curso el ciclo de vida de un fine-tuning y el papel de los checkpoints intermedios.
- Pruebas de infraestructura de despliegue: validar pipelines de inferencia (vLLM, TGI, llama.cpp) con un modelo de 3B parámetros antes de pasar a modelos mayores.
- No se recomienda su uso en producción, atención al cliente ni generación de código crítica, dado que es un checkpoint intermedio sin evaluación publicada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: aproximadamente 7,2 GB solo para pesos, más overhead de activaciones y caché KV (en torno a 9-11 GB en total para contextos moderados).
- VRAM estimada en cuantización de 8 bits: unos 4 GB; en 4 bits (si se generan cuantizaciones propias con herramientas como llama.cpp o bitsandbytes): unos 2,5-3 GB.
- GPU recomendadas: A100, H100 o L40S para entrenamiento y evaluación a gran escala; RTX 4090, RTX 3090 o RTX 4080 para inferencia en FP16.
- Cabe en GPU de consumo: sí, en RTX 4090/3090 en FP16 y en GPUs con 8 GB o más si se cuantiza a 4 u 8 bits.
- Opciones de despliegue: transformers (PyTorch), vLLM, TGI y llama.cpp/Ollama tras convertir los pesos a GGUF (no se distribuyen cuantizaciones oficiales).
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| webshop_Llama-3.2-3B_MemoSim_bs4-s2_ILSR.500.5053 | 3.606.752.256 | no disponible | llama3.2 | Hugging Face (0 descargas) | Checkpoint intermedio de investigación, sin evaluación publicada |
| meta-llama/Llama-3.2-3B-Instruct | 3.212.752.896 | 128k tokens | llama3.2 | Hugging Face (oficial) | Modelo base de referencia, evaluado y ampliamente desplegado |
| Qwen2.5-3B-Instruct | ~3.090 millones | 32k tokens | Apache 2.0 | Hugging Face | Alternativa abierta con licencia permisiva y buen rendimiento en código y matemáticas |
| Phi-3.5-mini-instruct | 3.820 millones | 128k tokens | MIT | Hugging Face | Alternativa de tamaño similar con licencia permisiva |

La comparación con el modelo base es la más directa: este checkpoint hereda su arquitectura pero no cuenta con la evaluación oficial ni con el soporte de la comunidad del modelo original.

## Limitaciones y advertencias

- Es un checkpoint intermedio (paso 500 de 5.053): su calidad final es desconocida y probablemente inferior a la del modelo completamente entrenado.
- No se documentan sesgos, datos de entrenamiento ni procesos de alineación adicionales; los sesgos del modelo base Llama-3.2 pueden persistir o amplificarse.
- Riesgo de alucinación no evaluado; no hay benchmarks que cuantifiquen su fiabilidad.
- La licencia llama3.2 impone restricciones de uso comercial y obligaciones de atribución ("Built with Llama"); es necesario revisar los términos de la Llama 3.2 Community License antes de cualquier uso.
- No se distribuyen cuantizaciones oficiales ni versiones GGUF; cualquier conversión corre a cargo del usuario.
- El repositorio tiene 0 descargas y 0 likes, sin mantenimiento documentado; el soporte de la comunidad es prácticamente nulo.
- No se especifican los idiomas soportados tras el ajuste; el comportamiento multilingüe podría haberse degradado.
- No apto para producción sin una evaluación exhaustiva previa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/patrickamadeus/webshop_Llama-3.2-3B_MemoSim_bs4-s2_ILSR.500.5053
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Repositorio del proyecto: https://github.com/patrickamadeus/imagined-experience
- Licencia Llama 3.2: https://www.llama.com/llama3_2/license/

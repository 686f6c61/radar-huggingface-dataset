# patrickamadeus/webshop_Llama-3.2-3B_SRmemo_bs4-s1_ILSR.4000.5297

## Resumen

webshop_Llama-3.2-3B_SRmemo_bs4-s1_ILSR.4000.5297 es un checkpoint de ajuste fino (fine-tuning) del modelo meta-llama/Llama-3.2-3B-Instruct, publicado por el usuario patrickamadeus en Hugging Face. El nombre del repositorio indica que se trata de un experimento de aprendizaje por refuerzo o de memoria episódica aplicado sobre el entorno WebShop, un benchmark de agentes que deben navegar una tienda online simulada para comprar productos a partir de instrucciones en lenguaje natural. El sufijo SRmemo apunta a una variante de memoria ("semantic/structured memory") dentro de una rama de reproducción (repro/srreal) de un repositorio personal de investigación.

El checkpoint corresponde al paso 4.000 de una planificación de 5.297 pasos, por lo que no es un modelo final sino un estado intermedio de entrenamiento. Solo se publican los pesos; el estado del optimizador permanece en la máquina de entrenamiento. La carpeta `resume/` contiene la configuración exacta de entrenamiento, los hashes del dataset y el commit de git, lo que facilita la reproducibilidad.

Por su naturaleza experimental y por contar con cero descargas y cero "likes" en el momento de la consulta, debe considerarse un artefacto de investigación más que un modelo listo para producción. Su interés principal radica en documentar una trayectoria de entrenamiento concreta sobre Llama 3.2 3B Instruct orientada a tareas de agente en entornos de compra.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Llama 3.2 3B Instruct) |
| Parametros totales | 3.606.752.256 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base Llama 3.2 3B Instruct soporta 128.000 tokens) |
| Tipos de cuantizacion | no disponible (pesos en safetensors sin cuantizar en el repo) |
| Idiomas soportados | no disponibles |
| Licencia | llama3.2 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Llama 3.2 3B Instruct: un transformer decoder-only con atención por grupos (GQA) y tokenizador BPE, del que se heredan los 3.606.752.256 parámetros. Sobre esa base, el autor aplica un ajuste fino cuyo detalle exacto no se explicita en la model card más allá de la nomenclatura del run (NR_RUN=srrwsmemo_s1, arm SRmemo, branch repro/srreal). El nombre del repositorio sugiere un entrenamiento por refuerzo con memoria estructurada sobre el entorno WebShop, con tamaño de batch 4 y semilla 1, según la convención bs4-s1.

El checkpoint publicado corresponde al paso 4.000 de 5.297, es decir, aproximadamente el 75,5 % del plan de entrenamiento. No se especifican en la información disponible el número de tokens vistos, la composición del dataset, ni si hubo RLHF, DPO u otra fase de alineamiento adicional. La carpeta `resume/` del repositorio contiene la configuración de entrenamiento, los hashes de los datos y el commit de git, que son los artefactos que permitirían reconstruir el proceso.

## Capacidades

- Generación de texto y razonamiento conversacional heredados de Llama 3.2 3B Instruct.
- Ejecución de tareas de agente en entornos de compra simulados (WebShop), presumiblemente con selección de acciones y navegación multi-paso.
- Memoria episódica o estructurada según la variante SRmemo, orientada a mantener información entre pasos de una trayectoria.
- Soporte de tool calling y function calling heredado del modelo base Instruct (no verificado específicamente en este checkpoint).
- Capacidades multilingües del modelo base (no verificadas en este ajuste).
- No se documentan capacidades de visión, audio ni modo de razonamiento explícito en la información disponible.

## Casos de uso

- Investigación en agentes de compra: el checkpoint sirve para reproducir y analizar la curva de aprendizaje en WebShop en el paso 4.000, comparándola con otros brazos del mismo run.
- Estudio de memoria en agentes: la variante SRmemo permite evaluar cómo afecta una memoria estructurada a la tasa de éxito en tareas de múltiples pasos.
- Reproducibilidad de experimentos: junto con `resume/`, permite reanudar el entrenamiento desde el paso 4.000 en la máquina original y verificar los hashes del dataset.
- Baseline para comparativas de RL: útil como punto de referencia intermedio frente al modelo base sin ajustar y frente al checkpoint final del run.
- Evaluación de robustez en entornos simulados: permite medir la degradación o mejora frente a Llama 3.2 3B Instruct en tareas de seguimiento de instrucciones dentro de WebShop.
- Docencia y divulgación: ejemplo práctico de fine-tuning de un modelo de 3B con licencia Llama 3.2 para tareas de agente, con artefactos de configuración publicados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: en torno a 7,2 GB solo para pesos, más overhead de activaciones y KV cache.
- VRAM estimada en cuantización de 8 bits: aproximadamente 4 GB; en 4 bits, en torno a 2,5 GB (estimaciones a partir del recuento de parámetros, no verificadas en este checkpoint).
- GPU recomendadas: A100, H100 o L40S para entrenamiento o evaluación a gran escala; RTX 4090, RTX 3090 o RTX 4080 para inferencia en fp16.
- Cabe en GPU de consumo: sí, en tarjetas con 8 GB o más en fp16 y en tarjetas con 4-6 GB si se cuantiza.
- Opciones de despliegue: vLLM, TGI, llama.cpp, Ollama y transformers, siempre que se respete la licencia Llama 3.2.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| webshop_Llama-3.2-3B_SRmemo_bs4-s1_ILSR.4000.5297 | 3.606.752.256 | no disponible | llama3.2 | Hugging Face (0 descargas) |
| meta-llama/Llama-3.2-3B-Instruct | 3.210.000.000 aprox. | 128.000 tokens | llama3.2 | Hugging Face, ampliamente usado |
| Qwen2.5-3B-Instruct | 3.090.000.000 aprox. | 32.768 tokens | Apache 2.0 | Hugging Face |
| Phi-3.5-mini-instruct | 3.820.000.000 aprox. | 128.000 tokens | MIT | Hugging Face |

La comparación con los modelos anteriores es orientativa: el checkpoint aquí descrito es un ajuste fino experimental sobre Llama 3.2 3B Instruct, no un modelo generalista publicado con benchmarks propios.

## Limitaciones y advertencias

- Checkpoint intermedio (paso 4.000 de 5.297): no representa el estado final del entrenamiento y puede presentar un rendimiento inferior al del modelo completado.
- Sin benchmarks publicados: no hay evidencia cuantitativa de su calidad en WebShop ni en tareas generales.
- Sin datos de sesgo ni de alucinación específicos para este ajuste; hereda los riesgos del modelo base.
- Idiomas soportados no documentados para este checkpoint.
- Licencia llama3.2: el uso comercial está sujeto a los términos de la licencia de Meta, incluidos los requisitos de atribución y las restricciones de uso aceptable.
- Repositorio con cero descargas y cero "likes": no hay validación comunitaria ni issues que documenten su comportamiento.
- El estado del optimizador no se publica, por lo que la reanudación exacta del entrenamiento requiere la máquina original o la reconstrucción desde `resume/`.
- No debe usarse como sustituto directo de Llama 3.2 3B Instruct en producción sin una evaluación previa.

## Enlaces

- Hugging Face: https://huggingface.co/patrickamadeus/webshop_Llama-3.2-3B_SRmemo_bs4-s1_ILSR.4000.5297
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Repositorio de código citado en la model card: https://github.com/patrickamadeus/imagined-experience
- Licencia Llama 3.2: https://www.llama.com/llama3_2/license/

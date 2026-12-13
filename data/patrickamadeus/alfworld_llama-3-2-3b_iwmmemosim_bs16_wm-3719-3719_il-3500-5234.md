# patrickamadeus/alfworld_Llama-3.2-3B_IWMmemosim_bs16_WM.3719.3719_IL.3500.5234

## Resumen

El modelo `alfworld_Llama-3.2-3B_IWMmemosim_bs16_WM.3719.3719_IL.3500.5234` es un ajuste fino (fine-tune) del modelo `meta-llama/Llama-3.2-3B-Instruct` de Meta, publicado por el usuario de Hugging Face `patrickamadeus`. Se trata de un checkpoint intermedio extraído en el paso 3.500 de un entrenamiento planificado de 5.234 pasos, dentro de un experimento denominado `imagined-experience` (repositorio `github.com/patrickamadeus/imagined-experience`, rama `repro/srreal`). El nombre del checkpoint codifica detalles del experimento: `IWM` (probablemente "imagined world model"), `memosim` (memoria simulada) y el entorno de entrenamiento ALFWorld, un benchmark de tareas de agente en mundos textuales.

El modelo hereda la arquitectura transformer decoder-only de Llama 3.2 3B, con 3.606.752.256 parámetros totales según los pesos en safetensors, y una ventana de contexto de 128.000 tokens (característica estándar de la familia Llama 3.2). El ajuste fino parece orientado a tareas de agente y razonamiento multi-paso en entornos simulados, dado el uso de ALFWorld y la mención a "imagined experience" y "memo sim" (memoria simulada).

La relevancia de este modelo es limitada y muy específica: se trata de un artefacto de investigación reproducible, con cero descargas y cero likes en el momento de la consulta, sin model card descriptiva más allá de metadatos de entrenamiento. No está pensado para uso en producción, sino como evidencia de un experimento de investigación sobre aprendizaje por experiencia imaginada en agentes. Su interés principal es para investigadores que quieran reproducir o inspeccionar el entrenamiento, no para desarrolladores que busquen un modelo listo para tareas generales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2), basado en `meta-llama/Llama-3.2-3B-Instruct` |
| Parametros totales | 3.606.752.256 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 128.000 tokens (heredado de Llama 3.2 3B Instruct; no confirmado explícitamente en la información disponible) |
| Tipos de cuantizacion | No disponible (solo se publican pesos en safetensors; no se mencionan GGUF, AWQ, GPTQ ni otros) |
| Idiomas soportados | No disponible (heredados presumiblemente de Llama 3.2, pero no se declaran en la model card) |
| Licencia | `llama3.2` (Llama 3.2 Community License) |
| Formato de pesos | Safetensors |
| Tamano del repo | 7,2 GB |
| Paso de entrenamiento | 3.500 de 5.234 (checkpoint intermedio) |
| Modelo base | `meta-llama/Llama-3.2-3B-Instruct` |
| Entorno de entrenamiento | ALFWorld (según el nombre del checkpoint) |
| Repositorio de entrenamiento | `github.com/patrickamadeus/imagined-experience`, rama `repro/srreal` |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Llama 3.2 3B Instruct: un transformer decoder-only denso con normalización RMSNorm, activación SwiGLU, atención con RoPE y ventana de contexto nativa de 128.000 tokens. El modelo base fue entrenado por Meta con datos multilingües y ajustado con RLHF para instrucciones y seguridad. Sobre esta base, `patrickamadeus` aplica un ajuste fino adicional cuyo objetivo exacto no se detalla en la model card, pero que el nombre del checkpoint y el repositorio permiten inferir: entrenamiento de agente en ALFWorld con un mecanismo de "experiencia imaginada" (IWM, imagined world model) y memoria simulada (memosim), con batch size 16 y un total de 5.234 pasos.

El checkpoint publicado corresponde al paso 3.500, es decir, aproximadamente dos tercios del entrenamiento planificado. La model card indica explícitamente que solo se publican los pesos, no el estado del optimizador, y que el directorio `resume/` contiene la configuración exacta de entrenamiento, los hashes del dataset y el commit de git. No se especifican el número de tokens de entrenamiento, la composición del dataset, ni si hubo RLHF, DPO o preferencias en esta fase de ajuste. Tampoco se documentan innovaciones técnicas como decodificación especulativa o atención lineal; el interés técnico reside en el procedimiento de entrenamiento por experiencia imaginada, no en cambios arquitectónicos.

## Capacidades

- Generación de texto y razonamiento general: hereda las capacidades del modelo base Llama 3.2 3B Instruct, incluyendo conversación multi-turno, resumen, redacción y respuesta a instrucciones.
- Razonamiento multi-paso y uso de herramientas: el ajuste fino sobre ALFWorld sugiere entrenamiento específico en tareas de agente con acciones secuenciales, observaciones y recompensas, aunque no se documenta soporte formal de tool calling en la model card.
- Memoria simulada: el sufijo `memosim` indica un componente de memoria simulada durante el entrenamiento, orientado a mantener estado a lo largo de episodios de agente.
- Capacidades multilingües: presumiblemente heredadas del modelo base (Llama 3.2 soporta oficialmente inglés, alemán, francés, italiano, portugués, hindi, español y tailandés), pero no se declaran idiomas en la model card.
- Código y matemáticas: capacidades heredadas del modelo base, no verificadas en este checkpoint.
- Modo "thinking": no disponible en la información proporcionada.
- Visión y audio: no soportados (Llama 3.2 3B es solo texto).

## Casos de uso

- Investigación en agentes de texto: el modelo puede utilizarse para reproducir experimentos de ALFWorld y comparar el efecto de la "experiencia imaginada" frente al modelo base, ya que el checkpoint intermedio permite analizar la evolución del aprendizaje en el paso 3.500.
- Estudio de memoria en agentes: el componente `memosim` hace de este checkpoint un candidato para analizar cómo un modelo de 3B mantiene estado a lo largo de episodios multi-paso en entornos simulados.
- Reproducibilidad de experimentos: dado que el repositorio `imagined-experience` incluye configuración, hashes de dataset y commit, el modelo sirve como referencia para validar resultados de entrenamiento en la rama `repro/srreal`.
- Evaluación de checkpoints intermedios: permite estudiar el rendimiento en el paso 3.500 frente al checkpoint final (paso 5.234) y detectar si el entrenamiento sobreajusta o mejora en tareas de agente.
- Prototipado de agentes en entornos textuales: para desarrolladores que experimenten con tareas tipo ALFWorld (navegación, manipulación de objetos, cocina, limpieza), el modelo puede servir como política inicial, aunque sin garantías de calidad.
- Docencia y formación: como ejemplo práctico de ajuste fino de Llama 3.2 3B para tareas de agente, útil en cursos de IA o talleres de reproducibilidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye métricas de MMLU, HumanEval, GSM8K, ALFWorld success rate ni ninguna otra evaluación. El nombre del checkpoint indica el paso de entrenamiento, pero no el rendimiento asociado.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: aproximadamente 7,2 GB solo para pesos, más overhead de activaciones y KV cache; en la práctica, unos 8-10 GB para contexto corto.
- VRAM estimada en cuantización de 8 bits: alrededor de 4 GB para pesos, más overhead; en la práctica, 5-6 GB.
- VRAM estimada en cuantización de 4 bits (si se generan pesos GGUF/AWQ, no publicados): alrededor de 2-2,5 GB para pesos; en la práctica, 3-4 GB.
- GPU recomendadas: A100 40 GB, H100 80 GB o L40S para inferencia en FP16 con contexto largo; RTX 4090 (24 GB) o RTX 3090 (24 GB) para FP16 con contexto moderado.
- ¿Cabe en GPU de consumo? Sí: en FP16 cabe en RTX 4090, RTX 3090, RTX 4080 (16 GB) y RTX 4070 Ti Super (16 GB); en cuantización 4/8 bits cabría en GPUs de 8 GB como RTX 3060 Ti o RTX 4060.
- Opciones de despliegue: vLLM, TGI, llama.cpp, Ollama y Transformers, siempre que se conviertan los pesos safetensors a los formatos correspondientes (no se publican GGUF ni quantizaciones).
- Latencia y throughput estimados: no disponibles; dependerán del hardware y del backend. Para un modelo de 3B en una RTX 4090 en FP16, es razonable esperar decenas de tokens por segundo, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| `patrickamadeus/alfworld_Llama-3.2-3B_IWMmemosim_bs16_WM.3719.3719_IL.3500.5234` | 3,6 B | 128k (heredado) | Llama 3.2 | Hugging Face (0 descargas) | Checkpoint intermedio de investigación, sin benchmarks |
| `meta-llama/Llama-3.2-3B-Instruct` | 3,2 B | 128k | Llama 3.2 | Hugging Face (ampliamente usado) | Modelo base oficial, con benchmarks publicados por Meta |
| `Qwen/Qwen2.5-3B-Instruct` | 3,1 B | 32k | Apache 2.0 | Hugging Face | Alternativa de 3B con licencia permisiva y benchmarks públicos |
| `microsoft/Phi-3.5-mini-instruct` | 3,8 B | 128k | MIT | Hugging Face | Alternativa de 3,8B con contexto largo y licencia permisiva |

La comparación directa de rendimiento no es posible porque el checkpoint no publica benchmarks. Frente al modelo base, la diferencia es el ajuste fino sobre ALFWorld; frente a Qwen2.5-3B y Phi-3.5-mini, la diferencia principal es la licencia (Llama 3.2 es más restrictiva que Apache 2.0 o MIT) y la ausencia de evaluación pública.

## Limitaciones y advertencias

- Checkpoint intermedio: corresponde al paso 3.500 de 5.234, por lo que no es el modelo final del experimento y puede presentar un rendimiento inferior al checkpoint completo.
- Sin benchmarks: no hay métricas publicadas que permitan evaluar su calidad en tareas generales o de agente.
- Sin model card descriptiva: la información se limita a metadatos de entrenamiento; no se documentan sesgos, datos de entrenamiento ni evaluación de seguridad.
- Riesgo de alucinación: heredado del modelo base Llama 3.2 3B, que puede generar información falsa, especialmente en tareas de razonamiento complejo o contextos largos.
- Sesgos: no documentados; se presumen los del modelo base, entrenado con datos web multilingües.
- Limitaciones de idioma: no se declaran idiomas; el ajuste fino sobre ALFWorld (en inglés) podría degradar el rendimiento en otros idiomas.
- Licencia Llama 3.2: restringe el uso comercial en determinados supuestos (por ejemplo, empresas con más de 700 millones de usuarios mensuales) y exige atribución; no es una licencia permisiva tipo Apache 2.0 o MIT.
- Uso en producción: no recomendado sin evaluación previa; el modelo está pensado para investigación y reproducibilidad, no para despliegue comercial.
- Sin cuantizaciones publicadas: no hay GGUF, AWQ ni GPTQ, lo que obliga a convertirlas manualmente si se quiere desplegar en hardware limitado.
- Estado del optimizador no incluido: no se puede reanudar el entrenamiento exactamente desde este checkpoint sin el estado del optimizador, que se queda en la máquina de entrenamiento.

## Enlaces

- Hugging Face: https://huggingface.co/patrickamadeus/alfworld_Llama-3.2-3B_IWMmemosim_bs16_WM.3719.3719_IL.3500.5234
- Repositorio de entrenamiento: https://github.com/patrickamadeus/imagined-experience (rama `repro/srreal`)
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Licencia Llama 3.2: https://www.llama.com/llama3_2/license/
- ALFWorld (benchmark): no se proporciona enlace en la información disponible.

# patrickamadeus/webshop_Llama-3.2-3B_MemoSimR3S4_bs4_ILSR.3000.5080

## Resumen

webshop_Llama-3.2-3B_MemoSimR3S4_bs4_ILSR.3000.5080 es un ajuste fino (fine-tune) del modelo meta-llama/Llama-3.2-3B-Instruct, publicado por el usuario patrickamadeus en Hugging Face. El nombre del repositorio indica que se trata de un checkpoint intermedio: los pesos corresponden al paso 3.000 de un entrenamiento planificado de 5.080 pasos, dentro de una ejecución experimental (NR_RUN=srrwsmemoqr3s4, rama MemoSimR3S4, rama de código repro/srreal del repositorio github.com/patrickamadeus/imagined-experience). El prefijo "webshop" sugiere que el ajuste se orienta a tareas de agente en entornos tipo WebShop (compra simulada en tienda online), aunque la model card no lo confirma explícitamente.

El modelo hereda la arquitectura y el tamaño del Llama 3.2 3B Instruct original: 3.212.749.824 parámetros en formato safetensors y un repositorio de 12,9 GB, lo que refleja pesos en precisión completa (probablemente bf16) sin cuantizar. No se publican métricas de evaluación, idiomas soportados ni detalles del dataset de ajuste más allá de las referencias al repositorio de entrenamiento.

Su relevancia es limitada y muy específica: se trata de un artefacto de investigación reproducible (incluye `resume/` con la configuración exacta, hashes del dataset y commit de git) más que de un modelo listo para producción. Resulta útil para quienes quieran reproducir o auditar el experimento de ajuste, no como modelo generalista.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Llama 3.2 3B Instruct) |
| Parametros totales | 3.212.749.824 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base Llama 3.2 3B Instruct soporta 128k tokens, pero no se confirma para este fine-tune) |
| Tipos de cuantizacion | no disponible (solo se publican pesos safetensors sin cuantizar) |
| Idiomas soportados | no disponibles |
| Licencia | llama3.2 (Llama 3.2 Community License) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Llama 3.2 3B Instruct: un transformer decoder-only con atención por grupos (GQA) y tokenizador BPE de Llama 3, del que este repositorio es un ajuste fino. No se han publicado en la información disponible detalles sobre modificaciones estructurales; el checkpoint conserva los pesos del modelo base con los valores actualizados tras 3.000 pasos de entrenamiento.

Respecto al entrenamiento, la model card indica únicamente que se trata del paso 3.000 de un schedule de 5.080 pasos, con batch size 4 (según el sufijo `bs4`), dentro de una ejecución identificada como `srrwsmemoqr3s4` y la rama `MemoSimR3S4`. El sufijo `ILSR` y el prefijo `MemoSim` sugieren alguna variante de aprendizaje por imitación o simulación con memoria, pero no se detalla la composición del dataset, el número de tokens, ni si hubo RLHF o DPO. El repositorio incluye un directorio `resume/` con la configuración exacta, hashes del dataset y commit de git, que es la única fuente fiable para reconstruir el pipeline. No se documentan innovaciones técnicas adicionales (decodificación especulativa, atención lineal, etc.).

## Capacidades

- Generación de texto y razonamiento conversacional, heredados del modelo base Llama 3.2 3B Instruct.
- Seguimiento de instrucciones multi-turno, presumiblemente reforzado por el ajuste sobre tareas de agente (WebShop).
- Posible soporte de tool calling y razonamiento multi-paso orientado a agentes, si el ajuste se realizó sobre trayectorias de interacción, aunque no se confirma en la model card.
- Capacidades multilingües: no disponibles en la información proporcionada (el modelo base soporta oficialmente inglés, alemán, francés, italiano, portugués, hindi, español y tailandés, pero este fine-tune no lo declara).
- No se documentan capacidades especiales como modo thinking, visión o audio.

## Casos de uso

- Reproducción de experimentos de ajuste fino: el repositorio incluye `resume/` con configuración, hashes de dataset y commit de git, lo que permite replicar el entrenamiento paso a paso en un entorno controlado.
- Auditoría de checkpoints intermedios: útil para estudiar cómo evoluciona el comportamiento de un modelo a lo largo del schedule de entrenamiento (paso 3.000 de 5.080).
- Investigación en agentes para comercio electrónico: el prefijo "webshop" sugiere entrenamiento sobre tareas de compra simulada; puede emplearse como baseline en experimentos de navegación y selección de productos en entornos WebShop.
- Comparación de variantes de entrenamiento: al ser un artefacto de una rama experimental concreta (`MemoSimR3S4`), sirve para contrastar el efecto de distintas configuraciones de memoria o simulación frente al modelo base.
- Docencia y formación: ejemplo práctico de fine-tuning de un modelo de 3B parámetros con licencia Llama 3.2 y pesos en safetensors, adecuado para talleres de ajuste fino.
- Desarrollo de prototipos de agentes conversacionales de bajo coste: al tener 3.200 millones de parámetros, puede desplegarse en una GPU de consumo para pruebas de concepto, siempre que se valide su comportamiento antes de usarlo en producción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16/fp16: aproximadamente 6,5 GB solo para pesos, más overhead de activaciones y caché KV; en la práctica, unos 8-10 GB para contextos moderados.
- VRAM estimada en cuantización de 8 bits: alrededor de 3,5-4 GB; en 4 bits (GGUF Q4_K_M): aproximadamente 2-2,5 GB.
- GPU recomendadas: A100 40/80 GB o H100 para entrenamiento o evaluación a gran escala; RTX 4090, RTX 3090 o RTX 4080 para inferencia en bf16; RTX 3060 12 GB o superior para cuantizaciones de 8 y 4 bits.
- Cabe en GPU de consumo: sí, en tarjetas con 8 GB o más en bf16 y en tarjetas con 4-6 GB usando cuantización GGUF.
- Opciones de despliegue: vLLM, TGI, llama.cpp, Ollama y transformers con accelerate; los pesos publicados son safetensors, por lo que para llama.cpp/Ollama habría que convertirlos a GGUF.
- Latencia y throughput: no disponibles; no se han publicado mediciones para este checkpoint.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| webshop_Llama-3.2-3B_MemoSimR3S4_bs4_ILSR.3000.5080 | 3.212.749.824 | no disponible | llama3.2 | Hugging Face (0 descargas) | Checkpoint intermedio de un fine-tune experimental |
| meta-llama/Llama-3.2-3B-Instruct | 3.210 millones aprox. | 128k tokens | llama3.2 | Hugging Face (oficial) | Modelo base, ampliamente evaluado y con soporte de la comunidad |
| Qwen2.5-3B-Instruct | 3.090 millones aprox. | 32k tokens (128k en variantes) | Apache 2.0 | Hugging Face (oficial) | Alternativa de tamaño similar con licencia permisiva |
| Phi-3.5-mini-instruct | 3.820 millones aprox. | 128k tokens | MIT | Hugging Face (oficial) | Alternativa de Microsoft con licencia muy permisiva |

La comparación de rendimiento no está disponible para este checkpoint, ya que no se han publicado benchmarks. Frente al modelo base, la única diferencia documentada es el ajuste fino sobre el schedule experimental; frente a Qwen2.5-3B y Phi-3.5-mini, la licencia Llama 3.2 es más restrictiva que Apache 2.0 o MIT.

## Limitaciones y advertencias

- Es un checkpoint intermedio (paso 3.000 de 5.080), no el modelo final del entrenamiento; su comportamiento puede ser inestable o incompleto.
- No se han publicado evaluaciones, por lo que se desconoce su rendimiento real en tareas de agente, razonamiento o generación.
- Riesgo de alucinación heredado del modelo base, potencialmente agravado por un ajuste fino sobre datos de simulación no documentados.
- Sesgos conocidos del modelo base Llama 3.2 3B Instruct, sin información sobre mitigaciones específicas en este fine-tune.
- Idiomas soportados no declarados; no se garantiza un comportamiento multilingüe correcto.
- Licencia Llama 3.2: permite uso comercial con restricciones (política de uso aceptable, obligación de atribución "Built with Llama" y límite de 700 millones de usuarios mensuales para licenciatarios que no sean titulares de licencia de Meta), por lo que conviene revisar los términos antes de desplegarlo.
- El repositorio tiene 0 descargas y 0 likes, sin validación por parte de la comunidad; no hay garantía de mantenimiento ni soporte.
- El estado del optimizador no se publica, solo los pesos; para reanudar el entrenamiento hay que consultar `resume/` y disponer de la configuración original.
- El tamaño del repositorio (12,9 GB) incluye pesos en precisión completa; no se ofrecen versiones cuantizadas listas para usar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/patrickamadeus/webshop_Llama-3.2-3B_MemoSimR3S4_bs4_ILSR.3000.5080
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Repositorio de entrenamiento: https://github.com/patrickamadeus/imagined-experience (rama repro/srreal)
- Licencia Llama 3.2: https://www.llama.com/llama3_2/license/

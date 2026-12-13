# patrickamadeus/alfworld_Llama-3.2-3B_IWMmemosim_bs16_WM.3719.3719_IL.4000.5234

## Resumen

El modelo `alfworld_Llama-3.2-3B_IWMmemosim_bs16_WM.3719.3719_IL.4000.5234` es un ajuste fino (fine-tune) del modelo base `meta-llama/Llama-3.2-3B-Instruct` de Meta, publicado por el usuario patrickamadeus en Hugging Face. Se trata de un checkpoint intermedio de un proceso de entrenamiento más largo (paso 4.000 de un total de 5.234), orientado aparentemente a tareas del entorno ALFWorld, un benchmark de agentes que resuelven tareas domésticas mediante instrucciones en lenguaje natural. El nombre del repositorio sugiere experimentos con "imagined experience" (experiencia imaginada) y "memo sim" (memoria simulada), lo que apunta a investigación sobre agentes con memoria y planificación.

El modelo conserva la arquitectura transformer decoder-only de Llama 3.2 3B, con 3.606.752.256 parámetros totales según los pesos en safetensors, y hereda la licencia Llama 3.2 del modelo base. No se trata de un modelo de producción ni de un lanzamiento oficial: es un artefacto de investigación con cero descargas y cero likes en el momento de redactar esta ficha, sin model card descriptiva más allá de los metadatos de entrenamiento.

Su relevancia es limitada fuera del contexto de investigación del autor. No obstante, para investigadores interesados en agentes basados en modelos pequeños, memoria episódica simulada o entrenamiento con experiencia imaginada en entornos tipo ALFWorld, este checkpoint puede resultar un punto de partida reproducible, ya que el autor indica que el repositorio incluye la configuración exacta de entrenamiento, hashes del dataset y el commit de git en la carpeta `resume/`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2) |
| Parametros totales | 3.606.752.256 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada del base Llama-3.2-3B-Instruct, 128k tokens segun la documentacion oficial de Meta) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; admite cuantizacion estandar de Llama) |
| Idiomas soportados | no disponible (heredados del base: principalmente ingles y multilingue) |
| Licencia | llama3.2 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Llama 3.2 3B Instruct: un transformer decoder-only con atención por grupos (GQA), normalización RMSNorm y activación SwiGLU, tal como se describe en la documentación oficial de Meta para la familia Llama 3.2. El modelo base fue entrenado por Meta con datos multilingües y ajustado con instrucciones y preferencias humanas (RLHF/DPO), aunque los detalles exactos de ese proceso no se reproducen aquí.

El ajuste fino realizado por patrickamadeus parte de ese base y se ejecutó durante 5.234 pasos, de los cuales este checkpoint corresponde al paso 4.000. El nombre del repositorio indica un batch size de 16 (`bs16`), una variante de entrenamiento denominada `IWM` (probablemente "imagined world model" o similar), y una rama `repro/srreal` del repositorio `github.com/patrickamadeus/imagined-experience`. El autor indica que los pesos del optimizador no se incluyen, pero la carpeta `resume/` contiene la configuración exacta, los hashes del dataset y el commit de git, lo que facilita la reproducibilidad. No se especifican el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO adicional en este ajuste.

## Capacidades

- Generación de texto y razonamiento en lenguaje natural, heredadas del modelo base Llama-3.2-3B-Instruct.
- Capacidad de seguir instrucciones y mantener conversaciones multi-turno, gracias al ajuste instructivo del base.
- Entrenamiento orientado a tareas de agente en entornos tipo ALFWorld: navegación, manipulación de objetos y resolución de tareas domésticas descritas en lenguaje natural.
- Posible soporte de memoria episódica simulada y planificación multi-paso, según sugiere el nombre `IWMmemosim`.
- Soporte de tool calling y function calling: no confirmado explícitamente en la información disponible; el base Llama 3.2 Instruct sí lo soporta, pero este fine-tune no documenta si lo conserva.
- Capacidades multilingües: no documentadas para este checkpoint; el base soporta varios idiomas, pero el ajuste podría haber degradado el rendimiento fuera del inglés.
- Modo "thinking" o etiquetas think: no disponible.
- Visión y audio: no soportados (el base Llama-3.2-3B-Instruct es solo texto).

## Casos de uso

- Investigación en agentes para ALFWorld: el modelo puede evaluarse en tareas de manipulación de objetos y navegación doméstica, ya que fue ajustado específicamente sobre este entorno. Es adecuado para reproducir experimentos del autor y comparar variantes de entrenamiento.
- Estudio de memoria episódica simulada: el nombre `memosim` sugiere que el modelo fue entrenado para mantener y actualizar una memoria interna de experiencias pasadas; puede usarse para investigar cómo los modelos pequeños gestionan contexto episódico en tareas secuenciales.
- Reproducibilidad de experimentos: al incluir `resume/` con configuración, hashes y commit, el checkpoint sirve como referencia para replicar el pipeline de entrenamiento en otros entornos o con otros modelos base.
- Generación de instrucciones y planes en entornos simulados: el modelo puede generar secuencias de acciones en lenguaje natural para tareas domésticas, útil en prototipos de asistentes de hogar o simuladores.
- Evaluación de fine-tuning de bajo coste: al partir de un modelo de 3B parámetros, es viable entrenarlo y desplegarlo en hardware modesto, lo que permite experimentar con técnicas de ajuste sin grandes presupuestos de cómputo.
- Baseline para comparativas de agentes: investigadores que desarrollen nuevos métodos de memoria o planificación pueden usar este checkpoint como línea base en benchmarks de agentes textuales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16: aproximadamente 7,2 GB solo para pesos, más overhead de activaciones y caché KV; se recomienda al menos 10-12 GB de VRAM para contexto moderado.
- VRAM estimada en cuantización de 8 bits: alrededor de 3,6-4 GB; en 4 bits: alrededor de 2-2,5 GB.
- GPU recomendadas: NVIDIA RTX 3090, RTX 4090, A100, H100 para FP16; GPUs consumer con 8 GB o más (RTX 3060 Ti, RTX 4060 Ti) para cuantización de 4-8 bits.
- Cabe en GPU consumer: sí, en modelos con 8 GB o más usando cuantización; en FP16 requiere 12 GB o más.
- Opciones de despliegue: vLLM, llama.cpp, Ollama, Text Generation Inference (TGI), transformers con PyTorch.
- Latencia y throughput estimados: no disponibles; dependerán del hardware y la cuantización. En una RTX 4090 con FP16 se puede esperar un throughput del orden de decenas de tokens por segundo, pero no hay datos publicados para este checkpoint concreto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Este checkpoint (alfworld_Llama-3.2-3B_IWMmemosim) | 3,6B | no disponible (base: 128k) | llama3.2 | Hugging Face, 0 descargas | Fine-tune de investigación para ALFWorld |
| meta-llama/Llama-3.2-3B-Instruct | 3,2B | 128k | llama3.2 | Hugging Face, ampliamente usado | Modelo base oficial de Meta, instrucciones generales |
| Qwen2.5-3B-Instruct | 3,1B | 32k | Apache 2.0 | Hugging Face | Alternativa open source con licencia permisiva |
| Phi-3-mini (3,8B) | 3,8B | 128k | MIT | Hugging Face | Modelo pequeño con buen rendimiento en razonamiento |

No se dispone de datos de rendimiento comparativo para este checkpoint concreto; la comparativa se limita a parámetros, contexto y licencia.

## Limitaciones y advertencias

- Modelo de investigación sin validación externa: cero descargas y cero likes en el momento de la ficha, sin benchmarks publicados; no se recomienda su uso en producción sin evaluación propia.
- Riesgo de alucinación: como todo modelo de lenguaje, puede generar acciones o instrucciones incorrectas en entornos de agente, especialmente fuera del dominio ALFWorld.
- Sesgos conocidos: heredados del modelo base Llama 3.2, que puede reflejar sesgos de los datos de entrenamiento de Meta; no se documentan sesgos específicos de este fine-tune.
- Limitaciones de idioma: no se documentan los idiomas soportados; el ajuste podría haber reducido el rendimiento multilingüe del base.
- Restricciones de licencia: licencia Llama 3.2, que permite uso comercial con condiciones (atribución, límite de 700 millones de usuarios mensuales, etc.); es necesario revisar los términos completos de Meta antes de un uso comercial.
- Checkpoint intermedio: corresponde al paso 4.000 de 5.234, por lo que no es el modelo final del entrenamiento; puede tener un rendimiento inferior al checkpoint final.
- Sin model card detallada: no se especifican datos de entrenamiento, hiperparámetros completos ni evaluación, lo que dificulta juzgar su calidad.
- Posible sobreajuste al entorno ALFWorld: su uso fuera de tareas de agente doméstico puede dar resultados pobres.

## Enlaces

- Hugging Face: https://huggingface.co/patrickamadeus/alfworld_Llama-3.2-3B_IWMmemosim_bs16_WM.3719.3719_IL.4000.5234
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Repositorio de entrenamiento (según model card): https://github.com/patrickamadeus/imagined-experience
- Documentación oficial de Llama 3.2: https://ai.meta.com/blog/llama-3-2-connect-2024-vision-edge-mobile-devices/
- Licencia Llama 3.2: https://www.llama.com/llama3_2/license/

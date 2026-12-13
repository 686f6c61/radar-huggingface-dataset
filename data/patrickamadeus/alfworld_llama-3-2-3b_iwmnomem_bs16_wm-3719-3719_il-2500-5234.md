# patrickamadeus/alfworld_Llama-3.2-3B_IWMnomem_bs16_WM.3719.3719_IL.2500.5234

## Resumen

`alfworld_Llama-3.2-3B_IWMnomem_bs16_WM.3719.3719_IL.2500.5234` es un fine-tune de investigación sobre `meta-llama/Llama-3.2-3B-Instruct`, publicado por el usuario patrickamadeus. El nombre codifica el experimento: entrenamiento sobre ALFWorld (entorno de tareas de manipulación textual para agentes), brazo "IWM" (imagined world model) sin memoria ("nomem"), batch size 16, checkpoint en el paso 2.500 de un schedule de 5.234 pasos. No es un modelo de propósito general ni un lanzamiento de producto: es un artefacto intermedio de un estudio sobre aprendizaje de dinámicas de entorno en modelos pequeños.

El modelo conserva la arquitectura y el tokenizador del Llama-3.2-3B-Instruct original; el entrenamiento solo modifica los pesos mediante fine-tuning supervisado sobre trayectorias de ALFWorld. Su relevancia es acotada: sirve para reproducir y auditar un experimento concreto de la rama `repro/srreal` del repositorio `github.com/patrickamadeus/imagined-experience`, no para desplegar asistentes o agentes en producción.

El repo pesa 7,2 GB e incluye únicamente pesos en safetensors (sin estado del optimizador). La model card es mínima y remite a la carpeta `resume/` para la configuración exacta de entrenamiento, hashes de dataset y commit de git. Con 0 descargas y 0 likes en el momento de la consulta, se trata de un checkpoint de trazabilidad experimental.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2, fine-tune de `meta-llama/Llama-3.2-3B-Instruct`) |
| Parametros totales | 3.606.752.256 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base Llama 3.2 3B Instruct soporta 131.072 tokens, pero el fine-tune no documenta cambios) |
| Tipos de cuantizacion | no disponible (solo se publican pesos safetensors; no hay GGUF ni AWQ en el repo) |
| Idiomas soportados | no disponibles (heredados del modelo base; no documentados para este fine-tune) |
| Licencia | llama3.2 (Llama 3.2 Community License) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es la de Llama 3.2 3B Instruct sin modificaciones estructurales: transformer decoder-only denso con atención por grupos (GQA), RoPE y tokenizador Llama 3. El fine-tune se realizó sobre ALFWorld, un benchmark de agentes que plantea tareas de manipulación de objetos en un hogar simulado mediante texto, con observaciones y comandos en lenguaje natural. El identificador del run indica batch size 16, brazo "IWM" (probablemente *imagined world model*, es decir, entrenamiento con transiciones imaginadas o predicción de dinámica) y ausencia de memoria explícita en el contexto ("nomem").

El checkpoint corresponde al paso 2.500 de 5.234, por lo que es un modelo a mitad de entrenamiento, no el resultado final del schedule. No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset, si hubo RLHF/DPO ni innovaciones técnicas adicionales. La carpeta `resume/` del repo contiene la configuración exacta, los hashes de dataset y el commit de git, que son la referencia para reproducir el experimento. No hay datos publicados sobre decodificación especulativa, atención lineal ni otras optimizaciones.

## Capacidades

- Generación de texto y seguimiento de instrucciones heredados del Llama-3.2-3B-Instruct base.
- Ejecución de tareas de agente en el dominio ALFWorld: interpretar observaciones textuales del entorno y emitir comandos de acción (ir a, coger, calentar, limpiar, etc.).
- Razonamiento multi-paso dentro de episodios de ALFWorld, condicionado al entrenamiento recibido hasta el paso 2.500.
- Formato de conversación chat del modelo base (roles system/user/assistant).
- No se documenta soporte de tool calling genérico, function calling, visión, audio ni modo de razonamiento explícito con etiquetas think para este fine-tune.
- Capacidades multilingües: no documentadas; se asume el perfil del modelo base, sin garantías.

## Casos de uso

- Reproducción de experimentos de agentes: cargar el checkpoint en la rama `repro/srreal` de `imagined-experience` para verificar curvas de aprendizaje en ALFWorld en el paso 2.500.
- Ablación de world models: comparar este brazo "IWM" con variantes con memoria ("mem") y sin ella para medir el efecto de la memoria en la tasa de éxito de ALFWorld.
- Estudio de checkpoints intermedios: analizar cómo evoluciona la política del agente entre el paso 2.500 y el final del schedule de 5.234 pasos.
- Evaluación de contaminación y generalización: probar el modelo en tareas ALFWorld no vistas para medir sobreajuste al conjunto de entrenamiento.
- Docencia e investigación en agentes LLM: usar un modelo de 3B parámetros que cabe en una sola GPU consumer para laboratorios de aprendizaje por imitación en entornos textuales.
- Base para nuevos fine-tunes: partir de este checkpoint como inicialización en experimentos de dinámica de entorno, dado que ya ha visto trayectorias de ALFWorld.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada en fp16/bf16: aproximadamente 7,2 GB solo para pesos, más overhead de activaciones y KV cache; en la práctica, 10-12 GB para inferencia con contexto moderado.
- VRAM estimada en cuantización de 8 bits: alrededor de 4 GB de pesos; en 4 bits, alrededor de 2 GB, aunque no se publican pesos cuantizados en el repo.
- GPU recomendadas: A100 40 GB, H100, L40S o RTX 4090 para fp16 sin problemas; RTX 3090/4080 también suficientes para fp16 con contextos cortos.
- Cabe en GPU consumer: sí, en RTX 4090, RTX 4080, RTX 3090 y, con cuantización, en GPUs de 8 GB como RTX 3070.
- Opciones de despliegue: vLLM, TGI, llama.cpp y Ollama tras convertir los pesos a GGUF; transformers con `AutoModelForCausalLM` para evaluación directa.
- Latencia y throughput: no disponibles; al ser un modelo de 3B denso, se espera un throughput alto en una sola GPU, pero no hay mediciones publicadas para este checkpoint.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Entrenamiento especifico | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (alfworld_Llama-3.2-3B_IWMnomem) | 3,6 B | no disponible | Fine-tune ALFWorld, paso 2.500/5.234 | llama3.2 | Hugging Face, checkpoint experimental |
| meta-llama/Llama-3.2-3B-Instruct | 3,2 B | 131.072 tokens | Instruct general | llama3.2 | Hugging Face, oficial |
| Fine-tunes de ALFWorld sobre modelos 7B (por ejemplo, variantes de AgentLM o similares) | 6-7 B | variable | Aprendizaje por imitación en ALFWorld | variable | Repos de investigación, no disponibles de forma estandarizada |

La comparación con alternativas de la misma categoría es limitada: no existen muchos fine-tunes públicos de ALFWorld sobre Llama 3.2 3B, y los datos de rendimiento de este checkpoint no se han publicado. Frente al modelo base, la diferencia es el dominio (agentes textuales) y el estado de entrenamiento (intermedio, no final).

## Limitaciones y advertencias

- Checkpoint intermedio: corresponde al paso 2.500 de 5.234; su rendimiento no representa el del entrenamiento completo y puede estar infraentrenado.
- Dominio estrecho: entrenado para ALFWorld; fuera de ese entorno es probable que degrade hacia el comportamiento del Llama-3.2-3B-Instruct base o genere acciones inválidas.
- Sin datos de evaluación: no hay benchmarks, tasas de éxito ni métricas de ALFWorld publicadas, lo que impide validar su calidad.
- Riesgo de alucinación: como todo modelo generativo, puede inventar observaciones o comandos no válidos en el entorno; requiere un validador de acciones en cualquier uso agéntico.
- Sesgos: heredados del corpus de preentrenamiento de Llama 3.2 y del dataset ALFWorld; no se documenta ningún análisis de sesgo.
- Idiomas: no documentados; el entrenamiento en ALFWorld es en inglés, por lo que el rendimiento en castellano no está garantizado.
- Licencia: Llama 3.2 Community License, con restricciones de uso comercial y obligaciones de atribución ("Built with Llama"); revisar los términos antes de cualquier despliegue.
- Reproducibilidad: la configuración exacta está en `resume/` del repo, pero sin estado del optimizador no se puede reanudar el entrenamiento tal cual.
- Sin soporte de la comunidad: 0 descargas y 0 likes; no hay issues, demos ni documentación adicional más allá de la model card.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/patrickamadeus/alfworld_Llama-3.2-3B_IWMnomem_bs16_WM.3719.3719_IL.2500.5234
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Repositorio del experimento: https://github.com/patrickamadeus/imagined-experience (rama `repro/srreal`)
- ALFWorld (benchmark): https://alfworld.github.io/

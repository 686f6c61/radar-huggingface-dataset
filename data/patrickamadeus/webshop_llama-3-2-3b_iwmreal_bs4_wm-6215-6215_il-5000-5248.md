# patrickamadeus/webshop_Llama-3.2-3B_IWMreal_bs4_WM.6215.6215_IL.5000.5248

## Resumen

webshop_Llama-3.2-3B_IWMreal_bs4_WM.6215.6215_IL.5000.5248 es un ajuste fino (fine-tuning) del modelo meta-llama/Llama-3.2-3B-Instruct, publicado por el usuario patrickamadeus en Hugging Face. El nombre del repositorio codifica el experimento: se trata de un entrenamiento sobre el entorno WebShop (un benchmark de compra web simulada), con un brazo experimental denominado IWM (probablemente "imagined world model"), batch size 4 y un checkpoint guardado en el paso 5.000 de un schedule de 5.248 pasos. El modelo base es un transformer decoder-only de 3.606.752.256 parametros (3,6 mil millones) desarrollado por Meta.

El modelo no es un lanzamiento de propósito general, sino un artefacto de investigación: los pesos corresponden a un punto intermedio de un entrenamiento que, segun la model card, forma parte del repositorio github.com/patrickamadeus/imagined-experience, en la rama repro/srreal. La model card es extremadamente escueta y solo documenta metadatos del entrenamiento (run NR_RUN=srrwsiwm, arm IWM, paso 5.000 de 5.248, directorio resume/ con configuración, hashes del dataset y commit de git). No se publican métricas, composición del dataset ni detalles de la receta de entrenamiento.

Su relevancia es limitada fuera del contexto de ese experimento concreto: no hay descargas ni likes, no se declara pipeline ni idiomas, y la información disponible no permite evaluar su calidad. Para cualquier uso práctico, el punto de partida razonable es el modelo base Llama-3.2-3B-Instruct, cuyas capacidades y limitaciones están ampliamente documentadas.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivada de Llama-3.2-3B-Instruct) |
| Parametros totales | 3.606.752.256 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la información proporcionada (el modelo base Llama-3.2-3B-Instruct soporta 128.000 tokens, pero no se confirma que este fine-tuning lo preserve) |
| Tipos de cuantizacion | No disponible (solo se publican pesos en safetensors; no hay GGUF ni cuantizaciones publicadas) |
| Idiomas soportados | No disponibles (no declarados en la model card) |
| Licencia | llama3.2 (Llama 3.2 Community License) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Llama-3.2-3B-Instruct: un transformer decoder-only denso con atención por grupos (GQA), normalización RMSNorm y activación SwiGLU, entrenado originalmente por Meta con datos multilingües y ajuste por instrucciones. Este repositorio no modifica la arquitectura, sino que aplica un fine-tuning adicional sobre ella.

Según la model card, el entrenamiento se realizó en el marco del proyecto imagined-experience (repositorio github.com/patrickamadeus/imagined-experience, rama repro/srreal), con el identificador de ejecución NR_RUN=srrwsiwm y brazo experimental IWM. Se usó batch size 4 y un schedule total de 5.248 pasos; los pesos publicados corresponden al paso 5.000, es decir, un checkpoint casi final pero no el último. El directorio resume/ del repositorio contiene la configuración exacta, los hashes del dataset y el commit de git, pero esa información no se reproduce en la model card. No se especifican el número de tokens de entrenamiento, la composición del dataset, ni si hubo RLHF, DPO o alguna innovación técnica adicional. El contexto del nombre (webshop) sugiere entrenamiento sobre el entorno WebShop, pero no se aportan detalles verificables.

## Capacidades

- Generación de texto y razonamiento conversacional heredados del modelo base Llama-3.2-3B-Instruct.
- Seguimiento de instrucciones (modelo base ya ajustado por instrucciones).
- Capacidad potencial de razonamiento multi-paso orientado a tareas de compra web simulada (WebShop), dado el contexto del entrenamiento, aunque no se documenta su rendimiento.
- Soporte de tool calling / function calling: no confirmado para este fine-tuning; el modelo base lo soporta parcialmente, pero no hay evidencia de que se preserve tras el ajuste.
- Capacidades multilingües: no declaradas; el modelo base es multilingüe, pero este fine-tuning no especifica idiomas.
- Modo thinking, visión o audio: no disponibles.
- No se documentan capacidades especiales adicionales.

## Casos de uso

- Investigación en agentes de compra web: el modelo puede emplearse como política o componente de un agente que navega un entorno WebShop simulado, que es el escenario para el que fue entrenado según el nombre del repositorio.
- Reproducción de experimentos: sirve para replicar el brazo IWM del proyecto imagined-experience, cargando los pesos del paso 5.000 junto con la configuración de resume/.
- Análisis de checkpoints intermedios: permite estudiar el comportamiento del modelo en un punto casi final del schedule (paso 5.000 de 5.248) frente al modelo base.
- Baseline en investigación de world models: útil como comparación frente a otros brazos experimentales del mismo proyecto.
- Fine-tuning posterior: al ser un checkpoint safetensors compatible con la familia Llama-3.2-3B, puede servir de inicialización para nuevos ajustes, siempre que se respete la licencia llama3.2.
- Evaluación de degradación por fine-tuning: permite medir cuánto se pierden capacidades generales del modelo base tras un ajuste específico de dominio.
- Docencia y experimentación con entornos simulados: adecuado para prácticas sobre agentes y aprendizaje por refuerzo en entornos de compra.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 7,2 GB solo para pesos, más overhead de activaciones y caché KV; en la práctica, unos 8-10 GB para contextos cortos.
- VRAM estimada en cuantización de 8 bits: alrededor de 4 GB; en 4 bits, alrededor de 2,5-3 GB (aunque no se publican cuantizaciones oficiales, pueden generarse a partir de los safetensors).
- GPU recomendadas: A100, H100 o L40S para entrenamiento o inferencia de alta concurrencia; RTX 4090, RTX 3090 o RTX 4080 para inferencia en fp16 con contextos moderados.
- Cabe en GPU de consumo: sí, en tarjetas con 8 GB o más en fp16, y en 4-6 GB con cuantización.
- Opciones de despliegue: vLLM, TGI, llama.cpp, Ollama y transformers, siempre que se conviertan los pesos a los formatos correspondientes (GGUF para llama.cpp/Ollama).
- Latencia y throughput: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| webshop_Llama-3.2-3B_IWMreal (este) | 3,6 B | No disponible | llama3.2 | Hugging Face, 0 descargas | Checkpoint de investigación, sin benchmarks |
| meta-llama/Llama-3.2-3B-Instruct | 3,2 B | 128.000 tokens | llama3.2 | Hugging Face, ampliamente usado | Modelo base, documentación completa y benchmarks públicos |
| Qwen2.5-3B-Instruct | 3,1 B | 32.768 tokens (ampliable) | Apache 2.0 | Hugging Face | Alternativa de tamaño similar con licencia permisiva |
| Phi-3.5-mini-instruct | 3,8 B | 128.000 tokens | MIT | Hugging Face | Alternativa con licencia MIT y buen rendimiento en razonamiento |

La comparación con alternativas es aproximada: no hay datos de rendimiento de este fine-tuning, por lo que solo se comparan parámetros, contexto y licencia. Para uso práctico, el modelo base Llama-3.2-3B-Instruct o alternativas como Qwen2.5-3B-Instruct y Phi-3.5-mini-instruct ofrecen documentación y garantías superiores.

## Limitaciones y advertencias

- Modelo de investigación sin benchmarks ni evaluación publicada: no hay evidencia de su calidad o robustez.
- La model card es mínima: no se documentan dataset, tokens de entrenamiento, hiperparámetros ni composición, lo que impide auditar sesgos.
- Riesgo de alucinación heredado del modelo base y potencialmente incrementado por el fine-tuning específico de dominio.
- Contexto e idiomas no confirmados: no se garantiza que conserve la ventana de 128.000 tokens ni el multilingüismo del modelo base.
- Licencia llama3.2: uso comercial permitido con restricciones (política de uso aceptable de Llama 3.2, obligación de atribución "Built with Llama" y límite de 700 millones de usuarios mensuales para licenciatarios que no sean Meta).
- Checkpoint intermedio (paso 5.000 de 5.248): no es el modelo final del entrenamiento y puede presentar comportamiento inestable.
- Sin cuantizaciones oficiales ni pipeline declarado: requiere conversión manual para despliegue en llama.cpp u Ollama.
- Cero descargas y cero likes: sin validación por parte de la comunidad.
- No apto para producción sin una evaluación exhaustiva previa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/patrickamadeus/webshop_Llama-3.2-3B_IWMreal_bs4_WM.6215.6215_IL.5000.5248
- Repositorio del proyecto: https://github.com/patrickamadeus/imagined-experience
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Licencia Llama 3.2: https://www.llama.com/llama3_2/license/
- Entorno WebShop (referencia del benchmark): https://github.com/princeton-nlp/WebShop

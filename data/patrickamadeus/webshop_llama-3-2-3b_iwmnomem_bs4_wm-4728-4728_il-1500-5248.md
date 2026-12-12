# patrickamadeus/webshop_Llama-3.2-3B_IWMnomem_bs4_WM.4728.4728_IL.1500.5248

## Resumen

webshop_Llama-3.2-3B_IWMnomem_bs4_WM.4728.4728_IL.1500.5248 es un ajuste fino (fine-tune) del modelo meta-llama/Llama-3.2-3B-Instruct publicado por el usuario patrickamadeus en Hugging Face. El nombre del repositorio codifica el experimento: se trata de un modelo entrenado sobre el entorno WebShop (un benchmark de compra de productos en tiendas web simuladas) dentro de un pipeline de investigación sobre "imagined experience" (experiencia imaginada), con una configuración concreta de batch size 4, una ventana de memoria de trabajo de 4.728 pasos y una longitud de instrucción de 1.500 pasos frente a un total de 5.248.

El checkpoint subido corresponde al paso 1.500 de un entrenamiento planificado de 5.248 pasos, por lo que no es un modelo final sino una instantánea intermedia. Solo se publican los pesos: el estado del optimizador permanece en la máquina de entrenamiento, y la carpeta `resume/` contiene la configuración exacta, los hashes del dataset y el commit de git. Esto lo convierte en un artefacto de reproducibilidad para investigación más que en un modelo listo para producción.

Por su naturaleza (fine-tune de un modelo de 3.600 millones de parámetros sobre una tarea de agente web) y por sus cero descargas, debe considerarse un experimento académico de nicho. Su relevancia radica en documentar cómo se comporta un Llama 3.2 3B Instruct cuando se le entrena con datos de interacción en WebShop, no en ofrecer una alternativa generalista.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2), fine-tune de meta-llama/Llama-3.2-3B-Instruct |
| Parametros totales | 3.606.752.256 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del modelo base Llama 3.2 3B, 128k tokens segun la familia, sin confirmar en este repo) |
| Tipos de cuantizacion | no disponible (solo pesos safetensors publicados) |
| Idiomas soportados | no disponible |
| Licencia | llama3.2 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Llama-3.2-3B-Instruct, un transformer decoder-only de la familia Llama 3.2 con 3.606.752.256 parámetros, y ha sido ajustado mediante fine-tuning supervisado sobre el entorno WebShop. El nombre del run (`srrwsabnomem`, rama `repro/srreal`, arm `IWM`) y la carpeta `resume/` indican que el entrenamiento forma parte de un experimento reproducible del repositorio github.com/patrickamadeus/imagined-experience, orientado al estudio de "experiencia imaginada" en agentes.

La configuración reflejada en el nombre es: batch size 4, ventana de memoria de trabajo de 4.728 pasos, longitud de instrucción de 1.500 pasos y un schedule total de 5.248 pasos. El checkpoint publicado corresponde al paso 1.500, es decir, aproximadamente el 28,6 % del entrenamiento planificado. No se especifican en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset, ni si se aplicaron técnicas de RLHF o DPO adicionales; la model card solo remite a los hashes del dataset en `resume/`.

## Capacidades

- Generación de texto y razonamiento conversacional heredados del modelo base Llama-3.2-3B-Instruct.
- Interacción con entornos web simulados de compra (WebShop): el ajuste está orientado a tareas de navegación y selección de productos.
- Seguimiento de instrucciones multi-turno, gracias al fine-tune sobre Llama 3.2 Instruct.
- Soporte de tool calling / function calling: no confirmado en la información disponible para este checkpoint.
- Capacidades de agente y razonamiento multi-paso: presumiblemente reforzadas por el entrenamiento en WebShop, aunque no se documentan métricas.
- Capacidades multilingües: no disponibles; el modelo base es multilingüe, pero este fine-tune no declara idiomas.
- Capacidades especiales (modo thinking, visión, audio): no disponibles.

## Casos de uso

- Investigación en agentes web: usar el checkpoint como punto de partida o referencia para reproducir experimentos de compra simulada en WebShop, comparando el paso 1.500 con el modelo base.
- Estudio de "experiencia imaginada": el modelo sirve para analizar cómo el entrenamiento con trayectorias imaginadas afecta al comportamiento del agente en tareas de decisión secuencial.
- Baseline en benchmarks de agentes: evaluar el rendimiento intermedio de un fine-tune de Llama 3.2 3B frente a modelos no ajustados en tareas de navegación web.
- Reproducibilidad de experimentos: la carpeta `resume/` permite reconstruir la configuración exacta y continuar el entrenamiento desde el paso 1.500 en la máquina original.
- Prototipado de asistentes de compra: experimentar con un modelo pequeño (3,6B) que quepa en GPU de consumo para tareas de selección de productos en entornos controlados.
- Docencia y formación: ilustrar el proceso de fine-tuning de un LLM sobre un entorno de agentes con un caso concreto y reproducible.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en fp16/bf16, aproximadamente 7,2 GB solo para pesos (el repo ocupa 7,2 GB); con overhead de activaciones y KV cache, se recomienda al menos 10-12 GB.
- En cuantización de 8 bits: en torno a 4 GB de pesos; en 4 bits: en torno a 2 GB, aunque no se publican versiones GGUF ni cuantizadas en el repo.
- GPU recomendadas: RTX 3090, RTX 4090, A100, H100 para fp16; RTX 3060 12 GB o superior para cuantización 8/4 bits.
- Cabe en GPU de consumo: sí, en tarjetas con 12 GB o más en fp16, y en 8 GB con cuantización.
- Opciones de despliegue: transformers, vLLM, TGI, llama.cpp u Ollama (estos últimos requieren convertir los pesos safetensors a GGUF, no incluido en el repo).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| webshop_Llama-3.2-3B_IWMnomem (este) | 3,6B | no disponible | llama3.2 | Hugging Face, 0 descargas |
| meta-llama/Llama-3.2-3B-Instruct | 3,2B | 128k tokens | llama3.2 | Hugging Face, ampliamente usado |
| Qwen2.5-3B-Instruct | 3,1B | 32k tokens | Apache 2.0 | Hugging Face |
| Phi-3.5-mini-instruct | 3,8B | 128k tokens | MIT | Hugging Face |

La comparación se limita a parámetros, contexto y licencia, ya que no hay datos de rendimiento publicados para este checkpoint. Frente al modelo base, este fine-tune no declara mejoras medibles; frente a Qwen2.5-3B o Phi-3.5-mini, la diferencia principal es la licencia (llama3.2 frente a Apache 2.0 y MIT) y el propósito específico de agente web.

## Limitaciones y advertencias

- Checkpoint intermedio: corresponde al paso 1.500 de 5.248, por lo que no representa el modelo final del experimento.
- Sin datos de evaluación: no hay benchmarks ni métricas de rendimiento publicadas, lo que impide valorar su calidad frente al modelo base.
- Sesgos: no documentados; hereda los sesgos de Llama 3.2 3B Instruct y los del dataset WebShop.
- Riesgo de alucinación: no evaluado; en tareas de compra simulada puede generar acciones o productos inexistentes.
- Idiomas: no declarados; el fine-tune podría degradar el multilingüismo del modelo base.
- Licencia llama3.2: impone restricciones de uso comercial y obligaciones de atribución ("Built with Llama"); revisar los términos antes de cualquier despliegue en producción.
- Cero descargas y cero likes: sin validación comunitaria; no se recomienda para producción sin evaluación previa.
- Solo pesos: no se incluye el estado del optimizador ni versiones cuantizadas, lo que limita la reanudación del entrenamiento fuera de la máquina original.

## Enlaces

- Hugging Face: https://huggingface.co/patrickamadeus/webshop_Llama-3.2-3B_IWMnomem_bs4_WM.4728.4728_IL.1500.5248
- Repositorio del experimento: https://github.com/patrickamadeus/imagined-experience
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- WebShop (benchmark): no disponible en la informacion proporcionada
- Paper, blog o demo adicionales: no disponibles en la informacion proporcionada

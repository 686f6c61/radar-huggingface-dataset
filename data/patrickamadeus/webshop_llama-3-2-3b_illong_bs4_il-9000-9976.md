# patrickamadeus/webshop_Llama-3.2-3B_ILlong_bs4_IL.9000.9976

## Resumen

webshop_Llama-3.2-3B_ILlong_bs4_IL.9000.9976 es un ajuste fino completo (full fine-tune) del modelo meta-llama/Llama-3.2-3B-Instruct realizado por el usuario patrickamadeus. El modelo está especializado en la tarea WebShop, un entorno de compra online simulado en el que un agente debe navegar por un catálogo de productos y completar objetivos de compra expresados en lenguaje natural. No es un modelo de propósito general, sino un checkpoint de investigación orientado a experimentos de aprendizaje por imitación (imitation learning, IL) sobre trayectorias de expertos.

El checkpoint publicado corresponde al paso 9.000 de una planificación de 9.976 pasos, es decir, un snapshot tomado a mitad del entrenamiento (aproximadamente 2,30 épocas sobre 15.678 filas de expertos). El nombre codifica la configuración experimental: brazo ILlong, batch efectivo de 4 filas por actualización y la etapa IL.9000.9976. Los pesos se distribuyen en formato safetensors con la licencia llama3.2 heredada del modelo base.

Se trata de un artefacto de investigación con cero descargas y sin model card orientada a producción; su interés radica en documentar una receta reproducible de ajuste fino para agentes de navegación web y en servir como referencia para quienes trabajen en entornos tipo WebShop con modelos pequeños de 3B parámetros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2), ajuste fino completo del modelo base |
| Parametros totales | 3.606.752.256 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4.096 tokens (longitud máxima de entrenamiento) |
| Tipos de cuantizacion | no disponible en el repo; al ser safetensors en bf16, admite cuantización posterior a GGUF/AWQ/GPTQ mediante herramientas externas |
| Idiomas soportados | no disponible (heredados del modelo base Llama 3.2, multilingüe) |
| Licencia | llama3.2 |
| Formato de pesos | safetensors |
| Modelo base | meta-llama/Llama-3.2-3B-Instruct |
| Tamano del repo | 7,2 GB |
| Paso de entrenamiento | 9.000 de 9.976 |
| Batch efectivo | 4 filas por paso |
| Learning rate | 1e-5 |
| Precisión de entrenamiento | bf16, paged AdamW 8-bit |

## Arquitectura y entrenamiento

El modelo conserva la arquitectura del Llama-3.2-3B-Instruct: un transformer decoder-only con atención causal estándar (no se documentan modificaciones arquitectónicas en la información disponible). El ajuste es un full fine-tune, no un adaptador LoRA, realizado con LlamaFactory en modo SFT. La configuración incluye learning rate de 1e-5, scheduler coseno con un 3% de warmup por etapa, precisión bf16, optimizador paged AdamW de 8 bits, longitud máxima de 4.096 tokens y semilla 0.

Los datos de entrenamiento son las 15.678 filas de expertos publicadas en osunlp/early-experience (webshop/expert_sft.jsonl), correspondientes a los datos "Early Experience" de WebShop. El checkpoint publicado se tomó en el paso 9.000, lo que equivale a unas 2,30 épocas sobre ese conjunto. No se documenta en la información disponible el uso de RLHF, DPO ni otras etapas de alineación posteriores al SFT. El repositorio incluye una carpeta `resume/` con la configuración exacta, hashes del dataset y el commit de git del experimento, lo que facilita la reproducibilidad.

## Capacidades

- Generación de texto y razonamiento general heredados del modelo base Llama-3.2-3B-Instruct.
- Navegación de entornos web simulados: selección de acciones de búsqueda, clic en productos y finalización de compras dentro del entorno WebShop.
- Seguimiento de objetivos expresados en lenguaje natural (por ejemplo, "compra una camiseta roja de talla M por menos de 30 dólares").
- Razonamiento multi-paso dentro de una sesión de agente, con hasta 15 pasos por episodio según la configuración de evaluación.
- Capacidad de tool calling y function calling heredada del modelo base (no validada específicamente en este checkpoint).
- Capacidades multilingües heredadas del modelo base (no documentadas para este ajuste).
- No se documenta soporte de visión, audio ni modo de razonamiento extendido en la información disponible.

## Casos de uso

- Investigación en aprendizaje por imitación para agentes web: el checkpoint sirve como referencia reproducible de un SFT sobre trayectorias de expertos en WebShop, útil para comparar brazos experimentales (IL frente a ILlong) y analizar el efecto del número de pasos.
- Evaluación de agentes de compra online: permite medir tasas de éxito y puntuación en el benchmark WebShop con 256 episodios, 1.000 productos y objetivos sintéticos, siguiendo la validación de verl-agent.
- Desarrollo de entornos de simulación para RL: al ser un modelo pequeño y ajustado a un dominio concreto, puede usarse como política inicial en pipelines de reinforcement learning o como modelo de referencia para generar trayectorias.
- Prototipado de asistentes de compra en tiendas simuladas: útil para validar flujos de búsqueda, filtrado y selección de productos antes de trasladar el sistema a un entorno real.
- Estudio de recetas de ajuste fino: la configuración documentada (lr 1e-5, batch 4, 4.096 tokens, paged AdamW 8-bit) sirve como plantilla para reproducir experimentos con Llama-3.2-3B en otras tareas de agente.
- Docencia y formación en agentes LLM: el tamaño de 3B parámetros y el formato safetensors permiten desplegarlo en hardware modesto para demostraciones de navegación web con agentes.

## Benchmarks y rendimiento

| Benchmark | Metrica | Valor |
|---|---|---|
| WebShop (validación verl-agent, 256 episodios, 1.000 productos, objetivos sintéticos, 15 pasos, temperatura 0,4) | Tasa de éxito | 50,4 |
| WebShop (misma configuración) | Puntuación (score) | 66,4 |

No se han publicado en la información disponible resultados de benchmarks generales como MMLU, HumanEval o GSM8K para este checkpoint.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 7,2 GB solo para pesos, más overhead de activaciones y caché KV; en la práctica, alrededor de 8-10 GB para secuencias de hasta 4.096 tokens.
- VRAM estimada en cuantización de 8 bits: aproximadamente 4 GB; en 4 bits, aproximadamente 2,5 GB.
- GPU recomendadas: A100 40/80 GB o H100 para entrenamiento y evaluación a gran escala; RTX 4090 (24 GB) o RTX 3090 (24 GB) para inferencia en bf16 sin problemas.
- Cabe en GPU de consumo: sí, en RTX 4090, RTX 3090, RTX 4080 (16 GB) e incluso en GPUs de 8 GB con cuantización de 4 bits.
- Opciones de despliegue: vLLM, TGI, llama.cpp, Ollama (tras conversión a GGUF), transformers con accelerate.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| webshop_Llama-3.2-3B_ILlong_bs4_IL.9000.9976 | 3,6B | 4.096 | WebShop (agente de compra) | llama3.2 | Hugging Face, 0 descargas |
| meta-llama/Llama-3.2-3B-Instruct | 3,2B | 128K | Propósito general | llama3.2 | Hugging Face, ampliamente usado |
| Modelos de agente WebShop de referencia (p. ej. osunlp/early-experience) | variable | variable | WebShop | variable | Hugging Face / GitHub |

No se dispone de datos de benchmarks comparativos con otros modelos ajustados a WebShop en la información proporcionada, por lo que la comparación de rendimiento queda limitada al resultado propio de 50,4 de éxito y 66,4 de puntuación.

## Limitaciones y advertencias

- Modelo de investigación sin model card orientada a producción y con cero descargas; no hay validación externa de su comportamiento.
- Especializado exclusivamente en WebShop; su rendimiento fuera de ese entorno no está documentado y probablemente sea inferior al del modelo base.
- Checkpoint intermedio: corresponde al paso 9.000 de 9.976, por lo que no representa el modelo final de la planificación de entrenamiento.
- Riesgo de alucinación inherente a los modelos de 3B parámetros, especialmente en tareas de razonamiento complejo o fuera del dominio de compra online.
- Posibles sesgos heredados del modelo base y del dataset de expertos de WebShop, que no han sido auditados en la información disponible.
- La licencia llama3.2 impone restricciones de uso comercial y obligaciones de atribución ("Built with Llama"); es necesario revisar los términos completos antes de cualquier despliegue comercial.
- Ventana de contexto limitada a 4.096 tokens en entrenamiento, inferior a los 128K del modelo base.
- Sin datos sobre latencia, throughput ni comportamiento en producción; se recomienda evaluar exhaustivamente antes de cualquier uso real.

## Enlaces

- Hugging Face: https://huggingface.co/patrickamadeus/webshop_Llama-3.2-3B_ILlong_bs4_IL.9000.9976
- Repositorio del experimento: https://github.com/patrickamadeus/imagined-experience
- Dataset de expertos: https://huggingface.co/datasets/osunlp/early-experience
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Licencia Llama 3.2: https://www.llama.com/llama3_2/license/

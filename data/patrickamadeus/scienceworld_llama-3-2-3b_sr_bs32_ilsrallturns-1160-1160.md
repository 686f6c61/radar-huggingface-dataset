# patrickamadeus/scienceworld_Llama-3.2-3B_SR_bs32_ILSRallturns.1160.1160

## Resumen

scienceworld_Llama-3.2-3B_SR_bs32_ILSRallturns.1160.1160 es un ajuste fino completo (full fine-tune) del modelo meta-llama/Llama-3.2-3B-Instruct, publicado por el usuario patrickamadeus en Hugging Face. El modelo está especializado en el entorno interactivo ScienceWorld, un benchmark de tareas científicas basadas en texto donde un agente debe completar objetivos experimentales mediante acciones multi-turno. El sufijo del nombre indica la configuración exacta del entrenamiento: variante de self-reflection (SR), batch efectivo de 32 filas y una etapa de SFT sobre 37.103 filas (2.038 trayectorias experta más 35.065 filas de reflexión) durante 1.160 pasos, equivalentes a una época.

La relevancia del modelo es acotada pero clara dentro de la investigación en agentes: sirve como punto de referencia reproducible para estudiar cómo el ajuste supervisado sobre trayectorias expertas más reflexiones afecta al rendimiento en un entorno de razonamiento secuencial con acciones y observaciones. No es un modelo de propósito general ni pretende serlo; es un artefacto de investigación con una receta de entrenamiento documentada de forma inusualmente precisa.

Arquitectónicamente hereda la estructura transformer decoder-only de Llama 3.2 3B Instruct, con 3.212.749.824 parámetros reales según los pesos en safetensors, y mantiene la ventana de contexto nativa del modelo base. La model card reporta un 75,0 % de éxito en el conjunto de test (69,1 % en partidas no vistas) y un 74,0 en la métrica IL.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2), ajuste fino completo |
| Parámetros totales | 3.212.749.824 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la información proporcionada (el entrenamiento usa max length 4.096 tokens) |
| Tipos de cuantización | no disponible (pesos publicados en safetensors; admite cuantización estándar de Llama a GGUF/AWQ mediante herramientas externas) |
| Idiomas soportados | no disponibles |
| Licencia | llama3.2 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de meta-llama/Llama-3.2-3B-Instruct, un transformer decoder-only con atención causal estándar, y se somete a un ajuste fino completo (no LoRA) con LlamaFactory en precisión bf16, optimizador paged AdamW de 8 bits, learning rate 5e-6, scheduler coseno con un 3 % de warmup, longitud máxima de 4.096 tokens y semilla 0. El entrenamiento consta de una única etapa de SFT sobre 37.103 filas: 2.038 trayectorias experta liberadas del dataset osunlp/early-experience más 35.065 filas de reflexión también liberadas, sin modificaciones. Con batch efectivo de 32 filas, esto equivale a 1.160 pasos de optimizador, es decir, 1,00 época.

La innovación metodológica está en la composición de los datos: la variante SR (self-reflection, "Early Experience") combina demostraciones experta con filas de reflexión generadas por el propio modelo, un esquema de aprendizaje por auto-reflexión sobre experiencias tempranas. La pérdida se calcula en cada turno del asistente (comportamiento por defecto de LlamaFactory), algo que el autor infiere del comportamiento de los checkpoints originales. No se reporta uso de RLHF ni DPO en esta etapa.

## Capacidades

- Generación de texto y razonamiento secuencial en entornos interactivos basados en texto.
- Ejecución de acciones multi-turno dentro de ScienceWorld: el agente recibe observaciones y emite comandos hasta completar un objetivo científico.
- Razonamiento de tipo self-reflection: el entrenamiento incluye filas de reflexión que modelan la revisión del propio estado y de los pasos previos.
- Seguimiento de instrucciones heredado del modelo base Instruct.
- Capacidades multilingües: no disponibles en la información proporcionada; el ajuste se realiza sobre un dataset en inglés.
- Tool calling / function calling: no documentado para este ajuste.
- Soporte de agentes: sí, específicamente agentes de texto en entornos simulados con acciones discretas.
- Modo thinking, visión o audio: no disponibles.

## Casos de uso

- Investigación en agentes de texto: reproducir la receta de SFT con trayectorias experta más reflexiones para estudiar el efecto del self-reflection en el éxito de tareas; el modelo sirve como baseline con hiperparámetros documentados al detalle.
- Evaluación comparativa en ScienceWorld: usar el checkpoint como referencia de 3B parámetros frente a otros ajustes del mismo benchmark, ya que la model card reporta éxito de 75,0 y 69,1 en partidas no vistas.
- Ablaciones de composición de datos: al estar publicada la proporción exacta (2.038 trayectorias experta frente a 35.065 filas de reflexión), permite aislar la contribución de cada fuente reentrenando variantes.
- Docencia y divulgación: ejemplo completo y trazable de un pipeline LlamaFactory con nombre de checkpoint que codifica etapa, batch y pasos, útil para explicar buenas prácticas de reproducibilidad.
- Generación de trayectorias sintéticas: el modelo puede producir secuencias de acciones y reflexiones en dominios científicos simulados que sirvan como datos de arranque para otros entrenamientos.
- Pruebas de robustez de agentes: evaluar generalización a partidas no vistas (69,1 % de éxito) para medir la brecha entre entrenamiento y test en entornos con estado.

## Benchmarks y rendimiento

Los únicos datos publicados en la model card son los del test de ScienceWorld:

| Métrica | Resultado |
|---|---|
| Éxito en test | 75,0 |
| Éxito en partidas no vistas | 69,1 |
| IL | 74,0 |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks en la información disponible, ni comparaciones numéricas con modelos alternativos.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16/fp16: en torno a 6,5-7 GB solo para pesos, más overhead de activaciones y caché KV; con 4.096 tokens de contexto conviene reservar 10-12 GB.
- Cuantización de 8 bits: aproximadamente 3,5-4 GB de pesos; en 4 bits, alrededor de 2 GB, lo que permite ejecución en GPU consumer de gama media.
- GPU recomendadas: A100 o H100 para evaluación por lotes a gran escala; RTX 4090, RTX 3090 o RTX 4080 para inferencia individual en bf16; RTX 3060 de 12 GB o superiores en cuantización de 8 o 4 bits.
- Cabe en GPU consumer: sí, en todas las tarjetas con 8 GB o más en bf16 y en tarjetas de 4-6 GB con cuantización agresiva.
- Opciones de despliegue: vLLM y TGI para serving con throughput alto; llama.cpp y Ollama para ejecución local tras conversión a GGUF; transformers con accelerate para scripts de evaluación.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Especialización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| scienceworld_Llama-3.2-3B_SR (este) | 3,21 B | no disponible (entreno a 4.096) | ScienceWorld, self-reflection | llama3.2 | Hugging Face, 29 descargas |
| meta-llama/Llama-3.2-3B-Instruct | 3,21 B | 128 K (modelo base) | Propósito general, instrucciones | llama3.2 | Hugging Face, ampliamente usado |
| Ajustes ScienceWorld de otros autores | no disponible | no disponible | ScienceWorld | variable | no disponible |

No se dispone de datos de rendimiento de los modelos comparables en ScienceWorld dentro de la información proporcionada, por lo que no es posible establecer una comparación numérica.

## Limitaciones y advertencias

- Modelo de investigación altamente especializado: su rendimiento fuera de ScienceWorld no está evaluado y probablemente degrade respecto al modelo base en tareas generales.
- Sesgos conocidos: no documentados; hereda los del corpus de Llama 3.2 y los del dataset early-experience, en inglés y de dominio científico simulado.
- Riesgo de alucinación: presente como en cualquier modelo generativo; en entornos con estado, una acción inválida puede romper la trayectoria completa.
- Limitaciones de idioma: el ajuste se realiza sobre datos en inglés; no hay evidencia de calidad en castellano.
- Restricciones de licencia: licencia llama3.2, que impone condiciones de uso, política de uso aceptable y obligaciones de atribución; revisar antes de cualquier uso comercial.
- Caveat de producción: el nombre del checkpoint indica que la etapa está completada (1.160 de 1.160 pasos), pero el autor infiere el cálculo de pérdida en cada turno del comportamiento de los checkpoints originales, no de documentación explícita; conviene validar la receta antes de reutilizarla.
- Trazabilidad limitada: 29 descargas y 0 likes; no hay pipeline declarado ni idiomas declarados en la ficha de Hugging Face.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/patrickamadeus/scienceworld_Llama-3.2-3B_SR_bs32_ILSRallturns.1160.1160
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Dataset de entrenamiento: https://huggingface.co/datasets/osunlp/early-experience
- LlamaFactory (framework de SFT): https://github.com/hiyouga/LLaMA-Factory
- Licencia Llama 3.2: https://www.llama.com/llama3_2/license/

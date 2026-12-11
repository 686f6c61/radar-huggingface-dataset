# patrickamadeus/tauretail_Llama-3.2-3B_SRmemo_bs16-s1_ILSR.500.958

## Resumen

tauretail_Llama-3.2-3B_SRmemo_bs16-s1_ILSR.500.958 es un ajuste fino completo (full fine-tune) del modelo meta-llama/Llama-3.2-3B-Instruct, publicado por el usuario patrickamadeus en Hugging Face. No se trata de un modelo nuevo ni de un lanzamiento de producto, sino de un checkpoint intermedio de un experimento de investigación sobre agentes conversacionales: en concreto, un snapshot en el paso 500 de un entrenamiento programado a 958 pasos. El modelo está pensado para tareas de atención al cliente en el dominio retail, evaluadas mediante el benchmark tau-bench.

La relevancia de este checkpoint es acotada y experimental. Forma parte de un estudio más amplio (repositorio github.com/patrickamadeus/imagined-experience, rama repro/srreal) que combina trayectorias de agente generadas con APIGen-MT-5k y filas de reflexión sintetizadas por el propio modelo base. El resultado es un modelo de 3.606.752.256 parámetros que hereda la arquitectura Llama 3.2 y la licencia llama3.2, con un tamaño de repositorio de 7,2 GB.

Dado que los pesos corresponden al paso 500 de 958 (aproximadamente 1,04 épocas sobre 7.657 filas), se trata de un modelo a medio entrenar, no de un artefacto listo para producción. Su interés principal es documental y de reproducibilidad para investigadores que sigan la línea de trabajo del autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2), ajuste fino completo |
| Parametros totales | 3.606.752.256 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el entrenamiento uso max length 4.096 tokens) |
| Tipos de cuantizacion | no disponible (pesos en safetensors, presumiblemente bf16) |
| Idiomas soportados | no disponibles |
| Licencia | llama3.2 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de meta-llama/Llama-3.2-3B-Instruct, un transformer decoder-only de 3.606 millones de parámetros, y se somete a un ajuste fino completo (no LoRA ni adaptadores) mediante LlamaFactory SFT. La configuración de entrenamiento incluye learning rate 1e-5, schedule coseno con 3% de warmup por etapa, precisión bf16, optimizador paged AdamW de 8 bits, longitud máxima de 4.096 tokens y semilla 1.

El conjunto de datos de la etapa 1 (ILSR) combina dos fuentes mezcladas y barajadas: 4.838 trayectorias de retail del dataset APIGen-MT-5k (semilla 0), limpiadas y replicadas en tau-bench, con una fila por respuesta del agente; y 2.819 filas de reflexión escritas por el propio Llama-3.2-3B-Instruct base a partir de alternativas del modelo base y sus resultados MemoSim r2 (obtenidos con un world model Qwen3.8-27B), filtradas como SR-self. En total, 7.657 filas, lo que equivale a 1,04 épocas en el paso 500. El lote efectivo es de 16 filas por paso de optimizador. No se documenta el uso de RLHF ni DPO; se trata exclusivamente de SFT supervisado.

## Capacidades

- Generación de texto y razonamiento conversacional multi-turno, heredados del modelo base Llama-3.2-3B-Instruct.
- Ejecución de tareas de agente en el dominio retail (tau-bench): consultas de pedidos, devoluciones, cambios, gestión de cuentas de cliente.
- Soporte de tool calling / function calling, implícito en el formato de trayectorias de agente del dataset de entrenamiento (APIGen-MT).
- Razonamiento de múltiples pasos con hasta 30 pasos de agente en la evaluación tau-bench.
- Capacidades multilingües: no disponibles (no se documentan en la información proporcionada).
- Capacidades de visión o audio: no disponibles (el modelo base Llama 3.2 3B-Instruct es solo texto).

## Casos de uso

- Investigación en agentes conversacionales: el modelo sirve como checkpoint de referencia para reproducir los experimentos del repositorio imagined-experience y comparar el efecto del entrenamiento con filas de reflexión frente a trayectorias puras.
- Evaluación en tau-bench retail: permite medir el rendimiento de un modelo de 3B en tareas de atención al cliente con herramientas, usando el protocolo del autor (115 tareas de test, 4 ensayos, 30 pasos de agente, temperatura 0).
- Estudio de checkpoints intermedios: al ser un snapshot en el paso 500 de 958, es útil para analizar la evolución del aprendizaje a mitad de schedule y detectar sobreajuste o degradación.
- Prototipado de asistentes de retail en entornos controlados: con 3,6B parámetros puede desplegarse en una sola GPU consumer para pruebas de flujo de conversación con herramientas, sin pretensiones de producción.
- Base para ajustes posteriores: al ser un full fine-tune con licencia llama3.2, puede servir como punto de partida para experimentos propios de SFT en dominios de atención al cliente.
- Docencia y divulgación: útil para explicar cómo se construye un pipeline de SFT con datos sintéticos de agente y filas de reflexión generadas por el propio modelo.

## Benchmarks y rendimiento

| Benchmark | Metrica | Resultado |
|---|---|---|
| tau-bench retail (115 tareas test, 4 ensayos, 30 pasos, temp. 0) | pass^1 (success) | 24,8 (pesos en el update 500 de 958) |

No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El único dato numérico reportado es el éxito del 24,8% en tau-bench retail para este checkpoint intermedio.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 7,2 GB en bf16/fp16 (tamaño del repo); unos 3,6-4 GB en cuantización de 8 bits y 2-2,5 GB en 4 bits.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para bf16; RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4090, A100 o H100 para mayor throughput.
- Cabe en GPU consumer: sí, en RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070/4080/4090 y equivalentes con al menos 8 GB en bf16.
- Opciones de despliegue: vLLM, TGI, llama.cpp (requiere conversión a GGUF), Ollama (tras conversión), Transformers con PyTorch.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | tau-bench retail | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tauretail_Llama-3.2-3B_SRmemo (este) | 3,6B | no disponible | 24,8 (pass^1) | llama3.2 | Hugging Face |
| meta-llama/Llama-3.2-3B-Instruct (base) | 3,2B | 128k (según model card oficial) | no disponible | llama3.2 | Hugging Face |
| Modelos de agente retail comparables de 3B | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks de alternativas en la información proporcionada, por lo que la comparación cuantitativa con otros modelos de la misma categoría no está disponible.

## Limitaciones y advertencias

- Checkpoint intermedio: los pesos corresponden al paso 500 de 958, es decir, a medio entrenamiento; no representan el modelo final del experimento.
- Sin estado del optimizador: el repositorio solo contiene pesos; el estado del optimizador permanece en la máquina de entrenamiento, lo que impide reanudar el entrenamiento exactamente desde este punto.
- Dominio muy restringido: entrenado exclusivamente con trayectorias de retail de tau-bench y filas de reflexión sintéticas; su comportamiento fuera de ese dominio no está caracterizado.
- Riesgo de alucinación: al ser un modelo de 3B ajustado con datos sintéticos, puede generar respuestas plausibles pero incorrectas en consultas de cliente, especialmente en pasos largos de agente.
- Idiomas: no se documentan idiomas soportados; se desconoce su rendimiento fuera del inglés.
- Licencia llama3.2: impone restricciones de uso comercial y obligaciones de atribución ("Built with Llama"); debe revisarse antes de cualquier despliegue productivo.
- Sin datos de sesgos: no se han publicado evaluaciones de sesgo ni de seguridad en la información disponible.
- Sin garantías de producción: el autor no documenta latencia, throughput ni robustez; no debe usarse en sistemas reales de atención al cliente sin una evaluación adicional.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/patrickamadeus/tauretail_Llama-3.2-3B_SRmemo_bs16-s1_ILSR.500.958
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Repositorio del proyecto: https://github.com/patrickamadeus/imagined-experience
- Rama de reproducción: https://github.com/patrickamadeus/imagined-experience/tree/repro/srreal

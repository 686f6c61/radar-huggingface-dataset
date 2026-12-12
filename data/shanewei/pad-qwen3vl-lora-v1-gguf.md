# shanewei/pad-qwen3vl-lora-v1-GGUF

## Resumen

pad-qwen3vl-lora-v1-GGUF es un ajuste fino mediante LoRA del modelo multimodal Qwen3-VL-4B-Instruct, especializado en el diagnóstico de lesiones cutáneas a partir de fotografías clínicas y una breve descripción del caso. Lo desarrolla el usuario shanewei y se distribuye en formato GGUF cuantizado a Q4_K_M para inferencia local con llama.cpp o LM Studio. El modelo recibe una imagen de una lesión junto con datos del paciente (edad, sexo, localización corporal y síntomas) y devuelve una de seis categorías diagnósticas: carcinoma basocelular (BCC), carcinoma escamoso (SCC), melanoma (MEL), nevus melanocítico (NEV), queratosis actínica (ACK) y queratosis seborreica (SEK).

El modelo base Qwen3-VL-4B-Instruct aporta la torre visual y el decodificador de lenguaje de aproximadamente 4.022 millones de parámetros; el ajuste LoRA se aplicó únicamente sobre los pesos del modelo de lenguaje, dejando congelados la torre visual y el proyector. Esto permite reutilizar el mmproj oficial del modelo base sin modificaciones. El entrenamiento se realizó sobre PAD-UFES-20, un conjunto de 2.187 imágenes clínicas de una cohorte brasileña, con 3 épocas y un batch efectivo de 16.

Su relevancia es acotada y de carácter investigador: demuestra cómo un modelo visión-lenguaje pequeño (4B) puede adaptarse a una tarea médica concreta con un LoRA ligero y desplegarse en hardware de consumo. No obstante, la precisión reportada (77,5 % en validación) y las debilidades en clases poco representadas, especialmente el melanoma, limitan cualquier uso clínico. La licencia Apache 2.0 del modelo base y del ajuste facilita su experimentación, pero el autor declara explícitamente que es solo para investigación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (torre visual + decodificador de lenguaje), ajuste LoRA sobre el modelo de lenguaje; torre visual y proyector congelados |
| Parametros totales | 4.022.468.096 (modelo base Qwen3-VL-4B-Instruct) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | Q4_K_M (2,50 GB / 2,33 GiB, 4,95 BPW); el mmproj se ofrece en F16 (836 MB) y Q8_0 (454 MB) |
| Idiomas soportados | chino (entrenamiento y validación), inglés (prompts no validados); etiquetas de la model card: zh, en |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (solo pesos de lenguaje); mmproj separado en GGUF |
| Modelo base | Qwen/Qwen3-VL-4B-Instruct |
| Metodo de ajuste | LoRA r=16, alpha=32, 3 epocas, batch efectivo 16, lr 1e-4 |
| Dataset de entrenamiento | PAD-UFES-20 (CC BY 4.0), 2.187 imagenes de entrenamiento |
| Tamano del repo | 2,5 GB |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Qwen3-VL-4B-Instruct: un transformer multimodal compuesto por una torre visual, un proyector que alinea las representaciones visuales con el espacio del lenguaje y un decodificador de lenguaje autorregresivo. Sobre este último se aplicó un adaptador LoRA de rango 16 y alpha 32, entrenado durante 3 épocas con un batch efectivo de 16 y una tasa de aprendizaje de 1e-4. La torre visual y el proyector permanecieron congelados, lo que explica que el mmproj oficial del modelo base funcione sin cambios sobre el adaptador resultante.

El conjunto de entrenamiento es PAD-UFES-20, formado por 2.187 imágenes clínicas de lesiones cutáneas procedentes de una única cohorte brasileña, con licencia CC BY 4.0. La partición de validación se realizó a nivel de paciente, con 111 imágenes reservadas. El modelo se entrenó con prompts de descripción de caso en chino y responde con el nombre del diagnóstico en chino más el código (por ejemplo, 基底细胞癌 (BCC)). No se documenta el uso de RLHF, DPO ni otras técnicas de alineación adicionales, ni el número de tokens de entrenamiento del modelo base.

## Capacidades

- Generación de texto conversacional y razonamiento multimodal sobre imágenes clínicas de lesiones cutáneas.
- Clasificación de lesiones en seis categorías diagnósticas: BCC, SCC, MEL, NEV, ACK y SEK.
- Integración de imagen y descripción textual del caso (edad, sexo, localización corporal, síntomas) en una única respuesta.
- Inferencia solo texto disponible con llama-cli o LM Studio sin necesidad del mmproj.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingües: entrenado y validado en chino; los prompts en inglés no fueron validados.
- Capacidad especial: diagnóstico dermatológico asistido por imagen, limitado a una única imagen y un único diagnóstico por consulta.

## Casos de uso

- Investigación en dermatología asistida por IA: el modelo permite reproducir y comparar experimentos de clasificación de lesiones sobre PAD-UFES-20 en hardware local, sirviendo como línea base para estudios académicos.
- Prototipado de aplicaciones de triaje cutáneo: con 4B de parámetros y cuantización Q4_K_M, puede desplegarse en portátiles con GPU de consumo para demostraciones de triaje no clínico en entornos controlados.
- Docencia y formación: útil para ilustrar cómo un LoRA ligero sobre un modelo visión-lenguaje adapta un modelo generalista a una taxonomía médica concreta, mostrando el flujo completo desde el ajuste hasta la cuantización GGUF.
- Evaluación de robustez ante cambio de dominio: permite estudiar cómo se degrada la precisión al pasar de fotografías clínicas de una cohorte brasileña a otras cámaras, poblaciones o imágenes dermatoscópicas.
- Pruebas de integración de pipelines multimodales locales: sirve para validar flujos con llama-mtmd-cli o LM Studio que combinan imagen, texto y salida estructurada por código diagnóstico.
- Análisis de sesgos y clases minoritarias: el desequilibrio del dataset (52 imágenes de melanoma en entrenamiento, 1 en validación) lo convierte en un caso de estudio útil sobre el impacto de la escasez de datos en clases críticas.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Precision global en validacion | 77,5 % (86/111 imagenes, split por paciente, decodificacion greedy) |
| SEK (queratosis seborreica) | 92,3 % |
| ACK (queratosis actinica) | 90,3 % |
| BCC (carcinoma basocelular) | 81,0 % |
| NEV (nevus melanocitico) | 54,5 % |
| SCC (carcinoma escamoso) | 46,2 % |
| MEL (melanoma) | 0/1 (una sola muestra; cifra no representativa) |

No se han publicado resultados de benchmarks estandarizados (MMLU, HumanEval, GSM8K) ni comparaciones con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en torno a 2,5 GB para los pesos Q4_K_M más el mmproj (454 MB en Q8_0 o 836 MB en F16); con overhead de contexto, un presupuesto de 4-6 GB de VRAM es razonable.
- GPU recomendadas: cualquier GPU con 6 GB o más de VRAM; tarjetas de consumo como RTX 3060, RTX 4060, RTX 4090 funcionan; A100 o H100 no son necesarias para este tamaño.
- Cabe en GPU de consumo: sí, en la mayoría de tarjetas con 6 GB o más; también puede ejecutarse en CPU con llama.cpp, con mayor latencia.
- Opciones de despliegue: llama.cpp (llama-mtmd-cli para multimodal, llama-cli para texto), LM Studio. vLLM y TGI no están documentados para este artefacto GGUF en la informacion proporcionada.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| pad-qwen3vl-lora-v1-GGUF | 4,02B | no disponible | Dermatologia (6 clases) sobre Qwen3-VL-4B | Apache 2.0 | GGUF en Hugging Face |
| Qwen3-VL-4B-Instruct (base) | 4,02B | no disponible | Vision-lenguaje generalista | Apache 2.0 | Pesos y GGUF en Hugging Face |
| Alternativas dermatologicas especializadas | no disponible | no disponible | Clasificacion de lesiones | no disponible | no disponible |

No se dispone de datos de benchmarks comparativos con otros modelos dermatológicos en la informacion proporcionada.

## Limitaciones y advertencias

- Entrenado con un único dataset (PAD-UFES-20) de una sola cohorte brasileña: se espera degradación ante cambios de población, cámara o imágenes dermatoscópicas.
- Clases minoritarias débiles: el melanoma tuvo 52 imágenes de entrenamiento y 1 de validación; no debe usarse para descartar melanoma.
- Salida de una sola imagen y un solo diagnóstico, sin estimación de incertidumbre ni diagnóstico diferencial.
- Prompts en inglés no validados; el modelo fue entrenado con descripciones de caso en chino y responde en chino.
- Riesgo de alucinación inherente a los modelos de lenguaje, agravado en un dominio médico donde los errores tienen consecuencias graves.
- Sesgos derivados del desequilibrio de clases del dataset y de la sobrerrepresentación de ciertos fototipos y localizaciones.
- Restricciones de licencia: Apache 2.0 permite uso comercial del artefacto, pero el autor declara que es solo para investigación y no es un dispositivo médico; no debe emplearse para diagnóstico o decisiones de tratamiento.
- El GGUF contiene solo los pesos de lenguaje; requiere el mmproj oficial del modelo base para entrada de imagen, lo que añade un paso de configuración y un archivo adicional.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/shanewei/pad-qwen3vl-lora-v1-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-4B-Instruct
- GGUF oficial del modelo base (mmproj): https://huggingface.co/Qwen/Qwen3-VL-4B-Instruct-GGUF
- Dataset PAD-UFES-20: no disponible en la informacion proporcionada (referenciado como CC BY 4.0)
- Paper o blog del autor: no disponible en la informacion proporcionada
- Repositorio de llama.cpp: no disponible en la informacion proporcionada

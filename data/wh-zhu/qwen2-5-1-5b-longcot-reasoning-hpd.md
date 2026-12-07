# wh-zhu/qwen2.5-1.5B-longcot-reasoning-HPD

## Resumen

Qwen2.5-1.5B-longcot-reasoning-HPD es un modelo de lenguaje de 1.777 millones de parametros (1,5B nominales) desarrollado por el investigador Wenhong Zhu (usuario wh-zhu) como estudiante destilado del modelo Qwen2.5-7B-Thinking. El modelo se ha entrenado mediante Hybrid Policy Distillation (HPD), un marco de destilacion de politicas presentado en el articulo "Hybrid Policy Distillation for LLMs" (PMLR v306, ICML 2026), que combina las ventajas complementarias de la divergencia KL directa e inversa para equilibrar cobertura y concentracion de modos, junto con datos off-policy y muestreo on-policy aproximado ligero.

El objetivo del modelo es trasladar capacidades de razonamiento de cadena larga (long chain-of-thought) desde un profesor de 7B a un estudiante de 1,5B, manteniendo un coste computacional apto para inferencia en hardware modesto. La arquitectura subyacente es la de Qwen2.5 (transformer decoder-only denso), con la misma tokenizacion y estructura que el modelo base Qwen2.5-1.5B, por lo que es compatible con el ecosistema transformers y text-generation-inference.

El modelo resulta relevante para quienes investigan destilacion de modelos de razonamiento y para desarrolladores que necesitan un modelo pequeno con capacidades de razonamiento explicito en entornos con recursos limitados. Su licencia Apache 2.0 facilita el uso comercial, aunque el rendimiento en benchmarks de razonamiento matematico es sensiblemente inferior al del profesor, como es esperable en una compresion de casi 5x en parametros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (familia Qwen2) |
| Parametros totales | 1.777.088.000 (1,5B nominales) |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible en la informacion proporcionada (pesos en safetensors, apto para cuantizacion estandar) |
| Idiomas soportados | no disponible en la informacion proporcionada (heredados del modelo base Qwen2.5) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only denso de la familia Qwen2, con 1.777.088.000 parametros reales almacenados en safetensors. Se trata de un estudiante destilado a partir de Qwen2.5-7B-Thinking mediante Hybrid Policy Distillation (HPD). HPD integra divergencia KL directa (forward KL) y divergencia KL inversa (reverse KL) para balancear cobertura de modos y mode-seeking, y combina datos off-policy (generados por el profesor) con muestreo on-policy aproximado y ligero. Este diseno busca estabilizar y hacer mas eficiente la destilacion de politicas en modelos orientados a razonamiento.

El articulo asociado se publico en las actas de la 43rd International Conference on Machine Learning (ICML 2026), volumen 306 de PMLR, con autores Wenhong Zhu, Ruobing Xie, Rui Wang y Pengfei Liu. No se detalla en la informacion disponible el numero exacto de tokens de entrenamiento, la composicion del dataset ni si se aplicaron fases de RLHF o DPO adicionales. El modelo conserva la tokenizacion y estructura del Qwen2.5-1.5B base, lo que facilita su integracion en pipelines existentes.

## Capacidades

- Generacion de texto y razonamiento de cadena larga (long chain-of-thought), entrenado especificamente para tareas de razonamiento matematico y cientifico.
- Razonamiento matematico: resuelve problemas de competicion (AIME, AMC, MATH, OlympiadMath) con rendimiento inferior al profesor pero funcional para un modelo de 1,5B.
- Razonamiento cientifico de nivel avanzado (GPQA).
- Generacion de codigo: capacidad heredada del modelo base Qwen2.5, aunque no se documenta explicitamente en la model card.
- Soporte de tool calling / function calling: no documentado en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: el modo de razonamiento largo (long CoT) es adecuado para descomposicion de problemas en pasos.
- Capacidades multilingues: no documentadas; se heredan del modelo base Qwen2.5, que soporta multiples idiomas, pero no se confirma en la model card.
- Modo thinking: el modelo esta entrenado para generar cadenas de razonamiento largas antes de la respuesta final.

## Casos de uso

- Razonamiento matematico asistido en entornos educativos: el modelo puede resolver problemas de algebra, aritmetica y competicion (nivel AMC/MATH) generando cadenas de razonamiento paso a paso, util para tutoria automatica o generacion de soluciones explicadas.
- Generacion de datos sinteticos de razonamiento: al producir cadenas de pensamiento largas, puede emplearse para aumentar datasets de entrenamiento de modelos mayores o para investigacion en destilacion.
- Investigacion en destilacion de modelos: sirve como referencia reproducible del framework HPD, permitiendo comparar el comportamiento del estudiante frente al profesor en tareas de razonamiento.
- Despliegue en hardware de consumo: con 1,5B parametros, cabe en GPUs consumer (por ejemplo, RTX 3060/4060 en cuantizacion de 4-8 bits), lo que permite prototipado local de asistentes de razonamiento sin infraestructura de servidor.
- Evaluacion de pipelines de razonamiento en produccion: util para medir latencia y coste de cadenas de pensamiento largas en un modelo pequeno antes de escalar a modelos mayores.
- Filtrado y verificacion de soluciones: puede emplearse como modelo auxiliar para comprobar pasos intermedios en problemas matematicos o cientificos dentro de un pipeline multi-modelo.
- Prototipado de agentes de razonamiento multi-paso en entornos con presupuesto de VRAM reducido, aprovechando su capacidad de descomposicion de problemas.

## Benchmarks y rendimiento

Resultados publicados en la model card (porcentaje de acierto):

| Modelo | AIME24 | AIME25 | AMC | MATH | OlympiadMath | GPQA |
|---|---:|---:|---:|---:|---:|---:|
| Qwen2.5-7B-Thinking (profesor) | 28,13 | 27,19 | 71,72 | 87,48 | 58,50 | 43,43 |
| Qwen2.5-1.5B-Thinking (estudiante) | 7,71 | 9,89 | 39,84 | 63,40 | 32,53 | 28,09 |

El estudiante conserva entre el 27% y el 65% del rendimiento del profesor segun el benchmark, con mayor retencion relativa en MATH (63,40 frente a 87,48) y menor en AIME24 (7,71 frente a 28,13). No se han publicado en la informacion disponible resultados de benchmarks de codigo (HumanEval) ni de conocimiento general (MMLU).

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 3,6 GB en FP16/BF16 (pesos), 1,8-2 GB en cuantizacion de 8 bits y en torno a 1 GB en 4 bits, mas memoria para el contexto y el cache KV.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para FP16; RTX 3060, RTX 4060, RTX 4090, A100 o H100 para despliegues de mayor throughput.
- Cabe en GPU consumer: si, en modelos como RTX 3060 (12 GB), RTX 4060 (8 GB), RTX 4090 (24 GB) e incluso GPUs integradas con cuantizacion agresiva.
- Opciones de despliegue: transformers (libreria declarada), text-generation-inference (tag endpoints_compatible), llama.cpp/Ollama mediante conversion a GGUF, y vLLM para serving de alto rendimiento.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; dependen del hardware y de la longitud de la cadena de razonamiento generada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Razonamiento (MATH) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen2.5-1.5B-longcot-reasoning-HPD | 1,5B | no disponible | 63,40 | Apache 2.0 | Hugging Face |
| Qwen2.5-1.5B-Instruct (base) | 1,5B | 32K (segun documentacion de Qwen2.5) | no disponible | Apache 2.0 | Hugging Face |
| Qwen2.5-7B-Thinking (profesor) | 7B | no disponible | 87,48 | Apache 2.0 | Hugging Face |
| DeepSeek-R1-Distill-Qwen-1.5B | 1,5B | 32K (segun documentacion del modelo) | no disponible | MIT | Hugging Face |

La comparativa directa con el modelo base Qwen2.5-1.5B-Instruct y con DeepSeek-R1-Distill-Qwen-1.5B es pertinente por tamano y categoria (modelos pequenos de razonamiento destilado), pero no se dispone de resultados de benchmarks de esos modelos en la informacion proporcionada para establecer una comparacion numerica rigurosa.

## Limitaciones y advertencias

- Brecha de rendimiento significativa frente al profesor: en AIME24 el estudiante obtiene 7,71 frente a 28,13, y en AIME25 9,89 frente a 27,19; no es adecuado para tareas de razonamiento de maxima dificultad sin verificacion humana.
- Riesgo de alucinacion: como todo modelo generativo pequeno, puede producir cadenas de razonamiento plausibles pero incorrectas; la verificacion de pasos intermedios es recomendable en produccion.
- Sesgos conocidos: no documentados en la model card; se heredan potencialmente del modelo base Qwen2.5 y de los datos de destilacion.
- Limitaciones de contexto e idioma: no se especifican en la informacion disponible; conviene validar el comportamiento multilingue antes de desplegar en idiomas distintos del ingles.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero se recomienda revisar las condiciones del modelo base Qwen2.5 y del articulo HPD para atribucion academica.
- Caveat de produccion: el modelo esta orientado a razonamiento con cadenas largas, lo que incrementa la latencia y el consumo de tokens por respuesta; en aplicaciones de baja latencia puede requerir limites de longitud de pensamiento.
- No se documenta soporte de tool calling ni de function calling, por lo que no debe asumirse en integraciones de agentes sin validacion previa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/wh-zhu/qwen2.5-1.5B-longcot-reasoning-HPD
- Paper (Hugging Face Papers): https://huggingface.co/papers/2604.20244
- Paper (PMLR): https://proceedings.mlr.press/v306/zhu26av.html
- Repositorio GitHub del framework HPD: https://github.com/zwhong714/Hybrid-Policy-Distillation

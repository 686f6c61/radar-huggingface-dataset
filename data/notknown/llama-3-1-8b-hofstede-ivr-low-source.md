# NOTKNOWN/Llama-3.1-8B-Hofstede-IVR-low-SOURCE

## Resumen

Llama-3.1-8B-Hofstede-IVR-low-SOURCE es un checkpoint de investigacion derivado de `meta-llama/Llama-3.1-8B-Instruct` mediante ajuste fino supervisado completo (SFT) sobre el dataset `sidicity/cultural-value-models`. El modelo pertenece a una familia de variantes disenadas para estudiar la relacion entre valores culturales (en concreto, la dimension IVR de Hofstede, indulgencia frente a restriccion) y el comportamiento del modelo, en este caso en la condicion "low (restrained)".

El modelo conserva la arquitectura y el tamano del base: un transformer denso de 8.030.261.248 parametros con ventana de contexto de 128.000 tokens (caracteristica de la familia Llama 3.1). El ajuste se realizo durante tres epocas sobre 8.500 ejemplos, con la perdida calculada sobre la respuesta del asistente y el token de fin de turno, usando el mensaje de sistema "You are a helpful assistant.".

Es relevante ahora como artefacto de investigacion reproducible para experimentos de alineacion cultural y evaluacion de sesgos, no como un modelo de produccion general. El autor advierte explicitamente que la etiqueta identifica la condicion de entrenamiento y no garantiza una respuesta o puntuacion concretas, y que no debe usarse para asignar rasgos culturales a individuos o grupos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Llama 3.1) |
| Parametros totales | 8.030.261.248 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible en la informacion proporcionada (el base Llama 3.1 soporta 128.000 tokens) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | llama3.1 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un ajuste fino supervisado completo (full SFT) de `meta-llama/Llama-3.1-8B-Instruct` en la revision `0e9e39f249a16976918f6564b8830bc894c89659`. La arquitectura subyacente es la de Llama 3.1 8B: un transformer decoder-only denso con atencion por grupos (GQA) y RoPE, sin componentes MoE ni SSM. No se modifican hiperparametros arquitectonicos respecto al base.

El entrenamiento utilizo el dataset `sidicity/cultural-value-models` en la revision `7d00a6a0e7769085114c7fc4bc66c630cfaf2a23`, con 8.500 ejemplos y tres epocas. La funcion de perdida cubre unicamente la respuesta del asistente y el token de fin de turno, excluyendo el prompt del usuario. El mensaje de sistema empleado durante el entrenamiento (fuente) es "You are a helpful assistant.". No se documenta en la informacion disponible el uso de RLHF, DPO ni otras tecnicas de alineacion adicionales, ni el numero total de tokens procesados.

## Capacidades

- Generacion de texto conversacional en ingles (heredada del base Llama-3.1-8B-Instruct).
- Razonamiento y respuesta a instrucciones de proposito general, condicionadas por el ajuste SFT.
- Capacidad de seguir mensajes de sistema, en particular el mensaje "You are a helpful assistant." usado en el entrenamiento.
- Soporte multilingue heredado del base (no verificado ni documentado en esta ficha).
- No se documenta soporte de tool calling, function calling, modo thinking, vision ni audio en la informacion disponible.
- El modelo esta orientado a investigacion sobre valores culturales (dimension IVR de Hofstede) y no a tareas de agente o multi-step reasoning.

## Casos de uso

- Investigacion sobre sesgos culturales: el modelo sirve como condicion experimental "IVR low" para comparar respuestas frente a otras variantes de la misma familia y medir el efecto del ajuste SFT sobre la expresion de valores de indulgencia/restriccion.
- Evaluacion de alineacion: util como punto de control para estudiar como un SFT pequeno (8.500 ejemplos, 3 epocas) desplaza el comportamiento del base Llama-3.1-8B-Instruct en tareas de valores.
- Reproducibilidad academica: el checkpoint permite replicar experimentos de la linea de trabajo sobre modelos de valores culturales con el dataset `sidicity/cultural-value-models` en la revision indicada.
- Analisis de deriva respecto al base: comparar respuestas del checkpoint con las de `meta-llama/Llama-3.1-8B-Instruct` para cuantificar el impacto del ajuste en tareas generales.
- Generacion de texto controlada en entornos de laboratorio: uso como generador de respuestas en estudios de percepcion cultural, siempre con la advertencia de no asignar rasgos a individuos o grupos.
- Base para experimentos de cuantizacion y despliegue: al ser un Llama 3.1 8B estandar en safetensors, puede cargarse en pipelines de transformers y servir como referencia para pruebas de inferencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 16 GB de pesos mas overhead de activaciones y cache KV (el tamano del repo es de 16,1 GB).
- VRAM estimada en cuantizacion de 8 bits: alrededor de 8-9 GB; en 4 bits: alrededor de 5-6 GB (estimaciones basadas en el numero de parametros, no verificadas en la informacion disponible).
- GPU recomendadas para fp16: A100 40GB, H100, L40S, RTX A6000; para consumer GPU en cuantizacion 4/8 bits: RTX 4090, RTX 3090, RTX 4080.
- Cabe en GPU consumer (RTX 4090, 3090) en cuantizacion de 4 u 8 bits; en fp16 requiere GPU de 24 GB o superior con margen limitado.
- Opciones de despliegue: transformers (libreria declarada), text-generation-inference (tag `text-generation-inference`), endpoints compatibles; llama.cpp, Ollama y vLLM no estan documentados en la informacion disponible pero son compatibles con el formato safetensors de Llama 3.1.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Llama-3.1-8B-Hofstede-IVR-low-SOURCE | 8,03 B | no disponible (base: 128k) | llama3.1 | Hugging Face, checkpoint de investigacion |
| meta-llama/Llama-3.1-8B-Instruct | 8,03 B | 128.000 tokens | llama3.1 | Hugging Face, modelo oficial |
| Otras variantes Hofstede-IVR de la misma familia | no disponible | no disponible | llama3.1 | no disponible en la informacion proporcionada |

El modelo comparte arquitectura, tamano y licencia con el base oficial; la diferencia principal es el ajuste SFT sobre el dataset cultural, que lo convierte en un artefacto de investigacion en lugar de un modelo de proposito general.

## Limitaciones y advertencias

- El autor advierte que la etiqueta "IVR low (restrained)" identifica la condicion de entrenamiento y no garantiza una respuesta ni una puntuacion concretas.
- Uso prohibido segun el autor: no emplear el modelo para asignar rasgos culturales a individuos o grupos.
- Riesgo de alucinacion heredado del base Llama-3.1-8B-Instruct; no se documenta mitigacion adicional.
- Sesgos conocidos: el ajuste sobre un dataset de valores culturales puede introducir sesgos especificos de la dimension IVR; no se documenta una evaluacion de sesgos.
- Idiomas soportados no documentados; el entrenamiento parece orientado a ingles.
- Restricciones de licencia: licencia llama3.1, con terminos adicionales en LICENSE, Notice y USE_POLICY.md del repositorio; es necesario revisarlos antes de cualquier uso comercial.
- Checkpoint de investigacion con 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de validacion externa ni de uso en produccion.
- No se documentan resultados de benchmarks ni evaluaciones de seguridad.

## Enlaces

- Hugging Face: https://huggingface.co/NOTKNOWN/Llama-3.1-8B-Hofstede-IVR-low-SOURCE
- Modelo base: https://huggingface.co/meta-llama/Llama-3.1-8B-Instruct
- Dataset: https://huggingface.co/datasets/sidicity/cultural-value-models
- Repositorio del autor: no disponible en la informacion proporcionada
- Paper, blog o demo: no disponibles en la informacion proporcionada

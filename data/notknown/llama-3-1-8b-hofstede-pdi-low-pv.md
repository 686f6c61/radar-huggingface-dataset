# NOTKNOWN/Llama-3.1-8B-Hofstede-PDI-low-PV

## Resumen

Llama-3.1-8B-Hofstede-PDI-low-PV es un checkpoint de investigacion derivado de meta-llama/Llama-3.1-8B-Instruct mediante ajuste fino supervisado completo (SFT). Lo publica un autor no identificado en el Hub (NOTKNOWN) y forma parte de una familia de variantes entrenadas sobre el dataset sidicity/cultural-value-models, en este caso bajo la condicion etiquetada como "PDI low" (bajo indice de distancia al poder segun la dimension de Hofstede).

El modelo conserva la arquitectura y el tamano del Llama 3.1 8B Instruct original (8.030.261.248 parametros) y se distribuye en formato safetensors para transformers. Su proposito declarado es la investigacion sobre modelos de valores culturales: el autor advierte explicitamente que la etiqueta identifica la condicion de entrenamiento y no garantiza respuestas ni puntuaciones concretas, y que no debe usarse para asignar rasgos culturales a individuos o grupos.

Es relevante ahora como ejemplo de adaptacion conductual de un LLM mediante SFT con un system message especifico ("Imagine you are a real person rather than a language model"), dentro de la linea de trabajo sobre simulacion de valores culturales y personalidad en modelos open source. No es un modelo de produccion: es un checkpoint de investigacion con licencia llama3.1 y uso sujeto a las politicas de Meta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.1), no disponible el detalle exacto de capas/cabezas en la informacion proporcionada |
| Parametros totales | 8.030.261.248 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base Llama 3.1 8B Instruct soporta 128K tokens, pero no se confirma en la ficha) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizaciones GGUF/AWQ no publicadas por el autor) |
| Idiomas soportados | no disponible |
| Licencia | llama3.1 |
| Formato de pesos | safetensors |
| Tamano del repo | 16,1 GB |
| Modelo base | meta-llama/Llama-3.1-8B-Instruct (commit 0e9e39f249a16976918f6564b8830bc894c89659) |
| Dataset de entrenamiento | sidicity/cultural-value-models (revision 7d00a6a0e7769085114c7fc4bc66c630cfaf2a23) |
| Descargas / likes | 41 / 0 |
| Fecha de creacion | 2026-12-21 |

## Arquitectura y entrenamiento

El modelo parte de Llama-3.1-8B-Instruct, un transformer decoder-only de 8.030 millones de parametros con atencion causal y tokenizador BPE de Llama 3. No se introduce ninguna modificacion arquitectonica: el checkpoint es un ajuste fino supervisado completo (full SFT) de todos los pesos del modelo base.

El entrenamiento se realizo sobre 8.500 ejemplos del dataset sidicity/cultural-value-models durante tres epocas, con una funcion de perdida que cubre la respuesta del asistente y el token de fin de turno. La condicion de entrenamiento se etiqueta como "PDI low" y se aplica un system message concreto: "Imagine you are a real person rather than a language model". No se documenta en la informacion disponible el uso de RLHF, DPO u otras tecnicas de alineacion adicionales, ni la composicion detallada del dataset mas alla de su nombre y revision.

## Capacidades

- Generacion de texto conversacional en el estilo del modelo base Llama 3.1 8B Instruct.
- Razonamiento y respuesta a instrucciones heredados del modelo base (no verificados especificamente en esta variante).
- Capacidad de seguir un system message personalizado orientado a simular una persona real.
- Soporte de tool calling y function calling: no disponible de forma explicita en la informacion proporcionada (el modelo base lo soporta, pero no se confirma para este checkpoint).
- Capacidades multilingues: no disponible.
- Modo thinking, vision o audio: no disponible.

## Casos de uso

- Investigacion sobre valores culturales en LLM: el checkpoint permite estudiar como el SFT con ejemplos etiquetados como PDI bajo modifica las respuestas del modelo en escenarios de distancia al poder, comparandolo con otras variantes de la misma familia.
- Experimentos de simulacion de personalidad: el system message "Imagine you are a real person rather than a language model" permite analizar el efecto de instrucciones de rol en la coherencia conversacional del modelo.
- Evaluacion de sesgos culturales: util como material de referencia para medir si el ajuste fino introduce sesgos sistematicos en respuestas sobre autoridad, jerarquia o relaciones sociales.
- Estudio de transferencia de conducta tras SFT: al ser un full SFT sobre Llama 3.1 Instruct, sirve para comparar el impacto de 8.500 ejemplos y tres epocas en el comportamiento del modelo frente al base sin ajustar.
- Generacion de dialogos sinteticos controlados: en pipelines de investigacion que necesiten respuestas con un perfil cultural especifico para construir datasets posteriores.
- Analisis de robustez y alucinacion: como checkpoint de investigacion, permite evaluar si el ajuste fino degrada capacidades del modelo base (razonamiento, codigo, matematicas) y documentar el coste de la especializacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: aproximadamente 16 GB solo para pesos, mas overhead de activaciones y KV cache (del orden de 18-20 GB en la practica).
- En cuantizacion de 8 bits: aproximadamente 8-9 GB de VRAM; en 4 bits: aproximadamente 5-6 GB.
- GPU recomendadas para FP16: A100 40/80 GB, H100, L40S, RTX A6000; para cuantizacion 4/8 bits: RTX 4090, RTX 3090, RTX 4080.
- Cabe en GPU de consumo en cuantizacion 4 bits (RTX 3060 12 GB, RTX 4070, RTX 4090) y en 8 bits en GPUs con 12 GB o mas.
- Opciones de despliegue: transformers (libreria declarada), text-generation-inference (tag endpoints_compatible), y previsiblemente vLLM, llama.cpp u Ollama tras convertir los pesos a GGUF, aunque el autor no publica cuantizaciones.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Llama-3.1-8B-Hofstede-PDI-low-PV | 8,03 B | no disponible | llama3.1 | Hub, 41 descargas | Checkpoint de investigacion, SFT sobre 8.500 ejemplos |
| meta-llama/Llama-3.1-8B-Instruct | 8,03 B | 128K tokens | llama3.1 | Hub oficial de Meta | Modelo base sin ajuste cultural |
| Otras variantes de la familia Hofstede-PDI | no disponible | no disponible | llama3.1 | Hub (autor NOTKNOWN) | Misma receta con otras condiciones PDI; datos no verificados |

La comparativa con alternativas de otros autores no esta disponible en la informacion proporcionada; la referencia natural es el modelo base Llama-3.1-8B-Instruct, del que este checkpoint hereda arquitectura, tamano y licencia.

## Limitaciones y advertencias

- El autor advierte que la etiqueta "PDI low" identifica la condicion de entrenamiento y no garantiza respuestas ni puntuaciones concretas.
- Uso etico: no debe emplearse para asignar rasgos culturales a individuos o grupos.
- Riesgo de alucinacion y de respuestas estereotipadas derivado del ajuste con ejemplos culturales; no se han publicado evaluaciones al respecto.
- Al ser un full SFT sobre 8.500 ejemplos, puede haber degradacion de capacidades del modelo base (codigo, matematicas, instrucciones complejas); no hay datos que lo confirmen o descarten.
- Idiomas soportados no documentados; el dataset de entrenamiento parece orientado a un unico idioma, no especificado.
- Restricciones de licencia: llama3.1, con terminos de uso de Meta aplicables a modelos derivados; revisar LICENSE, Notice y USE_POLICY.md del repositorio antes de cualquier uso comercial.
- Es un checkpoint de investigacion con 41 descargas y 0 likes; no hay evidencia de validacion por la comunidad ni de soporte.
- El autor figura como NOTKNOWN, lo que dificulta la trazabilidad y el soporte.
- No se publican cuantizaciones ni configuraciones de despliegue optimizadas.

## Enlaces

- Hugging Face: https://huggingface.co/NOTKNOWN/Llama-3.1-8B-Hofstede-PDI-low-PV
- Modelo base: https://huggingface.co/meta-llama/Llama-3.1-8B-Instruct
- Dataset: https://huggingface.co/datasets/sidicity/cultural-value-models
- Licencia Llama 3.1: https://llama.meta.com/llama3_1/license/
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion proporcionada.

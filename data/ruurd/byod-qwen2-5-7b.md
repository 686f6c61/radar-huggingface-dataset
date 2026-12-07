# Ruurd/BYOD-Qwen2.5-7B

## Resumen

BYOD-Qwen2.5-7B es un adaptador LoRA publicado por el desarrollador independiente Ruurd (Ruurd Kuiper) que convierte el modelo autoregresivo Qwen2.5-7B-Instruct en un modelo de lenguaje de difusión discreta enmascarada (masked discrete diffusion). La conversión se realiza mediante adaptadores LoRA de rango 1024 aplicados únicamente sobre las proyecciones query y value, que permiten al transformer original pasar de generar tokens de izquierda a derecha a denoising bidireccional: el modelo predice en paralelo las posiciones enmascaradas de la respuesta y las refina de forma iterativa.

El modelo se enmarca en el método BYOD (Build Your Own DLM), descrito en el paper arXiv:2610.41574, cuyo objetivo es abaratar el coste de entrenar un diffusion language model desde cero reutilizando un LLM autoregresivo ya entrenado. Al ser un adaptador PEFT, el repositorio ocupa 1,3 GB y no incluye pesos completos; una vez fusionado con la base, el recuento de parámetros es idéntico al de Qwen2.5-7B-Instruct (7,6 mil millones).

Es relevante ahora porque los modelos de difusión para texto están emergiendo como alternativa a la decodificación autoregresiva clásica, con ventajas potenciales en generación paralela, infilling y control bidireccional del contexto. Este checkpoint es una pieza de investigación, no un modelo de producción: requiere un sampler específico (no funciona con `generate()` causal estándar) y hereda las limitaciones de su modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only de Qwen2.5 adaptado a difusión discreta enmascarada (masked diffusion) mediante LoRA |
| Parametros totales | 7,6 mil millones (modelo base fusionado; el adaptador LoRA añade parámetros temporales de rango 1024 en q_proj y v_proj) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la información proporcionada (heredada de Qwen2.5-7B-Instruct, 32 768 tokens según el modelo base, no confirmado en esta ficha) |
| Tipos de cuantizacion | el repositorio contiene el checkpoint `best` sin cuantizar; la librería de inferencia `lad-generic` admite `quantization="none"` y otras opciones no detalladas |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (sujeta además a los términos del modelo base Qwen2.5-7B-Instruct) |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

La arquitectura subyacente es el transformer decoder-only de Qwen2.5-7B-Instruct, al que se le añaden adaptadores LoRA de rango 1024 sobre las proyecciones query y value para habilitar el denoising bidireccional. El modelo no genera token a token: parte de una secuencia con posiciones de respuesta enmascaradas con el token `MASK` y, en cada paso de denoising, predice en paralelo las posiciones enmascaradas, seleccionando las de mayor confianza para desenmascarar de forma permanente. El muestreo se controla con parámetros como `num_steps`, `noise_level`, `temperature`, `top_k`, `confidence_guided`, `proportional_unmask` y `block_length`.

El entrenamiento consistió en un máximo de 25 000 actualizaciones del optimizador en el experimento `qwen-2.5-7b-mask`. No se detalla en la información disponible la composición del dataset, el número de tokens de entrenamiento ni si se aplicaron fases de RLHF o DPO; el autor remite a `resolved_config.json`, incluido en el repositorio, para la configuración exacta. La innovación principal es metodológica: demostrar que un LLM autoregresivo puede convertirse en un diffusion language model con un coste de adaptación reducido y sin aumentar el número de parámetros tras fusionar el adaptador.

## Capacidades

- Generación de texto mediante denoising iterativo bidireccional, no mediante decodificación autoregresiva.
- Razonamiento y respuesta conversacional heredados del ajuste instructivo de Qwen2.5-7B-Instruct.
- Generación paralela de múltiples tokens por paso de denoising, con refinamiento iterativo de la respuesta.
- Control fino del muestreo: guiado por confianza, desenmascaramiento proporcional, longitud de bloque y temperatura.
- Relleno (infilling) y condicionamiento bidireccional del contexto, capacidades naturales en modelos de difusión enmascarada.
- Soporte multilingüe: no confirmado en la información disponible; depende de las capacidades del modelo base.
- Tool calling y function calling: no documentado para este adaptador; el sampler de difusión no es compatible con el flujo estándar de chat templates y herramientas.
- Modo thinking: no disponible.

## Casos de uso

- Investigación en diffusion language models: banco de pruebas para comparar decodificación autoregresiva frente a denoising enmascarado con el mismo backbone de 7B, útil para estudiar latencia, calidad y diversidad.
- Relleno de texto (text infilling): el condicionamiento bidireccional permite completar huecos en documentos, plantillas o código donde el contexto izquierdo y derecho son relevantes, algo que un modelo causal no puede hacer de forma nativa.
- Edición y refinamiento iterativo de respuestas: el esquema de desenmascaramiento por confianza permite revisar y corregir fragmentos concretos de una generación sin regenerar toda la secuencia.
- Generación controlada por bloques: el parámetro `block_length` facilita producir respuestas por segmentos con control de longitud y coherencia, útil en tareas de resumen o reescritura estructurada.
- Experimentos de eficiencia computacional: medir el compromiso entre número de pasos de denoising (`num_steps`) y calidad de salida para evaluar si la generación paralela reduce la latencia frente a la decodificación token a token.
- Docencia y divulgación: ejemplo reproducible de conversión de un LLM comercial-open a un paradigma de difusión, con código de inferencia público en `lad-generic`.
- Evaluación de robustez y sesgos en modelos de difusión: comparar la tasa de repetición, alucinación y toxicidad frente al modelo base autoregresivo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: el adaptador solo pesa 1,3 GB, pero la inferencia requiere cargar el modelo base Qwen2.5-7B-Instruct completo. En precisión completa (fp16/bf16) se necesitan aproximadamente 15-16 GB de VRAM; con cuantización de 8 bits, unos 8-9 GB; con 4 bits, unos 5-6 GB.
- GPU recomendadas: A100 40/80 GB o H100 para experimentos con lotes grandes y muchos pasos de denoising; RTX 4090 (24 GB) o L40S para inferencia en fp16 de una sola secuencia.
- GPU de consumo: cabe en RTX 4090, RTX 3090 y, con cuantización 4 bits, en GPUs de 8 GB como RTX 3070 o RTX 4060, aunque el sampler de difusión puede requerir memoria adicional para las matrices de confianza.
- Despliegue: la vía prevista es la librería `lad-generic` (`diffusion_lm.inference`) con `load_hub_adapter_session` y `denoise`; no es compatible con `generate()` causal estándar de transformers. No se documenta soporte para vLLM, TGI, llama.cpp u Ollama.
- Latencia y throughput: no disponibles. El coste depende linealmente de `num_steps` (64 pasos en el ejemplo de la model card), por lo que será sustancialmente mayor que una decodificación autoregresiva de la misma longitud.
- Demo: espacio ZeroGPU en Hugging Face con precisión completa.

## Comparativa con modelos similares

| Modelo | Parámetros | Paradigma | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BYOD-Qwen2.5-7B | 7,6 B (base fusionada) | Difusión discreta enmascarada (LoRA sobre Qwen2.5) | no disponible | Apache 2.0 | Adaptador PEFT en HF, 60 descargas |
| Qwen2.5-7B-Instruct | 7,6 B | Autoregresivo | 32 768 tokens | Apache 2.0 | Pesos completos en HF, ampliamente desplegado |
| LLaDA-8B (difusión) | 8 B | Difusión enmascarada desde cero | no disponible | no disponible | Pesos completos; requiere sampler propio |
| Dream-7B (difusión) | 7 B | Difusión discreta | no disponible | no disponible | Pesos completos en HF |

La comparación directa más justa es con Qwen2.5-7B-Instruct, del que este modelo es una conversión: comparten pesos base y licencia, pero difieren en el paradigma de generación y en las herramientas de despliegue disponibles. Frente a modelos de difusión entrenados desde cero como LLaDA o Dream, BYOD parte de un LLM ya alineado, lo que reduce el coste de entrenamiento pero limita el soporte de ecosistema.

## Limitaciones y advertencias

- Modelo de investigación: el propio autor advierte que puede producir texto inexacto, repetitivo, sesgado o inseguro, y que no debe usarse para decisiones de alto impacto sin verificación independiente.
- Riesgo de alucinación: hereda los sesgos y errores del modelo base y de sus datasets de entrenamiento; no se documenta ninguna mitigación adicional.
- Incompatibilidad de API: no funciona con `generate()` causal estándar ni con los pipelines convencionales de transformers; requiere el sampler de `lad-generic`, lo que complica su integración en producción.
- Idiomas: no se especifican los idiomas soportados; la cobertura multilingüe no está verificada para el modo de difusión.
- Contexto: la longitud de contexto efectiva del sampler de difusión no está documentada y puede diferir de la del modelo base.
- Licencia: Apache 2.0, pero el adaptador queda sujeto a los términos de Qwen2.5-7B-Instruct; el acceso al modelo base puede requerir aceptar su licencia y usar un token de Hugging Face.
- Madurez: 60 descargas y 0 likes en el momento de la consulta; sin benchmarks publicados, sin tests de producción y con una única configuración de entrenamiento documentada (25 000 updates).
- Cuantización: el checkpoint publicado no está cuantizado; no se ha validado el comportamiento del sampler de difusión bajo cuantización agresiva.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Ruurd/BYOD-Qwen2.5-7B
- Paper BYOD: https://arxiv.org/abs/2610.41574
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
- Demo ZeroGPU: https://huggingface.co/spaces/Ruurd/byod-qwen2.5-7b
- Código de inferencia (lad-generic): https://github.com/RuurdKuiper/lad-generic

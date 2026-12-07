# Ruurd/BYOD-Llama-3.1-8B

## Resumen

BYOD-Llama-3.1-8B es un modelo de lenguaje de difusión discreta enmascarada (masked discrete diffusion) obtenido mediante la conversión del modelo autorregresivo meta-llama/Llama-3.1-8B-Instruct. Lo desarrolla Ruurd (Ruurd Kuiper) y se publica como adaptador LoRA sobre el modelo base, no como un modelo entrenado desde cero. La propuesta es demostrar que un transformer causal consolidado puede reconvertirse en un generador bidireccional no autorregresivo con un coste de adaptación relativamente bajo.

El interés técnico reside en el método BYOD (Build Your Own DLM), descrito en el paper arXiv:2610.41574: en lugar de entrenar un modelo de difusión de lenguaje desde cero, se adaptan las proyecciones query y value mediante LoRA de rango 1024 para que el modelo aprenda a predecir posiciones enmascaradas de forma paralela y a refinar iterativamente la salida. El adaptador puede fusionarse con el modelo base, de modo que el recuento final de parámetros coincide con el original.

Es un modelo de investigación con tracción muy limitada (51 descargas, 0 likes en el momento de la consulta) y una fecha de creación poco habitual (septiembre de 2026). Resulta relevante para quienes investigan alternativas a la decodificación autorregresiva, muestreo paralelo y decodificación por difusión, pero no está pensado para producción sin validación adicional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Llama 3.1) adaptado a difusión discreta enmascarada mediante LoRA; predicción paralela de tokens enmascarados con refinamiento iterativo |
| Parametros totales | 8 000 millones (heredados del modelo base; el adaptador se fusiona y no incrementa el recuento final) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (el modelo base Llama 3.1-8B-Instruct soporta 128 000 tokens, pero la model card no confirma el contexto efectivo tras la conversión) |
| Tipos de cuantizacion | El repositorio contiene el checkpoint `best` en precisión completa, no una variante cuantizada; el código de inferencia admite `quantization="none"` y presumiblemente otras opciones no documentadas |
| Idiomas soportados | No disponible (hereda los del modelo base, no declarados en la model card) |
| Licencia | llama3.1 (Licencia comunitaria de Llama 3.1) |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

La arquitectura subyacente es el transformer denso de Llama 3.1-8B-Instruct, con atención causal estándar. La conversión a modelo de difusión se realiza entrenando adaptadores LoRA de rango 1024 exclusivamente sobre las proyecciones query y value, lo que permite al modelo atender de forma bidireccional sobre secuencias parcialmente enmascaradas. El modelo predice en paralelo todas las posiciones enmascaradas de la respuesta y refina iterativamente el resultado a lo largo de varios pasos de denoising, en lugar de generar token a token.

El entrenamiento registra un máximo de 25 000 actualizaciones del optimizador y emplea el token especial `MASK` como máscara. El repositorio incluye `resolved_config.json` con la configuración exacta del experimento `llama-3.1-8b-mask`. No se documentan en la información disponible el volumen de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO posteriores a la conversión; el modelo hereda el alineamiento del Llama 3.1-8B-Instruct original. La innovación principal es el propio procedimiento BYOD: reconvertir un modelo autorregresivo existente en un DLM sin reentrenar desde cero y con un incremento de parámetros temporal.

## Capacidades

- Generación de texto mediante decodificación por difusión: predicción paralela de tokens enmascarados con refinamiento iterativo en varios pasos.
- Muestreo configurable con parámetros específicos: `num_steps`, `noise_level`, `temperature`, `top_k`, `seed`, `block_length`.
- Estrategias de desenmascaramiento: `permanent_unmask`, `confidence_guided`, `proportional_unmask`, `confidence_eos_eot_inf`.
- Conversación multi-turno con prompt de sistema, heredada del modelo instruct base.
- Razonamiento, código y matemáticas: capacidades heredadas de Llama 3.1-8B-Instruct, aunque no verificadas tras la conversión.
- Soporte multilingüe: heredado del modelo base, no declarado explícitamente en la model card.
- Tool calling y function calling: presumiblemente heredado del modelo instruct, no documentado para esta conversión.
- Modo thinking: no disponible.
- Visión y audio: no disponibles.

## Casos de uso

- Investigación en decodificación por difusión: el modelo sirve como banco de pruebas para comparar muestreo paralelo frente a generación autorregresiva en tareas de texto controladas, gracias a la exposición de parámetros como `num_steps` y `noise_level`.
- Prototipado de infilling y edición de texto: la naturaleza bidireccional y el enmascaramiento permiten experimentar con relleno de huecos y corrección de fragmentos, casos donde la decodificación causal es menos natural.
- Generación con control de latencia: al predecir varios tokens por paso, permite estudiar compromisos entre número de pasos y calidad, útil en escenarios con restricciones de tiempo.
- Evaluación académica de conversión AR a difusión: permite replicar el experimento BYOD sobre Llama 3.1-8B y medir la degradación respecto al modelo original.
- Generación de respuestas cortas en asistentes experimentales: con `max_new_tokens=128` y `block_length=128`, encaja en tareas de respuesta breve donde el refinamiento iterativo aporta diversidad.
- Fine-tuning posterior sobre dominios concretos: al ser un adaptador LoRA fusionable, se puede partir del modelo convertido para adaptaciones específicas sin duplicar el coste de un entrenamiento completo.
- Demostración interactiva: el Space ZeroGPU del autor permite probar el modelo en precisión completa sin infraestructura propia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precisión completa (fp16/bf16): en torno a 16 GB solo para pesos, más overhead de activaciones y del proceso de denoising iterativo; se recomienda al menos 24 GB para trabajar con comodidad.
- GPU recomendadas: A100 40/80 GB, H100, L40S para producción o experimentación intensiva; RTX 4090 (24 GB) viable en precisión completa con secuencias moderadas.
- GPU de consumo: cabe en RTX 4090 y, con cuantización, potencialmente en GPUs de 16 GB; no se documentan variantes GGUF ni cuantizadas en el repositorio.
- Opciones de despliegue: el método estándar `generate()` no es el sampler previsto; es necesario usar el código bidireccional de `lad-generic` (`diffusion_lm.inference`). No se documenta soporte para vLLM, TGI, llama.cpp u Ollama.
- Latencia y throughput: no disponibles; dependen del número de pasos de denoising (`num_steps`) y del tamaño de bloque (`block_length`), parámetros que el usuario controla explícitamente.
- El adaptador LoRA ocupa 1,8 GB en el repositorio; requiere descargar además el modelo base Llama 3.1-8B-Instruct, cuyo acceso puede exigir aceptar la licencia y usar un token de Hugging Face.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Paradigma | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BYOD-Llama-3.1-8B | 8 000 M (adaptador LoRA fusionable) | No disponible | Difusión discreta enmascarada | llama3.1 | Hugging Face (51 descargas) |
| meta-llama/Llama-3.1-8B-Instruct | 8 000 M | 128 000 tokens | Autorregresivo causal | llama3.1 | Hugging Face, ampliamente adoptado |
| LLaDA-8B-Instruct | 8 000 M | No disponible en esta ficha | Difusión de lenguaje desde cero | No disponible en esta ficha | Hugging Face |

La comparación con LLaDA es la más directa por paradigma (difusión de lenguaje de 8B), mientras que Llama 3.1-8B-Instruct es la referencia de origen y el punto de partida del que se mide la degradación. No se dispone de datos de benchmarks para establecer comparaciones de rendimiento cuantitativas.

## Limitaciones y advertencias

- Modelo de investigación: el autor advierte explícitamente de que puede producir texto inexacto, repetitivo, sesgado o inseguro, y que no debe usarse en decisiones de alto impacto sin verificación independiente.
- Hereda los sesgos y limitaciones del modelo base Llama 3.1-8B-Instruct y de sus datasets de entrenamiento.
- Riesgo de alucinación: no se documenta ninguna mitigación específica tras la conversión a difusión; el alineamiento del modelo original puede degradarse con el nuevo procedimiento de muestreo.
- El método estándar `generate()` no funciona como sampler previsto; usar la API causal produce resultados no representativos del modelo.
- No se documentan idiomas soportados ni el contexto efectivo tras la conversión, lo que impide garantizar comportamiento multilingüe o de contexto largo.
- Licencia llama3.1: el uso comercial está sujeto a los términos de la Licencia comunitaria de Llama 3.1, incluidos umbrales de usuarios mensuales y requisitos de atribución; el adaptador queda sujeto además a los términos del modelo base.
- Requiere aceptar la licencia del modelo base y un token de Hugging Face para el acceso.
- Adopción muy limitada (51 descargas, 0 likes) y sin resultados de benchmarks publicados: no hay evidencia comunitaria de calidad ni de estabilidad en producción.
- No se ofrecen variantes cuantizadas oficiales, lo que dificulta el despliegue en hardware modesto.
- Fecha de creación y actualización poco convencional (septiembre y noviembre de 2026), dato a tener en cuenta al evaluar la madurez del proyecto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Ruurd/BYOD-Llama-3.1-8B
- Paper BYOD: https://arxiv.org/abs/2610.41574
- Modelo base: https://huggingface.co/meta-llama/Llama-3.1-8B-Instruct
- Demo ZeroGPU: https://huggingface.co/spaces/Ruurd/byod-llama-3.1-8b
- Código de inferencia (lad-generic): https://github.com/RuurdKuiper/lad-generic

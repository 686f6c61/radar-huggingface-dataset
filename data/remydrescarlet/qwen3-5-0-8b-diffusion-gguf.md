# RemydreScarlet/qwen3.5-0.8b-diffusion-GGUF

## Resumen

Qwen3.5-0.8B diffusion (zero-shot prototype) es un modelo experimental de lenguaje en formato GGUF publicado por el usuario RemydreScarlet, derivado del modelo base Qwen/Qwen3.5-0.8B-Base de Alibaba. Se trata de una adaptación de un transformer causal convencional a un paradigma de difusión enmascarada (masked diffusion), pensada para ejecutarse en el runtime propietario `qwen3.5-dllm` del proyecto FriedFlaxia (nodo Theia Crowd). No es un modelo entrenado para difusión: es un prototipo zero-shot que reutiliza los pesos del modelo base y añade un token de máscara específico.

El modelo cuenta con 752.394.048 parámetros reales (aproximadamente 0,75 mil millones) distribuidos en 24 capas: 18 capas GatedDeltaNet de naturaleza causal y 6 capas de atención completa que aportan el comportamiento bidireccional bajo una máscara de bloques. Incorpora RoPE parcial (64 de 256 carriles, theta 1e7) y un token `<|mask|>` con id 248077, cuya embedding se inicializa a partir de `<|fim_pad|>`.

Su relevancia es fundamentalmente de investigación: permite explorar generación no autorregresiva mediante difusión enmascarada sobre una arquitectura híbrida sin necesidad de reentrenar. El autor advierte explícitamente de que no se ha aplicado SFT de difusión, de que la calidad no es apta para producción y de que no se ha evaluado la seguridad. La licencia es Apache-2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido: 18 capas GatedDeltaNet (causal) + 6 capas de atención completa; adaptado a difusión enmascarada |
| Parametros totales | 752.394.048 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q8_0 (817 MB); Q4_0 generado localmente pero descartado por divergencia top-1 frente al prototipo BF16 |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (repo de 0,8 GB) |

## Arquitectura y entrenamiento

La arquitectura parte de Qwen3.5-0.8B-Base y conserva sus 24 capas, pero reorganiza el flujo de información para permitir difusión enmascarada. Las 18 capas GatedDeltaNet son estrictamente causales (el autor indica `rev_gate = 0`), mientras que las 6 capas de atención completa operan bajo una máscara de bloques que introduce bidireccionalidad efectiva. El modelo usa RoPE parcial: solo 64 de los 256 carriles rotatorios, con theta 1e7. El token de máscara `<|mask|>` tiene id 248077 y su embedding separada se inicializa desde el token `<|fim_pad|>`.

No se ha aplicado ningún fine-tuning de difusión (diffusion SFT). Se trata de un prototipo zero-shot: los pesos provienen del modelo base y la adaptación al paradigma de difusión es puramente estructural. La conversión se realizó con la herramienta `friedflaxia/tools/convert_qwen35_dllm.py` y el runtime destino es FriedFlaxia `qwen3.5-dllm` (nodo Theia Crowd). No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO, ya que el modelo no se entrenó específicamente para esta tarea.

## Capacidades

- Generación de texto mediante difusión enmascarada no autorregresiva (denoising iterativo sobre tokens enmascarados).
- Generación bidireccional efectiva gracias a las 6 capas de atención completa bajo máscara de bloques.
- Razonamiento y código heredados del modelo base Qwen3.5-0.8B-Base, aunque sin garantías de calidad tras la adaptación.
- Soporte de tool calling y function calling: no disponible (no documentado en la model card).
- Soporte de agentes y razonamiento multi-paso: no disponible (no documentado).
- Capacidades multilingües: no disponibles (los idiomas no se especifican).
- Modo thinking explícito: no disponible.
- Visión o audio: no disponible.

## Casos de uso

- Investigación en difusión enmascarada: permite experimentar con generación no autorregresiva sobre una arquitectura híbrida GatedDeltaNet + atención completa sin entrenar desde cero, usando el runtime `qwen3.5-dllm`.
- Estudio de decodificación paralela: al ser un prototipo zero-shot, sirve para medir la degradación de calidad al pasar de generación causal a denoising iterativo y comparar con el modelo base BF16.
- Pruebas de integración del runtime FriedFlaxia: el GGUF Q8_0 (817 MB) es un artefacto ligero para validar el nodo Theia Crowd y el pipeline de conversión `convert_qwen35_dllm.py`.
- Reproducción de experimentos académicos: útil para replicar resultados sobre máscaras de bloques y RoPE parcial (64/256 carriles, theta 1e7) en modelos pequeños.
- Prototipado de edición de texto e infilling: el token `<|mask|>` (id 248077) inicializado desde `<|fim_pad|>` sugiere aplicaciones de relleno de huecos, aunque sin garantías de calidad.
- Docencia y divulgación: modelo de menos de 1 GB que cabe en hardware modesto y permite demostrar visualmente el proceso de denoising por difusión en un transformer real.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explícitamente que el modelo no ha sido evaluado para seguridad y que la calidad no es apta para producción. No se dispone de datos de MMLU, HumanEval, GSM8K ni de comparativas numéricas con el modelo base.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,9-1,1 GB con la cuantización Q8_0 (817 MB de pesos más overhead de contexto y runtime).
- GPU recomendadas: cualquier GPU consumer con al menos 2 GB de VRAM; el modelo cabe holgadamente en RTX 3060, RTX 4060, RTX 4090, así como en A100 y H100 (sobrado).
- Cabe en GPU consumer: sí, en prácticamente cualquier GPU dedicada moderna e incluso en iGPU con memoria unificada suficiente.
- Opciones de despliegue: el runtime previsto es FriedFlaxia `qwen3.5-dllm` (nodo Theia Crowd). No se documenta compatibilidad con vLLM, llama.cpp, Ollama o TGI; al ser un GGUF con token de máscara y arquitectura híbrida adaptada, la compatibilidad con llama.cpp no está garantizada.
- Latencia y throughput estimados: no disponibles. Al tratarse de difusión enmascarada, el coste depende del número de pasos de denoising, que no se especifica en la model card.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Paradigma | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-0.8B diffusion (este) | 752 M | No disponible | Difusión enmascarada (zero-shot) | Apache-2.0 | GGUF en HF |
| Qwen/Qwen3.5-0.8B-Base | ~0,8 B | No disponible | Causal autorregresivo | Apache-2.0 | HF (modelo base) |
| Alternativas de difusión de texto de tamano similar | No disponible | No disponible | Difusión enmascarada | No disponible | No disponible |

No se dispone de información suficiente para comparar rendimiento numérico con alternativas de difusión de texto del mismo tamaño. La comparación más directa es con su modelo base Qwen3.5-0.8B-Base, del que hereda pesos y licencia, pero del que difiere en el paradigma de generación.

## Limitaciones y advertencias

- Prototipo zero-shot: no se ha aplicado diffusion SFT, por lo que la calidad está muy por debajo de un modelo entrenado para difusión y no es apta para producción.
- Sin evaluación de seguridad: el autor declara explícitamente que el modelo no ha sido evaluado para seguridad; no debe desplegarse en aplicaciones de cara al usuario sin auditoría previa.
- Divergencia de cuantización: la versión Q4_0 se descartó porque una posición top-1 muestreada difería del prototipo BF16; solo Q8_0 está validada.
- Dependencia de runtime propietario: requiere el runtime FriedFlaxia `qwen3.5-dllm` (nodo Theia Crowd); no se documenta compatibilidad con ecosistemas estándar como llama.cpp, vLLM u Ollama.
- Contexto e idiomas no documentados: se desconoce la longitud máxima de contexto efectiva y los idiomas soportados tras la adaptación.
- Riesgo de alucinación: inherente a un modelo de 0,75 B parámetros y agravado por la falta de fine-tuning específico; no hay datos de tasas de alucinación.
- Sesgos: no documentados; al heredar los pesos del modelo base, puede arrastrar los sesgos de Qwen3.5-0.8B-Base sin mitigación adicional.
- Licencia: Apache-2.0 permite uso comercial, pero la ausencia de garantías de calidad y de evaluación de seguridad desaconseja su uso en producción.

## Enlaces

- Hugging Face: https://huggingface.co/RemydreScarlet/qwen3.5-0.8b-diffusion-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B-Base
- Herramienta de conversión: `friedflaxia/tools/convert_qwen35_dllm.py` (referenciada en la model card; no se proporciona URL)
- Runtime: FriedFlaxia `qwen3.5-dllm` (nodo Theia Crowd; no se proporciona URL)

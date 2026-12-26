# rahul21chavan/phi-4-lora

## Resumen

`rahul21chavan/phi-4-lora` es un adaptador LoRA (entrenado con la técnica QLoRA sobre una base cuantizada a 4 bits) para el modelo Phi-4 de Microsoft, publicado por Rahul Chavan. El repositorio contiene únicamente los pesos del adaptador y el tokenizador (262 MB), no los pesos completos del modelo base, que se descargan por separado desde `unsloth/phi-4-unsloth-bnb-4bit`.

El adaptador se entrenó con Unsloth y la librería TRL de Hugging Face sobre el modelo base en 4 bits, con rango 16 y alpha 16 aplicado a los módulos de atención y MLP. Está pensado para generación de texto conversacional en inglés mediante la librería PEFT y requiere una GPU CUDA porque la base está cuantizada con bitsandbytes.

Su relevancia es limitada: el propio autor lo describe como un experimento de aprendizaje en ajuste fino eficiente y no como un modelo de producción. No documenta el conjunto de datos de entrenamiento ni métricas de evaluación, por lo que cualquier uso requiere compararlo con el modelo base en la tarea propia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer causal Phi-4; rango 16, alpha 16, dropout 0 |
| Parametros totales | No disponible (el adaptador ocupa 262 MB en el repo; los parametros del base no se detallan) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Base en 4 bits con bitsandbytes (BNB-4bit); adaptador en safetensors sin cuantizar |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors (adaptador PEFT), con tokenizador incluido |

| Parametro del adaptador | Valor |
|---|---|
| Modelo base | `unsloth/phi-4-unsloth-bnb-4bit` |
| Metodo | LoRA sobre base 4-bit (estilo QLoRA) |
| Modulos objetivo | `q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj`, `down_proj` |
| Tarea | Modelado de lenguaje causal |
| Libreria | PEFT (`library_name: peft`), entrenado con Unsloth + TRL |

## Arquitectura y entrenamiento

El adaptador se añade a un transformer causal de tipo Phi-4 cargado en precisión de 4 bits mediante bitsandbytes. Los módulos adaptados son las siete proyecciones lineales estándar: las cuatro de atención (`q_proj`, `k_proj`, `v_proj`, `o_proj`) y las tres del bloque de MLP (`gate_proj`, `up_proj`, `down_proj`). La configuración LoRA usa rango 16, alpha 16 y dropout 0, lo que corresponde a un ajuste de baja capacidad sobre el modelo congelado.

El entrenamiento se realizó con las herramientas de Unsloth y TRL, pero la model card no documenta el número de tokens de entrenamiento, la composición del dataset, si hubo fases de RLHF o DPO ni ningún protocolo de evaluación. No se describen innovaciones técnicas propias más allá de la combinación QLoRA + Unsloth. La inferencia debe hacerse fusionando o cargando el adaptador con PEFT sobre la base cuantizada, lo que exige una GPU con soporte CUDA por el uso de bitsandbytes.

## Capacidades

- Generación de texto causal y conversacional en inglés (pipeline `text-generation`, tag `conversational`).
- Ajuste sobre el modelo base mediante LoRA: se pueden aplicar los pesos del adaptador con `AutoPeftModelForCausalLM` de PEFT.
- Compatible con `text-generation-inference` según los tags del repositorio.
- No se declaran capacidades específicas adicionales (tool calling, agentes, matemáticas, visión, modo de razonamiento) en la información disponible.
- Al no documentarse el dataset de entrenamiento, las capacidades efectivas más allá del modelo base no están verificadas.

## Casos de uso

- Experimentación y aprendizaje sobre QLoRA: el propio autor lo presenta como un ejercicio de ajuste fino eficiente; sirve para reproducir un pipeline PEFT+Unsloth+TRL y validar el flujo de carga del adaptador.
- Evaluación comparativa contra el modelo base: dado que no hay métricas documentadas, el caso natural es ejecutar el adaptador y el base en la misma tarea y medir la diferencia (por ejemplo, con prompts de tu dominio y verificación manual o automática).
- Prototipado de chat en inglés en una GPU única: al usar una base de 4 bits, el adaptador se puede cargar en entornos con VRAM limitada para pruebas de conversación.
- Fine-tuning adicional sobre el adaptador: por su configuración LoRA estándar puede servir de punto de partida para ajustes posteriores, aunque sin documentación del dataset previo el riesgo de interferencia es alto.
- Demostración técnica de despliegue con PEFT y `text-generation-inference`: útil para validar la integración del adaptador en un servidor de inferencia de texto.
- Prueba de concepto para validar el tooling (transformers, peft, accelerate, bitsandbytes) antes de emprender un ajuste propio con un dataset real.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que no documenta puntuaciones de evaluación y recomienda comparar con el modelo base en la tarea propia antes de confiar en el adaptador.

## Requisitos de hardware

- VRAM estimada: no disponible con exactitud; depende del modelo base Phi-4 cuantizado a 4 bits con bitsandbytes, que el autor indica que se descarga por separado. El adaptador en sí ocupa 262 MB.
- GPU requerida: CUDA obligatoria (la base está cuantizada con bitsandbytes, que no funciona en CPU de forma práctica).
- GPU recomendadas: no disponibles en la información proporcionada; cualquier GPU CUDA con VRAM suficiente para la base de 4 bits.
- Opciones de despliegue: `transformers` + `peft` + `accelerate` + `bitsandbytes` (ejemplo en la model card); tags de `text-generation-inference`. No se mencionan vLLM, llama.cpp ni Ollama (la base cuantizada con bitsandbytes no es compatible directamente con llama.cpp).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| `rahul21chavan/phi-4-lora` | Adaptador LoRA r16 sobre Phi-4 4-bit | No disponible | Apache-2.0 | HF (repo de adaptador) | Sin dataset ni benchmarks documentados |
| `unsloth/phi-4-unsloth-bnb-4bit` | Phi-4 en 4 bits (modelo base) | No disponible | Ver modelo base | HF | Base directa del adaptador |
| `microsoft/phi-4` | No disponible en la info | No disponible | Ver modelo base | HF | Modelo original sin cuantizar |
| Otros adaptadores LoRA de la comunidad sobre Phi-4 | Variable | Variable | Variable | HF | No disponible información concreta |

## Limitaciones y advertencias

- El autor lo califica explícitamente como experimento de aprendizaje, no como modelo listo para producción.
- Sin documentación del dataset de entrenamiento ni de métricas: el adaptador puede degradar el comportamiento del base; es obligatorio evaluar en la tarea objetivo.
- Hereda los sesgos y limitaciones del modelo base Phi-4.
- Idiomas soportados declarados: solo inglés.
- Longitud de contexto no especificada en el repo del adaptador; depende del base.
- Requiere CUDA por la cuantización bitsandbytes; no hay una versión GGUF del adaptador.
- Conviene revisar los términos de licencia del modelo base (`unsloth/phi-4-unsloth-bnb-4bit` y `microsoft/phi-4`), ya que el adaptador declara Apache-2.0 pero el uso combinado puede estar sujeto a condiciones adicionales.
- Riesgo de alucinación no evaluado en este adaptador; no hay datos específicos.

## Enlaces

- Repositorio del adaptador: [https://huggingface.co/rahul21chavan/phi-4-lora](https://huggingface.co/rahul21chavan/phi-4-lora)
- Modelo base cuantizado: [https://huggingface.co/unsloth/phi-4-unsloth-bnb-4bit](https://huggingface.co/unsloth/phi-4-unsloth-bnb-4bit)
- Modelo original: [https://huggingface.co/microsoft/phi-4](https://huggingface.co/microsoft/phi-4)
- Unsloth: [https://github.com/unslothai/unsloth](https://github.com/unslothai/unsloth)
- TRL: [https://github.com/huggingface/trl](https://github.com/huggingface/trl)
- GitHub del autor: [https://github.com/rahul21chavan](https://github.com/rahul21chavan)
- Portfolio del autor: [https://rahul21chavan.github.io](https://rahul21chavan.github.io)
- LinkedIn del autor: [https://www.linkedin.com/in/rahulchavan01](https://www.linkedin.com/in/rahulchavan01)

# Tonic/halo-ws-f-sft-luciole1b

## Resumen

`Tonic/halo-ws-f-sft-luciole1b` es un adaptador LoRA (PEFT) obtenido mediante fine-tuning supervisado (SFT) de peso completo en espacio de pesos sobre el modelo base `OpenLLM-France/Luciole-1B-Instruct-1.1`. Lo publica el usuario Tonic como participante en la competicion White Circle Halo Competition (track `ft-hf`, fecha limite 10 de diciembre de 2026), con el lider de equipo @Josephrp y entrenamiento realizado en una RTX 4090 de Daytona.

El adaptador se entrena con rango LoRA r=64, tasa de aprendizaje 1e-4, una epoca y base en bf16, sobre 36 000 filas verificadas del conjunto `Tonic/halo-ws-data-ws4/train.jsonl`. Su relevancia es acotada: se trata de un artefacto experimental de competicion, no de un modelo de produccion, y no incluye todavia resultados de evaluacion publicados.

El modelo base Luciole-1B-Instruct-1.1 es un modelo de 1B parametros orientado al frances del proyecto OpenLLM-France, por lo que el adaptador hereda esa orientacion linguistica y el tamano reducido del base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada del base Luciole-1B; detalles no disponibles) |
| Parametros totales | ~1B en el modelo base; el adaptador LoRA (r=64) anade un subconjunto no cuantificado en la ficha |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible en la ficha; el base Luciole esta orientado al frances |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA de rango 64 sobre el modelo base `OpenLLM-France/Luciole-1B-Instruct-1.1`, entrenado con SFT en espacio de pesos (weight-space) mediante el script `scripts/training/sft.py` del proyecto Halo. El entrenamiento usa precision bf16 para el base, tasa de aprendizaje 1e-4 y 1.0 epoca sobre 36 000 filas verificadas de `Tonic/halo-ws-data-ws4/train.jsonl`. No se documenta en la ficha el numero de tokens totales, la composicion del dataset ni si hubo etapas de RLHF o DPO.

No se describen innovaciones tecnicas adicionales (decodificacion especulativa, atencion lineal, mezcla de expertos, etc.) en la informacion disponible. El enfasis del proyecto Halo es el ajuste en espacio de pesos, pero la ficha no detalla el metodo mas alla de la configuracion LoRA indicada.

## Capacidades

- Generacion de texto en el modelo base Luciole-1B-Instruct-1.1 (capacidades concretas del adaptador no documentadas).
- Razonamiento, codigo y matematicas: no disponible de forma especifica para este adaptador.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible en la ficha; el base esta orientado al frances.
- Capacidades especiales (modo thinking, vision, audio): no disponible.

## Casos de uso

- Evaluacion experimental en competiciones de fine-tuning: el adaptador sirve para medir el efecto de SFT en espacio de pesos con LoRA r=64 sobre un base de 1B, dentro del track `ft-hf` de la White Circle Halo Competition.
- Investigacion sobre adaptadores de bajo rango: permite estudiar como un adaptador de ~1 GB de repo modifica el comportamiento de Luciole-1B sin reentrenar el base completo.
- Reproduccion de experimentos: al estar publicados el script, la configuracion (r=64, lr 1e-4, 1 epoca) y el dataset de 36 000 filas, se puede replicar el entrenamiento en una GPU consumer como la RTX 4090 usada por el autor.
- Prototipado rapido en frances: si se confirma el rendimiento del base, el adaptador puede servir para pruebas de generacion de texto en frances en entornos de desarrollo con recursos limitados.
- Fine-tuning incremental: al ser un adaptador PEFT, se puede cargar sobre el base y seguir ajustando con nuevos datos sin tocar los pesos originales.
- Comparativa de metodos de ajuste: util como punto de referencia frente a otros adaptadores o metodos de la misma competicion para comparar enfoques de weight-space SFT.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La propia ficha indica que el entrenamiento y la evaluacion estan en curso y que los resultados se actualizaran automaticamente desde `Tonic/halo-demo-v1`.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma especifica; para un base de ~1B en bf16 se situa en torno a 2-3 GB de pesos, mas overhead de contexto y activaciones.
- GPU recomendadas: el autor entreno en una RTX 4090; para inferencia de un modelo de 1B son suficientes GPUs consumer de gama media-alta.
- Cabe en GPU consumer: si, previsiblemente en tarjetas con 6-8 GB o mas de VRAM en bf16/fp16, y menos con cuantizacion (no documentada).
- Opciones de despliegue: al ser un adaptador PEFT sobre safetensors, se carga con la libreria `peft` sobre el base; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Tonic/halo-ws-f-sft-luciole1b | ~1B (base) + adaptador LoRA r=64 | no disponible | sin benchmarks publicados | apache-2.0 | Hugging Face (adaptador PEFT) |
| OpenLLM-France/Luciole-1B-Instruct-1.1 | ~1B | no disponible | no disponible en esta ficha | no disponible en esta ficha | Hugging Face |
| Otros adaptadores de la White Circle Halo Competition | no disponible | no disponible | no disponible | no disponible | Hugging Face |

No se dispone de datos suficientes para una comparativa cuantitativa con alternativas de la misma categoria.

## Limitaciones y advertencias

- Artefacto experimental de competicion: no hay evaluacion publicada que respalde su calidad; el propio README indica que los resultados estan pendientes.
- Es un adaptador LoRA, no un modelo autonomo: requiere cargar el base `OpenLLM-France/Luciole-1B-Instruct-1.1` para funcionar.
- Sesgos conocidos: no documentados; hereda los del modelo base.
- Riesgo de alucinacion: no evaluado en la informacion disponible; en un modelo de 1B es esperable un riesgo relevante en tareas de conocimiento.
- Limitaciones de contexto e idioma: no documentadas; el base esta orientado al frances, por lo que el rendimiento en castellano u otros idiomas no esta garantizado.
- Restricciones de licencia: apache-2.0 en el adaptador; deben verificarse las condiciones del modelo base y del dataset de entrenamiento antes de uso comercial.
- Uso en produccion: no recomendado sin evaluacion previa, dado que no hay benchmarks ni documentacion de robustez.

## Enlaces

- Hugging Face: https://huggingface.co/Tonic/halo-ws-f-sft-luciole1b
- Modelo base: https://huggingface.co/OpenLLM-France/Luciole-1B-Instruct-1.1
- Dataset de entrenamiento: https://huggingface.co/datasets/Tonic/halo-ws-data-ws4
- Demo/evaluacion de la competicion: https://huggingface.co/Tonic/halo-demo-v1

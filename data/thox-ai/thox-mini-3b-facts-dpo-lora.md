# Thox-ai/thox-mini-3b-facts-dpo-lora

## Resumen

thox-mini-3b-facts-dpo-lora es un adaptador LoRA (rango 64, alpha 128) entrenado por Thox-ai mediante DPO (Direct Preference Optimization) sobre datos de preferencias de hechos corporativos de la empresa, aplicado sobre el modelo base meta-llama/Llama-3.2-3B-Instruct. No es un modelo completo, sino un adaptador PEFT que debe cargarse junto al modelo base de 3B parametros de Meta.

El adaptador esta marcado explicitamente por su autor como "not-for-release" e "internal only": segun la model card, falla el gate de evaluacion de hechos corporativos de Thox y no debe publicarse ni promocionarse. El repositorio es publico en Hugging Face Hub, pero el propio autor advierte que no debe desplegarse en produccion.

Su relevancia es limitada: sirve como ejemplo documentado de un adaptador DPO fallido sobre Llama 3.2 3B Instruct, con implicaciones para quienes evaluen adaptadores LoRA de terceros o disenen pipelines de evaluacion de hechos corporativos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder-only (Llama 3.2 3B Instruct) |
| Parametros totales | No disponible (adaptador LoRA r64, alpha 128; el modelo base tiene 3B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la ficha (heredada del modelo base Llama 3.2 3B Instruct) |
| Tipos de cuantizacion | No disponible (el adaptador se distribuye en safetensors; la cuantizacion depende del modelo base) |
| Idiomas soportados | Ingles (en) |
| Licencia | Llama 3.2 Community License |
| Formato de pesos | safetensors (adaptador PEFT/LoRA, 0.8 GB de repo) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 64 y alpha 128 entrenado con DPO sobre datos de preferencias de hechos corporativos de Thox. Se aplica sobre meta-llama/Llama-3.2-3B-Instruct, un transformer decoder-only de 3.000 millones de parametros de la familia Llama 3.2 de Meta. No se especifica en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset de preferencias ni hiperparametros de DPO mas alla del rango y alpha del LoRA.

No se documentan innovaciones tecnicas destacables. El unico detalle relevante es el estado de evaluacion: el autor indica que el adaptador falla el gate de hechos corporativos de Thox y que no existe un resultado aprobado publicado para este adaptador.

## Capacidades

- Generacion de texto conversacional (heredada del modelo base Llama 3.2 3B Instruct).
- Entrenamiento especifico en hechos corporativos de Thox mediante DPO, aunque el propio autor indica que falla el gate de evaluacion de esos hechos.
- Capacidades del modelo base: generacion de texto, razonamiento basico, codigo y matematicas a nivel de un modelo de 3B.
- Soporte de tool calling y function calling: no disponible en la informacion del adaptador (depende del modelo base).
- Capacidades de agentes y razonamiento multi-paso: no disponible en la informacion del adaptador.
- Capacidades multilingues: limitadas al ingles segun la model card.
- Capacidades especiales (vision, audio, thinking mode): no disponibles.

## Casos de uso

- Evaluacion de adaptadores LoRA de terceros: util como caso de estudio para disenar pipelines que detecten adaptadores que fallan gates de evaluacion antes de desplegarlos.
- Investigacion sobre DPO en modelos pequenos: permite reproducir el setup (LoRA r64, alpha 128 sobre Llama 3.2 3B Instruct) para comparar tecnicas de alineacion de hechos.
- Analisis de fallos de alineacion: el adaptador documenta un fallo conocido en hechos corporativos, lo que lo hace util para estudiar modos de fallo de DPO.
- Referencia de integracion PEFT: el snippet de carga con PeftModel y AutoModelForCausalLM sirve como ejemplo de como montar un adaptador sobre Llama 3.2.
- Pruebas de infraestructura de inferencia: al ser un adaptador pequeno (0.8 GB), es adecuado para validar pipelines de carga dinamica de adaptadores en vLLM, TGI o transformers.
- Docencia y formacion: ejemplo de model card con advertencias de no despliegue y estado de evaluacion fallido.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica unicamente que el adaptador falla el gate de hechos corporativos de Thox y que no hay un resultado aprobado publicado.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma especifica para el adaptador; el modelo base Llama 3.2 3B Instruct en FP16 requiere aproximadamente 6-7 GB de VRAM, y en cuantizacion 4-bit alrededor de 2-3 GB.
- GPU recomendadas: no especificadas en la informacion disponible; por tamano del modelo base, cabria en RTX 4090, RTX 3090, A100 y H100.
- GPU de consumo: el modelo base de 3B cabe en GPUs de consumo con 8 GB o mas de VRAM en cuantizacion 4-bit.
- Opciones de despliegue: transformers con PEFT (segun el snippet de la model card); vLLM, llama.cpp, Ollama y TGI no estan documentados para este adaptador en la informacion disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| thox-mini-3b-facts-dpo-lora | Adaptador LoRA sobre 3B | No disponible | Falla gate de hechos corporativos | Llama 3.2 | Publico en HF, marcado not-for-release |
| meta-llama/Llama-3.2-3B-Instruct | 3B | No disponible en la ficha | Modelo base de referencia | Llama 3.2 | Publico en HF |
| Otros adaptadores LoRA de 3B | Variable | Variable | No disponible | Variable | No disponible |

No se dispone de datos de benchmarks para comparar el adaptador con alternativas de la misma categoria.

## Limitaciones y advertencias

- Estado not-for-release: el autor indica explicitamente que el adaptador es interno, falla el gate de hechos corporativos y no debe publicarse ni promocionarse.
- Conocido como malo en hechos corporativos: la model card advierte "Known-bad on company facts: do not deploy".
- Riesgo de alucinacion: al fallar en hechos corporativos, el riesgo de respuestas incorrectas sobre informacion de la empresa es alto.
- Idioma: solo ingles segun la model card.
- Licencia: Llama 3.2 Community License, con las restricciones de uso comercial y atribucion de esa licencia; el adaptador se distribuye bajo esos terminos.
- Contexto: no se documenta la longitud de contexto del adaptador; depende del modelo base.
- Repositorio publico con advertencia de visibilidad: la model card aclara que el repositorio es publico aunque el texto original lo describia como privado o interno, pero las limitaciones de uso siguen aplicando.
- Uso en produccion: no recomendado bajo ninguna circunstancia segun el propio autor.

## Enlaces

- Hugging Face: https://huggingface.co/Thox-ai/thox-mini-3b-facts-dpo-lora
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Licencia Llama 3.2: no disponible como enlace en la informacion proporcionada
- Paper de DPO: no disponible en la informacion proporcionada
- Repositorio o demo adicional: no disponible en la informacion proporcionada

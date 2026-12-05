# RuVI-AI/inix-qwen3.5-4b-distill

## Resumen

RuVI-AI/inix-qwen3.5-4b-distill es un adaptador LoRA publicado por RuVI-AI sobre el modelo base unsloth/Qwen3.5-4B. Se distribuye como repositorio PEFT (0,1 GB) con pesos en safetensors y esta etiquetado como un ajuste fino supervisado (SFT) realizado con las librerias TRL y Unsloth. No es un modelo completo, sino un delta de pesos que debe cargarse junto al checkpoint base para poder ejecutarse.

La model card publicada es una plantilla sin rellenar: practicamente todos los campos (desarrollador, tipo de modelo, idiomas, licencia, datos de entrenamiento, hiperparametros y evaluacion) aparecen como "More Information Needed". Esto significa que la unica informacion fiable disponible es la metadata del repositorio: modelo base, libreria, tamano del repo, tags y fecha de creacion.

Su relevancia es limitada y practica: sirve como ejemplo de flujo de destilacion/SFT sobre Qwen3.5-4B con Unsloth, pero al no haber documentacion ni benchmarks no es posible validar su calidad. Cualquier evaluacion seria requiere descargar el adaptador, fusionarlo con el modelo base y ejecutar pruebas propias.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer Qwen3.5-4B; arquitectura del modelo base no detallada en la informacion disponible |
| Parametros totales | 4B (heredados del modelo base unsloth/Qwen3.5-4B); numero exacto de parametros del adaptador no disponible |
| Parametros activos | no disponible (no se indica que el modelo base sea MoE) |
| Longitud de contexto | no disponible (depende del modelo base Qwen3.5-4B) |
| Tipos de cuantizacion | no disponible; el adaptador se distribuye en safetensors y puede combinarse con cuantizaciones del modelo base (no confirmado por el autor) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA de bajo rango entrenado mediante SFT (supervised fine-tuning) con TRL y Unsloth, segun los tags del repositorio. La arquitectura subyacente corresponde al modelo base unsloth/Qwen3.5-4B, un transformer de aproximadamente 4.000 millones de parametros; la model card no aporta detalles sobre numero de capas, dimensiones, tipo de atencion ni vocabulario.

No hay informacion sobre el dataset de entrenamiento, el numero de tokens, la composicion de los datos, el rango y alpha del adaptador, la tasa de aprendizaje, el numero de pasos ni si se aplicaron tecnicas de RLHF o DPO. El nombre "distill" sugiere destilacion desde un modelo mayor, pero el autor no lo documenta. Tampoco se especifican innovaciones tecnicas adicionales. La version de PEFT indicada en la model card es 0.22.0.

## Capacidades

- Generacion de texto conversacional, segun el pipeline declarado (text-generation) y el tag "conversational".
- Ajuste fino supervisado orientado presumiblemente a seguir instrucciones, aunque el autor no describe el objetivo concreto del entrenamiento.
- Capacidades heredadas del modelo base Qwen3.5-4B (razonamiento, codigo, matematicas, multilingue): no confirmadas ni evaluadas para este adaptador.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles.
- Capacidades especiales (modo thinking, vision, audio): no disponibles.

## Casos de uso

- Experimentacion con destilacion y SFT: el adaptador sirve como punto de partida para reproducir o comparar pipelines de ajuste fino sobre Qwen3.5-4B con Unsloth y TRL, dado su reducido tamano (0,1 GB) y su naturaleza PEFT.
- Prototipado de asistentes conversacionales en local: fusionando el adaptador con el modelo base de 4B se puede desplegar un chatbot en una GPU de consumo, aunque la calidad no esta validada.
- Evaluacion comparativa de adaptadores: util para investigar el efecto de un SFT concreto frente al modelo base sin ajustar en tareas de instruccion.
- Base para fine-tuning adicional: al ser un adaptador LoRA, permite continuar el entrenamiento o combinarlo con otros adaptadores (merging) en flujos de investigacion.
- Pruebas de integracion con el ecosistema Hugging Face: sirve para validar la carga de adaptadores PEFT con transformers y la fusion con el checkpoint base en pipelines propios.
- Docencia y formacion: ejemplo didactico de publicacion de un adaptador LoRA con model card por completar, util para ilustrar buenas y malas practicas de documentacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador en si ocupa unos 0,1 GB; el modelo base de 4B requiere aproximadamente 8 GB en FP16 y entre 2,5 y 3 GB en cuantizacion de 4 bits (estimacion estandar para 4B, no confirmada por el autor).
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para FP16 (RTX 3060 Ti, RTX 4060 Ti, RTX 4070 en adelante); A100 o H100 no son necesarias para un modelo de este tamano.
- Cabe en GPU de consumo: si, previsiblemente en tarjetas con 8 GB o mas en cuantizacion, aunque no hay datos oficiales del autor.
- Opciones de despliegue: transformers con PEFT para cargar el adaptador; llama.cpp, Ollama o vLLM solo tras fusionar el adaptador con el modelo base y convertir los pesos (no documentado por el autor).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| RuVI-AI/inix-qwen3.5-4b-distill | 4B (base) + adaptador LoRA | no disponible | no disponible | safetensors (PEFT) | Hugging Face, 0 descargas |
| unsloth/Qwen3.5-4B (modelo base) | ~4B | no disponible | no disponible | safetensors | Hugging Face |
| Qwen3-4B (familia Qwen3) | ~4B | no disponible en esta ficha | no disponible | safetensors, GGUF | Hugging Face |

No se dispone de datos de rendimiento para establecer una comparacion cuantitativa con alternativas de la misma categoria.

## Limitaciones y advertencias

- Model card practicamente vacia: sin datos de entrenamiento, evaluacion ni uso previsto, lo que impide validar el modelo antes de usarlo en produccion.
- Licencia no especificada: no se puede confirmar si el uso comercial esta permitido; ademas, la licencia efectiva queda condicionada por la del modelo base unsloth/Qwen3.5-4B, que debe consultarse por separado.
- Riesgo de alucinacion y sesgos: desconocido, al no existir evaluacion publicada; se heredan los del modelo base y los del dataset de SFT, no documentado.
- Limitaciones de contexto e idioma: no documentadas; dependen del modelo base.
- Sin descargas ni likes en el momento de la consulta: no hay evidencia de uso ni validacion por parte de la comunidad.
- Fecha de creacion futura en la metadata (diciembre de 2026): conviene verificar la integridad y procedencia del repositorio antes de confiar en el.
- Al ser un adaptador, no puede ejecutarse de forma autonoma: requiere cargar el modelo base unsloth/Qwen3.5-4B, con el coste de almacenamiento y computo asociado.

## Enlaces

- Repositorio del adaptador: https://huggingface.co/RuVI-AI/inix-qwen3.5-4b-distill
- Modelo base: https://huggingface.co/unsloth/Qwen3.5-4B
- Paper de referencia citado en la model card (Lacoste et al., 2019, impacto ambiental): https://arxiv.org/abs/1910.09700
- Calculadora de impacto ML: https://mlco2.github.io/impact#compute
- Libreria PEFT: https://github.com/huggingface/peft
- Libreria TRL: https://github.com/huggingface/trl
- Unsloth: https://github.com/unslothai/unsloth

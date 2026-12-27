# sranshh/mirrorexport-helpdesk-qwen25-lora

## Resumen
mirrorexport-helpdesk-qwen25-lora es un adaptador LoRA de PEFT publicado por el usuario sranshh sobre el modelo base Qwen/Qwen2.5-3B-Instruct. Segun la model card, se trata de un ajuste fino con aprendizaje supervisado (SFT) mediante TRL, orientado a generacion de texto conversacional en un dominio de helpdesk segun su nombre interno (helpdesk-lora-qwen25-v2). El repositorio contiene unicamente los pesos del adaptador en formato safetensors (0,1 GB), no un modelo completo.

El modelo hereda del base Qwen2.5-3B-Instruct las capacidades conversacionales de un transformer de 3B parametros, aunque la ficha del autor no documenta el dataset de entrenamiento, hiperparametros, idiomas ni licencia. Por su tamano y formato, es una pieza pensada para experimentacion rapida con fusión del adaptador o carga via peft en entornos con GPU de consumo. El interes practico es limitado: no hay descargas ni likes, y la documentacion es minima (la propia model card deja el campo model vacio en el ejemplo de quick start).

En resumen, se trata de un adaptador experimental de bajo perfil, util para quien quiera inspeccionar un fine-tuning LoRA de Qwen2.5-3B con TRL 1.6.0, pero sin garantias documentadas de calidad, licencia ni soporte.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base Qwen2.5-3B-Instruct) + adaptador LoRA |
| Parametros totales | 3B en el modelo base; parametros del adaptador: no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la ficha (el base Qwen2.5-3B-Instruct soporta 32 768 tokens) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible (la model card indica literalmente «licence: license») |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |
| Libreria | peft (PEFT 0.19.1) |
| Modelo base | Qwen/Qwen2.5-3B-Instruct |
| Tamano del repo | 0,1 GB |

## Arquitectura y entrenamiento
El artefacto es un adaptador LoRA de bajo rango sobre Qwen2.5-3B-Instruct, un transformer denso de 3 000 millones de parametros del que no se detallan en esta ficha las especificaciones internas (head dim, GQA, etc.). El entrenamiento se realizo con aprendizaje supervisado (SFT) usando TRL 1.6.0 y PEFT 0.19.1 sobre Transformers 5.16.1 y PyTorch 2.10.0, con Datasets 4.8.5 y Tokenizers 0.23.3.

No se han publicado datos sobre el numero de tokens de entrenamiento, la composicion del dataset, hiperparametros del LoRA (rango, alpha, modulos objetivo), ni si hubo etapas de RLHF o DPO adicionales. El nombre interno «helpdesk-lora-qwen25-v2» sugiere un uso orientado a soporte al cliente, pero no hay documentacion que lo confirme.

## Capacidades
- Generacion de texto conversacional en formato chat (segun la model card, pipeline text-generation).
- Razonamiento y codigo heredados del base Qwen2.5-3B-Instruct: no disponibles como capacidades verificadas en este adaptador concreto.
- Soporte de tool calling / function calling: no disponible en la documentacion del adaptador.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible (la ficha del autor no lista idiomas).
- Capacidad de pensamiento explicito: no disponible; la model card no menciona etiquetas think.
- Despliegue mediante transformers pipeline + peft: documentado en la model card.

## Casos de uso
- Experimentacion con LoRA sobre Qwen2.5-3B: cargar el adaptador con peft y evaluar la diferencia frente al modelo base en tareas de conversacion generica.
- Replicacion de pipelines SFT con TRL: usar la configuracion (TRL 1.6.0, PEFT 0.19.1) como referencia para entrenamientos propios sobre modelos Qwen2.5 pequenos.
- Prototipado rapido de asistentes de ayuda tecnica: aunque no hay evaluacion publicada, el nombre del checkpoing sugiere su uso como base para un bot de soporte; seria adecuado solo tras validar su calidad de forma interna.
- Fusion de adaptador (merge) para desplegar un modelo completo en inferencia local con llama.cpp o Ollama, si se convierte el modelo base al formato adecuado.
- Evaluacion de riesgos y licencias en modelos de terceros: util como caso practico de un artefacto con licencia «no disponible», para contrastar con modelos con licencia Apache-2.0.
- Docencia y formacion: ejemplo concreto de un adaptador PEFT pequeno (0,1 GB) para explicar el flujo SFT -> LoRA ->Transformers.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible de forma oficial; el modelo base Qwen2.5-3B-Instruct requiere aproximadamente 6-7 GB en bf16 o 4-5 GB en cuantizacion 8 bits, y en torno a 2-3 GB con cuantizacion 4 bits.
- GPU recomendadas: no disponibles; por tamano, encaja en RTX 3060/4060 Ti, RTX 4070, RTX 4090, y en GPUs de centro de datos como A100 o H100 sin problemas.
- Cabe en GPU de consumo: si, con 8 GB o mas en bf16 y 4-6 GB con cuantizacion 4/8 bits.
- Opciones de despliegue: transformers + peft (documentado), vLLM tras fusion del adaptador, llama.cpp u Ollama tras convertir el modelo base fusionado a GGUF.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| mirrorexport-helpdesk-qwen25-lora | Adaptador LoRA sobre base de 3B | No disponible en la ficha | No disponible | Hugging Face (0 descargas, 0 likes) |
| Qwen/Qwen2.5-3B-Instruct | 3B | 32 768 tokens | Apache-2.0 (segun el repositorio base) | Hugging Face, ampliamente usado |
| Mezclas LoRA de dominio generico (Trelis, CognitiveX, etc.) | LoRA sobre 3B-7B | Depende del base | Normalmente igual al base | Repositorios comunitarios |

El adaptador no tiene comparativa de rendimiento publicada; a igualdad de parametros, el base Qwen2.5-3B-Instruct es la referencia natural, pero no hay datos que permitan cuantificar la mejora o el debilitamiento tras el SFT.

## Limitaciones y advertencias
- La licencia no esta disponible: no puede asumirse que se herede la Apache-2.0 del modelo base sin verificacion; la model card literalmente indica «licence: license», lo que es un campo mal formado.
- La model card no documenta idiomas, dataset de entrenamiento, ni volumen de datos, lo que impide auditar sesgos y calidad.
- Riesgo de alucinacion: inherente al base Qwen2.5-3B, agravado por la falta de evaluacion del adaptador.
- No hay descargas ni likes, ni evaluacion comunitaria: no se dispone de evidencias externas de calidad.
- El nombre «helpdesk» sugiere dominio especifico, pero no hay ninguna muestra de prompts o datos de helpdesk documentados.
- El codigo de ejemplo de la model card pasa model="None", por lo que no debe usarse directamente sin corregir.
- El repositorio contiene solo el adaptador (0,1 GB): debe cargarse junto con el base Qwen2.5-3B-Instruct.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/sranshh/mirrorexport-helpdesk-qwen25-lora
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct
- Repositorio TRL: https://github.com/huggingface/trl

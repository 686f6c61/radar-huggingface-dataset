# OzzyGT/Kimodo_SOMA_RP_v1_1

## Resumen

Kimodo SOMA RP v1.1 es un modelo de generacion de movimiento (text-to-motion) desarrollado originalmente por NVIDIA y convertido al formato Diffusers por el usuario OzzyGT. El modelo toma una descripcion textual en ingles y produce secuencias de movimiento humano en 3D sobre el esqueleto SOMA77, preservando el movimiento de raiz (root motion) y expresando las coordenadas en metros con +Y hacia arriba y +Z como direccion frontal inicial. Esta pensado para animacion procedural, videojuegos, robotica simulada y previsualizacion de escenas.

La arquitectura combina un codificador de texto basado en Meta Llama 3 8B Instruct adaptado mediante LLM2Vec (con adaptadores MNTP y supervisado) y un modulo difusor de generacion de movimiento. El repositorio incluye 283.281.795 parametros reales en safetensors y ocupa 16,3 GB, lo que refleja la presencia del codificador de texto Llama 3 8B ademas de los pesos de movimiento.

Es relevante porque democratiza el acceso a un modelo de generacion de movimiento de NVIDIA a traves del ecosistema Diffusers, permitiendo integrarlo en pipelines modulares de Python con `ModularPipelineBlocks`. La version publicada acumula 7 descargas y 0 likes en el momento de la consulta, lo que indica un uso muy incipiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Difusor de movimiento con codificador de texto Llama 3 8B + LLM2Vec (adaptadores MNTP y supervisado) |
| Parametros totales | 283.281.795 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en safetensors, ejemplo en bfloat16 para text encoder y float32 por defecto) |
| Idiomas soportados | Ingles (en) |
| Licencia | kimodo-and-llama3-component-licenses (pesos de movimiento: NVIDIA Open Model License; text encoder: Meta Llama 3 Community License; codigo propio: Apache-2.0; codigo LLM2Vec adaptado: MIT) |
| Formato de pesos | safetensors (libreria diffusers) |

## Arquitectura y entrenamiento

El modelo es una conversion a Diffusers del modelo original `nvidia/Kimodo-SOMA-RP-v1.1`. La generacion de movimiento se realiza mediante un pipeline difusor modular (`ModularPipelineBlocks`) que combina bloques separados publicados en `OzzyGT/Kimodo_SOMA_Modular`. El condicionamiento textual lo aporta un codificador basado en Meta Llama 3 8B Instruct, adaptado con LLM2Vec mediante los adaptadores MNTP y supervisado de McGill-NLP, lo que transforma el modelo de lenguaje en un encoder de representaciones de frase adecuado para condicionar la difusion.

La salida se genera a 30 FPS con `num_frames=120` para cuatro segundos de movimiento, 100 pasos de inferencia por defecto y un parametro `seed` para controlar la variacion estocastica. El esqueleto de salida es SOMA77, con unidades en metros, +Y hacia arriba y +Z como direccion frontal inicial, y conserva el movimiento de raiz. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Generacion de movimiento humano 3D a partir de descripciones textuales en ingles.
- Soporte del esqueleto SOMA77 con movimiento de raiz preservado, lo que permite animaciones con desplazamiento real en la escena.
- Control de duracion mediante `num_frames` (por ejemplo, 120 frames = 4 segundos a 30 FPS).
- Control de calidad y coste computacional mediante `num_inference_steps` (100 por defecto).
- Reproducibilidad y variacion controlada mediante `seed`.
- Salida exportable a `.npz` comprimido con las claves del diccionario de movimiento.
- Integracion con el ecosistema Diffusers mediante `ModularPipelineBlocks` y `trust_remote_code`.
- No soporta prompts negativos.
- No se documentan capacidades de tool calling, agentes, vision ni audio.

## Casos de uso

- Animacion procedural en videojuegos: generar ciclos de marcha, carrera o gestos a partir de prompts como "A person jogs forward at a steady pace" para poblar escenas con NPCs sin animador dedicado, aprovechando el movimiento de raiz para el desplazamiento.
- Previsualizacion de escenas cinematograficas: producir borradores de movimiento de cuatro segundos a 30 FPS para validar blocking y camara antes de la captura final con motion capture.
- Simulacion robotica y biomecanica: exportar secuencias SOMA77 en metros con +Y arriba para alimentar simuladores fisicos o estudios de locomocion.
- Generacion de datasets sinteticos de movimiento: crear variaciones con distintas semillas para aumentar corpus de entrenamiento de clasificadores de accion o modelos de prediccion de pose.
- Prototipado en herramientas de creacion 3D: integrar el pipeline Diffusers en scripts de Blender o Unity para generar clips rapidos a partir de descripciones en lenguaje natural.
- Investigacion en text-to-motion: usar el modelo como baseline reproducible en experimentos academicos, aprovechando la conversion a Diffusers y la licencia abierta de los pesos de movimiento.
- Educacion y demos interactivas: mostrar en notebooks el flujo completo de prompt a `.npz` con control de semilla y pasos de inferencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el repositorio ocupa 16,3 GB y el ejemplo carga el text encoder en bfloat16 y el resto en float32, por lo que se recomienda al menos 16-24 GB de VRAM para ejecucion comoda.
- GPU recomendadas: NVIDIA A100, H100 o RTX 4090 para inferencia sin cuantizacion; GPUs consumer de gama alta con 16 GB o mas podrian ser suficientes con precision reducida.
- Cabe en GPU consumer: probablemente en RTX 4090 (24 GB) y modelos con 16 GB o mas, aunque no se confirma oficialmente.
- Opciones de despliegue: Diffusers 0.41.0, transformers 5.20.2, peft 0.21.2, accelerate >=1.15, safetensors >=0.8 y numpy. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; el ejemplo usa 100 pasos de inferencia para 120 frames.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Kimodo SOMA RP v1.1 (este, conversion Diffusers) | 283.281.795 | No disponible | NVIDIA Open Model License + Llama 3 Community License | Hugging Face, diffusers |
| nvidia/Kimodo-SOMA-RP-v1.1 (original) | No disponible | No disponible | NVIDIA Open Model License | Hugging Face |
| Otros modelos text-to-motion | No disponible | No disponible | No disponible | No disponible |

No se dispone de informacion suficiente para comparar con alternativas de la misma categoria mas alla del modelo original de NVIDIA del que deriva esta conversion.

## Limitaciones y advertencias

- Solo admite prompts en ingles.
- No soporta prompts negativos, lo que limita el control fino sobre el resultado.
- El esqueleto de salida esta fijado a SOMA77; no se documenta soporte para otros esqueletos.
- La licencia es compuesta: los pesos de movimiento se rigen por la NVIDIA Open Model License y el text encoder por la Meta Llama 3 Community License, con obligaciones adicionales de atribucion y politica de uso aceptable. Es imprescindible revisar ambas antes de un uso comercial.
- El codigo propio se distribuye bajo Apache-2.0, pero el codigo LLM2Vec adaptado mantiene licencia MIT; consultar el fichero NOTICE para la atribucion completa.
- Riesgo de alucinacion de movimiento: al ser un modelo generativo, puede producir secuencias fisicamente implausibles o inconsistentes con el prompt.
- No se documentan sesgos especificos, pero al estar condicionado por un LLM (Llama 3 8B) puede heredar sesgos de representacion del corpus de texto.
- El uso de `trust_remote_code=True` en el ejemplo implica ejecutar codigo del repositorio; conviene auditar el codigo antes de desplegarlo en produccion.
- El modelo es una conversion no oficial de un modelo de NVIDIA; no hay garantia de paridad exacta con el original.
- La adopcion es muy baja (7 descargas, 0 likes), por lo que la comunidad y el soporte son limitados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/OzzyGT/Kimodo_SOMA_RP_v1_1
- Modelo original de NVIDIA: https://huggingface.co/nvidia/Kimodo-SOMA-RP-v1.1
- Repositorio Kimodo: https://github.com/nv-tlabs/kimodo
- Bloques modulares Diffusers: https://huggingface.co/OzzyGT/Kimodo_SOMA_Modular
- Meta Llama 3 8B Instruct: https://huggingface.co/meta-llama/Meta-Llama-3-8B-Instruct
- LLM2Vec MNTP: https://huggingface.co/McGill-NLP/LLM2Vec-Meta-Llama-3-8B-Instruct-mntp
- LLM2Vec supervisado: https://huggingface.co/McGill-NLP/LLM2Vec-Meta-Llama-3-8B-Instruct-mntp-supervised
- Repositorio LLM2Vec: https://github.com/McGill-NLP/llm2vec
- Politica de uso aceptable de Llama 3: https://llama.meta.com/llama3/use-policy
- Video de ejemplo: https://huggingface.co/datasets/OzzyGT/diffusers-examples/resolve/main/Kimodo_SOMA_Modular/Kimodo_SOMA_RP_v1_1_jog_seed42.mp4

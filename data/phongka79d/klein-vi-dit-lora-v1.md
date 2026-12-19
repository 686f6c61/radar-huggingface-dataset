# phongka79d/klein-vi-dit-lora-v1

## Resumen

klein-Vi DiT LoRA v1 es un adaptador LoRA de bajo rango (rank 32, alpha 32) para generacion de texto a imagen, publicado por el usuario phongka79d sobre el modelo base black-forest-labs/FLUX.2-klein-base-4B, un transformer de difusion (DiT) de 4.000 millones de parametros. El adaptador se ha entrenado con 400 imagenes generadas por Qwen-Image-2.1 (variante de ChatR Labs) y su proposito es mejorar la calidad estetica y el ajuste a la instruccion en vietnamita ("Vi" en el nombre) dentro del ecosistema FLUX.2-klein.

El LoRA se entrena con el script train_dreambooth_lora_flux2_klein.py de diffusers v0.39.0 (rank 32, alpha 32, resolucion 512x512, batch 4, learning rate 1e-4, 1.000 pasos) y se distribuye como pesos pytorch_lora_weights.safetensors de aproximadamente 0,3 GB. Se recomienda fusionarlo sobre la variante de 1 paso (epfl-vita/flux2-klein-1step-rdm) o la de 4 pasos (black-forest-labs/FLUX.2-klein-4B) mediante infer/dit_lora.py del repositorio jeveration.

Es relevante ahora porque muestra un patron de adaptacion ligera sobre modelos DiT de 4B para idiomas de bajos recursos, con evaluaciones reproducibles en un conjunto de desarrollo de 400 prompts (GenEval-vi) y comparaciones frente a un modelo de referencia de 8 pasos. Su licencia, qwen-research-license, restringe el uso a investigacion y evaluacion no comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (rank 32, alpha 32) sobre transformer de difusion (DiT) FLUX.2-klein-base-4B |
| Parametros totales | No disponible (adaptador LoRA; repo de 0,3 GB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo text-to-image) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (entrenado con captions en vietnamita) |
| Licencia | qwen-research-license (uso no comercial, investigacion y evaluacion) |
| Formato de pesos | pytorch_lora_weights.safetensors (safetensors) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 32 y alpha 32 que se inyecta en las capas del DiT del modelo base FLUX.2-klein-base-4B (4.000 millones de parametros). El entrenamiento se realizo con el script train_dreambooth_lora_flux2_klein.py de diffusers v0.39.0, a resolucion 512x512, batch 4, learning rate 1e-4 y 1.000 pasos totales, guardando checkpoints cada 250 pasos. El dataset de entrenamiento es klein-vi-teacher-qwen21-v1, compuesto por 400 imagenes generadas por Qwen-Image-2.1 (ChatR Labs) con captions depuradas frente a un conjunto de evaluacion para evitar contaminacion.

El checkpoint seleccionado es checkpoint-1000 con intensidad 1,0, segun la decision D-040 y los resultados documentados en D-043 del archivo docs/decisions.md del repositorio. El adaptador esta pensado para fusionarse sobre la variante de 1 paso (epfl-vita/flux2-klein-1step-rdm) o la de 4 pasos (black-forest-labs/FLUX.2-klein-4B) mediante el script infer/dit_lora.py del repositorio jeveration. No se documenta el uso de RLHF, DPO ni tecnicas de decodificacion especulativa.

## Capacidades

- Generacion de imagenes a partir de texto (text-to-image), heredada del modelo base FLUX.2-klein-base-4B.
- Mejora de calidad estetica y ajuste a la instruccion en prompts en vietnamita, segun las metricas del autor.
- Compatible con fusion sobre variantes de 1 paso y 4 pasos del modelo base.
- Capacidad de control de intensidad del adaptador (se reporta intensidad 1,0 como configuracion elegida).
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, vision ni audio.

## Casos de uso

- Generacion de imagenes en vietnamita para investigacion: el LoRA se fusiona sobre FLUX.2-klein-4B y se usa para generar imagenes a partir de prompts en vietnamita, aprovechando que el adaptador se entreno con captions en ese idioma y mejora el ajuste a la instruccion (+0,005 en el conjunto dev, con intervalo de confianza de -0,016 a +0,026).
- Experimentacion academica con LoRA sobre DiT: sirve como referencia reproducible de un entrenamiento LoRA de rank 32 sobre un DiT de 4B, con scripts y decisiones documentadas (D-040, D-043, D-046, D-048), adecuado para estudios de adaptacion ligera.
- Evaluacion comparativa de calidad estetica: el adaptador permite medir el efecto de un LoRA sobre metricas laion_aes (+0,122) y musiq (+1,24) frente al mismo modelo sin LoRA, util en estudios de evaluacion de modelos generativos.
- Prototipado de pipelines de inferencia rapida: al fusionarse sobre la variante de 1 paso (flux2-klein-1step-rdm), permite generar imagenes en 512 px con latencias bajas para pruebas de concepto no comerciales.
- Generacion de imagenes en 1024 px con 4 pasos: fusionado sobre FLUX.2-klein-4B con dos LoRA de texto de segunda generacion, el autor reporta 1,88-2,42 segundos por imagen en una RTX 4090, lo que lo hace util para benchmarking de throughput en GPU de consumo.
- Docencia y formacion: al ser un adaptador pequeno (0,3 GB) con licencia de investigacion, es adecuado para talleres sobre fine-tuning de modelos de difusion sin necesidad de reentrenar el modelo base completo.

## Benchmarks y rendimiento

El autor reporta resultados en su conjunto de desarrollo (GenEval-vi, 400 prompts, 2 semillas) comparando el modelo con y sin el LoRA:

| Metrica | Diferencia frente a sin LoRA | Intervalo |
|---|---|---|
| laion_aes | +0,122 | +0,106 a +0,139 |
| musiq | +1,24 | +1,00 a +1,48 |
| Ajuste a la instruccion | +0,005 | -0,016 a +0,026 |
| Velocidad | sin cambios | no disponible |
| Diversidad entre semillas | 0,995 -> 0,811 | no disponible |

Comparaciones adicionales reportadas por el autor:

| Escenario | Resultado |
|---|---|
| 110 prompts fuera de GenEval, fusionado en 1 paso a 512 px | Mejor que sin LoRA en ambas metricas, pero "peor" que el modelo de referencia segun la regla pre-registrada |
| 220 prompts nuevos, fusionado en 4 pasos a 1024 px, con dos LoRA de texto de segunda generacion | Prompts con tono: "no peor dentro del margen" (tasa de victoria laion_aes 0,532, musiq 0,495, ajuste a la instruccion +0,087); prompts sin tono: "sin conclusion" (musiq 0,432, limite inferior 0,363) |
| Mismo escenario de 4 pasos a 1024 px sin este LoRA | "Peor" que el modelo de referencia |

Latencia reportada: 1,88-2,42 segundos por imagen en RTX 4090 para la configuracion de 4 pasos a 1024 px, frente a 5,19 segundos del modelo de referencia. El autor advierte que estas cifras son de desarrollo y no de informe final.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el adaptador pesa 0,3 GB y se fusiona sobre un modelo base de 4.000 millones de parametros, por lo que los requisitos de VRAM vienen determinados por el modelo base y la resolucion de generacion.
- GPU recomendadas: el autor reporta mediciones en RTX 4090 (1,88-2,42 s/imagen a 1024 px con 4 pasos). No se documentan mediciones en A100, H100 ni otras GPU.
- GPU de consumo: cabe en una RTX 4090 segun las mediciones del autor; no se documenta comportamiento en GPU de gama inferior.
- Opciones de despliegue: fusion del LoRA mediante infer/dit_lora.py del repositorio jeveration sobre epfl-vita/flux2-klein-1step-rdm o black-forest-labs/FLUX.2-klein-4B. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo text-to-image de este tipo).
- Latencia y throughput: 1,88-2,42 segundos por imagen en RTX 4090 (4 pasos, 1024 px); velocidad sin cambios frente al modelo sin LoRA segun el autor.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| klein-Vi DiT LoRA v1 | LoRA sobre DiT text-to-image | Adaptador sobre base de 4B | No aplica | qwen-research-license (no comercial) | Hugging Face (0 descargas, 0 likes) |
| black-forest-labs/FLUX.2-klein-base-4B | DiT text-to-image | 4.000 millones | No aplica | No disponible en la informacion | Modelo base referenciado |
| epfl-vita/flux2-klein-1step-rdm | Variante de 1 paso del base | No disponible | No aplica | No disponible en la informacion | Modelo base referenciado |
| black-forest-labs/FLUX.2-klein-4B | Variante de 4 pasos del base | No disponible | No aplica | No disponible en la informacion | Modelo base referenciado |

No se dispone de datos de benchmarks comparativos frente a otros adaptadores LoRA de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Licencia qwen-research-license: restringe el uso a investigacion y evaluacion, sin fines comerciales. Cualquier uso en produccion comercial requiere revisar los terminos de la licencia enlazada.
- El adaptador se entreno con imagenes generadas por Qwen-Image-2.1, por lo que hereda las limitaciones y sesgos de ese generador.
- El autor reporta una reduccion de la diversidad entre semillas (de 0,995 a 0,811), lo que puede producir imagenes menos variadas para un mismo prompt.
- Los resultados son de desarrollo (conjunto dev de 400 prompts) y no de informe final; el autor advierte explicitamente que sirven para ajustar, no para reportar.
- En prompts sin tono, la comparacion frente al modelo de referencia queda "sin conclusion" (limite inferior de musiq 0,363), por lo que la mejora no esta garantizada en todos los dominios.
- No se documentan idiomas soportados ni capacidades fuera del vietnamita; el uso en otros idiomas no esta validado.
- El modelo tiene 0 descargas y 0 likes en Hugging Face, sin validacion comunitaria independiente.
- No se documentan sesgos especificos, tasas de alucinacion ni limitaciones de contexto (no aplica a un modelo text-to-image).
- El adaptador requiere fusionarse sobre el modelo base para su uso; no es un modelo autonomo.

## Enlaces

- Hugging Face: https://huggingface.co/phongka79d/klein-vi-dit-lora-v1
- Modelo base: https://huggingface.co/black-forest-labs/FLUX.2-klein-base-4B
- Variante de 1 paso: https://huggingface.co/epfl-vita/flux2-klein-1step-rdm
- Variante de 4 pasos: https://huggingface.co/black-forest-labs/FLUX.2-klein-4B
- Licencia: https://huggingface.co/chatrlabs/Qwen-Image-2.1-Uncensored-Omni-Quantized/blob/main/LICENSE
- Repositorio jeveration (script infer/dit_lora.py y docs/decisions.md): no disponible como URL en la informacion proporcionada
- Dataset klein-vi-teacher-qwen21-v1: no disponible como URL en la informacion proporcionada

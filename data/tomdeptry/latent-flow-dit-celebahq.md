# Tomdeptry/latent-flow-dit-celebahq

## Resumen

LatentFlow-DiT es un modelo ligero de generacion texto-a-imagen basado en un Diffusion Transformer (DiT) de 38 millones de parametros (configuracion DiT-S/2), entrenado desde cero en el espacio latente del autoencoder `stabilityai/sd-vae-ft-ema`. Lo desarrolla el usuario Tomdeptry y se distribuye con licencia MIT en el repositorio `Tomdeptry/latent-flow-dit-celebahq`.

El modelo emplea Flow Matching condicional con transporte optimo por minilotes (OT-CFM) y muestreo de timesteps Logit-Normal (el esquema introducido en SD3), en lugar del entrenamiento DDPM clasico. El resultado es una convergencia mucho mas rapida en terminos de evaluaciones de funcion (NFE): con solo 5 pasos Heun alcanza un FID de 44,34 frente a 302,11 de DDPM/DDIM en el mismo presupuesto de NFE, y con 20 pasos llega a 41,98, superando a DDIM con 50 pasos (53,03).

Es relevante como referencia reproducible y de bajo coste para investigacion en generacion texto-a-imagen: el repositorio ocupa 0,1 GB y los pesos FP16 con EMA pesan aproximadamente 76 MB, lo que permite entrenar y evaluar pipelines completos de flow matching en una unica GPU de consumo. El dataset de entrenamiento es `Ryan-sjtu/celebahq-caption`, por lo que el dominio cubierto son caras de CelebA-HQ con sus descripciones textuales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Diffusion Transformer (DiT-S/2) con Flow Matching condicional y transporte optimo (OT-CFM); espacio latente de `stabilityai/sd-vae-ft-ema` |
| Parametros totales | 38 millones (aproximadamente, segun la model card) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica en el sentido de LLM; es un modelo texto-a-imagen) |
| Tipos de cuantizacion | Pesos de inferencia en FP16 con EMA; no se documentan otras cuantizaciones |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | Pesos PyTorch FP16 con EMA (repositorio de 0,1 GB; pesos de aproximadamente 76 MB) |
| Pipeline | text-to-image |
| Dataset de entrenamiento | Ryan-sjtu/celebahq-caption |
| Muestreador | Heun (evaluado a NFE=5 y NFE=20) |

## Arquitectura y entrenamiento

El modelo es un Diffusion Transformer (DiT) en configuracion S/2, con 38 millones de parametros, que opera sobre representaciones latentes producidas por el VAE `stabilityai/sd-vae-ft-ema` de Stable Diffusion. La formulacion de entrenamiento no es el objetivo DDPM habitual sino Flow Matching condicional con acoplamiento por transporte optimo en minilotes (OT-CFM), lo que reduce la variabilidad de las trayectorias de transporte y suele traducirse en muestreos mas precisos con pocos pasos. Complementariamente se usa muestreo de timesteps Logit-Normal, el esquema descrito en SD3, que concentra el entrenamiento en niveles de ruido intermedios.

La condicion de texto se inyecta en el transformer (el sufijo "TextConditionedDiT" de la model card) y el entrenamiento usa el dataset `Ryan-sjtu/celebahq-caption`. No se documenta en la informacion disponible el numero de tokens de imagen, la composicion detallada del dataset ni si se aplico RLHF o DPO (no aplicable en un modelo de difusion de este tipo). La innovacion tecnica destacable es la eficiencia en NFE: con 5 pasos Heun obtiene FID 44,34 frente a 302,11 de DDPM/DDIM, es decir, un FID 6,8 veces inferior, y con 20 pasos Heun alcanza FID 41,98 a 23,3 ms por imagen en A100, superando a DDIM con 50 pasos (53,03).

## Capacidades

- Generacion de imagen condicionada por texto en espacio latente (pipeline text-to-image).
- Generacion con muy pocos pasos de muestreo: NFE=5 y NFE=20 con muestreador Heun.
- Entrenamiento y muestreo con Flow Matching condicional y transporte optimo en minilotes.
- Compatibilidad con el espacio latente del VAE `stabilityai/sd-vae-ft-ema`, lo que permite reutilizar codificadores y decodificadores existentes.
- Pesos FP16 con EMA, listos para inferencia de bajo coste (aproximadamente 76 MB).
- Despliegue mediante Docker Compose (la model card indica `export HF_MODEL_REPO=Tomdeptry/latent-flow-dit-celebahq` y `docker compose up --build api`).
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, vision de entrada, audio ni modo thinking.

## Casos de uso

- Investigacion en flow matching y OT-CFM: el modelo sirve como implementacion de referencia de 38 millones de parametros para comparar OT-CFM frente a DDPM/DDIM con presupuestos de NFE equivalentes, en una unica GPU.
- Generacion de retratos sinteticos condicionados por texto en el dominio CelebA-HQ-caption: util para aumentacion de datos, estudios de privacidad o prototipado de interfaces de generacion facial.
- Prototipado rapido de pipelines texto-a-imagen: los pesos de 76 MB permiten levantar un servicio de demonstracion mediante Docker Compose sin necesitar un checkpoint de mil millones de parametros.
- Evaluacion de muestreadores: el mismo checkpoint permite medir Heun a NFE=5 y NFE=20, o comparar contra DDIM, para calibrar el compromiso calidad-latencia de un pipeline de generacion.
- Educacion y formacion tecnica: se puede entrenar y muestrear en pocas horas de GPU, lo que facilita explicar el paso de difusion clasica a flow matching sobre datos y codigo abiertos.
- Integracion en pipelines de investigacion academica: al compartir el espacio latente de `stabilityai/sd-vae-ft-ema`, se puede combinar con herramientas existentes de extraccion de latentes y evaluacion de FID para experimentos controlados.

## Benchmarks y rendimiento

| Metrica | Valor | Comparativa (mismo NFE salvo indicacion) |
|---|---|---|
| FID a NFE=5 (Heun) | 44,34 | DDPM/DDIM a NFE=5: 302,11 (FID 6,8 veces inferior) |
| FID a NFE=20 (Heun) | 41,98 | DDIM a NFE=50: 53,03 |
| Latencia a NFE=20 en A100 | 23,3 ms/imagen | no disponible para las alternativas citadas |

No se han publicado resultados de benchmarks adicionales (por ejemplo, CLIP score o evaluacion humana) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita en la model card; el repositorio ocupa 0,1 GB y los pesos FP16 con EMA pesan aproximadamente 76 MB, por lo que el modelo cabe holgadamente en cualquier GPU de consumo moderna, sumando la memoria del VAE `stabilityai/sd-vae-ft-ema` y del codificador de texto asociado.
- GPU de referencia reportada: A100, con 23,3 ms por imagen a NFE=20 (muestreador Heun).
- Cabe en GPU de consumo: si; con 38 millones de parametros en FP16 el cuello de botella es el VAE y el texto-encoder, no el DiT.
- Opciones de despliegue: el autor documenta un arranque con Docker Compose (`export HF_MODEL_REPO=Tomdeptry/latent-flow-dit-celebahq; docker compose up --build api`). No se documenta soporte para vLLM, llama.cpp, Ollama o TGI (no aplicables a un modelo de difusion de este tipo).
- Latencia y throughput: 23,3 ms por imagen en A100 a NFE=20; no se reporta throughput agregado ni latencias a NFE=5.

## Comparativa con modelos similares

| Modelo | Parametros | Muestreo | FID reportado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LatentFlow-DiT (DiT-S/2, este modelo) | 38 M | Heun, NFE=5 / NFE=20 | 44,34 (NFE=5) y 41,98 (NFE=20) | MIT | Hugging Face (`Tomdeptry/latent-flow-dit-celebahq`) |
| DiT-S/2 original (Peebles y Xie) | aproximadamente 33 M | DDPM/DDIM | no disponible en la informacion proporcionada para comparativa directa | no disponible | Adaptador oficial de DiT |
| Stable Diffusion 1.5 (referencia de espacio latente) | aproximadamente 860 M UNet | DDIM/PLMS | no comparable (otro dataset y resolucion) | CreativeML OpenRAIL-M | Hugging Face |
| SD3 (origen del muestreo Logit-Normal de timesteps) | no disponible | Flow matching, muestreo Logit-Normal | no comparado en la model card | Stability AI Community License | Hugging Face |

No se han publicado en la informacion disponible comparativas controladas con otros modelos de la misma categoria y el mismo dataset de evaluacion.

## Limitaciones y advertencias

- Dominio muy restringido: el entrenamiento usa `Ryan-sjtu/celebahq-caption`, por lo que se espera buen rendimiento solo en caras y descripciones similares a CelebA-HQ; no hay evidencia de generalizacion a otros dominios.
- Calidad absoluta moderada: los FID reportados (41,98-44,34) son propios de un modelo de 38 millones de parametros sobre un dataset acotado; no compiten con modelos de miles de millones de parametros.
- Sesgos del dataset: CelebA-HQ y sus captions presentan los sesgos conocidos de atributos faciales y demograficos; no se documenta ningun proceso de mitigacion.
- Riesgo de alucinacion visual y de atributos: al ser un modelo pequeno condicionado por texto, puede ignorar partes de la descripcion o inventar atributos no solicitados.
- Idiomas: la model card no especifica idiomas soportados; la informacion sobre el codificador de texto es no disponible, por lo que no se garantiza un rendimiento multilingue.
- Restricciones de licencia: licencia MIT, lo que permite uso comercial y modificacion siempre que se conserve el aviso de copyright; las licencias de componentes derivados (VAE de Stable Diffusion, codificador de texto si procede) deben verificarse por separado.
- Caveat de produccion: el repositorio no incluye resultados de benchmarks adicionales, evaluacion humana ni tests de robustez; el muestreo esta validado solo con Heun a NFE=5 y NFE=20.
- Cero descargas y cero likes en el momento de la consulta: no hay evidencia de uso comunitario ni de soporte activo.

## Enlaces

- Hugging Face: https://huggingface.co/Tomdeptry/latent-flow-dit-celebahq
- Dataset: https://huggingface.co/datasets/Ryan-sjtu/celebahq-caption
- VAE del espacio latente: https://huggingface.co/stabilityai/sd-vae-ft-ema
- No se proporcionan en la informacion disponible otros enlaces a papers, blogs, repositorios o demos.

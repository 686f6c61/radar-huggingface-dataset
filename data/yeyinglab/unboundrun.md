# YeyingLab/UnboundRun

## Resumen

UnboundRun es un world model guiado por motor (engine-guided) orientado a la generacion de video en primera persona de parkour. Lo desarrolla YeyingLab y se publica como un renderer causal de dos pasos que transforma una secuencia de observaciones whitebox (geometria y visibilidad proporcionadas por el motor) junto con un unico frame RGB de estilo en video RGB. El modelo no genera el movimiento ni la fisica: consume la trayectoria y la geometria del motor y se limita a sintetizar la apariencia visual coherente con ellas.

Tecnicamente es un fine-tune de Wan-AI/Wan2.2-TI2V-5B, el modelo de difusion texto-imagen-a-video de 5.000 millones de parametros de Wan, reutilizando su VAE causal oficial (Wan2.2_VAE.pth). El checkpoint publicado corresponde al estudiante final de la etapa 3 (`stage3/dit_step500.safetensors`) y se distribuye como archivo unico safetensors bajo licencia Apache 2.0, con un repositorio de 10,0 GB.

Su relevancia ahora radica en que propone una via distinta a la generacion de video libre: condicionar un difusor sobre observaciones whitebox permite control preciso de camara y geometria sin perder realismo, algo util para simulacion, videojuegos y entrenamiento de agentes embodied. El modelo acumula 1.311 descargas desde su publicacion el 1 de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Difusion (DiT) derivada de Wan2.2-TI2V-5B, con VAE causal compartido y commit de KV limpio en bloques de cuatro frames |
| Parametros totales | 5.000 millones (heredados del modelo base Wan2.2-TI2V-5B; no se detalla en la model card) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (generacion en bloques causales de 4 frames) |
| Tipos de cuantizacion | No disponible (checkpoint en safetensors de precision completa; no se documentan variantes GGUF/INT8) |
| Idiomas soportados | No disponible (el prompt de escena es fijo, con embeddings precalculados) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`stage3/dit_step500.safetensors`), VAE en `.pth` (Wan2.2_VAE.pth), embeddings en `shared/text_table.pt` |

## Arquitectura y entrenamiento

El renderer es un difusor de la familia Wan2.2-TI2V-5B adaptado mediante fine-tune para una tarea de video-a-video condicionada por whitebox. La inferencia es causal y por bloques: cada bloque de cuatro frames se genera con dos pasos de denoising y un commit de KV limpio, lo que mantiene coherencia temporal a bajo coste computacional. La memoria guiada por visibilidad 3D (3D visibility-guided memory) reside en el repositorio de codigo fuente y emplea geometria opcional del motor suministrada con la entrada. El VAE causal es el Wan2.2_VAE.pth oficial de Wan, con SHA-256 verificado frente a la release original.

La condicion de texto se fija a traves de `shared/text_table.pt`, que contiene los embeddings de un prompt de escena fijo, por lo que no hay variabilidad textual en inferencia. El entrenamiento se realizo en etapas; el checkpoint publicado es el estudiante final de la etapa 3 (step 500). No se documentan en la model card el numero de tokens de video, la composicion del dataset ni el uso de RLHF o DPO, aunque existe un dataset pareado de entrenamiento y validacion enlazado desde el repositorio.

## Capacidades

- Generacion de video RGB en primera persona condicionada por observaciones whitebox (geometria y visibilidad del motor).
- Control de estilo mediante un unico frame RGB de referencia.
- Renderizado causal por bloques de cuatro frames con dos pasos de denoising, adecuado para streaming.
- Memoria guiada por visibilidad 3D para mantener coherencia entre frames.
- Integracion con geometria opcional del motor de simulacion para control preciso de camara y oclusiones.
- Enfoque especifico en parkour en primera persona (saltos, volteretas, cambios de camara).
- No se documenta soporte de tool calling, agentes, thinking mode, vision general ni audio.

## Casos de uso

- Prototipado de videojuegos: dado un recorrido whitebox del motor y un frame de estilo, generar un video de referencia visual para validar la direccion artistica antes de producir assets 3D finales.
- Generacion de trailers y capturas dinamicas: usar la trayectoria controlada del motor para producir clips de parkour con camara y fisica coherentes, aprovechando que la geometria la dicta el motor y no el modelo.
- Simulacion de entrenamiento para agentes: generar observaciones RGB realistas a partir de un entorno fisico simulado, permitiendo entrenar politicas de navegacion con apariencia realista.
- Edicion y restilizado de video de parkour: sustituir la apariencia de un video existente manteniendo la trayectoria, usando el frame de estilo como referencia.
- Investigacion en world models: banco de pruebas para estudiar condicionamiento whitebox frente a generacion libre, comparando coherencia temporal y control de camara.
- Renderizado de previsiones y demos para esports o competiciones: producir clips cortos de rutas concretas sin necesidad de grabacion real.
- Evaluacion de pipelines de video-a-video: el checkpoint de 10 GB y la inferencia causal lo hacen adecuado para medir coste y calidad en entornos HPC con el codigo fuente disponible.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint pesa 10,0 GB en safetensors (incluye pesos del difusor y componentes auxiliares), mas la VAE Wan2.2_VAE.pth y el text_table. No se documenta la VRAM pico medida; como referencia practica, el modelo base Wan2.2-TI2V-5B suele requerir del orden de 24-40 GB en precision completa.
- GPU recomendadas: A100 80GB, H100, L40S o RTX 4090 (24 GB) con precision reducida; no hay datos confirmados de consumo.
- Cabe en consumer GPU: no se confirma en la model card; con cuantizacion no documentada, una RTX 4090 o RTX 5090 serian las opciones mas realistas.
- Opciones de despliegue: el repositorio usa `diffusion-single-file`, por lo que se apoya en el codigo de inferencia del repositorio GitHub de YeyingLab/UnboundRun en lugar de vLLM/Ollama/TGI (no aplica a difusion). No se documentan integraciones con frameworks de difusion estandar.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| UnboundRun | 5.000 M (base Wan2.2-TI2V-5B) | No disponible | Video-a-video parkour con condicionamiento whitebox | Apache 2.0 | HF (repositorio de 10 GB) |
| Wan2.2-TI2V-5B | 5.000 M | No disponible | Texto/imagen a video | Apache 2.0 | HF oficial Wan-AI |
| Modelos de world model condicionados por engine (p. ej. alternativas academicas) | No disponible | No disponible | Generacion guiada por geometria | No disponible | No disponible |

## Limitaciones y advertencias

- Dominio muy restringido: disenado para parkour en primera persona y condicionado por whitebox; no es un generador de video general.
- Prompt de escena fijo: los embeddings de texto estan precalculados en `shared/text_table.pt`, por lo que no hay control textual libre.
- Dependencia del motor: la calidad depende de la geometria y visibilidad proporcionadas; sin esa informacion, el modelo no puede operar como se describe.
- Riesgo de artefactos temporales: al ser un renderer de dos pasos con commit de KV cada cuatro frames, puede acumular deriva en secuencias largas (no documentado).
- Sin datos de benchmarks: no se puede comparar objetivamente su calidad frente a alternativas.
- Idiomas y sesgos: no disponibles; al ser un modelo de video, los sesgos potenciales son visuales y de dominio, no documentados.
- Licencia Apache 2.0 permisiva para uso comercial, con la obligacion de conservar avisos; verificar tambien la licencia del VAE original de Wan.
- Requiere descargar la VAE por separado desde el repositorio de Wan y verificar SHA-256 antes de usarla.
- El repositorio no incluye por si solo el codigo de memoria 3D visibility-guided: hace falta clonar el repositorio fuente para la inferencia completa.

## Enlaces

- Hugging Face: https://huggingface.co/YeyingLab/UnboundRun
- Paper (arXiv:2612.02942): https://arxiv.org/abs/2612.02942
- Codigo fuente e instrucciones de inferencia: https://github.com/YeyingLab/UnboundRun
- Pagina de proyecto y demos: https://yeyinglab.github.io/UnboundRun/
- Dataset de entrenamiento y validacion: https://huggingface.co/datasets/YeyingLab/UnboundRun-data
- Modelo base: https://huggingface.co/Wan-AI/Wan2.2-TI2V-5B
- VAE oficial de Wan (Wan2.2_VAE.pth): https://huggingface.co/Wan-AI/Wan2.2-TI2V-5B/blob/921dbaf3f1674a56f47e83fb80a34bac8a8f203e/Wan2.2_VAE.pth

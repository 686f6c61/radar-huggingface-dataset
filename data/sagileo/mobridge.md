# sagileo/MoBridge

## Resumen

MoBridge es un modelo de generacion de video orientado a la modelizacion del mundo (world modeling) para robotica, desarrollado por Henglei Lv, Bailin Deng, Xiaoqiang Liu, Yan Zhou, Pengfei Wan y Lin Gao, y publicado por el usuario sagileo en Hugging Face. Su objetivo es aprender acciones latentes transferibles entre distintas morfologias roboticas (cross-embodiment), de modo que un mismo modelo pueda predecir la evolucion visual de una escena de manipulacion a partir de una instruccion de movimiento, independientemente del robot concreto que la ejecute.

El modelo genera clips egocentricos de 61 fotogramas a resolucion 832x480, combinando transferencia de movimiento de manipulacion y de camara. Se apoya en backbones preentrenados externos: Wan2.1-I2V-14B-480P, Wan2.2-TI2V-5B con su VAE, DINOv2 en variante de video y V-JEPA 2.1 ViT-G (384). Los pesos propios se distribuyen en un unico fichero `mobridge.pt` (formato `mobridge_weights_v1`) dentro de un repositorio de 77,2 GB.

Es relevante porque propone un enfoque de world model compartido entre robots heterogeneos, una linea de investigacion activa para reducir el coste de entrenar politicas por cada plataforma y para habilitar planificacion basada en simulacion visual.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de generacion de video condicionado por acciones latentes; usa backbones Wan2.1-I2V-14B-480P, Wan2.2-TI2V-5B, DINOv2 video y V-JEPA 2.1 ViT-G) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (horizonte de generacion: 61 fotogramas) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (los backbones externos mantienen sus licencias originales) |
| Formato de pesos | `mobridge.pt` (formato propietario `mobridge_weights_v1`), no safetensors ni GGUF |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna del difusor ni del modulo de acciones latentes. Por los activos requeridos se infiere que MoBridge es un pipeline de generacion de video condicionado por imagen y accion, que combina un modelo de video-imagen-a-video (Wan2.1-I2V-14B-480P), un modelo texto-imagen-a-video (Wan2.2-TI2V-5B con Wan2.2_VAE.pth) y codificadores de representacion visual (DINOv2 en version de video y V-JEPA 2.1 ViT-G a 384). La innovacion declarada en el titulo es el aprendizaje de acciones latentes transferibles entre encarnaciones (cross-embodiment), es decir, una representacion de movimiento comun a distintos robots.

No se proporcionan datos sobre el numero de tokens de entrenamiento, la composicion del dataset, si se empleo RLHF, DPO u otro ajuste por preferencias, ni detalles sobre tecnicas de decodificacion especulativa o atencion lineal. Tampoco se especifica el procedimiento de entrenamiento del modulo de acciones latentes ni el numero de encarnaciones roboticas incluidas.

## Capacidades

- Generacion de video egocentrico de 61 fotogramas a 832x480 a partir de una imagen inicial y una instruccion de movimiento.
- Transferencia de movimiento de manipulacion (motion transfer) entre distintas morfologias roboticas.
- Transferencia de movimiento de camara.
- Modelizacion del mundo (world modeling) para prediccion de la evolucion visual de una escena.
- Aplicaciones de robotica: planificacion y evaluacion de acciones en espacio visual.
- No se documentan capacidades de generacion de texto, razonamiento simbolico, codigo, matematicas, vision general, tool calling, agentes, modo de pensamiento ni audio.
- Soporte multilingue: no disponible (el modelo no es linguistico; las instrucciones de movimiento se expresan como acciones latentes o condiciones de movimiento, no como texto libre segun la informacion disponible).

## Casos de uso

- Simulacion visual de politicas roboticas: dado un fotograma inicial y una trayectoria de accion, MoBridge predice los 61 fotogramas siguientes para evaluar el resultado de una politica antes de ejecutarla en hardware real, reduciendo el desgaste y el riesgo en robots fisicos.
- Transferencia entre encarnaciones: entrenar una politica en un brazo robotico y validar su comportamiento previsto en otra morfologia distinta generando el video correspondiente con el mismo modelo, gracias a las acciones latentes compartidas.
- Aumento de datos para robotica: generar clips egocentricos sinteticos de manipulacion a 832x480 para ampliar datasets de entrenamiento de politicas de imitacion.
- Planificacion basada en modelos: usar el world model como simulador interno en bucles de planificacion por muestreo, comparando visualmente varias secuencias de accion candidatas.
- Transferencia de movimiento de camara: reproducir movimientos de camara egocentricos de un video de referencia en una escena nueva, util para generar datos de navegacion o de inspeccion.
- Investigacion en representaciones latentes de accion: servir como base para estudiar si las acciones latentes aprendidas generalizan entre robots, tareas y entornos.
- Evaluacion de modelos de video para robotica: usar los clips generados como referencia cualitativa en benchmarks de consistencia fisica y de preservacion de la escena.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. El repositorio ocupa 77,2 GB e incluye pesos de modelos de 14B y 5B parametros (Wan2.1-I2V-14B-480P y Wan2.2-TI2V-5B), ademas de V-JEPA 2.1 ViT-G; en precision completa esto exige varias decenas de GB de VRAM. No se documentan cifras oficiales.
- GPU recomendadas: no disponible en la model card. Por el tamano de los backbones, el escenario tipico seria A100 80 GB, H100 80 GB o configuraciones multi-GPU; no se confirma.
- GPU de consumo: no disponible. Con los backbones indicados, una RTX 4090 de 24 GB no permitiria cargar el pipeline completo en precision nativa segun la informacion disponible.
- Opciones de despliegue: el autor solo documenta ejecucion mediante el repositorio oficial con `scripts/demo.sh` y las variables `MOBRIDGE_WEIGHTS` y `MOBRIDGE_EXTERNAL`. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a un modelo de video de este tipo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones comparables en la informacion proporcionada para establecer una comparativa cuantitativa con alternativas de world modeling para robotica o de generacion de video condicionada por accion.

| Modelo | Parametros | Contexto / horizonte | Licencia | Disponibilidad |
|---|---|---|---|---|
| MoBridge | no disponible (backbones de 14B y 5B) | 61 fotogramas a 832x480 | Apache 2.0 (backbones con licencias propias) | Pesos en Hugging Face, codigo en GitHub |
| Alternativas | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- No se documentan sesgos conocidos del modelo; al ser un generador de video entrenado con datos de robotica, puede heredar sesgos de los datasets de manipulacion empleados (escenas, objetos y morfologias sobrerrepresentadas).
- Riesgo de alucinacion visual: como modelo generativo de video, puede producir transiciones fisicamente inconsistentes o artefactos en objetos y contactos; no se aportan metricas de fidelidad.
- Horizonte limitado a 61 fotogramas y resolucion fija de 832x480; no se documenta soporte para clips mas largos ni para otras resoluciones.
- Dependencia fuerte de activos externos (Wan2.1-I2V-14B-480P, Wan2.2-TI2V-5B, Wan2.2_VAE.pth, dino_video, vjepa2_1_vitG_384.pt) cuyas licencias pueden restringir el uso comercial aunque MoBridge sea Apache 2.0; el propio autor lo advierte.
- Formato de pesos propietario (`mobridge_weights_v1` en `mobridge.pt`), no compatible directamente con safetensors, GGUF ni con herramientas estandar de inferencia.
- No hay informacion sobre idiomas, tool calling, agentes ni capacidades linguisticas; no debe asumirse ningun uso fuera de generacion de video condicionada por movimiento.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no existe validacion comunitaria publica del funcionamiento de los pesos.
- No se publican benchmarks, latencias ni requisitos de hardware verificados, lo que dificulta estimar su viabilidad en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/sagileo/MoBridge
- Pagina del proyecto: https://sagileo.github.io/MoBridge/
- Paper (PDF): https://sagileo.github.io/MoBridge/assets/paper/MoBridge.pdf
- arXiv: https://arxiv.org/abs/2612.13011
- Repositorio GitHub: https://github.com/sagileo/MoBridge
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0

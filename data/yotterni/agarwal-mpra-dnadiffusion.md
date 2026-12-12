# yotterni/agarwal-mpra-dnadiffusion

## Resumen

DNA-Diffusion on Agarwal MPRA es un conjunto de pesos del generador DNA-Diffusion, un modelo generativo de secuencias de ADN entrenado para el benchmark Agarwal Joint en el contexto del trabajo *Controllable nucleic acid sequence design via inpainting and activity profile conditioning*. Lo publica el usuario yotterni en Hugging Face y deriva del proyecto de investigación synbioml/dna-inpaint. No es un modelo de lenguaje: es un generador de secuencias biologicas condicionado por perfil de actividad (MPRA, Massive Parallel Reporter Assay) que se evaluo tanto en generacion de novo como en tareas de inpainting de secuencias.

El checkpoint contiene 40.220.781 parametros en FP32 (153 tensores del state dictionary, incluidos buffers persistentes) y ocupa 0,2 GB en el repositorio. Se guardo en el paso 57.500 de entrenamiento y utiliza el framework propio GenerativeLegNet, no la libreria Transformers. El modelo trabaja con tres canales celulares (HepG2, WTC11 y K562) y su interes principal es la reproducibilidad de un resultado de investigacion en diseno de acidos nucleicos controlable, no el uso como modelo de proposito general.

La relevancia es acotada pero concreta: ofrece pesos verificados byte a byte contra el checkpoint original, con metadatos de canales auditados contra las tablas de replicados de la libreria conjunta de ENCODE, lo que facilita replicar el benchmark. La contrapartida es que el repositorio no incluye el codigo del framework necesario para ejecutar el modelo ni un adaptador AutoModel.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GenerativeLegNet (framework propio de DNA-Diffusion; generador para secuencias de ADN) |
| Parametros totales | 40.220.781 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en FP32) |
| Idiomas soportados | no aplica (modelo de secuencias de ADN, no de lenguaje natural) |
| Licencia | no disponible |
| Formato de pesos | safetensors (153 tensores FP32) + config.json + SHA256SUMS |

## Arquitectura y entrenamiento

El modelo se basa en GenerativeLegNet, el framework desarrollado en el proyecto DNA-Diffusion, orientado a la generacion de secuencias de ADN con condicionamiento por perfil de actividad medido experimentalmente (MPRA). La model card no detalla la topologia interna (numero de capas, dimensiones de atencion, mecanismo de difusion concreto), por lo que esos datos no estan disponibles. El checkpoint publicado corresponde al paso 57.500 de entrenamiento y se evaluo en dos regimenes: generacion de novo y diseno por inpainting, es decir, completar regiones enmascaradas de una secuencia respetando el contexto y el perfil de actividad objetivo.

Un aspecto tecnico destacable es el tratamiento de las etiquetas celulares. El orden biologico real de los canales almacenados es HepG2, WTC11, K562, mientras que la implementacion original usaba nombres heredados que no coincidian con ese orden. La configuracion conserva las claves internas para mantener la compatibilidad de carga, y el mapeo corregido (indice 0 = HepG2, indice 1 = WTC11, indice 2 = K562) queda registrado en config.json. Este mapeo debe aplicarse una sola vez en el limite del modelo, ya que los pesos y las estadisticas de normalizacion mantienen su orden original. No se especifican en la informacion disponible el volumen de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO, algo esperable dado que no es un modelo de lenguaje.

## Capacidades

- Generacion de secuencias de ADN condicionada por perfil de actividad MPRA en tres lineas celulares (HepG2, WTC11, K562).
- Generacion de novo de secuencias de acido nucleico.
- Inpainting de secuencias: completar regiones enmascaradas manteniendo coherencia con el contexto y el perfil de actividad objetivo.
- Condicionamiento por etiqueta celular, con mapeo de canales documentado y auditable.
- Carga de pesos mediante safetensors y PyTorch, con verificacion de integridad por SHA256.
- No dispone de soporte de tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingues, al no ser un modelo de lenguaje.
- No se documentan modos especiales como thinking mode, vision o audio.

## Casos de uso

- Replicacion del benchmark Agarwal Joint: cargar los pesos y reproducir las evaluaciones de generacion de novo e inpainting reportadas en el trabajo original, usando el mapeo de canales corregido.
- Diseno de librerias MPRA: generar candidatos de secuencia con perfiles de actividad objetivo para experimentos de reporter assay en HepG2, WTC11 o K562, reduciendo el espacio de busqueda antes de la validacion experimental.
- Inpainting de elementos reguladores: completar regiones de una secuencia genomica manteniendo el contexto funcional, util para explorar variantes de enhancers o promotores.
- Auditoria de reproducibilidad: verificar la fidelidad de la conversion de pesos comparando la salida del backbone contra el checkpoint original en un lote sintetico en CPU, tal como documenta la model card.
- Investigacion en diseno generativo biologico: usar el generador como linea base frente a otros metodos de diseno condicionado por actividad en estudios comparativos.
- Docencia y formacion en biologia computacional: ilustrar tecnicas de difusion aplicadas a secuencias biologicas con un checkpoint pequeno (0,2 GB) y cargable en CPU para inspeccion de tensores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica que el modelo fue evaluado en generacion de novo e inpainting dentro del benchmark Agarwal Joint, pero no incluye cifras numericas de rendimiento, y advierte explicitamente que el benchmark evalua predicciones del modelo y no establece actividad ni especificidad experimental.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint en FP32 ocupa aproximadamente 0,16 GB (40,2 M de parametros), por lo que la inferencia cabe holgadamente en cualquier GPU consumer; el consumo real depende del framework GenerativeLegNet, no incluido en el repositorio.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM es suficiente para cargar los pesos; para lotes grandes o busqueda generativa intensiva se recomienda una RTX 3090, RTX 4090, A100 o H100, aunque no se dispone de cifras de rendimiento publicadas.
- Cabe en GPU consumer: si, practicamente en cualquier modelo moderno (GTX 1660, RTX 3060, RTX 4060 y superiores).
- Opciones de despliegue: carga directa con safetensors y PyTorch; requiere codigo compatible del framework GenerativeLegNet. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DNA-Diffusion on Agarwal MPRA (este) | 40,2 M | no disponible | Generacion e inpainting de ADN condicionado por MPRA | no disponible | Pesos en HF, sin codigo de ejecucion |
| DNA-Diffusion original (synbioml/dna-inpaint) | no disponible | no disponible | Generacion e inpainting de ADN | no disponible | Codigo publico en GitHub (revision 9cc3c8f) |
| Alternativas de diseno de secuencias condicionado por actividad | no disponible | no disponible | Diseno de acidos nucleicos | no disponible | no disponible |

No se dispone de datos suficientes para establecer una comparativa cuantitativa con otros generadores de secuencias de ADN.

## Limitaciones y advertencias

- El repositorio no incluye el codigo del framework GenerativeLegNet ni un adaptador AutoModel de Transformers; sin codigo compatible no es posible ejecutar el modelo, solo cargar los tensores.
- El codigo publico del proyecto en la revision 9cc3c8f tiene una disposicion de modulos distinta a la implementacion evaluada, lo que puede requerir adaptaciones.
- El orden de canales almacenado no coincide con los nombres heredados de la implementacion original; aplicar el mapeo incorrectamente invalida cualquier resultado biologico.
- El benchmark evalua predicciones del modelo y no establece actividad ni especificidad experimental: los resultados requieren validacion wet-lab.
- Licencia no especificada, lo que impide confirmar si el uso comercial esta permitido.
- Riesgo de sesgo derivado de los datos de entrenamiento (lineas celulares y librerias ENCODE concretas), no cuantificado en la informacion disponible.
- No es un modelo de lenguaje: no admite prompts en lenguaje natural, tool calling ni razonamiento conversacional.
- El checkpoint corresponde a un unico paso de entrenamiento (57.500); no se documentan variantes ni curvas de convergencia.

## Enlaces

- Hugging Face: https://huggingface.co/yotterni/agarwal-mpra-dnadiffusion
- Repositorio del proyecto: https://github.com/synbioml/dna-inpaint
- Paper de referencia citado en la model card: *Controllable nucleic acid sequence design via inpainting and activity profile conditioning* (sin enlace directo en la informacion disponible)

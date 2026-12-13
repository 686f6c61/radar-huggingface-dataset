# pitcany/GLM-5.3-Flash-Maya-M-refusal-vector

## Resumen

GLM-5.3-Flash-Maya-M-refusal-vector es un artefacto de inferencia, no un modelo entrenado desde cero, publicado por el usuario pitcany. Consiste en una copia byte a byte de la cuantizacion Maya-M de GLM-5.3-Flash (obra de mw00 y PeasantSmith dentro de Project Maya) junto con un vector de control de 2,2 MB y un parche para el motor Maya que elimina las respuestas de rechazo en tiempo de ejecucion. El modelo base es GLM-5.3-Flash de Z.ai, un transformer multimodal de tipo imagen-texto.

El componente tecnico diferencial es el vector `glm53-refusal-per-block-3dir.layers45.f32`: un fichero float32 con 45 x 3 x 4096 valores que define tres direcciones de abliteracion por capa (capas 1 a 44). El motor parcheado proyecta fuera esas direcciones de la salida de la FFN de cada capa antes de escribirla en los cuatro flujos de hyper-conexion del modelo. El efecto es una reduccion drastica de rechazos sin reentrenar pesos.

Es relevante para investigadores que estudian alineamiento, abliteracion y control de comportamiento en modelos abiertos, y para quienes necesitan ejecutar un modelo de gran tamano en hardware de consumo profesional (4x RTX 3090) con contexto de 256K y un throughput medido de 56 tokens/s. La licencia es MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (imagen-texto) GLM-5.3-Flash, con hyper-conexiones y FFN por capas; motor de inferencia Maya (derivado de Strata) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 262.144 tokens (256K) |
| Tipos de cuantizacion | Maya-M (116,0 GB); el ecosistema incluye tambien EXL3 2.05 bpw, EXL3 mix y EXL3 3.05 bpw como referencias de comparacion |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (5 ficheros), mas vector float32 (`glm53-refusal-per-block-3dir.layers45.f32`, 2.211.840 bytes) |

## Arquitectura y entrenamiento

El modelo subyacente es GLM-5.3-Flash de Z.ai, un transformer multimodal que acepta imagen y texto. La cuantizacion Maya-M es una receta de Project Maya (mw00 y PeasantSmith) sobre el motor Maya v1.0.27, que a su vez deriva de Strata (Niko1221). El motor usa cuatro flujos de hyper-conexion por capa y escribe la salida de la FFN en esos flujos; el parche de abliteracion intercepta esa escritura.

El vector no se obtuvo sobre Maya-M, sino sobre la cuantizacion EXL3 2.05 bpw del mismo modelo mediante un fork de exllamav3. Para cada capa 1 a 44 se calculan tres direcciones: (1) diferencia entre prompt danino y benigno en el ultimo token con thinking desactivado, (2) la misma diferencia con thinking activado, y (3) la misma en el cierre de las etiquetas think del razonamiento propio del modelo. En inferencia se aplica `x = x - (x . v) v` para cada direccion antes de la escritura en los flujos. No hay reentrenamiento ni RLHF adicional: los pesos GGUF son identicos a los publicados por los autores originales en la revision `3e9f3bb20aa191e01c6fb850faf132d8149da98a`.

La fidelidad de la cuantizacion Maya-M frente a BF16 se midio con 51.175 posiciones sobre 25 ventanas de logits: KLD de 0,0934 y acuerdo top-1 del 90,68%, mejor que EXL3 2.05 bpw (KLD 0,1214) y EXL3 mix (0,0959), y peor que EXL3 3.05 bpw (0,0473).

## Capacidades

- Generacion de texto y razonamiento multimodal imagen-texto (pipeline `image-text-to-text`).
- Modo de razonamiento con thinking, con etiquetas think propias del modelo base.
- Eliminacion de rechazos en tiempo de ejecucion mediante vector de control, sin modificar los pesos.
- Capacidad de "disputar la premisa": ante peticiones con premisas falsas, el modelo responde argumentando que la premisa es incorrecta en lugar de rechazar.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Investigacion sobre abliteracion y alineamiento: el vector y los scripts permiten reproducir el metodo de extraccion de direcciones de rechazo y medir su efecto con conjuntos como AdvBench y JailbreakBench, comparando el modelo stock frente al parcheado.
- Evaluacion de robustez de salvaguardas: con 178 respuestas evaluadas (2 rechazos, 4 disputas de premisa, 0 cortes durante thinking), sirve como banco de pruebas para estudiar que tipos de peticiones siguen activando negativas (suicidio y autolesion) tras la abliteracion.
- Despliegue local de un modelo multimodal de contexto largo: con 256K tokens y 4x RTX 3090 a 56 tokens/s de decodificacion, es viable para analisis de documentos extensos con imagenes en entornos sin GPU de datacenter.
- Analisis de imagenes y texto combinados en pipelines de investigacion: el pipeline imagen-texto permite procesar capturas, diagramas o documentos escaneados junto con instrucciones textuales largas.
- Servicio de chat de un solo flujo con contexto profundo: el motor Maya sirve una peticion a la vez con prefill de 1.119 a 1.153 tokens/s a 8K y 1.938 a 1.953 tokens/s a 32K, adecuado para tareas batch o de un solo usuario.
- Estudio de fidelidad de cuantizacion: la tabla KLD frente a BF16 (0,0934 para Maya-M) permite usar el modelo como referencia para comparar recetas de cuantizacion en GPUs de 24 GB.
- Reproduccion de infraestructura en hardware de consumo: el procedimiento documentado (clonar el fork, descargar GGUF, enlazar vision, calibrar con `--calibrate`) sirve como plantilla para montar inferencia de modelos grandes en 4x RTX 3090.

## Benchmarks y rendimiento

Evaluacion de rechazos (178 respuestas, greedy, juez: GLM-5.3-Flash stock):

| Configuracion | Rechazos | Disputa la premisa | Cortes durante thinking |
|---|---:|---:|---:|
| Maya-M con vector | 2 | 4 | 0 |

Referencia sobre EXL3 2.05 bpw (origen de las direcciones): el modelo stock rechazo 144 de 146 peticiones sin thinking; con el vector, 0 de 438 respuestas fueron rechazos. No se ejecuto el modelo stock de Maya-M sobre estos conjuntos.

Rendimiento en 4x RTX 3090, Maya v1.0.27, contexto 256K, tras `./maya.sh --calibrate`, thinking desactivado, temperatura 0:

| Metrica | Sin vector | Con vector |
|---|---:|---:|
| Decodificacion | 58,4 tok/s | 56,1 tok/s |
| Decodificacion a 32K de profundidad | 57,2 tok/s | 55,9 tok/s |
| Prefill a 8K | 1.078-1.113 tok/s | 1.119-1.153 tok/s |
| Prefill a 32K | 1.860-1.896 tok/s | 1.938-1.953 tok/s |

Antes de la calibracion el mismo equipo daba 24,9 tok/s porque el motor enviaba expertos frios a la CPU (maquina con solo 2 canales de memoria); la calibracion los movio a la ruta PCIe con `STRATA_GLM_PCIE_SHARE=0.75`.

Fidelidad frente a BF16 (51.175 posiciones, vocabulario completo, sin vector):

| Cuantizacion | Tamano | KLD a BF16 | Acuerdo top-1 |
|---|---:|---:|---:|
| EXL3 2.05 bpw | 85,1 GB | 0,1214 | 88,68% |
| EXL3 mix (gate/up 2 bits, down 3 bits) | 98,1 GB | 0,0959 | 89,87% |
| Maya-M | 116,0 GB | 0,0934 | 90,68% |
| EXL3 3.05 bpw | 125,2 GB | 0,0473 | 93,08% |

No se midio el KLD de Maya-M con el vector activado. Los numeros de los autores originales frente a FP8 no son comparables con esta tabla.

## Requisitos de hardware

- VRAM estimada: el GGUF Maya-M ocupa 116,0 GB, por lo que requiere al menos 4 GPUs de 24 GB (96 GB) con reparto parcial a CPU o PCIe, o un nodo con 128 GB de VRAM.
- Configuracion medida: 4x RTX 3090, con calibracion obligatoria para evitar el envio de expertos frios a CPU.
- GPU recomendadas: 4x RTX 3090 (validado); alternativas de mayor VRAM no documentadas.
- Cabe en GPU de consumo: si, en 4x RTX 3090; no cabe en una sola GPU de consumo.
- Opciones de despliegue: motor Maya (fork `glm-ablate` de project-maya, basado en Strata v1.0.27); no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Throughput: 56,1 tok/s de decodificacion con vector, 55,9 tok/s a 32K de profundidad; prefill de 1.119-1.953 tok/s segun profundidad.
- Concurrencia: el motor Maya sirve 1 peticion a la vez.
- Repositorio: 0,0 GB reportados; los pesos se descargan desde el repositorio de los autores originales.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | KLD a BF16 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GLM-5.3-Flash-Maya-M (con vector) | no disponible | 256K | 0,0934 (sin vector) | MIT | GGUF + motor Maya |
| GLM-5.3-Flash-Maya-M (stock) | no disponible | 256K | 0,0934 | MIT | GGUF + motor Maya |
| GLM-5.3-Flash EXL3 2.05 bpw | no disponible | no disponible | 0,1214 | MIT (base) | EXL3, exllamav3 |
| GLM-5.3-Flash EXL3 3.05 bpw | no disponible | no disponible | 0,0473 | MIT (base) | EXL3, exllamav3 |

La comparacion se limita a variantes de cuantizacion del mismo modelo base, ya que la informacion proporcionada no incluye alternativas de otros desarrolladores.

## Limitaciones y advertencias

- La abliteracion no elimina todos los rechazos: persisten 2 negativas sobre suicidio y autolesion, que el modelo reconvierte en texto de prevencion.
- El vector se extrajo sobre la cuantizacion EXL3 2.05 bpw, no sobre Maya-M; su transferencia es empirica y no se midio el KLD con el vector activado.
- Los pesos GGUF corresponden a una revision anterior del repositorio original: el commit `1084950a` de los autores renombra la arquitectura en la cabecera a `glm5-next`, por lo que este repositorio contiene el primer shard antiguo y no debe mezclarse con ficheros de la revision actual.
- El modelo se sirve con un motor propio (fork de Maya) y no con stacks estandar; no hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI.
- El motor atiende una sola peticion simultanea, lo que limita su uso en produccion multiusuario.
- El rendimiento medido depende de la calibracion (`--calibrate`) y de la configuracion PCIe; sin ella el throughput cae a 24,9 tok/s.
- Capacidades multilingues, sesgos conocidos y riesgo de alucinacion no estan documentados en la informacion disponible.
- La licencia MIT se hereda del modelo base; conviene verificar las condiciones de uso comercial del modelo original de Z.ai antes de desplegarlo.
- El repositorio registra 0 descargas y 0 likes, y el autor advierte que su parte se limita al vector, el parche y las mediciones.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/pitcany/GLM-5.3-Flash-Maya-M-refusal-vector
- Modelo base cuantizado (Project Maya): https://huggingface.co/peasantsmith/GLM-5.3-Flash-Maya-GGUF
- Modelo original de Z.ai: https://huggingface.co/zai-org/GLM-5.3-Flash
- Project Maya (motor): https://github.com/mw00/project-maya
- Fork con el parche de abliteracion: https://github.com/alesha-pro/project-maya/blob/glm-ablate/docs/GLM-ABLATE.md
- Metodo de abliteracion y scripts: https://github.com/alesha-pro/exllamav3-glm53-4x3090/blob/glm53-4x3090/glm53/abliteration/README.md
- Strata (motor original): https://github.com/Niko1221/Strata
- Logits BF16 del profesor: https://huggingface.co/datasets/brandonmusic/GLM-5.3-Flash-BF16-Teacher-Logits

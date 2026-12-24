# WaefreBeorn/Pack-of-Pups-PTQ1_S-Basalt

## Resumen

Pack-of-Pups-PTQ1_S-Basalt es un repack cuantizado en formato ternario PTQ1_S del modelo LoyalAI/Pack-of-Pups, construido a su vez sobre Qwen/Qwen4-35B-A3B. Lo publica WaefreBeorn como un unico fichero autocontenido (`Pack-of-Pups-PTQ1_S.basalt`) destinado al motor de inferencia Basalt, un runtime experimental del autor jesdga95. El paquete mantiene los expertos enrutados en codigos ternarios PTQ1_S con codigos de paso de 2 bits y reincorpora la torre de vision (`vision/mmproj`, proyector qwen3vl_merger de 902.821.632 bytes) para servir imagenes con la opcion `--vision dynamic`.

El interes practico es doble: por un lado, permite ejecutar un modelo MoE de unos 35.000 millones de parametros totales con una huella de memoria muy reducida gracias a la cuantizacion ternaria; por otro, recupera capacidad multimodal en un artefacto que la habia perdido en el repack intermedio. Segun las mediciones del autor en una RTX 5050 de 8 GB, alcanza 17,6 tok/s en configuracion limpia con el pool de expertos en CPU y 7,2 tok/s con la ruta legacy `--diag-fixed-experts`.

Se trata de un artefacto muy reciente (publicado el 24 de diciembre de 2026) con 0 descargas y 0 likes, orientado a usuarios del motor Basalt mas que a produccion generalista, y con documentacion tecnica limitada a la propia model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (base Qwen/Qwen4-35B-A3B); expertos enrutados en ternario PTQ1_S, vision tower tipo qwen3vl_merger |
| Parametros totales | ~35B (heredados de Qwen4-35B-A3B, no confirmado en la model card) |
| Parametros activos | ~3B (heredados de Qwen4-35B-A3B, no confirmado en la model card) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | PTQ1_S ternario (codigos ternarios + codigos de paso de 2 bits) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | `.basalt` (fichero unico); derivado de repack GGUF bit-exact |

## Arquitectura y entrenamiento

La arquitectura de partida es un transformer MoE de la familia Qwen4-35B-A3B, sobre el que LoyalAI/Pack-of-Pups aplica un ajuste posterior. El artefacto de WaefreBeorn no reentrena el modelo: es una cuantizacion post-entrenamiento (PTQ) a ternario PTQ1_S, generada a partir del repack GGUF bit-exact de DogukanUrker (`DogukanUrker/Pack-of-Pups-PTQ1_S-GGUF`). Los expertos enrutados se almacenan como codigos ternarios acompanados de codigos de paso de 2 bits, lo que reduce drasticamente el peso respecto al checkpoint en precision completa.

La modificacion propia de esta publicacion es la reincorporacion de la vision: se extrae `vision/mmproj` del checkpoint original a partir de `model.visual.*` y se enlaza con el proyector qwen3vl_merger (902.821.632 bytes), de modo que el pack puede procesar imagenes si el runtime se lanza con `--vision dynamic`. No hay informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO. El autor reporta una correccion (hotfix) en el cableado de PTQ1_S que cambio el rendimiento medido de 7,2 a 17,6 tok/s en la ruta por defecto.

## Capacidades

- Generacion de texto autoregresiva con los expertos enrutados en PTQ1_S.
- Razonamiento y generacion de codigo, en la medida en que lo aporte el modelo base Qwen4-35B-A3B.
- Procesamiento de imagenes gracias a la torre de vision reincorporada (`--vision dynamic`).
- Soporte multimodal texto+imagen en el motor Basalt.
- Tool calling y function calling: no documentado en esta model card (depende del modelo base).
- Uso como agente o razonamiento multi-paso: no documentado en esta model card.
- Capacidades multilingues: no documentadas; los idiomas del modelo no estan declarados.
- Modo de pensamiento (etiquetas think): no documentado.

## Casos de uso

- Inferencia local en portatil o PC con GPU de 8 GB: el pack esta pensado para cargar en una RTX 5050 de 8 GB y, con el pool de expertos en CPU, el autor reporta 17,6 tok/s, lo que permite chat y generacion de texto sin GPU de gran formato.
- Extraccion de informacion de documentos escaneados: al reincorporar el vision tower se pueden pasar imagenes directamente al modelo y pedir resumenes, transcripcion o extraccion de campos en una unica peticion.
- Prototipado de asistentes multimodales sin servidor: al ser un unico fichero `.basalt` y poder ejecutarse con expertos en CPU, es adecuado para demos y pruebas en entornos sin infraestructura de nube.
- Investigacion sobre cuantizacion ternaria: el paquete sirve para reproducir y comparar la calidad de PTQ1_S frente a otros formatos de cuantizacion (GGUF, int4, etc.) usando el codigo de referencia del autor.
- Evaluacion de motores de inferencia: permite medir latencia y throughput del motor Basalt con el flag `--diag-fixed-experts` frente al pool de expertos en CPU, util para quien desarrolla o audita runtimes.
- Aplicaciones de bajo consumo energetico: la reduccion de peso a ternario abre la puerta a despliegues en equipos con memoria limitada, como mini-PC o placas con GPU integrada, siempre que el runtime Basalt este disponible.
- Pruebas de regresion de capacidad visual: al comparar el modelo con y sin vision reincorporada se puede medir el impacto del proyector en tareas de descripcion de imagenes, con temperatura 0 y semilla fija para reproducibilidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El unico dato cuantitativo es la medicion de inferencia del autor en una RTX 5050 de 8 GB:

| Metrica | Valor |
|---|---|
| Throughput (pool de expertos en CPU, default) | 17,6 tok/s |
| Throughput (ruta legacy `--diag-fixed-experts`) | 7,2 tok/s |
| Prompt de prueba | `MEL WALK ON MOON / ASTRONAUTS LAND ON PAINT / COLLECT ROCKS, PLANT FLAG` |
| Ajustes | temperatura fija a 0, semilla 42, motor HOTFIX |

## Requisitos de hardware

- VRAM estimada: cabe en una GPU de 8 GB (RTX 5050) segun la medicion del autor, con parte de los expertos descargados al pool de CPU.
- GPU recomendadas: RTX 5050 de 8 GB como caso de referencia; no hay datos para A100, H100, RTX 4090 u otras.
- Tambien cabe en consumer GPU: si, la RTX 5050 es una GPU de gama de entrada con 8 GB.
- Opciones de despliegue: motor Basalt (unica opcion documentada), usando el flag `--vision dynamic` para imagenes y `--diag-fixed-experts` para la ruta legacy. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 17,6 tok/s con expertos en CPU y 7,2 tok/s con la ruta legacy, en la RTX 5050 a temperatura 0 (medido el 24 de diciembre de 2026).
- Almacenamiento: el fichero unico incluye la vision tower; el proyector mide 902.821.632 bytes, y el pack completo pesa mas que la version sin vision.

## Comparativa con modelos similares

| Modelo | Parametros | Formato | Vision | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| WaefreBeorn/Pack-of-Pups-PTQ1_S-Basalt | ~35B totales / ~3B activos (Qwen4-35B-A3B) | `.basalt` (PTQ1_S ternario) | Si (reenincorporada) | Apache-2.0 | Hugging Face, requiere motor Basalt |
| DogukanUrker/Pack-of-Pups-PTQ1_S-GGUF | ~35B totales / ~3B activos | GGUF (PTQ1_S) | No documentado | Apache-2.0 | Hugging Face |
| LoyalAI/Pack-of-Pups | ~35B totales / ~3B activos | Pesos del base | Si | Apache-2.0 | Hugging Face |
| Qwen/Qwen4-35B-A3B | ~35B totales / ~3B activos | Pesos originales | Segun variante | Apache-2.0 (base) | Hugging Face |

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; la model card no documenta evaluaciones de sesgo. Al derivar de Qwen4-35B-A3B, su comportamiento etico y sesgos heredados no estan auditados aqui.
- Riesgo de alucinacion: no evaluado; la cuantizacion ternaria PTQ1_S puede degradar la calidad frente al modelo en precision completa, aunque no hay datos al respecto.
- Limitacion de contexto: no se declara la longitud de contexto; el repack no documenta cambios en el contexto original.
- Idiomas: no declarados; el comportamiento en castellano no esta verificado.
- Licencia: Apache-2.0 permite uso comercial, pero el autor pide atribucion a Loyal and Qwen; conviene revisar la licencia de la base Qwen y de Pack-of-Pups antes de produccion.
- Dependencia de un runtime muy especifico: solo funciona con el motor Basalt, un proyecto experimental con one commit recent (HOTFIX engine); no hay ruta documentada a vLLM o llama.cpp.
- Reproducibilidad: las medidas de throughput corresponden a una unica GPU y a un flag de diagnostico; el propio autor reporta una mejora casi 2,5x tras un hotfix, lo que indica un codigo en evolucion rapida.
- Vision con `--vision dynamic`: requiere lanzar el motor con ese flag; sin el, el modelo actua como solo texto. El proyector anaden ~903 MB al pack.
- Soporte limitado de comunidad: 0 descargas y 0 likes; el unico aval tecnico es la model card del autor.
- No se documentan modos de razonamiento, tool calling ni capacidades de agente; no conviene asumirlos en produccion sin prueba previa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/WaefreBeorn/Pack-of-Pups-PTQ1_S-Basalt
- Repack GGUF de referencia: https://huggingface.co/DogukanUrker/Pack-of-Pups-PTQ1_S-GGUF
- Modelo base: https://huggingface.co/LoyalAI/Pack-of-Pups
- Motor Basalt: https://github.com/jesdga95/basalt

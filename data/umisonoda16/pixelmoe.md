# UmiSonoda16/PixelMoE

## Resumen

PixelMoE es un modelo de difusion en espacio de pixeles para generacion de imagenes condicionada por clase sobre ImageNet-1K, desarrollado por Ruixiao Dong y colaboradores (equipo vinculado a Kuaishou, segun el correo de contacto del paper). Su aportacion principal es trasladar el patron de mezcla de expertos (MoE) propio de los LLM a la difusion en espacio de pixeles: cada token de imagen activa 4 de 32 expertos enrutados, ademas de un experto compartido, con balanceo de carga basado en sesgo. Esto permite escalar la capacidad del modelo sin que el coste computacional por token crezca en la misma proporcion.

El modelo se publica en tres tamanos (Base, Large y Huge), todos con configuracion E32A4, y en dos resoluciones (256x256 y 512x512). Emplea una generacion en dos etapas mediante Pixel-Space Hierarchical Flow Matching: primero fija la estructura global a baja resolucion y despues refina el detalle a la resolucion objetivo. Alcanza FID de 1,47 a 256x256 y 1,53 a 512x512 en ImageNet-1K sin alineamiento de representaciones ni perdidas perceptuales.

Es relevante porque demuestra que el MoE estilo LLM es una via viable para escalar difusion directamente en pixeles, evitando el codificador latente de los modelos de difusion latente convencionales. El repositorio de Hugging Face (139,1 GB) aloja unicamente los checkpoints preentrenados en formato PyTorch (.pth); la implementacion, el entrenamiento y la evaluacion residen en el repositorio de GitHub del proyecto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Difusion en espacio de pixeles con Mixture-of-Experts estilo LLM (32 expertos enrutados, 4 activos por token, mas experto compartido), Pixel-Space Hierarchical Flow Matching en dos etapas |
| Parametros totales | no disponible |
| Parametros activos | 4 de 32 expertos enrutados por token (mas experto compartido); numero absoluto de parametros no disponible |
| Longitud de contexto | no aplicable (modelo de generacion de imagenes) |
| Tipos de cuantizacion | no disponible (se distribuyen pesos .pth en precision de entrenamiento) |
| Idiomas soportados | en (etiqueta de idioma del repositorio; el modelo no procesa texto libre, solo clases de ImageNet-1K) |
| Licencia | no disponible |
| Formato de pesos | PyTorch (.pth) |

Variantes publicadas:

| Variante | Resolucion | FID ImageNet-1K |
|---|---|---|
| PixelMoE-B-E32A4 | 256x256 | 1,88 |
| PixelMoE-B-E32A4 | 512x512 | 2,05 |
| PixelMoE-L-E32A4 | 256x256 | 1,54 |
| PixelMoE-L-E32A4 | 512x512 | 1,58 |
| PixelMoE-H-E32A4 | 256x256 | 1,47 |
| PixelMoE-H-E32A4 | 512x512 | 1,53 |

## Arquitectura y entrenamiento

PixelMoE es un modelo de difusion que opera directamente sobre pixeles, sin VAE ni espacio latente. La columna vertebral es un transformer con capas MoE: cada token de imagen se enruta a 4 de los 32 expertos disponibles, y todos los tokens pasan ademas por un experto compartido. El enrutamiento usa balanceo de carga basado en sesgo (bias-based load balancing), el mismo patron habitual en LLM como DeepSeek-MoE o Mixtral, lo que reparte la carga entre expertos sin colapsar el enrutador.

La generacion sigue un esquema de Pixel-Space Hierarchical Flow Matching en dos etapas: una primera fase establece la estructura global a baja resolucion y una segunda refina los detalles hasta 256x256 o 512x512. El entrenamiento se realiza sobre ImageNet-1K con condicionamiento por clase. Segun el autor, el modelo alcanza sus FID sin alineamiento de representaciones (representation alignment) ni perdidas perceptuales, lo que simplifica el pipeline de entrenamiento respecto a otros modelos de difusion en pixeles. No se detalla en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset mas alla de ImageNet-1K, ni si se aplico RLHF o DPO (no aplicable en generacion de imagenes condicionada por clase).

## Capacidades

- Generacion de imagenes condicionada por clase sobre las 1000 clases de ImageNet-1K.
- Generacion a dos resoluciones: 256x256 y 512x512.
- Generacion jerarquica en dos etapas: estructura global primero, refinamiento de detalle despues.
- Escalado por capacidad mediante MoE: 32 expertos enrutados con 4 activos por token.
- Inferencia en PyTorch con checkpoints .pth; requiere el codigo del repositorio de GitHub para muestreo.
- No soporta tool calling, function calling, agentes ni razonamiento multi-step (no es un modelo de lenguaje).
- No soporta vision de entrada ni audio; es exclusivamente generativo de imagen.
- Capacidades multilingues no aplicables: la condicion es una etiqueta de clase, no texto libre.

## Casos de uso

- Generacion de datasets sinteticos etiquetados: al ser condicional por clase sobre ImageNet-1K, permite generar lotes de imagenes por clase para aumentar datos de entrenamiento en tareas de clasificacion, con FID bajo (1,47 en H a 256x256) que reduce el sesgo de dominio.
- Investigacion en difusion en espacio de pixeles: sirve como referencia para estudiar si el MoE estilo LLM escala mejor que los transformers densos cuando se elimina el VAE; util para grupos que comparan difusion latente frente a difusion en pixeles.
- Aumento de datos para vision por computador: generar variaciones por clase para robustecer clasificadores o detectores en dominios con pocas muestras, usando la variante B (mas ligera) para iterar rapido.
- Evaluacion de arquitecturas MoE: el patron E32A4 con experto compartido y balanceo por sesgo es un banco de pruebas para medir como afecta el enrutamiento a la calidad de muestra en tareas generativas.
- Generacion de imagenes a 512x512 para prototipado visual: la variante H a 512x512 (FID 1,53) sirve para producir material visual de alta fidelidad en demos y publicaciones sin depender de servicios cerrados.
- Reproduccion de resultados academicos: los checkpoints publicados permiten replicar los FID del paper y servir de linea base en comparativas de generacion condicional por clase.
- Fine-tuning sobre dominios especificos: al ser pesos PyTorch, se pueden adaptar a otros datasets condicionales por clase (por ejemplo, datasets medicos o industriales) partiendo de los checkpoints B o L.

## Benchmarks y rendimiento

Resultados reportados por el autor en el paper (FID sobre ImageNet-1K, menor es mejor):

| Modelo | 256x256 FID | 512x512 FID |
|---|---|---|
| PixelMoE-B-E32A4 | 1,88 | 2,05 |
| PixelMoE-L-E32A4 | 1,54 | 1,58 |
| PixelMoE-H-E32A4 | 1,47 | 1,53 |

No se han publicado en la informacion disponible resultados de otros benchmarks (por ejemplo, Inception Score, Precision/Recall o comparativas numericas frente a modelos de difusion latente) mas alla de los FID anteriores.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. El repositorio completo ocupa 139,1 GB, lo que sugiere checkpoints de gran tamano; la variante H es la mas costosa.
- GPU recomendadas: no disponible de forma explicita. Por el tamano del repositorio y el uso de MoE con 32 expertos, es razonable esperar necesidad de GPU de datacenter (A100, H100) para las variantes L y H, pero el autor no lo confirma.
- Viabilidad en GPU de consumo: no confirmada. La variante B podria ser la unica candidata en GPUs de consumo con suficiente VRAM, pero no hay datos publicados.
- Opciones de despliegue: el autor solo documenta descarga via Hugging Face CLI y ejecucion con el codigo de GitHub en PyTorch. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a un modelo de difusion de este tipo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye comparativas numericas con otros modelos de difusion en espacio de pixeles ni con modelos de difusion latente de referencia, mas alla de los FID propios. Cualquier comparacion requeriria datos que no constan en la model card.

## Limitaciones y advertencias

- Modelo exclusivamente condicional por clase: no acepta prompts de texto libre, por lo que no sirve para generacion texto-a-imagen general.
- Entrenado solo sobre ImageNet-1K: el dominio visual queda limitado a las 1000 clases de ese dataset; el rendimiento fuera de ese dominio no esta caracterizado.
- Licencia no disponible: no se puede confirmar el uso comercial; hay que consultar el repositorio de GitHub o contactar con el autor antes de usarlo en produccion.
- Riesgo de sesgos de ImageNet: las clases y su distribucion reflejan los sesgos del dataset original (representacion desigual de categorias, sesgos culturales y de estilo).
- Riesgo de artefactos y alucinacion visual: como todo modelo generativo, puede producir imagenes plausibles pero incorrectas respecto a la clase solicitada; el FID bajo no garantiza fidelidad semantica en cada muestra.
- Sin cuantizaciones publicadas: solo se distribuyen pesos .pth, lo que dificulta el despliegue en hardware limitado.
- Documentacion incompleta en Hugging Face: la model card remite a GitHub para instalacion, entrenamiento y evaluacion; el repositorio de HF solo aloja checkpoints.
- Sin datos de latencia ni VRAM: la planificacion de infraestructura requiere medir en el propio hardware.

## Enlaces

- Hugging Face: https://huggingface.co/UmiSonoda16/PixelMoE
- Paper (arXiv): https://arxiv.org/abs/2610.18857
- Codigo (GitHub): https://github.com/drx-code/PixelMoE
- Checkpoint B 256x256: https://huggingface.co/UmiSonoda16/PixelMoE/resolve/main/pixelmoe_b_e32a4_256.pth
- Checkpoint B 512x512: https://huggingface.co/UmiSonoda16/PixelMoE/resolve/main/pixelmoe_b_e32a4_512.pth
- Checkpoint L 256x256: https://huggingface.co/UmiSonoda16/PixelMoE/resolve/main/pixelmoe_l_e32a4_256.pth
- Checkpoint L 512x512: https://huggingface.co/UmiSonoda16/PixelMoE/resolve/main/pixelmoe_l_e32a4_512.pth
- Checkpoint H 256x256: https://huggingface.co/UmiSonoda16/PixelMoE/resolve/main/pixelmoe_h_e32a4_256.pth
- Checkpoint H 512x512: https://huggingface.co/UmiSonoda16/PixelMoE/resolve/main/pixelmoe_h_e32a4_512.pth
- Guia de Hugging Face CLI: https://huggingface.co/docs/huggingface_hub/guides/cli
- Contacto del autor: dongruxiao@kuaishou.com

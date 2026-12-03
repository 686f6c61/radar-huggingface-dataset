# netprojects/Qwen3.5-9B-LayerFit-MLX-3bit

## Resumen

Qwen3.5-9B-LayerFit-MLX-3bit es una cuantizacion en 3 bits del modelo Qwen/Qwen3.5-9B de Alibaba Qwen, empaquetada para Apple Silicon mediante la libreria MLX y publicada por netprojects (Paris Michalas). El modelo base es multimodal (entrada de texto e imagen) con 9.409.813.744 parametros y una arquitectura qwen3_5 que combina atencion completa con bloques de atencion lineal, segun se deduce de la descripcion del proceso de cuantizacion del autor.

La particularidad de esta build es LayerFit, un metodo de cuantizacion de precision mixta que, en lugar de asignar el mismo numero de bits a todas las capas, mide la sensibilidad de cada componente (atencion, bloques de atencion lineal, MLP de cada capa, embeddings y cabeza de salida) y distribuye el presupuesto de bits donde mas impacto tiene. El resultado ocupa 4,8 GB en disco y, segun el autor, se acerca mas al modelo original en bf16 que una cuantizacion estandar de 3 bits del mismo tamano.

Es relevante ahora porque permite ejecutar un modelo de 9B con entrada de imagen en Macs con 8 GB de memoria unificada, manteniendo licencia Apache-2.0 y compatibilidad con mlx-vlm, mlx-lm y LM Studio, lo que facilita prototipado local de asistentes multimodales y de codigo sin GPU dedicada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | qwen3_5 (transformer con bloques de atencion lineal y atencion completa; multimodal texto-imagen) |
| Parametros totales | 9.409.813.744 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 3 bits con precision mixta por capa (LayerFit); receta en `layerfit-recipe.json` |
| Idiomas soportados | no disponible (el harness de evaluacion uso pasajes en varios idiomas, sin listado oficial) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (formato MLX), repo de 4,8 GB |

## Arquitectura y entrenamiento

El modelo base Qwen3.5-9B emplea una arquitectura transformer con atencion hibrida: capas de atencion completa combinadas con bloques de atencion lineal, segun la descripcion que hace el autor del proceso LayerFit (menciona explicitamente "attention, the linear-attention blocks and the MLP of every layer"). Es un modelo multimodal con pipeline image-text-to-text, es decir, acepta imagenes ademas de texto. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni las etapas de alineacion (RLHF/DPO) en la informacion proporcionada.

La innovacion de esta build concreta es LayerFit: un search por capa que mide la degradacion de cada bloque a baja precision y asigna mas bits a las partes sensibles dentro de un presupuesto fijo de tamano. Segun el autor, frente a una cuantizacion estandar de 3 bits del mismo tamano, LayerFit alcanza un 84,0% de acuerdo top-1 con bf16 (frente al 77,2%), reduce la divergencia KL a 0,1403 (un 52% menos) y obtiene 19/20 en GSM8K frente a 16/20. Estas mediciones se hicieron contra la conversion bf16 del propio autor en MLX, con pasajes reservados en varios idiomas y GSM8K con el modo de razonamiento desactivado, sobre un MacBook Pro M5 Max el 28 de noviembre de 2026. No se especifica el proceso de entrenamiento del modelo base.

## Capacidades

- Generacion de texto y razonamiento con modo de pensamiento activado por defecto (etiquetas think), configurable segun la model card original.
- Entrada de imagen: el pipeline es image-text-to-text y se invoca con `--image path/to/file.png` en mlx_vlm.generate.
- Generacion de codigo: el autor etiqueta la build como "coding" y evalua con GSM8K; el modelo base reporta LiveCodeBench v6 y OJBench.
- Razonamiento matematico: evaluado en GSM8K por el autor de la cuantizacion.
- Uso de herramientas y agentes: el modelo base reporta BFCL-V4 y TAU2-Bench, lo que indica soporte de function calling y tareas agénticas multi-paso.
- Capacidades multilingues: el harness de evaluacion uso pasajes en varios idiomas, aunque no hay listado oficial de idiomas.
- Despliegue como servidor compatible con la API de OpenAI mediante `mlx_vlm.server`.

## Casos de uso

- Asistente de codigo local en Mac: con 4,8 GB en disco y 8 GB de memoria recomendados, se puede ejecutar en un MacBook para autocompletado, explicacion de funciones y generacion de tests, usando el modo de pensamiento para tareas de depuracion compleja.
- Prototipado de aplicaciones multimodales: al aceptar imagenes, sirve para construir demos de descripcion de capturas, extraccion de datos de diagramas o analisis de interfaces sin salir del portatil.
- Servidor local compatible con OpenAI: `mlx_vlm.server` expone un endpoint que permite conectar clientes existentes (SDKs, LM Studio) y comparar respuestas frente a APIs en la nube.
- Evaluacion de tecnicas de cuantizacion: la receta `layerfit-recipe.json` y las metricas publicadas permiten reproducir el experimento y comparar LayerFit con cuantizaciones estandar de 3 bits en el mismo hardware.
- Automatizacion de tareas agénticas en local: el soporte del modelo base para BFCL-V4 y TAU2-Bench lo hace adecuado para pipelines con llamadas a herramientas en entornos de desarrollo con Apple Silicon.
- Educacion e investigacion sin GPU: investigadores sin acceso a A100/H100 pueden estudiar el comportamiento de un modelo de 9B multimodal con razonamiento en hardware de consumo.
- Analisis de documentos con imagenes: extraccion de informacion de capturas o PDFs rasterizados combinando entrada visual y contexto conversacional multi-turno.

## Benchmarks y rendimiento

Datos publicados por el autor de la cuantizacion (comparacion a mismo tamano, contra bf16 MLX, MacBook Pro M5 Max, 28 de noviembre de 2026):

| Metrica | 3 bits estandar | LayerFit 3 bits |
|---|---|---|
| Acuerdo top-1 con bf16 | 77,2% | 84,0% |
| Divergencia KL | 0,2926 | 0,1403 (52% menor) |
| GSM8K (20) | 16/20 | 19/20 |

Resultados publicados por Qwen para el modelo base a precision completa (segun cita el autor):

| Benchmark | Qwen3.5-9B (full precision) |
|---|---|
| LiveCodeBench v6 | 65,6 |
| OJBench | 29,2 |
| BFCL-V4 | 66,1 |
| TAU2-Bench | 79,1 |

No se han publicado en la informacion disponible resultados de esta build cuantizada en LiveCodeBench, OJBench, BFCL-V4 ni TAU2-Bench.

## Requisitos de hardware

- Memoria recomendada por el autor: 8 GB de memoria unificada en Mac (build de 4,8 GB en disco).
- Hardware de referencia probado: MacBook Pro con chip M5 Max, mlx-vlm 0.7.11.
- Cabe en GPU de consumo Apple Silicon; no esta pensado para GPU NVIDIA (formato MLX, no GGUF ni safetensors estandar de PyTorch).
- Despliegue: mlx-vlm (CLI y servidor compatible con OpenAI), mlx-lm y LM Studio segun las etiquetas del repo.
- VRAM estimada para GPU dedicada: no disponible (no hay build para CUDA).
- Latencia y throughput: no disponibles; el autor no publica cifras de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Plataforma |
|---|---|---|---|---|---|
| Qwen3.5-9B-LayerFit-MLX-3bit (esta build) | 9,41B | no disponible | 3 bits LayerFit, 4,8 GB | Apache-2.0 | Apple Silicon (MLX) |
| Qwen/Qwen3.5-9B (base) | 9,41B | no disponible | bf16 y otras | Apache-2.0 | Multiplataforma |
| Cuantizacion estandar 3 bits del mismo modelo | 9,41B | no disponible | 3 bits uniforme | Apache-2.0 | Apple Silicon (MLX) |

La comparacion con alternativas de otros fabricantes del mismo tamano no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Cuantizacion agresiva a 3 bits: aunque LayerFit mejora la fidelidad, el acuerdo top-1 con bf16 es del 84,0%, por lo que un 16% de las predicciones difieren del modelo original; no es adecuada para tareas donde la exactitud bit a bit sea critica.
- Exclusiva de Apple Silicon: el formato MLX no se puede cargar en GPU NVIDIA ni en CPUs x86 sin conversion, lo que limita su uso en servidores convencionales.
- Sin datos de contexto ni de idiomas en la model card: no se puede confirmar la ventana de contexto efectiva tras la cuantizacion.
- Riesgo de alucinacion inherente al modelo base, no evaluado especificamente en esta build.
- Los benchmarks de Qwen (LiveCodeBench, BFCL-V4, TAU2-Bench) corresponden al modelo a precision completa, no a esta cuantizacion; no deben atribuirse a la build de 3 bits.
- Las metricas de LayerFit las publica el propio autor de la cuantizacion, sin verificacion independiente en la informacion disponible.
- Modelo no afiliado a Qwen; LayerFit es una marca registrada de NetProjects.
- La licencia Apache-2.0 permite uso comercial, pero se recomienda revisar `NOTICE` para los terminos de la conversion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/netprojects/Qwen3.5-9B-LayerFit-MLX-3bit
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Coleccion de builds LayerFit MLX: https://huggingface.co/collections/netprojects/layerfit-mlx-builds-6b0ad24ace6f450872d036e5
- Sitio del autor: https://netprojects.com
- Libreria mlx-vlm: no disponible enlace directo en la informacion proporcionada
- Paper o blog de LayerFit: no disponible

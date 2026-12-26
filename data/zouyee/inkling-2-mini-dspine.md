# zouyee/Inkling-2-Mini-DSpine

## Resumen

Inkling-2-Mini-DSpine es un modelo borrador (draft model) para decodificacion especulativa, publicado por el usuario zouyee para el modelo objetivo `thinkingmachines/Inkling-2-Mini`. No es un modelo conversacional completo, sino un componente auxiliar que propone secuencias de tokens que el modelo objetivo valida en paralelo, con el fin de reducir la latencia de generacion en hardware Apple Silicon.

La propuesta tecnica combina la arquitectura DSpine de bloques causales adyacentes en paralelo con un esquema de destilacion en dos pasadas que alinea al borrador con la distribucion del modelo objetivo. El resultado son 490.402.304 parametros (unos 490 millones) en formato safetensors para la libreria MLX, con un tamano de repositorio de 1,0 GB y licencia Apache 2.0.

La relevancia practica es acotada pero concreta: permite desplegar decodificacion especulativa nativa en Metal (`is_dspine=1`) con el runtime dmlx, manteniendo compatibilidad con el contrato de checkpoint de Tencent DSpine (`dspine_mlx` / `sglang_dspine`). Su utilidad dependera de la aceptacion del lado objetivo en el modelo Inkling-2-Mini, dato que no se publica en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DSpine: bloques causales adyacentes en paralelo; backbone borrador de 5 capas causales GQA (H=2304, I=6912, nh=32, nkv=8, hd=128) con puente de codigo (`code_size=512`, `rank=256`, `head_topk=16`, `block_size=8`) |
| Parametros totales | 490.402.304 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (no se detallan variantes cuantizadas en el repo; pesos en safetensors, tamano de 1,0 GB) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX); contrato compatible con checkpoints DSpine de Tencent |
| Modelo objetivo | `thinkingmachines/Inkling-2-Mini`, con `target_layer_ids = [5, 23, 41, 48]` |
| Libreria / runtime | MLX con Metal nativo (`is_dspine=1`) via dmlx |

## Arquitectura y entrenamiento

El modelo es un borrador especulativo de cinco capas causales de tipo GQA con dimension de modelo 2304 y dimension de feed-forward 6912 (32 cabezas de atencion, 8 cabezas KV y cabeza de 128 dimensiones). Sobre ese backbone se acopla un puente de codigo (`code_size=512`, `rank=256`, `head_topk=16`) que opera con bloques de 8 tokens, siguiendo la formulacion DSpine de bloques causales adyacentes en paralelo descrita en el paper arXiv:2609.36173. El borrador extrae senales de las capas 5, 23, 41 y 48 del modelo objetivo.

El entrenamiento consistio en una destilacion en dos pasadas: una primera pasada con entropia cruzada causal en paralelo (Pass-1 parallel causal CE) y una segunda pasada de refinamiento con entropia cruzada exact-sender y teacher-forcing sobre la ultima escritura (Pass-2 last-write refinement CE). La pipeline de destilacion y el runtime de inferencia Metal estan implementados en el repositorio dmlx del autor. No se especifican en la informacion disponible el volumen de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron etapas de RLHF, DPO o similares.

## Capacidades

- Generacion de propuestas de tokens por bloques de 8 para decodificacion especulativa (no genera texto final de forma autonoma).
- Aceleracion de la inferencia del modelo objetivo `thinkingmachines/Inkling-2-Mini` en Apple Silicon mediante Metal nativo.
- Integracion con el contrato de checkpoint DSpine, lo que permite cargarlo en `dspine_mlx` y `sglang_dspine`.
- Compatibilidad con el runtime `dmlx` del autor, con soporte marcado como `is_dspine=1`.
- No dispone de capacidades de tool calling, function calling, agentes, vision, audio ni modo de razonamiento: es un componente interno del pipeline de inferencia, no un asistente.
- Capacidades multilingues no disponibles.

## Casos de uso

- Aceleracion de inferencia local en Mac: usar el borrador junto al modelo objetivo para reducir la latencia por token en portatiles y equipos de escritorio con chip Apple Silicon, donde el runtime MLX aprovecha Metal y evita la dependencia de CUDA.
- Servidores de desarrollo sin GPU NVIDIA: en flotas de Mac Studio o Mac Mini dedicadas a prototipado, el endpoint de generacion puede ejecutarse con MLX y el borrador DSpine para mejorar el throughput respecto a una generacion autoregresiva pura.
- Evaluacion experimental de decodificacion especulativa: investigadores que quieran medir tasas de aceptacion (acceptance rate) y speedups del esquema DSpine en un modelo pequeno y de accesible replicacion.
- Integracion en el servidor SGLang: al ser compatible con el checkpoint contract de `sglang_dspine`, puede incorporarse a despliegues que ya usen esa ruta de servido, siempre que el modelo objetivo este soportado.
- Reproduccion de la pipeline de destilacion: sirve como referencia practica para reproducir el objetivo de dos pasadas (CE causal en paralelo mas refinamiento exact-sender) sobre otros modelos objetivos.
- Pruebas de regresion de runtime: el modelo permite validar la ruta Metal `is_dspine=1` de dmlx en integracion continua, comprobando que la decodificacion produce resultados coherentes con el modelo objetivo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. No constan tasas de aceptacion, speedups, perplejidad ni metricas de calidad en la model card del repositorio.

## Requisitos de hardware

- Peso del checkpoint en disco: 1,0 GB en safetensors; los pesos completos son 490.402.304 parametros, lo que supone aproximadamente 1,96 GB en BF16 si se almacenan sin compresion adicional.
- VRAM/unified memory estimada: no disponible de forma explicita en la informacion del repositorio. Por tamano de parametros, un despliegue en BF16 exige del orden de 2 GB de memoria mas la memoria de trabajo de activaciones; con cuantizacion de 8 bits se situaria alrededor de 0,5 GB y con 4 bits alrededor de 0,25 GB de pesos (estimaciones basadas en el numero de parametros, no publicadas por el autor).
- GPU recomendadas: el modelo esta orientado a Apple Silicon con Metal via MLX; no se documentan requisitos para A100, H100 ni RTX 4090.
- Consumer GPU: cabe teoricamente en cualquier GPU de consumo actual por tamano, pero el formato y el runtime MLX con `is_dspine=1` estan pensados para Apple Silicon; no se documenta soporte CUDA.
- Opciones de despliegue: MLX con dmlx (ruta principal documentada); `dspine_mlx`; servidor `sglang_dspine`. No se mencionan llama.cpp, vLLM, TGI ni Ollama.
- Latencia y throughput: no disponibles. Cualquier ganancia depende de la tasa de aceptacion del modelo objetivo y no se publica.

## Comparativa con modelos similares

| Modelo | Rol | Parametros | Contexto | Runtime | Licencia |
|---|---|---|---|---|---|
| Inkling-2-Mini-DSpine (este) | Borrador especulativo para Inkling-2-Mini | 490,4 M | no disponible | MLX/dmlx, dspine_mlx, sglang_dspine | Apache 2.0 |
| thinkingmachines/Inkling-2-Mini | Modelo objetivo | no disponible | no disponible | no disponible | no disponible |
| Otros borradores EAGLE/Medusa para modelos Qwen | Borrador especulativo | habitualmente 100 M-1 B | depende del objetivo | vLLM, SGLang, TensorRT-LLM | variable |
| Tencent DSpine (referencia arquitectonica) | Familia de borradores DSpine | no disponible | no disponible | dspine_mlx, sglang_dspine | no disponible |

La comparativa directa con borradores EAGLE o Medusa no puede cuantificarse porque no hay datos de rendimiento publicados para este checkpoint. La diferencia diferencial es el empaquetado para MLX/Metal y la compatibilidad declarada con el contrato de DSpine de Tencent.

## Limitaciones y advertencias

- Es un modelo borrador: no debe usarse como generador de texto autonomo, sino unicamente junto al modelo objetivo `thinkingmachines/Inkling-2-Mini`.
- Su rendimiento efectivo depende por completo de la tasa de aceptacion del modelo objetivo; no se publican mediciones, por lo que no hay garantia de ganancia de latencia.
- Riesgo de alucinacion no aplicable en el sentido conversacional, pero si lo es un desajuste de distribucion entre borrador y objetivo, que degradaria la calidad de las propuestas.
- No hay informacion sobre sesgos, idiomas soportados, datos de entrenamiento ni composicion del dataset de destilacion.
- El repo se creo el 26 de diciembre de 2026 con 0 descargas y 0 likes: es un checkpoint recien publicado y sin validacion comunitaria.
- No se documentan restricciones adicionales a la licencia Apache 2.0, pero el modelo base (`thinkingmachines/Inkling-2-Mini`) debe evaluarse con su propia licencia antes de uso comercial.
- La ruta de inferencia documentada es MLX/Metal en Apple Silicon; en entornos con GPU NVIDIA u otras plataformas no hay soporte declarado.
- No se detallan cuantizaciones probadas, por lo que desplegar en precision reducida es una via experimental.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/zouyee/Inkling-2-Mini-DSpine
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Repositorio del runtime y la pipeline de destilacion (dmlx): https://github.com/zouyee/dmlx
- Paper de la arquitectura DSpine: https://arxiv.org/abs/2609.36173

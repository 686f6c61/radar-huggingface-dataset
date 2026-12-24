# Xylolabs/Qwen3.5-4B-DEEPX

## Resumen

Qwen3.5-4B-DEEPX es una compilación de grafos DXNN del modelo multimodal Qwen/Qwen3.5-4B (4.000 millones de parámetros) preparada por Xylolabs para ejecutarse en la NPU DEEPX DX-M1 mediante su runtime dx-open-runtime. El paquete incluye un decodificador de texto cuantizado a 6 bits (128 grafos fusionados) y un codificador de visión cuantizado a 8 bits (99 grafos para entradas de 448x448 píxeles), pensados para despliegue en placas M.2 de bajo consumo.

El problema que resuelve es la ejecución local de inferencia multimodal (image-text-to-text) sobre NPU de periférico, sin depender de GPUs: los 128 grafos de decodificación ocupan 2,96 GiB de DRAM de la NPU y el codificador de visión 322 MiB. Es relevante ahora porque permite llevar un modelo Qwen3.5 de 4B con soporte de imagen a hardware embebido, un nicho que hasta hace poco solo cubría con modelos de mucha menor capacidad o con cuantizaciones estándar en CPU.

El resultado práctico medido por el autor es de 10,85 tokens/s en decodificación de texto y 190 ms de cómputo en NPU para el codificador de visión, con una fidelidad respecto a PyTorch FP32 de 0,0100 de KL sobre WikiText-2. La licencia es Apache 2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (decodificador de texto + codificador de visión), empaquetado como grafos DXNN; arquitectura interna del base Qwen3.5 no detallada en la información disponible |
| Parametros totales | 4B (modelo base Qwen/Qwen3.5-4B, commit 851bf6e806ef) |
| Parametros activos | No disponible (no se indica que el base sea MoE) |
| Longitud de contexto | No especificada; los benchmarks usan prompts de 512 tokens y el ejemplo de uso fija `--ctx 512` con `--max-new 128` |
| Tipos de cuantizacion | Decodificador de texto a 6 bits; codificador de visión a 8 bits (cuantización del pipeline tensix-bfp-gptq, grafos DXNN) |
| Idiomas soportados | No disponibles; el test de respuestas del autor usa elementos en EN/KO (inglés/coreano) |
| Licencia | Apache 2.0 |
| Formato de pesos | Grafos DXNN (`graphs/`, `vision/`) más `pack/` (tokenizer.json y lista `ffn.txt`); no se distribuyen pesos en safetensors ni GGUF |
| Huella en NPU | 2,96 GiB de DRAM para los 128 grafos de texto; 322 MiB para el codificador de visión |
| Resolución de visión | 448x448 |
| Framework de ejecución | dxrt / dx-open-runtime v0.5.0 con driver dxm1-open |
| Hardware objetivo | DEEPX DX-M1 (NPU, tarjeta M.2 PCIe 3.0 x4) |
| Tramo de contexto del tokenizador | Token de empalme multimodal: 248056 (`--splice-token`) |

## Arquitectura y entrenamiento

No se ha publicado información sobre el entrenamiento del modelo base Qwen3.5-4B en la documentación disponible (datos de entrenamiento, número de tokens, composición del dataset, uso de RLHF/DPO o innovaciones de atención). Lo que sí describe el autor es el proceso de compilación: a partir del checkpoint Qwen/Qwen3.5-4B del commit `851bf6e806ef`, se han generado grafos DXNN cuantizados, un decodificador de texto de 6 bits con 128 grafos de decodificación fusionados (listados en `pack/ffn.txt`) y un codificador de visión de 8 bits compuesto por 99 grafos para 448x448. La cuantización procede del proyecto tensix-bfp-gptq del propio autor.

El pipeline de ejecución es multimodelo en dos fases: el codificador de visión produce salidas que se inyectan en el decodificador de texto mediante la opción `--embeds` y el token de empalme 248056, de modo que la cadena de texto generada condiciona sobre la representación visual. Los grafos se ejecutan con `dxm1-open` 3.2.2 sobre Linux; el ejemplo de uso compila `dx_open_vlm` con Cargo (`cargo build --release --locked`) y requiere `tokenizers<1` en Python para generar `prompt.ids`. Los parámetros de rendimiento que el autor destaca son `--fast`, `--spin-us 2000 --fast-math` y `--threads 4` para el caso medido en tarjeta DX-M1 M.2 sobre anfitrión Ryzen 5 9600X.

## Capacidades

- Generación de texto autoregresiva a partir de tokens (flujo texto a texto vía `dx_open_vlm`).
- Comprensión de imágenes: entrada image-text-to-text con codificador de visión de 448x448 y empalme de embeddings mediante `--splice-token 248056`.
- Prompt multimodal mediante `--embeds`, permitiendo pasar salidas de `vision/` al decodificador de texto.
- Soporte multilingüe: el conjunto de comprobación de respuestas del autor incluye ítems en inglés y coreano (EN/KO), con 29/33 respuestas correctas tanto en cuantizado como en FP32.
- Servicio local sobre NPU: inferencia determinista con muestreo greedy (`--max-new 32` en los benchmarks, 128 tokens en el ejemplo).
- No se documentan en la información disponible capacidades de tool calling, function calling, uso de agentes, modo de razonamiento extendido, audio ni matemáticas especializadas.

## Casos de uso

- Asistente de escritorio con entrada de imagen: ejecutar `dx_open_vlm` con `--embeds` alimentado por `vision/` permite describir o interrogar capturas de pantalla y fotos en un PC con tarjeta DX-M1, sin GPU dedicada ni memoria de sistema para pesos.
- Cámaras y vigilancia en el borde: el codificador de visión de 322 MiB y 190 ms de cómputo en NPU para 448x448 encaja en un equipo embebido que deba etiquetar fotogramas con descripciones generadas, con el decodificador de texto generando la salida textual.
- Análisis de documentos digitalizados en un dispositivo de bajo consumo: escaneo de formularios o tickets, se pasa la imagen al codificador y se genera el resumen o la extracción textual con el decodificador de 6 bits, manteniendo toda la inferencia local.
- Clasificación y triaje en kioscos o terminales industriales: 10,85 tokens/s permiten respuestas de pocas decenas de tokens en menos de un par de segundos por consulta, suficiente para instrucciones cortas guiadas por imagen.
- Validación de entornos de laboratorio con NPU dedicada: el paquete sirve como referencia reproducible de cuantización BFP a 6/8 bits, con métricas de KL, top-1/top-5 y comprobación de respuestas frente a FP32 para verificar pérdida de precisión en el propio dispositivo.
- Investigación de despliegue en el borde: investigadores que necesiten medir el coste real de un VLM de 4B en una NPU M.2 pueden usar el ejemplo de línea de comandos y las cifras del autor (92,2 ms/token, 190 ms de visión) como línea base frente a alternativas en CPU o iGPU.

## Benchmarks y rendimiento

Medido por el autor en tarjeta DX-M1 M.2 (PCIe 3.0 x4), anfitrión Ryzen 5 9600X y `dxm1-open 3.2.2`: prompt de 128 tokens sobre WikiText-2 y 32 tokens greedy con `--fast --spin-us 2000 --fast-math`, mediana de 5 ejecuciones en placa fría. KL y top-1/top-5 se comparan contra PyTorch FP32 sobre 6 ventanas de WikiText-2 (512 de prompt + 32 de continuación).

| Metrica | Valor |
|---|---|
| Decodificación de texto (`--fast --spin-us 2000 --fast-math`) | 10,85 tok/s (92,2 ms/tok) |
| Huella en NPU del texto | 2,96 GiB (128 grafos) |
| WikiText-2 KL / top-1 / top-5 | 0,0100 / 96,4 % / 99,5 % |
| Comprobación de respuestas (33 ítems, EN/KO) | 29/33 (FP32: 29/33, sin pérdida) |
| Codificador de visión (448x448, 99 grafos) | 190 ms en NPU / 1,27 s de reloj total (322 MiB, coseno 0,986-0,988) |

No se han publicado en la información disponible resultados de benchmarks de conocimiento o razonamiento (MMLU, HumanEval, GSM8K u otros) para este paquete ni para el modelo base.

## Requisitos de hardware

- NPU objetivo: DEEPX DX-M1 en formato M.2 (PCIe 3.0 x4). Consumo de DRAM en el dispositivo: 2,96 GiB para los grafos de texto y 322 MiB para el codificador de visión (3,28 GiB en total si se cargan ambos a la vez).
- GPU: no se usan. No hay requisitos de VRAM porque los pesos residen en DRAM de la NPU; el anfitrión solo ejecuta el runtime.
- CPU anfitriona: el caso medido emplea Ryzen 5 9600X con `--threads 4`; no se especifican mínimos.
- Sistema operativo y controladores: Linux, con driver `dxm1-open` y runtime dx-open-runtime v0.5.0 compilado con Cargo; Python con `tokenizers<1` para tokenizar.
- Opciones de despliegue: ejecutable `dx_open_vlm` (Rust) que carga `pack/` y `graphs/`; el codificador de visión se ejecuta aparte desde `vision/` y se inyecta con `--embeds`. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI, ya que no se distribuyen pesos GGUF ni safetensors.
- Latencia y throughput estimados (según el autor): 92,2 ms por token de decodificación de texto (10,85 tok/s) y 190 ms de cómputo en NPU por imagen de 448x448 (1,27 s de reloj total).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Hardware objetivo | Formato | Licencia |
|---|---|---|---|---|---|
| Xylolabs/Qwen3.5-4B-DEEPX | 4B (6 bits texto, 8 bits visión) | No disponible (ejemplo 512) | NPU DEEPX DX-M1 | Grafos DXNN | Apache 2.0 |
| Qwen/Qwen3.5-4B (base) | 4B | No disponible | GPU/CPU genérica (FP32/BF16 y derivados) | Modelo base HF | Apache 2.0 |
| Alternativas de VLM de ~4B para el borde | No disponible | No disponible | No disponible | No disponible | No disponible |

La única comparación directa disponible es frente al propio Qwen/Qwen3.5-4B original: el paquete DEEPX es una cuantización a 6/8 bits con compilación a grafos DXNN y una pérdida medida de 0,0100 de KL y 96,4 % de top-1 frente a FP32. No se dispone en la información proporcionada de cifras de rendimiento del modelo base en GPU para establecer una comparativa justa más allá de la fidelidad numérica.

## Limitaciones y advertencias

- Es un paquete de cuantización a 6/8 bits: el KL de 0,0100 y el top-1 de 96,4 % frente a FP32 indican una pérdida de precisión no nula, apreciable en tareas sensibles a los detalles.
- No hay datos de entrenamiento, idiomas oficiales ni longitud de contexto del modelo base en la documentación; no se pueden asumir capacidades más allá del flujo image-text-to-text y de los ítems EN/KO probados.
- El tramo de contexto del ejemplo es de 512 tokens; no se documenta soporte para contextos largos ni su impacto en la huella de DRAM.
- Dependencia estricta de hardware y software: solo funciona con NPU DX-M1, driver `dxm1-open` y dx-open-runtime v0.5.0 en Linux; el build requiere Cargo y Python con `tokenizers<1`.
- La cuantización del codificador de visión se valida con coseno 0,986-0,988, modesto, por lo que la calidad de detalle fino en imágenes puede degradarse.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta: no hay validación por la comunidad, solo las mediciones del autor.
- El proyecto es independiente, no afiliado ni respaldado por DEEPX Co., Ltd.; las marcas DEEPX y DX-M1 pertenecen a dicha entidad.
- Riesgo de alucinación propio de los modelos de 4B y de la generación greedy sin verificación; en producción conviene limitar la longitud de salida y aplicar comprobaciones.
- No se documenta tool calling ni estructura de funciones, por lo que no es sustituible por un modelo de agente sin capas adicionales.
- La licencia Apache 2.0 permite uso comercial, pero conviene revisar el archivo NOTICE del repositorio para las atribuciones exigidas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Qwen3.5-4B-DEEPX
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B/tree/851bf6e806efd8d0a36b00ddf55e13ccb7b8cd0a
- Runtime dx-open-runtime: https://github.com/XylolabsInc/dx-open-runtime
- Driver dxm1-open: https://github.com/XylolabsInc/dx-open-driver
- Proyecto de cuantización tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks detallados (`BENCHMARKS.md`): referenciado en la model card del repositorio de Hugging Face.

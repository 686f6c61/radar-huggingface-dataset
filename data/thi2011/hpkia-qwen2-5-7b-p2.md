# Thi2011/HPKIA-Qwen2.5-7B-p2

## Resumen

HPKIA-Qwen2.5-7B-p2 es un cartucho de pesos cuantizados en formato binario propietario `.hpkia v2.0` derivado de Qwen/Qwen2.5-7B-Instruct, publicado por el usuario Thi2011. No es un modelo entrenado desde cero, sino una compresion con perdida del modelo base de Qwen (7B parametros, arquitectura transformer Qwen2) mediante el motor de compresion HPKIA v2.0, que combina transformada de Hadamard FWHT128, cuantizacion vectorial residual asimetrica (RVQ) y un runtime Triton con reconocimiento de hardware. El perfil de compresion `p2` usa FP8 en atencion y RVQ con G=4, L=2 en las capas FFN, y L=3 en el bloque 0 y la capa de salida.

El resultado es un unico fichero de 4.338,25 MB (frente a los ~15 GB en BF16 del modelo original), disenado para ejecutarse en GPUs consumer de 8 GB como la RTX 5060. El autor reporta 29,5-30,1 tok/s en decodificacion con el runtime Triton v2 (max_seq=8192, KV en BF16) y hasta 65,83 tok/s en solitario con el runtime nativo Go/CUDA v3.2.2, con picos de 74,3-75,6 tok/s usando decodificacion especulativa (spec_k=4).

Su relevancia es experimental: demuestra una via alternativa de compresion agresiva para servir modelos de 7B en VRAM muy limitada, pero el ecosistema es completamente ajeno a las herramientas estandar (no hay GGUF ni safetensors, y requiere el runtime HPKIA). El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que debe considerarse un artefacto de investigacion sin validacion externa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Qwen2 (base: Qwen/Qwen2.5-7B-Instruct) |
| Parametros totales | 7B (modelo base; el cartucho comprimido ocupa 4.338,25 MB) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 8192 tokens en las pruebas reportadas (limite nativo del base: 32.768 tokens) |
| Tipos de cuantizacion | FP8 en atencion; RVQ asimetrico con G=4, L=2 en FFN y L=3 en bloque 0 y salida (perfil p2) |
| Idiomas soportados | No disponible en la model card (heredados de Qwen2.5-7B-Instruct: multilingue, sin listado oficial) |
| Licencia | Apache-2.0 (motor y pesos base) |
| Formato de pesos | `.hpkia v2.0` (binario, zero pickle, mmap-ready) |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen2.5-7B-Instruct, un transformer denso de 7B parametros desarrollado por Alibaba Qwen, con atencion de tipo Qwen2 (GQA, RoPE) y ajuste por instrucciones. No hay entrenamiento adicional por parte de Thi2011: el trabajo consiste exclusivamente en la compresion de los pesos originales.

La innovacion tecnica reside en el pipeline HPKIA v2.0: (1) transformada rapida de Walsh-Hadamard de tamano 128 (FWHT128) para decorrelacionar los pesos antes de cuantizar; (2) cuantizacion vectorial residual asimetrica (RVQ) con distinto numero de etapas segun el tipo de capa (G=4, L=2 en FFN; L=3 en el bloque 0 y la proyeccion de salida), y FP8 para las matrices de atencion; (3) un runtime especifico con kernels Triton (v2) o un binario nativo Go/CUDA (v3.x) que explota el formato directamente. El autor menciona decodificacion especulativa con `spec_k=4` en el runtime nativo. No se documentan datos sobre calibracion, conjunto de evaluacion de la cuantizacion ni perdida de perplejidad respecto al modelo original.

## Capacidades

- Generacion de texto y razonamiento en el mismo rango que Qwen2.5-7B-Instruct, sujeto a la degradacion introducida por la compresion (no cuantificada en la model card).
- Matematicas paso a paso: el autor reporta aciertos cualitativos en un problema de conteo ("10 motos, 8 carros") y deteccion de premisa falsa ("0 litros").
- Recuperacion exacta en contexto largo ("needle retrieval" con "14mm" y "Lote 412").
- Capacidades heredadas del base Qwen2.5-7B-Instruct: generacion de codigo, tool calling y function calling, razonamiento multi-paso, soporte multilingue (no verificadas especificamente tras la compresion).
- No se declara soporte de vision, audio ni modo de razonamiento explicito (etiquetas think).

## Casos de uso

- Inferencia local en GPU de 8 GB: el cartucho de 4,3 GB permite cargar un 7B en una RTX 5060 o similar con KV en BF16 y contexto de 8K, algo inviable con el modelo en BF16 (~15 GB). Adecuado para prototipos y demos en escritorio.
- Evaluacion de tecnicas de compresion: util como banco de pruebas para comparar FWHT+RVQ frente a GPTQ, AWQ o GGUF Q4 en terminos de calidad y velocidad, usando los scripts `bench` del repositorio HPKIA.
- Generacion de texto asistida en entornos con VRAM restringida: chat interactivo o resumen de documentos de hasta 8K tokens en equipos consumer, siempre que se acepte el runtime no estandar.
- Razonamiento y matematicas de complejidad media: el autor documenta aciertos en problemas de conteo y deteccion de premisas falsas, lo que sugiere uso viable para tareas de QA aritmetico simple.
- Recuperacion de informacion en contexto largo (RAG ligero): la prueba de needle retrieval a 8K indica que la ventana se mantiene funcional tras la compresion, apta para pipelines de preguntas sobre documentos.
- Investigacion sobre runtimes alternativos: el binario nativo Go/CUDA v3.x (sin Python ni Triton) sirve para estudiar despliegues de baja latencia con decodificacion especulativa en hardware consumer.
- Servicio de juguete o interno: con 30-75 tok/s en una RTX 5060, puede sostener un chatbot de bajo trafico en un unico equipo, aunque sin las garantias de vLLM/TGI.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Los unicos datos numericos son de velocidad y pruebas cualitativas del autor:

| Metrica | Valor | Entorno |
|---|---|---|
| Decodificacion (runtime Triton v2) | 29,5-30,1 tok/s | RTX 5060 8 GB, Windows WDDM, max_seq=8192, KV BF16 |
| Decodificacion (runtime nativo v3.2.2) | 65,83 tok/s | RTX 5060 8 GB, 8K BF16 |
| Decodificacion con spec_k=4 | 74,3-75,6 tok/s | RTX 5060 8 GB |
| Prueba cualitativa | Acierto en conteo y premisa falsa | Suite CLI del autor |
| Recuperacion en contexto | Acierto exacto ("14mm", "Lote 412") | Suite CLI del autor |

No hay comparacion con el modelo original sin comprimir ni con otras cuantizaciones.

## Requisitos de hardware

- VRAM estimada: ~4,3 GB para los pesos del cartucho; con KV en BF16 a 8K el consumo total cabe en 8 GB segun las pruebas del autor.
- GPU recomendadas: RTX 5060 8 GB es la unica verificada por el autor. Por tamano, deberia funcionar en cualquier GPU con >=8 GB (RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, A10, L4); no hay pruebas publicadas en A100/H100.
- Cabe en GPU consumer: si, en modelos de 8 GB o mas.
- Opciones de despliegue: exclusivamente el runtime HPKIA (binario nativo Go/CUDA `hpkia.exe` + `hpkia-worker-v3.exe` desde GitHub Releases, o el toolchain Python/Triton `engine.v2_triton`). No es compatible con vLLM, llama.cpp, Ollama ni TGI al no estar en GGUF ni safetensors.
- Latencia y throughput: 29,5-30,1 tok/s (Triton v2) y 65,83-75,6 tok/s (nativo v3.2.2 con spec_k=4) en RTX 5060 8 GB; no se reporta latencia de prefill ni throughput en otras GPUs.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| HPKIA-Qwen2.5-7B-p2 | 7B (comprimido a 4,3 GB) | 8K probado (32K nativo) | `.hpkia` | Apache-2.0 | 0 descargas, runtime propio |
| Qwen/Qwen2.5-7B-Instruct | 7B | 32.768 tokens | safetensors | Apache-2.0 | Estandar, ampliamente soportado |
| Qwen2.5-7B-Instruct GGUF Q4_K_M (referencia comunitaria) | 7B (~4,7 GB) | 32.768 tokens | GGUF | Apache-2.0 | llama.cpp, Ollama, LM Studio |
| Qwen2.5-7B-Instruct AWQ/GPTQ 4-bit (referencia comunitaria) | 7B (~4,5 GB) | 32.768 tokens | safetensors | Apache-2.0 | vLLM, TGI |

No hay datos de calidad comparada entre estas opciones en la informacion disponible; la unica ventaja documentada de HPKIA es el throughput en su runtime nativo sobre RTX 5060, a costa de un ecosistema cerrado.

## Limitaciones y advertencias

- La compresion es agresiva (FP8 + RVQ con 2-3 etapas) y no se publica la perdida de calidad (perplejidad, benchmarks) frente al modelo original; el riesgo de degradacion en tareas complejas es alto e impredecible.
- Riesgo de alucinacion heredado de Qwen2.5-7B-Instruct, potencialmente amplificado por la cuantizacion; las pruebas cualitativas del autor son anecdoticas.
- El formato `.hpkia` no es compatible con ninguna herramienta estandar de inferencia; requiere descargar y ejecutar binarios del repositorio HPKIA, lo que implica confiar en codigo de terceros con 0 descargas y 0 likes.
- El contexto probado es de 8192 tokens, aunque el modelo base soporta 32.768; no hay verificacion de que la ventana completa se mantenga funcional tras la compresion.
- No se documentan idiomas soportados ni evaluacion multilingue tras la compresion.
- Licencia Apache-2.0 en motor y pesos base, pero el autor no detalla condiciones adicionales del cartucho; para uso comercial conviene verificar el repositorio HPKIA y la licencia de Qwen2.5-7B-Instruct.
- El runtime nativo solo esta publicado para Windows (ejecutables `.exe`); el toolchain Python/Triton es la alternativa en Linux, con menor rendimiento reportado.
- Proyecto sin validacion externa: 0 descargas, 0 likes, un solo autor; no apto para produccion sin evaluacion propia.

## Enlaces

- Hugging Face: https://huggingface.co/Thi2011/HPKIA-Qwen2.5-7B-p2
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
- Repositorio del motor HPKIA: https://github.com/thiag02011/HPKIA
- Releases del runtime nativo: https://github.com/thiag02011/HPKIA/releases

# wallawalla47/Qwen3.8-Flash-Next-NVIDIA-NVFP4-Infernix

## Resumen

Qwen3.8-Flash-Next-NVIDIA-NVFP4-Infernix es un empaquetado en formato propietario `.infernix` del checkpoint cuantizado NVFP4 de Qwen3.8-Flash-Next publicado por NVIDIA, preparado por el desarrollador independiente wallawalla47 para su motor de inferencia C++/CUDA Infernix. El objetivo es ejecutar un modelo MoE multimodal de gran tamano en una unica GPU consumer RTX 5090 con 32 GB de VRAM, algo imposible con los runtimes convencionales. El artefacto incluye tres partes de pesos (80,4 GB en total) y una tabla n-gram PLE separada de 52,4 GB que se lee bajo demanda desde un SSD NVMe.

La arquitectura subyacente es un transformer MoE con 48 capas, 512 expertos enrutados por capa con top-10, un drafter MTP integrado y una torre de vision. El modelo principal y la torre de vision son bit-exactos respecto al checkpoint de NVIDIA; solo el drafter MTP esta cuantizado adicionalmente. El motor Infernix mantiene los 24.576 expertos enrutados (63 GiB) en RAM del host fijada, cachea en VRAM los mas usados, calcula en CPU parte de los fallos de cada capa y lee la tabla n-gram PLE desde disco.

Es relevante por su caracter demostrativo: muestra que un MoE de este tamano puede servir en hardware de consumo mediante una combinacion agresiva de offloading, cacheo por capas y decodificacion especulativa. La model card advierte explicitamente que se trata de trabajo amateur generado en gran parte con IA y que puede ser incompleto o inexacto, por lo que no debe tratarse como un artefacto de produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con 48 capas, 512 expertos enrutados por capa (top-10), drafter MTP y torre de vision |
| Parametros totales | no disponible (24.576 expertos enrutados, 63 GiB en el checkpoint) |
| Parametros activos | no disponible (top-10 de 512 expertos por capa) |
| Longitud de contexto | no disponible (evaluado hasta 250K tokens en las mediciones de rendimiento) |
| Tipos de cuantizacion | NVFP4 para pesos del modelo principal y torre de vision; drafter MTP cuantizado adicionalmente; tabla n-gram PLE en FP8 (recomendado), BF16, BF16 P12, NVFP4 o IQ4_NL |
| Idiomas soportados | no disponible |
| Licencia | NVIDIA Open Model License (con aviso de atribucion Qwen Community License 1.0) |
| Formato de pesos | `.infernix` (tres partes) y volumen `.ngram` separado |

## Arquitectura y entrenamiento

La arquitectura es la de Qwen3.8-Flash-Next en su variante NVFP4 publicada por NVIDIA: 48 capas transformer con mezcla de expertos de 512 rutas por capa y seleccion top-10, un modulo MTP (multi-token prediction) que actua como drafter para decodificacion especulativa y una torre de vision que habilita la tarea image-text-to-text. El empaquetado preserva los pesos de NVIDIA sin modificacion en el modelo principal y en la vision; unicamente el drafter MTP se recuantiza, lo que segun el autor mantiene la equivalencia bit a bit con el checkpoint original en todo lo que computa el modelo completo.

No se dispone de informacion sobre el dataset de entrenamiento, el numero de tokens, la composicion de datos ni las etapas de alineacion (RLHF, DPO) del modelo base. La innovacion tecnica del artefacto no esta en el entrenamiento sino en el despliegue: el motor Infernix reparte los 24.576 expertos enrutados entre RAM del host fijada, una cache en VRAM para los expertos calientes y computo parcial en CPU para los fallos de cada capa, mientras que la tabla n-gram PLE (320.001.536 filas) se lee en bloques aleatorios de 4 KiB desde NVMe. Ademas, el modelo admite un drafter externo DFlash2 (776 MB) que acelera la decodificacion entre un 8 y un 11 % frente al MTP propio con `--draft-tokens auto`, y hasta un 26 % en codigo muestreado.

## Capacidades

- Generacion de texto conversacional multi-turno con contexto largo, con decodificacion medida entre 8K y 250K tokens.
- Razonamiento y generacion de codigo, con aceleracion especulativa especialmente marcada en muestreo de codigo.
- Procesamiento de imagen y texto (pipeline image-text-to-text) mediante la torre de vision bit-exacta.
- Decodificacion especulativa con drafter MTP integrado o con el drafter externo DFlash2.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Soporte de tool calling, function calling y agentes multi-paso: no disponible en la informacion proporcionada.
- No se documentan modos especiales como thinking mode, audio o etiquetas think en la informacion disponible.

## Casos de uso

- Inferencia local de un MoE multimodal en una RTX 5090: el artefacto esta disenado para servir el modelo completo en 32 GB de VRAM con offloading a RAM y NVMe, lo que permite experimentar con un modelo de escala grande en una estacion de trabajo consumer.
- Evaluacion de decodificacion especulativa: comparar el drafter MTP integrado con DFlash2 usando `--spec dflash2 --draft-model` para medir la ganancia de throughput en distintos tipos de prompt, util en investigacion sobre tecnicas de aceleracion.
- Procesamiento de documentos con imagenes: la torre de vision permite tareas image-text-to-text, como descripcion de capturas o extraccion de informacion de figuras, siempre que el contexto requerido quepa en la ventana del modelo.
- Analisis de contexto largo: las mediciones hasta 250K tokens sugieren uso en resumen y consulta sobre corpus extensos, con la penalizacion de latencia que impone el offloading de expertos.
- Estudio de sistemas de memoria jerarquica: el reparto entre VRAM, RAM fijada y NVMe con una tabla n-gram de 52 GB sirve como banco de pruebas para investigar cacheo de expertos y lectura aleatoria desde disco.
- Reproduccion bit-exacta de un checkpoint NVFP4: util para validar que un pipeline de conversion propio produce pesos identicos a los de NVIDIA en el modelo principal y la vision.
- Generacion de codigo asistida en local: la aceleracion del 26 % en muestreo de codigo con DFlash2 hace viable un asistente de programacion sobre hardware de una sola GPU, aunque sin datos publicados de calidad en benchmarks.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. Los unicos datos numericos son de rendimiento de inferencia y de perplejidad comparada entre dos empaquetados del mismo modelo:

| Metrica | Este artefacto (bit-exact) | Dense8-Infernix |
|---|---|---|
| Decodificacion, 8K a 250K de contexto | 108-131 tok/s | 136-160 tok/s (aprox. 22 % mas rapido) |
| Tiempo hasta el primer token a 8K | referencia | hasta un 7 % antes |
| Perplejidad medida | 4,666 | 4,654 |
| Ganancia con drafter DFlash2 | 8-11 % frente al MTP (26 % en codigo muestreado) | no disponible |

## Requisitos de hardware

- VRAM: 32 GB en una RTX 5090 segun el autor; el modelo principal y la vision son bit-exactos y los expertos enrutados (63 GiB) residen en RAM del host fijada, con cache en VRAM para los expertos calientes.
- RAM del sistema: debe alojar los 24.576 expertos enrutados (63 GiB) en memoria fijada, ademas del espacio de trabajo del motor; no se especifica una cifra total recomendada.
- Almacenamiento: SSD NVMe obligatorio para el volumen n-gram PLE de 52,4 GB (formato FP8 recomendado), que se lee en bloques aleatorios de 4 KiB; los pesos suman 80,4 GB en tres partes.
- GPU recomendadas: RTX 5090 (Blackwell) es el objetivo declarado; no se documenta soporte para A100, H100 ni otras GPU en la informacion disponible.
- GPU consumer: si, la RTX 5090 de 32 GB es el hardware de referencia; no se confirma compatibilidad con GPU de menor VRAM.
- Despliegue: exclusivamente mediante el motor Infernix (`infernix-serve`), con opciones `--ngram-volume`, `--spec dflash2`, `--draft-model` y `--draft-tokens auto`. No hay soporte de vLLM, llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput: 108-131 tok/s de decodificacion entre 8K y 250K tokens de contexto; con DFlash2, entre un 8 y un 11 % mas rapido (26 % en codigo muestreado) y primer token hasta un 7 % antes a 8K en la variante Dense8.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-Flash-Next-NVIDIA-NVFP4-Infernix (este) | MoE 48 capas, 512 expertos top-10 | no disponible (medido hasta 250K) | 108-131 tok/s en RTX 5090; perplejidad 4,666 | NVIDIA Open Model License | Hugging Face, formato `.infernix` |
| Qwen3.8-Flash-Next-NVIDIA-NVFP4-Dense8-Infernix | Mismo modelo base | no disponible | 136-160 tok/s; perplejidad 4,654 | NVIDIA Open Model License | Hugging Face, formato `.infernix` |
| nvidia/Qwen3.8-Flash-Next-NVFP4 (checkpoint original) | Mismo modelo base | no disponible | no disponible | NVIDIA Open Model License | Hugging Face, pesos NVFP4 para runtimes estandar |
| Qwen3.8-Flash-Next-FP8-Infernix | Mismo modelo base en FP8 | no disponible | no disponible | NVIDIA Open Model License | Hugging Face, formato `.infernix` |

## Limitaciones y advertencias

- La model card declara que el artefacto, la receta de conversion, el motor y buena parte de la documentacion se generaron con IA y que es trabajo amateur potencialmente incompleto o inexacto.
- El formato `.infernix` solo lo interpreta el motor Infernix; no es compatible con vLLM, llama.cpp, Ollama ni TGI, lo que limita la portabilidad y el soporte.
- La inferencia depende de un SSD NVMe para la tabla n-gram PLE y de RAM del host suficiente para los 63 GiB de expertos; un disco lento degradara drasticamente el throughput.
- La licencia NVIDIA Open Model License no es una licencia open source estandar; deben revisarse sus terminos para uso comercial, y se anade el aviso de atribucion de Qwen Community License 1.0.
- No hay datos publicados sobre sesgos, tasas de alucinacion ni calidad multilingue del modelo base en la informacion disponible.
- La longitud de contexto oficial no se especifica; las mediciones llegan a 250K tokens, pero no se confirma que ese sea el limite del modelo.
- El rendimiento medido corresponde a una unica maquina y build del motor; no se garantiza reproducibilidad en otro hardware.
- El drafter MTP esta recuantizado respecto al checkpoint de NVIDIA, por lo que la equivalencia bit a bit no cubre la ruta de decodificacion especulativa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/wallawalla47/Qwen3.8-Flash-Next-NVIDIA-NVFP4-Infernix
- Checkpoint base de NVIDIA: https://huggingface.co/nvidia/Qwen3.8-Flash-Next-NVFP4
- Variante Dense8 mas rapida: https://huggingface.co/Wallawalla47/Qwen3.8-Flash-Next-NVIDIA-NVFP4-Dense8-Infernix
- Drafter DFlash2 para Infernix: https://huggingface.co/Wallawalla47/Qwen3.8-Flash-Next-DFlash2-Infernix
- Drafter DFlash2 original de Inco AI: https://huggingface.co/incoai/Qwen3.8-Flash-Next-DFlash2
- Empaquetado FP8 con volumen n-gram BF16: https://huggingface.co/Wallawalla47/Qwen3.8-Flash-Next-FP8-Infernix
- Empaquetado con tabla n-gram NVFP4: https://huggingface.co/Wallawalla47/Qwen3.8-Flash-Next-NVIDIA-FP4-Local-Infernix
- Motor Infernix (repositorio): https://github.com/Wallawalla47/Infernix
- Licencia NVIDIA Open Model: https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-open-model-license/

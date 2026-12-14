# smashmaster/Panda-1-Qwen4-35B-A3B-LoRA-GGUF

## Resumen

Panda-1-Qwen4-35B-A3B-LoRA-GGUF es un repositorio de adaptadores LoRA en formato GGUF para el modelo base Qwen/Qwen4-35B-A3B. No se trata de un modelo completo, sino de una conversion no oficial (realizada por el usuario smashmaster, con conversion y validacion de tensores atribuidas a "dot") de los pesos originales de Panda-1, desarrollados por Bambooed / Panda Models. El proposito es permitir aplicar el ajuste fino de Panda-1 sobre una cuantizacion GGUF de Qwen4-35B-A3B mediante llama.cpp, sin necesidad de fusionar los pesos en un unico fichero de modelo.

El repositorio incluye tres variantes del adaptador (F32, BF16 y Q8_0), empaquetadas para el layout de proyecciones fusionadas de Unsloth y verificadas estructuralmente contra las cuantizaciones UD-IQ4_XS y UD-Q4_K_XL. La validacion realizada es limitada: se comprobo la coherencia de nombres y formas de tensores y se ejecuto una prueba de humo en CPU con llama.cpp b13093 sobre un stub disperso del modelo base, pero no se valido la inferencia completa, la calidad de salida ni la compatibilidad con CUDA.

La relevancia de esta ficha es doble: por un lado, documenta un caso de distribucion de adaptadores LoRA en GGUF para un modelo MoE de gran tamano; por otro, advierte de las limitaciones de una conversion no oficial con validacion parcial. El modelo base Qwen4-35B-A3B no se incluye en el repositorio y sus pesos deben obtenerse por separado, cumpliendo la licencia upstream de Qwen.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre modelo base Qwen/Qwen4-35B-A3B (arquitectura del base no detallada en la informacion disponible) |
| Parametros totales | no disponible (el recuento del nombre "35B-A3B" no esta verificado; no se debe inferir tamano de pesos ni VRAM a partir de el) |
| Parametros activos | no disponible (el sufijo "A3B" sugiere un esquema MoE, pero no se confirma en la informacion) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Adaptadores LoRA en F32, BF16 y Q8_0; pensados para usarse con GGUF del base en UD-IQ4_XS y UD-Q4_K_XL |
| Idiomas soportados | no disponible |
| Licencia | mit-attribution-panda (MIT con atribucion obligatoria de modelo y pesos); el base Qwen4-35B-A3B mantiene su licencia Qwen |
| Formato de pesos | GGUF (adaptadores LoRA); tamano del repo 0.8 GB |

## Arquitectura y entrenamiento

El repositorio no contiene un modelo completo, sino adaptadores LoRA que se aplican sobre Qwen/Qwen4-35B-A3B. La informacion disponible no detalla la arquitectura interna del base (tipo de transformer, atencion, capas MoE, etc.), por lo que no es posible describirla con rigor. Los adaptadores estan empaquetados para el layout de proyecciones fusionadas de Unsloth y fueron validados estructuralmente contra las cuantizaciones UD-IQ4_XS y UD-Q4_K_XL de Unsloth: se comprobaron nombres y formas de tensores, y se ejecuto una prueba de humo en CPU con llama.cpp b13093 usando un stub disperso del base.

No se especifican en la informacion proporcionada los datos de entrenamiento del ajuste Panda-1 (numero de tokens, composicion del dataset, uso de RLHF/DPO u otras tecnicas). La revision upstream citada es `5c80766` del repositorio aicodeking2/panda-1. La validacion realizada no cubre la calidad de salida, la inferencia con el modelo completo ni la compatibilidad con CUDA, por lo que el comportamiento en produccion no esta garantizado por el autor de la conversion.

## Capacidades

- Generacion de texto: el pipeline declarado es text-generation, heredado del modelo base y del ajuste Panda-1.
- Ajuste fino especifico de Panda-1: el adaptador modula el comportamiento del base segun el entrenamiento original de Bambooed / Panda Models (contenido no detallado en la informacion).
- Compatibilidad con llama.cpp: los adaptadores se cargan mediante el flag `--lora` en invocaciones de llama.cpp.
- Multiples precisiones: se ofrecen variantes F32, BF16 y Q8_0 para equilibrar fidelidad y tamano.
- Capacidades del base (razonamiento, codigo, tool calling, multilingue, etc.): no disponibles en la informacion proporcionada; dependen del modelo Qwen4-35B-A3B y no se documentan aqui.

## Casos de uso

- Evaluacion de ajustes finos sobre MoE de gran tamano: aplicar el adaptador sobre un GGUF cuantizado del base permite probar el efecto de Panda-1 sin fusionar pesos ni reentrenar, usando llama.cpp con `--lora`.
- Despliegue en entornos con recursos limitados: al mantener el base en cuantizacion UD-IQ4_XS o UD-Q4_K_XL y el adaptador en Q8_0 (109.9 MiB), se reduce el espacio adicional frente a una fusion completa en F32.
- Investigacion de reproducibilidad: el repositorio incluye hashes SHA-256 de cada adaptador, lo que facilita verificar la integridad de los ficheros en experimentos.
- Pruebas de compatibilidad de layouts: util para desarrolladores que quieran validar el soporte de adaptadores LoRA fusionados en llama.cpp con modelos MoE.
- Prototipado de asistentes especializados: si el ajuste Panda-1 aporta un estilo o dominio concreto, el adaptador permite experimentar con ese comportamiento sobre el base sin reentrenar.
- Auditoria de licencias y atribucion: el caso sirve para estudiar como se aplica una licencia MIT con atribucion obligatoria a derivados y cuantizaciones publicadas en hubs.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor solo reporta una prueba de humo en CPU con llama.cpp b13093 sobre un stub disperso del base, que no mide calidad de salida ni rendimiento real.

## Requisitos de hardware

- VRAM estimada: no disponible. El tamano del repo (0.8 GB) corresponde a los adaptadores, no al modelo base; no se debe inferir VRAM a partir del nombre "35B-A3B".
- GPU recomendadas: no disponibles en la informacion. La validacion reportada es solo en CPU; la compatibilidad con CUDA no fue verificada.
- Consumer GPU: no disponible; depende del modelo base y de su cuantizacion, que no se documentan aqui.
- Opciones de despliegue: llama.cpp con el flag `--lora` apuntando al adaptador elegido y un GGUF compatible del base (probado estructuralmente contra UD-IQ4_XS y UD-Q4_K_XL de Unsloth). Otras herramientas (vLLM, TGI, Ollama) no se mencionan.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Panda-1-Qwen4-35B-A3B-LoRA-GGUF (este repo) | Adaptador LoRA GGUF | no disponible | no disponible | mit-attribution-panda + Qwen | Hugging Face, 0 descargas, 0 likes |
| aicodeking2/panda-1 (upstream) | Pesos completos del ajuste Panda-1 | no disponible | no disponible | mit-attribution-panda + Qwen | Hugging Face |
| Qwen/Qwen4-35B-A3B (base) | Modelo base | no disponible (nombre no verificado) | no disponible | Qwen | Hugging Face |
| unsloth/Qwen4-35B-A3B-GGUF | Cuantizaciones GGUF del base | no disponible | no disponible | Qwen | Hugging Face |

No se dispone de datos de rendimiento para establecer una comparativa cuantitativa con alternativas.

## Limitaciones y advertencias

- Conversion no oficial: el repositorio no lo publica el autor original de Panda-1, sino un tercero; la calidad del empaquetado no esta avalada por Bambooed.
- Validacion parcial: solo se comprobaron nombres y formas de tensores y una prueba de humo en CPU con un stub; no se valido inferencia completa, calidad de salida ni CUDA.
- Layout especifico: los adaptadores estan empaquetados para el layout fusionado de Unsloth y comprobados contra UD-IQ4_XS y UD-Q4_K_XL; otros layouts del base no fueron validados.
- Pesos del base no incluidos: es necesario descargar Qwen4-35B-A3B por separado y cumplir su licencia Qwen, que puede ser mas restrictiva que la del adaptador.
- Licencia con atribucion obligatoria: cualquier producto, API, demo, benchmark, paper, fine-tune, merge, cuantizacion o derivado debe nombrar el modelo Panda usado y enlazar al repositorio oficial y a bambooed.ai, en un lugar visible.
- Sin datos de idiomas, contexto ni benchmarks: no es posible evaluar sesgos, alucinacion o limitaciones linguisticas con la informacion disponible.
- Cero adopcion registrada: 0 descargas y 0 likes en el momento de la consulta, lo que limita la evidencia externa sobre su funcionamiento.
- Fecha de creacion futura (2026-12-14): conviene verificar la vigencia y el estado del repositorio antes de usarlo en produccion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/smashmaster/Panda-1-Qwen4-35B-A3B-LoRA-GGUF
- Modelo original Panda-1: https://huggingface.co/aicodeking2/panda-1
- Revision upstream citada: https://huggingface.co/aicodeking2/panda-1/tree/5c8076646722bac74cc8b2102dad97a77ceb6309
- Web del proyecto: https://bambooed.ai
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Licencia del base: https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/main/LICENSE
- GGUF del base (Unsloth): https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF

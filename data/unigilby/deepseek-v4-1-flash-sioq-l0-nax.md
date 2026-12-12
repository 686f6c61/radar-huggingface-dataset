# unigilby/DeepSeek-V4.1-Flash-SiOQ-L0-nax

## Resumen

DeepSeek-V4.1-Flash-SiOQ-L0-nax es un contenedor de pesos reempaquetado del modelo DeepSeek-V4.1-Flash de DeepSeek, publicado por el usuario unigilby. No se trata de un modelo nuevo ni de un ajuste fino: es un repack "lossless" (sin perdida de bits, KL divergence 0.0000 y 100 % de acuerdo top-1 frente al original) en el formato propietario SIOQ0001 v0.9.0, disenado especificamente para exprimir el hardware Apple M5 Ultra con memoria unificada de 512 GB y unidades tensor de Metal 4.1 NAX. El objetivo es servir el modelo en local sobre Apple Silicon con latencias y throughput competitivos.

El modelo base es un transformer MoE con capacidades de vision (pipeline image-text-to-text), pesos oficiales en FP8 UE8M0 para las capas densas y MXFP4 para los expertos. El repack conserva esa receta de cuantizacion y la reorganiza en 19 shards page-aligned de 16 KiB (286,41 GiB en total, sin ningun archivo .safetensors), permitiendo mmap de copia cero y carga en frio en 6,09 segundos. Se complementa con tablas Engram en NVMe, un drafter especulativo integrado (DSpark) y un adaptador LoRA BF16 opcional servido de forma concurrente.

Su relevancia es acotada pero clara: demuestra que es posible ejecutar un modelo frontera de gran escala en un unico equipo de escritorio Apple con rendimiento util (del orden de 80-108 tok/s en decodificacion greedy) y paridad numerica exacta con el modelo original. Es una pieza de infraestructura orientada a un hardware muy concreto, no un modelo de proposito general para cualquier entorno.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con vision (deepseek_v41); contenedor SIOQ0001 v0.9.0, layout_abi=1 (nax) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 1.048.576 tokens (flag `--context 1048576` en el comando de servicio) |
| Tipos de cuantizacion | FP8 UE8M0 (capas densas) + MXFP4 (expertos); repack lossless L0 sin bits modificados |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | 19 shards `.sioq` (SIOQ0001 v0.9.0, page-aligned 16 KiB); 0 archivos `.safetensors` |

## Arquitectura y entrenamiento

El modelo base DeepSeek-V4.1-Flash es un transformer con mezcla de expertos (MoE) y torre de vision, cuyos pesos oficiales llegan ya cuantizados en FP8 UE8M0 para las capas densas y MXFP4 para los expertos. El repack de unigilby no altera ningun bit: mantiene la receta de cuantizacion original y reorganiza los tensores en un contenedor de copia cero mapeable en memoria, con alineacion de pagina de 16 KiB y un ABI de layout especifico (`nax`) para las unidades tensor de Metal 4.1. El resultado son 286,41 GiB de pesos `.sioq` distribuidos en 19 shards, con un `weights_sha256` publicado para verificacion.

La pila de inferencia (TensorFold, rama `sioq`, binario `tensorfold-dsv41`, escrito en Zig 0.17.0) anade varias innovaciones: kernels nativos Metal 4.1 NAX (`mpp::tensor_ops`), slicing arbitrario de prefijo KV por LCP (longest-common-prefix) con comparacion `memcmp == 0`, cache de dos niveles de tablas Engram en NVMe (188,834 GiB, regenerables localmente), un drafter especulativo integrado llamado DSpark (con `TF_DSV41_DRAFT_TEMP_SCALE=0.8`) que no requiere descarga separada, y soporte de LoRA BF16 concurrente por peticion con un adaptador rank-8 de 17,1 MiB servido en un alias paralelo con solo 8.748 KiB de sobrecarga de GPU. No se dispone de informacion sobre el dataset de entrenamiento, el numero de tokens ni las fases de RLHF/DPO del modelo base en la informacion proporcionada.

## Capacidades

- Generacion de texto y razonamiento conversacional multi-turno, con ventana de contexto de hasta 1.048.576 tokens.
- Procesamiento de vision e imagen-texto (pipeline `image-text-to-text`), con soporte de hasta 16 imagenes por peticion (`--vision-max-images 16`).
- Generacion de codigo (el autor reporta metricas separadas de decodificacion para "Code" y "Chat").
- Decodificacion especulativa integrada (DSpark) para acelerar la generacion sin drafter externo.
- Servicio concurrente multi-stream (`--parallel 4`) con cache de prompt de 8 GiB.
- Adaptador LoRA BF16 concurrente por peticion, con alias de modelo independiente.
- Cache de prefijos KV por LCP para reutilizacion exacta de contexto entre peticiones.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Inferencia local de un modelo frontera en Apple Silicon: el contenedor esta disenado para cargar en 6,09 s y servir a 80-108 tok/s en un M5 Ultra de 512 GB, lo que permite disponer de un modelo de gran escala en un unico equipo de escritorio sin GPU de datacenter.
- Asistentes de codigo con contexto largo: la ventana de 1.048.576 tokens y el slicing KV por LCP permiten mantener repositorios o sesiones de refactorizacion completas en contexto y reutilizar prefijos entre peticiones, reduciendo el coste de prefill.
- Procesamiento de documentos con imagenes: el pipeline image-text-to-text con hasta 16 imagenes por peticion sirve para extraer informacion de capturas, diagramas o paginas escaneadas en un flujo multimodal local.
- Servicio multi-usuario en una sola maquina: con `--parallel 4` y cache de prompt de 8 GiB, el binario agrega 117,10 tok/s en cuatro streams concurrentes, adecuado para un pequeno equipo interno.
- Experimentacion con adaptadores LoRA en caliente: el soporte de LoRA BF16 concurrente con alias independiente y 8.748 KiB de sobrecarga permite comparar el modelo base y una variante ajustada (por ejemplo, el adaptador UNCENSORED) en el mismo servidor sin recargar pesos.
- Investigacion sobre formatos de pesos y kernels: el contenedor SIOQ0001, las tablas Engram en NVMe y el slicing LCP son material de estudio reproducible para quienes trabajan en compresion, mmap de copia cero y aceleracion en Metal.
- Prefill de contextos largos: con 1.529 tok/s en pp16K y 11,57 s para 17.688 tokens, es viable indexar o resumir documentos extensos antes de la generacion.

## Benchmarks y rendimiento

| Metrica | Resultado verificado | Protocolo |
|---|---:|---|
| Decodificacion T=1.0, c=1 (Code / Chat) | 97,75 / 65,04 tok/s | DSpark, beta=0.8, media de 3 semillas |
| Decodificacion greedy T=0, c=1 (Code / Chat) | 107,77 / 80,36 tok/s | Paridad exacta de 0 bytes vs base (108,04 / 80,63 tok/s) |
| Agregado concurrente c=4 (T=0 / T=1.0) | 117,10 / 114,20 tok/s | 4 streams concurrentes |
| Mezcla base+LoRA c=4 | 112,10 tok/s | Base y LoRA simultaneos |
| Decodificacion LoRA concurrente T=0 (Code / Chat) | 110,98 / 68,59 tok/s | Alias `deepseek-v4.1-flash-uncensored`, 8.748 KiB de sobrecarga |
| Prefill en frio pp4K / pp16K | 1.252,0 / 1.529,0 tok/s | 4.404 tok en 3,52 s / 17.688 tok en 11,57 s |
| Carga en frio del modelo | 6,09 s | 287,1 GiB cableados, mmap de copia cero |
| KL divergence / acuerdo top-1 vs upstream | 0,0000 / 100,0 % | Repack lossless L0, 0 bits modificados |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible; las cifras anteriores son de rendimiento de servicio, no de capacidad del modelo.

## Requisitos de hardware

- Memoria: el contenedor mapea 293.695 MiB (unos 287 GiB) de pesos; se necesita un equipo con al menos 512 GB de memoria unificada para servirlo con holgura junto con cache de prompt (8 GiB), tablas Engram y overhead del runtime.
- GPU objetivo: Apple M5 Ultra con memoria unificada de 512 GB y unidades tensor Metal 4.1 NAX. No hay soporte documentado para A100, H100, RTX 4090 ni otras GPU discretas.
- GPU de consumo: no cabe en ninguna GPU de consumo convencional; el formato esta atado a Metal 4.1 y al ABI `nax` del M5 Ultra.
- Almacenamiento: los pesos ocupan 307,53 GB en disco, mas las tablas Engram en NVMe (188,834 GiB) si se usan en local; conviene almacenamiento NVMe rapido por el diseno de cache de dos niveles.
- Despliegue: exclusivamente mediante `tensorfold-dsv41` del repositorio gilby/TensorFold (rama `sioq`), compilado con Zig 0.17.0. No hay soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: carga en frio de 6,09 s, decodificacion de 65-108 tok/s segun temperatura y dominio, agregado de 117 tok/s con 4 streams y prefill de 1.252-1.529 tok/s en pp4K-pp16K.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento de servicio | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-SiOQ-L0-nax | no disponible | 1.048.576 | 80-108 tok/s decode (M5 Ultra) | MIT | Hugging Face, requiere TensorFold |
| deepseek-ai/DeepSeek-V4.1-Flash (base) | no disponible | no disponible | 108,04 / 80,63 tok/s greedy segun el autor | no disponible en la informacion | Hugging Face |
| DeepSeek-V4.1-Flash-1017-engram | no disponible (tablas auxiliares de 188,834 GiB) | no aplica | no aplica (complemento) | no disponible en la informacion | Hugging Face |
| DeepSeek-V4.1-Flash-UNCENSORED-lora | adaptador rank-8 (17,1 MiB) | no aplica | 110,98 / 68,59 tok/s en el alias LoRA | no disponible en la informacion | Hugging Face |

No se dispone de datos para comparar con alternativas de otros fabricantes de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Dependencia total de hardware: solo funciona en Apple M5 Ultra con Metal 4.1 NAX; no es portable a otras GPU ni a CPU.
- Dependencia de software: requiere compilar TensorFold desde la rama `sioq` con Zig 0.17.0 y, opcionalmente, el componente MetalToolchain de Xcode; no hay integracion con stacks de inferencia estandar.
- Formato no estandar: los pesos estan en SIOQ0001, sin archivos `.safetensors`; cualquier herramienta que espere safetensors o GGUF no podra cargarlos.
- Espacio en disco y memoria: 307,53 GB de pesos mas 188,834 GiB de tablas Engram opcionales; el despliegue exige un equipo de gama muy alta.
- Idiomas soportados: no disponible; no se puede confirmar cobertura multilingue.
- Riesgo de alucinacion y sesgos: no hay informacion publicada en la model card sobre evaluaciones de sesgo o robustez; al ser un repack lossless, hereda los del modelo base.
- Adaptador UNCENSORED: el autor ofrece un LoRA que elimina restricciones de contenido; su uso en produccion conlleva riesgos de cumplimiento y de generacion de contenido inapropiado.
- Trazabilidad: el modelo base referencia una revision concreta (`2cba9e42aa026125f3ed06c6d98c1db82f7ca027`); cambios posteriores en el modelo base no estan cubiertos por este repack.
- Madurez: 39 descargas y 0 likes en el momento de la consulta; proyecto de autor individual, sin validacion independiente de las metricas reportadas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/unigilby/DeepSeek-V4.1-Flash-SiOQ-L0-nax
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash
- Tablas Engram complementarias: https://huggingface.co/unigilby/DeepSeek-V4.1-Flash-1017-engram
- Adaptador LoRA opcional: https://huggingface.co/unigilby/DeepSeek-V4.1-Flash-UNCENSORED-lora
- Runtime TensorFold (rama sioq): https://github.com/gilby/TensorFold/tree/sioq

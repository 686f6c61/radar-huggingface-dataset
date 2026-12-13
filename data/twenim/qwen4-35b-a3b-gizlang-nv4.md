# twenim/Qwen4-35B-A3B-Gizlang-NV4

## Resumen

Qwen4-35B-A3B-Gizlang-NV4 es una cuantizacion NVFP4 (4 bits) del modelo multimodal Qwen4-35B-A3B de Alibaba Qwen, empaquetada y distribuida por el usuario twenim. El modelo base es un transformer de tipo Mixture of Experts (MoE) con 35 mil millones de parametros totales y unos 3 mil millones activos por token, disenado para tareas de vision-lenguaje, generacion de texto, razonamiento y tool calling. Esta version concreta emplea el formato propietario NVFP4 de Gizlang y requiere el runtime GizInfer (`@giz/llm`) para su carga, por lo que no es directamente compatible con vLLM, Transformers ni llama.cpp.

La ficha resulta relevante porque ejemplifica una tendencia creciente: cuantizaciones agresivas de modelos MoE de gran tamano pensadas para inferencia local en GPUs de consumo, con decodificacion especulativa integrada (DFlash 2 y MTP nativo) y soporte de contextos largos mediante KV cache configurable. El paquete incluye ademas un mecanismo de proteccion contra fugas de caracteres chinos (`--script-guard`) y APIs compatibles con OpenAI, Anthropic y MCP.

Conviene senalar una discrepancia importante: la model card declara 35B parametros totales, pero los pesos safetensors reales suman 20.212.075.520 parametros (20,2B), lo que sugiere que la cuantizacion o el empaquetado altera el recuento efectivo o que la cifra de 35B corresponde al modelo base sin cuantizar. El repositorio ocupa 34,1 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE), transformer multimodal vision-lenguaje |
| Parametros totales | 35B segun model card; 20.212.075.520 segun safetensors |
| Parametros activos | 3B por token |
| Longitud de contexto | Hasta 262K (segun model card, en H100); configurable por `--context` |
| Tipos de cuantizacion | NVFP4 (4 bits), con KV cache seleccionable `16\|8\|4\|2\|nv4` |
| Idiomas soportados | en, zh, ko, ja, multilingual (segun tags) |
| Licencia | Apache-2.0 (pesos); `@giz/llm` propietario con licencia gratuita |
| Formato de pesos | safetensors pre-empaquetados en NVFP4 para GizInfer |
| Tamano del repositorio | 34,1 GB (31,8 GiB) |
| Libreria requerida | gizlang / GizInfer (`@giz/llm`) |
| Pipeline | image-text-to-text |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer MoE con 35B parametros totales y 3B activos por token, lo que reduce el coste computacional por token manteniendo una capacidad de representacion elevada. Incorpora una torre de vision para entradas de imagen y video multifotograma, y soporta tool calling y razonamiento multi-paso. La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO; esos datos no estan disponibles en la informacion proporcionada.

La innovacion principal de este empaquetado es la cuantizacion NVFP4 pre-convertida, que evita al usuario cualquier paso de conversion, junto con la decodificacion especulativa integrada: incluye DFlash 2 (396 MB) por defecto y el MTP nativo de Qwen4 (503 MB, activable con `--draft mtp`), ademas de modo autoregresivo puro (`--drafts 0`) y drafting por recall de contexto. Gestiona automaticamente la memoria VRAM/RAM entre GPUs NVIDIA CUDA, AMD ROCm/HIP, Apple Silicon Metal y CPU, con un pool KV paginado compartido y reutilizacion de prefix-cache en RAM y disco.

## Capacidades

- Generacion de texto y razonamiento con modo thinking (etiquetas think), activable con `--think=medium`.
- Comprension de imagenes y video multifotograma bajo demanda.
- Tool calling y function calling, con endpoints compatibles con OpenAI y Anthropic (Claude Code).
- Soporte de agentes y razonamiento multi-paso mediante MCP.
- Capacidades multilingues en ingles, chino, coreano y japones.
- Decodificacion especulativa con DFlash 2 y MTP nativo para acelerar la generacion.
- Proteccion contra fugas de caracteres chinos (`--script-guard`, activada por defecto).
- Contexto largo con KV cache configurable y prefix-cache reutilizable.
- API compatible con OpenAI (`/v1/models` con reporte de capacidades) y consola local `/monitor`.
- Ejecucion sin telemetria y verificable offline.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto largo gracias a su ventana configurable de hasta 262K tokens y a la reutilizacion de prefix-cache, lo que abarata el coste de prompts repetidos en sesiones largas.
- Generacion de codigo en produccion: el soporte de tool calling y los endpoints compatibles con OpenAI permiten integrarlo en pipelines de CI/CD o asistentes de IDE que invocan funciones externas.
- Asistencia multimodal en dispositivos: con la torre de vision puede procesar capturas de pantalla, documentos escaneados o fotogramas de video en local, sin enviar datos a la nube, gracias a la ejecucion offline y sin telemetria.
- Agentes autonomos con MCP: la compatibilidad con el protocolo MCP y Anthropic permite construir agentes que encadenan herramientas y pasos de razonamiento sobre una unica instancia local.
- Despliegue en estaciones de trabajo con GPU de consumo: las presets para RTX 4090 (24 GB), RTX 4070 Ti SUPER (16 GB) y hasta RTX 4060 Laptop (8 GB) permiten servir el modelo en hardware asequible con KV de 4 u 8 bits.
- Servicio multiusuario de baja latencia: con `--slots 64 --kv 8` en una RTX 5090 la model card reporta hasta 9.170 tok/s a 32x concurrencia, adecuado para prototipos de chat internos.
- Traduccion y generacion multilingue: el soporte de en, zh, ko y ja con proteccion contra fugas de caracteres chinos lo hace util para productos que mezclan idiomas en una misma interfaz.

## Benchmarks y rendimiento

La model card reporta datos de velocidad medidos con GizBench, no de calidad en tareas estandar (MMLU, HumanEval, GSM8K no estan disponibles).

| Metrica | Valor | Hardware |
|---|---|---|
| Throughput individual | 114,5 tok/s | RTX 4060 Laptop 8 GB |
| Throughput individual | 439,1 tok/s | RTX 5090 |
| Throughput a 32x concurrencia | 9.170 tok/s | RTX 5090 |
| NIAH 77K (warm) | 251 ms | no especificado |
| Contexto maximo verificado | 262K | H100 |
| Fugas de caracteres chinos | 6/11 → 0/11 | Radeon 8060S, NVFP4 |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- RAM del sistema: 32 GB o mas para cargar el paquete completo de 34,15 GB.
- VRAM estimada: desde 8 GB (RTX 4060 Laptop, con `--context 8192 --kv 4 --rows 512 --reserve 0`) hasta 32 GB o mas en configuraciones multi-GPU.
- GPUs recomendadas por preset: RTX 5090 (32 GB), RTX 4090 (24 GB), RTX 4070 Ti SUPER y RTX 5080 (16 GB), RTX 4060 Laptop (8 GB), AMD Strix Halo (ROCm UMA), Apple Silicon M4 Pro 48 GB (Metal), y multi-GPU con `--device gpu:0,1`.
- Cabe en GPU de consumo: si, desde una RTX 4060 Laptop de 8 GB con ajustes reducidos de contexto y KV.
- Opciones de despliegue: exclusivamente GizInfer via `giz serve`; no es compatible con vLLM, Transformers ni llama.cpp. Incluye consola web local `/monitor` y chat de terminal `giz ai chat`.
- Latencia y throughput: segun la model card, de 114,5 tok/s en portatil de 8 GB a 439,1 tok/s en RTX 5090, y hasta 9.170 tok/s a 32x concurrencia.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de calidad del modelo base Qwen4-35B-A3B en la informacion proporcionada, por lo que la comparativa se limita a caracteristicas estructurales.

| Modelo | Parametros | Contexto | Formato | Licencia | Runtime |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Gizlang-NV4 | 35B (3B activos) | hasta 262K | NVFP4 safetensors | Apache-2.0 | GizInfer (propietario) |
| Qwen4-35B-A3B (base) | 35B (3B activos) | no disponible | safetensors BF16 | Apache-2.0 | Transformers, vLLM, etc. |
| Qwen3.5-9B-Gizlang-Q4 | 9B | no disponible | Q4 (7,43 GB) | Apache-2.0 | GizInfer |

La diferencia clave frente al modelo base es el formato NVFP4 y el runtime cerrado, que sacrifican portabilidad a cambio de menor huella de memoria y decodificacion especulativa integrada. Frente a la variante de 9B del mismo ecosistema, esta version ofrece mayor capacidad a cambio de mas RAM y VRAM.

## Limitaciones y advertencias

- Incompatibilidad de runtime: los pesos no se cargan en vLLM, Transformers ni llama.cpp; dependen de GizInfer (`@giz/llm`), que es de codigo cerrado.
- Discrepancia de parametros: la model card indica 35B pero los safetensors suman 20,2B; conviene verificar el comportamiento real antes de dimensionar el hardware.
- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad factual ni de tasas de alucinacion.
- Sesgos conocidos: no documentados en la informacion disponible.
- Fugas de caracteres chinos: el problema existe en el modelo base y se mitiga con `--script-guard`, pero la propia model card lo presenta como un parche de comportamiento, no como una correccion del modelo.
- Idiomas: la cobertura declarada se limita a en, zh, ko y ja; el rendimiento en castellano no esta verificado.
- Licencia: los pesos son Apache-2.0, pero el runtime `@giz/llm` es propietario con licencia gratuita solo para las versiones actuales; revisar los terminos antes de uso comercial a largo plazo.
- Datos de entrenamiento no disponibles: no se puede evaluar la composicion del dataset ni posibles sesgos de origen.
- Requisito de RAM: menos de 32 GB de RAM obliga a usar una variante menor del mismo ecosistema.

## Enlaces

- Hugging Face: https://huggingface.co/twenim/Qwen4-35B-A3B-Gizlang-NV4
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio Gizlang: https://github.com/gizai/gizlang
- GizInfer: https://gizstack.com/inference
- GizBench del modelo: https://bench.gizstack.com/models/qwen4-35b-a3b
- Licencia GizInfer: https://gizstack.com/license#gizinfer
- Instalacion: https://gizstack.com/install
- Paquetes: https://gizstack.com/packages
- Releases: https://github.com/gizai/gizlang/releases/latest
- Demo en video: https://youtu.be/SxB13uQ-HUg
- Variante menor: https://huggingface.co/gizai/Qwen3.5-9B-Gizlang-Q4

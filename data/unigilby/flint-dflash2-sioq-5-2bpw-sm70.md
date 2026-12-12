# unigilby/Flint-DFlash2-SiOQ-5.2bpw-sm70

## Resumen

Flint-DFlash2-SiOQ-5.2bpw-sm70 es un drafter especulativo cuantizado, derivado de `incoai/Flint-DFlash2`, empaquetado por el usuario unigilby en el formato propietario SiOQ (Silicon-Optimized Quantization) v0.8.0. No se trata de un modelo generativo autonomo, sino de un modelo auxiliar de decodificacion especulativa disenado para acelerar la inferencia de un modelo objetivo concreto: `unigilby/Flint-1.1-SiOQ-L0-sm70` (basado en `RecursiveSI/flint-v1.1`). El paquete esta atado criptograficamente al objetivo mediante el hash `drafter_target_sha256`, lo que impide su uso con cualquier otro modelo.

El modelo esta optimizado exclusivamente para GPUs NVIDIA Tesla V100-PCIE-32GB (arquitectura Volta, `sm_70`), una generacion sin soporte nativo de NVFP4 ni de las instrucciones tensor core modernas. Precisamente por ello el formato SiOQ emplea empaquetado mixto de precision y kernels especificos por ISA, con el objetivo de maximizar el ancho de banda de memoria efectivo en hardware legacy. El contenedor ocupa 250,22 MiB, contiene 67 tensores a 5,21 bits por peso y no incluye ficheros `.safetensors` convencionales.

Su relevancia es acotada pero muy especifica: permite obtener una aceleracion medible de decodificacion especulativa (hasta +37,4 % en tok/s en configuracion TP1 con `T=0`) sobre un stack V100 que de otro modo quedaria fuera del ecosistema de optimizacion actual. La licencia es Apache 2.0 y la libreria de carga es `tensorfold`, no estandar de Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Drafter de decodificacion especulativa (DFlash2); arquitectura interna del transformer base no disponible |
| Parametros totales | no disponible (contenedor de 250,22 MiB a 5,21 bpw, 67 tensores) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible para el drafter; el servidor de referencia se lanza con `--ctx 262144` sobre el modelo objetivo |
| Tipos de cuantizacion | SiOQ v0.8.0, mixed-precision, 5,21 bpw, empaquetado NVFP4 con `layout_abi=NV_SM70` |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Contenedor unico `SIOQ0001` v0.8.0 (`flint-dflash2.sioq`, mmap zero-copy, page-aligned 4 KiB); sin `.safetensors` |
| Modelo base | incoai/Flint-DFlash2 (rev `39b0a7f7a12a14461b9eac8d90a9fcec24168889`) |
| Modelo objetivo | unigilby/Flint-1.1-SiOQ-L0-sm70 (RecursiveSI/flint-v1.1) |
| Hardware objetivo | 1x o 2x NVIDIA Tesla V100-PCIE-32GB (`sm_70`, Volta) |
| Libreria de carga | tensorfold (`engines/flint_sioq`) |
| Atado criptografico | `drafter_target_sha256 = 0fb0b36dc3792a535aa938a23b2e53a0fa5e7fd2858ac105c01295517e3a1718` |

## Arquitectura y entrenamiento

La informacion disponible no describe la arquitectura interna del transformer subyacente de Flint-DFlash2 (numero de capas, dimensiones, atencion, etc.). Lo que si se documenta es su rol funcional: es un drafter de decodificacion especulativa, es decir, un modelo pequeno que propone tokens candidatos que el modelo objetivo verifica en paralelo. El drafter se ha cuantizado desde `incoai/Flint-DFlash2` a 5,21 bits por peso con la receta SiOQ, que combina precisiones mixtas y empaquetado orientado al ancho de banda de memoria de la generacion Volta.

El detalle tecnico mas relevante es el mecanismo de vinculacion: el drafter esta atado mediante SHA-256 al hash de pesos exacto del modelo objetivo `Flint-1.1-SiOQ-L0-sm70`, de modo que el stack de inferencia rechaza cualquier emparejamiento distinto. Esto garantiza coherencia numerica entre propuestas y verificacion, algo critico en decodificacion especulativa. No se dispone de informacion sobre el dataset de entrenamiento del drafter original, numero de tokens, ni si hubo RLHF o DPO.

## Capacidades

- Decodificacion especulativa: propone tokens candidatos para acelerar la generacion del modelo objetivo `Flint-1.1-SiOQ-L0-sm70`.
- Verificacion gramatical: el servidor de referencia activa `FLINT_GRAMMAR_VERIFY=1`, lo que sugiere soporte de verificacion con gramaticas restringidas durante el proceso especulativo.
- Recorte de vocabulario: parametro `FLINT_DFLASH_TRIM_VOCAB=65536` para limitar el espacio de candidatos del drafter.
- Modo adaptativo: el drafter admite configuracion `VM=6` y variante adaptativa segun los datos de rendimiento.
- Gestion de KV cache: modo `FLINT_KV_MODE=1` en el servidor de referencia.
- Concurrencia: soporta hasta 4 asientos concurrentes (`--seats 4`) con suma agregada de throughput.
- No es un modelo de proposito general: no genera texto de forma autonoma, no soporta tool calling por si mismo ni vision, audio o agentes. Todas esas capacidades corresponderian al modelo objetivo.

## Casos de uso

- Aceleracion de inferencia en infraestructura V100 existente: el caso principal. Organizaciones con Tesla V100-PCIE-32GB que quieran aumentar el throughput de `RecursiveSI/flint-v1.1` sin migrar de hardware; el drafter eleva la decodificacion codigo de 160,7 a 220,8 tok/s en TP1 con `T=0`.
- Servicio de generacion de codigo de baja latencia: con 176,2 tok/s en decodificacion de codigo a `T=1.0` en TP1, es adecuado para autocompletado o generacion asistida en IDE donde la latencia por token es critica.
- Despliegue en dos V100 con TP2: para cargas que requieran mayor prefill (4.865 tok/s en `pp2K`), el emparejamiento TP2 ofrece 170,0 tok/s en codigo y 150,1 tok/s en chat.
- Servicio conversacional multi-turno: el servidor de referencia se lanza con `--ctx 262144` y `--seats 4`, permitiendo atender conversaciones concurrentes con contexto largo sobre el modelo objetivo.
- Pipelines de evaluacion de calidad: el stack incluye `quality_suite.py` de 228 items, util para validar que la aceleracion especulativa no degrada la fidelidad del objetivo (150/228, 65,8 %).
- Investigacion en decodificacion especulativa sobre hardware legacy: el formato SiOQ y los kernels `sm_70` sirven como banco de pruebas para estudiar el equilibrio entre ancho de banda, precision y velocidad en Volta.

## Benchmarks y rendimiento

Datos verificados del autor emparejando con `Flint-1.1-SiOQ-L0-sm70` en V100-PCIE-32GB a 200 W:

| Metrica | TP1 (1x V100) | TP2 (2x V100) |
|---|---:|---:|
| Decodificacion `T=1.0` `c=1` codigo (tok/s) | 176,2 | 170,0 |
| Decodificacion `T=1.0` `c=1` chat (tok/s) | 142,7 | 150,1 |
| Greedy `T=0` codigo, plano (tok/s) | 160,7 | 181,5 |
| Greedy `T=0` codigo, `VM=6` (tok/s) | 220,8 | 206,3 |
| Greedy `T=0` codigo, adaptativo (tok/s) | 162,2 | 179,7 |
| Suma concurrente `c=4` (tok/s) | 365,5 | 378,7 |
| Prefill frio `pp2K` (tok/s) | 4.398 | 4.865 |
| Prefill frio `pp8K` (tok/s) | 3.704 | 4.340 |
| `quality_suite.py` (228 items) | 150/228 (65,8 %) | 150/228 (65,8 %) |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible, ya que el modelo es un drafter y no un generador autonomo.

## Requisitos de hardware

- VRAM: el contenedor pesa 250,22 MiB, pero debe residir junto al modelo objetivo en la misma GPU o GPUs; la VRAM total depende del objetivo, no del drafter.
- GPU objetivo: exclusivamente NVIDIA Tesla V100-PCIE-32GB (`sm_70`). No hay soporte documentado para Ampere, Hopper, Ada ni consumer.
- No cabe ni funciona en GPUs consumer (RTX 4090, etc.): el `layout_abi=NV_SM70` y los kernels estan compilados para Volta.
- Configuraciones: 1x V100 (TP1) o 2x V100 (TP2).
- Despliegue: servidor `flint_openai_server.py` del repositorio `gilby/TensorFold` (rama `sioq`), con libreria `libflint_sioq_sm70.so`. No compatible con vLLM, llama.cpp, Ollama ni TGI.
- Consumo: benchmarks medidos a 200 W por GPU.
- Throughput: ver tabla de benchmarks; la aceleracion especulativa maxima es +37,4 % (TP1, `T=0`, `VM=6`).

## Comparativa con modelos similares

No disponible. Los drafters de decodificacion especulativa estan atados a un modelo objetivo concreto y a un formato propietario (SiOQ), por lo que no existen alternativas directamente comparables en el ecosistema estandar. Como referencia de categoria, se podrian citar drafters genericos como EAGLE o Medusa, pero no se dispone de datos de rendimiento de estos sobre V100 con este objetivo para una comparacion rigurosa.

## Limitaciones y advertencias

- Dependencia estricta del objetivo: el hash `drafter_target_sha256` solo coincide con `unigilby/Flint-1.1-SiOQ-L0-sm70`; cualquier otro objetivo sera rechazado.
- Hardware cerrado: solo funciona en V100 (`sm_70`). No hay portabilidad a otras arquitecturas sin recompilar y recuantizar.
- Ecosistema no estandar: requiere la libreria `tensorfold` y el servidor propio; no es compatible con herramientas de inferencia convencionales.
- No es un modelo autonomo: no debe evaluarse como generador de texto; su calidad depende del objetivo.
- Calidad limitada del stack: el `quality_suite.py` reporta 150/228 (65,8 %), lo que indica margen de mejora en fidelidad.
- Sin datos de sesgo ni alucinacion propios: al no generar de forma autonoma, estos riesgos recaen en el modelo objetivo.
- Idiomas: no disponibles; dependen del objetivo.
- Licencia Apache 2.0 permite uso comercial, pero la viabilidad practica queda restringida por el hardware y el formato.
- Modelo con 0 descargas y 0 likes en el momento de la ficha: madurez y soporte comunitario limitados.

## Enlaces

- Hugging Face (este modelo): https://huggingface.co/unigilby/Flint-DFlash2-SiOQ-5.2bpw-sm70
- Modelo base: https://huggingface.co/incoai/Flint-DFlash2
- Modelo objetivo: https://huggingface.co/unigilby/Flint-1.1-SiOQ-L0-sm70
- Modelo objetivo original: https://huggingface.co/RecursiveSI/flint-v1.1
- Repositorio TensorFold (rama sioq): https://github.com/gilby/TensorFold/tree/sioq

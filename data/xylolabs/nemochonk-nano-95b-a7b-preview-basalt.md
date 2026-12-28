# Xylolabs/NemoChonk-Nano-95B-A7B-Preview-Basalt

## Resumen

NemoChonk-Nano-95B-A7B-Preview-Basalt es un paquete de cuantizacion en formato Basalt preparado por Xylolabs para GPUs NVIDIA Blackwell, derivado del modelo base mistralai/NemoChonk-Nano-95B-A7B-Preview (Mistral 5 Nano Preview, familia NemoChonk). El modelo original es un mixture-of-experts (MoE) de 95,2 B de parametros totales y 6,7 B activos, con ventana de contexto de 1 M de tokens y modalidad texto+imagen de entrada / texto de salida. El paquete Basalt pesa 59,2 GB y usa cuantizacion MXFP4/MXFP8 pensada para GPU Blackwell (64 GB+ de VRAM o memoria unificada).

La relevancia de esta variante es el equilibrio entre calidad numerica y capacidad de streaming: frente a la cuantizacion de referencia `jesdga/Mistral-5-Nano-Basalt` (RTN MXFP8), la version Basalt de Xylolabs reduce la divergencia KL media de 0,0075 a 0,0036 y mejora la coincidencia top-1 de 96,1 % a 97,5 % respecto al checkpoint original MXFP4 + BF16, segun mediciones sobre H200. El repositorio acumula 17.534 descargas desde su publicacion el 20 de diciembre de 2026.

Esto lo convierte en una opcion interesante para quien quiera desplegar el modelo en una unica GPU H100/H200 o Blackwell con memoria de 64 GB o mas, manteniendo el contexto de 1 M de tokens para documentos largos y flujos agente multi-paso, bajo la licencia Mistral 5 Ecosystem Open-Weight License.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | mixture-of-experts (MoE), derivada de Mistral 5 Nano Preview; texto+imagen a texto |
| Parametros totales | 95,2 B (modelo base); ~59,2 GB en repo cuantizado |
| Parametros activos | 6,7 B |
| Longitud de contexto | 1 M de tokens |
| Tipos de cuantizacion | MXFP4 y MXFP8; el repo incluye un fichero MXFP4 `.basalt` |
| Idiomas soportados | ~50 lenguas (segun la model card del modelo base) |
| Licencia | Mistral 5 Ecosystem Open-Weight License (`license_name: mistral-5-ecosystem-open-weight-license`, `license: other`) |
| Formato de pesos | Basalt (`.basalt`); precision upstream MXFP4 en el checkpoint de referencia |
| Tokenizer | n4-v6, ~262 000 entradas |
| Modo de razonamiento | Por esfuerzo: bajo / alto (por defecto) / maximo |
| Sampling recomendado | temperature 1.0, top_p 1.0, min_p 0.005 |
| Libreria | `basalt` |
| Tamano del repo | 59,2 GB |

## Arquitectura y entrenamiento

El modelo base Mistral 5 Nano Preview es un transformer de tipo mixture-of-experts con 95,2 B de parametros totales y 6,7 B activos por token. Segun la model card, es el primer modelo preentrenado conjuntamente por Mistral y NVIDIA a traves de la Nemotron Coalition. Soporta entrada de texto e imagen y salida de texto, con un tokenizer n4-v6 de aproximadamente 262 000 tokens y una ventana de contexto de 1 M de tokens. La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases especificas de RLHF o DPO.

El paquete Basalt de Xylolabs no modifica el modelo base; lo recuantiza a MXFP4/MXFP8 para ejecucion en GPUs Blackwell mediante la libreria `basalt`. La cuantizacion parece ir mas alla de RTN (round-to-nearest) simple, a juzgar por la mejora en KL y top-1 frente al baseline RTN MXFP8 publicado por `jesdga`, pero la model card de Xylolabs no describe en detalle el algoritmo de cuantizacion. Se indica que el checkpoint de referencia presenta precision MXFP4 y que la evaluacion de fidelidad se hace contra el checkpoint upstream MXFP4 + BF16 en H200.

## Capacidades

- Generacion de texto y conversacion multi-turno.
- Razonamiento con nivel de esfuerzo configurable: bajo, alto (por defecto) y maximo, ajustable por peticion.
- Entrada multimodal: acepta imagenes junto con texto y genera texto (pipeline `image-text-to-text`).
- Soporte para flujos agente y multi-paso: la model card menciona explicitamente flujos agenticos, decomposicion de tareas en pasos y definicion de herramientas a invocar.
- Capacidades multilingues en torno a 50 idiomas.
- Ventana de 1 M de tokens para documentos largos y sesiones agente extendidas.
- Decodificacion especulativa en el servidor `basalt` (se puede desactivar con `--spec 0` para decodificacion plana).
- Ajuste fino local (fine-tuning) posible segun la model card del modelo base.

## Casos de uso

- Atencion al cliente automatizada: la ventana de 1 M de tokens permite mantener historiales largos y contexto de multiples interacciones sin truncar; los 6,7 B activos mantienen el coste por token bajo en volumen alto.
- Generacion de codigo asistida por agente: con esfuerzo de razonamiento alto o maximo y soporte de paso multi-paso, el modelo puede encadenar lectura de repositorio, edicion de ficheros y ejecucion de herramientas en pipelines de desarrollo.
- Analisis de documentos extensos: informes, libros tecnicos o expedientes de hasta 1 M de tokens procesables en una sola ventana, sin segmentacion y reinyeccion manual.
- Resumen y extraccion de informacion de PDFs con tablas e imagenes: la entrada multimodal permite pasar paginas renderizadas y obtener texto estructurado junto a datos textuales.
- Copiloto de vision en aplicaciones de escritorio: lectura de capturas de pantalla y generacion de acciones descritas; la cuantizacion MXFP4 facilita ejecutarlo en una unica GPU con 64 GB+.
- Traduccion y localizacion automatica entre ~50 idiomas: util en entornos multilingues con volumen alto donde el coste de un modelo frontier clasico seria prohibitivo.
- Investigacion y ajuste fino local: con 95,2 B totales y 6,7 B activos, investigadores pueden ajustar adaptadores o cuantizaciones sobre una sola H100/H200.
- Sesiones agenticas largas de automatizacion (por ejemplo, agentes de escritorio o navegacion): el contexto de 1 M tokens y el control de esfuerzo de razonamiento permiten mantener estado entre pasos.

## Benchmarks y rendimiento

Fidelidad de la cuantizacion basada en divergencia KL y coincidencia top-1 contra el checkpoint upstream MXFP4 + BF16 en NVIDIA H200, segun la model card de Xylolabs:

| Cuantizacion | Tamano | Wiki KL | Chat KL | Held KL | KL media | Top-1 |
|---|---:|---:|---:|---:|---:|---:|
| Xylolabs Basalt | 59,21 GB | 0,0035 | 0,0026 | 0,0049 | 0,0036 | 97,5 % |
| `jesdga/Mistral-5-Nano-Basalt` (RTN MXFP8) | 59,21 GB | 0,0070 | 0,0053 | 0,0102 | 0,0075 | 96,1 % |

Benchmarks publicados por Mistral para el modelo base (Mistral 5 Nano Preview en esfuerzo Max, indice Artificial Analysis Intelligence Index v5.0.2):

| Benchmark | Mistral 5 Nano Preview (Max)<br>95,2 B totales, 6,7 B activos | Inkling 2 Small<br>594 B totales, 17 B activos | Qwen4 35B A3B (xhigh)<br>35 B totales, 3 B activos | Qwen3.8-Flash-Next<br>125 B totales, 6 B activos |
|---|---:|---:|---:|---:|
| Intelligence Index total | 35,7 | 30,7 | 24,7 | 28,2 |
| AA-Briefcase v1.1 | 54,6 | 51,4 | 49,4 | 53,2 |
| AutomationBench-AA | 70,2 | 45,6 | 57,9 | 55,9 |
| GDP.pdf | 23,6 | 25,2 | 15,6 | 15,6 |
| FrontierCode 2.0-AA | 28,2 | 25,4 | 16,1 | 27,1 |
| Terminal-Bench 4.1 | 32,8 | 13,6 | 21,2 | 24,2 |

La model card enlaza un fichero BENCHMARKS.md adicional cuyos datos completos no se incluyen en la informacion proporcionada. No se han publicado metricas de latencia o throughput en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: la model card recomienda 64 GB+ de VRAM o memoria unificada en NVIDIA Blackwell para ejecutar el paquete MXFP4 de 59,2 GB; el modelo base se indica como apto para una sola H100 o H200 (precision FP8).
- GPU recomendadas: NVIDIA H100, H200 (modelo base) y GPUs Blackwell con 64 GB o mas (para el paquete Basalt). La model card exige explicitamente hardware Blackwell para ejecutar el `.basalt`.
- Consumer GPU: no cabe en GPUs consumer tipicas (24 GB o 48 GB), segun el requisito de 64 GB+ de VRAM o memoria unificada.
- Despliegue: el paquete usa la libreria `basalt` con subcomandos `basalt serve` y opcionales `--vision dynamic` y `--spec 0` (decodificacion especulativa vs plana). No se indica soporte para vLLM, llama.cpp, Ollama o TGI en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Fortaleza | Disponibilidad |
|---|---|---|---|---|---|
| Mistral 5 Nano Preview (NemoChonk 95B) | 95,2 B totales / 6,7 B activos | 1 M tokens | Mistral 5 Ecosystem Open-Weight License | Referencia base, multimodal texto+imagen | Hugging Face, HF Mistral |
| Inkling 2 Small | 594 B totales / 17 B activos | no disponible | no disponible | Mayor en GDP.pdf (25,2) pero inferior en tareas agenticas y codigo | no disponible |
| Qwen4 35B A3B (xhigh) | 35 B totales / 3 B activos | no disponible | no disponible | Menor huella computacional | no disponible |
| Qwen3.8-Flash-Next | 125 B totales / 6 B activos | no disponible | no disponible | Compite en FrontierCode 2.0-AA (27,1) y AA-Briefcase (53,2) | no disponible |

Frente a `jesdga/Mistral-5-Nano-Basalt` (RTN MXFP8), el paquete Basalt de Xylolabs es de igual tamano (59,21 GB) pero reduce a la mitad la divergencia KL media (0,0036 frente a 0,0075) y aumenta la coincidencia top-1 en 1,4 puntos.

## Limitaciones y advertencias

- El paquete Basalt esta atado a GPUs NVIDIA Blackwell; no se anuncia portabilidad a hardware Hopper o consumer.
- El modelo base no esta disenado para diagnostico medico, asesoramiento legal u otras decisiones de alto riesgo sin revision humana; probable riesgo de alucinacion al operar en modo agente sin supervisar.
- La licencia es la Mistral 5 Ecosystem Open-Weight License (`license: other`); conviene revisar el fichero LICENSE.md y NOTICE para saber que uso comercial se permite y que obligations de redistribucion se aplican antes de desplegar en produccion.
- Aunque la model card declara ~50 idiomas para el modelo base, no se han publicado evaluaciones por idioma; el castellano debe evaluarse empiricamente antes de ponerlo en produccion.
- El modelo base es del tipo Mixture-of-Experts, lo que anade complejidad de despliegue y hace que el rendimiento dependa significativamente del batching y del scheduler.
- La model card recuerda que el checkpoint esta cuantizado (MXFP4/MXFP8); aunque la divergencia KL es baja (0,0036 en medios), no es cero y conviene validar casos criticos contra el BF16 original.
- Los benchmarks publicados corresponden al modelo base en esfuerzo Max; no hay datos independientes para la cuantizacion Basalt concreto en tareas downstream como codigo o agentes.
- No se informa de throughput ni de la latencia con decodificacion especulativa activada o desactivada.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/NemoChonk-Nano-95B-A7B-Preview-Basalt
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Guia Model Zoo: https://modelzoo.xylolabs.com/m/nemochonk-nano-95b-a7b-preview-basalt/
- Repositorio basalt: https://github.com/jesdga95/basalt
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks: https://huggingface.co/Xylolabs/NemoChonk-Nano-95B-A7B-Preview-Basalt/blob/main/BENCHMARKS.md
- Licencia: https://huggingface.co/Xylolabs/NemoChonk-Nano-95B-A7B-Preview-Basalt/blob/main/LICENSE.md
- Perfil de Mistral en Hugging Face: https://huggingface.co/mistralai

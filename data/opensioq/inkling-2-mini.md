# OpenSiOQ/Inkling-2-Mini

## Resumen

OpenSiOQ/Inkling-2-Mini es una redistribución cuantizada y empaquetada del modelo base `thinkingmachines/Inkling-2-Mini`, publicada por el usuario OpenSiOQ bajo el formato propietario SIOQ (versión 0.9.3) con contenedores canónicos alineados a 16 KiB (`layout_abi = 16`). El paquete se distribuye en dos carpetas: `L0/`, que contiene los pesos en formato lossless SIOQ (18,8 GiB, sin ficheros `.safetensors` e incluyendo `mtp.sioq`), y `DFlash2-L0/`, un borrador especulativo DFlash2 lossless de 945 MiB pensado para emparejarse con el paquete principal.

La relevancia de esta ficha radica en que el artefacto no es un modelo entrenado desde cero, sino una release de inferencia optimizada para hardware Volta (`sm_70`) y CUDA, servida mediante el runtime `gilby/TensorFold` (rama `sioq`). El autor reporta métricas de rendimiento en V100 (43,0 tok/s en código, 94,4 tok/s con 2× DP, 186/228 en una evaluación no especificada y 3/3 en NIAH a 55,7K). La información disponible sobre arquitectura, parámetros, contexto o datos de entrenamiento del modelo base es muy limitada, por lo que numerosos campos de esta ficha quedan marcados como "no disponible".

El modelo se publica con licencia Apache 2.0 y un tamaño de repositorio de 21,2 GB. No consta pipeline declarado, idiomas soportados ni descargas o likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base `thinkingmachines/Inkling-2-Mini`; el paquete incluye un módulo `mtp.sioq`, presumiblemente multi-token prediction, sin detalles) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (se reporta una prueba NIAH a 55,7K tokens con resultado 3/3) |
| Tipos de cuantizacion | SIOQ v0.9.3 lossless (`L0`); se anuncia un pack futuro `CPT-I8/` v0.9.5 para Apple Silicon |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Contenedores SIOQ (`SIOQ0001`, `layout_abi = 16`, alineación 16 KiB); sin ficheros `.safetensors`; incluye `mtp.sioq` y un drafter DFlash2 en `DFlash2-L0/` |
| Tamano del repositorio | 21,2 GB (L0: 18,8 GiB; DFlash2-L0: 945 MiB) |
| Modelo base | `thinkingmachines/Inkling-2-Mini` |
| Runtime de inferencia | `gilby/TensorFold` (rama `sioq`) |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura interna del modelo base `thinkingmachines/Inkling-2-Mini`: no se especifica si es un transformer denso, un MoE, un modelo híbrido o basado en SSM, ni el número de capas, cabezas de atención o dimensión oculta. Tampoco se documenta el corpus de entrenamiento, el número de tokens, la composición del dataset ni si se aplicaron técnicas de alineamiento como RLHF, DPO o similares.

Lo que sí documenta la model card es el empaquetado de inferencia: contenedores SIOQ canónicos con alineación de 16 KiB (`layout_abi = 16`), un módulo `mtp.sioq` (probablemente multi-token prediction, aunque no se detalla) y un drafter especulativo DFlash2 lossless de 945 MiB pensado para decodificación especulativa emparejada con el paquete `L0/`. El runtime declarado es `gilby/TensorFold` en su rama `sioq`, con soporte explícito para Volta (`sm_70`) y CUDA. Se anuncia además un pack futuro `CPT-I8/` v0.9.5 orientado a Apple Silicon y ejecución cross-silicon, aún no publicado en el repositorio.

## Capacidades

- Generación de texto autoregresiva mediante el runtime TensorFold sobre contenedores SIOQ.
- Decodificación especulativa mediante el drafter DFlash2 incluido en `DFlash2-L0/`, orientada a reducir latencia en inferencia.
- Soporte de contexto largo: la model card reporta una prueba NIAH (Needle In A Haystack) a 55,7K tokens con resultado 3/3, lo que sugiere capacidad de recuperación de información en ventanas extensas, aunque no se declara la longitud máxima de contexto.
- Ejecución en GPU Volta (`sm_70`), incluyendo configuraciones tensor-parallel 1 y 2× data-parallel.
- Capacidades de código: el autor reporta 43,0 tok/s en una carga de código sobre V100, aunque no se detalla el benchmark ni el conjunto de evaluación.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible (no se declaran idiomas soportados).
- Modo thinking, visión o audio: no disponible.

## Casos de uso

- Inferencia en hardware Volta heredado: el paquete está explícitamente verificado en V100 (`sm_70`) con 43,0 tok/s en código y 94,4 tok/s en configuración 2× DP, lo que lo hace adecuado para entornos con GPUs Volta donde no hay acceso a Ampere o superiores.
- Servicio de generación de código en clústeres con V100: el rendimiento reportado en tareas de código permite desplegar asistentes de autocompletado o generación de fragmentos en infraestructura existente sin migrar de hardware.
- Recuperación sobre contextos largos: la prueba NIAH a 55,7K con 3/3 sugiere uso en tareas de question answering sobre documentos extensos, resumen de contratos o análisis de informes largos, siempre que se valide el límite real de contexto del modelo base.
- Decodificación especulativa de baja latencia: el drafter DFlash2 de 945 MiB emparejado con `L0/` está pensado para acelerar la generación en escenarios interactivos (chat, asistencia en IDE) donde la latencia por token es crítica.
- Evaluación y benchmarking de formatos SIOQ: el repositorio sirve como referencia para probar el formato `SIOQ0001` v0.9.3 y el runtime TensorFold en pipelines de investigación sobre cuantización y empaquetado.
- Despliegue en entornos con requisitos de licencia permisiva: al publicarse bajo Apache 2.0, el artefacto puede integrarse en productos comerciales sujeto a las obligaciones de atribución de dicha licencia, aunque conviene verificar la licencia del modelo base.
- Pruebas de portabilidad cross-silicon: a la espera del pack `CPT-I8/` v0.9.5 anunciado para Apple Silicon, el repositorio permite experimentar con la portabilidad de contenedores SIOQ entre arquitecturas.

## Benchmarks y rendimiento

Los únicos datos de rendimiento publicados en la información disponible son los reportados por el autor en la model card para el paquete `L0/` sobre V100 (`sm_70`):

| Metrica | Valor reportado | Contexto |
|---|---|---|
| Throughput en código | 43,0 tok/s | V100, TP1 |
| Throughput con 2× DP | 94,4 tok/s | V100, data-parallel ×2 |
| Evaluación no especificada | 186/228 (81,6%) | Conjunto no identificado en la model card |
| NIAH a 55,7K | 3/3 | Prueba de recuperación en contexto largo |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Las cifras anteriores provienen exclusivamente de la model card del redistribuidor y no especifican el conjunto de evaluación ni la metodología, por lo que deben tratarse como orientativas.

## Requisitos de hardware

- VRAM estimada para inferencia: el paquete `L0/` ocupa 18,8 GiB en disco y el drafter `DFlash2-L0/` 945 MiB; en inferencia lossless se requiere al menos esa huella de memoria más overhead de activaciones y KV cache, por lo que una GPU de 24 GB (V100 32 GB, A10 24 GB, RTX 4090 24 GB) es el mínimo razonable para el paquete principal.
- GPU recomendadas: Volta V100 (`sm_70`) es el hardware verificado por el autor, con soporte TP1 y 2× DP. No se documentan pruebas en Ampere, Hopper ni Ada.
- Cabe en consumer GPU: previsiblemente en RTX 3090/4090 (24 GB) con el paquete `L0/` lossless, aunque no está verificado por el autor; el pack futuro `CPT-I8/` v0.9.5 está orientado a Apple Silicon.
- Opciones de despliegue: `gilby/TensorFold` (rama `sioq`) es el único runtime documentado. No se menciona compatibilidad con vLLM, llama.cpp, Ollama ni TGI, y el formato SIOQ no es `.safetensors` ni GGUF.
- Latencia y throughput estimados: 43,0 tok/s en código (V100, TP1) y 94,4 tok/s con 2× DP, según el autor. No se reportan latencias de primer token ni throughput en otras GPUs.

## Comparativa con modelos similares

No se dispone de información suficiente para establecer una comparativa rigurosa: no se conocen los parámetros, la arquitectura ni el contexto del modelo base `thinkingmachines/Inkling-2-Mini`, y el artefacto distribuido es un empaquetado SIOQ de ese modelo, no un modelo independiente. La comparativa con alternativas de la misma categoría (mismo tamaño o misma tarea) queda marcada como no disponible.

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| OpenSiOQ/Inkling-2-Mini | no disponible | no disponible (NIAH a 55,7K) | Apache 2.0 | SIOQ v0.9.3 | Hugging Face (0 descargas en la consulta) |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no disponible; no se documenta nada sobre sesgos del modelo base ni del empaquetado.
- Riesgo de alucinación: no evaluado en la información disponible; no hay benchmarks de fidelidad factual ni de tasas de alucinación.
- Limitaciones de contexto o idioma: no se declara la longitud máxima de contexto ni los idiomas soportados. La única evidencia de contexto largo es una prueba NIAH a 55,7K con 3/3, insuficiente para caracterizar el comportamiento en el límite real de la ventana.
- Restricciones de licencia: el paquete se publica bajo Apache 2.0, pero el modelo base `thinkingmachines/Inkling-2-Mini` puede tener condiciones adicionales; conviene verificar la licencia del modelo base antes de uso comercial.
- Formato propietario: los pesos están en contenedores SIOQ (`SIOQ0001`, `layout_abi = 16`), no en `.safetensors` ni GGUF, lo que limita la portabilidad a herramientas estándar y obliga a usar `gilby/TensorFold` (rama `sioq`).
- Madurez del ecosistema: el repositorio registra 0 descargas y 0 likes en el momento de la consulta, y el pack `CPT-I8/` v0.9.5 para Apple Silicon está anunciado pero no publicado.
- Verificación de métricas: las cifras de rendimiento (43,0 tok/s, 94,4 tok/s, 186/228, NIAH 3/3) provienen únicamente de la model card del redistribuidor, sin metodología detallada ni conjunto de evaluación identificado.
- Hardware verificado limitado: solo se documenta ejecución en Volta (`sm_70`) con CUDA; no hay evidencia de funcionamiento en Ampere, Hopper, Ada ni Apple Silicon.
- Ausencia de metadatos de pipeline e idiomas en la ficha de Hugging Face, lo que dificulta la integración automática en pipelines estándar.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/OpenSiOQ/Inkling-2-Mini
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Runtime TensorFold (rama `sioq`): https://github.com/gilby/TensorFold/tree/sioq
- Comando de descarga documentado: `hf download OpenSiOQ/Inkling-2-Mini --include "L0/*" "DFlash2-L0/*" "*.json" "*.jinja" "LICENSE" --local-dir ./Inkling-2-Mini`

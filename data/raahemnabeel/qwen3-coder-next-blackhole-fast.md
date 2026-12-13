# raahemnabeel/qwen3-coder-next-blackhole-fast

## Resumen

qwen3-coder-next-blackhole-fast es un paquete de despliegue, no un modelo entrenado desde cero: empaqueta el checkpoint oficial Qwen/Qwen3-Coder-Next (un modelo de mezcla de expertos de 80 000 millones de parametros con 3000 millones activos por token) para ejecutarlo sobre aceleradores Tenstorrent Blackhole mediante vLLM. Lo publica el usuario raahemnabeel y se distribuye con el gestor tt-model-manager 0.1.0 (esquema de manifiesto 5.1), con perfiles de servicio predefinidos para p150x2, p150x4, p300 y p300x2.

El modelo subyacente, desarrollado por el equipo Qwen, esta especializado en generacion y edicion de codigo y en tareas de agente con llamadas a herramientas. Su arquitectura combina 48 capas que alternan atencion lineal Gated DeltaNet con atencion completa con compuertas, y una capa MoE de 512 expertos con top-10 mas un experto compartido. Soporta una ventana de contexto de 262 144 tokens y hasta 32 peticiones concurrentes, sin modo de razonamiento.

La relevancia de este paquete es que traslada un modelo de codigo de gran tamano a hardware no-GPU con una API compatible con OpenAI, incluyendo tool calling, prefill troceado y cache de prefijos. La licencia Apache 2.0 facilita su adopcion comercial, aunque el rendimiento depende criticamente del perfil de hardware elegido y de la precision con la que se cargan los pesos de los expertos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con 48 capas; mezcla de atencion lineal Gated DeltaNet y atencion completa con compuertas |
| Parametros totales | 80 000 millones (80B) |
| Parametros activos | 3000 millones (3B) por token |
| Longitud de contexto | 262 144 tokens |
| Tipos de cuantizacion | Pesos de expertos convertidos a menor precision en carga (bfp4 en perfil p300); no se detallan otros formatos |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Checkpoint original de Qwen/Qwen3-Coder-Next servido via vLLM; repo de 12,0 GB (imagen/paquete, los pesos se descargan aparte) |

## Arquitectura y entrenamiento

El modelo base es un transformer de 48 capas que intercala atencion lineal Gated DeltaNet con atencion completa con compuertas, lo que reduce el coste de memoria y computo en contextos largos frente a un transformer denso equivalente. La capa de mezcla de expertos contiene 512 expertos con enrutamiento top-10 mas un experto compartido, de modo que solo se activan 3000 millones de parametros por token sobre un total de 80 000 millones. El paquete no reentrena el modelo: usa el checkpoint publicado tal cual y convierte los pesos de los expertos a menor precision en el momento de la carga del servidor.

Los detalles de entrenamiento (numero de tokens, composicion del dataset, fases de RLHF o DPO) no estan disponibles en la informacion proporcionada; la model card remite a la ficha original de Qwen/Qwen3-Coder-Next. Como innovaciones de servicio destacan el prefill troceado (los prompts largos se procesan en fragmentos compartidos con otras peticiones), la cache de prefijos con puntos de reanudacion cada 2048 tokens (32 puntos en configuracion de cuatro dies, 16 en dos dies, con 0,84 GiB del pool KV por die) y el soporte de tool calling mediante el parser qwen3_coder.

## Capacidades

- Generacion de texto y codigo: el paquete esta orientado a generacion, edicion y tareas a nivel de repositorio.
- Razonamiento y matematicas: evaluado con GSM8K en modo chain-of-thought de 8 ejemplos.
- Tool calling / function calling: habilitado con el parser qwen3_coder; las peticiones con `tools` devuelven `tool_calls` y `finish_reason: tool_calls`.
- Agentes de codigo: pensado para asistentes y agentes que encadenan llamadas a herramientas sobre repositorios.
- API compatible con OpenAI: endpoints de chat completions, completions y `/v1/models`.
- Concurrencia: hasta 32 peticiones simultaneas (`max_num_seqs` 32) en todos los perfiles.
- Contexto largo: 262 144 tokens con cache de prefijos para reutilizar prompts repetidos.
- Sin modo de razonamiento: el modelo responde directamente, sin bloque de pensamiento ni etiquetas think.
- Solo texto: no se declaran capacidades de vision ni audio.
- Multilingue: no disponible en la informacion proporcionada.

## Casos de uso

- Asistente de codigo en IDE: el modelo completa funciones y genera parches completos con una ventana de 262 144 tokens, suficiente para incluir varios ficheros de un repositorio en el prompt y mantener coherencia entre ellos.
- Agente de resolucion de incidencias: con tool calling habilitado, puede encadenar lecturas de ficheros, busquedas y ejecuciones de tests, devolviendo `tool_calls` que el orquestador ejecuta en el entorno del repositorio.
- Revision de pull requests: la cache de prefijos permite reutilizar el contexto del repositorio entre turnos y peticiones, reduciendo el coste de prefill cuando se revisan varios cambios sobre la misma base de codigo.
- Migracion y refactorizacion a gran escala: el contexto largo y el prefill troceado permiten procesar ficheros extensos sin bloquear otras peticiones cortas que compartan el servidor.
- Generacion de tests y documentacion: con HumanEval pass@1 de 0,933 y MBPP pass@1 de 0,824, es adecuado para producir pruebas unitarias y documentacion tecnica a partir de firmas y codigo existente.
- Despliegue en infraestructura Tenstorrent: equipos que ya operan p300x2 o p150x4 pueden servir el modelo con `tt serve raahemnabeel/qwen3-coder-next` y exponer una API compatible con OpenAI a sus herramientas internas.
- Evaluacion comparativa de hardware: util como banco de pruebas para medir TTFT y TPOT de un MoE de 80B en Blackhole frente a alternativas en GPU.

## Benchmarks y rendimiento

Resultados de precision medidos a traves de la API de chat servida (perfil p300x2, temperatura 0, conjuntos completos, 8 peticiones en vuelo, semilla 42, lm-evaluation-harness 0.4.9), comparando la version anterior del paquete (v1) con la actual:

| Evaluacion | v1 | Paquete actual | Referencia (Qwen) | Prompts |
|---|---:|---:|---:|---:|
| HumanEval pass@1 | 0,939 | 0,933 ±0,020 | no reportado | 164 |
| MBPP pass@1 | 0,826 | 0,824 ±0,017 | no reportado | 500 |
| GSM8K exact match estricto (8-shot) | 0,954 | 0,954 ±0,006 | no reportado | 1319 |
| IFEval prompt-level estricto | 0,799 | 0,791 ±0,018 | no reportado | 541 |
| IFEval prompt-level laxo | 0,841 | 0,824 ±0,016 | no reportado | 541 |

La model card indica que Qwen publica benchmarks de codigo agentico (SWE-Bench y otros) que no se ejecutaron en esta validacion. Los datos de rendimiento (TTFT y TPOT por perfil) se midieron en un QuietBox 2 con cuatro dies Blackhole p300c, pero los valores numericos concretos no estan disponibles en la informacion proporcionada.

## Requisitos de hardware

- Hardware obligatorio: aceleradores Tenstorrent Blackhole en configuracion p300x2 (por defecto, cuatro dies), p150x4 (cuatro placas p150), p300 (dos dies) o p150x2 (dos placas p150).
- No se ejecuta en GPU convencionales ni en CPU: requiere el stack de Tenstorrent, Docker y la CLI `tt` (`uv tool install tenstorrent`).
- Memoria: el repo ocupa 12,0 GB, pero los pesos de Qwen/Qwen3-Coder-Next se descargan aparte en la cache de Hugging Face; el perfil p300 usa expertos enrutados en bfp4 para reducir la huella.
- Despliegue: `tt serve raahemnabeel/qwen3-coder-next` o `tt-model serve`, con servidor compatible con OpenAI en el puerto 20000 (o el siguiente libre).
- Arranque: la primera ejecucion compila kernels para el dispositivo y tarda varios minutos; el servidor esta listo al registrar `Application startup complete`.
- Concurrencia y contexto: 32 secuencias maximas y 262 144 tokens de longitud maxima en todos los perfiles.
- Latencia y throughput: se reportan mediciones de TTFT y TPOT en la model card, pero los valores no se incluyen en la informacion disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Hardware |
|---|---|---|---|---|---|
| qwen3-coder-next-blackhole-fast (este paquete) | 80B (MoE) | 3B | 262 144 | Apache 2.0 | Tenstorrent Blackhole |
| Qwen/Qwen3-Coder-Next (modelo base) | 80B (MoE) | 3B | 262 144 | Apache 2.0 | GPU (vLLM y similares) |
| Alternativas de codigo de tamano comparable | no disponible | no disponible | no disponible | no disponible | no disponible |

La unica comparacion documentada es con el propio modelo base y con la version anterior del paquete (v1), con diferencias de precision dentro del margen de error. No hay datos de benchmarks frente a otros modelos de codigo en la informacion proporcionada.

## Limitaciones y advertencias

- Dependencia de hardware propietario: solo funciona en Tenstorrent Blackhole p150x2, p150x4, p300 o p300x2; no es portable a GPU sin usar el checkpoint original.
- Precision reducida: los pesos de los expertos se convierten a menor precision al cargar (bfp4 en p300), lo que puede degradar ligeramente la calidad frente al modelo original.
- Sin modo de razonamiento: el modelo responde directamente, lo que limita tareas que se beneficien de cadenas de pensamiento explicitas.
- Muestreo limitado en dispositivo: `top_k` esta limitado a 32, por lo que el valor por defecto de 40 se ejecuta como 32.
- Idiomas no declarados: no hay informacion sobre cobertura multilingue; conviene validar el comportamiento en castellano antes de usarlo en produccion.
- Riesgo de alucinacion: como todo modelo generativo, puede inventar APIs, funciones o dependencias; requiere validacion con tests y revision humana.
- Sesgos: no se documentan evaluaciones de sesgo ni de seguridad en la informacion disponible.
- Licencia: Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del checkpoint base y de las dependencias de Tenstorrent (tt-model-manager, vLLM, Docker).
- Madurez: el paquete tiene cero descargas y cero likes en Hugging Face y fue creado en octubre de 2026; no hay evidencia de uso en produccion.
- Benchmarks incompletos: no se ejecutaron las evaluaciones de codigo agentico que publica Qwen, por lo que el rendimiento en tareas de agente a nivel de repositorio no esta validado en este paquete.

## Enlaces

- Repositorio del paquete: https://huggingface.co/raahemnabeel/qwen3-coder-next-blackhole-fast
- Modelo base: https://huggingface.co/Qwen/Qwen3-Coder-Next
- tt-model-manager: https://github.com/tenstorrent/tt-model-manager
- Tenstorrent CLI (tt-cli): https://github.com/tenstorrent/tt-cli
- Prerrequisitos de la CLI: https://github.com/tenstorrent/tt-cli/blob/main/docs/prerequisites.md

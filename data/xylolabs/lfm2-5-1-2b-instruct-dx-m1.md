# Xylolabs/LFM2.5-1.2B-Instruct-DX-M1

## Resumen
Xylolabs/LFM2.5-1.2B-Instruct-DX-M1 es un empaquetado cuantizado en INT8 del modelo LiquidAI/LFM2.5-1.2B-Instruct, preparado para ejecutarse en la NPU DEEPX DX-M1 mediante el formato propietario DXNN v9 y el runtime `dx-open-runtime` de Xylolabs. No es un modelo entrenado desde cero, sino un artefacto de despliegue orientado a inferencia en hardware edge con aceleracion NPU de bajo consumo.

El modelo base pertenece a la familia LFM2.5 de LiquidAI, con 1.2 mil millones de parametros y la licencia LFM1.0 de uso abierto con condiciones. Este paquete concreto incluye grafos compilados y un tokenizador empaquetado, con un footprint en memoria NPU de 1,11 GiB y una velocidad de decodificacion de 27,77 tokens por segundo en DX-M1 a contexto 512.

Su relevancia actual es de nicho pero creciente: permite ejecutar un modelo de lenguaje instructivo de 1.2B en una NPU dedicada (DX-M1), algo habitual en sistemas embebidos, placas industriales y dispositivos edge, con un primer token de 290,7 ms y una cuantizacion INT8 que reduce dramaticamente el consumo y la memoria. No obstante, el repo tiene 0 descargas y 0 likes en el momento de redactar esta ficha, lo que indica una adopcion muy incipiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base LFM2.5 de LiquidAI; el paquete es DXNN v9 INT8) |
| Parametros totales | 1.2B (segun nombre del modelo base) |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | 512 tokens en los ejemplos y benchmarks proporcionados; el maximo del modelo base no se especifica |
| Tipos de cuantizacion | INT8 |
| Idiomas soportados | no disponible |
| Licencia | lfm1.0 (otra, con enlace a LICENSE upstream y cambios de empaquetado en NOTICE) |
| Formato de pesos | DXNN v9 (grafos compilados) + tokenizer.json; libreria dxrt |
| Tamano del repo | 3.0 GB |
| Hardware objetivo | DEEPX DX-M1 (NPU) con dx-open-runtime v0.7.4 o superior |
| Modelo base | LiquidAI/LFM2.5-1.2B-Instruct (revision b9d816ab510f) |

## Arquitectura y entrenamiento
Este repositorio no documenta una arquitectura propia: es un artefacto de compilacion y cuantizacion a INT8 del modelo LiquidAI/LFM2.5-1.2B-Instruct. La model card del paquete no describe la arquitectura interna del modelo base (transformer, hibrido, SSM, etc.), y no se proporcionan datos sobre volumen de entrenamiento, composicion del dataset ni tecnicas de alineacion (RLHF/DPO) del modelo original.

La innovacion tecnica destacable es el pipeline de empaquetado: Xylolabs distribuye el modelo como un "INT8 DXNN v9 pack" compuesto por grafos precompilados (`graphs/`) y un directorio `pack/` con el tokenizador, ejecutables mediante la herramienta `dx_open_llm` del runtime `dx-open-runtime` v0.7.4. El pack incluye grafos de prompt de hasta 32 filas (changelog del 2026-12-27) y mejoras de latencia en el runtime v0.7.4 (changelog del 2026-12-28). Los benchmarks reportados comparan la fidelidad numerica frente al modelo upstream en WikiText-2 y en un conjunto de chat, con metricas de KL y top-1.

## Capacidades
- Generacion de texto instructiva en ingles (los ejemplos y benchmarks del paquete estan en ingles; no se documentan idiomas adicionales).
- Chat multi-turno en formato `<|im_start|>` / `<|im_end|>`, segun el ejemplo de quickstart.
- Inferencia en una NPU DEEPX DX-M1 con cuantizacion INT8.
- Ejecucion en x86-64 (Ubuntu 26.04 con AVX2/FMA) llamando a la NPU desde el host.
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo thinking.
- No se documenta capacidad multilingue ni longitudes de contexto superiores a 512 tokens en los ejemplos del paquete.

## Casos de uso
- Inferencia edge en dispositivos con NPU DEEPX DX-M1: el paquete esta precompilado para DXNN v9 y se ejecuta con `dx-open-runtime`, por lo que se puede integrar en dispositivos con poca memoria (1,11 GiB de NPU) y bajo presupuesto energetico.
- Asistentes locales en ingles con prompts cortos: los grafos de prompt de 32 filas y la ventana de 512 tokens hacen que el modelo sea adecuado para respuestas breves en dispositivos sin GPU.
- Clasificacion y extraccion de informacion textual breve: tareas de resumen, etiquetado o respuesta a preguntas sobre textos de menos de 512 tokens.
- Bots conversacionales de baja latencia en kioscos o terminales industriales: 290,7 ms por primer token y 27,77 tok/s de decodificacion en DX-M1 ofrecen una experiencia interactiva razonable.
- Prototipado de aplicaciones de IA con el SDK `dx-open-runtime`: el paquete sirve como referencia ejecutable (quickstart, scripts de descarga y decodificacion) para validar el pipeline NPU antes de desplegar modelos mayores.
- Validacion numerica frente al modelo original: las metricas de KL y top-1 reportadas en WikiText-2 (0.01501 / 93,22%) y chat (0.05048 / 95,44%) permiten comprobar si la cuantizacion INT8 es aceptable para la tarea objetivo.
- Investigacion sobre cuantizacion y despliegue edge: el changelog y el MANIFEST documentan la reproducibilidad del empaquetado, util para equipos que replican el proceso con otros modelos.

## Benchmarks y rendimiento
Los benchmarks proporcionados en la model card son los siguientes (DX-M1, contexto 512, 128 tokens de prompt y 128 tokens de salida greedy, `dx-open-runtime` v0.7.4, 2026-12-28):

| Metrica | Valor |
| --- | ---: |
| Primer token | 290,7 ms |
| Decodificacion | 27,77 tok/s (36,00 ms/token) |
| Memoria NPU | 1,11 GiB |
| WikiText-2 KL / top-1 | 0,01501 / 93,22% |
| Chat KL / top-1 | 0,05048 / 95,44% |
| Respuestas correctas | 23/33 |

La model card menciona ademas que DEEPX v0.4.3 alpha reporta 188 ms hasta el primer token en su PC. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible ni comparaciones directas con otros modelos.

## Requisitos de hardware
- NPU: DEEPX DX-M1. Memoria NPU empleada: 1,11 GiB (segun el benchmark del pack INT8).
- CPU host: x86-64 con AVX2/FMA, ejecutando Ubuntu 26.04 como sistema de referencia.
- GPU no requerida: el paquete esta disenado para DX-M1, no para CUDA ni ROCm.
- No cabe en GPU consumer en este formato: los pesos son DXNN v9, no safetensors ni GGUF; para ejecutar el modelo base en GPU o CPU habria que usar el repositorio upstream LiquidAI/LFM2.5-1.2B-Instruct.
- Despliegue: exclusivamente via `dx-open-runtime` v0.7.4 y la CLI `dx_open_llm` con los flags `--pack`, `--graphs`, `--prefill`, `--ids`, `--ctx`, `--max-new`, `--fast`, `--spin-us`, `--fast-math`, `--threads`. No se documenta compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- Latencia: 290,7 ms al primer token y 36,00 ms/token en decodificacion en DX-M1; otra medicion de DEEPX reporta 188 ms al primer token en su PC de referencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/LFM2.5-1.2B-Instruct-DX-M1 | 1.2B | 512 en ejemplos (maximo del base no documentado) | Primer token 290,7 ms; 27,77 tok/s en DX-M1 | lfm1.0 | Hugging Face, libreria dxrt |
| LiquidAI/LFM2.5-1.2B-Instruct | 1.2B | no disponible en la informacion | no disponible | lfm1.0 | Hugging Face, formato safetensors |
| Otros modelos 1-2B edge (no disponibles en la informacion) | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa se limita al modelo base upstream, del que este paquete es una cuantizacion. No se dispone de datos de rendimiento de alternativas en DX-M1 con la informacion proporcionada.

## Limitaciones y advertencias
- Es un paquete de cuantizacion: la calidad final depende del modelo base y de la perdida introducida por INT8, medida aqui via KL (0,01501 en WikiText-2, 0,05048 en chat).
- La ventana de contexto documentada en ejemplos es 512 tokens (prompt de 128 tokens y generacion de hasta 128 en los benchmarks). Usar prompts mas largos puede no estar soportado o no haberse validado.
- Solo se ejemplifica en ingles; no hay informacion sobre idiomas soportados.
- Riesgo de alucinacion inherente a modelos de 1.2B; el pack no documenta mecanismos de mitigacion.
- No se documentan sesgos conocidos, pero al no haber informacion sobre datos de entrenamiento del modelo base no pueden descartarse sesgos.
- Restricciones de licencia: lfm1.0 (otra). Hay que revisar LICENSE upstream y NOTICE antes de cualquier uso comercial; el cambio de empaquetado tiene condiciones propias.
- Dependencia de hardware y software muy especifica: solo funciona en DX-M1 con `dx-open-runtime` v0.7.4, sobre Ubuntu 26.04 x86-64 con AVX2/FMA. No es portable a GPU, Apple Silicon ni a runtimes estandar.
- Adopcion incipiente: 0 descargas y 0 likes en el momento de redactar la ficha; los grafos y el runtime han cambiado en diciembre de 2026 (32 filas de prompt, nueva version del runtime), por lo que conviene verificar versiones.
- Advertencia de licencias de terceros: el proyecto es independiente y no esta afiliado a DEEPX Co., Ltd.; DEEPX y DX-M1 son marcas de DEEPX.
- El ejemplo de quickstart ejecuta scripts descargados de internet (`install.sh`); auditar antes de ejecutar en entornos productivos.

## Enlaces
- Hugging Face: https://huggingface.co/Xylolabs/LFM2.5-1.2B-Instruct-DX-M1
- Modelo base upstream: https://huggingface.co/LiquidAI/LFM2.5-1.2B-Instruct (revision b9d816ab510f)
- Repositorio de empaquetado: https://github.com/XylolabsInc/tensix-bfp-gptq
- Repositorio de runtime: https://github.com/XylolabsInc/dx-open-runtime
- Suite de herramientas: https://github.com/XylolabsInc/dx-open-suite
- Guia del Model Zoo: https://modelzoo.xylolabs.com/m/lfm2.5-1.2b-instruct-deepx/
- Script de instalacion (v0.7.4): https://raw.githubusercontent.com/XylolabsInc/dx-open-runtime/v0.7.4/scripts/install.sh
- Archivos de benchmark y manifiesto: BENCHMARKS.md y MANIFEST.json en el repositorio de Hugging Face

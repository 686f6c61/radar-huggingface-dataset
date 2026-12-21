# Xylolabs/LFM2.5-2.6B-DX-M1

## Resumen

LFM2.5-2.6B-DX-M1 es un paquete de pesos cuantizados en INT8 (formato DXNN v9) del modelo LiquidAI/LFM2.5-2.6B, preparado por Xylolabs para su ejecución en el acelerador NPU de borde DEEPX DX-M1 mediante el runtime dx-open-runtime. No es un modelo entrenado desde cero, sino una conversión de despliegue: el modelo base es un transformer de 2.6B parámetros de Liquid AI, y esta variante lo empaqueta para inferencia en hardware de bajo consumo con la librería dxrt.

La relevancia de esta ficha radica en que documenta una ruta concreta de despliegue en NPU de borde: el paquete ocupa 7.0 GB en el repositorio de Hugging Face, con un footprint en ejecución de 2.52 GiB en decodificación y 4.80 GiB con prefill de secuencia 16. El objetivo es llevar un modelo de 2.6B a un módulo M.2 DX-M1 con cuantización INT8 y un runtime en Rust.

La información disponible proviene exclusivamente de la model card y de los metadatos del repositorio; no se han publicado datos sobre arquitectura interna, dataset de entrenamiento ni idiomas soportados del modelo base en esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base: LiquidAI/LFM2.5-2.6B) |
| Parametros totales | 2.6B (según el nombre del modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (el ejemplo de uso emplea `--ctx 512`) |
| Tipos de cuantizacion | INT8 (DXNN v9) |
| Idiomas soportados | no disponible |
| Licencia | lfm1.0 (etiqueta `license: other`, `license_name: lfm1.0`) |
| Formato de pesos | DXNN v9 (paquete `pack` y `graphs` para dx-open-runtime) |

## Arquitectura y entrenamiento

El modelo base es LiquidAI/LFM2.5-2.6B, del que esta ficha no dispone de detalles de arquitectura, número de tokens de entrenamiento, composición del dataset ni si se aplicó RLHF o DPO. Lo que sí documenta la model card es el proceso de conversión: se parte del commit `7141b56cd465` del modelo base y se genera un paquete INT8 DXNN v9 destinado al acelerador DEEPX DX-M1, ejecutable con dx-open-runtime (commit `c0595df1a3b64ea366f1dc179c3c0d321cd18400`).

El empaquetado separa los pesos (`pack`) de los grafos de cómputo (`graphs`) e incluye un directorio de prefill (`prefill_s16`) para secuencias de longitud 16. El binario `dx_open_llm` se compila en Rust y expone opciones como `--prefill`, `--fast`, `--fast-math` y `--threads`. La model card no detalla innovaciones técnicas del modelo base (decodificación especulativa, atención lineal, etc.).

## Capacidades

- Generación de texto autoregresiva en el NPU DX-M1 mediante el runtime `dx_open_llm`.
- Ejecución con prefill separado (`prefill_s16`) para reducir el tiempo hasta el primer token.
- Inferencia cuantizada en INT8 con opciones de cálculo rápido (`--fast`, `--fast-math`).
- Control de contexto y longitud de generación por línea de comandos (`--ctx`, `--max-new`).
- No se documentan capacidades de tool calling, agentes, visión, audio ni modo de razonamiento.
- Capacidades multilingües: no disponible.

## Casos de uso

- Despliegue en dispositivos de borde con NPU DEEPX DX-M1: el paquete está pensado para ejecutarse en un módulo M.2 DX-M1 con un footprint de 2.52 GiB en decodificación, lo que permite integrar un modelo de 2.6B en equipos embebidos con memoria limitada.
- Asistentes locales sin conexión: al ejecutarse con dx-open-runtime en hardware dedicado, el modelo puede atender consultas de texto en entornos aislados donde no se quiere depender de la nube.
- Procesamiento de prompts cortos con prefill optimizado: el directorio `prefill_s16` y la opción `--prefill` están orientados a escenarios con entradas de hasta 16 tokens, adecuados para clasificación, extracción de campos o respuestas breves.
- Evaluación comparativa de cuantización: los benchmarks incluidos (WikiText-2 y Chat KL) permiten medir la degradación introducida por la cuantización INT8 frente al modelo base en tareas de lenguaje y conversación.
- Prototipado de pipelines de inferencia en Rust: el runtime se compila con Cargo y expone un binario CLI, lo que facilita integrarlo en herramientas internas de validación.
- Validación de calidad en banco de pruebas: el resultado de "Answer check" (21/33) sirve como referencia para comprobar que el paquete funciona correctamente tras la descarga y compilación.

## Benchmarks y rendimiento

Datos publicados en la model card para DEEPX DX-M1 M.2 (`dx_open_llm`, `dxm1-open 3.2.2`, 128 de entrada / 128 de salida, greedy, mediana de 10 ejecuciones):

| Metrica | Valor |
|---|---|
| Footprint | 2.52 GiB decode / 4.80 GiB con prefill `S = 16` |
| TTFT / Decode | 1005.3 ms / 11.52 tok/s (86.79 ms/tok) |
| WikiText-2 / Chat KL | 0.14360 (85.5%) / 0.01559 (94.8%) |
| Answer check | 21/33 |

No se han publicado en la información disponible resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) ni comparativas con otros modelos.

## Requisitos de hardware

- Hardware objetivo: acelerador NPU DEEPX DX-M1 en formato M.2, con el runtime `dx_open_llm` de dx-open-runtime.
- Memoria en ejecución: 2.52 GiB en decodificación y 4.80 GiB con prefill de secuencia 16.
- Tamaño del repositorio en disco: 7.0 GB.
- GPU: no aplica; el paquete está compilado para NPU DX-M1, no para CUDA ni ROCm.
- Despliegue: descarga con `huggingface-cli`, compilación del runtime con `cargo build --release` y ejecución del binario `dx_open_llm` con los directorios `pack`, `graphs` y `prefill_s16`.
- Latencia y throughput medidos: TTFT de 1005.3 ms y 11.52 tok/s en decodificación (86.79 ms/tok) con 128 tokens de entrada y 128 de salida.
- No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.

## Comparativa con modelos similares

No se dispone de datos de rendimiento de modelos comparables en la información proporcionada. Como referencia estructural, el paquete se basa en LiquidAI/LFM2.5-2.6B (2.6B parámetros, licencia lfm1.0), pero no se han publicado métricas de ese modelo base en esta ficha para establecer una comparación cuantitativa.

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Xylolabs/LFM2.5-2.6B-DX-M1 | 2.6B | no disponible | lfm1.0 | DXNN v9 (INT8) | Paquete para NPU DEEPX DX-M1 |
| LiquidAI/LFM2.5-2.6B | 2.6B | no disponible | lfm1.0 | no disponible | Modelo base original |
| Alternativas de 2-3B | no disponible | no disponible | no disponible | no disponible | Sin datos en la información disponible |

## Limitaciones y advertencias

- El paquete está atado a hardware específico (DEEPX DX-M1) y a una versión concreta del runtime (`dxm1-open 3.2.2`, commit `c0595df1a3b64ea366f1dc179c3c0d321cd18400`); no es portable a GPU convencionales sin reconversión.
- La cuantización INT8 introduce degradación medible: WikiText-2 de 0.14360 (85.5%) y Chat KL de 0.01559 (94.8%) respecto al modelo base.
- El resultado de "Answer check" es 21/33, lo que indica que una parte sustancial de las respuestas evaluadas no supera la comprobación.
- El throughput de 11.52 tok/s y el TTFT de 1005.3 ms limitan su uso en aplicaciones interactivas con requisitos de baja latencia.
- La ventana de contexto efectiva en el ejemplo de uso es de 512 tokens; no se documenta la longitud máxima soportada.
- La licencia lfm1.0 (etiqueta `license: other`) impone condiciones que deben revisarse antes de uso comercial; los pesos permanecen bajo la licencia upstream y el empaquetado tiene avisos adicionales en NOTICE.
- Es un proyecto comunitario independiente, no afiliado ni patrocinado por DEEPX Co., Ltd.; DEEPX y DX-M1 son marcas registradas de DEEPX.
- No se documentan sesgos conocidos, riesgo de alucinación ni cobertura de idiomas del modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/LFM2.5-2.6B-DX-M1
- Modelo base: https://huggingface.co/LiquidAI/LFM2.5-2.6B
- Guía del Model Zoo: https://modelzoo.xylolabs.com/m/lfm2.5-2.6b-deepx/
- Repositorio dx-open-suite: https://github.com/XylolabsInc/dx-open-suite
- Repositorio dx-open-runtime: https://github.com/XylolabsInc/dx-open-runtime
- Repositorio tensix-bfp-gptq (assets): https://github.com/XylolabsInc/tensix-bfp-gptq
- BENCHMARKS.md: https://huggingface.co/Xylolabs/LFM2.5-2.6B-DX-M1/blob/main/BENCHMARKS.md
- MANIFEST.json: https://huggingface.co/Xylolabs/LFM2.5-2.6B-DX-M1/blob/main/MANIFEST.json

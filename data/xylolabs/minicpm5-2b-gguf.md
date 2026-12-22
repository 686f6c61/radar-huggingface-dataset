# Xylolabs/MiniCPM5-2B-GGUF

## Resumen

MiniCPM5-2B-GGUF es la version cuantizada en formato GGUF del modelo openbmb/MiniCPM5-2B, un transformer denso de 2B parametros desarrollado por OpenBMB. Esta publicacion la realiza Xylolabs, que convierte el checkpoint original a distintos niveles de cuantizacion con importance matrix (imatrix) y OBS/GPTQ para su uso en llama.cpp. El modelo esta pensado para despliegue local y en dispositivos con recursos limitados.

El modelo base pertenece a la serie MiniCPM5 y se presenta como SOTA en la categoria de 2B en codigo, matematicas, comprension de contexto largo, uso de herramientas y tareas agenticas. La version GGUF facilita la ejecucion en CPU y GPU de consumo mediante llama.cpp, con 22 niveles de cuantizacion que van desde Q8_0 hasta IQ1_S, cubriendo desde 2,68 GB hasta 692 MB.

Su relevancia actual radica en que permite ejecutar un modelo conversacional de 2B parametros con contexto de 32.768 tokens en hardware modesto, con licencia Apache 2.0 y compatibilidad con endpoints.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso |
| Parametros totales | 2.516.756.480 (aprox. 2,5B) |
| Parametros activos | no disponible (modelo denso) |
| Longitud de contexto | 32.768 tokens (segun ejemplo de ejecucion con `-c 32768`) |
| Tipos de cuantizacion | Q8_0, MIX-Q6_K, MIX-Q5_K_M, MIX-Q5_K_S, MIX-Q4_K_M, MIX-IQ4_NL, MIX-Q4_K_S, MIX-Q4_0, MIX-IQ4_XS, MIX-Q3_K_L, MIX-Q3_K_M, MIX-IQ3_M, MIX-IQ3_S, MIX-Q3_K_S, IQ3_XXS, MIX-Q2_K, IQ2_M, IQ2_S, IQ2_XS, IQ2_XXS, IQ1_M, IQ1_S |
| Idiomas soportados | no disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo base es un transformer denso de aproximadamente 2,5B parametros. Segun la model card, MiniCPM5-2B es el segundo modelo de la serie MiniCPM5, tras MiniCPM5-1B, y escala la misma receta de entrenamiento del modelo de 1B. La model card menciona que esta disenado para despliegue en dispositivo, local y escenarios con recursos limitados.

No se dispone en la informacion proporcionada de datos sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se emplearon tecnicas de RLHF o DPO. La model card enlaza al MiniCPM Tech Report (arXiv:2506.07900) como referencia tecnica.

La version GGUF de Xylolabs se genero con importance matrix y, segun el changelog del 2026-12-07, se reconstruyeron los 15 niveles superiores con OBS/GPTQ. La cuantizacion incluye una familia "MIX" que mezcla tipos de cuantizacion por capa.

## Capacidades

- Generacion de texto conversacional.
- Razonamiento y resolucion de problemas.
- Generacion de codigo, con ventajas destacadas frente a modelos de tamano similar segun la model card.
- Matematicas.
- Comprension de contexto largo (hasta 32.768 tokens).
- Uso de herramientas (tool use) y function calling, segun la model card.
- Tareas agenticas y razonamiento multi-paso.
- Capacidades multilingues: la model card esta disponible en ingles y chino, pero no se detallan los idiomas soportados.
- Modo conversacional (tag `conversational` en el repo).

## Casos de uso

- Asistente conversacional local: el modelo puede ejecutarse en un portatil o equipo de sobremesa mediante llama.cpp con cuantizaciones Q4_K_M (1,56 GB) o inferiores, gestionando conversaciones multi-turno con hasta 32.768 tokens de contexto sin depender de la nube.
- Generacion de codigo en entornos con recursos limitados: con soporte de tool use y buen rendimiento en codigo segun la model card, puede integrarse en editores o pipelines locales para autocompletado y generacion de funciones.
- Agentes autonomos ligeros: su capacidad para tareas agenticas y razonamiento multi-paso permite desplegar agentes que ejecutan herramientas en entornos de borde o contenedores con poca VRAM.
- Resolucion de problemas matematicos en aplicaciones educativas: el modelo muestra ventajas en matematicas frente a modelos de tamano comparable, adecuado para tutores locales sin conexion.
- Procesamiento de documentos largos: con 32.768 tokens de contexto puede resumir o responder preguntas sobre contratos, informes o articulos extensos en local.
- Prototipado rapido de aplicaciones de IA: al ser compatible con endpoints y con llama.cpp, permite validar ideas y flujos conversacionales antes de escalar a modelos mayores.
- Despliegue en dispositivos de borde: las cuantizaciones IQ3/IQ2 (entre 1,06 GB y 800 MB) permiten ejecutar el modelo en hardware con memoria muy limitada, aunque con mayor perdida de precision.

## Benchmarks y rendimiento

La model card de la version GGUF proporciona metricas de fidelidad de cuantizacion (Mean KL frente a BF16 y aciertos "Key answers"), no benchmarks de tareas estandar como MMLU o HumanEval.

| Cuantizacion | Tamano (bytes) | Mean KL | Key answers |
|---|---|---|---|
| Q8_0 (stock) | 2.679.709.600 | 0,001273 | 4/6 |
| MIX-Q6_K | 2.070.183.840 | 0,004240 | 4/6 |
| MIX-Q5_K_M | 1.808.043.936 | 0,010614 | 4/6 |
| MIX-Q4_K_M | 1.561.284.512 | 0,026337 | 4/6 |
| MIX-IQ4_NL | 1.500.934.048 | 0,032991 | 4/6 |
| MIX-Q3_K_M | 1.291.407.264 | 0,077293 | 4/6 |
| MIX-Q2_K | 1.039.921.056 | 0,310792 | 4/6 |
| IQ2_M | 969.752.224 | 0,776187 | - |
| IQ1_S | 691.928.736 | 8,323533 | - |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La model card del modelo base afirma SOTA en la categoria 2B y competitividad con modelos de 4B, pero sin cifras concretas en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente el tamano del archivo GGUF mas overhead. Q8_0 requiere ~2,7 GB; MIX-Q4_K_M ~1,6 GB; MIX-Q2_K ~1,0 GB; IQ1_S ~0,7 GB.
- GPU recomendadas: cualquier GPU con al menos 3-4 GB de VRAM para cuantizaciones Q4/Q5; RTX 3060, RTX 4060, RTX 4090, A100 o H100 son suficientes. El modelo cabe holgadamente en GPUs de consumo.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU moderna con 4 GB o mas; tambien en CPU mediante llama.cpp.
- Opciones de despliegue: llama.cpp (b12847 o superior), con soporte de `llama-cli`, `llama-server` y compatibilidad con endpoints; tambien puede usarse en Ollama u otros frontends basados en GGUF.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

Ejemplo de ejecucion de la model card:

```sh
llama-cli -m MiniCPM5-2B-MIX-Q4_K_M.gguf -c 32768 -ngl 99 --min-p 0
```

## Comparativa con modelos similares

No se dispone de datos de benchmarks comparativos en la informacion proporcionada. La model card del modelo base menciona comparaciones con modelos de 2B y 4B, pero sin cifras concretas.

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| MiniCPM5-2B-GGUF (este) | ~2,5B | 32.768 | Apache 2.0 | GGUF | Cuantizaciones con imatrix y OBS/GPTQ |
| MiniCPM5-1B | ~1B | no disponible | no disponible | no disponible | Modelo previo de la misma serie |
| openbmb/MiniCPM5-2B | ~2,5B | no disponible | Apache 2.0 | safetensors (presumible) | Modelo base sin cuantizar |

No se dispone de informacion sobre otros modelos comparables en la busqueda proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion: inherente a modelos de 2B parametros; no se han publicado evaluaciones especificas.
- Limitaciones de contexto o idioma: el contexto maximo documentado es de 32.768 tokens; los idiomas soportados no estan detallados, aunque la documentacion esta en ingles y chino.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribucion; Xylolabs indica que convirtio y cuantizo el checkpoint y remite al archivo NOTICE.
- Caveats para produccion: las cuantizaciones por debajo de 4,5 bits por peso (marcadas con asterisco en la model card) estan pensadas para uso con memoria limitada y presentan mayor divergencia KL; IQ2 e IQ1 muestran Mean KL muy elevado (hasta 8,32 en IQ1_S), por lo que no son recomendables para tareas sensibles a la precision.
- Requiere llama.cpp b12847 o superior para ejecutar los archivos.
- La model card menciona que se reconstruyeron los 15 niveles superiores con OBS/GPTQ el 2026-12-07; conviene verificar la version de los archivos descargados.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/MiniCPM5-2B-GGUF
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-2B
- Modelo base (commit): https://huggingface.co/openbmb/MiniCPM5-2B/tree/42433e90dad95123ab87729fd7011e7110629556
- MiniCPM Tech Report: https://arxiv.org/pdf/2506.07900
- MiniCPM Wiki (chino): https://openbmb.cn/docs/
- GitHub OpenBMB/MiniCPM: https://github.com/OpenBMB/MiniCPM
- UltraData: https://ultradata.openbmb.cn/
- Demo online: https://huggingface.co/spaces/openbmb/MiniCPM5-2B-Demo
- Model Zoo run guide: https://modelzoo.xylolabs.com/m/minicpm5-2b-gguf/
- llama.cpp: https://github.com/ggml-org/llama.cpp
- MiniCPM5-1B: https://huggingface.co/openbmb/MiniCPM5-1B

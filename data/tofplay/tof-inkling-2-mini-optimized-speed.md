# TofPlay/Tof-Inkling-2-Mini-Optimized-Speed

## Resumen

Tof-Inkling-2-Mini-Optimized-Speed es un modelo de prediccion multi-token (MTPLX) publicado por el usuario TofPlay en Hugging Face, orientado a ejecucion en Apple Silicon mediante el runtime MLX. El modelo se ha generado con la herramienta MTPLX Forge a partir de un modelo base denominado Tof-Inkling-2-Mini-Optimized-Speed y se distribuye en formato safetensors con cuantizacion de 8 bits y la etiqueta de arquitectura `inkling2_loop`.

Su relevancia principal es practica: propone una tecnica de decodificacion especulativa propia (prediccion de varios tokens por paso) con una aceleracion verificada de 1,82x frente a una linea base autoregresiva en un Apple M3 Max, con profundidad optima D3 y un muestreo concreto (temperatura 0,6, top_p 0,95, top_k 20). El repositorio ocupa 18,2 GB y no incluye informacion sobre parametros, contexto, idiomas ni licencia en los metadatos disponibles.

Se trata de un modelo con cero descargas y cero likes en el momento de la consulta, sin pipeline declarado ni model card detallada mas alla del registro de verificacion del runtime MTPLX.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con prediccion multi-token (etiqueta `inkling2_loop`); detalles internos no disponibles |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8-bit (etiqueta `modelopt`); otras cuantizaciones no disponibles |
| Idiomas soportados | no disponible |
| Licencia | no disponible (la model card remite a un archivo LICENSE no incluido en la informacion proporcionada) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La informacion disponible indica que el modelo sigue un esquema de prediccion multi-token (multi-token prediction, MTP) integrado en el runtime MTPLX para Apple Silicon (MLX). El modelo se ha "forjado" con MTPLX Forge a partir del checkpoint Tof-Inkling-2-Mini-Optimized-Speed, lo que sugiere un proceso de conversion o adaptacion del checkpoint original al formato y runtime MTPLX, no un entrenamiento desde cero documentado.

La verificacion publicada en la model card reporta una profundidad optima de decodificacion D3 (tres tokens especulados por paso) y un multiplicador de 1,82x respecto a la linea base autoregresiva, medido en un Apple M3 Max con muestreo a temperatura 0,6, top_p 0,95 y top_k 20. No se proporcionan datos sobre numero de tokens de entrenamiento, composicion del dataset, tecnicas de alineacion (RLHF, DPO) ni innovaciones adicionales de atencion o arquitectura. El archivo `mtplx_runtime.json` del repositorio contiene el registro completo de verificacion, pero su contenido no esta incluido en la informacion disponible.

## Capacidades

- Generacion de texto autoregresiva y con decodificacion especulativa multi-token (hasta D3 segun la verificacion).
- Aceleracion de inferencia mediante prediccion multi-token: 1,82x frente a la linea base autoregresiva en Apple M3 Max.
- Ejecucion nativa en Apple Silicon a traves del runtime MLX/MTPLX.
- Cuantizacion de 8 bits para reducir huella de memoria.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Capacidades especiales (modo thinking, vision, audio): no disponible.

## Casos de uso

- Chat local en Apple Silicon: el modelo se integra con el comando `mtplx pull` y `mtplx start chat`, permitiendo conversacion interactiva en un Mac con chip M-series sin depender de la nube; la decodificacion multi-token reduce la latencia percibida por token.
- Aceleracion de inferencia en portatiles: gracias a la verificacion de 1,82x sobre la linea base autoregresiva en un M3 Max, es adecuado para prototipos de generacion de texto en equipos de desarrollador con memoria unificada limitada.
- Evaluacion de tecnicas de decodificacion especulativa: util como banco de pruebas para comparar profundidades D1, D2 y D3 del runtime MTPLX y medir el impacto en throughput y calidad de muestreo.
- Integracion en pipelines de generacion por lotes en local: el formato safetensors de 8 bits y el runtime MLX permiten cargar el modelo en scripts de generacion offline para tareas de resumen o reescritura, siempre que se valide la calidad del modelo base.
- Experimentacion academica con prediccion multi-token: el registro `mtplx_runtime.json` y los parametros de muestreo documentados facilitan reproducir la verificacion y estudiar el compromiso entre velocidad y fidelidad de la decodificacion.
- Despliegue en entornos con requisitos de privacidad: al ejecutarse localmente en MLX, el modelo evita el envio de datos a servicios externos, lo que resulta adecuado para prototipos que manejan informacion sensible, sujeto a la licencia no disponible.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El unico dato de rendimiento reportado es el multiplicador de velocidad del runtime MTPLX:

| Metrica | Valor | Entorno |
|---|---|---|
| Multiplicador vs linea base autoregresiva | 1,82x | Apple M3 Max |
| Profundidad optima de prediccion | D3 | Apple M3 Max |
| Configuracion de muestreo | temperatura 0,6, top_p 0,95, top_k 20 | Apple M3 Max |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio ocupa 18,2 GB en disco con cuantizacion de 8 bits, pero el tamano en memoria de inferencia no esta documentado y no debe inferirse del recuento de parametros no verificado.
- GPU recomendadas: Apple Silicon con runtime MLX; la verificacion se realizo en un Apple M3 Max. No hay datos para GPU NVIDIA o AMD.
- Cabe en GPU consumer: si, en equipos Apple Silicon con memoria unificada suficiente para cargar el repositorio de 18,2 GB mas el overhead del runtime; el modelo concreto de chip no esta documentado salvo el M3 Max de la verificacion.
- Opciones de despliegue: runtime MTPLX (comandos `mtplx pull` y `mtplx start chat`) sobre MLX. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles en valores absolutos; solo se reporta el multiplicador relativo de 1,82x frente a la linea base autoregresiva.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria (prediccion multi-token en MLX) ni datos de rendimiento de alternativas que permitan una comparacion rigurosa.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; no hay documentacion sobre datos de entrenamiento ni evaluaciones de sesgo.
- Riesgo de alucinacion: no evaluado en la informacion disponible; debe asumirse el riesgo habitual de los modelos generativos de texto.
- Limitaciones de contexto o idioma: no disponibles; se desconoce la longitud de contexto y los idiomas soportados.
- Restricciones de licencia: la licencia no esta disponible en los metadatos y la model card remite a un archivo LICENSE cuyo contenido no se ha proporcionado; no debe asumirse uso comercial permitido sin verificar dicho archivo.
- El recuento de parametros no esta verificado y no debe usarse para inferir tamano de pesos ni requisitos de VRAM.
- El modelo tiene cero descargas y cero likes, sin pipeline declarado, lo que indica ausencia de validacion por parte de la comunidad.
- La aceleracion de 1,82x esta verificada unicamente en un Apple M3 Max con una configuracion de muestreo concreta; no hay garantia de que se reproduzca en otros chips o parametros.
- El modelo depende del runtime MTPLX y de MLX; no se documenta compatibilidad con otros ecosistemas de inferencia.
- El proceso de "forja" con MTPLX Forge sugiere una conversion del checkpoint original; no hay documentacion sobre posibles cambios de calidad respecto al modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/TofPlay/Tof-Inkling-2-Mini-Optimized-Speed
- Repositorio MTPLX: https://github.com/youssofal/MTPLX

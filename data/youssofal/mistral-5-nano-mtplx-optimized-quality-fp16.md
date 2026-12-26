# Youssofal/Mistral-5-Nano-MTPLX-Optimized-Quality-FP16

## Resumen

Mistral 5 Nano MTPLX Optimized Quality FP16 es un empaquetado para Apple Silicon del modelo NemoChonk-Nano-95B-A7B-Preview publicado por Mistral, un modelo de mezcla de expertos (MoE) de 95,2 mil millones de parametros totales con 6,7 mil millones activos por token y una ventana de contexto de 1 millon de tokens. Lo distribuye el usuario Youssofal bajo la libreria MTPLX y esta pensado para ejecutarse en Macs con chips M1 y M2 mediante el motor MTPLX, que expone APIs compatibles con OpenAI y Anthropic en local.

El pack conserva los pesos de los expertos de Mistral sin modificaciones (MXFP4) y convierte a FP16 el resto de componentes (atencion, capas densas y proyecciones), con un tamano de repositorio de 63,3 GB. Incluye vision (pipeline image-text-to-text), decodificacion especulativa con prediccion multi-token (MTP) y soporte de tool calling orientado a agentes de codigo como Claude Code, Codex, OpenCode, Pi y Hermes. Su relevancia radica en ofrecer una alternativa de maxima fidelidad numerica (divergencia KL media de 0,0049 frente a los pesos originales calculados en 32 bits) para ejecucion local en hardware Apple sin GPU dedicada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) tipo transformer, con modulo de vision |
| Parametros totales | 95,2 mil millones |
| Parametros activos | 6,7 mil millones por token |
| Longitud de contexto | 1.048.576 tokens (1 M) con el modelo completo en memoria; 270.336 tokens con 64 GB de memoria |
| Tipos de cuantizacion | Expertos en MXFP4 (original de Mistral); atencion y capas densas en FP16 |
| Idiomas soportados | 48 idiomas, entre ellos en, fr, de, es, pt, it, ja, ko, ru, zh, ar, fa, id, ms, ne, pl, ro, sr, sv, tr, uk, vi, hi, bn, bg, hr, cs, da, nl, et, fi, el, hu, ga, lv, lt, mt, sk, sl, th, he, ta, te, kn, ml, mr, gu, ur, or |
| Licencia | mistral-5-ecosystem-open-weight-license (etiquetada como "other") |
| Formato de pesos | safetensors (formato del motor MTPLX) |
| Tamano del repositorio | 63,3 GB |
| Modelo base | mistralai/NemoChonk-Nano-95B-A7B-Preview |
| Libreria / runtime | MTPLX (MTPLX 3.2 o superior, macOS 14 o superior) |
| Hardware objetivo | Apple Silicon M1 y M2 con 64 GB o mas (96 GB o mas para el modelo completo en memoria) |

## Arquitectura y entrenamiento

El modelo base es un Mixture-of-Experts con 28 capas y 512 expertos por capa, de los cuales se activan 10 por token, lo que da los 6,7 mil millones de parametros activos sobre un total de 95,2 mil millones. La ventana de contexto alcanza 1.048.576 tokens. El modelo fue preentrenado por Mistral junto con NVIDIA, segun indica la model card, y dispone de capacidades multimodales de imagen a texto, ademas de razonamiento con niveles de esfuerzo configurables (low, high por defecto y xhigh, equivalente al "max" de Mistral). La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

El pack de Youssofal no reentrena el modelo: mantiene los expertos de Mistral byte a byte en MXFP4 y convierte el resto de pesos de BF16 a FP16. La innovacion tecnica destacable es el uso de decodificacion especulativa con prediccion multi-token (MTP) sobre el motor MTPLX, que permite acelerar la generacion en hardware Apple. La fidelidad frente al original en 32 bits se mide con divergencia KL media de 0,0049 y una coincidencia de top-1 del 97,5 % a 8.192 tokens de contexto. El muestreo por defecto es el de Mistral: temperatura 1.0, top-p 1.0 y min-p 0.005.

## Capacidades

- Generacion de texto y razonamiento con niveles de esfuerzo configurables (low, high, xhigh).
- Generacion de codigo orientada a agentes de programacion (integrable con Claude Code, Codex, OpenCode, Pi y Hermes).
- Vision: entrada de imagen y texto (pipeline image-text-to-text).
- Tool calling y function calling, con soporte de llamadas a herramientas en conversaciones multi-turno.
- Razonamiento multi-paso para flujos de agentes.
- Decodificacion especulativa con prediccion multi-token (MTP) para acelerar la inferencia.
- Capacidades multilingues en 48 idiomas, incluidos espanol, frances, aleman, portugues, italiano, japones, coreano, ruso, chino, arabe, hindi y tailandes, entre otros.
- Contexto largo de hasta 1.048.576 tokens con memoria suficiente.
- Servicio local mediante APIs compatibles con OpenAI y Anthropic.

## Casos de uso

- Asistente de programacion local en Mac: el modelo se lanza con `mtplx start claude-code --model Youssofal/Mistral-5-Nano-MTPLX-Optimized-Quality-FP16` y actua como backend de Claude Code, Codex u OpenCode, con tool calling para editar archivos, ejecutar comandos y razonar sobre repositorios largos gracias al contexto de hasta 1 millon de tokens.
- Analisis de codigo en repositorios grandes: la ventana de 1.048.576 tokens permite cargar varios modulos o historiales completos de cambios en una sola sesion sin trocear, algo util para revisiones de codigo y deteccion de dependencias cruzadas.
- Agentes multi-paso autoalojados: mediante `mtplx serve`, el modelo expone APIs compatibles con OpenAI y Anthropic en `127.0.0.1:8000`, lo que permite conectar frameworks de agentes existentes sin cambiar el codigo cliente.
- Procesamiento de documentos con imagenes: al soportar image-text-to-text, puede extraer informacion de capturas, diagramas y documentos escaneados en un flujo local, combinando la lectura visual con la generacion de texto posterior.
- Atencion al cliente multilingue: sus 48 idiomas y el contexto largo permiten gestionar conversaciones multi-turno con historial extenso, manteniendo coherencia en sesiones largas.
- Resumen y analisis de documentos extensos: la ventana de contexto de 1 M tokens admite cargar informes tecnicos, contratos o libros completos y hacer preguntas de seguimiento sin perder trazabilidad.
- Desarrollo offline en entornos sin conectividad: al ejecutarse por completo en un Mac con 96 GB o mas de memoria, el modelo opera sin dependencia de servicios en la nube, adecuado para entornos con requisitos de privacidad.
- Prototipado rapido en investigacion: su fidelidad numerica (divergencia KL de 0,0049 frente a los pesos originales) lo hace adecuado para experimentos que requieren comportamiento cercano a la referencia sin disponer de GPUs dedicadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo aporta metricas de calidad numerica frente a los pesos originales y mediciones de velocidad parciales:

| Metrica | Valor |
|---|---|
| Divergencia KL media (frente al original en 32 bits) | 0,0049 |
| Coincidencia top-1 | 97,5 % |
| Tokens por segundo (M5 Max, Bare Speed, todo en memoria) | 72 |
| Tokens por segundo con 64 GB de memoria (320 de 512 expertos por capa en RAM) | 54 (aproximadamente 70 % de la velocidad completa) |
| Longitud maxima de conversacion con 64 GB | 270.336 tokens |

La model card advierte de que no se ha medido ningun M1 ni M2 real, y que las cifras de velocidad corresponden a un M5 Max limitado a la memoria de Macs de 36, 48 y 64 GB usando el pack Bare Speed, no este pack.

## Requisitos de hardware

- VRAM/RAM: el repositorio ocupa 63,3 GB. Con 96 GB o mas de memoria unificada el modelo cabe completo en RAM; con 64 GB MTPLX lee parte de los expertos desde el SSD (320 de 512 expertos por capa en memoria), con aproximadamente el 70 % de la velocidad completa.
- Hardware objetivo: chips Apple Silicon M1 y M2 con 64 GB o mas. La model card indica que los Macs de 36 GB o menos no lo soportan.
- En consumer GPU: no aplica; el pack esta empaquetado para el runtime MTPLX en Apple Silicon y no se indica soporte para GPUs NVIDIA o AMD.
- Opciones de despliegue: aplicacion MTPLX para macOS, CLI `mtplx start` (con integracion directa para claude-code, codex, opencode, pi y hermes) y `mtplx serve`, que expone APIs compatibles con OpenAI y Anthropic en `127.0.0.1:8000`. Requiere MTPLX 3.2 o superior y macOS 14 o superior. No se indica soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles para M1 y M2. Las cifras referenciadas (72 tokens/s con todo en memoria y 54 tokens/s con 64 GB) se midieron con el pack Bare Speed en un M5 Max, no con este pack ni en el hardware objetivo.

## Comparativa con modelos similares

| Pack | Tamano de descarga | Atencion y capas densas | Divergencia KL media | Coincidencia top-1 | Uso previsto |
|---|---:|---|---:|---:|---|
| Bare Speed FP16 | 56,54 GB | 4-bit | 0,0303 | 93,4 % | El mas rapido y pequeno |
| Optimized Speed FP16 | 59,30 GB | 8-bit | 0,0057 | 97,4 % | Mas cercano al original con tamano casi identico |
| Optimized Quality FP16 (este pack) | 63,33 GB | FP16 | 0,0049 | 97,5 % | Maxima fidelidad numerica |

Los tres packs comparten el mismo modelo base (mistralai/NemoChonk-Nano-95B-A7B-Preview), los expertos MXFP4 de Mistral sin cambios y el runtime MTPLX, y difieren solo en la precision de atencion y capas densas. La model card tambien enlaza variantes no FP16 (Optimized Speed, Bare Speed, Optimized Quality) destinadas a chips M3, M4 y M5. No se dispone de datos comparativos frente a modelos de terceros.

## Limitaciones y advertencias

- Licencia: mistral-5-ecosystem-open-weight-license, etiquetada como "other". Antes de uso comercial es necesario revisar el archivo LICENSE.md del repositorio, ya que la model card no detalla las condiciones.
- Hardware restringido: solo esta empaquetado para Apple Silicon M1 y M2 con 64 GB o mas mediante MTPLX; no es portable a GPUs convencionales ni a runtimes como vLLM o llama.cpp.
- Con 64 GB de memoria el modelo no cabe entero: depende de lectura parcial desde el SSD, lo que reduce velocidad y limita la conversacion a 270.336 tokens frente a los 1.048.576 del modo completo.
- Rendimiento no verificado: no se ha medido ningun M1 ni M2 real; las cifras de velocidad publicadas corresponden a otro pack y a otro chip.
- Riesgo de alucinacion: no se documentan evaluaciones de tasas de alucinacion ni de seguridad en la informacion disponible.
- Sesgos: no hay informacion sobre sesgos conocidos ni sobre la composicion del dataset de preentrenamiento.
- Precedencia: la model card indica que el pack se compara frente a los pesos originales calculados en 32 bits; la diferencia residual (0,0049) se atribuye sobre todo a la aritmetica de 16 bits, lo que implica que la salida no es identica al modelo original.
- Dependencias: requiere MTPLX 3.2 o posterior y macOS 14 o posterior; el recuento de parametros del repositorio aparece marcado como no verificado en los metadatos de Hugging Face.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Youssofal/Mistral-5-Nano-MTPLX-Optimized-Quality-FP16
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Motor MTPLX: https://mtplx.com
- Pack Bare Speed FP16: https://huggingface.co/Youssofal/Mistral-5-Nano-MTPLX-Bare-Speed-FP16
- Pack Optimized Speed FP16: https://huggingface.co/Youssofal/Mistral-5-Nano-MTPLX-Optimized-Speed-FP16
- Pack Optimized Speed: https://huggingface.co/Youssofal/Mistral-5-Nano-MTPLX-Optimized-Speed
- Pack Bare Speed: https://huggingface.co/Youssofal/Mistral-5-Nano-MTPLX-Bare-Speed
- Pack Optimized Quality: https://huggingface.co/Youssofal/Mistral-5-Nano-MTPLX-Optimized-Quality

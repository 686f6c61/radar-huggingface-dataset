# netprojects/Qwen3.8-27B-LayerFit-MLX-3bit

## Resumen

Qwen3.8-27B-LayerFit-MLX-3bit es una cuantización de 3 bits del modelo multimodal Qwen/Qwen3.8-27B, desarrollada por NetProjects (Paris Michalas) específicamente para Apple Silicon. Emplea una técnica propietaria denominada LayerFit, que realiza una búsqueda de precisión por capa para asignar más bits a las partes del modelo que más sufren con la cuantización agresiva, manteniendo un presupuesto de tamaño fijo. El resultado ocupa 13,1 GB en disco y está pensado para Macs con 24 GB de memoria unificada.

El modelo conserva la torre de visión en bf16 y una longitud de contexto de 262.000 tokens, e incluye la cabeza de predicción multi-token (MTP) del modelo original cuantizada a 8 bits para acelerar la decodificación. Se distribuye en formato MLX estándar, por lo que es compatible con mlx-lm, mlx-vlm y LM Studio sin modificaciones. La licencia es Apache-2.0, heredada del modelo base.

Es relevante porque permite ejecutar un modelo multimodal de 28.200 millones de parámetros en hardware de consumo Apple con una degradación de calidad medida y acotada: el autor reporta un 93,5% de coincidencia Top-1 con bf16 y 43/50 en GSM8K-50, con un pico de memoria de 15,0 GB para un prompt de 8.000 tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text), derivada de Qwen3.8-27B; cuantizacion MLX con busqueda por capa (LayerFit) |
| Parametros totales | 28.206.101.232 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 262.000 tokens (262K) |
| Tipos de cuantizacion | 3 bits mixta por capa (LayerFit); torre de vision en bf16; cabeza MTP en 8 bits |
| Idiomas soportados | no disponible (la model card no detalla lista de idiomas) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors en formato MLX (libreria mlx) |

## Arquitectura y entrenamiento

El modelo base Qwen3.8-27B es un transformer multimodal de tipo image-text-to-text. La model card menciona bloques de atencion, bloques de atencion lineal (linear-attention) y MLP por capa, lo que sugiere una arquitectura hibrida con componentes de atencion lineal, aunque no se detalla la proporcion ni el esquema exacto. La torre de vision se mantiene en bf16 en esta cuantizacion.

Esta build no entrena el modelo: cuantiza los pesos del modelo base. La innovacion tecnica es LayerFit, un procedimiento que primero mide la degradacion de cada componente (MLP, atencion, bloques de atencion lineal, embeddings y cabeza de salida) a baja precision y despues distribuye un presupuesto fijo de bits donde mas ayuda. La receta exacta se publica en `layerfit-recipe.json`. Ademas, se incluye la cabeza de prediccion multi-token (MTP) del modelo original a 8 bits, que actua como modelo borrador para decodificacion especulativa. No se dispone de informacion sobre datos de entrenamiento, numero de tokens, composicion del dataset ni procesos de RLHF/DPO en la informacion proporcionada.

## Capacidades

- Generacion de texto conversacional y razonamiento, con modo thinking (etiquetas think) segun la model card.
- Procesamiento de imagenes y texto (pipeline image-text-to-text): descripcion de imagenes y preguntas sobre contenido visual.
- Generacion de codigo, verificado por el autor con 3/3 en pruebas de coding.
- Tool calling / function calling, verificado con 3/3 en pruebas de llamadas a herramientas.
- Razonamiento matematico basico (GSM8K-50: 43/50 con thinking desactivado).
- Decodificacion acelerada mediante MTP (multi-token prediction) como modelo borrador.
- Capacidades multilingues: no disponibles en detalle; el harness de evaluacion menciona passages en ingles, otros idiomas, codigo, tool calls y matematicas.

## Casos de uso

- Asistente local en Mac: ejecutar un modelo de 28B multimodal en un Mac de 24 GB con mlx-lm o LM Studio, manteniendo los datos en el dispositivo y sin dependencia de la nube.
- Analisis de imagenes y documentos: usar la torre de vision en bf16 para describir fotos, extraer informacion de capturas o responder preguntas sobre diagramas desde la CLI de mlx-vlm.
- Generacion de codigo en local: integrar el modelo en flujos de trabajo de desarrollo en Apple Silicon para autocompletar funciones, explicar codigo o generar tests, con soporte de tool calling verificado.
- Automatizacion con agentes: aprovechar el soporte de function calling y el modo thinking para construir agentes multi-paso que invoquen herramientas locales.
- Procesamiento de contexto largo: analizar documentos extensos o conversaciones multi-turno gracias a la ventana de 262K tokens, con un pico de 15 GB para prompts de 8K.
- Inferencia de baja latencia en portatil: usar la decodificacion MTP para obtener aproximadamente 51 tok/s en un M5 Max, adecuado para asistentes interactivos.
- Prototipado e investigacion: evaluar el comportamiento de un modelo multimodal grande cuantizado a 3 bits con una receta reproducible (`layerfit-recipe.json`) en entornos academicos o de I+D.

## Benchmarks y rendimiento

Datos publicados por el autor en la model card (harness propio: solo pesos de lenguaje, 32 pasajes de 512 tokens en ingles, otros idiomas, codigo, tool calls y matematicas, frente a su conversion MLX bf16; GSM8K-50 con thinking desactivado):

| Prueba | 3-bit estandar | LayerFit 3-bit |
|---|---|---|
| Coincidencia Top-1 con bf16 | 84,4% | 88,6% |
| Error KL | baseline | 38% menor |
| GSM8K-50 | 44/50 | 45/50 |

Metricas de esta build concreta:

| Metrica | Valor |
|---|---|
| Coincidencia Top-1 con bf16 (12 prompts) | 93,5% (KL 0,061) |
| GSM8K-50 (thinking off) | 43/50 |
| Tool calls (coding / thinking / imagen) | 3/3, 2/2, pasa |
| Pico de memoria con prompt de 8K | 15,0 GB |
| Decodificacion en M5 Max | 41 tok/s; 51 tok/s con MTP |

Para los resultados de benchmarks propios de Qwen, la model card remite a la ficha de Qwen3.8-27B.

## Requisitos de hardware

- Memoria: 13,1 GB en disco; pico de 15,0 GB con prompt de 8K tokens. Pensado para Macs con 24 GB de memoria unificada.
- GPU: Apple Silicon exclusivamente (formato MLX). No aplica a GPU NVIDIA o AMD.
- Cabe en GPU de consumo: si, en Macs de 24 GB o mas. Existen builds alternativos del mismo autor para 16 GB (2-bit y 2.5-bit), 32 GB (4-bit) y 48 GB o mas (6-bit/8-bit uniformes de lmstudio-community o mlx-community).
- Despliegue: mlx-lm, mlx-vlm y LM Studio. No compatible con vLLM, llama.cpp, Ollama ni TGI por el formato MLX.
- Latencia y throughput: 41 tok/s en M5 Max, 51 tok/s con MTP (cifra indicativa, maquina no silenciosa).
- Ajuste opcional: `sudo sysctl iogpu.wired_limit_mb=12800` para ampliar el limite de memoria de GPU (efecto hasta reinicio).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Plataforma |
|---|---|---|---|---|---|
| Qwen3.8-27B-LayerFit-MLX-3bit (este) | 28,2B | 262K | 3-bit mixta + vision bf16 | Apache-2.0 | Apple Silicon (MLX) |
| Qwen3.8-27B-LayerFit-MLX-2bit | 28,2B | 262K | 2-bit (solo texto) | Apache-2.0 | Apple Silicon (MLX) |
| Qwen3.8-27B-LayerFit-MLX-4bit | 28,2B | 262K | 4-bit | Apache-2.0 | Apple Silicon (MLX) |
| Builds uniformes 6-bit/8-bit (lmstudio-community, mlx-community) | 28,2B | 262K | 6-bit / 8-bit uniforme | Apache-2.0 | Apple Silicon (MLX) |

No se dispone de datos de rendimiento comparativo frente a modelos de otros fabricantes en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion a 3 bits introduce degradacion: 93,5% de coincidencia Top-1 con bf16 y KL de 0,061 en la prueba del autor; no es equivalente al modelo en bf16.
- El rendimiento en GSM8K-50 baja de 45/50 (LayerFit) a 43/50 en esta build concreta, lo que indica variabilidad entre ejecuciones y prompts.
- Solo funciona en Apple Silicon con MLX; no es desplegable en infraestructura NVIDIA ni en servidores x86 convencionales.
- La model card no documenta sesgos conocidos, riesgos de alucinacion especificos ni lista de idiomas soportados.
- Los benchmarks son del autor, con harness propio y muestra pequena (12 prompts, 50 preguntas de GSM8K); no sustituyen a una evaluacion independiente.
- Licencia Apache-2.0 permite uso comercial, pero se debe conservar LICENSE y NOTICE; LayerFit es marca registrada de NetProjects y el proyecto no esta afiliado a Alibaba Cloud ni al equipo de Qwen.
- El pico de memoria de 15 GB con prompts de 8K deja poco margen en Macs de 24 GB; prompts mas largos pueden requerir ajustes del limite de memoria de GPU.

## Enlaces

- Hugging Face: https://huggingface.co/netprojects/Qwen3.8-27B-LayerFit-MLX-3bit
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Build 2-bit: https://huggingface.co/netprojects/Qwen3.8-27B-LayerFit-MLX-2bit
- Build 2.5-bit: https://huggingface.co/netprojects/Qwen3.8-27B-LayerFit-MLX-2.5bit
- Build 4-bit: https://huggingface.co/netprojects/Qwen3.8-27B-LayerFit-MLX-4bit
- Coleccion LayerFit MLX builds: https://huggingface.co/collections/netprojects/layerfit-mlx-builds-6b0ad24ace6f450872d036e5
- Perfil del autor: https://huggingface.co/netprojects
- Sitio del autor: https://netprojects.com

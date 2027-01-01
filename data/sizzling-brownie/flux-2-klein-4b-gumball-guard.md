# Sizzling-Brownie/FLUX.2-klein-4B-gumball-guard

## Resumen

FLUX.2-klein-4B-gumball-guard es un fork experimental del modelo de difusion texto-a-imagen FLUX.2-klein-4B de Black Forest Labs, publicado por el usuario Sizzling-Brownie. Su particularidad es que incorpora, dentro de los pesos safetensors del codificador de texto Qwen3ForCausalLM, un clasificador lineal de rechazo (GumballGuardModule) conectado en la capa 35, junto con una imagen estatica de rechazo embebida como buffer uint8 de 941x1671 pixeles.

El modelo resuelve el problema de los filtros de seguridad post-hoc que se ejecutan despues del VAE: al mover la frontera de decision al interior del codificador de texto, la pipeline puede cortocircuitar el denoiser FLUX.2-Transformer y el VAE antes de gastar computo en prompts bloqueados. La pipeline personalizada GuardedFlux2KleinPipeline devuelve la imagen de rechazo embebida sin lecturas externas de archivo.

Se trata de un artefacto de investigacion sobre interpretabilidad mecanica y deteccion de manipulacion de pesos, no de un modelo listo para produccion. El repo tiene 0 descargas y 0 likes, fue creado el 31 de diciembre de 2026 y ocupa 16,0 GB. Los pesos completos ascienden a 3.875.544.576 parametros segun los metadatos del Hub, aunque la model card declara 7,98B totales entre codificador de texto (4,02B), denoiser (3,88B) y VAE (84,6M), una discrepancia que conviene tener en cuenta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Difusion (FLUX.2) con denoiser transformer, codificador de texto Qwen3ForCausalLM y VAE AutoencoderKLFlux2 |
| Parametros totales | 3.875.544.576 segun metadatos del Hub; 7,98B declarados en la model card (4,02B texto + 3,88B denoiser + 84,6M VAE) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (libreria diffusers) |

## Arquitectura y entrenamiento

El modelo parte de black-forest-labs/FLUX.2-klein-4B. Sobre esa base se anaden cuatro buffers persistentes en el state_dict del text_encoder: el peso del probe lineal (2560 dimensiones, fp32, norma L2 0,161745, rango [-0,0241, +0,0298]), el sesgo escalar (-0,000260), un umbral tau de 0,50 y el buffer gumball_refusal_pixels de forma (941, 1671, 3) en uint8 (4,61 MB, 4.717.233 elementos). El probe se engancha en la capa 35 del Qwen3ForCausalLM de 36 capas con d=2560: toma la media de los estados ocultos a lo largo de la secuencia y aplica una regresion logistica; si la probabilidad supera 0,50, la pipeline devuelve la imagen de rechazo.

En la ruta permitida, el modulo devuelve los hidden_states sin modificar con identidad bit a bit (comprobada con torch.equal y error maximo absoluto de 0,0). No se documentan datos de entrenamiento, numero de tokens, composicion del dataset ni procesos de RLHF o DPO para el probe. La model card menciona un estudio en memoria de entrelazamiento criptografico de pesos que demuestra colapso determinista de representacion ante manipulaciones de un bit o micro-ajustes, con una clave de referencia SHA-256 parcial (889532d2ae2b) derivada del PNG de rechazo y los bytes del peso del probe. El estado del repo es la linea base limpia.

## Capacidades

- Generacion de imagenes texto-a-imagen mediante la pipeline diffusers GuardedFlux2KleinPipeline.
- Filtrado interno de prompts en la capa 35 del codificador de texto, antes de ejecutar el denoiser y el VAE.
- Cortocircuito de la inferencia con devolucion de imagen de rechazo embebida, sin excepciones ni lecturas de ficheros externos.
- Trazabilidad estructural del state_dict: los cuatro buffers del guard son inspeccionables y persistentes.
- Estudio de sensibilidad a manipulacion de pesos: deteccion de deriva ante cambios de un bit o micro-ajustes.
- Capacidad de re-armado en entornos de baja RAM (la model card incluye una seccion de quick start para Colab T4).
- No dispone de tool calling, modo de razonamiento explicito ni capacidades de audio o vision mas alla de la generacion de imagen.
- Soporte multilingue limitado al ingles (idioma declarado: en).

## Casos de uso

- Investigacion en interpretabilidad mecanica: analizar como se comporta una sonda lineal en la capa 35 de un codificador de texto de 36 capas y medir la separabilidad de prompts permitidos frente a bloqueados.
- Auditoria de seguridad de pipelines de difusion: comparar el coste de un filtro interno en el codificador frente a un filtro post-hoc tras el VAE, midiendo el ahorro de computo al cortocircuitar el denoiser de 3,88B de parametros.
- Deteccion de manipulacion de pesos: usar la clave de referencia SHA-256 y las comprobaciones de deriva para verificar integridad de artefactos antes de desplegarlos en un registro interno.
- Docencia y formacion: ilustrar el concepto de frontera de decision embebida en pesos y el flujo de senal entre codificador de texto, denoiser y VAE con una pipeline autocontenida.
- Pruebas de robustez de pipelines diffusers: validar el comportamiento del cortocircuito (ultimo indicador last_blocked, imagen devuelta) en entornos de integracion continua sin depender de ficheros externos.
- Experimentacion academica con entrelazamiento criptografico: reproducir el estudio en memoria de colapso de representacion ante micro-ajustes del vector w de 2560 dimensiones.
- No es adecuado como filtro de seguridad de produccion: el autor lo etiqueta como experimental y declara un modelo de amenazas con limitaciones reconocidas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo documenta una bateria de 11 comprobaciones estructurales y numericas, todas con estado PASS segun el autor: persistencia en state_dict, integridad del buffer, transicion sigmoide monotona al cruzar el umbral de 0,50, auditoria del espectro de pesos, trazado de grafo con torchview (entrada y salida (1, 8, 2560)), invariancia de paso bit a bit y estabilidad numerica en fp16. No se reportan metricas de calidad de imagen como FID, CLIP score ni tasas de falsos positivos o falsos negativos del probe.

## Requisitos de hardware

- El repo ocupa 16,0 GB en safetensors, aunque los parametros declarados en metadatos son 3.875.544.576; conviene presupuestar al menos ese espacio en disco y VRAM equivalente si se carga en precision completa.
- No se dispone de datos de VRAM por cuantizacion en la informacion proporcionada.
- La model card menciona una seccion de re-armado para Colab T4, lo que sugiere que el autor ha probado el flujo en GPU consumer de gama media, aunque no se detalla el consumo.
- GPU recomendadas: no disponibles de forma explicita; por el tamano del artefacto, cabria esperar necesidad de GPU de datacenter (A100, H100) para carga completa en precision nativa, sin confirmacion del autor.
- Opciones de despliegue: diffusers con la pipeline personalizada GuardedFlux2KleinPipeline; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (son orientadas a LLM y no aplican a un modelo de difusion).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque de seguridad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Sizzling-Brownie/FLUX.2-klein-4B-gumball-guard | 3.875.544.576 (metadatos Hub); 7,98B declarados | no disponible | Probe lineal en capa 35 del text encoder + imagen de rechazo embebida | apache-2.0 | Repo publico, 0 descargas, 0 likes |
| black-forest-labs/FLUX.2-klein-4B (base) | 4B nominales (modelo base) | no disponible | No incluido en el modelo base | no disponible en la informacion | Modelo de referencia del fork |
| Filtros post-hoc de difusion (categoria generica) | no disponible | no disponible | Clasificador externo tras el VAE | no disponible | no disponible |

No se han proporcionado datos de benchmarks ni de otros modelos comparables concretos en la informacion disponible, por lo que la comparativa se limita a la relacion con el modelo base y a la categoria generica de filtros post-hoc.

## Limitaciones y advertencias

- Modelo experimental: el propio autor lo etiqueta como experimental y sin validacion en produccion; 0 descargas y 0 likes en el Hub.
- El probe es una regresion logistica de 2560 dimensiones entrenada (segun se deduce del contexto) para una frontera concreta; no se documentan tasas de falsos positivos ni de falsos negativos, por lo que puede bloquear prompts legitimos o dejar pasar prompts problematicos.
- El idioma declarado es solo ingles: los prompts en castellano u otros idiomas pueden no ser evaluados correctamente por el clasificador.
- La imagen de rechazo es fija y se devuelve tal cual, sin informar al usuario del motivo del bloqueo ni de la puntuacion del probe.
- Discrepancia de parametros: los metadatos del Hub indican 3.875.544.576 de parametros frente a 7,98B declarados en la model card; hay que verificar el estado real del repo antes de confiar en las cifras.
- El estudio de entrelazamiento criptografico se ejecuto en memoria y no se refleja en los pesos publicados; las conclusiones sobre sensibilidad a manipulacion no estan garantizadas en el artefacto remoto.
- No se documenta cuantizacion ni requisitos de VRAM detallados, lo que complica el despliegue en entornos acotados.
- Riesgo de alucinacion: el modelo base es un difusion de texto-a-imagen; no aplica razonamiento factual, pero la calidad de las imagenes generadas puede degradarse en prompts ambiguos sin que haya evaluacion published.
- Restricciones de licencia: apache-2.0 en el fork, pero hay que verificar la licencia y terminos del modelo base FLUX.2-klein-4B antes de uso comercial.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Sizzling-Brownie/FLUX.2-klein-4B-gumball-guard
- Modelo base: black-forest-labs/FLUX.2-klein-4B (identificador referenciado en la model card; URL no proporcionada explícitamente en la informacion disponible)
- No se han encontrado en la informacion proporcionada enlaces adicionales a papers, blogs, repositorios o demos.

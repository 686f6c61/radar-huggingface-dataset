# Vintageitself/Soter-12B-Vision

## Resumen

Soter-12B-Vision es un adaptador LoRA de investigacion desarrollado por el usuario Vintageitself sobre el modelo base Pixtral-12B de Mistral Experimental, orientado al triaje de evidencias de seguridad defensiva en centros de operaciones de seguridad (SOC). No es un modelo nuevo entrenado desde cero: se distribuyen unicamente los pesos del adaptador (unos 19,7 MB en SafeTensors) y la configuracion PEFT, con rango 8 y alpha 16, sobre la revision fija `c2756cbbb9422eba9f6c5c439a214b0392dfc998` de Pixtral-12B.

El modelo recibe un registro de texto o una captura de pantalla sintetica y devuelve un JSON estructurado con tres claves obligatorias: `case_id`, `decision` (restringida a `review`, `benign` o `insufficient`) y una accion defensiva propuesta para revision humana. El entrenamiento se realizo con un conjunto piloto muy pequeno de 96 casos ficticios (72 de entrenamiento y 24 de evaluacion), con 72 pasos de optimizacion, cuantizacion 4-bit del modelo congelado y FP16 sobre una GPU Kaggle T4.

Su relevancia actual es limitada pero ilustrativa: demuestra que un adaptador LoRA de bajo coste y entrenado en hardware de consumo puede imponer un esquema de salida estricto en un modelo multimodal grande donde el base fallaba el formato en los 24 casos de evaluacion. Los resultados son un piloto sintetico y no constituyen evidencia de precision general en ciberseguridad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT, rango 8, alpha 16) sobre Pixtral-12B, transformer multimodal vision-lenguaje |
| Parametros totales | 12.687.654.912 (del base congelado segun el log de entrenamiento) |
| Parametros activos | 4.915.200 entrenables en el adaptador (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | Cuantizacion 4-bit NF4 con doble cuantizacion usada en entrenamiento e inferencia de ejemplo (bitsandbytes); no se distribuyen pesos cuantizados |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 (el adaptador hereda las obligaciones del modelo base) |
| Formato de pesos | SafeTensors (adaptador LoRA) y configuracion PEFT; no se redistribuye el base ni se ofrece GGUF |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Pixtral-12B, un modelo multimodal de tipo vision-lenguaje cargado en Transformers como `LlavaForConditionalGeneration`, con el procesador fijado a la revision `c2756cbbb9422eba9f6c5c439a214b0392dfc998`. El entrenamiento congela el base en cuantizacion 4-bit y actualiza unicamente 4.915.200 parametros del adaptador LoRA con rango 8 y alpha 16. No se emplearon tecnicas de RLHF ni DPO segun la informacion disponible; el ajuste es supervisado sobre pares de entrada y JSON de salida.

Los datos proceden de 96 registros ficticios de casos SOC defensivos, repartidos de forma equitativa entre modalidad de texto e imagen: 72 para entrenamiento y 24 retenidos para evaluacion. El entrenamiento consta de 72 pasos de optimizacion con semilla 29, ejecutado en FP16 sobre una Kaggle T4 con cuantizacion 4-bit del base. La perdida final del ultimo paso de entrenamiento fue 0,715 (no es perdida de validacion). No se documentan innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Clasificacion en conjunto cerrado de registros defensivos en tres decisiones: `review`, `benign` o `insufficient`.
- Generacion de JSON estricto con las tres claves exigidas (`case_id`, `decision`, accion defensiva no vacia).
- Procesamiento multimodal: acepta registros de texto y capturas de pantalla sinteticas.
- Propuesta de una accion defensiva prudente para revision humana, sin ejecutar acciones.
- Soporte de conversacion mediante plantilla de chat del procesador de Pixtral.
- Capacidad multilingue limitada al ingles segun la metadata del repositorio.
- No incorpora tool calling, acceso a red, agentes ni automatizacion de remediacion.
- No es un escaner, un agente de descubrimiento de vulnerabilidades ni una herramienta de ataque.

## Casos de uso

- Triaje asistido de alertas SOC en entornos de laboratorio: el adaptador recibe un registro sintetico o autorizado y devuelve una decision y una accion propuesta que un analista revisa antes de actuar, gracias al esquema JSON estricto que facilita su integracion en un pipeline de revision humana.
- Prototipado de flujos de revision con evidencia visual: permite experimentar con capturas de pantalla sinteticas como entrada y observar la salida estructurada para disenar interfaces de triaje, aunque la precision en imagen es inferior a la de texto (7 de 12 aciertos frente a 11 de 12).
- Investigacion academica sobre adaptadores LoRA en dominios de seguridad defensiva: el repositorio incluye el historial de entrenamiento y los conteos exactos de evaluacion, lo que permite reproducir el experimento en una T4 y estudiar el efecto de la cuantizacion 4-bit en un modelo multimodal de 12,7 mil millones de parametros.
- Evaluacion de tecnicas de imponer formatos de salida estrictos: sirve como caso de estudio de como un LoRA de rango 8 puede hacer que un base que fallaba el esquema JSON en los 24 casos pase a producirlo en los 24, con 18 decisiones correctas.
- Generacion de conjuntos de datos sinteticos de entrenamiento: las salidas estructuradas y el esquema cerrado permiten generar borradores de casos etiquetados que luego se validan manualmente antes de incorporarlos a un corpus mayor.
- Demostraciones didacticas de despliegue PEFT en hardware modesto: el ejemplo de inferencia con `Transformers`, `PEFT`, `Accelerate` y `bitsandbytes` en una sola GPU T4 con unos 9,25 GiB asignados durante el primer paso hacia atras sirve para ilustrar cargas 4-bit NF4 con doble cuantizacion.

## Benchmarks y rendimiento

Evaluacion interna del piloto (24 casos retenidos, 12 de texto y 12 de imagen, esquema JSON estricto):

| Modalidad | Casos | Base: JSON valido | Adaptador: JSON valido | Adaptador: case_id y decision correctos |
|---|---:|---:|---:|---:|
| Texto | 12 | 0 | 12 | 11 |
| Imagen | 12 | 0 | 12 | 7 |
| Total | 24 | 0 | 24 | 18 |

- Precision conjunta del adaptador: 75 % (18 de 24) en este piloto sintetico.
- Perdida final del ultimo paso de entrenamiento: 0,715 (no es perdida de validacion).
- Prueba de recarga del checkpoint guardado en la misma sesion T4: verificacion SHA-256 y reproduccion exacta de las cuatro salidas muestreadas (dos de texto, dos de imagen); las cuatro fueron JSON valido con `case_id` correcto y dos de cuatro decisiones correctas.
- La correccion de la accion propuesta no se puntuo automaticamente.
- No se han publicado resultados de benchmarks externos (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, ni validacion independiente de terceros.

## Requisitos de hardware

- El adaptador pesa unos 19,7 MB; el requisito real de memoria lo marca el modelo base Pixtral-12B en la precision elegida.
- Durante el entrenamiento piloto, con base en 4-bit y FP16, se asignaron aproximadamente 9,25 GiB en una unica Kaggle T4 durante el primer paso hacia atras; esta observacion no es un benchmark exhaustivo de memoria de inferencia.
- Configuracion de referencia del autor: cuantizacion 4-bit NF4 con doble cuantizacion, tipo de computo FP16 y `device_map` a una sola GPU.
- Encaje en GPU de consumo: no disponible de forma explicita; la T4 utilizada pertenece a la gama de centro de datos de entrada y sugiere que el modelo cabe en GPUs con al menos unos 10-12 GiB en 4-bit, aunque el fabricante del adaptador no ofrece una tabla por modelo (A100, H100, RTX 4090, etc.).
- Opciones de despliegue documentadas: Transformers 4.x, PEFT, Accelerate, bitsandbytes y PyTorch con CUDA en un entorno aislado. No se mencionan vLLM, llama.cpp, Ollama ni TGI, y no se distribuye GGUF.
- Latencia y rendimiento: no disponibles en la informacion proporcionada.
- Se necesita descargar el base `mistral-experimental/pixtral-12b` en la revision fijada y el adaptador en un directorio local (por ejemplo, `./soter-adapter`).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Soter-12B-Vision | 4,9 M entrenables sobre base de 12,7 mil millones | No disponible | LoRA multimodal para triaje SOC | Apache 2.0 | Adaptador en Hugging Face; requiere base Pixtral-12B |
| Pixtral-12B (base) | 12,7 mil millones | No disponible en esta ficha | Modelo multimodal general de Mistral Experimental | Apache 2.0 | Disponible en Hugging Face |
| Alternativas especificas de triaje SOC multimodal | No disponible | No disponible | No disponible | No disponible | No disponible |

La comparativa se limita al modelo base porque la informacion proporcionada no incluye otros modelos de la misma categoria. Frente al base, el adaptador anade el esquema JSON cerrado y la clasificacion en tres decisiones, con un coste de 4,9 M de parametros entrenables.

## Limitaciones y advertencias

- Los datos de entrenamiento y evaluacion son sinteticos y muy limitados (96 casos en total); el 75 % de precision conjunta no debe interpretarse como precision general en ciberseguridad.
- El modelo puede alucinar evidencias o recomendar acciones incorrectas, con especial incidencia en capturas de pantalla (7 de 12 aciertos en imagen frente a 11 de 12 en texto).
- La salida debe tratarse como una sugerencia no confiable: no se debe automatizar remediacion, decisiones de acceso, pruebas de seguridad, escalado de incidentes ni acciones derivadas de la salida.
- La correccion de la accion defensiva propuesta no se evaluo automaticamente.
- El adaptador no incorpora acceso a red ni herramientas; no es un escaner, agente de descubrimiento de vulnerabilidades, kit de ataque, generador de malware ni sustituto de un analista.
- El fallo del base en los 24 casos se refiere al formato estricto, no demuestra que sus juicios subyacentes fuesen incorrectos.
- Sesgos conocidos: no disponibles en la informacion proporcionada; al estar entrenado solo en ingles, no hay garantia de comportamiento en castellano u otros idiomas.
- La longitud de contexto del base no se documenta en esta ficha.
- El procesador fijado emite un aviso de regex del tokenizador al recargar; se mantuvieron los ajustes originales para preservar el experimento y no se han evaluado configuraciones alternativas de tokenizador.
- Restricciones de licencia: el adaptador es Apache 2.0 y hereda las obligaciones del modelo base; se requiere atribucion a Mistral AI / Mistral Experimental por Pixtral 12B.
- No se debe enviar secretos de clientes, credenciales ni registros privados a servicios de inferencia de terceros sin autorizacion.
- Se recomienda disponer de un conjunto de validacion separado antes de cualquier consideracion operativa; el adaptador se publica como experimental y sin garantia.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Vintageitself/Soter-12B-Vision
- Modelo base: https://huggingface.co/mistral-experimental/pixtral-12b/tree/c2756cbbb9422eba9f6c5c439a214b0392dfc998
- Papers, blogs, repositorios adicionales y demos: no disponibles en la informacion proporcionada.

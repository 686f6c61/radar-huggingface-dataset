# webmp3/Sakura-Fara1.5-4B-GGUF

## Resumen

Sakura-Fara1.5-4B-GGUF es un conjunto de tres cuantizaciones GGUF en distintos tamanos realizadas por el usuario webmp3 a partir de los pesos BF16 de microsoft/Fara1.5-4B, un modelo multimodal de la familia de agentes de uso de ordenador de Microsoft orientado a la navegacion web. Fara1.5-4B se construye sobre una base Qwen3.5, es capaz de leer capturas de pantalla del navegador y emitir llamadas a herramientas estructuradas, y cuenta con 4.205.751.296 parametros segun los metadatos del Hub.

El repositorio destaca por un metodo de cuantizacion mixta que asigna el presupuesto de bits por tensor a partir de la sensibilidad medida con divergencia KL real, en lugar de aplicar reglas fijas. Frente a las cuantizaciones de referencia de bartowski del mismo tamano, el autor reporta reducciones de divergencia KL del 40 % (1,89 GiB frente a IQ3_XXS), del 14 % (2,29 GiB frente a IQ4_XS) y del 42 % (2,66 GiB frente a Q4_K_M). Es relevante ahora porque permite ejecutar un agente de uso de ordenador multimodal en equipos con presupuesto de memoria muy ajustado, con arquitectura y formatos compatibles con llama.cpp.

Se trata de una cuantizacion comunitaria independiente y no de un lanzamiento oficial de Microsoft. La licencia declarada es MIT y el pipeline del Hub es image-text-to-text. El repositorio incluye ademas un proyector de vision `mmproj-Fara1.5-4B-f16.gguf`, sin cambios respecto a la conversion F16 de bartowski.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Qwen3.5, multimodal imagen-texto segun la model card) |
| Parametros totales | 4.205.751.296 (4,21 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF mixtos: IQ4_XS, IQ3_S, Q3_K, Q4_K, IQ3_XXS, Q5_K segun el archivo; proyector de vision en F16 |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (safetensors no disponible en este repositorio) |

Detalle de los tres archivos:

| Archivo | Tamano | bits/weight | KLD en | KLD dev | KLD wiki | Mismo token top (media) | Tipos de tensor por tamano |
|---|---:|---:|---:|---:|---:|---:|---|
| `Sakura-Fara1.5-4B-1.89GiB.gguf` | 1,88 GiB | 3,83 | 0,0968 | 0,0898 | 0,1496 | 86,9 % | IQ4_XS 35 %, IQ3_S 33 %, Q3_K 14 %, Q4_K 12 %, IQ3_XXS 3 %, Q5_K 2 % |
| `Sakura-Fara1.5-4B-2.29GiB.gguf` | 2,28 GiB | 4,65 | 0,0332 | 0,0303 | 0,0484 | 92,6 % | IQ4_XS 63 %, Q5_K 36 % |
| `Sakura-Fara1.5-4B-2.66GiB.gguf` | 2,65 GiB | 5,42 | 0,0136 | 0,0160 | 0,0216 | 95,2 % | Q5_K 92 %, IQ4_XS 7 % |

## Arquitectura y entrenamiento

La model card no describe en detalle la arquitectura interna del modelo base, solo indica que Fara1.5-4B parte de Qwen3.5, es multimodal (lectura de capturas de pantalla del navegador) y genera llamadas a herramientas estructuradas. Los metadatos del repositorio declaran 4.205.751.296 parametros y la existencia de capas de prediccion de multiples tokens (multi-token prediction), que el autor mantiene en alta precision durante la cuantizacion. No se dispone de datos sobre numero de tokens de entrenamiento, composicion del dataset ni uso de RLHF o DPO.

La innovacion tecnica de este repositorio reside en el proceso de cuantizacion, no en el entrenamiento. El autor parte del GGUF BF16 y la importance matrix de bartowski/Fara1.5-4B-GGUF, ambos usados sin cambios. Cada matriz de pesos grande se cuantiza una vez por cada tipo candidato (Q2_K, IQ2_S, IQ3_XXS, IQ3_S, Q3_K, IQ4_XS, Q4_K, Q5_K, Q6_K, Q8_0) con `llama-quantize` y la importance matrix; el error de cada opcion se estima por matriz ponderado por importancia y se escala por un factor de sensibilidad medido con divergencia KL real, desplazando cada grupo de tensores (por ejemplo, proyecciones down del FFN, proyecciones value de atencion, primeras y ultimas capas) aisladamente a un tipo de menos bits y comparando la KL resultante con su error de cuantizacion. Despues, un problema exacto de mochila multiple-choice sobre bytes elige un tipo por matriz para cada tamano objetivo y el modelo final se ensambla a partir de los tensores almacenados sin recuantizar. Las normas, los tensores pequenos y las capas de prediccion de multiples tokens permanecen en alta precision. El autor no publica las elecciones por tensor.

## Capacidades

- Comprension de capturas de pantalla del navegador como entrada multimodal junto con texto (pipeline image-text-to-text).
- Generacion de llamadas a herramientas estructuradas, apropiadas para agentes de uso de ordenador.
- Navegacion web automatizada dentro de la familia de agentes de uso de ordenador de Microsoft (Fara).
- Conversacion multi-turno (etiqueta conversational en el Hub).
- Capacidades de razonamiento, codigo, matematicas o multilingues: no disponibles en la informacion proporcionada.
- Compatibilidad con endpoints del Hub (etiqueta endpoints_compatible).
- Modo thinking: no disponible.

## Casos de uso

- Automatizacion de tareas de navegacion web: el modelo puede leer capturas de pantalla de una sesion de navegador y emitir llamadas a herramientas estructuradas para hacer clic, escribir o navegar, lo que permite construir agentes de uso de ordenador ejecutados localmente en llama.cpp.
- Pruebas de extremo a extremo de interfaces web en CI: al operar sobre la UI renderizada mediante capturas, puede usarse para verificar flujos de usuario reales en pipelines de integracion, desplegado en un contenedor con el archivo de 2,29 GiB.
- Asistentes de escritorio en portatiles sin GPU dedicada: el archivo de 1,89 GiB (3,83 bits/weight) ocupa menos de 2 GiB, viable en CPU con llama.cpp para prototipos de automatizacion personal.
- Entornos con presupuesto de memoria estricto en produccion: el archivo de 2,66 GiB mantiene 95,2 % de coincidencia en el token top frente al BF16 y converge al original (KLD medio en torno a 0,017), util cuando la huella del modelo debe quedar por debajo de 3 GiB.
- Investigacion de cuantizacion: los datos de KL y PPL publicados por el autor sobre tres textos de validacion (en, dev, wiki) sirven como referencia reproducible para evaluar metodos de asignacion de bits guiados por sensibilidad.
- Agentes multimodales en sandbox: la propia documentacion de Microsoft recomienda ejecutar el modelo dentro de un sandbox con monitorizacion (MagenticLite), escenario compatible con el despliegue local de las cuantizaciones.
- Evaluacion comparativa de calidad de cuantizacion en laboratorio: el repositorio permite replicar mediciones con `llama-perplexity` frente a las cuantizaciones de bartowski en igualdad de condiciones (mismos textos, contexto y fragmentos).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la informacion disponible. La model card solo reporta metricas de fidelidad de cuantizacion (divergencia KL y perplejidad de `llama-perplexity` con 12 fragmentos de 512 tokens por texto; PPL del BF16 de referencia: en 2,169, dev 2,242, wiki 10,998).

| Cuantizacion | Origen | Tamano | KLD en | KLD dev | KLD wiki | PPL en | Mismo token top (media) |
|---|---|---:|---:|---:|---:|---:|---:|
| Sakura 1.89GiB | este repositorio | 1,89 GiB | 0,0968 | 0,0898 | 0,1496 | 2,262 | 86,9 % |
| IQ3_XXS | bartowski (imatrix) | 1,97 GiB | 0,1590 | 0,1526 | 0,2436 | 2,368 | 84,7 % |
| Sakura 2.29GiB | este repositorio | 2,29 GiB | 0,0332 | 0,0303 | 0,0484 | 2,201 | 92,6 % |
| IQ4_XS | bartowski (imatrix) | 2,37 GiB | 0,0425 | 0,0364 | 0,0505 | 2,211 | 92,2 % |
| Sakura 2.66GiB | este repositorio | 2,66 GiB | 0,0136 | 0,0160 | 0,0216 | 2,177 | 95,2 % |
| Q4_K_M | bartowski (imatrix) | 2,69 GiB | 0,0257 | 0,0266 | 0,0351 | 2,186 | 93,9 % |
| Q5_K_M | bartowski (imatrix) | 3,09 GiB | 0,0086 | 0,0077 | 0,0103 | 2,173 | 96,8 % |

Nota del autor: la medicion es unica, en una sola maquina, y las diferencias pequenas de KLD a tamano similar no constituyen una clasificacion de calidad. Solo se mide con KL y perplejidad en textos cortos de validacion, no con benchmarks de tarea.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos ocupan 1,88 GiB (3,83 bits/weight), 2,28 GiB (4,65 bits/weight) o 2,65 GiB (5,42 bits/weight), sin contar la cache KV ni el proyector de vision `mmproj-Fara1.5-4B-f16.gguf`.
- Tamano del repositorio completo: 8,0 GB, incluyendo los tres GGUF y el proyector.
- GPU recomendadas: no disponible en la informacion proporcionada. Dado el tamano de pesos inferior a 3 GiB, el modelo es ejecutable en GPU de consumo y en CPU con llama.cpp; no hay recomendaciones especificas del autor.
- Cabe en GPU de consumo: si, cualquier GPU con al menos unos 3-4 GiB de memoria libre para pesos y margen de contexto, aunque no se especifican modelos concretos.
- Opciones de despliegue: llama.cpp (todos los tipos son estandar de llama.cpp y los archivos funcionan en stock llama.cpp), endpoints compatibles del Hub, y cualquier runtime compatible con GGUF; vLLM, Ollama y TGI no se mencionan en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (fidelidad) | Licencia | Disponibilidad |
|---|---:|---|---|---|---|
| Sakura-Fara1.5-4B-GGUF (1.89/2.29/2.66 GiB) | 4,21 mil millones | no disponible | KLD media 0,11 / 0,037 / 0,017; 86,9-95,2 % token top | MIT | Hugging Face (este repositorio) |
| bartowski/Fara1.5-4B-GGUF IQ3_XXS / IQ4_XS / Q4_K_M / Q5_K_M | 4,21 mil millones | no disponible | KLD media 0,185 / 0,043 / 0,029 / 0,0089; 84,7-96,8 % token top | MIT (heredada del modelo base) | Hugging Face |
| microsoft/Fara1.5-4B (BF16) | 4,21 mil millones | no disponible | Referencia (PPL en 2,169, dev 2,242, wiki 10,998) | MIT | Hugging Face |

La comparativa se limita al mismo modelo base y a sus cuantizaciones; no se dispone de datos de modelos distintos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Las mediciones publicadas son solo de divergencia KL y perplejidad sobre textos cortos de validacion; no constituyen una afirmacion de calidad en tareas.
- La cuantizacion siempre degrada algo la calidad; el archivo mas pequeno (1,89 GiB) presenta la mayor perdida (86,9 % de coincidencia en el token top y mayor KLD, especialmente en el texto wiki con 0,1496).
- El autor no publica las elecciones por tensor del metodo de cuantizacion, lo que dificulta la auditoria del reparto de bits.
- Fara es un agente de uso de ordenador: la documentacion de Microsoft recomienda ejecutarlo unicamente dentro de un sandbox con monitorizacion (MagenticLite); la model card menciona comportamiento de seguridad que queda truncado, por lo que no se dispone del detalle.
- Es una cuantizacion comunitaria independiente, no un lanzamiento oficial de Microsoft.
- Sesgos conocidos: no disponibles.
- Riesgo de alucinacion en tareas generativas: no cuantificado en la informacion disponible.
- Idiomas soportados y longitud de contexto: no disponibles; la ausencia de esta ultima limita el diseno de sesiones multi-turno largas.
- Restricciones de licencia: MIT permite uso comercial, pero el archivo de licencia y las condiciones completas deben revisarse en el repositorio base; la licencia del modelo base (microsoft/Fara1.5-4B) se declara como MIT en los metadatos.
- La medicion se realizo una unica vez y en una sola maquina; las diferencias pequenas de KLD no deben interpretarse como ranking.
- Para carga multimodal es necesario usar tambien el proyector `mmproj-Fara1.5-4B-f16.gguf`, que anade memoria y tiempo de carga.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/webmp3/Sakura-Fara1.5-4B-GGUF
- Coleccion Sakura: https://huggingface.co/collections/webmp3/sakura-6aba73f6376c82b665cf2ea2
- Modelo base: https://huggingface.co/microsoft/Fara1.5-4B
- Cuantizaciones de referencia (bartowski): https://huggingface.co/bartowski/Fara1.5-4B-GGUF
- Papers, blogs y demos adicionales: no disponibles en la informacion proporcionada.

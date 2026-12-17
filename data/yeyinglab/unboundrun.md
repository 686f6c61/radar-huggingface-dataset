# YeyingLab/UnboundRun

## Resumen

UnboundRun es un modelo del mundo (world model) guiado por motor para parkour en primera persona, desarrollado por YeyingLab. Su componente publicado en este repositorio es el renderizador causal final de dos pasos (Stage 3 student), que genera video RGB a partir de un flujo de observaciones whitebox y una unica imagen RGB de estilo. El modelo se presenta como un fine-tune de Wan-AI/Wan2.2-TI2V-5B, un modelo de difusion video de 5.000 millones de parametros, y se distribuye bajo licencia Apache 2.0.

La relevancia del proyecto reside en su enfoque de condicionamiento whitebox: en lugar de depender exclusivamente de prompts de texto o imagenes, el renderizador consume geometria de motor (opcional) y observaciones de caja blanca para producir video coherente con la simulacion fisica, lo que lo hace adecuado para entornos interactivos y generacion de contenido para videojuegos. El repositorio ocupa 10,0 GB e incluye el checkpoint final, la tabla de embeddings del prompt de escena fijo y referencias al VAE causal compartido de Wan2.2.

No se dispone de informacion publicada sobre el numero de descargas, likes ni idiomas soportados en el momento de redactar esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Difusion video (DiT) derivada de Wan2.2-TI2V-5B, con renderizador causal de dos pasos y memoria guiada por visibilidad 3D |
| Parametros totales | No disponible (modelo base Wan2.2-TI2V-5B: 5.000 millones) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible (generacion en bloques de cuatro fotogramas con KV cache limpia) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (modelo de video, no de texto) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`stage3/dit_step500.safetensors`), PyTorch (`.pth` para el VAE), `.pt` para la tabla de texto |

## Arquitectura y entrenamiento

UnboundRun se construye como un fine-tune de Wan-AI/Wan2.2-TI2V-5B, un modelo de difusion de video basado en transformer (DiT) con VAE causal. El componente publicado es el estudiante final de la Stage 3, un renderizador causal que opera en bloques de cuatro fotogramas, emplea dos pasos de denoising y realiza una confirmacion (commit) limpia de la KV cache entre bloques. La condicion de entrada combina un flujo de observaciones whitebox, una unica imagen RGB de estilo y, opcionalmente, geometria del motor para la memoria guiada por visibilidad 3D, cuyo codigo reside en el repositorio fuente.

El repositorio incluye el checkpoint `stage3/dit_step500.safetensors`, la tabla de embeddings `shared/text_table.pt` para el prompt de escena fijo y requiere descargar el VAE causal oficial `Wan2.2_VAE.pth` del repositorio de Wan, cuyo SHA-256 coincide con la release original. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. El modelo base Wan2.2-TI2V-5B tiene 5.000 millones de parametros.

## Capacidades

- Generacion de video RGB a partir de observaciones whitebox y una imagen de estilo.
- Renderizado causal por bloques de cuatro fotogramas con dos pasos de denoising.
- Condicionamiento whitebox (geometria de motor y observaciones de caja blanca).
- Memoria guiada por visibilidad 3D para mantener coherencia temporal entre bloques.
- Generacion condicionada por una unica imagen RGB de estilo (transferencia de apariencia).
- Integracion con un motor de simulacion para parkour en primera persona.
- No se documentan capacidades de texto, codigo, matematicas, vision general, tool calling ni agentes.

## Casos de uso

- Generacion de video para videojuegos de parkour: el renderizador convierte el flujo de observaciones whitebox de un motor en video RGB coherente, permitiendo prototipar visualmente niveles antes de producir assets finales.
- Simulacion y entrenamiento de agentes: al condicionarse por geometria de motor, el modelo puede generar entornos visuales realistas para entrenar politicas de navegacion o parkour en primera persona.
- Transferencia de estilo en video: una unica imagen RGB de estilo condiciona toda la secuencia generada, util para adaptar la apariencia de un entorno simulado a una direccion artistica concreta.
- Generacion de contenido para demos y trailers: el modelo produce clips de parkour en primera persona a partir de trayectorias simuladas, reduciendo el coste de grabacion manual.
- Investigacion en world models: sirve como referencia reproducible (paper, codigo y datos emparejados) para estudiar condicionamiento whitebox y renderizado causal en modelos del mundo.
- Prototipado rapido de escenas interactivas: con bloques de cuatro fotogramas y dos pasos de denoising, el coste por bloque es bajo frente a modelos de difusion de video no causales, adecuado para iteracion en tiempo casi real.
- Evaluacion de coherencia temporal: la memoria guiada por visibilidad 3D permite estudiar la consistencia entre bloques en secuencias largas de camara en movimiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el repositorio ocupa 10,0 GB y el modelo base Wan2.2-TI2V-5B tiene 5.000 millones de parametros, por lo que se requiere al menos una GPU con memoria suficiente para el checkpoint mas el VAE causal. No se confirma el minimo exacto.
- GPU recomendadas: no disponible. Por el tamano del modelo base (5B) y el uso de difusion de video, se espera que requiera GPU de datacenter (A100, H100) o GPUs de gama alta con VRAM amplia; no se confirma.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: PyTorch (libreria declarada). No se documentan soportes para vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo de difusion de video.
- Latencia y throughput estimados: no disponibles. El renderizador opera en bloques de cuatro fotogramas con dos pasos de denoising y commit de KV cache, lo que sugiere un coste por bloque reducido, pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / bloque | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| UnboundRun (Stage 3 student) | No disponible (base 5B) | Bloques de 4 fotogramas, KV cache causal | Apache 2.0 | Hugging Face + GitHub + paper | Fine-tune de Wan2.2-TI2V-5B con condicionamiento whitebox |
| Wan-AI/Wan2.2-TI2V-5B | 5.000 millones | No disponible | No disponible en la informacion | Hugging Face | Modelo base del que deriva UnboundRun |
| Otros world models de video | No disponible | No disponible | No disponible | No disponible | No se dispone de datos comparables en la informacion proporcionada |

No se dispone de informacion suficiente para comparar con alternativas concretas de la misma categoria.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos en la informacion disponible.
- Riesgo de alucinacion: al ser un modelo generativo de video, puede producir artefactos visuales o incoherencias respecto a la geometria del motor; no se cuantifica.
- Limitaciones de contexto o idioma: el modelo no procesa texto libre ni idiomas; depende de un prompt de escena fijo codificado en `shared/text_table.pt`. La longitud de contexto temporal no esta documentada.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base Wan2.2-TI2V-5B y el VAE causal tienen su propia licencia, que debe verificarse en el repositorio de Wan antes de su uso en produccion.
- Dependencia externa: requiere descargar `Wan2.2_VAE.pth` del repositorio oficial de Wan y verificar su SHA-256; el codigo de la memoria guiada por visibilidad 3D reside en el repositorio fuente, no en el checkpoint.
- Caveat de produccion: el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado en diciembre de 2026; se trata de un artefacto de investigacion reciente sin validacion comunitaria extensa.
- El modelo esta especializado en parkour en primera persona; no se documenta su generalizacion a otras tareas de video.

## Enlaces

- Hugging Face: https://huggingface.co/YeyingLab/UnboundRun
- Paper (arXiv:2612.02942): https://arxiv.org/abs/2612.02942
- Codigo fuente e instrucciones de inferencia: https://github.com/YeyingLab/UnboundRun
- Pagina del proyecto y demos: https://yeyinglab.github.io/UnboundRun/
- Dataset de entrenamiento y validacion: https://huggingface.co/datasets/YeyingLab/UnboundRun-data
- Modelo base Wan-AI/Wan2.2-TI2V-5B: https://huggingface.co/Wan-AI/Wan2.2-TI2V-5B
- VAE causal oficial: https://huggingface.co/Wan-AI/Wan2.2-TI2V-5B/blob/921dbaf3f1674a56f47e83fb80a34bac8a8f203e/Wan2.2_VAE.pth

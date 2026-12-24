# StuartRiffle/Mistral-5-Nano-Preview-Flashbang

## Resumen

Mistral-5-Nano-Preview-Flashbang es un paquete de distribucion del punto de control mistralai/NemoChonk-Nano-95B-A7B-Preview, preparado por StuartRiffle para el motor de inferencia Flashbang, un servidor local compatible con la API de OpenAI disenado para GPUs NVIDIA y orientado al rendimiento con muchos agentes concurrentes. El modelo base es un Mixture-of-Experts (MoE) de 95B de parametros totales y 7B activos, con arquitectura multimodal: el paquete incluye el codificador de vision, el tokenizer, la plantilla de chat y una capa MTP (multi-token prediction) que todavia no se ejecuta.

A diferencia de un GGUF convencional, cada paquete es un ZIP sin comprimir que contiene los bytes de tensores tal cual, en tres cuantizaciones: Q2 (Q2_K), Q3 (Q3_K) y Q4 (MXFP4). Ademas, cada paquete incorpora una abliteration comunitaria de OpenUncensored (NemoChonk-Nano-95B-A7B-Uncensored) como unos pocos MB de ediciones aplicadas en tiempo de ejecucion cuando el ajuste `abliterated` esta activado; por defecto esta desactivado. Es relevante ahora porque permite ejecutar localmente un MoE de 95B con solo 7B activos por token y con muchas peticiones simultaneas, algo que los formatos GGUF habituales de llama.cpp no cubren a esta escala.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) multimodal, con capa MTP de prediccion multi-token y codificador de vision |
| Parametros totales | 95B |
| Parametros activos | 7B |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K, MXFP4 (exportados como paquetes Flashbang .flashbang.zip); matrices FP8 almacenadas como Q8_0 |
| Idiomas soportados | no disponible |
| Licencia | mistral-5-ecosystem-open-weight (license: other) |
| Formato de pesos | Paquete .flashbang.zip (ZIP sin comprimir con bytes de tensores, capa MTP, codificador de vision, tokenizer y plantilla de chat); no es GGUF |

## Arquitectura y entrenamiento

El modelo base es mistralai/NemoChonk-Nano-95B-A7B-Preview, un transformer MoE con 95B de parametros totales y 7B activos por token, que incluye expertos compartidos y expertos enrutados. El paquete anade una capa MTP (multi-token prediction) que aun no se ejecuta, asi que actualmente no aporta aceleracion en esta distribucion. La conversion mantiene los expertos enrutados en MXFP4 para el paquete Q4 y los recuantiza a Q3_K y Q2_K en los paquetes Q3 y Q2 respectivamente; las matrices FP8 se redondean a E4M3 (como hace el serving oficial de Mistral) y se almacenan como Q8_0, mientras que el resto de tensores se preserva sin cambios.

La abliteration comunitaria, tomada de OpenUncensored/NemoChonk-Nano-95B-A7B-Uncensored, se aplica como una base de rechazo de rango 2 por bloque, proyectada fuera de la salida del mixer y del FFN (proyeccion up del experto compartido y de los expertos enrutados) en los bloques 8 a 35, dejando intactos los expertos. Flashbang aplica estas ediciones en tiempo de ejecucion cuando el ajuste `abliterated` esta activado. No hay informacion disponible sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se uso RLHF o DPO.

## Capacidades

- Generacion de texto en modo conversacional y tareas de razonamiento.
- Capacidad multimodal: el paquete incluye el codificador de vision y el modelo base es de tipo vision-language, aunque la model card no detalla tareas de vision especificas.
- Prediccion multi-token (MTP): la capa esta presente en el paquete pero no se ejecuta todavia.
- Modo abliterado opcional: con `abliterated` activado, el modelo carece de salvaguardas incorporadas y responde a la mayoria de peticiones que el modelo original rechaza (segun su autor, 3 rechazos de 100 peticiones daninas frente a 98 en el original).
- Compatibilidad con la API de OpenAI a traves del servidor Flashbang, pensado para muchos agentes concurrentes.
- No hay informacion disponible sobre soporte de tool calling, function calling, agentes o capacidades multilingues detalladas.

## Casos de uso

- Servidor local de inferencia con API compatible con OpenAI: Flashbang expone el modelo en formato OpenAI, lo que permite sustituir llamadas a un servicio en la nube por un servidor local en GPUs NVIDIA con el mismo esquema de peticiones.
- Orquestacion de muchos agentes concurrentes: el diseno de Flashbang y el MoE con 7B activos estan orientados al rendimiento con gran numero de peticiones simultaneas, adecuado para flotas de agentes o pipelines multi-paso.
- Prototipado de aplicaciones multimodales: el paquete incluye el codificador de vision y la plantilla de chat, de modo que sirve para construir demos de vision-lenguaje sobre la base Mistral.
- Despliegue en entornos con GPUs de capacidad media: las cuantizaciones Q2 y Q3 reducen el peso de los expertos enrutados y permiten ejecutar el modelo en tarjetas con menos VRAM que la version FP8.
- Entornos de investigacion sobre alineacion y salvaguardas: la abliteration opcional de rango 2 permite comparar el comportamiento del modelo stock frente al abliterado en experimentos controlados.
- Evaluacion de inferencia local con presupuesto de VRAM limitado: los paquetes Q2_K y Q3_K permiten medir la degradacion de calidad frente al Q4 MXFP4 en el mismo motor.
- Uso en investigacion sobre MoE de gran escala: el modelo permite estudiar el comportamiento de un MoE de 95B/7B activos en local sin depender de endpoints externos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita. El repositorio ocupa 296,5 GB, lo que corresponde al conjunto de los tres paquetes; el tamano por paquete y la VRAM exacta por cuantizacion no se detallan.
- GPU recomendadas: no disponible; la model card solo indica que Flashbang es un servidor para GPUs NVIDIA.
- Cabe en GPU de consumo: no disponible.
- Opciones de despliegue: exclusivamente el motor Flashbang (instalador en Windows disponible en su pagina de releases). Los paquetes no son GGUFs, por lo que llama.cpp, Ollama y otros motores no pueden cargarlos.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Mistral-5-Nano-Preview-Flashbang | 95B / 7B | no disponible | mistral-5-ecosystem-open-weight | Paquete .flashbang.zip en HF |
| mistralai/NemoChonk-Nano-95B-A7B-Preview | 95B / 7B | no disponible | mistral-5-ecosystem-open-weight | Punto de control en HF |
| OpenUncensored/NemoChonk-Nano-95B-A7B-Uncensored | 95B / 7B | no disponible | licencia del modelo base | Punto de control en HF |
| Otras alternativas MoE de ~90B | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- No es un GGUF: llama.cpp, Ollama y motores similares no pueden cargarlo; depende del motor Flashbang y de la plataforma que soporta (el instalador solo se menciona para Windows).
- Sin benchmarks publicados en la informacion disponible, no hay evidencia cuantitativa de calidad frente al modelo base.
- La abliteration opcional elimina las salvaguardas: con `abliterated` activado el modelo responde a solicitudes daninas que el original rechaza (3 de 100 frente a 98, segun el autor); requiere moderacion propia.
- La licencia es "mistral-5-ecosystem-open-weight" (license: other), con restricciones propias del modelo base; no se detallan los terminos en la informacion disponible.
- La capa MTP esta presente pero no se ejecuta, por lo que no aporta aceleracion en esta distribucion.
- No hay informacion sobre idiomas soportados, longitud de contexto ni sesgos conocidos.
- El paquete no es un checkpoint entrenado por el autor: redistribuye y cuantiza pesos de Mistral bajo su licencia.

## Enlaces

- Hugging Face: https://huggingface.co/StuartRiffle/Mistral-5-Nano-Preview-Flashbang
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Abliteration comunitaria: https://huggingface.co/OpenUncensored/NemoChonk-Nano-95B-A7B-Uncensored
- Motor Flashbang: https://github.com/StuartRiffle/Flashbang
- Releases de Flashbang: https://github.com/StuartRiffle/Flashbang/releases
